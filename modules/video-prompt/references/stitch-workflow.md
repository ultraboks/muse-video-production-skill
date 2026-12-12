# Workflow Generate per Segmen → Stitching → Verifikasi

## Pemecahan segmen
- Pecah mengikuti beat, tiap segmen ≤10 detik, tiap segmen 2-3 shot.
- Di awal prompt tiap segmen deklarasikan hubungan penyambungannya (lihat template multi-segmen di prompt-template.md).

## Generate
- Segmen 1 digenerate normal, catat `snapshot_id` yang dikembalikan.
- Segmen ke-N+1 masukkan `resume_from_snapshot_id = snapshot_id segmen ke-N`, jangan kirim ulang gambar referensi.
- Pastikan ukuran tiap segmen sama (cek width/height dengan ffprobe); bila tidak sama, jangan di-stitching.

## Stitching
```bash
cd <folder-eksperimen>
printf "file 'seg1.mp4'\nfile 'seg2.mp4'\nfile 'seg3.mp4'\n" > concat-list.txt
ffmpeg -y -loglevel error -f concat -safe 0 -i concat-list.txt -c copy <nama-hasil>-full.mp4
ffprobe -v error -show_entries stream=duration -of default=noprint_wrappers=1 <nama-hasil>-full.mp4
```
- Bila codec dan ukuran sama, `-c copy` melakukan stitching cepat lossless; bila ada segmen yang ukurannya beda, seragamkan dulu lewat transcode baru di-stitching.

## Verifikasi
- Tiap segmen ekstrak 3 frame dengan `bin/extract_frames.py <file-segmen> 3` untuk dilihat: apakah tokoh/pakaian/adegan masuk ke prompt.
- Seluruh film: ekstrak frame di tiap sambungan segmen ±1 detik dan tiap titik beat kunci: periksa wajah berganti, pakaian melompat, adegan terputus.
- Tulis kesimpulan: item yang masuk / item yang meleset / dugaan penyebab kemelesetan; audio dan detail gerak masukkan ke "menunggu verifikasi akhir user".

## Penyerahan
- File per segmen dipertahankan (user mungkin mau menonton satu segmen saja), hasil stitching adalah penyerahan utama.
- Letakkan seragam di `workspace/prompt-experiments/<tanggal>/`, penamaan: `<tema>-segN.mp4` / `<tema>-full.mp4`.
