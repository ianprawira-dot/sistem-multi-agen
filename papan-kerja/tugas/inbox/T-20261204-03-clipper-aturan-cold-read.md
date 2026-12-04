# Paket Tugas

- **ID tugas:** T-20261204-03
- **Dari:** manager (Cosmo)
- **Untuk:** Worker-Clipper
- **Prioritas:** biasa
- **Tenggat:** tidak ada

## Hasil yang diminta

Uji cold-read aturan montage khotbah: baca hanya SKILL.md skill
montage-khotbah-id dari atas ke bawah sebagai agen baru, lalu
buktikan kelima aturan wajib Ian bisa ditemukan dan dijalankan
tanpa membuka file referensi lain.

## Konteks

- Skill: `~/workspace/custom-skills/montage-khotbah-id/SKILL.md`.
- Lima aturan wajib yang harus terbukti: urutan layer
  gradasi-subtitel/nama-watermark; crop konstan 608 terpusat
  wajah; nama fade out 11-12 detik; subtitle margin 108 maks
  2 baris + chunk mengikuti kata pembicara; White Flash lalu
  bumper 5 detik; semua overlay hanya untuk vertikal.
- Tugas ini audit baca saja — tidak ada render.

## Batasan

- Boleh: membaca SKILL.md dan referensinya untuk perbandingan,
  menulis laporan.
- Tidak boleh: mengubah skill, me-render, mengunduh media.
- Butuh persetujuan Ian dulu: perubahan aturan apa pun.

## Kriteria selesai

- [ ] Kelima aturan ditunjuk lokasinya di SKILL.md (bagian/baris)
- [ ] Kontradiksi angka/langkah antarfile didaftar, atau
      dinyatakan tidak ada dengan dasar pemeriksaan
- [ ] Laporan 8+1 tertulis di
      `papan-kerja/laporan/T-20261204-03-LAPORAN.md`

## Bila terblokir

Laporan 8+1 berstatus terblokir dengan penyebabnya.
