# Checklist Setup — yang Membutuhkan Ian

Diurutkan dari yang paling membuka jalan. Cosmo mengerjakan sisanya.

## Keputusan Ian

- [x] **Host gatekeeper:** ThinkPad T480 bekas (i5 gen 8, RAM 8 GB)
      sebagai homelab khusus 24/7 — dipilih Ian 4 Des 2026.
      Panduan: `HOMELAB-T480-ID.md`. P52 tetap laptop build Windows.
- [ ] **Distro T480:** Ubuntu Server 24.04 LTS + Cockpit
      (rekomendasi), Linux Mint/Ubuntu Desktop (ada GUI), Debian 13,
      atau Proxmox VE (upgrade RAM dulu)?
- [ ] **Cek unit T480:** SSD berapa GB/jenis apa, RAM 1x8 atau 2x4,
      baterai sehat/tidak kembung, charger USB-C 65 W, posisi dekat
      kabel LAN?
- [ ] **Fase awal:** mulai Fase 1 (repo saja), atau langsung
      Fase 1+2 (repo + bus pesan di T480)?
- [ ] **Worker awal:** setuju 3–4 worker di `ROSTER-WORKER-ID.md`,
      atau ada wilayah yang mau ditambah/dikurangi?
- [ ] **Akun worker:** akun Muse mana yang jadi worker mana?
      Akun utama tetap manager; percobaan berisiko memakai akun uji.

## Tindakan Ian (sekali saja)

- [ ] Buat **dua** repo GitHub private kosong dan beri akses ke
      aplikasi GitHub Muse (pola yang sama seperti repo
      simular-box-overflow): (1) `sistem-multi-agen` untuk
      blueprint replikasi yang dibagikan ke tim, (2)
      `papan-kerja-agen` untuk operasional private. Cosmo tidak
      bisa membuat repo baru di akun Ian; Cosmo yang mengisi
      keduanya setelah akses diberikan.
- [ ] Pasang Linux di T480 mengikuti `HOMELAB-T480-ID.md`
      (USB installer, kabel LAN, centang OpenSSH), login pertama,
      lalu kabari Cosmo — Cosmo memasang Tailscale, update firmware
      Thunderbolt, menjalankan `setup-homelab.sh`, dan menguji.
- [ ] Token tiap worker dibuat saat pemasangan dan disimpan lewat
      jalur aman (Secure Vault), tidak dikirim mentah di chat.

## Dikerjakan Cosmo setelah keputusan

- [ ] Isi repo papan kerja: aturan 8+1, roster, template, folder tugas.
- [ ] Pasang paket onboarding untuk worker awal dan jalankan uji
      penerimaan satu tugas kecil per worker.
- [ ] (Fase 2) Pasang bus pesan di T480, buat token per agen, uji
      manager → worker → laporan end-to-end.
- [ ] Uji tugas nyata pertama: satu paket tugas kecil dari manager
      ke Worker-Clipper atau Worker-Listening, dinilai dari laporan
      8+1-nya sebelum beban ditambah.
