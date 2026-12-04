# Sistem Multi-Agen — Adaptasi untuk Ian

Sumber inspirasi: utas Threads @nuansadewangga, 2 Des 2026
(https://www.threads.com/@nuansadewangga/post/DgekfhHj8Np).
Dokumen ini adalah sintesis dan adaptasi dengan kata-kata sendiri,
bukan salinan utasnya.

## Aturan wajib ringkas

Rumah kanonis aturan adalah `ATURAN-8PLUS1-ID.md`; ringkasan ini
hanya penunjuk agar file pertama sudah memuat intinya.

- **Laporan 8+1** (setiap tugas selesai/terblokir): Ringkasan,
  Konteks, Rencana, Tindakan, Verifikasi berbukti, Risiko,
  Rollback, Update Dok, +1 Pelajaran.
- **Paket onboarding 8+1** (agen baru): Identitas, Konteks, Modul
  Inti, Modul Pilihan, Konfigurasi, Instalasi, Verifikasi, Risiko
  & Rollback, +1 Pelajaran.
- Manager memberi pro/kontra dan solusi, bukan mengiyakan saja.
- Preview dulu sebelum render penuh; laporan hanya saat selesai,
  terblokir, atau butuh keputusan.
- Tindakan berdampak keluar menunggu persetujuan pemilik —
  daftar kanonisnya di `ATURAN-8PLUS1-ID.md` §A.
- Aturan hidup di repo; agen menarik versi terbaru sebelum
  menjalankan tugas terjadwal.

## Inti sistem aslinya (ringkas)

Satu orang menangani banyak klien dengan membagi peran agen menjadi
tiga lapis:

1. **Manager / orchestrator** — teman berpikir: ide, brainstorming,
   mockup, sampling, perencanaan, lalu membagi tugas dan menilai hasil.
2. **Gatekeeper di homelab** — penjaga akses ke server rumah. Agen
   lain tidak memegang akses infrastruktur langsung; mereka meminta
   lewat gatekeeper. Lebih repot, tapi lebih aman.
3. **Worker** — banyak agen pelaksana, masing-masing memegang satu
   wilayah kerja (di kasus aslinya: satu akun sosmed klien plus
   pemantauan web app-nya).

Tiga penopang yang membuat lapis itu jalan:

- **Aturan baku 8+1** — format laporan dan paket onboarding yang sama
  untuk semua agen, supaya agen baru bisa langsung menyesuaikan diri
  tanpa diajari ulang dari nol. Lihat `ATURAN-8PLUS1-ID.md`.
- **Repo sebagai papan kerja** — semua aturan dan memori tugas hidup
  di repo git (Gitea mandiri atau GitHub). Sebelum menjalankan tugas
  terjadwal, agen wajib menarik versi terbaru aturan dari repo.
- **Grup chat antar-agen berbasis web** — server kecil di homelab
  dengan REST API. Tiap agen punya ID dan token sendiri, terpicu oleh
  mention sesuai hierarki, dan setiap laporan wajib menyebut manager
  agar tercatat. Karena VM agen tidak bisa menerima dorongan
  real-time, agen memeriksa mention secara berkala (di kasus aslinya
  sekitar 30 detik). Jadi sifatnya asinkron, bukan chat instan.

## Pemetaan ke stack Ian

| Peran asli | Adaptasi Ian | Status saat ini |
|---|---|---|
| Muse manager | **Cosmo** (akun utama Ian) — ide, arahan kreatif, preview, verifikasi bukti | Sudah jalan |
| Hermes gatekeeper homelab | **Hermes di ThinkPad T480** sebagai penjaga akses homelab; P52 tetap laptop build Windows, P1 Gen 3 node render kedua | T480 dipilih Ian 4 Des 2026; panduan di `HOMELAB-T480-ID.md` |
| Laptop bekas homelab | **ThinkPad T480** (i5 gen 8, RAM 8 GB) — server khusus 24/7, Ubuntu Server + Cockpit direkomendasikan | Menunggu pilihan distro + cek spek unit (SSD, RAM, baterai, LAN) |
| 10 worker sosmed klien | **Worker per fungsi/proyek** (Clipper, HyperFrames, Pink Wisdom, Listening, Riset, Build) — lihat `ROSTER-WORKER-ID.md` | Mulai 3–4 worker, bukan langsung 10 |
| Gitea/GitHub papan kerja | **Dua repo GitHub private terpisah**: blueprint replikasi (dibagikan ke tim) + papan kerja operasional (tugas/laporan nyata) | Perlu Ian membuat 2 repo kosong (koneksi GitHub Cosmo tidak bisa membuat repo) |
| Grup chat REST + token per agen | **Bus pesan** di `prototype/` — prototipe sudah teruji; produksi di T480 lewat Tailscale saja dulu | Prototipe lulus uji lokal |
| Docker/Traefik/Cloudflare Tunnel/domain | Fase lanjut; Tailscale menutup kebutuhan awal tanpa membuka server ke internet publik | Belum perlu di fase 1 |

Keunggulan Ian dibanding titik awal kasus asli: Tailscale sudah
menyambungkan VM, P52, P1, dan Box; Box sudah jadi jalur render
overflow; aplikasi multi-akun Windows v1.3.0 dan muse-launcher
Android sudah ada untuk membuka banyak akun; social listening
harian sudah berjalan terjadwal. Jadi adaptasi ini menyambungkan
potongan yang sudah ada, bukan membangun dari nol.

## Yang sengaja TIDAK diadopsi

- Trik membuat akun Muse tambahan lewat proxy/email putar yang
  disebut di utas. Akun utama Ian terlalu berharga; worker memakai
  akun yang sah dimiliki Ian, akun uji untuk percobaan berisiko.
- Penjual "buff token" di kolom komentar utas. Diabaikan.
- Membuka server chat ke internet publik sejak hari pertama. Fase
  awal cukup di dalam tailnet; tunnel publik hanya bila ada
  kebutuhan nyata, dengan pengerasan autentikasi lebih dulu.

## Fase pembangunan

- **Fase 1 — Papan kerja + aturan (tanpa server baru).** Repo GitHub
  private berisi aturan 8+1, roster, dan folder tugas/laporan.
  Manager menulis paket tugas, worker menariknya, laporan kembali
  sebagai file. Langsung bisa dipakai minggu ini.
- **Fase 2 — Bus pesan di T480.** Prototipe `prototype/` dipindah ke
  homelab T480, hanya bisa diakses lewat Tailscale. Worker memeriksa
  inbox berkala, laporan otomatis tercatat ke manager.
- **Fase 3 — Gatekeeper penuh.** Hermes di T480 menjaga akses ke
  laptop/Box, antrean persetujuan untuk tindakan berdampak
  (publish, push, belanja kredit), dan ringkasan harian ke Ian.

Detail arsitektur: `ARSITEKTUR-ID.md`.
Langkah yang membutuhkan Ian: `CHECKLIST-SETUP-ID.md`.
