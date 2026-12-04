# Aturan Baku 8+1 — Versi Ian

Dua format wajib. Semua agen — manager, gatekeeper, worker —
memakai format yang sama, supaya laporan bisa dibandingkan dan
agen baru bisa masuk tanpa diajari ulang.

## A. Laporan 8+1 (setiap tugas selesai atau terblokir)

1. **Ringkasan** — hasil dalam 1–2 kalimat. Selesai, sebagian, atau
   terblokir; sebutkan dengan jujur.
2. **Konteks** — tugas apa, dari paket tugas mana, batasan yang berlaku.
3. **Rencana** — langkah yang direncanakan sebelum eksekusi.
4. **Tindakan** — yang benar-benar dikerjakan, urut dan ringkas.
5. **Verifikasi** — bukti hasil, bukan klaim. Untuk video: durasi,
   ukuran file, hash bila relevan, hasil cek frame. Untuk kode:
   uji yang dijalankan dan hasilnya. Untuk riset: sumber yang dicek.
6. **Risiko** — yang bisa salah, yang belum terverifikasi, batas yang
   ditemui (kuota, rate limit, akses).
7. **Rollback** — cara membatalkan/mengembalikan bila hasil ditolak.
   File revisi memakai nama berversi baru, tidak menimpa kiriman lama.
8. **Update Dok** — dokumen/memori yang diperbarui agar pengetahuan
   tidak hilang di chat.
9. **+1 Pelajaran** — satu hal yang dipelajari dan layak jadi aturan
   atau skill baru. Bila tidak ada, tulis "tidak ada" — jangan mengarang.

Aturan tambahan khas Ian yang melekat di format ini:

- Manager tidak mengiyakan begitu saja: beri pro/kontra dan solusi.
- Preview dulu sebelum render penuh untuk pekerjaan kreatif.
- Laporan hanya dikirim saat selesai, terblokir, atau butuh keputusan
  — bukan ping status kecil-kecil (hemat token, sesuai preferensi Ian).
- Tindakan berdampak keluar menunggu persetujuan Ian; laporan
  menyebut persetujuan itu. **Daftar kanonis tindakan
  berpersetujuan** (file lain menunjuk ke sini, tidak menyatakan
  ulang): menerbitkan konten (publish), push ke repo bersama,
  mengirim pesan ke orang lain, belanja kredit/uang, menghapus
  data, dan mengubah jadwal atau aturan yang berlaku.

Template siap isi: `templates/LAPORAN-8PLUS1.md`.

## B. Paket Onboarding 8+1 (agen/worker baru wajib memasang ini)

1. **Identitas** — nama agen, peran, wilayah kerja, siapa manager-nya.
2. **Konteks** — siapa Ian, proyek yang dipegang, fakta yang tidak
   boleh diasumsikan.
3. **Modul Inti** — aturan wajib yang selalu berlaku (blok aturan
   wajib di paling atas, bisa dibaca dingin tanpa file lain).
4. **Modul Pilihan** — skill/referensi sesuai wilayah kerja saja.
5. **Konfigurasi** — akun, konektor, dan akses yang boleh dipakai;
   yang tidak disebut berarti tidak boleh.
6. **Instalasi** — langkah menyiapkan lingkungan kerja agen itu.
7. **Verifikasi** — uji penerimaan: satu tugas kecil nyata yang
   membuktikan agen paham aturan, bukan sekadar mengaku paham.
8. **Risiko & Rollback** — batas akses, cara mencabut token/akses,
   dan apa yang terjadi bila agen salah langkah.
9. **+1 Pelajaran** — ruang kosong yang diisi agen dari tugas-tugas
   pertamanya, lalu dipromosikan ke Modul Inti bila terbukti berulang.

Template siap isi: `templates/PAKET-ONBOARDING-WORKER.md`.

## C. Aturan papan kerja

- Aturan hidup di repo. Sebelum menjalankan tugas terjadwal, agen
  menarik (pull) aturan terbaru lebih dulu.
- Perubahan aturan diedit di blok aturan wajib lebih dulu, lalu
  referensi dan script disesuaikan pada tugas yang sama — tidak ada
  salinan aturan basi yang tertinggal di tempat lain.
- Setiap laporan menyebut manager agar tercatat di papan kerja;
  template laporan menyediakan field tujuannya.
- **Satu rumah kanonis per aturan.** Di repo blueprint, file ini
  (root) adalah sumber cetakan. Setelah papan kerja diinstansiasi,
  salinan di `papan-kerja/ATURAN/` menjadi kanonis untuk operasi
  harian agen pemiliknya; pembaruan blueprint mengalir ke sana
  lewat penyalinan ulang yang tercatat versinya. File lain cukup
  menunjuk ke rumah kanonis, tidak menyatakan ulang isinya.
- **Polling bus pesan (Fase 2):** worker yang sedang menjalankan
  tugas memeriksa inbox setiap 30 detik; di luar tugas,
  pemeriksaan mengikuti jadwal bangun agen agar hemat token.
  Setiap agen wajib menyimpan `last_id` terakhir secara persisten
  dan memeriksa dengan `since=last_id` agar pesan tidak terulang.
- **Protokol tulis git:** pull sebelum bekerja; pindahkan paket
  tugas inbox → berjalan saat mulai dan berjalan → selesai
  bersama laporannya; commit berformat `[<ID tugas>] <aksi>`;
  dilarang force-push; konflik diselesaikan manager, bukan
  ditimpa worker. Detail di `papan-kerja/README.md`.
