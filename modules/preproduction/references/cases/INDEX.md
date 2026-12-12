# Indeks Kasus — Case Index

> Koleksi dua jalur: karya film/televisi + iklan kreatif. Setiap kasus baru ditambahkan → file ini dibuat otomatis oleh `scripts/build_index.py`.
>
> **Cara memperbarui**: edit YAML frontmatter file kasus → jalankan `python scripts/build_index.py --write`.
> **Dilarang mengedit file ini manual** — semua data berasal dari frontmatter file kasus.

---

## 1. Registri Utama (Master Registry)

| ID | Nama | Tipe | Tahun | Sutradara/Studio | Scene Utama | Scene Pendukung | Tag Teknik Inti |
|------|------|------|------|------|------|------|------|
| BR2049 | Blade Runner 2049 | film | 2017 | Denis Villeneuve | sci-fi | studio-ad | cyberpunk, estetika benda raksasa, narasi warna, eksistensialisme, distopia |
| WKW-ML | In the Mood for Love | film | 2000 | Wong Kar-wai | custom | studio-ad | nostalgia Hong Kong, saturasi warna, step-printing rana lambat, komposisi bingkai, narasi cheongsam, film seni |
| PUDONG-CAT | Pudong Beradab · Edisi Kucing Oren / Pudong Civility — The Cat's Journey | commercial | 2024 | — (dipesan oleh Pusat Praktik Peradaban Era Baru Distrik Pudong, dibuat dengan AI) | custom | studio-ad | POV kucing oren, Wes Anderson, generasi AI, de-birokratisasi, narasi perilaku beradab |
| NIKE-YCS | You Can't Stop Us / Kamu Tidak Bisa Menghentikan Kami | commercial | 2020 | Oscar Hudson | product-demo | logo-animation | kecocokan layar terbelah, materi arsip, penyuntingan metaforis, ritme dinamis, semangat brand |
| VOLVO-SPLIT | The Epic Split / Split Epik | commercial | 2013 | Andreas Nilsson | product-demo | studio-ad | batas kemampuan tubuh manusia, demo produk sebagai pertunjukan, narasi minimalis, penyebaran viral, satu take tanpa putus |
| HONDA-COG | The Cog / Roda Gigi | commercial | 2003 | Antoine Bardou-Jacquet (agensi Wieden+Kennedy) | product-demo | studio-ad | mesin Rube Goldberg, reaksi berantai, komponen produk sebagai properti, syuting nyata tanpa CG, rekayasa presisi |
| IKEA-LAMP | Lamp / Lampu Meja | commercial | 2003 | Spike Jonze (agensi Crispin Porter + Bogusky) | studio-ad | product-demo | humanisasi benda, pembalikan emosi, humor hitam, anti-konsumerisme, menembus dinding keempat |
| APPLE-1984 | 1984 / Seribu Sembilan Ratus Delapan Puluh Empat | commercial | 1984 | Ridley Scott (agensi Chiat\Day) | sci-fi | studio-ad | distopia, manifesto merek, Super Bowl, iklan sinematik, konflik kawan-lawan |
| ACHROMA | ACHROMA / Kehilangan Warna | short-film | 2024 | Grim Yacht Film | sci-fi | custom | film pendek hasil AI, narasi sci-fi, metafora warna, model difusi, transfer gaya, musik gaya Dune |
| OKGO-TOM | The One Moment / Momen Ini | music-video | 2016 | Damian Kulash (vokalis OK Go, menyutradarai sendiri) | product-demo | studio-ad | sinematografi kecepatan sangat tinggi, pewaktuan presisi, syuting nyata satu shot, ledakan warna, perusakan sebagai kreasi |
| PIPER | Piper | animation | 2016 | Alan Barillaro / Pixar Animation Studios | custom | sci-fi | Narasi tanpa dialog, Render fotorealistik, Protagonis non-manusia, Busur pertumbuhan, Sinematografi ombak |
| PIXAR-LOGO | Logo Pembuka Pixar (Luxo Jr.) / Pixar Opening Logo — Luxo Jr. | logo-animation | 1986 (film pendek Luxo Jr. lahir) → 1995 (pertama muncul sebagai LOGO film di Toy Story) → sekarang (terus digunakan) | Pixar Animation Studios——John Lasseter (sutradara film pendek Luxo Jr.), tim internal Pixar (animasi LOGO) | logo-animation | studio-ad | LOGO menjadi karakter, komedi fisik, mikro-narasi tanpa dialog, LOGO menjadi IP brand, Luxo Jr., lampu melompat |

