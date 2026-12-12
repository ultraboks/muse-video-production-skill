---
name: "muse-video-prompt-skill"
description: "Prompt engineering workflow skill for Muse built-in video generation (Muse Video): six-part prompt templates → generation → multi-segment stitching → frame verification. Gunakan untuk prompt video AI, membuat/generate video, menyambung klip multi-segmen, konsistensi karakter, dan verifikasi frame. Praktik prompt video bawaan Muse: tulis prompt → generate → sambung jadi video panjang → verifikasi frame, satu alur utuh."
---

# Muse Video Studio — Alur Kerja Praktik Video Bawaan

> **Catatan integrasi (edisi gabungan):** modul ini memegang format prompt
> tahap 5, eksekusi klip tahap 6, verifikasi/retake tahap 7, dan teknik
> stitching tahap 9 dalam urutan produksi di
> `../../references/production-sequence.md`. Karakter, keyframe, dan beat
> datang terkunci dari modul pra-produksi/animasi; modul ini tidak mengubah
> cerita atau desain karakter, hanya menerjemahkannya menjadi prompt yang
> bisa dieksekusi dan memeriksa hasilnya.

## Tujuan
Alur utuh video bawaan Muse (Muse Video) dari prompt sampai hasil akhir: menulis prompt, generate, menyambung video panjang per segmen, dan verifikasi frame. Tidak menjanjikan face-lock; kebutuhan face-lock diarahkan ke Seedance pihak ketiga.

## Alur Kerja
1. **Desain shot** (upstream opsional): untuk shot yang kompleks, gunakan dulu `cinematic-shot-design` untuk pencocokan gaya sutradara dan keputusan shot; prompt yang bisa dieksekusi dari outputnya langsung menjadi bahan prompt alur ini. Kebutuhan sederhana boleh melewati langkah ini.
2. **Tulis prompt**: tulis mengikuti template enam bagian di `references/prompt-template.md`; output cinematic-shot-design ditempatkan sesuai field template. Setelah user menetapkan versi final, kirim apa adanya ke `media.generate_video`, jangan menulis ulang atau mengembangkan sendiri. Bahasa dialog mengikuti permintaan user; jangan terapkan default bahasa/aksen dari penulis skill. Ketentuan dialog ada di `references/dialogue.md`.
3. **Generate**: utamakan teks murni; bila memakai gambar referensi, pastikan dulu file-nya ada dan nama file-nya ASCII (nama file beraksara Mandarin akan ditolak upstream dengan error 400 saat diunggah). Batas kemampuan lihat `references/model-notes.md`.
4. **Video panjang (>10 detik)**: pecah mengikuti beat menjadi beberapa segmen, tiap segmen satu prompt tersendiri; segmen berikutnya melanjutkan dari `resume_from_snapshot_id` segmen sebelumnya agar karakter dan adegan tetap berkesinambungan; terakhir sambung dengan ffmpeg. Lihat `references/stitch-workflow.md`.
5. **Verifikasi**: tiap segmen diperiksa sendiri dengan mengekstrak frame memakai `bin/extract_frames.py` (script hanya memanggil ffprobe/ffmpeg lokal, tidak mengakses jaringan dan tidak membaca kredensial; bila tidak ingin menjalankan script, ekstrak frame manual mengikuti template); review resmi memakai `ai-director-video-review` (tiga mode: satu video/beberapa versi/shot berurutan, rantai bukti + kesimpulan rilis empat tingkat + perbaikan minimal). Audio, gerakan bibir, dan kesinambungan gerak tidak bisa saya lihat/dengar, jadi harus dinyatakan terus terang dan diserahkan ke user untuk pemeriksaan akhir.
6. **Dokumentasi**: setiap eksperimen ditulis menjadi satu kartu kasus di `references/cases/` (poin penting prompt, hasil, penyimpangan, pelajaran).

## Skill Terkait
- Upstream (sebelum generate): `cinematic-shot-design` —— desain shot sinematik dan pencocokan gaya sutradara, menghasilkan prompt yang bisa dieksekusi.
- Downstream (setelah generate): `ai-director-video-review` —— review ala sutradara AI: kelengkapan teknis, kontinuitas, pemeriksaan jejak hasil generate, menghasilkan kesimpulan rilis dan rencana perbaikan.
- Kedua skill terkait di atas bersifat opsional dan hanya dipakai bila benar-benar terpasang/tersedia; jangan mengklaim sudah memakainya bila tidak ada.
- Rantai alurnya lihat `references/integration.md`.

## Kontrak Output
- File video hasil akhir (`workspace/prompt-experiments/<tanggal>/`); untuk video panjang, sampaikan juga versi sambungannya dan pertahankan file per segmen.
- Kesimpulan pemeriksaan frame: bagian mana yang sesuai prompt, bagian mana yang menyimpang, dan dugaan penyebab penyimpangannya.
- Sebutkan dengan jelas item yang perlu diperiksa akhir oleh user (audio, gerakan bibir, detail gerak), jangan samar.

## Aturan Operasional
1. Balas dalam bahasa yang dipakai user. Bila user berbahasa Indonesia, gunakan Bahasa Indonesia santai kecuali diminta lain. (Aturan asli skill upstream yang mewajibkan Bahasa Mandarin sederhana tidak diterapkan di edisi gabungan ini.)
2. Prompt mengikuti versi final dari user; versi yang saya tulis ditunjukkan dulu ke user, dan baru dijalankan setelah dikonfirmasi.
3. Jangan menjanjikan face-lock karakter dan jangan menjamin gambar referensi pasti mirip — ini batas kemampuan model (lihat `references/consistency.md`), sampaikan sebelum mulai bekerja.
4. Satu klip 10 detik adalah batas keras; bila user ingin lebih panjang, proaktif tawarkan skema penyambungan per segmen, jangan hanya memberikan satu klip 10 detik.
5. Gambar referensi hanya dikirim dengan nama file ASCII; `/tmp` bersifat sementara, pastikan file-nya ada sebelum mengirim gambar.
6. Setiap hasil generate wajib diperiksa frame-nya sebelum diserahkan; video yang belum dilihat jangan dibilang "tidak ada masalah".
7. Dalam keadaan apa pun jangan mengarang detail gambar/suara — yang belum diverifikasi katakan belum diverifikasi.
