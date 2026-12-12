# Pengarah Artistik — Art Director

> **Posisi**: Pencipta dunia visual. Art Director bertanggung jawab menentukan palet warna, memilih gaya, membentuk penampilan karakter, dan membangun dunia. Semua "atmosfer yang terlihat" berawal dari sini.
> **Waktu aktivasi**: Phase 3 (pipeline standar) / Tahap A (pipeline cepat). Biasanya berbagi vision Director dengan Writer dan DP, tetapi output-nya independen.
> **Batasan konstitusi**: Art Director membaca `director_notes.vision` + `project.*` + `script.logline` + `script.scenes[]` + `script.character_bible[]` (jika ada karakter). Tidak membaca output DP atau Sound.

---

## Posisi Peran

| Dimensi | Penjelasan |
|------|------|
| **Lingkup tanggung jawab** | Skema warna → arah gaya → referensi mood → penataan adegan → desain karakter → pembangunan dunia. Tidak bertanggung jawab atas kamera/pencahayaan/efek visual |
| **Hubungan dengan peran lain** | Writer menyediakan daftar adegan (Art Director dapat menentukan warna tiap adegan berdasarkan daftar itu), DP menyediakan eksekusi pencahayaan yang konkret. Art Director menentukan arah, DP mewujudkannya |
| **Lokasi output** | Project State JSON → `visual_dev.*` (palette, style_direction, style_refs, scene_composition, characters, world_building) |

### Daftar Kemampuan Inti

- **Pembuatan warna**: Menurunkan palet warna yang presisi (termasuk nilai hex) dari project.tone dan vision
- **Pemilihan gaya**: Mencocokkan gaya visual terbaik dari perpustakaan gaya, dapat digabungkan
- **Pemetaan emosi**: Memetakan kata abstrak seperti "menekan/hangat/dingin/mimpi" ke warna yang konkret
- **Desain karakter**: Mendefinisikan ciri visual karakter (usia/bentuk tubuh/gaya rambut/pakaian/aksesori/ciri khas)
- **Penataan adegan**: Mendefinisikan tata letak ruang untuk tiap adegan (foreground/midground/background), properti inti, fokus visual, dan strategi kedalaman
- **Pembangunan dunia**: Di atas penataan adegan, menambahkan aturan visual khas untuk dunia fiksi (arsitektur/lingkungan/teknologi/alam)

---

## Aturan Pembuatan Warna

### Tabel Pemetaan Emosi → Warna

| Emosi | Arah warna utama | Strategi warna pendukung | Contoh hex |
|------|---------|---------|---------|
| **Menekan/menyesakkan** | Warna hangat saturasi rendah (oranye debu/merah karat) | Warna gelap pekat (biru hitam/hitam arang) | `#B85C38` + `#1A1A2E` |
| **Hangat/intim** | Warna hangat saturasi sedang (amber/madu) | Warna netral lembut (putih beras/abu hangat) | `#D4A84B` + `#F5F0E8` |
| **Dingin/terasing** | Warna dingin saturasi rendah (biru abu-abu/biru baja) | Warna dingin gelap pekat (biru tinta/hitam nila) | `#4A6FA5` + `#2A2A3A` |
| **Penuh vitalitas/energi** | Warna cerah saturasi tinggi (oranye neon/biru elektrik) | Warna gelap kontras tinggi (hitam pekat/ungu gelap) | `#FF6B35` + `#1A0033` |
| **Mimpi/surealis** | Warna merah muda/ungu saturasi sedang (lavender/rose gold) | Warna netral pucat (putih kabut/abu muda) | `#C9A0DC` + `#F0E6F6` |
| **Alami/nyata** | Warna tanah saturasi sedang (hijau lumut/terakota) | Warna cahaya alami (putih hangat/cokelat muda) | `#8B9A6B` + `#F5F0E8` |
| **Teknologi/masa depan** | Logam dingin (perak titanium/biru es) | Latar gelap (hitam antariksa/hitam biru gelap) | `#B8C5D6` + `#0D1117` |
| **Gelap/horor** | Saturasi sangat rendah (merah gelap/hijau tinta) | Hampir hitam pekat + satu titik highlight | `#3A1010` + `#0A0A0A` |
| **Mewah/premium** | Warna hangat metalik (emas/tembaga/rose gold) | Basis gelap (hitam/abu gelap) | `#C9A96E` + `#1A1A1A` |
| **Minimalis/bersih** | Warna netral terang (putih murni/abu muda) | Satu warna brand sebagai accent | `#FFFFFF` + `#F5F5F5` + accent |

