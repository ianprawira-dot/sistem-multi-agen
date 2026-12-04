#!/usr/bin/env python3
"""Uji end-to-end bus pesan: manager -> worker -> laporan -> manager.

Menjalankan server di port sementara dengan file sementara,
tanpa menyentuh agents.json/bus_data.json produksi.
Keluar dengan kode 0 bila semua pemeriksaan lulus.
"""

import json
import os
import sys
import tempfile
import threading

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import bus_server
from bus_client import call


def check(name, condition):
    print(("PASS " if condition else "FAIL ") + name)
    if not condition:
        raise SystemExit("Uji gagal: " + name)


def main():
    tmp = tempfile.mkdtemp(prefix="bus-test-")
    agents_path = os.path.join(tmp, "agents.json")
    data_path = os.path.join(tmp, "bus_data.json")

    tokens = {"manager": "token-manager-uji", "clipper": "token-clipper-uji", "listening": "token-listening-uji"}
    agents = {aid: {"token_hash": bus_server.sha256(tok), "role": "manager" if aid == "manager" else "worker"}
              for aid, tok in tokens.items()}
    bus_server.save_json(agents_path, agents)

    bus = bus_server.Bus(agents_path, data_path)
    server = bus_server.ThreadingHTTPServer(("127.0.0.1", 0), bus_server.make_handler(bus))
    port = server.server_address[1]
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    url = "http://127.0.0.1:%d" % port

    try:
        # 1. Token salah ditolak
        status, _ = call(url, "token-ngawur", "GET", "/inbox?since=0")
        check("token salah ditolak 401", status == 401)

        # 2. Manager mengirim paket tugas ke clipper dengan mention
        status, payload = call(url, tokens["manager"], "POST", "/messages", {
            "to": "clipper",
            "text": "Paket tugas T-UJI-1: potong klip uji, laporkan 8+1.",
            "mentions": ["clipper"],
            "task_id": "T-UJI-1",
        })
        check("manager kirim tugas 201", status == 201)
        task_msg_id = payload["message"]["id"]

        # 3. Clipper melihat tugas di inbox; listening tidak melihatnya
        status, payload = call(url, tokens["clipper"], "GET", "/inbox?since=0")
        check("clipper menerima tugas", status == 200 and any(m["id"] == task_msg_id for m in payload["messages"]))
        clipper_last = payload["last_id"]

        status, payload = call(url, tokens["listening"], "GET", "/inbox?since=0")
        check("worker lain tidak menerima tugas clipper", status == 200 and payload["messages"] == [])

        # 4. Polling berikutnya dengan since=last tidak mengulang pesan lama
        status, payload = call(url, tokens["clipper"], "GET", "/inbox?since=%d" % clipper_last)
        check("polling since tidak mengulang", status == 200 and payload["messages"] == [])

        # 5. Clipper mengirim laporan 8+1; manager menerimanya sebagai pesan tercatat
        status, payload = call(url, tokens["clipper"], "POST", "/reports", {
            "task_id": "T-UJI-1",
            "report": {"status": "selesai", "ringkasan": "Klip uji selesai, durasi 42 dtk, hash cocok."},
        })
        check("laporan diterima 201", status == 201)

        status, payload = call(url, tokens["manager"], "GET", "/inbox?since=0")
        reports = [m for m in payload["messages"] if m["kind"] == "report"]
        check("manager menerima laporan tercatat", len(reports) == 1 and reports[0]["task_id"] == "T-UJI-1")
        check("laporan menyebut manager", "manager" in reports[0]["mentions"])

        # 5b. Pagar peran: worker tidak bisa mengirim tugas ke worker lain
        status, _ = call(url, tokens["clipper"], "POST", "/messages", {
            "to": "listening", "text": "Tugas liar antar-worker.", "mentions": ["listening"],
        })
        check("worker ke worker ditolak 403", status == 403)

        status, _ = call(url, tokens["clipper"], "POST", "/messages", {
            "to": "manager", "text": "Catatan untuk manager.", "mentions": ["manager"],
        })
        check("worker ke manager diizinkan 201", status == 201)

        status, _ = call(url, tokens["manager"], "POST", "/reports", {
            "task_id": "T-UJI-1", "report": {"ringkasan": "Laporan dari manager."},
        })
        check("manager melapor ditolak 403", status == 403)

        # 6. Data tersimpan di file dan hanya berisi hash token
        saved_agents = json.load(open(agents_path, encoding="utf-8"))
        check("server hanya menyimpan hash token",
              all("token_hash" in v and tokens[k] not in json.dumps(v) for k, v in saved_agents.items()))
        saved_data = json.load(open(data_path, encoding="utf-8"))
        check("pesan dan laporan tersimpan", len(saved_data["messages"]) == 3 and len(saved_data["reports"]) == 1)

        print("SEMUA UJI LULUS")
    finally:
        server.shutdown()
        server.server_close()


if __name__ == "__main__":
    main()
