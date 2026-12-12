# Demo Produk — Product Demo

> **Karakteristik scene**: Produk adalah satu-satunya bintang. Setiap shot menjawab "produk ini bisa apa" dan "kenapa kamu membutuhkannya". Narasi melayani penampilan fitur, penampilan fitur melayani keputusan pembelian.
> **Prioritas aktivasi role**: Writer (pemetaan fitur→narasi) > DP (sudut terbaik produk) > VFX (efek khusus visualisasi fitur) > Director (audit kejelasan informasi).

---

## Karakteristik Scene

| Dimensi | Deskripsi |
|------|------|
| **Ruang** | Panggung penampilan produk + scene penggunaan (di studio + sedikit lokasi luar) |
| **Waktu** | 15-120s / setiap penampilan fitur 3-8s |
| **Tujuan inti** | Membuat penonton memahami fitur produk → menimbulkan keinginan membeli/menggunakan |
| **Pembawa informasi** | Visual produk 60% + label fitur/UI 20% + narasi 20% |

### Parameter pembeda kunci (vs scene lain)

| Parameter | Khas demo produk | Perbandingan dengan scene lain |
|------|------------|------------|
| **Produk adalah fokus tunggal** | Produk menempati 40-60% frame, latar dan orang adalah pendukung | studio-ad bisa memakai aktor/scene sebagai fokus, sci-fi fokusnya pada lingkungan dan suasana |
| **Pemetaan fitur→shot** | Setiap fitur punya skema shot yang jelas (pemetaan satu-satu) | Scene lain memakai emosi/narasi sebagai logika pengorganisasian |
| **Rumus proporsi B-roll** | Ada proporsi A-roll/B-roll yang presisi | studio-ad semuanya A-roll, sci-fi tidak punya konsep ini |
| **Waktu CTA** | Titik penempatan CTA harus didesain | studio-ad punya CTA tetapi tidak wajib ada di setiap video |
| **Overlay UI/label** | Banyak dipakai (nama fitur/panah/data/perbandingan) | Scene lain hampir tidak memakai label UI |

---

## Pemetaan Fitur→Shot

### Prinsip pemetaan

```
Setiap fitur produk = 1-2 shot khusus

Jenis fitur → strategi shot:
├─ Tampilan/desain → Hero Shot (45° + depan) + close-up material (makro)
├─ Operasi/interaksi → Scene penggunaan (medium shot, tangan mengoperasikan produk) + close-up layar UI
├─ Efek/hasil → Perbandingan sebelum-sesudah (split-screen atau transisi dissolve)
├─ Ukuran/portabilitas → Penampilan genggam + perbandingan dengan benda referensi di lingkungan
├─ Kecepatan/performa → Pelacakan dinamis + overlay timer UI
└─ Material/kerajinan → Penampilan rotasi makro + cahaya polarisasi silang untuk menghilangkan pantulan
```

### Template tabel pemetaan

```json
{
  "feature_shot_mapping": [
    {
      "feature": "Nama fitur",
      "feature_type": "Tampilan/Operasi/Efek/Ukuran/Kecepatan/Material",
      "shot_count": 1,
      "shot_type": "Hero Shot / Scene penggunaan / Close-up makro / Perbandingan split-screen / Pelacakan dinamis",
      "duration_est": "4s",
      "camera_movement": "Statis / Dolly lambat / Rotasi",
      "ui_overlay": "Nama fitur + panah atau label data",
      "transition_in": "Hard cut / Dissolve / Match cut",
      "transition_out": "Hard cut / Whoosh transisi fitur"
    }
  ]
}
```

---

## Rumus Proporsi B-roll

### Definisi A-roll vs B-roll

| Jenis | Definisi | Isi dalam demo produk |
|------|------|----------------|
| **A-roll** | Isi utama — produk ada di dalam frame | Penampilan produk, operasi fitur, penyajian hasil |
| **B-roll** | Isi pendukung — membangun suasana dan konteks | Lingkungan penggunaan, reaksi orang, potongan gaya hidup, dekorasi detail |