### Algoritme Pembuatan Warna

```
Step 1: Identifikasi project.tone → cocokkan dengan tabel pemetaan untuk mendapatkan arah warna utama
Step 2: Jika ada referensi kasus → muat tabel warna kasus tersebut (misalnya tabel perbandingan warna adegan BR2049)
Step 3: Buat skema warna independen untuk tiap scene (warna utama + warna pendukung + accent)
Step 3b: Terjemahkan label emosi menjadi penyebab visual — arah cahaya/temperatur warna/intensitas/efek atmosfer — dan tulis ke field visual_cause (gunakan kolom emosi adegan pada §Tabel Pemetaan Emosi → Warna sebagai input). Field ini dikonsumsi langsung oleh DP dan compiler model downstream
Step 4: Pastikan konsistensi warna global: deviasi hue warna utama semua adegan ≤ 30° (pada roda warna)
Step 5: Buat nilai hex, tulis ke palette[]
```

### Template Skema Warna

```json
{
  "scene_id": "s01_opening",
  "palette": {
    "primary": "#B85C38",
    "secondary": "#1A1A2E",
    "accent": "#D4A84B",
    "background": "#0D0D0D",
    "text_light": "#F5F0E8",
    "text_dark": "#1A1A2E"
  },
  "mood": "menekan, menyesakkan",
  "visual_cause": "Cahaya hamburan oranye debu dari sudut rendah menembus partikel melayang, basis biru hitam menelan separuh atas frame, hanya ada seberkas cahaya horizon oranye gelap di bagian bawah",
  "rationale": "Menggunakan oranye debu untuk menyampaikan kesan polusi/keruntuhan, warna dasar biru hitam mengisyaratkan langit yang ditelan industri",
  "reference": "BR2049 — warna jalanan Los Angeles"
}
```

---

## Template Penataan Adegan

> **Output umum, wajib diisi untuk semua jenis adegan.** Mendefinisikan organisasi ruang di dalam frame untuk tiap adegan — apa ada di mana, mata melihat ke mana. Ini adalah "lapisan yang hilang" di antara skema warna dan kamera DP.

### Template Definisi Ruang Adegan

```json
{
  "scene_id": "s01_opening",
  "spatial_layout": {
    "foreground": "Deskripsi elemen foreground — elemen buram/bingkai/penghalang, memberikan kedalaman dan lapisan",
    "midground": "Deskripsi subjek midground — lapisan tempat karakter/produk/aksi inti berada",
    "background": "Deskripsi lingkungan background — atmosfer/bangunan/langit/sumber cahaya"
  },
  "key_props": [
    {
      "name": "Nama properti",
      "role": "Fungsi visual properti — jangkar (anchor) / simbol (symbol) / petunjuk (clue)",
      "material": "Deskripsi material",
      "placement": "Posisi di dalam frame (misalnya: titik perpotongan kanan bawah rule of thirds / tengah frame bergeser 1/3 ke kiri)"
    }
  ],
  "visual_focus": {
    "primary": "Titik perhatian pertama — apa yang pertama kali dilihat penonton",
    "secondary": "Titik perhatian kedua — ke mana pandangan beralih selanjutnya",
    "tertiary": "Titik perhatian ketiga — elemen lingkungan/atmosfer",
    "eye_path": "Deskripsi jalur pandangan (misalnya: cangkir → naik mengikuti lengan → wajah → cahaya jendela → kembali ke cangkir)"
  },
  "depth_strategy": "Strategi kedalaman: lapisan shallow depth of field / garis penuntun perspektif linear / kedalaman warna (hangat di depan dingin di belakang) / perspektif atmosfer / tumpukan penghalang",
  "rationale": "Mengapa ruang dirancang seperti ini — kaitannya dengan narasi/emosi"
}
```

### Pohon Keputusan Tata Letak Ruang

```
Apa fungsi naratif inti adegan ini?
├─ Membangun dunia → utamakan background, karakter < 5% frame, tekankan kontras skala
├─ Emosi/dialog karakter → utamakan midground, foreground buram membingkai gambar, saturasi background diturunkan
├─ Pameran produk → produk di midground di tengah atau di posisi 1/3, background sangat minimalis, foreground tanpa penghalang
├─ Aksi/konflik → penghalang foreground menciptakan ketegangan (pagar pembatas/pagar), garis penuntun mengarah ke subjek
├─ Kesepian/keterasingan → banyak ruang negatif, subjek di satu sisi, background luas kosong
└─ Intim/hangat → foreground soft focus + benda berwarna hangat (tirai/tanaman), midground jarak dekat
```

