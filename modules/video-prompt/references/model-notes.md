# Batas Kemampuan Muse Video Bawaan (uji nyata 2026-10-05)

## Batasan keras
- Satu klip sekitar 10 detik, durasi tidak bisa dikontrol. User minta 15/30 detik → wajib generate per segmen lalu di-stitching.
- Input teks murni atau urutan gambar-teks; **tidak menerima input audio**. "Pakai lagu ini" / "pasangkan audio ini" tidak bisa.
- Punya efek suara sintesis bawaan; suasana bisa dideskripsikan dengan teks ("suara angin di atap", "dengung AC yang tenang"), model akan memasangkannya.
- Rasio aspek: deklarasikan 16:9 / 9:16 di prompt, model kurang lebih mematuhi (metro 9:16 ✓, mahjong 16:9 ✓).

## Gambar referensi
- Sebelum mengirim gambar, pastikan file-nya ada; `/tmp` bersifat sementara dan bisa dibersihkan, buat ulang sebelum mengirim.
- **Nama file wajib ASCII**: nama file berbahasa Mandarin ditolak unggah oleh upstream dengan 400 (uji nyata 2026-10-05: gambar yang sama diganti nama Inggris lalu lolos).
- Di prompt, masukkan berurutan dengan `{kind: image}` + `{kind: text}`; gambar di depan, teks di belakang.

## Konsistensi
- `resume_from_snapshot_id` bisa menyambung konteks generate yang sama, dipakai untuk menjaga koherensi film panjang multi-segmen.
- Face-lock tokoh video bawaan lemah: meski ditambah instruksi face-lock kuat eksplisit, tokoh gambar referensi tetap bisa tidak mirip (eksperimen Yiqing).
- Butuh face-lock → jalurnya Seedance pihak ketiga, skill ini tidak menjanjikan.

## Titik buta saya (wajib beri tahu user)
- Saya tidak bisa menonton hasil akhir, hanya bisa memeriksa lewat ekstraksi frame; tidak bisa mendengar audio, dialog/aksen/efek suara wajib diverifikasi akhir oleh user.
- Koherensi gerak (lompatan frame aksi, deformasi bilah pedang, dsb.) hanya sebagian terdeteksi lewat ekstraksi frame, akhirnya bergantung pada user menonton filmnya.
