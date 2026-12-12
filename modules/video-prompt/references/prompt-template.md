# Template Prompt Enam Bagian

> Gagasannya meminjam six-part prompt dari LuoJiangYong/muse-video-skill, field-nya ditulis ulang mengikuti workflow ini.
> Setelah ditulis, serahkan ke user untuk difinalkan; versi final dimasukkan apa adanya ke `media.generate_video`.

## Template umum

```
[durasi/rasio aspek] [adegan satu kalimat]
Tokoh: usia / jenis kelamin / ciri penampilan / pakaian / gaya rambut (presisi sampai warna dan model)
Adegan: lokasi / waktu / pencahayaan / suasana
Cerita/beat (dengan linimasa):
  0-2 detik: ...
  2-5 detik: ...
Bahasa kamera: posisi kamera / gerakan kamera / ukuran shot / handheld atau stabil / gerakan kamera yang dilarang
Suara: suara lingkungan / foley / dialog (sebutkan)
Bahasa dialog: (default Mandarin aksen Taiwan, lihat dialogue.md; hapus bila tanpa dialog)
Keterangan gambar referensi: (hanya referensikan bagian mana dari tokoh/pakaian/adegan; nama file wajib ASCII)
Batasan: jangan ... (daftar larangan satu per satu: tembus objek, deformasi, kulit terlalu halus, konten tertentu, dsb.)
```

## Template varian

### POV gaya hidup
- Deklarasi pembuka: `Sepanjang video ketat orang pertama: kamera adalah mata (pacar/teman), orangnya sendiri tidak pernah masuk frame, hanya tangan atau lengan bawah yang sesekali boleh muncul di tepi frame.`
- Bila perlu "orangnya dilarang masuk frame", tulis sebagai batasan kuat dan jadikan paragraf tersendiri; batasan lemah akan diabaikan model (eksperimen atap 2026-10-05: di bawah batasan lemah bahu pacar masuk frame dalam area besar).

### Talking-head
- Tokoh menghadap kamera, pandangan ke kamera; sebutkan "bukan selfie, kamera/ponsel tidak muncul dalam frame".
- Dialog ditandai tanda kutip, sebutkan nada, akhir kalimat, dan syarat sinkronisasi bibir.

### Film panjang multi-segmen (>10 detik)
- Tiap segmen satu prompt mandiri, di awal segmen deklarasikan: `Segmen ini adalah segmen ke-N dari film pendek 30 detik (detik X-Y), melanjutkan tokoh/adegan/pencahayaan/tekstur yang sama dari segmen sebelumnya, pakaian, gaya rambut, dan wajah tokoh dijaga persis sama.`
- Tiap segmen hanya menulis 2-3 shot segmen itu, jangan menulis seluruh film.
- Saat generate, sambung dengan `resume_from_snapshot_id` segmen sebelumnya.

## Disiplin penulisan
- Deskripsi tokoh **dipakai ulang kata per kata** di semua segmen film; menulis ulang adalah pemicu utama wajah berubah.
- Linimasa ditulis per segmen 10 detik, jangan menulis sumbu panjang 15/30 detik (model akan mengompresnya).
- Daftar batasan lebih baik kebanyakan daripada kurang; item yang pernah gagal (tembus objek, masuk frame, kulit terlalu halus) cantumkan eksplisit.