### Rumus proporsi

```
Demo produk 15s:  A-roll 85% / B-roll 15% (hampir semuanya produk)
Demo produk 30s:  A-roll 70% / B-roll 30%
Demo produk 60s:  A-roll 60% / B-roll 40%
Demo produk 90s+: A-roll 50% / B-roll 50%

Posisi penyisipan B-roll:
  - Di antara segmen fitur (sebagai "titik napas")
  - Keadaan "sebelum pakai" pada perbandingan fitur
  - Pembangunan emosi sebelum CTA penutup
```

---

## Waktu CTA (Call to Action)

### Keputusan posisi CTA

```
Durasi video → posisi dan jumlah CTA:

15s → 1 CTA, di penutup 12-15s
30s → 1 CTA, di penutup 25-30s; opsional: pratinjau CTA di awal 0-3s
60s → 2 CTA: di tengah 25-30s (CTA lembut) + di penutup 55-60s (CTA keras)
```

### Jenis CTA

| Jenis CTA | Bentuk visual | Produk yang cocok |
|---------|---------|---------|
| **CTA keras** | LOGO + produk + teks ("Beli sekarang" "Pelajari lebih lanjut") + URL/QR | Semua produk |
| **CTA lembut** | Produk + satu kalimat tagline (tanpa perintah beli langsung) | Pembangunan brand, produk premium |
| **CTA pratinjau** | Di awal video 2-3s kilasan cepat sebuah ketegangan ("30 detik berikutnya akan mengubah ___ kamu") | Demo panjang (60s+) |

---

## Template Narasi

### Template 1: Tipe Masalah-Solusi (Problem-Solution)

```
Struktur: Masalah(20%) → Pembesaran(20%) → Produk masuk(30%) → Penampilan solusi(20%) → CTA(10%)

0-20%: Tampilkan penderitaan "saat tidak ada produk ini" (didominasi B-roll)
20-40%: Masalah membesar — bukan hanya tidak praktis, melainkan "apa yang terjadi jika tidak diselesaikan"
40-70%: Produk muncul → fitur ditampilkan satu per satu (segmen padat A-roll)
70-90%: "Hasil indah" setelah masalah terselesaikan (B-roll sebagai pendukung)
90-100%: LOGO + CTA

Referensi kasus: APPLE-DB (narasi fitur dengan kepadatan produk)
```

### Template 2: Tipe Tur Fitur (Feature Tour)

```
Struktur: HOOK(10%) → F1(20%) → F2(20%) → F3(20%) → F4(20%) → CTA(10%)

0-10%: Produk tampil (Hero Shot)
10-30%: Penampilan fitur 1 (daya jual inti)
30-50%: Penampilan fitur 2 (daya jual pembeda)
50-70%: Penampilan fitur 3 (nilai tambah)
70-90%: Penampilan fitur 4 (koneksi emosi)
90-100%: LOGO + CTA

Catatan: Urutkan prioritas fitur — fitur yang paling menyentuh diletakkan pertama (bukan yang paling penting, melainkan yang paling menyentuh)
```

### Template 3: Tipe Sehari dalam Hidup (Day in the Life)

```
Struktur: Pagi(20%) → Siang(40%) → Sore(20%) → Malam(20%)

0-20%: Penggunaan pertama produk dalam scene pagi
20-60%: Penggunaan produk yang berkelanjutan dalam berbagai scene siang (montase)
60-80%: Sore — produk membantu pengguna menyelesaikan satu "hal tambahan"
80-100%: Penutup malam + end card brand

Cocok untuk: Produk bawaan/sehari-hari/gaya hidup
```

---

## Parameter Role

> Parameter berikut adalah konfigurasi default setiap role untuk scene demo produk. Saat mengaktifkan role terkait, Agent perlu sekaligus merujuk parameter khusus scene di sini.

### Strategi pencahayaan

| Parameter | Nilai |
|------|-----|
| Strategi sumber cahaya utama | Banyak sumber cahaya kecil dari berbagai sudut, setiap sisi produk terdefinisi |
| Rasio kontras | 1:2-1:3 |
| Suhu warna | 5600K + lampu accent warna produk |

