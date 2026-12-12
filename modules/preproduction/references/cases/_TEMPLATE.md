# _TEMPLATE.md — Templat Bedah Kasus

> Petunjuk penggunaan: salin file ini menjadi `references/cases/<id>.md`, lalu isi mengikuti templat.
> Setelah selesai, jalankan `python scripts/build_index.py --check && python scripts/build_index.py --write` untuk memperbarui INDEX.md secara otomatis.
>
> **Prinsip penulisan**:
> - Setiap bagian peran memakai format "nama teknik: wujud konkretnya", agar Agent bisa langsung mengekstraknya sebagai injeksi prompt peran.
> - Hindari pernyataan generik ("tonenya indah" → tidak berguna). Berikan parameter yang bisa dieksekusi ("warna utama #B85C38, tekankan kontras oranye hangat dan biru-hitam pekat" → berguna).
> - Setiap teknik diberi label "skenario yang cocok", agar Agent tahu kapan mengutip bagian ini.
> - Nama teknik di YAML frontmatter usahakan singkat (2-6 kata), konsisten dengan penamaan kasus yang sudah ada (`--check` akan mendeteksi nama yang mirip).
>
> **Penjelasan field frontmatter**:
> - `type` — film / commercial / short-film / music-video / experimental / animation / documentary / logo-animation
> - `primary_scene` / `secondary_scene` — pilih dari tipe scene yang didefinisikan di SKILL.md §pohon keputusan routing. Jalankan `python scripts/build_index.py --list-scenes` untuk melihat nilai yang tersedia saat ini. primary otomatis dianggap relasi strong, secondary otomatis dianggap reference.
> - `primary_scene` / `secondary_scene` hanya boleh dipilih dari tipe scene yang didefinisikan pohon routing SKILL.md; `--check` akan menolak nilai ilegal.
> - `techniques.creative` — hanya diisi untuk tipe commercial, tipe lain biarkan `[]`
> - `styles` — tag gaya, format `[cyberpunk, epic, dreamy]`, bebas dinamai; `--check` akan menampilkan gaya yang sudah ada
> - `scene_relations.extra_strong/extra_reference` — relasi scene tambahan di luar primary/secondary, biasanya dibiarkan `[]`

***

# —

---
id: SHORT-ID
name: "Nama karya lengkap (Indonesia/asli)"
type: film
year: 'YYYY'
director: "Sutradara/studio"
primary_scene: studio-ad
secondary_scene: studio-ad
tags:
- kata kunci 1
- kata kunci 2

techniques:
narrative:
- teknik 1
- teknik 2
cinematography:
- teknik 1
- teknik 2
color:
- teknik 1
vfx:
- teknik 1
sound:
- teknik 1
creative: []

styles: []

scene_relations:
extra_strong: []
extra_reference: []

---

## Meta Informasi

| Field | Nilai |
|------|-----|
| ID | Pengenal singkat, mis. `BR2049` |
| Nama | Nama karya lengkap (Indonesia/asli) |
| Tipe | film / commercial / short-film / music-video / experimental / animation / documentary / logo-animation |
| Tahun | YYYY |
| Sutradara/Studio | |
| Sinematografer | |
| Durasi | mm:ss |
| Brand/Klien | (wajib untuk iklan) |
| Kata kunci | Dipisah koma, 3-5 buah |
| Scene utama | Pilih dari tipe scene yang didefinisikan di SKILL.md §pohon keputusan routing. Jalankan `build_index.py --list-scenes` untuk melihat nilai yang tersedia. |
| Scene pendukung | Sama seperti di atas |
| Tautan tonton | URL (opsional tapi sangat disarankan) |

---

## Tag Teknik

> Bagian ini adalah ringkasan teknik dari isi (boleh memuat deskripsi rinci). Data rujukan silang INDEX.md bersumber dari field `techniques:` di YAML frontmatter di atas.
> Nama teknik di frontmatter jaga tetap singkat (2-6 kata); di sini boleh dijabarkan.

- **Naratif**:
- **Kamera**:
- **Warna**:
- **Efek visual**:
- **Suara**:
- **Kreativitas iklan**: (tag khusus iklan)

---

## Teknik Naratif (→ Writer)

> Pakai format "nama teknik: wujud konkret + parameter yang bisa dieksekusi". Satu teknik satu bagian.

###

- **Wujud**: (apa yang konkret terjadi di adegan/bagian ini)
- **Cara**: (teknik/struktur apa yang dipakai kreator)
- **Bisa dipindahkan**: (bagaimana teknik ini bisa dipakai di proyek serupa)
- **Skenario yang cocok**: (studio-ad / sci-fi / product-demo /...)

###

...(setiap kasus disarankan 2-4 teknik naratif)

---

## Bahasa Kamera (→ DP)

> Format sama seperti di atas. Fokus: posisi kamera, gerakan, pencahayaan, komposisi, kedalaman bidang, rasio aspek.