### Enum Tipe

| Singkatan | Arti | Ciri Khas |
|------|------|---------|
| film | Film | Busur naratif lengkap, ±2 jam, banyak adegan |
| commercial | Iklan | Durasi pendek (15 dtk–3 mnt), tujuan brand, daya ingat kuat |
| short-film | Film pendek | ±15 mnt, cerita lengkap, sering eksperimental |
| music-video | Video musik | Didorong musik, ritme visual diutamakan |
| experimental | Karya eksperimental | Mendobrak konvensi, eksplorasi teknik, non-naratif |
| animation | Animasi | CGI penuh / gambar tangan / stop-motion |
| documentary | Dokumenter | Materi nyata, wawancara, arsip |
| logo-animation | Animasi logo | Pengolahan identitas brand, motion graphics, durasi pendek (5–90 dtk)
---

## 2. Pemetaan Teknik → Kasus

> Jalur kueri agent: pengguna menyebut suatu teknik → cek tabel ini → muat file kasus terkait → baca bedah teknik tersebut.

### Teknik Naratif (→ Writer)

| Teknik | ID Kasus |
|------|------|
| Busur antropomorfik karakter non-manusia | PIPER |
| LOGO=IP karakter | PIXAR-LOGO |
| Lingkungan sebagai mentor | PIPER |
| Narasi epik mikro | PIPER |
| Narasi pertumbuhan tanpa dialog | PIPER |
| POV sudut pandang kucing | PUDONG-CAT |
| Struktur belajar coba-gagal | PIPER |
| akumulasi tanpa narasi suara | NIKE-YCS |
| busur narasi terkompresi enam bagian | ACHROMA |
| demo produk sebagai narasi | VOLVO-SPLIT |
| desain informasi minimalis | VOLVO-SPLIT |
| dialog sunyi | BR2049 |
| emosi yang tak tuntas | WKW-ML |
| estetika naratif Wes Anderson | PUDONG-CAT |
| humanisasi benda | IKEA-LAMP |
| jebakan pembalikan emosi | IKEA-LAMP |
| karakter minimalis+dunia megah | ACHROMA |
| komponen produk sebagai karakter | HONDA-COG |
| kompresi perjalanan pahlawan | APPLE-1984 |
| menembus dinding keempat | IKEA-LAMP |
| metafora latar zaman | WKW-ML |
| mikro-narasi tanpa dialog | PIXAR-LOGO |
| model konflik kawan-lawan | APPLE-1984 |
| narasi anti-MV | OKGO-TOM |
| narasi anti-iklan | IKEA-LAMP |
| narasi distopia | APPLE-1984 |
| narasi duta hewan | PUDONG-CAT |
| narasi filosofi hidup | VOLVO-SPLIT |
| narasi generasi AI | PUDONG-CAT |
| narasi invasi tanpa manusia | ACHROMA |
| narasi kolektif | NIKE-YCS |
| narasi komedi fisik | PIXAR-LOGO |
| narasi metafora warna=harapan | ACHROMA |
| narasi perilaku beradab | PUDONG-CAT |
| narasi reaksi berantai | HONDA-COG |
| narasi rekayasa satu shot | OKGO-TOM |
| narasi ruang kosong | WKW-ML |
| narasi sepenuhnya tanpa dialog | HONDA-COG |
| narasi visualisasi musik | OKGO-TOM |
| narasi waktu super terkompresi | OKGO-TOM |
| pembuka=ritual "pertunjukan dimulai" | PIXAR-LOGO |
| penyuntingan metaforis | NIKE-YCS |
| peralihan nada puitis→satir | IKEA-LAMP |
| perusakan sebagai kreasi | OKGO-TOM |
| produk=senjata | APPLE-1984 |
| ritme pelepasan informasi | BR2049 |
| struktur ketegangan domino | HONDA-COG |
| struktur manifesto merek | APPLE-1984 |
| struktur pembalikan | BR2049 |
| struktur pembuktian kepercayaan | VOLVO-SPLIT |
| struktur repetisi | WKW-ML |
### Bahasa Kamera (→ DP)

