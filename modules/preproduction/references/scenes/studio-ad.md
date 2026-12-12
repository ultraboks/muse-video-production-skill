# Iklan Studio — Studio Ad

> **Karakteristik scene**: Narasi visual brand dalam lingkungan terkontrol. Pencahayaan, komposisi, properti, pengarahan aktor — semuanya bisa dikontrol, setiap piksel adalah hasil desain.
> **Prioritas aktivasi role**: DP (pencahayaan+posisi kamera) > Art Director (nuansa warna+properti) > Director (audit ritme dan penyampaian informasi).

---

## Karakteristik Scene

| Dimensi | Deskripsi |
|------|------|
| **Ruang** | Di dalam studio terkontrol / jumlah scene terbatas (biasanya 1-3 set studio) / pencahayaan bisa dimanipulasi sepenuhnya |
| **Waktu** | 15-90s / pengendalian ritme presisi hingga frame |
| **Tujuan inti** | Menyampaikan informasi brand + menciptakan titik memori (bukan menceritakan kisah utuh) |
| **Pembawa informasi** | Visual 70% + narasi/dialog 20% + teks/LOGO 10% |

### Parameter pembeda kunci (vs scene lain)

| Parameter | Khas iklan studio | Perbandingan dengan scene lain |
|------|------------|------------|
| **Tingkat kontrol pencahayaan** | 100% (cahaya di dalam studio sepenuhnya bisa didesain) | sci-fi mengandalkan simulasi CG, product-demo sering memakai cahaya alami |
| **Pilihan posisi kamera** | Bebas 360° (tanpa batas ruang) | product-demo terbatas sudut produk, sci-fi mengandalkan kamera virtual CG |
| **Pengarahan aktor** | Elemen inti (ada karakter manusia sungguhan) | product-demo biasanya hanya tangan/operator, sci-fi didominasi karakter CG |
| **Properti** | Semuanya bisa dikontrol, adalah elemen desain | sci-fi semuanya CG, product-demo menjadikan produk itu sendiri satu-satunya properti |
| **Ritme** | Presisi hingga frame (standar iklan) | sci-fi digerakkan narasi, animasi LOGO digerakkan gerakan |

---

## Skema Pencahayaan

> Pencahayaan iklan studio adalah keputusan teknis terpenting. ART DIRECTOR menentukan arah nuansa warna, DP mewujudkannya di atas template ini.

### Template posisi kamera-pencahayaan

```
Tata letak posisi kamera umum scene studio:

        Latar (papan latar yang bisa diganti/green screen)
        ┌──────────────────┐
        │                  │
        │   [Produk/Aktor] │
        │                  │
        └──────────────────┘
         ↑               ↑
      [Rim Light]    [Rim Light]
     (belakang samping atas 45°)    (belakang samping atas 45°)
                   
                   
    [Key Light] ————→ Subjek ←———— [Fill Light]
   (depan samping 30-45°)       ↑         (sisi berlawanan, cahaya lembut)
                   
                   [Kamera]
              (tepat di depan atau sedikit menyamping)
```

### Template konfigurasi pencahayaan

```json
{
  "lighting_setup": {
    "style": "Pencahayaan subtraktif / Pencahayaan tiga titik / High-key / Low-key",
    "key_light": {
      "type": "Softbox besar (4x6ft) atau kain kupu-kupu+spotlight",
      "position": "Depan samping subjek 30-45°, sedikit di atas subjek",
      "color_temp": "5600K (cahaya siang) atau 3200K (nuansa hangat)",
      "intensity": "100%"
    },
    "fill_light": {
      "type": "Reflektor atau softbox berdaya rendah",
      "position": "Sisi berlawanan subjek, sedikit di bawah key light",
      "intensity": "25-50% (mengontrol rasio kontras)"
    },
    "rim_light": {
      "type": "Spotlight kecil + honeycomb",
      "position": "Belakang samping atas subjek 45°, satu di kiri dan satu di kanan",
      "intensity": "50-75%",
      "note": "Fungsi: memisahkan subjek dari latar. Produk gelap wajib ditambah, latar putih boleh dihilangkan"
    },
    "background_light": {
      "type": "Cahaya difus / cuci dinding LED berwarna",
      "purpose": "Menerangi latar secara merata atau menciptakan efek gradasi",
      "note": "Jika latar adalah warna brand, perlu cocok presisi dengan warna brand"
    },
    "practical_lights": [
      "Sumber cahaya di dalam frame (lampu meja/layar/tabung neon), sebagai motivasi sumber cahaya"
    ]
  }
}
```

