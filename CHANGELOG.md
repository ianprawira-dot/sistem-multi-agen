# Changelog

## 0.1.1 — 4 Des 2026

- Menutup 8 temuan audit cold-read T-20261204-01: ringkasan aturan
  wajib di README, satu daftar kanonis tindakan berpersetujuan,
  interval polling 30 detik + kewajiban menyimpan last_id, field
  Kepada: manager di template laporan, langkah worker + protokol
  tulis git, CHECKLIST selaras keputusan dua repo, contoh paket
  onboarding terisi (Worker-Build).
- Prototipe bus pesan kini menegakkan pagar peran (worker hanya
  ke manager + laporan); uji naik menjadi 13 pemeriksaan lulus.
- Paket tugas T-20261204-01 diarsipkan ke tugas/selesai/ beserta
  laporannya — siklus manager → worker → laporan → verifikasi
  pertama selesai.

## 0.1.0 — 4 Des 2026

- Blueprint awal adaptasi sistem multi-agen: pemetaan tiga lapis
  (manager, gatekeeper, worker), aturan laporan dan onboarding
  8+1, roster worker per fungsi, arsitektur tiga fase.
- Prototipe bus pesan antar-agen (REST, token per agen, polling
  inbox, laporan tercatat ke manager) dengan uji end-to-end.
- Panduan homelab laptop bekas (ThinkPad T480) untuk pemula
  Linux + script setup fondasi server.
- Templat papan kerja Fase 1 (struktur repo, 3 paket tugas
  pertama) dan panduan replikasi dua repo.
