# Animasi LOGO — Logo Animation

> **Karakteristik scene**: Dampak visual murni selama 3-10 detik. LOGO adalah satu-satunya pemeran utama — material, gerakan, cahaya, dan suara semuanya melayani tujuan "membuat logo ini diingat".
> **Prioritas aktivasi role**: VFX (material+partikel+gerakan) > Art Director (penyesuaian warna brand) > Sound Designer (ritme efek suara).

---

## Karakteristik Scene

| Dimensi | Deskripsi |
|------|------|
| **Ruang** | Tanpa ruang fisik — ruang abstrak/grafis murni. LOGO bisa melayang di kehampaan |
| **Waktu** | 3-10s (sangat singkat). 3s=standar, 5s=ada narasi, 8s=ada cerita |
| **Tujuan inti** | Membuat cara LOGO muncul itu sendiri menjadi memori brand |
| **Pembawa informasi** | Visual 100%. Tanpa dialog, tanpa narasi, sangat sedikit teks (LOGO itu sendiri adalah teks) |

### Parameter pembeda kunci (vs scene lain)

| Parameter | Khas animasi LOGO | Perbandingan dengan scene lain |
|------|-------------|------------|
| **Fokus tunggal** | LOGO menempati 100% frame, tanpa pemeran pendukung | Scene lain punya banyak fokus seperti lingkungan/karakter/produk |
| **Waktu sangat singkat** | 3-10s, setiap frame punya bobot | studio-ad 30-90s, ada waktu untuk berkembang |
| **Material adalah isi** | Material LOGO itu sendiri adalah informasi (kaca→jernih, logam→kokoh, cair→mengalir) | Di scene lain material adalah latar/pendukung |
| **Ritme dinamis** | Bukan ritme narasi, melainkan ritme sinkron visual-audio | studio-ad adalah ritme informasi, sci-fi adalah ritme narasi |
| **Hukum warna brand** | Warna brand harus cocok secara presisi, perbedaan warna tidak bisa ditoleransi | Di scene lain warna brand bisa dipakai lebih fleksibel |

---

## Klasifikasi Material

### Kaitan material-brand

| Material | Asosiasi brand | Saran gerakan | Saran efek suara |
|------|---------|---------|---------|
| **Kaca** | Jernih, halus, premium, teknologi | Cahaya refraksi menyapu + rotasi lambat | Suara denting frekuensi tinggi + resonansi kaca |
| **Logam (dipoles)** | Kokoh, tepercaya, klasik, berwibawa | Kilau pantulan cermin + dorongan masuk dari depan | Resonansi logam frekuensi rendah + dengung |
| **Logam cair** | Mengalir, perubahan, masa depan, AI | Berkumpul dari bentuk cair menjadi wujud | Suara aliran cairan + suara logam mengeras |
| **Partikel berkumpul** | Data, jaringan, terdistribusi, teknologi | Tak terhitung partikel berkumpul dari segala arah menjadi LOGO | Suara desis partikel → frekuensi rendah setelah berkumpul |
| **Tabung neon** | Tren, kehidupan malam, kreatif, muda | Menyala bertahap per segmen + sedikit berkedip | Suara desis arus listrik + dengung neon |
| **Garis cahaya** | Kecepatan, energi, gerak, kompetisi | Berkas cahaya bergerak mengikuti garis LOGO | whoosh + zing frekuensi tinggi |
| **Tinta air** | Tradisional, seni, Timur, koleksi | Noda tinta menyebar membentuk wujud | Suara kuas di kertas + suara tetesan air |
| **Api** | Gairah, energi, kelahiran kembali, panas | Api terbakar membentuk wujud → stabil | crackle api + roar frekuensi rendah |

### Keputusan pemilihan material

```
Apa nilai inti brand?
├─ Teknologi/inovasi → Kaca / logam cair / partikel / hologram
├─ Tradisional/klasik → Logam (dipoles/brushed) / batu / kayu
├─ Kecepatan/olahraga → Garis cahaya / api / logam
├─ Mewah/premium → Logam dipoles + kaca / partikel emas
├─ Muda/tren → Neon / glitch / cair
├─ Seni/budaya → Tinta air / gambar tangan / stop motion
└─ Alam/ramah lingkungan → Partikel (daun/air) / kayu / cahaya dan bayangan
```

---

## Ritme Dinamis

### Model ritme tiga tahap

