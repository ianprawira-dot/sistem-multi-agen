# Homelab ThinkPad T480 — Panduan Pemula

Untuk Ian yang baru pertama kali memakai Linux. Kabar baiknya:
kamu tidak perlu bisa Linux dulu untuk mulai. Bagian fisik
(instalasi dari USB, colok kabel) kamu yang pegang; setelah
server terhubung ke Tailscale, Cosmo yang memasang dan merawat
sisanya dari jauh sambil menjelaskan tiap langkah.

## Kenapa T480 cocok jadi homelab

- **Prosesor i5 gen 8** (8250U/8350U): 4 core, 15 watt — cukup kuat
  untuk belasan layanan Docker ringan, hemat listrik untuk
  menyala 24/7, dan tidak berisik.
- **RAM bisa ditambah**: 2 slot DDR4, resmi sampai 32 GB. RAM 8 GB
  yang ada sekarang sudah cukup untuk rencana kita (lihat anggaran
  RAM di bawah); menambah jadi 16 GB adalah upgrade termurah nanti.
- **Port Ethernet RJ45 asli**: server sebaiknya memakai kabel LAN,
  bukan Wi-Fi — lebih stabil dan bisa dibangunkan dari jaringan.
- **Dua baterai** (internal + belakang yang bisa dilepas): berfungsi
  seperti UPS mini saat listrik padam sesaat. Baterai belakang
  72 Wh tersedia bila mau cadangan lebih lama.
- **Linux-friendly**: Wi-Fi Intel, Ethernet, audio, TrackPoint,
  webcam, Bluetooth, dan pembaca SD umumnya jalan langsung tanpa
  driver tambahan. T480 termasuk laptop bekas favorit komunitas
  Linux justru karena ini.
- **Penyimpanan fleksibel**: bay utama 2,5 inci (SSD SATA, atau
  NVMe 2280 lewat adapter caddy tergantung unit) plus slot WWAN
  2242 yang bisa diisi SSD kedua. Untuk server, SSD wajib —
  harddisk piringan terlalu lambat dan boros.

## Cek dulu unit T480-mu (5 hal)

Kirim jawabannya ke Cosmo sebelum instalasi, supaya rencana
disesuaikan dengan unit nyata, bukan asumsi:

