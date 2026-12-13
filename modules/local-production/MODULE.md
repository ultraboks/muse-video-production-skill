# Modul Produksi Lokal

> Catatan integrasi: modul ini adalah cabang eksekusi lokal dari router
> `muse_video_production`. Ia dipakai pada tahap 6 urutan produksi ketika
> video dirakit dengan kode di mesin sendiri, bukan digenerate model video
> AI. Aturan gate dan QC mengikuti `references/quality-gates.md` di root
> skill. Materi format diadaptasi dari bungrahman/muse-video-skills (MIT);
> lihat `THIRD_PARTY_NOTICES.md` dan `LICENSE` di folder ini.

## Kapan memakai cabang lokal

- Model video AI tidak tersedia, terlalu mahal, atau hasilnya harus
  terkendali persis (teks, diagram, karakter terkunci).
- Formatnya memang berbasis gambar garis, tipografi, atau diagram.
- Produksi berulang/serial yang butuh konsistensi karakter dan ritme
  harian dengan biaya render nol.

## Format yang tersedia

| Format | File | Cocok untuk |
| --- | --- | --- |
| Stickman line art | `stickman.md` | Cerita, edukasi, komedi, horor ringan vertikal |
| Motion graphics | `motion-graphics.md` | Explainer, promo, diagram animasi |
| Overlay hidup | `hidup-overlay.md` | Lapisan kehidupan untuk semua format |
| Animasi karakter 2D berbasis aset | `character-rig.md` | Animasi 2D rapi/halus: sprite sheet aset + rig gerak |
| Scaffold kode render | `scaffold/` | Mesin starter PIL/ffmpeg: spec JSON → MP4 + contact sheet QC |

## Pola render bersama

Detail di `render-patterns.md`. Ringkasnya: gambar frame dengan kode
(Canvas/SVG/PIL), animasikan secara prosedural per frame, rakit dengan
ffmpeg, VO dan subtitle sebagai lapisan terpisah. Semua teks yang harus
akurat (nama, tautan, angka) digambar oleh kode, bukan diminta ke model.
