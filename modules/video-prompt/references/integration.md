# Integrasi Rantai CueShot

Skill ini bersama dua skill CueShot buatan Mason membentuk rantai lengkap:

```
cinematic-shot-design (sebelum generate)
  adegan/emosi → pencocokan gaya sutradara → keputusan shot → prompt yang bisa dieksekusi
  (default satu shot; 2-3 shot hanya untuk rantai reveal-reaction-action, confrontation,
   pengungkapan lingkungan yang bermakna, perubahan lokasi/waktu)
        │
        ▼
muse-video-prompt-skill (saat generate) ← skill ini
  penempatan template enam bagian → media.generate_video → penyambungan snapshot multi-segmen → stitching ffmpeg
        │
        ▼
ai-director-video-review (setelah generate)
  tiga mode single / variants / sequence
  → pemeriksaan kelengkapan teknis + kontinuitas + jejak generate
  → kesimpulan rilis (ready / post_fix / regenerate_segment / reject)
  → rencana perbaikan minimal (dilokalisasi ke rentang waktu spesifik, mis. "generate ulang 00:04.2–00:05.8 dengan 00:03.2 sebagai referensi")
```

## Aturan penyambungan
- Prompt keluaran cinematic-shot-design ditempatkan ke field template enam bagian skill ini, baru diserahkan ke user untuk difinalkan.
- Saat review film, berikan prompt, storyboard, gambar referensi, dan niat kreatif bersama-sama ke ai-director-video-review, agar perubahan naratif yang disengaja tidak salah dinilai sebagai kesalahan kontinuitas.
- Bila kesimpulan perbaikan meminta "generate ulang sebagian", kembali ke langkah 3 skill ini, jalankan ulang hanya segmen itu (snapshot menyambung dari segmen sebelumnya).
- Observasi dan inferensi dipisahkan: yang tidak bisa dipastikan dalam laporan review tidak ditulis sebagai fakta, tandai menunggu konfirmasi.
