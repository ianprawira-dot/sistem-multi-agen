# Replikasi Sistem Multi-Agen — Panduan untuk Tim

Dokumen ini untuk orang/agent lain yang ingin menjalankan sistem
yang sama di tempatnya sendiri. Cetakan (blueprint) dan papan
kerja operasional sengaja dipisah menjadi dua repo:

| Repo | Isi | Siapa yang boleh akses |
|---|---|---|
| **Blueprint** (repo ini) | Arsitektur, aturan 8+1, template, prototipe bus pesan, panduan homelab, script setup | Tim — boleh dibagikan, tidak ada rahasia di dalamnya |
| **Papan kerja** (repo terpisah, private) | Tugas nyata, laporan, memori tugas, aturan yang sudah disesuaikan pemiliknya | Pemilik + agen-agennya saja |

Alasan pemisahan: blueprint berubah jarang dan aman dibagikan;
papan kerja berubah setiap hari dan berisi pekerjaan nyata.
Mencampur keduanya membuat akses tim ikut membuka riwayat tugas
pemilik, dan membuat blueprint sulit diperbarui tanpa mengotori
riwayat operasional. Pola yang sama dipakai untuk cetakan skill
lain di studio ini: cetakan dibagikan, operasional tetap private.

## Langkah replikasi (±1 sore untuk Fase 1)

1. **Clone blueprint ini.** Baca `README-ID.md` lalu
   `ATURAN-8PLUS1-ID.md`.
2. **Buat repo papan kerja-mu sendiri** (private) dan salin folder
   `papan-kerja/` sebagai isinya. Folder itu adalah templat
   instansiasi: struktur dan template sudah jadi, tugas contoh
   boleh diganti tugas pertamamu.
3. **Tulis roster worker-mu** dari `ROSTER-WORKER-ID.md`: mulai
   3–4 worker per fungsi/proyekmu, bukan meniru jumlah orang lain.
4. **Isi paket onboarding tiap worker** memakai
   `templates/PAKET-ONBOARDING-WORKER.md`. Aturan wajib harus
   berada di Modul Inti, bisa dibaca dingin tanpa file lain.
5. **Jalankan tugas uji pertama**: tulis satu paket tugas kecil
   dari `templates/TASK-PACKET.md`, kerjakan, dan nilai laporan
   8+1-nya. Sistem dianggap hidup setelah satu siklus
   manager → worker → laporan → verifikasi selesai.
6. **Fase 2 (opsional, homelab)**: ikuti `HOMELAB-T480-ID.md`
   (prinsipnya berlaku untuk laptop bekas sekelasnya), jalankan
   `setup-homelab.sh`, lalu pasang bus pesan dari `prototype/`
   hanya di jaringan pribadi (Tailscale). Uji dengan
   `prototype/test_bus.py` sebelum dipakai.
7. **Fase 3 (opsional)**: jadikan satu agen gatekeeper pemegang
   akses infrastruktur, dengan antrean persetujuan pemilik untuk
   tindakan berdampak keluar.

## Aturan keamanan replikasi

- Token, kata sandi, API key, dan alamat jaringan pribadi tidak
  masuk repo mana pun — termasuk blueprint. `.gitignore` di repo
  ini sudah menahan file runtime bus pesan.
- Server antar-agen tidak dibuka ke internet publik pada fase
  awal; jaringan pribadi (Tailscale) dulu.
- Bus pesan tidak menjalankan perintah dari isi pesan. Pesan
  adalah data tugas; eksekusi lewat paket tugas terverifikasi.
- Contoh nama, proyek, dan perangkat di dokumen ini adalah contoh
  pemilik aslinya — ganti dengan stack-mu, jangan menyalin
  identitas orang lain ke sistemmu.

## Versi

Lihat `VERSION` dan `CHANGELOG.md`. Perbaikan alur yang ditemukan
saat replikasi sebaiknya kembali ke repo blueprint sebagai commit
baru, bukan hanya hidup di papan kerja pribadi — begitu cetakan
membaik untuk semua orang.
