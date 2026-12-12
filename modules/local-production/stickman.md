# Stickman Lokal (Line Art)

Format video stick figure yang digambar dan dianimasikan sepenuhnya
dengan kode, dirakit lokal. Diadaptasi dari skill `/stickman` di
bungrahman/muse-video-skills (MIT), disesuaikan dengan gate dan karakter
terkunci proyek ini.

## Prinsip format

- Semua artwork digambar dengan kode (SVG/Canvas/PIL), dianimasikan
  prosedural, dirender lokal. Tidak memakai kredit generate video.
- Setiap gambar adalah karya orisinal proyek ini. Jangan menyalin
  karakter, naskah, pose, atau properti khas kanal lain. Font hanya
  yang berlisensi bebas (OFL atau setara).
- Satu master vertikal 9:16 melayani Shorts/TikTok/Reels; jangan buat
  potongan per platform secara default.

## Art direction

- **Kertas:** putih hangat nyaris polos, grid kotak sangat samar bila
  perlu. Bukan putih murni menyilaukan, bukan perkamen cokelat.
- **Figur:** garis pen hitam tipis sedikit tidak beraturan, proporsi
  ramping sekitar 4–4,5 kepala, kepala bulat sedang, tangan/kaki oval
  kecil. Hindari kepala chibi besar dan torso segitiga terisi.
- **Karakter terkunci:** tokoh utama punya satu penanda khas (rambut,
  kacamata, syal, hoodie) yang sama di semua episode. Bila user punya
  template library karakter, pakai template yang sesuai tema; identitas
  tidak berubah, ekspresi dan pose yang berubah.
- **Warna:** tinta hitam + navy, aksen terbatas (kuning hangat, merah,
  hijau, teal/oranye sesuai brand proyek). Warna menandai makna —
  properti penting, jawaban salah, payoff — bukan hiasan menumpuk.
- **Teks adegan:** besar, pendek, jadi titik fokus; kata kunci boleh
  ditebalkan/diwarna/digarisbawahi. Caption terpisah dan lebih tenang.

## Akting karakter

- Ekspresi berlebihan dan bervariasi, terbaca di ukuran ponsel: mata,
  alis, dan mulut berubah bersama. Jangan satu wajah khawatir atau satu
  senyum kecil sepanjang video.
- Akting seluruh badan: arah pandang, miring kepala, condong badan,
  jangkauan lengan, dan stance berubah bersama emosi. Tangan benar-benar
  menyentuh properti yang dipakai; kaki menapak dengan keseimbangan
  masuk akal.
- Setiap video membuat batch pose/ekspresi khusus ceritanya. Jangan
  mendaur ulang pustaka 3 pose yang sama antar-video.
- Pose duduk dibangun dari segmen: paha horizontal, betis vertikal ke
  lantai, torso tegak, tangan terlihat. Verifikasi di still sebelum
  render adegan duduk.
- Karakter tidak teleportasi: pindah tempat memakai beat gerak atau cut
  bermotivasi jelas.

## Intake berkode (opsional, untuk pilihan berulang)

Tawarkan pilihan berkode agar user bisa menjawab singkat, misalnya:

```text
1) JENIS — 1A Edukasi 1B Cerita/komedi 1C Horor/misteri 1D Bisnis/promo
2) FORMAT — 2A Vertikal 9:16 2B Horizontal 16:9 2C Kotak 1:1
3) DURASI — 3A ±60 detik 3B ±30 detik 3C ±90 detik 3D Ikuti suara
4) NASKAH — 4A Narasi satu tokoh 4B Dialog dua tokoh 4C Campuran
5) ENGAGEMENT — 5A Pertanyaan komentar 5B Tebak lanjutan 5C Save & share
```

Jawaban bahasa natural tetap diterima; kode hanya jalan pintas.
Rekomendasi durasi: fakta cepat/punchline 15–30 detik, edukasi ±60
detik, cerita berplot 60–90 detik. Hook visual dan narasi masuk di
1–3 detik pertama, tanpa intro basa-basi.

## Scene table dan preview gate

- Gunakan `templates/SCENE_TABLE.md`; kolom kamera wajib menyebut
  preset, titik fokus, dan angle · lens · light.
- Video di atas 60 detik: render dulu sekitar 20 detik pertama dengan
  audio final sebagai preview gate sebelum merender sisanya.
