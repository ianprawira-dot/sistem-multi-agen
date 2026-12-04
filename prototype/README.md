# Prototipe Bus Pesan Antar-Agen

Prototipe Fase 2 dari `../ARSITEKTUR-ID.md`. Hanya pustaka standar
Python 3, tanpa instalasi paket.

## Uji

```bash
python3 test_bus.py
```

Uji menjalankan server di port sementara: token salah ditolak,
manager mengirim tugas, worker yang dituju menerimanya (worker lain
tidak), polling `since` tidak mengulang pesan, laporan 8+1 worker
tercatat sebagai pesan ke manager, pagar peran ditegakkan (worker
hanya boleh mengirim ke manager dan melapor; manager tidak melapor
ke dirinya), dan server terbukti hanya menyimpan hash token.

## Menjalankan sendiri (lokal)

```bash
python3 bus_server.py --init manager clipper listening
python3 bus_server.py --port 8765
```

Token mentah tampil sekali saat `--init`; simpan lewat jalur aman.
`agents.json` dan `bus_data.json` adalah data runtime — jangan
dimasukkan ke repo papan kerja.

## Batas prototipe

- Satu proses, penyimpanan file JSON: cukup untuk membuktikan alur
  dan untuk beban awal beberapa worker, bukan untuk skala besar.
- Pagar peran masih dasar (manager vs worker). Produksi Fase 2
  mempertahankan penegakan ini dan boleh menambah cakupan
  per-worker (mis. worker hanya melapor tugas wilayahnya).
- Produksi direncanakan di ThinkPad T480, mendengarkan hanya di
  jaringan Tailscale.
