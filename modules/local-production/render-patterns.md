# Pola Render Lokal

Pola yang sudah terbukti di produksi proyek ini untuk cabang lokal.

## Stack default

1. **Gambar frame dengan kode** — PIL, Canvas, atau SVG terparameterisasi
   (pose, ekspresi, kontak properti sebagai parameter).
2. **Animasi prosedural per frame** — posisi, skala kamera, dan keadaan
   elemen adalah fungsi waktu dengan easing; render frame PNG bernomor.
3. **Rakit dengan ffmpeg** — frame menjadi video, VO/musik/SFX dimix,
   subtitle dibakar atau dilampirkan, verifikasi dengan ffprobe.

Remotion adalah opsi bila proyek memang membutuhkannya; periksa
ketentuan lisensinya sebelum menjadikannya stack utama. Jalur
PIL/Canvas + ffmpeg adalah default tanpa instalasi berat.

## Aturan render

- Master vertikal 1080×1920 (atau 720×1280 untuk file ringan), 24–30
  fps, H.264 + AAC. Verifikasi ffprobe sebelum delivery.
- Render preview ringan terpisah dari file final bila file final besar,
  agar mudah dicek di chat; isi keduanya sama.
- Teks akurat (nama, tautan, angka, kode) digambar oleh kode dengan font
  berlisensi bebas; cek glyph sebelum encode.
- Zona teks dan zona karakter dipisah agar label tidak tertutup figur.
  Satu ide per adegan; elemen muncul berurutan lalu ditahan terbaca.
- Simpan script render, aset, dan file segmen di folder proyek agar
  revisi hanya merender ulang shot yang berubah.
- Scaffold siap jalan ada di `scaffold/`: salin foldernya ke proyek,
tulis scene spec JSON (stickman/motion/horror), lalu
`python3 render.py scene-spec.json --preview` sebagai gate sebelum
render penuh. Estimator waktu, mode preview ≤20 detik, verifikasi
ffprobe, dan contact sheet QC sudah termasuk.

Asset Gate tetap berlaku: semua aset wajib ada dan terverifikasi
  still-nya sebelum render dimulai.
