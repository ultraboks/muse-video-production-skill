# Animasi Karakter 2D Berbasis Aset (Character Rig)

Format lokal untuk animasi 2D yang rapi dan halus tanpa model video
generatif. Prinsipnya seperti studio animasi 2D sungguhan: **gambar
datang dari aset berkualitas, gerak datang dari rig dan kurva**.

Kenapa format ini ada: karakter yang digambar dari bentuk geometris kode
(PIL/SVG poligon) mentok di gaya flat yang terasa seperti motion
graphics, sehalus apa pun easing-nya. Aset hasil image generation
memberi outline, shading, dan ekspresi yang tidak bisa dicapai bentuk
kode; rig memberi kontrol frame-by-frame yang tidak dimiliki model
video generatif.

## Kapan memakai

- Animasi karakter 2D rapi/halus (bukan stickman, bukan motion graphics).
- Serial berulang dengan karakter terkunci: aset dibuat sekali, dipakai
  tiap episode.
- Model video AI tidak tersedia/mahal, tapi image generation tersedia.

## Pipeline

### 1. Aset (Asset Gate)

Generate per kebutuhan, gaya visual dikunci di semua prompt (sebut gaya,
outline, shading, palet yang sama):

- **Sprite sheet siklus**: walk cycle 6–8 frame satu baris, karakter sama
  persis, tampak samping, latar magenta solid `#FF00FF`, tanpa bayangan
  tanah, tanpa teks. Satu sheet per aksi: jalan, lari, lompat
  (ancang-ancang + udara), pose akhir.
- **Background** terpisah, tanpa karakter. Untuk adegan berjalan,
  background wajib **side-view datar** (panorama horizontal, jalan tanah
  lurus sejajar tepi bawah) yang di-scroll — background jalan perspektif
  menuju kejauhan bertabrakan dengan arah hadap karakter tampak samping
  dan terbaca sebagai berjalan menyamping melintasi jalan.
- **Hewan berkaki empat** butuh aset berdiri tampak samping dengan
  keempat kaki terlihat terpisah, kaki sisi jauh lebih gelap; aset trot
  yang kaki depannya menyatu terbaca sebagai berjalan dua kaki.
- Karakter mengikuti template/library user bila ada (ciri khas: rambut,
  kacamata, outfit) agar konsisten antarproduksi.

Verifikasi still tiap aset sebelum render: konsistensi karakter antar
frame, fase gerak benar-benar berbeda, tidak ada anggota tubuh/properti
melayang, latar benar-benar solid. Frame yang cacat dibuang dari siklus,
bukan dipaksakan.

### 2. Potong dan bersihkan (slicing + chroma key)

- Potong sheet per frame (kolom sama lebar atau connected component),
  chroma key magenta menjadi alpha, bersihkan fringe warna di tepi
  (despill: tekan kanal merah/biru pada piksel tepi semi-transparan).
- Buang elemen bukan karakter (garis tanah, artefak) saat memotong.
- Sejajarkan semua frame pada titik acuan yang sama: garis kaki (ground
  line) dan pusat massa horizontal, supaya siklus tidak melompat-lompat.
- Simpan frame sebagai PNG transparan bernomor di folder proyek;
  aset adalah milik proyek dan dipakai ulang.

### 3. Rig dan gerak

- Siklus sprite diputar pada 60 fps dengan pergantian frame terhitung
  (mis. walk cycle 8 frame pada 12 fps pose, gerak posisi/easing tetap
  60 fps) — halus dari gerak, hidup dari pose.
- Posisi, skala, dan rotasi karakter adalah fungsi waktu dengan easing
  (slow in/out), bukan linear. Tambahkan bob badan mengikuti siklus,
  squash and stretch halus saat ancang-ancang/mendarat, overshoot kecil
  saat berhenti, settle di pose akhir.
- Gerak sekunder: bayangan tanah mengikuti posisi dan ketinggian,
  cahaya properti (lentera) berpendar berkedip halus, partikel ambient
  (kunang-kunang, debu) jalur organik, kamera tracking/zoom sangat
  pelan dengan easing, parallax bila background berlapis.
- Transisi antar aksi (jalan → berhenti → pose akhir) memakai easing
  dan pose jembatan, bukan potong kasar.
- **Side-scrolling + anti foot-sliding** (terbukti di produksi uji
  2026-12-14): karakter berjalan di tempat menghadap arah gerak,
  background bergeser berlawanan. Kecepatan tanah dihitung dari langkah:
  `kecepatan = panjang langkah / durasi langkah`, dan fase kaki
  digerakkan oleh jarak scroll itu sendiri, bukan waktu — sehingga saat
  scroll melambat (easing berhenti), langkah dan bunyi kontak ikut
  melambat bersama dan tidak ada kaki meluncur. Audit kontak: selisih
  drift kaki tumpu terhadap tanah maksimal 1 px/frame (pembulatan
  raster). Kaki dipotong per segmen (paha, betis, sepatu) dan
  dianimasikan sendi prosedural; sambungan panggul ditutup overlap
  sewarna pakaian agar potongan rig tidak terlihat.
- **Gait empat kaki**: trot memakai pasangan diagonal bergantian
  (depan-dekat + belakang-jauh, lalu sebaliknya), kaki jauh selalu di
  belakang badan dan lebih gelap, kontak mengikuti jarak tanah yang
  sama dengan karakter. Pose ancang/lompat/bertengger memakai rig yang
  sama agar keempat kaki tetap terbaca menumpu.
- Partikel cahaya (kunang-kunang) dibatasi ukuran dan intensitasnya,
  termasuk glow yang sudah tergambar di aset background — bersihkan
  atau kecilkan agar tidak membesar berlebihan di frame akhir.

### 4. Render dan QC

- Komposit per frame (PIL/numpy), encode ffmpeg libx264, master
  720×1280 atau 1080×1920, 60 fps untuk format ini, audio sintesis
  atau VO sebagai lapisan terpisah, verifikasi ffprobe.
- QC frame penuh pada tiap fase cerita: tepi chroma bersih (tidak ada
  halo magenta), kaki menapak garis tanah, properti tidak melayang,
  proporsi konsisten, tidak ada tumpang tindih janggal.
- QC gerak wajib strip 8 frame berurutan saat berjalan (karakter dan
  hewan terpisah) untuk menilai kontak kaki, foot sliding, jumlah kaki
  yang terbaca, dan sambungan potongan rig — frame tunggal tidak cukup
  membuktikan gerak rapi.
- Contact sheet siklus + frame kunci disimpan bersama proyek.

## Batasan jujur

- Pose baru di luar sheet butuh generate aset baru; rig ini tidak
  menciptakan pose yang tidak ada di aset.
- Ekspresi wajah terbatas pada yang tergambar di aset, kecuali sheet
  ekspresi dibuat terpisah.
- Konsistensi antar sheet adalah risiko utama image generation; kunci
  gaya dan ciri karakter di prompt, dan verifikasi sebelum render.
