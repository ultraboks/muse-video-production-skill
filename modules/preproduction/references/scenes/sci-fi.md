# Latar Fiksi Ilmiah — Sci-Fi

> **Karakteristik scene**: Membangun dunia yang tidak ada, dan membuat penonton memercayainya. Tantangan intinya bukan "seberapa keren dibuat", melainkan "rasa aturan dunia" — teknologi, lingkungan, dan masyarakat harus konsisten dengan dirinya sendiri.
> **Prioritas aktivasi role**: Art Director (pembangunan worldbuilding) > VFX (bahasa efek khusus teknologi) > DP (estetika benda raksasa+pencahayaan khusus) > Writer (narasi yang digerakkan worldbuilding).

---

## Karakteristik Scene

| Dimensi | Deskripsi |
|------|------|
| **Ruang** | Dunia fiktif — kota/planet/stasiun luar angkasa/ruang virtual. Tanpa batas fisik, sepenuhnya bergantung imajinasi |
| **Waktu** | Tidak terbatas / biasanya 60s+ (worldbuilding butuh waktu untuk dibangun) |
| **Tujuan inti** | Membuat penonton memercayai keberadaan dunia ini + mendorong cerita di dalamnya |
| **Pembawa informasi** | Lingkungan/suasana 50% + karakter 25% + teknologi/efek khusus 15% + dialog 10% |

### Parameter pembeda kunci (vs scene lain)

| Parameter | Khas sci-fi | Perbandingan dengan scene lain |
|------|------------|------------|
| **Dunia adalah fiktif** | Semua elemen visual perlu "diciptakan" dan dijaga konsisten dengan dirinya sendiri | Scene lain berdasarkan dunia nyata, hanya perlu diperindah |
| **Konsistensi teknologi** | Harus ada aturan teknologi, tidak bisa sembarangan (hari ini proyeksi hologram besok mesin tik retro, kecuali itu memang latarnya) | Demo produk hanya perlu menampilkan teknologi produk |
| **Estetika alienasi** | "Tidak seperti Bumi" adalah tujuan estetika inti | studio-ad mengejar "Bumi yang lebih indah", product-demo mengejar "terlihat jelas" |
| **Kebutuhan suasana partikel** | Partikel adalah elemen wajib untuk menciptakan "dunia yang hidup" | Pada iklan studio partikel bersifat opsional, demo produk biasanya tidak memakainya |
| **Permainan skala** | Kontras skala benda raksasa vs benda mungil adalah visual khas sci-fi | Scene lain menjaga skala pada proporsi sehari-hari |

---

## Template Aturan Worldbuilding

> ART DIRECTOR bertanggung jawab atas pembangunan worldbuilding (lihat template pembangunan worldbuilding di `references/roles/art-director.md`). **scene_composition adalah lapisan dasar**: hasilkan dulu tata letak ruang umum/properti inti/pusat perhatian visual/strategi kedalaman setiap scene, lalu di lapisan atasnya tambahkan aturan teknologi sci-fi dan parameter estetika alienasi. Bagian ini berfokus pada aturan teknologi dan pemeriksaan konsistensi yang khas scene sci-fi.

### Deklarasi level teknologi (wajib diisi)

```json
{
  "tech_level": {
    "era": "Masa depan dekat (20-50 tahun) / Masa depan jauh (100-500 tahun) / Masa depan sangat jauh (1000 tahun+) / Sejarah alternatif / Alam semesta paralel",
    "defining_tech": "1-3 teknologi paling kunci di dunia ini (mis.: proyeksi hologram + unggah kesadaran AI + antigravitasi)",
    "tech_visibility": "Teknologi tampak keluar (di mana-mana layar dan kabel) / Teknologi tersembunyi (terlihat seperti alam) / Campuran",
    "power_source": "Dari mana energi semua teknologi berasal?",
    "transportation": "Bagaimana manusia berpindah?",
    "communication": "Bagaimana manusia berkomunikasi?",
    "medical": "Bagaimana manusia berobat/memperpanjang umur?"
  }
}
```

### Daftar periksa konsistensi teknologi

> Setiap proyek sci-fi harus lolos daftar periksa ini. Agent memeriksa satu per satu saat membangun worldbuilding.