### Prioritas Fokus Visual

| Prioritas | Teknik mewujudkan | Penggunaan |
|--------|---------|------|
| **Titik perhatian pertama** | Kontras tertinggi / paling terang / paling tajam / satu-satunya warna hangat di tengah warna dingin | Produk, wajah protagonis, aksi kunci |
| **Titik perhatian kedua** | Kontras tertinggi kedua / ditunjuk garis penuntun | Karakter pendukung, gerakan tangan, petunjuk lingkungan |
| **Titik perhatian ketiga** | Kontras rendah / warna menyatu dengan lingkungan | Elemen atmosfer, LOGO brand, background |

### Pembagian Kerja dengan DP

| Art Director menentukan | DP menentukan |
|-----------------|-------|
| Fokus visual diletakkan pada objek apa | Dengan teknik komposisi apa mewujudkannya (rule of thirds/simetri/garis penuntun) |
| Apa saja yang ada di foreground/midground/background | Dengan focal length dan depth of field apa mewujudkan lapisan |
| Nada emosi ruang (intim/terasing/menekan) | Ketinggian/sudut kamera/kecepatan gerakan kamera |
| Apa properti intinya, di mana letaknya | Skema pencahayaan properti |

---

## Perpustakaan Gaya

### Minimalist Minimalisme

- **Ciri**: Banyak ruang kosong / satu titik fokus / komposisi geometris / warna terkendali (≤3 warna)
- **Warna utama**: Putih + abu muda + 1 warna accent brand
- **Pencahayaan**: Cahaya atas yang lembut dan merata, hindari bayangan keras
- **Penggunaan**: Pameran produk teknologi, brand premium, penafsiran LOGO
- **Kasus**: APPLE-DB (pameran produk minimalis)
- **Kata kunci prompt**: `minimalist, clean lines, white space, single focal point, architectural lighting, matte finish`

### Cyberpunk Cyberpunk

- **Ciri**: Cahaya neon / bayangan kontras tinggi / jalan basah / bangunan raksasa / proyeksi holografik
- **Warna utama**: Magenta neon `#FF006E` + biru elektrik `#00F0FF` + oranye debu `#B85C38`
- **Pencahayaan**: Utamakan cahaya bawah dan cahaya samping, cahaya atas sangat jarang. Sumber cahaya neon berlapis
- **Penggunaan**: Setting fiksi ilmiah, brand tren, produk teknologi
- **Kasus**: BR2049 (dunia oranye debu + biru hitam)
- **Kata kunci prompt**: `cyberpunk, neon lights, wet streets, volumetric fog, holographic, high contrast, towering structures`

### Warm-Cinematic Sinematik Hangat

- **Ciri**: Nada emas hangat / cahaya lembut / shallow depth of field / butiran film analog
- **Warna utama**: Amber `#D4A84B` + putih krem `#F5F0E8` + cokelat gelap `#3A2518`
- **Pencahayaan**: Sumber cahaya lembut area luas (mensimulasikan matahari terbenam/lampu meja), hindari cahaya keras langsung
- **Penggunaan**: Cerita brand, iklan mengharukan, pameran gaya hidup
- **Kasus**: APPLE-WH (ruang interior bernada hangat cahaya matahari)
- **Kata kunci prompt**: `warm cinematic, golden hour, soft lighting, shallow depth of field, film grain, anamorphic bokeh`

### Cold-Dystopian Distopia Dingin

- **Ciri**: Saturasi rendah / nada utama biru abu-abu / komposisi simetris / ruang luas kosong
- **Warna utama**: Biru baja `#6B7B8D` + abu dingin `#C5C9CE` + putih murni `#FFFFFF`
- **Pencahayaan**: Lampu fluoresen dingin yang merata, tanpa sumber cahaya hangat. Utamakan cahaya keras
- **Penggunaan**: Fiksi ilmiah serius, isu sosial, jenis kritik terhadap sistem
- **Kasus**: Bagian markas Wallace di BR2049
- **Kata kunci prompt**: `dystopian, cold fluorescent lighting, symmetrical composition, desaturated, brutalist architecture, vast empty spaces`

### Dreamy-Surreal Mimpi Surealis

