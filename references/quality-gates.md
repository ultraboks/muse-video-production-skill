# Fondasi Kualitas: Gate, Asset Gate, dan QC Tiga Lapis

Dokumen ini mengadaptasi sistem kualitas dari
[bungrahman/muse-video-skills](https://github.com/bungrahman/muse-video-skills)
(MIT; lihat `THIRD_PARTY_NOTICES.md`) ke urutan produksi proyek ini.
Tujuannya sederhana: kegagalan ditemukan sebelum render mahal, bukan
sesudahnya.

## Lima gate mode gated

Gate berjalan berurutan. Pekerjaan tahap berikutnya tidak dimulai sebelum
gate tahap ini lolos. User menjawab dengan salah satu status:

- **APPROVE** — lanjut ke tahap berikutnya.
- **REVISE** — ubah paket gate yang sama, lalu presentasikan ulang.
- **REGENERATE** — buat ulang paket gate yang sama dari awal.

| Gate | Isi paket yang dipresentasikan | Lolos bila |
| --- | --- | --- |
| G1 Brief & konsep | Brief: tujuan, penonton, durasi, rasio, bahasa, gaya, output akhir; logline/konsep | Kunci produksi tidak ada yang ambigu |
| G2 Naskah & storyboard | Naskah/beat, shot list atau scene table, art direction | Setiap beat punya visual, kamera, audio, durasi |
| G3 Karakter & keyframe | Character sheet, keyframe per adegan, **gambar storyboard** (bukan hanya tabel), `ASSET_CHECKLIST.md` | Semua aset wajib ada dan terverifikasi still-nya |
| G4 Prompt final & estimasi biaya | Prompt final atau spesifikasi render lokal per segmen + estimasi biaya dari `model-matrix.md` (klip × biaya/klip + retake 30%, dengan tanggal verifikasi) | Aksi masuk akal, referensi terurut, biaya disetujui bila berbayar |
| G5 QC final & delivery | MP4 final, frame cek, catatan QC tiga lapis, paket posting | Kekurangan dinyatakan dan diterima atau dijadwalkan retake |

Aturan keras: **generate berbayar tidak pernah dimulai sebelum G4
disetujui**, termasuk estimasi biayanya. REVISE dan REGENERATE mengulang
gate yang sama; gate tidak dilompati karena jadwal mepet.

Mode gated dipakai bila durasi target di atas ±90 detik, lebih dari 6
adegan/klip, ada generate model eksternal berbayar, proyek
klien/berbayar, atau user memintanya. Di luar itu fast-track adalah
default dan proyek sederhana tetap secepat sebelumnya.

## Gate terkompresi untuk fast-track

Episode harian dan revisi cepat tidak wajib berhenti lima kali. Gate
dipadatkan menjadi dua titik persetujuan:

1. **Sebelum produksi** — brief + scene table ringkas + asset checklist
   dipresentasikan dalam satu pesan.
2. **Sebelum delivery** — hasil final + catatan QC.

Yang tidak boleh dikompresi hilang: **Asset Gate** dan **QC final**.
Memadatkan gate berarti menggabungkan presentasinya, bukan melewati
pemeriksaannya. Bila user sudah menyetujui pola berulang (mis. format
episode serial yang sama), persetujuan pola itu berlaku sampai user
mengubahnya; penyimpangan dari pola tetap dilaporkan.

## Intake berkode

Pilihan yang berulang ditawarkan sebagai checklist berkode dengan
rekomendasi agent ter-cek (✓) lebih dulu, supaya user bisa menjawab
singkat: `1A 2B 3D`, atau **"gas"** untuk semua rekomendasi. Jawaban
bahasa natural tetap diterima dan yang tidak disebut memakai
rekomendasi. Format umum dan contohnya ada di root `SKILL.md`; modul
stickman dan motion graphics punya varian spesifiknya. Pilihan yang
sudah disetujui tidak diubah diam-diam di tengah produksi.

## Asset Gate

Sebelum scene table final dan sebelum render apa pun, buat
`ASSET_CHECKLIST.md` yang mendaftar setiap aset yang dibutuhkan:
karakter, kostum, properti kunci, background, font, musik, SFX, suara,
dan referensi visual.

Aturan:

- Setiap aset ditandai **ada** atau **belum ada**, beserta lokasinya.
- Aset yang belum ada dibuat lebih dulu, lalu diverifikasi dengan melihat
  hasil still-nya (read-back) sebelum dipakai di render.
- Render tidak dimulai selama ada aset wajib yang belum ada. Kegagalan
  "sudah render, ternyata aset X tidak ada" adalah kegagalan proses,
  bukan nasib.
- Aset karakter memakai karakter terkunci proyek; jangan mengganti
  karakter di tengah produksi tanpa persetujuan.

## Isaac Check — anti tampilan AI generik

- Satu identitas karakter terkunci; jangan menebak-nebak dari sheet yang
  berubah-ubah.
- Gambar referensi menang atas teks yang bertentangan dengannya.
- Setiap beat menyebut kamera sebagai **angle · lens · light**.
  Kata "cinematic" saja bukan spesifikasi kamera.
- Gerakan dan pose harus punya maksud akting, bukan sekadar bergerak.

## Send Check — bahan, cahaya, kamera

- **Bahan:** hindari warna datar tanpa variasi; beri tekstur, kotoran,
  atau variasi roughness sesuai gaya.
- **Cahaya:** cahaya harus terasa memantul — key light, cahaya lingkungan,
  dan fill berwarna, bukan satu sumber datar.
- **Kamera:** kamera setinggi mata subjek dan melihat *ke dalam* ruang,
  bukan menempel datar di depannya.
- Untuk line art/stick figure, terapkan versi ringannya: ketebalan garis
  konsisten, ruang negatif disengaja, dan kedalaman ditunjukkan lewat
  skala serta overlap, bukan detail berlebihan.

## QC tiga lapis, tidak digabung

QC final selalu dilaporkan dalam tiga cek terpisah. Lolos satu lapis
tidak menutupi gagal lapis lain.

1. **Cek teknis** — ffprobe: durasi, resolusi, fps, stream audio,
   subtitle; ukuran file dan format sesuai platform.
2. **Cek visual** — frame diambil dan dilihat: karakter/kostum konsisten,
   aksi terbaca, kamera sesuai scene table, tidak ada teks acak atau
   artefak, sambungan antar-segmen bersih.
3. **Cek tontonan** — ditonton sebagai penonton: hook terbaca di detik
   awal, ritme tidak membosankan, payoff/cliffhanger sampai, subtitle
   terbaca tanpa menutupi aksi.

Audio, aksen, dan lip-sync yang tidak bisa didengar agent ditandai
eksplisit sebagai **perlu verifikasi user**, bukan dinyatakan lolos.

## Aturan pendukung

- Musik latar sesuai tema; hanya memakai musik CC0, berlisensi jelas,
  atau hasil sintesis sendiri.
- Subtitle per kata atau frasa pendek, sinkron dan tidak mendahului
  suara; besar dan kontras cukup untuk layar ponsel rasio vertikal;
  tidak menutupi aksi penting, wajah, atau teks kunci; tanpa panel
  latar besar yang menutupi gambar kecuali gaya proyek memintanya.
- Delivery adalah paket posting siap tayang, bukan file lepas, memakai
  `templates/POSTING_PACKAGE.md`: MP4 final, cover, 2–3 opsi judul hook,
  caption persis, hashtag, file subtitle .srt bila ada dialog/VO,
  sumber/lisensi musik, dan catatan QC. Selesai berarti user tinggal
  menyetujui dan memposting. Lihat tahap 10 di
  `production-sequence.md`.
