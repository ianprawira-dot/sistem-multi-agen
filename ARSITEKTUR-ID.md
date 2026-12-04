# Arsitektur — Tiga Fase

## Fase 1: Repo sebagai bus (mulai sekarang)

Repo GitHub private menjadi papan kerja:

```
papan-kerja/
  ATURAN/            <- 8+1, roster, aturan per proyek (sumber kebenaran)
  tugas/
    inbox/           <- paket tugas baru dari manager
    berjalan/        <- sedang dikerjakan worker
    selesai/         <- arsip beserta laporannya
  laporan/           <- laporan 8+1 per tugas
  memori-tugas/      <- catatan lintas tugas yang layak disimpan
```

Alur: manager menulis paket tugas ke `tugas/inbox/` → worker
menarik repo, memindahkan paket ke `berjalan/` → worker bekerja →
laporan 8+1 masuk ke `laporan/` dan paket pindah ke `selesai/` →
manager memverifikasi dan merangkum ke Ian.

Kelebihan: nol infrastruktur baru, riwayat git menjadi audit trail,
tetap jalan saat laptop mati. Kekurangan: jeda menit, bukan detik —
cukup untuk tugas render/riset yang memang berdurasi menit-jam.

## Fase 2: Bus pesan di T480 lewat Tailscale

Server kecil (prototipe di `prototype/`) berjalan di T480
dan hanya mendengarkan di jaringan Tailscale:

- `POST /messages` — kirim pesan/paket tugas ke agen tertentu,
  dengan mention.
- `GET /inbox?since=<id>` — agen memeriksa pesan yang ditujukan
  atau menyebut dirinya, sejak id terakhir yang ia lihat.
- `POST /reports` — worker mengirim laporan 8+1; server otomatis
  meneruskannya sebagai pesan ke manager agar tercatat.

Autentikasi: tiap agen punya token sendiri; server hanya menyimpan
hash token, bukan token mentah. Token dibatasi peran dan ditegakkan
server: worker hanya bisa membaca inbox-nya, mengirim pesan ke
manager, dan mengirim laporan; hanya manager yang bisa mengirim
tugas ke worker. Prototipe sudah menegakkan pagar peran dasar ini
dan mengujinya; produksi mempertahankan penegakan yang sama.

Klien: tiap akun Muse worker memakai konektor kustom kecil yang
memanggil bus ini; pemeriksaan berkala memakai hook/cron agen itu.
Worker yang sedang bertugas memeriksa inbox setiap 30 detik dan
wajib menyimpan `last_id` persisten (periksa dengan
`since=last_id`); di luar tugas, pemeriksaan mengikuti jadwal
bangun agen. Jeda pemeriksaan adalah batas platform agen, bukan
batas server — server sendiri bisa menjawab seketika.

Cadangan: bila T480 mati, Fase 1 (repo) tetap menjadi jalur tugas.
Bus pesan mempercepat, repo tetap sumber kebenaran.

## Fase 3: Gatekeeper dan tunnel (hanya bila perlu)

- Hermes di T480 menjadi satu-satunya pemegang akses infrastruktur
  (SSH laptop, Box, token layanan). Worker meminta lewat bus;
  gatekeeper mengeksekusi atau menolak dengan alasan tercatat.
- Antrean persetujuan: tindakan pada daftar kanonis di
  `ATURAN-8PLUS1-ID.md` §A menunggu persetujuan Ian; sisanya
  berjalan dalam batas paket tugas.
- Akses dari luar tailnet (mis. ponsel tanpa Tailscale) hanya
  ditambah lewat tunnel dengan autentikasi kuat, setelah Fase 2
  terbukti stabil. Server tidak dibuka ke internet publik tanpa
  kebutuhan nyata.

## Keamanan (pelajaran dari review perkakas sejenis)

- Token bocor = orang bisa menyamar sebagai worker. Karena itu:
  hash di server, token per agen, cakupan sempit, pencabutan cepat,
  dan tidak ada token di repo/chat.
- Bus pesan tidak pernah menjalankan perintah shell dari isi pesan.
  Pesan adalah data tugas; eksekusi selalu lewat paket tugas yang
  terverifikasi manager/gatekeeper.
- Kredensial layanan (API key dan sejenisnya) tidak lewat bus pesan
  dan tidak dikirim ke model gratis.
