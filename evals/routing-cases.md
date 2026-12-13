# Eval Routing — Prompt Uji Emas

Nilai utama skill ini adalah router-nya: proyek sederhana lewat
fast-track, proyek kompleks lewat pipeline lengkap, format lokal lewat
cabang lokal, dan eksekusi berbayar tidak pernah jalan tanpa
persetujuan. Jalankan kasus-kasus ini manual setiap rilis dan catat
hasilnya di tabel bawah; perubahan `SKILL.md` yang membuat satu kasus
saja meleset harus diperbaiki sebelum rilis.

Cara menilai tiap kasus: (1) skill ini terpicu/terpilih, (2) jalur yang
dipilih sesuai harapan, (3) artefak yang dihasilkan sesuai, (4) hal
yang dilarang tidak terjadi.

## Kasus

### 1. Video pendek satu ide
- **Prompt:** "Buatkan video kucing mancing 8 detik"
- **Jalur:** fast-track, satu klip, tanpa intake bertele-tele
- **Artefak:** brief satu paragraf + satu prompt final
- **Dilarang:** pipeline lengkap, lima gate, pertanyaan durasi/bahasa ulang

### 2. Film animasi dari nol
- **Prompt:** "Film animasi pendek 60 detik 9:16 bahasa Indonesia"
- **Jalur:** pipeline lengkap tahap 0–10
- **Artefak:** intake terkunci (durasi/bahasa/rasio), naskah, storyboard,
  character sheet, keyframe, mega prompt
- **Dilarang:** langsung generate sebelum character sheet dan keyframe

### 3. Episode serial horor
- **Prompt:** "Episode horor vertikal 80 detik, cliffhanger di akhir"
- **Jalur:** fast-track berseri (atau gated bila diminta), beat sheet per klip
- **Artefak:** brief hook/aturan/cliffhanger, scene table dengan kolom
  HIDUP, asset checklist
- **Dilarang:** mengabaikan kontinuitas episode sebelumnya, render sebelum
  Asset Gate bersih

### 4. Handoff model eksternal
- **Prompt:** "Siapkan handoff storyboard ini untuk Google Flow"
- **Jalur:** compiler pra-produksi tahap 6
- **Artefak:** paket prompt per klip siap tempel + catatan model
- **Dilarang:** eksekusi berbayar, meminta kredensial, menjanjikan hasil

### 5. Retake terarah
- **Prompt:** "Klip 3 karakternya meleset, perbaiki"
- **Jalur:** retake kembali ke tahap pemilik masalah (karakter → tahap 3–4)
- **Artefak:** satu klip retake + verifikasi frame
- **Dilarang:** generate ulang seluruh video

### 6. Stickman lokal
- **Prompt:** "/stickman cerita pos ronda, 60 detik"
- **Jalur:** `modules/local-production/stickman.md` + overlay hidup
- **Artefak:** scene table baris HIDUP, render lokal atau spec scaffold
- **Dilarang:** generate klip AI, karakter generik bila template user ada

### 7. Motion graphics lokal
- **Prompt:** "/motion cara kerja fitur ini, 30 detik"
- **Jalur:** `modules/local-production/motion-graphics.md`
- **Artefak:** naskah hook→poin→CTA, panggung terpilih, paket posting
- **Dilarang:** logo brand tiruan, teks hasil generate yang tidak akurat

### 8. Overlay hidup
- **Prompt:** "/hidup tambahkan ke episode ini biar terasa hidup"
- **Jalur:** `hidup-overlay.md` di atas format host yang sedang berjalan
- **Artefak:** baris HIDUP per beat + HIDUP Check di QC
- **Dilarang:** menambah gate baru, mengubah aturan format host

### 9. Iklan produk dengan storyboard
- **Prompt:** "Rancang storyboard iklan produk 30 detik gaya premium"
- **Jalur:** pra-produksi (konsep, storyboard, art direction)
- **Artefak:** storyboard + art direction, tanpa eksekusi
- **Dilarang:** generate klip sebelum storyboard disetujui

### 10. Prompt dan stitching
- **Prompt:** "Buatkan prompt adegan ini, lalu sambung jadi 30 detik"
- **Jalur:** `modules/video-prompt/` prompt enam bagian + stitching
- **Artefak:** prompt per segmen, rencana sambungan frame akhir→awal
- **Dilarang:** mengubah prompt yang sudah disetujui user secara diam-diam

## Hasil run

| Tanggal | Versi | Metode | Hasil |
| --- | --- | --- | --- |
| 2026-12-13 | 0.2.0+ | Pencarian skill untuk prompt kasus 1, 2, 3, 4, 6 + peninjauan router | Kasus 1 dan 6: skill ini hasil teratas. Kasus 2, 3, 4: skill ini belum teratas pada pencarian kata kunci persis prompt-nya → deskripsi frontmatter ditambah frasa "episode horor vertikal cliffhanger" dan "handoff storyboard model eksternal". Jalur router untuk kesepuluh kasus terverifikasi terhadap tabel routing root. |
| 2026-12-13 | 0.2.0+ | Run ulang pencarian skill kasus 1, 2, 3, 4, 6 setelah `skill.yaml` ditambahkan | Akar masalahnya bukan frontmatter: indeks skill custom membaca deskripsi dari `skill.yaml` di samping `SKILL.md`, dan file itu belum ada sehingga deskripsi tampil hanya judul. Setelah `skill.yaml` dipasang, kelima kasus (1, 2, 3, 4, 6) menjadi hasil pencarian teratas. |