1. SSD-nya berapa GB dan jenis apa (SATA 2,5" atau NVMe)?
2. RAM 8 GB itu 1 keping 8 GB atau 2 keping 4 GB? (Menentukan
   biaya upgrade: 1x8 tinggal tambah 1 keping.)
3. Baterai masih sehat? Ada tanda kembung di casing bawah?
4. Charger USB-C 65 W asli Lenovo ada?
5. Posisi homelab nanti dekat kabel LAN dari router/modem?

## Pilihan sistem operasi

| Pilihan | Rasanya | Cocok bila |
|---|---|---|
| **Ubuntu Server 24.04 LTS + Cockpit** (rekomendasi) | Tanpa tampilan desktop di layar laptop; dikelola dari browser (Cockpit) dan oleh Cosmo via SSH. Paling ringan, dukungan keamanan 5 tahun, tutorial terbanyak. | Kamu mau server enteng dan biar Cosmo yang mengoperasikan. Kamu belajar pelan-pelan dari dashboard web. |
| Linux Mint / Ubuntu Desktop | Ada desktop seperti Windows di layar T480, bisa klik-klik. Sedikit lebih berat (±1–1,5 GB RAM untuk desktop). | Kamu ingin melihat dan menyentuh langsung di layar laptop sambil belajar. Server tetap jalan; desktop bisa dimatikan nanti. |
| Debian 13 | Paling ringan dan stabil, fondasi banyak platform homelab. Tutorial pemula lebih sedikit dari Ubuntu. | Kamu mengutamakan "pasang lalu lupakan bertahun-tahun". |
| Proxmox VE | Dashboard web untuk menjalankan banyak mesin virtual. Kuat, tapi konsep VM/LXC/storage adalah lapisan belajar baru; RAM 8 GB sempit untuk VM (host sendiri makan 2–4 GB, satu VM Docker minta 4–8 GB). | Kamu memang ingin laboratorium VM dan bersedia upgrade RAM ke 16–32 GB dulu. |

Kenapa bukan Windows: T480 memang bisa Windows 11, tetapi untuk
server 24/7 Windows lebih berat, update-nya suka restart sendiri,
dan Docker di Windows berjalan lewat lapisan WSL2. Linux menjalankan
Docker secara native dan jauh lebih enteng — itulah alasan
"pakai Linux saja" untuk homelab ini tepat.

## Anggaran RAM 8 GB (rencana kita)

| Layanan | Perkiraan RAM |
|---|---|
| Ubuntu Server (diam) | ±0,8–1 GB |
| Docker Engine | ±0,2 GB |
| Gitea (papan kerja git) | ±0,2–0,3 GB |
| Bus pesan antar-agen | ±0,03 GB |
| Cockpit (dashboard web) | ±0,1 GB |
| Hermes gatekeeper | ±0,3–1 GB |
| Cadangan layanan kecil lain (pemantau, dll.) | ±0,5 GB |
| **Total** | **±2–3 GB dari 8 GB — lega** |

Sisa ±5 GB adalah ruang napas. RAM baru terasa sempit bila nanti
menambah VM atau layanan berat (media server transcode, database
besar) — saat itu upgrade 16 GB menyelesaikan masalah.

## Pembagian kerja instalasi

**Kamu (fisik, ±30–45 menit):**

1. Unduh ISO Ubuntu Server 24.04 LTS dari situs resmi Ubuntu.
2. Buat USB installer dengan balenaEtcher (gratis, sekali klik).
3. Colok T480 ke charger + kabel LAN, colok USB, nyalakan.
4. Tekan F12 saat logo Lenovo muncul, pilih boot dari USB.
5. Ikuti installer: bahasa Inggris/Indonesia bebas, nama mesin
   `homelab-t480`, buat user + kata sandi, centang **Install
   OpenSSH server**, pakai seluruh disk SSD. (Kata sandi ini untuk
   login lokal; simpan baik-baik, jangan kirim ke chat.)
6. Setelah selesai dan restart, login sekali, lalu kabari Cosmo.

**Cosmo (jarak jauh via Tailscale, setelah kamu login pertama):**

1. Memasang Tailscale dan menghubungkan T480 ke tailnet-mu
   (kamu menyetujui perangkatnya sekali).
2. Update firmware lewat fwupd — **penting**: firmware Thunderbolt
   T480 versi lama (NVM di bawah 20) punya bug yang bisa merusak
   controller USB-C/Thunderbolt secara permanen. Versi 20+ sudah
   memperbaikinya, dan Linux bisa memasangnya tanpa Windows.
3. Menjalankan `setup-homelab.sh` (di folder ini): keamanan dasar,
   Docker, Cockpit, batas cas baterai 80% agar awet, tutup laptop
   tidak membuat server tidur, update keamanan otomatis.
4. Memasang layanan Fase 2 (bus pesan, Gitea) dan mengujinya
   end-to-end, lalu melaporkan dengan bukti.

Pengaturan BIOS yang perlu sekali saja (Cosmo pandu saat itu):
boot dari USB, "Power On with AC Attach" agar server menyala lagi
sendiri setelah listrik padam, dan Thunderbolt Security ke
"User Authorization" agar update firmware lancar. Ubuntu mendukung
Secure Boot, jadi tidak perlu mematikannya.

## Belajar Linux pelan-pelan

Tidak ada ujian. Urutan belajar yang enak:

1. Buka Cockpit dari browser HP/laptop: lihat CPU, RAM, disk,
   layanan — semua klik, tanpa perintah.
2. Lima perintah pertama (Cosmo ajarkan saat dibutuhkan):
   `htop` (lihat beban), `df -h` (sisa disk), `docker ps`
   (layanan berjalan), `journalctl -f` (log langsung),
   `sudo apt update` (cek update).
3. Setiap perubahan yang Cosmo buat di server dicatat di laporan
   8+1, jadi kamu bisa membaca "apa yang berubah dan kenapa"
   tanpa harus menghafal perintahnya.

## Risiko yang dijaga sejak awal

- **Firmware Thunderbolt lama** — diperbarui di langkah pertama.
- **SSD bekas** — cek kesehatan SMART saat setup; data penting
  selalu punya salinan di luar T480 (repo git + Drive).
- **Baterai kembung** — periksa casing; baterai kembung tidak
  dipakai menyala 24/7.
- **Panas/debu** — bersihkan kipas; T480 server cukup ditaruh di
  tempat berventilasi, layar boleh ditutup.
- **Akses** — server hanya bisa dijangkau lewat Tailscale pada
  fase awal; tidak ada port yang dibuka ke internet publik.

## Upgrade nanti (tidak wajib sekarang)

RAM 16 GB (tambah 1 keping DDR4 SODIMM bila slot kosong), SSD
512 GB–1 TB, baterai belakang 72 Wh, dan kabel LAN Cat6 bila
belum ada. Urutan ini mengikuti kebutuhan nyata, bukan gengsi.