| Teknik | ID Kasus |
|------|------|
| Fokus karakter dengan depth of field dangkal | PIPER |
| Jonas menatap langsung ke kamera | IKEA-LAMP |
| POV sudut pandang lampu meja | IKEA-LAMP |
| Shot subjektif ombak | PIPER |
| Simulasi handheld bernapas | PIPER |
| Sinematografi subjektif sudut sangat rendah | PIPER |
| Tatapan material makro | PIPER |
| barisan vs individu | APPLE-1984 |
| depth of field dangkal | WKW-ML |
| estafet kamera pengikut yang dinamis | HONDA-COG |
| estetika benda raksasa | BR2049 |
| estetika industrial Ridley Scott | APPLE-1984 |
| fotografi benda raksasa sudut rendah | ACHROMA |
| gerakan kamera datar (planar) | PUDONG-CAT |
| gerakan kamera virtual hasil AI | ACHROMA |
| gerakan terkendali | BR2049 |
| golden hour saat fajar | VOLVO-SPLIT |
| kamera tetap medium long shot | VOLVO-SPLIT |
| kecocokan layar terbelah | NIKE-YCS |
| keintiman handheld | IKEA-LAMP |
| komposisi arsitektur simetris | ACHROMA |
| komposisi bingkai | WKW-ML |
| komposisi epik simetris | VOLVO-SPLIT |
| komposisi melingkar | BR2049 |
| koreografi pencocokan frame presisi | OKGO-TOM |
| latar hitam sangat minimalis | PIXAR-LOGO |
| layar Big Brother berskala super | APPLE-1984 |
| masuk dari samping→lompat mengikuti→reverse shot | PIXAR-LOGO |
| materi arsip | NIKE-YCS |
| medium shot+close-up bergantian | PIXAR-LOGO |
| montase multi-split-screen | PUDONG-CAT |
| pantulan cermin | WKW-ML |
| pelacakan makro | HONDA-COG |
| pembangunan dunia pandangan udara tinggi | ACHROMA |
| penangkapan ekspresi kedalaman bidang dangkal | ACHROMA |
| pengambilan udara satu take tanpa putus | VOLVO-SPLIT |
| reproduksi sinkron multi-kamera | OKGO-TOM |
| ritme dinamis | NIKE-YCS |
| ritme epik diam→bergerak→diam | HONDA-COG |
| satu sumber cahaya | BR2049 |
| satu sumber cahaya lampu sorot panggung | PIXAR-LOGO |
| serbuan pahlawan gerak lambat | APPLE-1984 |
| sinematografi emosi malam hujan | IKEA-LAMP |
| sinematografi kecepatan sangat tinggi | OKGO-TOM |
| sistem komposisi simetri absolut | PUDONG-CAT |
| step-printing rana lambat | WKW-ML |
| sudut pandang meja dari atas (top-down) | PUDONG-CAT |
| sudut sangat rendah | WKW-ML |
| tatapan pada tekstur komponen | HONDA-COG |
| tatapan sudut lebar statis | OKGO-TOM |
| transisi bingkai masking | PUDONG-CAT |
### Warna/Artistik (→ Art Director)