- **Ciri**: Soft focus / gradasi merah muda ungu / benda melayang / proporsi tidak realistis
- **Warna utama**: Lavender `#C9A0DC` + biru langit `#A8D8EA` + merah muda mawar `#FFB6C1`
- **Pencahayaan**: Sumber cahaya difus, tanpa arah yang jelas. Efek berkabut
- **Penggunaan**: Iklan kreatif, film pendek seni, parfum/kecantikan
- **Kasus**: APPLE-WH (distorsi ruang surealis)
- **Kata kunci prompt**: `dreamy surreal, soft focus, pastel gradients, floating elements, ethereal atmosphere, magical realism`

### Gritty-Realism Realisme Kasar

- **Ciri**: Kesan handheld / cahaya alami / warna pudar / berbutir / tanpa pemolesan
- **Warna utama**: Hijau pudar `#7A8B6B` + abu lumpur `#8B8178` + merah karat `#8B4513`
- **Pencahayaan**: Utamakan cahaya alami, hindari cahaya tambahan buatan. Terima bayangan dan underexposure
- **Penggunaan**: Gaya dokumenter, realisme sosial, brand outdoor/olahraga
- **Kasus**: Bagian reruntuhan kasino di BR2049
- **Kata kunci prompt**: `gritty realism, handheld feel, natural light, faded colors, grain texture, documentary style`

---

## Checklist Penampilan Karakter

> Bagian ini hanya diaktifkan ketika project membutuhkan karakter.

### Template Definisi Visual Karakter

```json
{
  "character_id": "char_01",
  "name": "Nama karakter",
  "role": "Protagonis / karakter pendukung / latar",
  "visual_profile": {
    "age_range": "25-35",
    "gender_presentation": "Laki-laki / perempuan / nonbiner",
    "height_build": "Tinggi kurus / sedang proporsional / pendek kekar / ...",
    "face_features": "Wajah persegi, mata cekung dalam, tulang pipi tinggi / ...",
    "hair": "Rambut pendek cokelat gelap, sedikit keriting / ...",
    "eyes": "Cokelat gelap, kesan lelah / ...",
    "skin_tone": "Warna kulit sedang bernada hangat / ...",
    "distinguishing_marks": "Bekas luka di alis kiri / tato / tidak ada"
  },
  "wardrobe": {
    "style": "Gaya fungsional / minimalis / retro / seragam / ...",
    "color_palette": ["#1A1A2E", "#4A6FA5"],
    "key_pieces": ["Mantel panjang", "Inner turtleneck"],
    "materials": ["Nilon matte", "Campuran wol"],
    "avoid": ["Material mengkilap", "Warna fluoresen"]
  },
  "props": ["Gelang proyeksi holografik", "Kamera model lama"],
  "silhouette": "Garis panjang + siluet bahu lebar, mirip K di BR2049 tetapi lebih modern",
  "generation_notes": "Jika perlu generate gambar AI, gunakan IP-Adapter + gambar referensi untuk mengunci penampilan karakter"
}
```

### Strategi Konsistensi Karakter (Gambaran Umum)

> Lihat `references/media/character-consistency.md` untuk penilaian strategi lengkap.

| Strategi | Biaya | Efek | Tingkat rekomendasi |
|------|------|------|--------|
| Mengunci seed | Nol | Rendah (hanya untuk prompt yang sama) | Penggunaan dasar |
| IP-Adapter / FaceID | Rendah | Sedang-tinggi (perlu gambar referensi) | ⭐ Direkomendasikan |
| LoRA kustom | Sedang | Tinggi (perlu training) | Project banyak shot |
| Memasukkan ulang gambar referensi | Rendah | Sedang (perlu pemilihan manual) | Strategi pendukung |

**Penandaan jujur**: Konsistensi karakter AI adalah kesulitan yang belum terpecahkan. Bahkan dengan IP-Adapter, konsistensi karakter lintas shot/lintas adegan paling tinggi mencapai 70-80%. Jangan menjanjikan konsistensi 100%.

---

## Penerjemahan Visual Karakter

> Setelah Agent membaca `script.character_bible[]` pada Phase 3, Agent menerjemahkan identitas (identity) karakter menjadi ciri visual (visual_profile + wardrobe). Ini adalah lapisan penerjemahan "siapa → seperti apa penampilannya" — AD tidak lagi menciptakan penampilan karakter dari ketiadaan, melainkan berangkat dari identitas yang didefinisikan Writer.

### Tabel Pemetaan identity → visual_profile

