# Fast-Track Video Production

Jalur ringan untuk episode serial, video pendek satu ide, dan revisi cepat.
Tujuannya menjaga ritme produksi harian tanpa mengorbankan kontinuitas dan
verifikasi.

## 1. Brief satu paragraf

Kunci sebelum menulis prompt:

- hook 3 detik pertama;
- satu konflik atau satu aturan utama;
- payoff atau cliffhanger;
- durasi, rasio aspek, bahasa narasi/dialog;
- gaya visual, palet, dan tingkat kegelapan/realisme;
- output akhir: prompt saja, klip, atau MP4 final.

## 1b. Gate terkompresi dan Asset Gate

Fast-track memakai dua titik persetujuan (lihat `quality-gates.md`):
sebelum produksi (brief + scene table ringkas + asset checklist dalam
satu pesan) dan sebelum delivery (hasil + catatan QC). Asset Gate dan
QC final tidak boleh dilewati: sebelum render, daftarkan aset wajib di
`ASSET_CHECKLIST.md` dan pastikan semuanya ada serta terverifikasi.

## 2. Beat sheet

Satu baris per klip:

| Klip | Durasi | Visual/aksi | Kamera | Audio/VO | Frame akhir |
| --- | --- | --- | --- | --- | --- |

Jumlah klip mengikuti batas durasi model yang dipakai. Bila satu generate
maksimal sekitar 10 detik, episode 80 detik berarti sekitar 8 klip.

## 3. Kunci karakter dan rasio

- Tulis deskripsi karakter sekali, lalu pakai verbatim di semua prompt.
- Semua character sheet, keyframe, first frame, dan last frame memakai rasio
  yang sama dengan output. Referensi beda rasio harus dibuat ulang atau
  di-crop sebelum dipakai.
- Urutan referensi: character sheet dulu, lalu setting/keyframe, lalu frame
  kontinuitas.

## 4. Prompt per klip

Gunakan enam bagian dari modul video-prompt:

1. durasi dan rasio;
2. karakter;
3. setting;
4. beat bertimestamp;
5. bahasa kamera;
6. audio, dialog, dan batasan negatif.

Aksi fisik harus masuk akal. Jangan meminta model melakukan dua aksi besar
yang bertabrakan dalam satu klip pendek.

## 5. Generate dan kontinuitas

- Frame akhir klip N menjadi acuan frame awal klip N+1 untuk adegan
  bersambung.
- Bila karakter, kostum, properti kunci, atau arah cahaya meleset jauh,
  generate ulang klip itu; jangan menambalnya di assembly.
- Catat prompt final persis seperti yang dikirim ke model.

## 6. Verifikasi frame

Ambil beberapa frame dari tiap klip (helper:
`modules/video-prompt/bin/extract_frames.py`) dan periksa:

- karakter dan kostum konsisten;
- komposisi dan rasio benar;
- aksi utama terbaca;
- tidak ada teks acak, anggota tubuh berlebih, atau artefak mengganggu;
- frame akhir cukup bersih untuk menyambung ke klip berikutnya.

Audio, aksen, dan lip-sync yang tidak bisa didengar agent harus ditandai
sebagai verifikasi user. QC dilaporkan dalam tiga cek terpisah — teknis,
visual, tontonan — sesuai `quality-gates.md`.

## 7. Assembly dan delivery

1. Normalisasi semua klip ke resolusi dan fps yang sama.
2. Sambung klip, pertahankan file segmen aslinya.
3. Mix VO, musik, dan SFX; ducking musik di bawah VO.
4. Tambahkan subtitle bila diminta, cek agar tidak menutupi aksi penting.
5. Verifikasi MP4 final dengan ffprobe: durasi, resolusi, fps, stream audio.
6. Serahkan file final, caption bila diminta, dan catatan verifikasi singkat.