| Teknik | ID Kasus |
|------|------|
| Biru dingin dunia gelembung bawah air | PIPER |
| Pelepasan golden hour | PIPER |
| Sayap tembus cahaya backlit | PIPER |
| Sistem pasir emas hangat | PIPER |
| asap industrial | APPLE-1984 |
| biru dingin malam hujan→kuning hangat interior | IKEA-LAMP |
| distopia biru-abu | APPLE-1984 |
| dominasi layar biru-putih | APPLE-1984 |
| emas hangat fajar + perak metalik | VOLVO-SPLIT |
| gradasi skala abu→berwarna | OKGO-TOM |
| grading minimalis tiga warna | VOLVO-SPLIT |
| kebebasan putih/merah | APPLE-1984 |
| keberagaman warna kulit | NIKE-YCS |
| keceriaan desain Swedia | IKEA-LAMP |
| kelabu suram karena ditinggalkan | IKEA-LAMP |
| kepadatan visual wallpaper | WKW-ML |
| kontras emas-biru adegan malam | PUDONG-CAT |
| kontras palet antaradegan | WKW-ML |
| kontras rona antaradegan | BR2049 |
| lampu meja putih bersih | PIXAR-LOGO |
| latar biru-abu Pixar | PIXAR-LOGO |
| narasi gradasi berwarna→skala abu | ACHROMA |
| narasi warna cheongsam | WKW-ML |
| pembagian emosi melalui warna | BR2049 |
| pengelompokan warna per bab | OKGO-TOM |
| penyatuan tone lintas ruang dan waktu | NIKE-YCS |
| penyatuan warna materi AI | PUDONG-CAT |
| ruang minimalis putih | HONDA-COG |
| ruang nol putih | OKGO-TOM |
| siluet backlight | VOLVO-SPLIT |
| spektrum harapan oranye hangat | ACHROMA |
| spektrum ledakan warna primer | OKGO-TOM |
| spektrum makaron Wes Anderson | PUDONG-CAT |
| tanpa warna tambahan | HONDA-COG |
| transfer gaya warna AI | ACHROMA |
| transisi saturasi alami→desaturasi penuh | ACHROMA |
| warna asli material komponen | HONDA-COG |
| warna dasar hijau mint | PUDONG-CAT |
| warna produk yang terkendali | VOLVO-SPLIT |
| wordmark tebal sans-serif hitam | PIXAR-LOGO |
### Bahasa Efek Visual (→ VFX Supervisor)

| Teknik | ID Kasus |
|------|------|
| 606 kali pengarahan fisik | HONDA-COG |
| Global illumination cahaya alami | PIPER |
| Simulasi fluida air/busa | PIPER |
| Simulasi partikel butiran pasir | PIPER |
| Subsurface scattering (SSS) bulu | PIPER |
| VFX syuting langsung murni tahun 1984 | APPLE-1984 |
| animasi lampu lalu lintas berbentuk kucing | PUDONG-CAT |
| atmosfer partikel | BR2049 |
| batas tubuh manusia tanpa CGI | VOLVO-SPLIT |
| deformasi remasan benda lunak | PIXAR-LOGO |
| ekstraksi warna transfer gaya | ACHROMA |
| elemen visual kustom tiap film | PIXAR-LOGO |
| generasi alur penuh model difusi | ACHROMA |
| gerakan lambat benda raksasa | BR2049 |
| gravitasi/gesekan/magnetisme nyata | HONDA-COG |
| komposit kapal raksasa alien | ACHROMA |
| lapisan atmosfer asap | WKW-ML |
| layar raksasa syuting langsung | APPLE-1984 |
| layar terbelah/gambar dalam gambar | NIKE-YCS |
| ledakan asap syuting langsung | APPLE-1984 |
| ledakan termit | APPLE-1984 |
| lompatan simulasi fisik | PIXAR-LOGO |
| neon malam hujan | WKW-ML |
| partikel kembang api | PUDONG-CAT |
| pascaproduksi hanya mengurangi | VOLVO-SPLIT |
| pemicu sinkron fisik | OKGO-TOM |
| pencahayaan real-time sumber cahaya | PIXAR-LOGO |
| penggabungan materi multi-pipeline AI | PUDONG-CAT |
| penghapusan tali pengaman | VOLVO-SPLIT |
| penyesuaian skala surealis | PUDONG-CAT |
| personifikasi lampu meja mengandalkan kamera, bukan CGI | IKEA-LAMP |
| proyeksi holografik | BR2049 |
| rantai pewaktuan presisi | HONDA-COG, OKGO-TOM |
| render CG kristal bercahaya | ACHROMA |
| satu shot manajemen probabilitas | OKGO-TOM |
| simulasi step-printing | WKW-ML |
| stunt syuting langsung | VOLVO-SPLIT |
| syuting nyata penuh nol CGI | OKGO-TOM |
| tanpa CGI, sepenuhnya syuting nyata | HONDA-COG |
| tanpa efek khusus | IKEA-LAMP |
| transisi kecocokan gerak | NIKE-YCS |
| transisi morphing AI | ACHROMA |
### Desain Suara (→ Sound Designer)