- [ ] **Energi konsisten dengan dirinya sendiri**: Semua teknologi punya logika energi yang terpadu (tidak bisa bilang "kendaraan terbang pakai tenaga nuklir, tapi ponsel masih baterai litium")
- [ ] **Pembawa informasi konsisten**: Proyeksi hologram di mana-mana? Atau kacamata AR? Atau kertas? Pilih satu bentuk dominan
- [ ] **Tidak ada "teknologi sihir"**: Setiap elemen teknologi harus punya penjelasan di dalam dunia (tidak perlu menjelaskan prinsipnya, tetapi harus bisa bilang "karena ___ maka ___")
- [ ] **Bangunan cocok dengan teknologi**: Jika dunia punya teknologi antigravitasi → bangunan tidak seharusnya berbentuk kotak; jika dunia kekurangan energi → bangunan seharusnya rendah/di bawah tanah
- [ ] **Hubungan karakter dengan teknologi**: Apakah karakter sudah terbiasa dengan teknologi (tidak takjub), atau teknologi langka (karakter kagum)?
- [ ] **Tidak ada retro yang tidak disengaja**: Kecuali memang latarnya (sejarah alternatif), tidak boleh hari ini proyeksi hologram, besok mesin tik

---

## Parameter Estetika Alienasi

### Strategi visual "tidak seperti Bumi"

| Strategi | Cara mewujudkan | Contoh |
|------|---------|------|
| **Langit bukan biru** | Ubah warna langit (oranye/ungu/hijau/selalu malam/banyak bulan) | Langit oranye debu Los Angeles di BR2049 |
| **Skala tidak wajar** | Bangunan/benda — sangat besar atau sangat kecil. Proporsi manusia dalam frame < 5% | Bangunan raksasa di BR2049 |
| **Cakrawala berbeda** | Cakrawala melengkung (stasiun luar angkasa) / kota vertikal (tanpa cakrawala) / sepenuhnya datar | Padang rumput planet asing di COSMOS-L |
| **Gravitasi abnormal** | Benda melayang / aliran air vertikal / bentuk bangunan yang tidak wajar | — |
| **Cahaya tidak datang dari atas** | Cahaya dari bawah sebagai utama / sumber cahaya banyak arah / cahaya biologis / tanpa bayangan | Cahaya dari bawah permukaan air keemasan di markas Wallace BR2049 |
| **Selalu ada sesuatu yang melayang** | Suasana partikel adalah wajib — abu/salju/debu/serbuk sari/partikel data | Sistem partikel sepanjang film BR2049 |
| **Tumbuhan terasa asing** | Tumbuhan buatan yang menyala / mutasi raksasa / tekstur logam / tanpa tumbuhan | Pohon kering + bunga hologram di BR2049 |

### Pengendalian intensitas estetika alienasi

```
Intensitas 1 (alienasi ringan): Versi masa depan Bumi. Langit masih biru, tetapi bangunan lebih tinggi, sedikit lebih banyak neon.
  → Cocok untuk: Iklan brand masa depan dekat, perangkat wearable

Intensitas 2 (alienasi sedang): Jelas bukan Bumi, tetapi merujuk pada Bumi. Langit berwarna oranye, bangunan berbentuk piramida terbalik.
  → Cocok untuk: Iklan cyberpunk, film pendek kreatif

Intensitas 3 (alienasi berat): Dunia yang sepenuhnya asing. Langit berwarna ungu, gravitasi hanya separuh, tumbuhan bisa menyala.
  → Cocok untuk: Film pendek sci-fi murni, film konsep, latihan pembangunan dunia
```

---

## Parameter Role

> Parameter berikut adalah konfigurasi default setiap role untuk scene fiksi ilmiah. Saat mengaktifkan role terkait, Agent perlu sekaligus merujuk parameter khusus scene di sini.

### Strategi pencahayaan

| Parameter | Nilai |
|------|-----|
| Strategi sumber cahaya utama | Cahaya dari bawah/cahaya samping sebagai utama, banyak suhu warna dicampur, sumber cahaya keras |
| Rasio kontras | 1:8-1:16 |
| Suhu warna | Campuran (neon dingin + lingkungan hangat) |

### Kurva emosi

| Parameter | Nilai |
|------|-----|
| Bentuk kurva | Bergelombang |
| Karakteristik kunci | Naik-turun berkali-kali, puncak setiap gelombang lebih tinggi dari gelombang sebelumnya |

### Kepadatan efek suara