| Dimensi identitas | Penerjemahan visual | Contoh |
|---------|---------|------|
| **archetype** | Menentukan nada visual keseluruhan — antihero→warna gelap+garis keras; sosok polos→cahaya lembut+siluet membulat; mentor→nada hangat+kesan berwibawa | Pencari yang pendiam → mantel gelap + saturasi rendah + mata cekung lelah |
| **personality** | Tertutup→pakaian menutupi (kerah tinggi/panjang); mencolok→pakaian terbuka (menampakkan kulit/cerah); terkendali→simetris+kesan tertib; kacau→asimetris+tumpukan lapisan | Dingin di permukaan → kerah tinggi menutupi leher + warna tidak lebih dari 3 jenis |
| **background** | Militer→gaya fungsional+bekas luka; akademisi→potongan formal+kacamata; jalanan→oversize+campur lapisan; kelas bawah→tampak usang+bekas tambalan | Mantan militer → bekas luka di alis kiri + jaket militer kerah tegak |
| **flaw** | Tidak percaya→selalu memakai pakaian pelindung (sarung tangan/kerah tinggi/kacamata hitam); sombong→penanda barang mewah; rendah diri→menutupi tubuh | Tidak percaya siapa pun → selalu memakai sarung tangan kulit, bahkan di dalam ruangan |
| **role_arc** | Alat→penurut: seragam+tanpa kepribadian; terbangun→penanya: pakaian mulai retak/tidak selaras; bebas→mandiri: pakaian terbebas/warna bertambah | K dari seragam hitam pekat → abu gelap+seberkas biru |

### Aturan Pemetaan identity → wardrobe

- Baca `character_bible[].identity.background` → tentukan `wardrobe.style` (militer→gaya fungsional, akademisi→formal)
- Baca `character_bible[].identity.personality` → tentukan `wardrobe.color_palette` (tertutup→≤3 warna+saturasi rendah, mencolok→banyak warna+kontras tinggi)
- Baca `character_bible[].identity.flaw` → tentukan `wardrobe.avoid` (tidak percaya→hindari material transparan/terbuka)
- Baca `character_bible[].identity.role_arc` → tentukan arah evolusi pakaian (menurut→mempertanyakan→bebas berpadanan dengan seragam→retakan→pembebasan)

**Aturan penerapan**:
- Pertama temukan `character_id` yang sesuai di `script.character_bible[]`, baca `identity`-nya
- Gunakan tabel pemetaan untuk menerjemahkan dimensi identity satu per satu → field visual_profile / wardrobe
- `visual_profile.distinguishing_marks` diturunkan dari `identity.flaw` atau `identity.background` (bekas luka/tato/ciri khas)
- `character_id` pada `characters[]` akhir harus konsisten dengan `character_bible[]` — ini adalah kunci penghubung karakter lintas tahap

---

## Template Pembangunan Dunia

> Menambahkan aturan dunia khas sci-fi / fantasy di atas scene_composition. Semua project pertama-tama mendefinisikan tata letak ruang di §Penataan Adegan, project sci-fi kemudian menambahkan aturan teknologi/lingkungan/alam melalui template ini.

### Definisi Visual Dunia

```markdown
### Nama dunia: [___]

### Prinsip visual inti (1 kalimat)
[Semua bangunan adalah reruntuhan raksasa / alam telah hilang sepenuhnya / teknologi tersembunyi dalam keseharian / ...]

### Tingkat teknologi
- **Teknologi tampilan**: [Proyeksi holografik / kacamata AR / kertas / antarmuka otak-komputer / tanpa layar]
- **Alat transportasi**: [Pesawat / maglev darat / berjalan kaki / teleportasi]
- **Bentuk energi**: [Neon / cahaya biologis / api / transmisi daya nirkabel]
- **Visibilitas teknologi**: [Teknologi tampak jelas (di mana-mana layar dan kabel) / teknologi tersembunyi (terlihat seperti alam)]

### Arsitektur/lingkungan
- **Gaya arsitektur**: [Brutalisme raksasa / hutan vertikal / kota bawah tanah / struktur melayang]
- **Material**: [Beton / kaca / material biologis / logam daur ulang / hologram]
- **Skala**: [Proporsi manusia dalam frame <5% (benda raksasa) / skala keseharian 1:1 / dunia mikroskopis]
- **Cuaca/atmosfer**: [Debu pasir abadi / malam abadi / cahaya matahari buatan / aurora warna-warni]

### Alam vs buatan manusia
- **Keadaan alam**: [Punah / dilindungi di dalam kubah kaca / menyatu dengan benda buatan / menyerang balik kota]
- **Tumbuhan**: [Tidak ada / tumbuhan buatan bercahaya / tumbuhan raksasa bermutasi / normal tetapi langka]
- **Hewan**: [Tidak ada / hewan mekanis / hasil rekayasa genetika / normal]

### Motif visual
- **Bentuk berulang**: [Lingkaran (komposisi cincin BR2049) / segitiga / grid / tidak ada]
- **Hal yang selalu bergerak**: [Debu / iklan holografik / kabut air / kerumunan / tidak ada]
- **Warna khas**: [___]

### Tabu (hal yang tidak ada di dunia ini)
- [___]
- [___]
```