- Preview yang sudah disetujui dipakai apa adanya; perbaikan hanya
  menyentuh shot yang bermasalah dan tetangganya.

## Ritme dan animasi

- Suara memimpin pada kecepatan natural; gambar mengikuti makna ucapan,
  bukan sebaliknya. Jangan meregangkan suara demi durasi.
- Gambar utama harus berprogres minimal tiap ±2,5 detik: elemen baru,
  perubahan keadaan, aksi properti, match cut. Ganti caption, zoom
  mikro, atau goyangan tidak dihitung progres.
- Shot karakter sekitar 60–70% durasi; sisanya close-up properti,
  diagram, atau hold yang terbaca.
- Build berurutan secara semantik: teks dan bagian diagram muncul sesuai
  urutan kebutuhan penonton, lalu ditahan terbaca.
- Micro-animation bersifat lokal dan bermakna: tangan, kepala, benda
  yang dipegang. Zoom/pan/fade seluruh gambar saja tidak memenuhi beat.

## Sistem kamera 2D

Kamera adalah sistem nyata: skala + translasi menuju titik fokus dengan
easing, bukan satu framing datar sepanjang video.

- **Preset:** Wide 1× · Medium 1,6× · Close-up 2,5× · Macro 3,5×.
  Subjek di Medium menempati minimal ±40% tinggi frame; di Close-up
  wajah cukup besar untuk membaca mata/alis/mulut di ponsel.
- **Gramatika shot:** jangan dua beat berurutan dengan framing sama.
  Siklus default: Wide pembuka → Medium → Close-up → Macro detail →
  Close-up reaksi → Wide pelepasan.
- **Gerakan khas:** push-in pelan untuk realisasi/ketegangan, pull-back
  reveal dari detail ke konteks, reaction cut, POV dari mata tokoh,
  pan-follow dengan parallax, dan still-lock total untuk beat hening.
- **Komposisi vertikal:** susun bertumpuk, subjek besar di tengah-bawah.
  Frame dengan lebih dari ±40% area mati adalah gagal QC.
- **Kedalaman:** minimal dua lapisan untuk lokasi berulang; lapisan
  bergerak dengan kecepatan berbeda saat pan/push-in.
- **Beat malam:** gelapkan dengan tinta — wash navy transparan di atas
  kertas, kolam cahaya hangat di sekitar lampu, bayangan konsisten.
  Kertas tidak tetap putih terang di adegan malam.
- **Kamera audio:** jarak suara mengikuti jarak shot; peristiwa jauh
  lebih pelan dan bergema, peristiwa dekat kering dan keras.

## Caption dan suara

- Caption satu baris per frasa ucapan, sinkron, di area aman bawah,
  terbaca di ukuran ponsel. Tanpa panel latar gelap/transparan; latar
  kertas adalah latarnya.
- Teks di layar selalu sama dengan yang diucapkan; cek glyph font untuk
  semua kata sebelum encode.
- Satu suara terkunci per video untuk narasi; dialog boleh beda suara
  per tokoh dengan profil yang konsisten antar-episode.
- Musik latar wajib ada, tipis di bawah narasi (sekitar −18 sampai
  −25 dB), hanya CC0/berlisensi jelas/sintesis sendiri.
- SFX hemat dan spesifik aksi, selalu di bawah suara, dicatat per scene
  di scene table.

## Overlay hidup

Format ini memakai `hidup-overlay.md`: baris HIDUP wajib per beat di
scene table, napas/kedip tokoh, minimal dua gerak ambient per lokasi,
dan HIDUP Check di QC final. Gerak ambient tidak dihitung sebagai
progres gambar ≤2,5 detik.

## QC khusus stickman

Selain QC tiga lapis di `references/quality-gates.md`, cek:

- proporsi ramping dan penanda karakter konsisten;
- ekspresi bervariasi dan akting seluruh badan, kontak properti nyata;
- progres gambar ≤2,5 detik dan build berurutan;
- tidak ada dua framing sama berurutan; klimaks di Close-up/POV;
- tidak ada area mati >40%; pose duduk benar segmennya;
- jarak audio cocok dengan jarak gambar.

Perbaiki hanya shot yang gagal, render ulang, lalu cek ulang shot itu
dan tetangganya. Versi yang ditolak dan temuan perbaikannya disimpan di
folder proyek.
