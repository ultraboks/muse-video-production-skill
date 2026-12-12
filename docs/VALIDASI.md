# Validasi Produksi Uji

Tiga produksi uji pendek dibuat untuk membuktikan cabang lokal skill ini
benar-benar bisa menyelesaikan video tanpa generate klip AI. Ketiganya
dirender lokal dengan PIL + ffmpeg, melewati scaffold proyek, Asset Gate,
scene table dengan kolom HIDUP, dan QC tiga lapis.

| Uji | Jalur | Hasil teknis | Yang dibuktikan |
| --- | --- | --- | --- |
| Stickman + overlay hidup | `local-production/stickman.md` + `hidup-overlay.md` | 12 dtk · 720×1280 · 24 fps · audio ada | Karakter terkunci berjalan, napas/kedip, awan dan daun ambient, prop kopi ber-uap yang keadaannya bertahan, satu ide per adegan |
| Motion graphics | `local-production/motion-graphics.md` | 12 dtk · 720×1280 · 24 fps · audio ada | Kinetic typography per kata, kartu pipeline stagger dengan centang berurutan, jendela kode diketik, stempel MIT, presenter aksen dengan motion offset |
| Serial horor fast-track | Fast-track + overlay hidup | 12 dtk · 720×1280 · 24 fps · audio ada | Aturan satu kalimat, ketukan bertahap, hujan dan lampu ambient, lalu still-lock hening sebelum reveal |

## QC yang dijalankan

- **Teknis:** ffprobe memastikan durasi 12,0 detik, 720×1280, 24 fps, dan
  stream audio pada ketiga file.
- **Visual:** poster frame tiap uji dilihat pada ukuran penuh. QC visual
  menangkap dan memperbaiki tiga cacat sebelum lolos: kartu menimpa
  karakter, teks kartu terpotong tepi, dan kaki karakter terlepas dari
  torso.
- **Tontonan/HIDUP:** tidak ada rentang mati di luar still-lock horor yang
  disengaja; ambient berhenti tepat pada beat hening; prop tidak reset.

## Bukti scaffold render (Issue 14)

Scaffold di `modules/local-production/scaffold/` dibuktikan dengan
menyalinnya ke folder proyek terpisah dan merender
`scene-spec.example.json` apa adanya: estimator mencetak 14,0 detik ·
336 frame · ±9 detik render; mode preview menghasilkan MP4 360×640
dalam 4,6 detik; render penuh menghasilkan MP4 720×1280, 14,0 detik,
stream audio ada, dalam 10,5 detik — dekat dengan estimasi. Contact
sheet QC dari ketiga scene (stickman, motion, horor) diperiksa visual
dan bersih dari tumpang tindih.

## Batas jujur uji ini

- Uji ini membuktikan jalur render dan gate-nya, bukan kualitas produksi
  final: narasi suara tidak dipakai (audio sintesis nada/bed saja) dan
  resolusi uji 720×1280, bukan master 1080×1920.
- Cabang model AI (generate/stitching) tidak diuji di sini karena generate
  video tidak tersedia untuk akun pembuat; jalur prompt dan handoff
  eksternal tetap terdokumentasi di modulnya.