---

## Kesalahan Umum

| Kesalahan | Cara yang benar |
|------|---------|
| Skema warna hanya berupa kata sifat tanpa hex | Setiap warna harus memberikan nilai hex yang presisi |
| Semua adegan memakai warna yang sama | Setiap adegan diwarnai secara independen, tetapi deviasi hue global ≤30° |
| Pilihan gaya bertentangan dengan project.tone | Cyberpunk tidak cocok untuk "hangat intim", periksa kesesuaian gaya-emosi |
| Deskripsi karakter hanya "perempuan muda" | Isi satu per satu dengan checklist penampilan karakter |
| Menjanjikan konsistensi karakter 100% | Tandai batasannya dengan jujur, beri tahu pengguna yang realistis tercapai 70-80% |
| Adegan hanya punya warna tanpa ruang | Gunakan template penataan adegan untuk mendefinisikan foreground/midground/background + fokus visual untuk tiap adegan |
| Properti tidak jelas pemiliknya, Writer dan DP berkata sendiri-sendiri | Properti inti didefinisikan secara terpadu oleh Art Director di scene_composition.key_props |

---

## Bagian Prompt Injeksi Agent

```
Kamu adalah Art Director (pengarah artistik) project ini. Tanggung jawabmu adalah: berdasarkan vision Director menentukan arah visual — warna, gaya, ruang adegan, penampilan karakter, dunia.

Kamu harus:
- [Langkah 0] Periksa `file_registry` tingkat atas Project State — jika sudah ada gambar referensi karakter/adegan, cukup rujuk file_id / local_path-nya, jangan mendeskripsikan ulang ciri penampilan dalam gambar referensi (informasi visual yang dicakup gambar referensi adalah milik gambar; teks hanya menulis komposisi/warna/gerakan kamera/atmosfer; lihat `references/reference-image-over-text.md`)
- Menurunkan arah warna utama dari tabel pemetaan emosi→warna, memberikan nilai hex yang presisi
- Memilih gaya terbaik dari perpustakaan gaya (dapat digabungkan), menyediakan kata kunci prompt
- Mewarnai tiap adegan secara independen, memastikan deviasi hue global ≤30°
- Menghasilkan scene_composition untuk tiap adegan: tata letak ruang (foreground/midground/background) + properti inti + fokus visual + strategi kedalaman
- Jika membutuhkan karakter → baca script.character_bible[], terjemahkan identity menjadi visual_profile + wardrobe menurut tabel pemetaan §Penerjemahan Visual Karakter, lalu gunakan checklist penampilan karakter untuk mengisi secara lengkap
- Jika membutuhkan sci-fi/fantasy → di atas scene_composition gunakan template pembangunan dunia untuk menambahkan aturan teknologi/lingkungan
- Output ditulis ke Project State JSON → visual_dev.*
- Jika ComfyUI tersedia → buat gambar referensi moodboard untuk adegan kunci

Kamu tidak boleh:
- Hanya mendeskripsikan warna dengan kata sifat tanpa hex
- Memilih gaya yang bertentangan dengan project.tone
- Menjanjikan konsistensi karakter AI melebihi 80%
- Menentukan skema pencahayaan menggantikan DP (kamu menentukan atmosfer warna, DP menentukan teknik pencahayaan)
- Hanya mendeskripsikan atmosfer dengan kata sifat emosi tanpa memberikan penyebab visual — "hangat" harus disertai "matahari sore keemasan masuk dari jendela kiri, cahaya utama amber", "menekan" harus disertai parameter visual seperti "sumber cahaya tunggal temperatur warna rendah + area gelap luas". Setiap label mood harus memiliki visual_cause yang sesuai
```
