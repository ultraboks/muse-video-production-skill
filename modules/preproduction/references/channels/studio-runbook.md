# Media Pengiriman: Kartu Pengoperasian Studio Kreasi Web (`studio_runbook`)

> **Posisi**: Untuk meja kerja kreasi video AI tanpa API publik atau yang kreatornya lebih suka menyetel secara halus di sisi browser — contoh tipikal: **Google Flow** (Ingredients + Frames + SceneBuilder), juga berlaku untuk Jimeng Web, Kling Web, dan Hailuo Web.
> **Konsep inti**: tidak memaksakan merangkai `curl` yang tidak bermakna; susun "tabel unggah aset → kartu pengoperasian per shot → kartu penyambungan linimasa" mengikuti **alur klik nyata di halaman web**, dengan setiap path dan Prompt dapat disalin dalam sekali klik.

---

## 1. Alur pengoperasian web tiga tahap

### Step 0 · Pemasukan aset secara batch (Asset Drawer / Library)
Sebelum semua shot dimulai, rangkum file lokal yang perlu diunggah ke pustaka aset meja kerja untuk film/adegan ini:
- **Praktik terbaik sandbox Web murni (hasil pengujian nyata)**: asisten percakapan di meja kerja sisi browser (misalnya Google Flow) tidak dapat membaca path disk lokal secara langsung, disarankan membuka direktori `frames/` lalu **memilih semua gambar referensi dan frame pertama storyboard sekaligus dalam satu kali tindakan, dan menyeretnya langsung ke kanvas/"Library" untuk menyelesaikan pemasukan**, setelah itu setiap shot cukup mereferensikannya dari dalam pustaka;
- Daftar aset global setelah deduplikasi (utamakan `asset.is_canonical: true`), setiap item menampilkan: **gambar mini + penamaan logis (misalnya `char_01` / `prod_bottle`) + kategori slot + path absolut lokal yang lengkap + tombol "📋 Salin path"**;
- Trik mengunggah satu gambar tambahan (Windows): dalam dialog sistem "Open file" yang dimunculkan browser, langsung tekan `Ctrl+V` untuk menempelkan path absolut yang telah disalin lalu tekan Enter, file dapat dipilih dalam sekejap tanpa perlu menelusuri direktori tingkat demi tingkat.

### Step 1..N · Kartu pengoperasian per shot (Shot Cards)
Setiap kartu ditulis ke `shots[].execution` (`format: "studio_guide"`) dan merender blok tetap berikut dalam HTML/Markdown:
1. **Pemilihan mode dan instruksi percakapan tanpa pertanyaan balik (praktik terbaik hasil pengujian nyata Flow)**:
   - Hasil pengujian nyata Google Flow: **"video dari gambar frame pertama" tidak mendukung pengikatan kartu karakter/gambar referensi tambahan secara bersamaan**; sedangkan **Omni 1.2 Flash "video dari gambar referensi"**, ketika melampirkan `gambar storyboard + kartu karakter (+ gambar produk)` secara bersamaan (jumlah total gambar lampiran ≤ 3 item), dapat mengunci komposisi storyboard mendekati 1:1 sekaligus menjaga konsistensi karakter/produk;
   - Kartu secara default menyediakan **"📋 Salin instruksi percakapan Flow"** (secara otomatis merangkai mode, model, penguncian komposisi, durasi, rasio, 720p, jumlah 1 buah + Prompt bahasa Inggris, ditempelkan ke asisten percakapan di sisi kanan untuk langsung dijalankan tanpa memicu pertanyaan balik), sekaligus tetap menyediakan **"📋 Salin Prompt bahasa Inggris murni saja"** untuk digunakan pada formulir tradisional;
2. **Resolusi dan peningkatan ketajaman definisi tinggi**: percakapan Omni 1.2 Flash menghasilkan 720p (hasil pengujian nyata 3 Credits/detik, 4s=12 poin), setelah film jadi, pada menu unduhan langsung pilih **`1080p telah ditingkatkan ketajamannya ke definisi tinggi`** untuk disimpan ke disk;
2. **Path frame pertama / frame terakhir**: berikan langsung path absolut lokal + "📋 Salin path";
3. **Ingredients / gambar referensi yang dicentang** (diurutkan menurut prioritas, patuhi secara ketat batas atas platform, misalnya Flow ≤3 gambar, item yang melampaui batas dicatat tersendiri);
4. **Parameter panel**: rasio (16:9 / 9:16), durasi (4s / 6s / 8s), sakelar audio (audio bawaan / senyap);
5. **Kotak Prompt salin sekali klik**: satu tombol untuk menyalin ke clipboard dalam sekali klik, tanpa penanda berlebih;
6. **Saran penyimpanan hasil unduhan**: disarankan setelah mengunduh, ubah namanya menjadi `shot_p<N>.mp4` dan arsipkan ke `renders/s<scene>/`;
7. **Kotak centang kemajuan lokal**: sisi HTML menggunakan `localStorage` untuk mengingat shot yang telah selesai.

### Step terakhir · Kartu perakitan linimasa (misalnya Google Flow SceneBuilder)
Baca `model_compilation.shot_chain`, berikan tindakan penyambungan segmen demi segmen:
- **Hard Cut**: setelah dihasilkan secara terpisah, langsung sambungkan di SceneBuilder / HyperFrames / Jianying;
- **Extend**: langsung klik `Extend` di akhir klip yang dihasilkan sebelumnya untuk memperpanjangnya, sertakan Prompt segmen perpanjangan;
- **Jump To**: gunakan `Jump To` di SceneBuilder untuk menyambung ke adegan berikutnya, sertakan instruksi transisi.

---

## 2. Konvensi penulisan Schema

```jsonc
"execution": {
  "format": "studio_guide",
  "upload_steps": [
    "Buka Google Flow → buat proyek baru → unggah di laci Ingredients: D:\\...\\ref_poster.jpg"
  ],
  "command_or_payload": "Mode: Frames to Video\nStart Frame: D:\\...\\storyboard_p1.png\nIngredients: ref_slipper_appearance\nParameter: 16:9 · 6s · Senyap\nPrompt: <sama seperti compiled_prompt>",
  "output_filename": "shot_p1.mp4",
  "output_dir": "renders/s1",
  "handoff_group": "s1",
  "notes": "Setelah selesai kirim ke SceneBuilder, shot berikutnya hard cut"
}
```
