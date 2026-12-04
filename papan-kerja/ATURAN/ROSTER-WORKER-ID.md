# Roster Worker — Adaptasi untuk Ian

Kasus asli membagi worker per akun sosmed klien. Beban Ian berbeda:
studio motion, klip khotbah, animasi Pink Wisdom, listening, dan
perkakas multi-akun. Jadi worker dibagi per fungsi/proyek.

Prinsip: mulai kecil. Tiga sampai empat worker yang benar-benar
terpakai lebih baik daripada sepuluh yang hanya memeriksa inbox.

## Lapis atas

- **Manager — Cosmo.** Ide, arahan kreatif, mockup/preview,
  perencanaan, pembagian paket tugas, verifikasi laporan 8+1,
  ringkasan ke Ian. Tidak memegang akses infrastruktur langsung
  untuk tindakan berisiko; meminta lewat gatekeeper.
- **Gatekeeper — Hermes di T480.** Menjaga akses ke laptop dan Box,
  menjalankan pekerjaan infrastruktur, antrean persetujuan,
  pencabutan token worker. Punya memori jangka panjang tentang Ian
  agar konteks tidak hilang saat manager berganti sesi.

## Worker fase awal (3–4)

1. **Worker-Clipper** — Clip Factory: memilih potongan khotbah,
   montage bilingual, render lewat Box, laporan dengan bukti durasi
   dan cek frame. Aturan montage wajib Ian melekat di paket
   onboarding-nya.
2. **Worker-HyperFrames** — Reels explainer portrait, kinetic
   typography, film kode (lemo-opuscar). Wajib preview pendek
   sebelum render penuh.
3. **Worker-Listening** — social listening harian AI dan motor
   listrik, digest ke Google Docs, sintesis mingguan. Sudah punya
   jadwal berjalan; worker ini mengambil alih ritmenya.
4. **Worker-Build** — repo review, build di laptop lewat Tailscale,
   perkakas multi-akun, uji Forma dan sejenisnya. Semua build
   dilaporkan dengan ukuran file dan hash.

## Worker fase lanjut (bila beban membuktikan perlu)

5. **Worker-PinkWisdom** — episode animasi Python, sinkronisasi
   GitHub/Drive sesuai aturan proyeknya.
6. **Worker-Riset** — delegasi AI eksternal: analisis video/foto
   lewat Gemini web, penajaman copy, generasi video lewat Flow,
   riset desain paralel. Menghemat token manager untuk pekerjaan
   yang bisa dikerjakan layanan lain.
7. **Worker-Publikasi** — menyiapkan paket posting (hook, caption,
   bank balasan) dan, hanya dengan persetujuan Ian, menerbitkan.
   Tidak pernah publish tanpa kartu persetujuan.

## Cara worker bekerja

- Worker hanya bertindak dari paket tugas di papan kerja
  (`templates/TASK-PACKET.md`), bukan dari ingatan chat lama.
- Worker memeriksa inbox/mention secara berkala; tugas dirancang
  asinkron (paket lengkap di awal), bukan percakapan bolak-balik.
- Selesai atau terblokir → laporan 8+1 ke manager.
- Token worker dibatasi wilayahnya: worker listening tidak bisa
  memicu render, worker clipper tidak bisa publish, dan seterusnya.
