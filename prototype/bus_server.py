#!/usr/bin/env python3
"""Bus pesan antar-agen — prototipe Fase 2.

Server REST kecil hanya dengan pustaka standar Python.
- Tiap agen punya token sendiri; server menyimpan hash SHA-256 token.
- Pesan ditujukan ke agen tertentu dan/atau menyebut (mention) agen.
- Agen memeriksa inbox-nya secara berkala (polling) dengan ?since=<id>.
- Laporan 8+1 dari worker otomatis diteruskan sebagai pesan ke manager.

Jalankan: python3 bus_server.py --agents agents.json --data bus_data.json --port 8765
Buat agents.json + token awal: python3 bus_server.py --init manager clipper listening
Token mentah hanya ditampilkan sekali saat --init; simpan lewat jalur aman.
"""

import argparse
import hashlib
import json
import os
import secrets
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse, parse_qs

LOCK = threading.Lock()


def sha256(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def load_json(path, default):
    if os.path.exists(path):
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    return default


def save_json(path, data):
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    os.replace(tmp, path)


class Bus:
    def __init__(self, agents_path, data_path):
        self.agents_path = agents_path
        self.data_path = data_path
        self.agents = load_json(agents_path, {})  # agent_id -> {"token_hash":..., "role":...}
        self.data = load_json(data_path, {"next_id": 1, "messages": [], "reports": []})

    def authenticate(self, header):
        if not header or not header.startswith("Bearer "):
            return None
        digest = sha256(header[len("Bearer "):].strip())
        for agent_id, info in self.agents.items():
            if secrets.compare_digest(digest, info.get("token_hash", "")):
                return agent_id
        return None

    def add_message(self, sender, to, text, mentions, task_id=None, kind="message"):
        with LOCK:
            msg = {
                "id": self.data["next_id"],
                "from": sender,
                "to": to,
                "mentions": mentions or [],
                "text": text,
                "task_id": task_id,
                "kind": kind,
            }
            self.data["next_id"] += 1
            self.data["messages"].append(msg)
            save_json(self.data_path, self.data)
            return msg

    def inbox(self, agent_id, since):
        out = []
        for msg in self.data["messages"]:
            if msg["id"] <= since:
                continue
            if msg["to"] == agent_id or agent_id in msg["mentions"]:
                out.append(msg)
        return out

    def add_report(self, sender, task_id, report):
        with LOCK:
            entry = {"from": sender, "task_id": task_id, "report": report}
            self.data["reports"].append(entry)
            save_json(self.data_path, self.data)
        summary = report.get("ringkasan", "(tanpa ringkasan)") if isinstance(report, dict) else str(report)
        return self.add_message(
            sender, "manager",
            "Laporan 8+1 tugas %s: %s" % (task_id, summary),
            ["manager"], task_id=task_id, kind="report",
        )


def make_handler(bus):
    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *args):
            pass

        def reply(self, code, payload):
            body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
            self.send_response(code)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def read_body(self):
            length = int(self.headers.get("Content-Length") or 0)
            if length <= 0:
                return {}
            return json.loads(self.rfile.read(length).decode("utf-8"))

        def require_agent(self):
            agent = bus.authenticate(self.headers.get("Authorization"))
            if agent is None:
                self.reply(401, {"ok": False, "error": "token tidak dikenal"})
            return agent

        def do_GET(self):
            parsed = urlparse(self.path)
            if parsed.path == "/health":
                return self.reply(200, {"ok": True})
            agent = self.require_agent()
            if agent is None:
                return
            if parsed.path == "/inbox":
                since = int(parse_qs(parsed.query).get("since", ["0"])[0])
                msgs = bus.inbox(agent, since)
                last = msgs[-1]["id"] if msgs else since
                return self.reply(200, {"ok": True, "agent": agent, "messages": msgs, "last_id": last})
            return self.reply(404, {"ok": False, "error": "path tidak dikenal"})

        def do_POST(self):
            parsed = urlparse(self.path)
            agent = self.require_agent()
            if agent is None:
                return
            try:
                body = self.read_body()
            except (ValueError, UnicodeDecodeError):
                return self.reply(400, {"ok": False, "error": "body bukan JSON valid"})
            role = bus.agents.get(agent, {}).get("role", "worker")
            if parsed.path == "/messages":
                to = body.get("to")
                text = body.get("text", "")
                if not to or not text:
                    return self.reply(400, {"ok": False, "error": "wajib ada to dan text"})
                if role != "manager" and to != "manager":
                    return self.reply(403, {"ok": False, "error": "worker hanya boleh mengirim pesan ke manager"})
                msg = bus.add_message(agent, to, text, body.get("mentions"), body.get("task_id"))
                return self.reply(201, {"ok": True, "message": msg})
            if parsed.path == "/reports":
                if role == "manager":
                    return self.reply(403, {"ok": False, "error": "manager tidak mengirim laporan ke dirinya sendiri"})
                task_id = body.get("task_id")
                report = body.get("report")
                if not task_id or not isinstance(report, dict):
                    return self.reply(400, {"ok": False, "error": "wajib ada task_id dan report (objek)"})
                msg = bus.add_report(agent, task_id, report)
                return self.reply(201, {"ok": True, "recorded_as_message": msg["id"]})
            return self.reply(404, {"ok": False, "error": "path tidak dikenal"})

    return Handler


def init_agents(path, agent_ids):
    agents = {}
    tokens = {}
    for agent_id in agent_ids:
        token = secrets.token_urlsafe(24)
        agents[agent_id] = {"token_hash": sha256(token), "role": "manager" if agent_id == "manager" else "worker"}
        tokens[agent_id] = token
    save_json(path, agents)
    print("agents.json ditulis ke %s (hanya hash token yang disimpan)." % path)
    print("Token mentah di bawah ini tampil SEKALI — simpan lewat jalur aman:")
    for agent_id, token in tokens.items():
        print("  %s: %s" % (agent_id, token))


def main():
    parser = argparse.ArgumentParser(description="Bus pesan antar-agen (prototipe)")
    parser.add_argument("--agents", default="agents.json")
    parser.add_argument("--data", default="bus_data.json")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8765)
    parser.add_argument("--init", nargs="+", metavar="AGENT", help="buat agents.json untuk agen-agen ini lalu keluar")
    args = parser.parse_args()

    if args.init:
        init_agents(args.agents, args.init)
        return

    bus = Bus(args.agents, args.data)
    if not bus.agents:
        raise SystemExit("agents.json kosong — jalankan dulu dengan --init manager <worker...>")
    server = ThreadingHTTPServer((args.host, args.port), make_handler(bus))
    print("Bus pesan berjalan di http://%s:%d" % (args.host, args.port))
    server.serve_forever()


if __name__ == "__main__":
    main()
