# Fondasi Kualitas: Gate, Asset Gate, dan QC Tiga Lapis

Dokumen ini mengadaptasi sistem kualitas dari
[bungrahman/muse-video-skills](https://github.com/bungrahman/muse-video-skills)
(MIT; lihat `THIRD_PARTY_NOTICES.md`) ke urutan produksi proyek ini.
Tujuannya sederhana: kegagalan ditemukan sebelum render mahal, bukan
sesudahnya.

## Lima gate pipeline lengkap

Gate berjalan berurutan. Pekerjaan tahap berikutnya tidak dimulai sebelum
gate tahap ini lolos. User menjawab dengan salah satu status:

- **APPROVE** — lanjut ke tahap berikutnya.
- **REVISE** — ubah paket gate yang sama, lalu presentasikan ulang.
- **REGENERATE** — buat ulang paket gate yang sama dari awal.

| Gate | Isi paket yang dipresentasikan | Lolos bila |
| --- | --- | --- |
| G1 Intake | Brief: tujuan, penonton, durasi, rasio, bahasa, gaya, output akhir | Kunci produksi tidak ada yang ambigu |
| G2 Aset & karakter | `ASSET_CHECKLIST.md`, character sheet, referensi gaya | Semua aset wajib ada dan terverifikasi |
| G3 Scene table | `SCENE_TABLE.md` + storyboard/keyframe per adegan | Setiap beat punya visual, kamera, audio, durasi |
| G4 Produksi | Prompt final atau spesifikasi render lokal per segmen | Aksi masuk akal, referensi terurut, biaya disetujui bila berbayar |
| G5 QC final | MP4 final, frame cek, catatan QC tiga lapis | Kekurangan dinyatakan dan diterima atau dijadwalkan retake |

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
- Subtitle besar dan terbaca di layar ponsel; per kata bila formatnya
  mendukung, tanpa panel latar yang menutupi aksi.
- Delivery adalah paket, bukan file lepas: video final, cover bila perlu,
  judul, caption, hashtag, dan catatan QC. Lihat tahap 10 di
  `production-sequence.md`.
