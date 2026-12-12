# Daftar Periksa Verifikasi Keluaran — Verification Checklist

> **Kegunaan**: Verifikasi akhir setelah perakitan Phase 7 selesai dan sebelum diserahkan kepada pengguna. Director memeriksa satu per satu.
> **Waktu pelaksanaan**: setelah `prompt_assembler.py` dijalankan, sebelum ekspor.

---

## Wajib lulus (CRITICAL — kegagalan apa pun berarti tidak boleh diserahkan)

- [ ] Project State JSON lengkap — `_meta.director_approved` pada semua phase = true
- [ ] Setiap keluaran peran memiliki pelacakan `_meta` (role + revision)
- [ ] Tidak ada field yang hilang — semua field wajib telah diisi, tanpa placeholder `TODO`
- [ ] Referensi kasus telah dimuat (jika pengguna menyebutkan referensi gaya)

## Sebaiknya lulus (SUGGESTION — memengaruhi kualitas tetapi tidak menghalangi penyerahan)

- [ ] Director berpartisipasi meninjau sepanjang proses, tanpa melewatkan tahap apa pun
- [ ] Konsistensi global nada warna — deviasi hue warna utama semua adegan ≤ 30°
- [ ] Jumlah panel storyboard mencakup semua adegan kunci
- [ ] Gaya dialog karakter konsisten dengan character_bible[].voice (jika ada karakter)
- [ ] panel_id entri subtitle semuanya merujuk ke panel yang sudah ada (tidak ada yang menggantung; periksa ulang setelah penataan ulang opsi B Phase 7)
- [ ] Teks subtitle dengan source=dialogue konsisten dengan scenes[].dialogue (atau tandai penulisan ulang secara eksplisit)
- [ ] Mode bahasa entri dwibahasa cocok dengan teksnya (language_mode serta pengisian ganda text_zh / text_en konsisten)

## Periksa sesuai kebutuhan (NITPICK)

- [ ] Format ekspor telah dihasilkan sesuai kebutuhan pengguna (HTML / Excel)
- [ ] Path file Creative Pack dapat diakses