| Teknik | ID Kasus |
|------|------|
| "click" bola lampu=titik brand | PIXAR-LOGO |
| Busur suara ombak ancaman→ramah | PIPER |
| Musik memandu emosi | PIPER |
| Narasi foley tanpa dialog | PIPER |
| Perspektif pendengaran mikro | PIPER |
| bunyi benturan komponen sebagai musik | HONDA-COG |
| dentuman meledak | BR2049 |
| desain pendengaran peregangan waktu | OKGO-TOM |
| drone industrial+keheningan | APPLE-1984 |
| efek suara sinkron perkusi | OKGO-TOM |
| foley hewan antropomorfik | PUDONG-CAT |
| jangkar musik | WKW-ML |
| keheningan sebagai napas | OKGO-TOM |
| komposisi ritme mekanis | HONDA-COG |
| kontrapun suara dan gambar | NIKE-YCS |
| kontras vokal perempuan yang ethereal | VOLVO-SPLIT |
| lapisan atmosfer ambience | ACHROMA |
| ledakan keheningan | NIKE-YCS |
| musik diputus secara satir | IKEA-LAMP |
| musik kustom tiap film | PIXAR-LOGO |
| musik latar polka/waltz retro | PUDONG-CAT |
| musik megah gaya Dune | ACHROMA |
| musik mengikuti progresi emosi narasi | ACHROMA |
| musik piano sangat emosional→voice-over "rasional" tanpa musik | IKEA-LAMP |
| musik sebagai linimasa | OKGO-TOM |
| musik tenang Enya | VOLVO-SPLIT |
| narasi filosofi hidup | VOLVO-SPLIT |
| narasi kalimat terakhir | APPLE-1984 |
| narasi suara murni tanpa dialog | PIXAR-LOGO |
| nyanyian vokal perempuan etereal | ACHROMA |
| pembuka pengumuman sambutan | PUDONG-CAT |
| pemisahan lapisan informasi | VOLVO-SPLIT |
| penghilangan dialog | WKW-ML |
| prioritas suara ambien | WKW-ML |
| ritme dinamis | NIKE-YCS |
| ruang kosong synthesizer | BR2049 |
| sinkronisasi ritme perkusi ringan | PUDONG-CAT |
| suara ledakan=pembebasan | APPLE-1984 |
| suara lingkungan industri | BR2049 |
| tanda suara tiga lapis squeak pegas mekanis+hop logam+boing elastis | PIXAR-LOGO |
| tanpa musik latar dan tanpa narasi suara | HONDA-COG |
### Khusus Iklan Kreatif (→ Studio-Ad, Product-Demo)

| Teknik | ID Kasus |
|------|------|
| AI = ekspresi baru peradaban | PUDONG-CAT |
| demo produk sebagai pertunjukan | VOLVO-SPLIT |
| formula konflik kawan-lawan | APPLE-1984 |
| formula viral satu kalimat | VOLVO-SPLIT |
| gagal 606 kali = ketekunan merek | HONDA-COG |
| hewan lucu sebagai duta peradaban | PUDONG-CAT |
| iklan anti-iklan | IKEA-LAMP |
| iklan tipe manifesto merek | APPLE-1984 |
| kepadatan informasi minimalis | VOLVO-SPLIT |
| komponen adalah merek | HONDA-COG |
| membongkar manipulasi emosi | IKEA-LAMP |
| mengejek diri sendiri soal konsumerisme | IKEA-LAMP |
| merek = jujur | IKEA-LAMP |
| narasi peradaban de-birokratisasi | PUDONG-CAT |
| pembuktian kepercayaan ekstrem | VOLVO-SPLIT |
| penciptaan peristiwa budaya | APPLE-1984 |
| pendaratan slogan | NIKE-YCS |
| presisi rekayasa = kualitas | HONDA-COG |
| resonansi kolektif | NIKE-YCS |
| semangat brand | NIKE-YCS |
| split-screen = penjajaran gaya hidup | PUDONG-CAT |
| strategi tayang satu kali | APPLE-1984 |
| tanpa menampilkan mobil utuh | HONDA-COG |
---

## 3. Pemetaan Tipe Scene → Kasus

> Jalur kueri agent: pengguna memilih/cocok dengan suatu tipe scene → cek tabel ini → muat kasus paling relevan untuk scene tersebut.