###

- **Wujud**:
- **Parameter teknis**: (ukuran shot / cara bergerak / panjang fokal lensa / pengaturan cahaya)
- **Bisa dipindahkan**:
- **Skenario yang cocok**:

...(setiap kasus disarankan 3-5 teknik kamera)

---

## Warna/Art (→ Art Director)

> Format: gunakan tabel untuk menyajikan korespondensi scene→warna. Setiap scene disertai kata kunci emosi.

| Scene/Bagian | Warna utama (hex) | Warna pendukung (hex) | Emosi | Alasan desain |
|-----------|-----------|-----------|------|---------|
| | `#XXXXXX` | `#XXXXXX` | | |

### Poin desain dunia/scene

- (prinsip inti gaya art)
- (elemen khas properti/kostum/lingkungan)

---

## Bahasa Efek Visual (→ VFX)

###

- **Wujud**:
- **Gagasan realisasi**: (CG / komposit live-action / sistem partikel /...)
- **Bisa dipindahkan**:

...(setiap kasus disarankan 2-3 teknik efek visual)

---

## Desain Suara (→ Sound Designer)

###

- **Wujud**:
- **Lapisan suara**: (relasi proporsi dialog / ambience / musik / efek suara)
- **Bisa dipindahkan**:

...(setiap kasus disarankan 2-3 teknik desain suara)

---

## Strategi Kreatif (→ khusus iklan)

> Hanya diisi untuk tipe commercial. Fokus: pesan brand, psikologi audiens, desain titik ingatan.

###

- **Wujud**:
- **Tujuan brand**:
- **Bisa dipindahkan**:

---

## Petunjuk Kesesuaian

> Saat Agent memuat kasus ini, baca bagian ini dulu untuk menilai cepat apakah cocok untuk proyek saat ini.

- **Skenario paling cocok**: (kapan kasus ini paling patut dikutip)
- **Skenario tidak cocok**: (kapan tidak patut dikutip)
- **Prioritas rujukan**: (rujukan inti / referensi pelengkap / peminjaman teknik tertentu)

---

## Sumber Referensi

- Di balik layar:
- Wawancara sutradara:
- Artikel analisis teknis:
- Video bedah film:

***

## Lampiran Bedah Film (→ replikasi presisi)

> **Hanya diisi untuk kasus berkualitas tinggi.** Saat pengguna menilai kualitas kasus sangat tinggi, Agent melakukan pencatatan mendalam shot demi shot.
>
> **Alur analisis**: video_analyze dua lintasan saling silang → tabel bedah + timecode dikonfirmasi pengguna → ffmpeg ekstrak frame per shot → vision_analyze verifikasi satu per satu kecocokan isi-deskripsi → tulis.
> **Prinsip kunci**: kalibrasi timecode dulu baru ekstrak frame. Pengenalan landmark/bangunan/gerakan kamera oleh video_analyze tidak bisa diandalkan; wajib diverifikasi vision_analyze per frame. Item koreksi ditandai ★ di sel terkait, tidak ditulis sebagai blok catatan terpisah.

### Ringkasan urutan shot (dikelompokkan per scene)

> Untuk ringkasan manual. Tabel standar 11 kolom, storyboard tertanam (`![shot N](assets/CASE-ID/frame_XX.jpg)`), tidak menulis blok catatan di bawah tabel.

#### Scene 1: ()

| # | Timecode | Durasi | Ukuran shot | Gerakan kamera | Komposisi | Tone + scene | Karakter | Efek suara | Fungsi naratif | Efek visual | Storyboard |
|---|--------|------|------|------|------|----------|------|------|----------|------|--------|
| 1 | 00:00–01.5 | 1.5s | Wide | Statis |... |... |... |... |... |... | ![shot 1](assets/CASE-ID/frame_01.jpg) |

#### Scene 2:...

### Ritme naratif (→ Writer)

**Kurva ritme keseluruhan film**: (mulai lambat→makin cepat→berhenti di klimaks→penutup bersih)

| Scene | Jumlah shot | Total durasi | Durasi rata-rata | Ciri ritme |
|------|:---:|------|------|------|
| 1 · |... |... |... |... |

**Distribusi fungsi naratif**: (memperkenalkan dunia→mengembangkan keajaiban→klimaks emosi→penutup brand)

**Transisi**: (hard cut/dissolve/...), (ada tidaknya transisi efek).

### Urutan bahasa kamera (→ DP)

**Distribusi gerakan kamera**: (statis/follow/push-pull/pan-tilt masing-masing berapa persen)

**Distribusi ukuran shot**: (wide/medium/close-up masing-masing berapa shot)

**Pola komposisi**: (subjek tunggal di tengah/kedalaman simetris/skyline lebar dll., tandai ciri inti dengan proporsi tertinggi)

**Urutan durasi shot**: (daftar durasi tiap shot, tandai terpendek/terpanjang beserta isi terkait)

