#!/usr/bin/env python3
"""Klien bus pesan antar-agen.

Contoh:
  python3 bus_client.py --url http://127.0.0.1:8765 --token <token> inbox --since 0
  python3 bus_client.py --url ... --token <token> send --to clipper --text "Paket tugas T-1" --mention clipper --task T-1
  python3 bus_client.py --url ... --token <token> report --task T-1 --ringkasan "Selesai, bukti terlampir di laporan file"
"""

import argparse
import json
import urllib.request
import urllib.error


def call(url, token, method, path, body=None):
    req = urllib.request.Request(url + path, method=method)
    req.add_header("Authorization", "Bearer " + token)
    data = None
    if body is not None:
        data = json.dumps(body).encode("utf-8")
        req.add_header("Content-Type", "application/json")
    try:
        with urllib.request.urlopen(req, data=data, timeout=10) as resp:
            return resp.status, json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        return e.code, json.loads(e.read().decode("utf-8"))


def main():
    parser = argparse.ArgumentParser(description="Klien bus pesan antar-agen")
    parser.add_argument("--url", default="http://127.0.0.1:8765")
    parser.add_argument("--token", required=True)
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_inbox = sub.add_parser("inbox")
    p_inbox.add_argument("--since", type=int, default=0)

    p_send = sub.add_parser("send")
    p_send.add_argument("--to", required=True)
    p_send.add_argument("--text", required=True)
    p_send.add_argument("--mention", action="append", default=[])
    p_send.add_argument("--task", default=None)

    p_report = sub.add_parser("report")
    p_report.add_argument("--task", required=True)
    p_report.add_argument("--ringkasan", required=True)
    p_report.add_argument("--status", default="selesai")

    args = parser.parse_args()

    if args.cmd == "inbox":
        status, payload = call(args.url, args.token, "GET", "/inbox?since=%d" % args.since)
    elif args.cmd == "send":
        status, payload = call(args.url, args.token, "POST", "/messages",
                               {"to": args.to, "text": args.text, "mentions": args.mention, "task_id": args.task})
    else:
        status, payload = call(args.url, args.token, "POST", "/reports",
                               {"task_id": args.task, "report": {"status": args.status, "ringkasan": args.ringkasan}})

    print("HTTP %d" % status)
    print(json.dumps(payload, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