```
Ritme standar animasi LOGO 3-5s:

Tahap 1: Pemicu (0-30%) — Apa yang menyebabkan LOGO muncul?
  ├─ Cahaya menyapu frame
  ├─ Partikel melayang masuk dari tepi
  ├─ Garis mulai mengalir
  └─ Kekacauan → keteraturan

Tahap 2: Pembentukan (30-70%) — Bagaimana tubuh LOGO muncul?
  ├─ Partikel berkumpul membentuk wujud
  ├─ Garis perlahan menggambar bentuk
  ├─ Logam mengeras/cairan berkumpul
  └─ Dari buram menjadi jelas

Tahap 3: Penegasan (70-100%) — Bagaimana LOGO "mendarat"?
  ├─ Sapuan cahaya terakhir → berhenti mantap
  ├─ Material ditampilkan final (tambah pantulan/highlight terakhir)
  └─ Sisakan 1-2s tampilan diam (agar penonton bisa melihat dengan jelas)
```

### Referensi cepat parameter gerakan

| Jenis gerakan | Deskripsi | Material yang cocok | Rentang parameter |
|---------|------|---------|---------|
| **Berkumpul** | Elemen berkumpul dari segala arah ke tengah | Partikel, cairan, cahaya | Kecepatan berkumpul: 0.3-0.5s, cepat dulu lalu lambat |
| **Muncul perlahan** | Dari buram/transparan menjadi jelas/tidak tembus pandang | Kaca, hologram | Waktu muncul: 1-2s, ease-in-out |
| **Tumbuh** | Garis muncul perlahan dari titik awal ke titik akhir | Garis cahaya, neon | Kecepatan tumbuh: 0.2-0.4s per segmen |
| **Rotasi** | LOGO berputar pada porosnya hingga menghadap depan | Logam, kaca (LOGO 3D) | Rotasi: 90°-360°, ease-out |
| **Mengembang** | Mengembang dari keadaan terkompresi/terlipat | Material 3D apa pun | Waktu mengembang: 0.5-1s |
| **Denyut** | Membesar-mengecil sesaat (penekanan) | Penekanan setelah penegasan | Denyut: ±5%, 1-2 kali, 0.2s/kali |
| **Gerak lambat benda raksasa** | Gerakan berkelanjutan yang sangat lambat (gaya BR2049) | LOGO raksasa, bobot brand | Berlangsung 3-5s, hampir tidak terlihat bergerak |

### Kesesuaian ritme dan brand

| Nuansa brand | Ritme | Jenis gerakan | Efek suara |
|---------|------|---------|------|
| **Cepat/olahraga** | Cepat (durasi total 3-4s) | Garis cahaya + denyut | whoosh ritme cepat + benturan |
| **Tenang/berwibawa** | Lambat (durasi total 6-8s) | Muncul dengan gerak lambat benda raksasa | Dengung frekuensi rendah + resonansi logam |
| **Anggun/premium** | Kecepatan sedang (durasi total 5-6s) | Rotasi kaca + sapuan cahaya | Denting frekuensi tinggi + frasa pendek instrumen gesek |
| **Teknologi/masa depan** | Kecepatan sedang (durasi total 4-5s) | Partikel berkumpul + hologram | Efek suara digital + glitch |
| **Kreatif/seni** | Tidak beraturan | Tinta air/gambar tangan | Suara organik + ruang kosong |

---

## Aturan Penyesuaian Warna Brand

> ART DIRECTOR bertanggung jawab atas nuansa warna (lihat `references/roles/art-director.md`). Bagian ini berfokus pada pencocokan presisi warna brand yang khas animasi LOGO.

### Aturan penanganan warna brand

```
1. Jika pengguna memberikan panduan brand → gunakan nilai hex warna brand secara ketat, jangan diubah
2. Jika pengguna hanya bilang "merah" → pilih merah dalam keluarga warna itu yang paling cocok dengan material (logam pakai merah tua, neon pakai magenta)
3. Warna latar = warna komplementer warna brand atau warna netral (hitam/putih/abu-abu tua), tidak boleh merebut perhatian dari LOGO
4. Jika LOGO itu sendiri multiwarna → latar harus satu warna polos (hitam/putih)
5. Jika LOGO itu sendiri satu warna → latar boleh bergradasi atau bermotif gelap (tetapi saturasinya lebih rendah dari LOGO)
```

### Pemeriksaan kontras LOGO dan latar

```
Warna LOGO vs warna latar → saran kontras:

LOGO warna terang → latar gelap (hitam/abu-abu tua/biru-hitam tua)
LOGO warna gelap → latar terang (putih/abu-abu muda/putih susu)
LOGO berwarna → latar hitam (paling aman)
LOGO putih → latar gelap bertekstur (tidak boleh hitam polos, kalau tidak tidak ada lapisan)

Kasus khusus: LOGO neon → latar sangat gelap (hampir hitam total), agar efek menyala neon maksimal
```

---

## Parameter Role

> Parameter berikut adalah konfigurasi default setiap role untuk scene animasi LOGO. Saat mengaktifkan role terkait, Agent perlu sekaligus merujuk parameter khusus scene di sini.

### Strategi pencahayaan

