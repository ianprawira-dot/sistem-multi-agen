# Papan Kerja Agen

Repo operasional sistem multi-agen. Ini rumah harian para agen:
aturan yang berlaku, paket tugas, laporan, dan memori tugas.
Berbeda dari repo blueprint (cetakan yang bisa direplikasi orang
lain), repo ini berisi pekerjaan nyata pemiliknya dan bersifat
private.

## Struktur

- `ATURAN/` — aturan 8+1 dan roster worker yang berlaku.
  Agen wajib membaca versi terbaru di sini sebelum menjalankan
  tugas terjadwal.
- `tugas/inbox/` — paket tugas baru dari manager.
- `tugas/berjalan/` — paket yang sedang dikerjakan worker.
- `tugas/selesai/` — arsip paket yang sudah dilaporkan.
- `laporan/` — laporan 8+1 per tugas (`<ID>-LAPORAN.md`).
- `memori-tugas/` — catatan lintas tugas yang layak disimpan.
- `templates/` — template paket tugas, laporan, dan onboarding.

## Alur

1. Manager menulis paket tugas ke `tugas/inbox/` memakai
   `templates/TASK-PACKET.md`.
2. Worker menarik repo, memindahkan paketnya ke `tugas/berjalan/`,
   lalu bekerja dalam batas paket itu.
3. Selesai atau terblokir: worker menulis laporan 8+1 ke
   `laporan/`, memindahkan paket ke `tugas/selesai/`, dan menyebut
   manager agar tercatat.
4. Manager memverifikasi bukti di laporan dan merangkum ke pemilik.

## Keamanan repo ini

- Tidak ada token, kata sandi, API key, atau alamat IP jaringan
  pribadi di repo ini — tidak pernah, termasuk di riwayat commit.
- Kredensial hidup di Secure Vault / penyimpanan aman agen,
  bukan di file.
- Tindakan berdampak keluar menunggu persetujuan pemilik sesuai
  daftar kanonis di `ATURAN/ATURAN-8PLUS1-ID.md` §A, dan dicatat
  di paket tugasnya.

## Protokol tulis git

- Pull sebelum bekerja; satu paket tugas dikerjakan satu worker.
- Mulai: pindahkan paket `tugas/inbox/` → `tugas/berjalan/`,
  commit `[<ID tugas>] mulai`.
- Selesai/terblokir: tulis `laporan/<ID tugas>-LAPORAN.md`,
  pindahkan paket ke `tugas/selesai/`, commit
  `[<ID tugas>] laporan`.
- Dilarang force-push. Bila dua worker menulis bersamaan dan
  terjadi konflik, berhenti dan serahkan ke manager — jangan
  menimpa tulisan agen lain.
- Salinan aturan di `ATURAN/` folder ini adalah kanonis untuk
  operasi harian; blueprint di repo cetakan hanya sumber awal.
