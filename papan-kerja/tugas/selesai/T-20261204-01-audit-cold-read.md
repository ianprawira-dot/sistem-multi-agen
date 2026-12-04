# Paket Tugas

- **ID tugas:** T-20261204-01
- **Dari:** manager (Cosmo)
- **Untuk:** Worker-Build
- **Prioritas:** biasa — tugas uji penerimaan pertama sistem ini
- **Tenggat:** tidak ada; homelab belum siap dan tugas ini memang
  dirancang berjalan tanpa homelab

## Hasil yang diminta

Audit cold-read atas starter kit sistem multi-agen: baca kit-nya
seolah agen baru yang belum pernah melihat percakapan apa pun, lalu
laporkan apakah aturan wajibnya bisa ditemukan dan dijalankan
hanya dari file-file itu. Sertakan hasil menjalankan ulang uji
prototipe bus pesan.

## Konteks

- Kit berada di folder `agent-system-adaptasi/`: README-ID.md,
  ATURAN-8PLUS1-ID.md, ROSTER-WORKER-ID.md, ARSITEKTUR-ID.md,
  HOMELAB-T480-ID.md, CHECKLIST-SETUP-ID.md, templates/,
  prototype/, papan-kerja/.
- Uji prototipe: `prototype/test_bus.py`.
- Standar audit: aturan wajib harus muncul di file yang dibaca
  pertama, dengan angka/langkah yang bisa dicek; aturan yang hanya
  hidup di file referensi atau bertentangan antarfile adalah temuan.

## Batasan

- Boleh: membaca semua file kit, menjalankan `test_bus.py`,
  menulis laporan ke `papan-kerja/laporan/`.
- Tidak boleh: mengubah file kit, memasang apa pun, membuka
  jaringan keluar selain yang dibutuhkan uji lokal.
- Butuh persetujuan Ian dulu: tidak ada untuk tugas ini.

## Kriteria selesai

- [ ] `test_bus.py` dijalankan ulang dan hasil persisnya dikutip
      (jumlah PASS/FAIL, kode keluar)
- [ ] Setiap aturan wajib 8+1 ditunjuk lokasinya (file + bagian)
- [ ] Temuan celah/kontradiksi didaftar, atau dinyatakan tidak ada
      dengan dasar pemeriksaan yang jelas
- [ ] Laporan 8+1 tertulis di
      `papan-kerja/laporan/T-20261204-01-LAPORAN.md`

## Bila terblokir

Kirim laporan 8+1 berstatus terblokir: apa yang menghalangi, apa
yang sudah dicoba, keputusan apa yang dibutuhkan.