---

## Template Posisi Kamera

### Posisi kamera standar iklan produk

| Posisi kamera | Sudut | Ukuran shot | Fungsi | Proporsi dari keseluruhan video |
|------|------|------|------|-----------|
| **Hero Shot** | Depan sedikit dari atas | Medium shot-close-up | Sudut terbaik produk, shot terpenting | 25-30% |
| **Penampilan 45°** | Depan samping 45° | Medium shot | Menampilkan ketebalan dan desain sisi produk | 15-20% |
| **Close-up detail** | Makro tepat di depan | Extreme close-up/insert | Material, kerajinan, fitur kunci | 20-25% |
| **Scene penggunaan** | Depan/sedikit menyamping | Medium shot-long shot | Produk sedang "digunakan" | 15-20% |
| **End card brand** | Depan di tengah | — | LOGO + produk + CTA | 5-10% |

---

## Template Daftar Properti

```markdown
### Kebutuhan properti

| Properti | Jenis | Jumlah | Kegunaan | Cara mendapatkan |
|------|------|------|------|---------|
| [Produk] | Pemeran utama | 1-3 (warna/sudut berbeda) | Subjek pemotretan | Disediakan klien atau model 3D |
| [Properti latar] | Suasana | N | Membangun suasana scene | Pustaka aset atau CG |
| [Properti genggam] | Interaksi | 1-3 | Digenggam aktor/model tangan | Benda nyata atau CG |
| [Properti pencahayaan] | Sumber cahaya | N | Motivasi sumber cahaya di dalam frame | Benda nyata |
```

---

## Template Pengarahan Aktor

```json
{
  "talent": {
    "count": "1-3 orang (sedikit lebih baik — iklan studio bukan drama ansambel)",
    "roles": [
      {
        "type": "Pengguna produk",
        "action": "Menggunakan/mengoperasikan/menampilkan produk",
        "focus": "Hubungan tangan dan produk, wajah bukan fokus",
        "wardrobe": "Netral/sederhana, tidak merebut perhatian dari produk"
      },
      {
        "type": "Duta brand",
        "action": "Menatap langsung ke kamera, menyampaikan informasi brand",
        "focus": "Ekspresi wajah + tatapan mata + bahasa tubuh",
        "wardrobe": "Nuansa warna brand atau warna kontras"
      }
    ],
    "direction_notes": [
      "Arah tatapan aktor: melihat produk > melihat kamera > melihat kejauhan. Durasi melihat kamera ≤ 20%",
      "Kecepatan gerakan 20% lebih lambat dari normal (visual iklan perlu 'terlihat jelas')",
      "Hindari gerakan kecil seperti berkedip cepat/menelan (close-up akan membesarkannya)"
    ]
  }
}
```

---

## Parameter Role

> Parameter berikut adalah konfigurasi default setiap role untuk scene iklan studio. Saat mengaktifkan role terkait, Agent perlu sekaligus merujuk parameter khusus scene di sini.

### Strategi pencahayaan

| Parameter | Nilai |
|------|-----|
| Strategi sumber cahaya utama | Sumber cahaya lembut besar (softbox/kain kupu-kupu), bersih dan segar |
| Rasio kontras | 1:2-1:4 |
| Suhu warna | Keseimbangan cahaya siang 5600K |

### Kurva emosi

| Parameter | Nilai |
|------|-----|
| Bentuk kurva | Mulai lambat→makin kuat→puncak di akhir |
| Karakteristik kunci | 0-40% pembangunan, 40-80% mempercepat, 20% terakhir langsung menuju brand |