| Parameter | Nilai |
|------|-----|
| Kepadatan Foley | Sedang |
| Pentingnya Ambience | Sangat tinggi (komponen penting worldbuilding) |
| Pemakaian Design SFX | Tinggi (hologram/medan energi) |
| Efek suara UI | Tinggi |

### Strategi visual

| Parameter | Nilai |
|------|-----|
| Tata letak ruang | Didominasi long shot (benda raksasa/kota/planet asing), manusia < 5% frame; lapisan partikel foreground (abu/debu/partikel data) membingkai frame; midground biasanya kosong |
| Strategi kedalaman | Perspektif atmosferik (long shot warnanya condong dingin dan pucat) + kontras skala (manusia sangat kecil vs bangunan sangat besar) |
| Jenis properti inti | Proyeksi hologram / bangunan raksasa / sumber cahaya abnormal (cahaya dari bawah/cahaya biologis) / perangkat teknologi |
| Strategi warna | Warna utama dingin (perak titanium/biru es/hijau baja), warna pendukung hangat satu titik (oranye debu/magenta neon sebagai accent); deviasi hue boleh dilonggarkan hingga 45° |
| Arah material | Didominasi logam/beton/kaca; tekankan rasa aus — karat/debu/grafiti/ketidaksempurnaan scanline |
| Prioritas pusat perhatian visual | ① Benda raksasa/sumber cahaya → ② Manusia → ③ Suasana partikel |
| Intensitas estetika alienasi default | Sedang (2/3) — jelas bukan Bumi tetapi merujuk pada Bumi |

---

## Template Prompt

### Shot pembangun worldbuilding fiksi ilmiah

```
[Deskripsi worldbuilding], cuaca [cuaca/atmosfer], langit [warna langit], bangunan [gaya bangunan], skala [raksasa/sehari-hari], partikel melayang [jenis partikel], nuansa [warna], kesan film sci-fi, frame lebar, [aspect ratio], HD 8K, render sinematik

Contoh:
"Kota masa depan cyberpunk, hujan asam berkabut, langit oranye debu, bangunan brutalisme megastruktur, proporsi manusia dalam frame <3%, partikel abu melayang, nuansa kontras oranye hitam, kesan film sci-fi, frame sangat lebar, 2.39:1, HD 8K, render sinematik, volumetric lighting, atmospheric perspective"
```

### Close-up elemen teknologi

```
[Objek teknologi], [material], [jenis cahaya], [keadaan penggunaan], [interaksi lingkungan], teknologi sci-fi, [aspect ratio], close-up sinematik

Contoh:
"Gelang proyeksi hologram, kaca transparan+logam brushed, cahaya tepi biru es, momen ruas jari memicu proyeksi, di udara terproyeksi antarmuka data semitransparan dengan scanline halus, teknologi sci-fi, 16:9, close-up sinematik, holographic glow, scanlines, chromatic aberration"
```

---

## Referensi Kasus

| ID Kasus | Isi yang bisa dirujuk | Lokasi rujukan |
|---------|-----------|---------|
| BR2049 | Narasi warna + estetika benda raksasa + suasana partikel + sumber cahaya tunggal + proyeksi hologram yang "tidak sempurna" | Rujukan global (kasus sci-fi terkuat) |
| COSMOS-L | Render material + pemeran utama non-manusia + narasi lingkungan + cahaya alami (warna hangat dalam sci-fi) | Desain karakter + skema material |

---

## Jebakan Umum

| Jebakan | Cara menghindari |
|------|---------|
| Worldbuilding tidak konsisten (hari ini hologram besok mesin tik) | Periksa satu per satu dengan daftar periksa konsistensi teknologi |
| Terlalu bergantung pada "neon=cyberpunk" | Cyberpunk bukan hanya neon — kuncinya adalah kontras "teknologi tinggi kehidupan rendah" |
| Mengabaikan suasana partikel | Dunia sci-fi membutuhkan partikel agar lingkungan "hidup" — setiap scene minimal 1 jenis partikel |
| Teknologi terlalu sempurna (proyeksi hologram tanpa cacat) | Belajar dari BR2049 — hologram punya scanline/pergeseran warna/kedipan |
| Frame terlalu bersih (tidak ada jejak kehidupan) | Dunia sci-fi membutuhkan rasa kasar — karat/debu/grafiti/aus |
| Karakter tidak takjub pada teknologi | Kecuali karakter baru pertama kali melihatnya, teknologi adalah keseharian — tidak perlu setiap kali menampilkan "ekspresi takjub" |