| Parameter | Nilai |
|------|-----|
| Strategi sumber cahaya utama | Satu backlight kuat + foreground gelap (kesan siluet), atau terang penuh |
| Rasio kontras | 1:8 (siluet) / 1:1 (terang penuh) |
| Suhu warna | RGB bebas |

### Kurva emosi

| Parameter | Nilai |
|------|-----|
| Bentuk kurva | Terus naik |
| Karakteristik kunci | 0-100% naik monoton (tipe akumulasi energi) |

### Kepadatan efek suara

| Parameter | Nilai |
|------|-----|
| Kepadatan Foley | Tidak ada |
| Pentingnya Ambience | Rendah |
| Pemakaian Design SFX | Tinggi (efek suara material + whoosh) |
| Efek suara UI | Rendah |

### Strategi visual

| Parameter | Nilai |
|------|-----|
| Tata letak ruang | LOGO di tengah dengan komposisi absolut, menempati 50-70% frame; latar hitam sangat pekat atau warna brand polos — tanpa lingkungan/tanpa scene/tanpa narasi; foreground opsional: partikel/cahaya terbang masuk dari luar frame membingkai LOGO |
| Strategi kedalaman | 2.5D — tubuh LOGO dengan material 3D punya kesan ketebalan, partikel/cahaya memberi isyarat sumbu Z yang lemah; atau bidang 2D murni |
| Jenis properti inti | LOGO (satu-satunya pemeran utama) → partikel/cahaya/tekstur material (pemeran pendukung) |
| Strategi warna | Warna brand ±10°; hitam putih emas perak sebagai pendukung; ≤2 warna (sangat minimalis dan terkendali) |
| Arah material | Material adalah narasi — logam brushed/logam cair/partikel berkumpul/kaca buram/hologram/tabung neon; satu scene satu arah material utama, jangan mencampur lebih dari 2 jenis |
| Prioritas pusat perhatian visual | ① Tengah LOGO → ② Gerakan material (berkumpul/mengembang/menyala) → ③ Tidak ada (3-10 detik tidak ada waktu melihat lapisan ketiga) |
| Kemurnian ruang | Nol noise — di dalam frame, selain LOGO + gerakan material + partikel, tidak ada apa pun yang lain |

---

## Template Prompt

### Animasi LOGO material

```
LOGO [jenis material], [bentuk/nama brand], tahap [tahap gerakan], [efek pencahayaan], [latar], [nuansa warna brand], [aspect ratio], render sinematik, [resolusi]

Contoh (partikel berkumpul):
"Partikel emas berkumpul membentuk wujud, logo LOGO, partikel terbang masuk dari empat sudut frame ke tengah, saat berkumpul ada ledakan cahaya, latar hitam pekat dengan debu halus, nuansa emas+hitam, 16:9, render sinematik, 4K, particle simulation, volumetric lighting, golden dust"
```

### LOGO tertanam dalam scene

```
[Lingkungan scene], di tengah frame [deskripsi LOGO], [material], [interaksi cahaya lingkungan], [suasana], [aspect ratio]

Contoh (LOGO dalam scene cyberpunk):
"Jalan cyberpunk di malam hujan, di tengah frame LOGO neon hologram raksasa melayang di udara, nuansa biru magenta, tetesan hujan menembus proyeksi hologram menimbulkan gangguan scanline, permukaan tanah basah memantulkan cahaya LOGO, 2.39:1, render sinematik"
```

---

## Referensi Kasus

| ID Kasus | Isi yang bisa dirujuk | Lokasi rujukan |
|---------|-----------|---------|
| NIKE-YCS | Kecocokan split-screen + ritme dinamis | Desain ritme |
| APPLE-WH | Ruang sureal satu shot | LOGO tertanam dalam scene |
| BR2049 | Gerak lambat benda raksasa + hologram yang "tidak sempurna" | Parameter gerakan (gerak lambat benda raksasa) + bahasa efek khusus |

---

## Jebakan Umum

| Jebakan | Cara menghindari |
|------|---------|
| LOGO langsung hilang setelah muncul | Tahap penegasan sisakan 1-2s tampilan diam — penonton perlu melihat dengan jelas |
| Gerakan terlalu cepat sehingga tidak jelas | Durasi total ≥ 3s. Gerakan setiap tahap minimal 0.5s |
| Material tidak cocok dengan brand | Gunakan tabel kaitan material-brand untuk memeriksa: informasi apa yang sedang disampaikan materialmu? |
| Deviasi warna brand | Jika pengguna memberikan hex warna brand, cocokkan secara ketat. Latar tidak boleh menyimpang warnanya |
| Efek suara tidak sinkron dengan gerakan | Hit point efek suara harus sejajar presisi dengan momen LOGO terbentuk |
| Desain berlebihan — LOGO jadi tidak bisa dikenali | Keterbacaan LOGO adalah prioritas tertinggi. Semua gerakan dan material melayani LOGO, bukan menutupi LOGO |