### Kepadatan efek suara

| Parameter | Nilai |
|------|-----|
| Kepadatan Foley | Sedang (operasi produk adalah kunci) |
| Pentingnya Ambience | Sedang |
| Pemakaian Design SFX | Rendah |
| Efek suara UI | Rendah |

### Strategi visual

| Parameter | Nilai |
|------|-----|
| Tata letak ruang | Didominasi midground (produk/aktor menempati 40-60% frame); foreground opsional — elemen warna brand yang blur sebagai bingkai alami atau tanpa foreground (sangat minimalis); latar bisa dikontrol — warna polos/gradasi/cuci dinding warna brand |
| Strategi kedalaman | Pelapisan depth of field dangkal (foreground blur/midground tajam/latar soft focus); sumber cahaya depan-belakang berselang-seling menciptakan kedalaman ruang; hindari perspektif atmosferik (di dalam studio tidak ada kabut) |
| Jenis properti inti | Tubuh produk (properti hero) > properti interaksi genggam > properti suasana latar; saturasi properti latar harus lebih rendah dari warna produk |
| Strategi warna | Warna brand + basis netral (putih/abu-abu/hitam); warna accent ≤1; deviasi hue global ≤20° (ketat) |
| Arah material | Material produk harus terlihat jelas (matte/glossy/logam/kaca) → skema pencahayaan perlu disesuaikan secara khusus; material properti latar tidak merebut perhatian |
| Prioritas pusat perhatian visual | ① Produk (Hero Shot menempati 40-60% frame) → ② LOGO/teks brand → ③ Ekspresi aktor/gerakan tangan |
| Emosi ruang | Terkontrol/bersih/presisi — setiap piksel didesain, tanpa elemen acak |

---

## Template Prompt

> Agent menggunakan template ini saat menghasilkan prompt image_gen untuk scene iklan studio.

```
[Deskripsi produk], [material], sudut pandang [sudut], pencahayaan [gaya pencahayaan], [nuansa warna], latar [gaya latar], komposisi [metode komposisi], fotografi iklan komersial, [aspect ratio], HD 8K, kualitas studio foto

Contoh:
"Cangkir kopi keramik putih, permukaan matte, sudut pandang depan samping 45°, cahaya utama softbox + cahaya pendukung reflektor emas hangat, nuansa amber + krem, latar putih sangat minimalis, komposisi rule of thirds (cangkir di 1/3 kanan), fotografi iklan komersial, 16:9, HD 8K, kualitas studio foto, fotografi produk"
```

---

## Referensi Kasus

| ID Kasus | Isi yang bisa dirujuk | Lokasi rujukan |
|---------|-----------|---------|
| APPLE-WH | Transisi sureal + ilusi satu shot + emosi warna | Skema gerakan kamera + desain transisi |
| APPLE-DB | Kepadatan produk + editing kecepatan tinggi + narasi sangat minimalis | Ritme editing + strategi narasi |
| BR2049 | Prinsip sumber cahaya tunggal + pencahayaan subtraktif | Skema pencahayaan |

---

## Jebakan Umum

| Jebakan | Cara menghindari |
|------|---------|
| Pencahayaan terlalu banyak dan berantakan (penyakit khas pemotretan studio) | Tetapkan dulu 1 sumber cahaya utama, yang lain hanya melengkapi. Rujuk pencahayaan subtraktif BR2049 |
| Posisi kamera semuanya dari depan | Sisi penampilan 45° minimal menempati 15%, close-up detail minimal menempati 20% |
| Properti merebut perhatian pemeran utama | Saturasi properti latar harus lebih rendah dari warna produk |
| Akting aktor berlebihan | Kecepatan gerakan 20% lebih lambat dari normal, waktu tatapan melihat produk > melihat kamera |
| Produk terlalu kecil dalam frame | Dalam Hero Shot produk seharusnya menempati 40-60% frame |
