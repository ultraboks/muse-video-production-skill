# Standar Dialog

## Default bahasa dialog (edisi gabungan)
- Bahasa dan aksen dialog mengikuti permintaan user pada proyek tersebut. Jangan memakai default dialog Mandarin aksen Taiwan dari penulis skill.
- Bila user belum menentukan bahasa dialog dan hal itu memengaruhi hasil, tanyakan atau nyatakan asumsi bahasa yang dipakai sebelum generate.
- Tulis bahasa/aksen dialog secara eksplisit sebagai bagian terpisah di prompt.

## Cara menulis dialog
- Dialog ditandai tanda kutip, nada disebutkan: `dia berkata pelan: "...kok baru pulang sekarang." akhir kalimat naik dan melunak`
- Sebutkan syarat sinkronisasi bibir: `(suara sinkron dengan gambar, gerakan bibir selaras dialog, tanpa teks overlay)`
- Kata nada dijelaskan terpisah: `nada santai tenang, seperti bicara ke teman, tanpa penekanan berlebihan, tanpa akting`

## Pernyataan titik buta
- Saya tidak bisa mendengar audio: apakah dialog terucap benar, aksennya tepat, suara lingkungannya cocok, **wajib diverifikasi akhir oleh user**.
- Saat penyerahan, cantumkan eksplisit "audio menunggu verifikasi", jangan ambigu.