### Kurva emosi

| Parameter | Nilai |
|------|-----|
| Bentuk kurva | Bentuk V (masalah→solusi) |
| Karakteristik kunci | 0-30% menurun, titik balik 30% naik tajam, 70-100% terus di posisi tinggi |

### Kepadatan efek suara

| Parameter | Nilai |
|------|-----|
| Kepadatan Foley | Tinggi (setiap operasi fitur) |
| Pentingnya Ambience | Rendah |
| Pemakaian Design SFX | Sedang (whoosh fitur) |
| Efek suara UI | Sedang-tinggi |

### Strategi visual

| Parameter | Nilai |
|------|-----|
| Tata letak ruang | Produk di midground di tengah atau di posisi 1/3; foreground dilarang menghalangi (fitur produk harus terlihat sepenuhnya); latar sangat minimalis — putih polos/hitam polos/gradasi halus, tanpa elemen yang mengalihkan perhatian |
| Strategi kedalaman | Depth of field dangkal makro — bidang fokus produk tajam, bidang non-fokus bertransisi lembut; blur latar dimaksimalkan; struktur produk itu sendiri sebagai petunjuk kedalaman (highlight tepi/sisi bayangan) |
| Jenis properti inti | Produk (pemeran utama absolut) > tangan operator (hanya sebagai referensi skala dan penampilan interaksi) > tanpa properti lain |
| Strategi warna | Warna asli produk mendominasi + basis netral; dilarang warna accent merebut warna produk; deviasi hue global ≤15° (sangat ketat) |
| Arah material | Level makro — tekstur/sambungan/chamfer/piksel layar harus terlihat; kontras material dipakai untuk pembagian zona fitur (layar kaca vs bingkai logam) |
| Prioritas pusat perhatian visual | ① Titik fitur yang sedang ditampilkan → ② Bentuk keseluruhan produk → ③ LOGO brand |
| Aturan proporsi produk | Hero Shot ≥50% frame; close-up fitur ≥70% frame; end card brand 30-40% |

---

## Template Prompt

```
[Deskripsi produk], keadaan [keadaan fitur], sudut pandang [sudut], pencahayaan [jenis pencahayaan], fotografi produk, latar bersih, [komposisi], kualitas iklan komersial, [aspect ratio], HD 8K

Contoh:
"Smartphone, layar menampilkan aplikasi cuaca, sudut pandang genggam 45°, cahaya utama softbox, fotografi produk, latar putih polos dengan bayangan halus, komposisi rule of thirds (ponsel di 1/3 kiri), kualitas iklan komersial, 16:9, HD 8K"
```

---

## Referensi Kasus

| ID Kasus | Isi yang bisa dirujuk | Lokasi rujukan |
|---------|-----------|---------|
| APPLE-DB | Kepadatan produk + narasi fitur + ritme yang meningkat | Ritme editing + pemetaan fitur |
| NIKE-YCS | Kecocokan split-screen + editing metafora + semangat brand | Struktur narasi + end card brand |
| COSMOS-L | Render material + pemeran utama non-manusia + narasi lingkungan | Penampilan material + desain lingkungan |

---

## Jebakan Umum

| Jebakan | Cara menghindari |
|------|---------|
| Penumpukan daftar fitur tanpa ritme | Gunakan tabel pemetaan fitur→shot, setiap fitur dilengkapi skema shot tersendiri |
| A-roll 100%, tanpa titik napas | Sisipkan B-roll di antara segmen fitur (proporsi minimal 15-30%) |
| CTA mendadak atau hilang | Desain menurut tabel keputusan posisi CTA, CTA keras wajib ada |
| Sudut produk tunggal | Setiap fitur minimal ganti satu sudut (depan/45°/tampak atas/makro) |
| Penampilan fitur terlalu cepat sehingga tidak jelas | Setiap fitur 3-8s, fitur tipe operasi tambahkan slow motion |