**Fokal dan pencahayaan**: (tele menengah makro/menengah/makro masing-masing untuk scene apa, kurva perubahan suhu warna cahaya)

**Paparan berulang**: (bila ada elemen inti yang muncul berkali-kali, catat perubahan sudut+cahaya+karakter tiap kemunculan)

### Urutan tone + pembangunan scene (→ Art Director)

| Scene | Warna utama (hex) | Warna pendukung (hex) | Suhu warna | Arah sumber cahaya | Properti inti | Pusat visual | Tata ruang |
|------|-----------|-----------|------|---------|---------|---------|---------|
| 1· |... |... |... |... |... |... |... |

**Kurva perubahan suhu warna**: (urutan nilai, tandai titik balik kunci)

**Evolusi arah sumber cahaya**: (difus lembut→cahaya samping→backlight→cahaya datar dll.)

**Poin reproduksi material**: (material konkret + warna hex + rasio pencahayaan)

**Strategi warna**: (warna landmark dipertahankan + warna tema diinjeksikan / proporsi tone hangat / gradien spektrum dll.)

### Urutan desain karakter (→ Writer + Art Director + DP + Sound)

> Bila tidak ada karakter inti, tandai "film ini tidak punya karakter inti (tanpa dialog/tanpa narasi/tanpa tokoh bernama)", cukup daftar posisi kemunculan kelompok.

| Shot | Kemunculan karakter | Perilaku | Ciri visual | Isyarat suara |
|------|---------|------|---------|---------|
|... |... |... |... |... |

**Ringkasan fungsi karakter**: (satu kalimat merangkum peran naratif karakter/kerumunan dalam film)

### Urutan efek suara (→ Sound)

> ⚠️ Ekstraksi frame tidak bisa memverifikasi suara; berikut berdasarkan validasi silang video_analyze. Tandai tingkat keyakinan.

| Scene | Timecode | Efek suara | Tipe | Lapisan (dB) | Keyakinan |
|------|--------|------|------|---------|:---:|
|... |... |... | Foley/ambience/efek perayaan | Depan/jauh | Sedang |

**Arsitektur lapisan suara**: (distribusi proporsi Foley/ambience/musik, ada tidaknya lapisan narasi)

**Teknik khusus**: (strategi pemisahan frekuensi / pencocokan ritme foley / pemrosesan miniatur dll.)

### Urutan efek visual (→ VFX)

| Scene | Shot | Efek visual | Tipe | Tantangan teknis kunci |
|------|:---:|------|------|------|
|... |... |... |... |... |

**Kurva kepadatan efek**: (distribusi ringan→sedang→berat, tandai scene puncak)

### Frame pilihan storyboard

| # | Shot terkait | Timecode | Poin teknik | Path |
|---|:---:|--------|---------|------|
| 1 | 1 | 00:01.0 | (DP/AD/VFX masing-masing bisa mengekstrak info apa dari frame ini) | assets/CASE-ID/frame_01.jpg |

> Storyboard disimpan di `references/cases/assets/<CASE-ID>/`, file kasus merujuknya dengan path relatif.
> Jumlahnya sesuai video sebenarnya, mencakup semua scene inti dan titik teknik kunci.
> Cara konsumsi: DP (referensi komposisi) → ambil frame_01 yang serupa; Art Director (sampling spektrum) → lebih akurat daripada deskripsi teks; Storyboard (referensi image_gen) → komposisi seperti ini, subjek diganti produk pengguna, tone dijaga konsisten.

### Tabel cepat pemetaan konsumsi

| Peran | Tahap aktivasi | Baca lapisan bedah | Kegunaan storyboard |
|------|:---:|------|------|
| Writer | P2/P4 | §Ritme naratif (distribusi durasi/penanda fungsi/kurva ritme) + §Urutan desain karakter (bila ada karakter) | Frame titik balik naratif + frame kemunculan karakter |
| DP | P4 | §Urutan bahasa kamera (ukuran shot/gerakan/komposisi/fokal/cahaya) + §Urutan desain karakter (bila ada karakter) | Frame referensi framing + frame referensi proporsi karakter |
| Art Director | P3 | §Urutan tone + pembangunan scene (tone/cahaya/ruang/properti/pusat visual/material/suhu warna) + §Urutan desain karakter (bila ada karakter) | Frame referensi spektrum+ruang+properti+material+cahaya + frame referensi tampilan karakter |
| Sound Designer | P5 | §Urutan efek suara (titik pemicu/tipe/lapisan) + §Urutan desain karakter (bila ada karakter) | Tidak langsung — durasi menyimpulkan kepadatan ritme + kemunculan karakter menyimpulkan waktu suara |
| VFX | P6 | §Urutan efek visual (tipe/waktu/teknik kunci/kepadatan) | Frame referensi efek (partikel/komposit/transisi) |
| Storyboard | P6 | Keseluruhan + storyboard | Referensi komposisi image_gen |