| Tipe Scene | Kasus Sangat Relevan | Kasus Referensi |
|------|------|------|
| studio-ad | IKEA-LAMP | BR2049, WKW-ML, APPLE-1984, HONDA-COG, PUDONG-CAT, VOLVO-SPLIT, OKGO-TOM, PIXAR-LOGO |
| logo-animation | PIXAR-LOGO | NIKE-YCS |
| product-demo | HONDA-COG, NIKE-YCS, VOLVO-SPLIT, OKGO-TOM | IKEA-LAMP |
| sci-fi | BR2049, APPLE-1984, ACHROMA | PIPER |
| custom | WKW-ML, PUDONG-CAT, PIPER | ACHROMA |
---

## 4. Pemetaan Gaya/Mood → Kasus

| Gaya/Mood | ID Kasus |
|------|------|
| AI-generated | ACHROMA |
| absurd | IKEA-LAMP |
| charming | PIXAR-LOGO |
| colorful | PUDONG-CAT, OKGO-TOM |
| cyberpunk | BR2049 |
| cyberpunk-adjacent | APPLE-1984 |
| dreamy | WKW-ML, PUDONG-CAT, ACHROMA |
| energetic | APPLE-1984, NIKE-YCS, OKGO-TOM |
| epic | BR2049, APPLE-1984, HONDA-COG, NIKE-YCS, VOLVO-SPLIT |
| gritty | BR2049, APPLE-1984, ACHROMA |
| heartwarming | PIPER, PIXAR-LOGO |
| humorous | IKEA-LAMP, PUDONG-CAT |
| intimate | BR2049, WKW-ML |
| melancholic | WKW-ML, IKEA-LAMP |
| minimalist | BR2049, HONDA-COG, VOLVO-SPLIT |
| nostalgic | WKW-ML |
| photorealistic | PIPER |
| playful | PIXAR-LOGO |
| surreal | IKEA-LAMP, PUDONG-CAT |
---

## 5. Pemetaan Dimensi Peran → Kasus

> **Aturan default**: semua kasus mencakup 5 dimensi peran (Writer / DP / Art Director / VFX Supervisor / Sound Designer).
> Rekomendasi kasus spesifik ada di [§2 tabel teknik→kasus](#2-pemetaan-teknik--kasus), sudah dibagi per peran:
> - Teknik Naratif → Writer
> - Bahasa Kamera → DP
> - Arah Warna/Artistik → Art Director
> - Teknik Efek Visual → VFX Supervisor
> - Desain Suara → Sound Designer
>
> **Dimensi "sintesis kreatif iklan"**: hanya berlaku untuk tipe commercial. Tipe lain (film / short-film / experimental / animation / documentary / music-video / logo-animation) tidak ikut dimensi ini.
---

## 6. Alur Pembaruan (SOP)

### Menambah Kasus Baru

```
1. Agent atau pengguna menemukan karya yang layak dikoleksi
2. Agent memeriksa apakah folder cases/ sudah ada
3. Bila belum ada → konfirmasi pengoleksian
4. Agent menonton/meneliti karya → membedahnya mengikuti format _TEMPLATE.md
5. Agent membuat references/cases/<id>.md dan mengisi YAML frontmatter
6. Agent menjalankan python scripts/build_index.py --check  → validasi
7. Agent menjalankan python scripts/build_index.py --write  → INDEX.md dibuat otomatis
8. git commit + push
```

### Mengubah/Membatalkan Kasus yang Ada

```
1. Tunjukkan masalah spesifiknya (analisis teknik mana yang keliru, bagian peran mana yang tidak akurat)
2. Agent mengubah references/cases/<id>.md (isi + frontmatter)
3. Agent menjalankan python scripts/build_index.py --write
4. git commit + push
```

### Pemeriksaan Konsistensi Indeks (Otomatis)

```
python scripts/build_index.py --check
```
Skrip memeriksa otomatis:
□ Semua kasus punya YAML frontmatter yang valid
□ Field wajib lengkap (id / name / type / primary_scene)
□ Tidak ada ID kasus duplikat
□ Konsistensi penamaan teknik (nama mirip terdeteksi otomatis)
□ Konsistensi huruf besar/kecil tag gaya

---

*Dibuat otomatis pada 2026-12-12 | build_index.py v0.2.0 | Total kasus: 12 (—)*