# Paket Tugas

- **ID tugas:** T-YYYYMMDD-<nomor>
- **Dari:** manager
- **Untuk:** <worker>
- **Prioritas:** biasa / mendesak (dengan alasan)
- **Tenggat:** <tanggal jam WIB, bila ada>

## Hasil yang diminta

<Satu paragraf: keluaran akhir yang bisa diperiksa, bukan aktivitas.>

## Konteks

- <Fakta dan file sumber yang relevan, tautan/path persis.>
- <Aturan proyek yang berlaku untuk tugas ini.>

## Batasan

- Boleh: <tindakan yang diizinkan tanpa bertanya lagi>
- Tidak boleh: <tindakan terlarang untuk tugas ini>
- Butuh persetujuan Ian dulu: <publish/push/belanja/hapus, bila relevan>

## Kriteria selesai

- [ ] <Bukti terukur 1, mis. file MP4 1080x1920 durasi 60-70 dtk>
- [ ] <Bukti terukur 2>
- [ ] Laporan 8+1 terkirim ke manager

## Langkah worker (wajib, urut)

1. Pull repo papan kerja; baca aturan terbaru di `ATURAN/`.
2. Pindahkan paket ini dari `tugas/inbox/` ke `tugas/berjalan/`,
   commit `[<ID tugas>] mulai`.
3. Kerjakan dalam batas paket ini.
4. Tulis laporan 8+1 ke `laporan/<ID tugas>-LAPORAN.md` dengan
   field Kepada: manager.
5. Pindahkan paket ke `tugas/selesai/`, commit
   `[<ID tugas>] laporan`. Dilarang force-push; konflik
   diselesaikan manager.

## Bila terblokir

Kirim laporan 8+1 dengan status terblokir: apa yang menghalangi,
apa yang sudah dicoba, dan keputusan apa yang dibutuhkan.
Jangan berhenti diam-diam.
