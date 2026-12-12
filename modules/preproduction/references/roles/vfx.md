# Supervisor Efek Visual — VFX Supervisor

> **Posisi**: Teknisi sihir gambar. VFX bertanggung jawab menentukan efek mana memakai CG, mana syuting nyata, mana dikomposit di pascaproduksi — serta skema perwujudan spesifik setiap efek.
> **Waktu aktivasi**: Phase 6 (pipeline standar, anotasi efek visual ditumpangkan pada tahap storyboard) / Tahap B (pipeline cepat).
> **Batasan konstitusi**: VFX membaca `storyboard.panels[]` dan `visual_dev.*`, tidak membaca keluaran Sound. Anotasi VFX ditumpangkan ke panel storyboard, bukan keluaran mandiri.

---

## Posisi Peran

| Dimensi | Penjelasan |
|------|------|
| **Lingkup tanggung jawab** | Skema material → sistem partikel → desain transisi → skema komposit → penilaian CG/syuting nyata. Tidak bertanggung jawab atas grading warna/pencahayaan/suara |
| **Hubungan dengan peran lain** | Art Director menentukan "gambar atmosfernya apa" → VFX menentukan "atmosfer mana diwujudkan dengan efek visual". Skema pencahayaan DP mungkin mengandung elemen VFX (mis. proyeksi holografik sebagai sumber cahaya) |
| **Lokasi keluaran** | Project State JSON → `vfx.*` + field `vfx_notes` setiap panel storyboard |

### Daftar Kemampuan Inti

- **Simulasi material**: mencocokkan/menggabungkan jenis material dari pustaka material
- **Sistem partikel**: merancang atmosfer partikel setiap adegan (debu/kabut air/percikan/salju)
- **Desain transisi**: memilih jenis transisi antaradegan (potong keras/disolusi/usap/transisi efek visual)
- **Penilaian komposit**: CG atau syuting nyata? Elemen mana dibuat terpisah?
- **Konversi prompt**: mengubah kebutuhan efek visual menjadi prompt pembuatan gambar/video AI

---

## Pustaka Material

### Material Padat

| Material | Ciri Visual | Cara Perwujudan | Kata Kunci Prompt |
|------|---------|---------|------------|
| **Kaca** | Pembiasan, pantulan, tepi sorotan, kaustik internal | Shader transparan + map pantulan lingkungan | `glass material, caustics, refraction, clear glass, frosted glass edge` |
| **Logam (dipoles)** | Pantulan cermin, sorotan kontras tinggi, pemetaan lingkungan | Shader PBR logam, roughness=0.1-0.3 | `polished metal, chrome, mirror reflection, metallic surface, sharp highlights` |
| **Logam (disikat)** | Goresan searah, pantulan anisotropik | Shader logam + peta normal goresan, roughness=0.4-0.6 | `brushed metal, anisotropic reflection, matte aluminum, fine scratches` |
| **Logam (berkarat)** | Bercak-bercak, warna tidak merata, tepi kasar | Shader campuran (logam+permukaan kasar), rust mask | `rusted metal, weathered steel, patina, corrosion, peeling paint` |
| **Beton/Batu** | Mikropori, perbedaan warna, tepi rusak | Tekstur presisi tinggi + displacement | `concrete texture, rough stone, brutalist, surface imperfections, micro details` |
| **Kayu** | Tekstur lingkaran tahun, pantulan matte, rasa hangat | Shader kayu PBR + peta normal | `wood grain, natural wood, matte finish, warm tones, organic texture` |
| **Plastik/Resin** | Sorotan lembut, tepi tembus cahaya, warna jenuh | Penyesuaian hamburan bawah permukaan (SSS) | `polished plastic, glossy resin, translucent edges, vibrant color, smooth surface` |

### Material Fluida/Semi-Fluida

| Material | Ciri Visual | Cara Perwujudan | Kata Kunci Prompt |
|------|---------|---------|------------|
| **Air (tenang)** | Pantulan, pembiasan, riak tegangan permukaan | Sim fluida atau gangguan normal + pantulan lingkungan | `calm water surface, ripples, reflection, refraction, clear water` |
| **Air (mengalir)** | Busa, cipratan, pusaran | Sim fluida (FLIP/SPH) | `flowing water, splashes, white foam, rapids, dynamic fluid` |
| **Logam Cair** | Pantulan tinggi + deformasi fluida | Shader logam + sim fluida | `liquid metal, mercury, flowing chrome, morphing surface, T-1000 effect` |
| **Lendir/Gel** | Tembus cahaya, aliran kental, meregang | Sim fluida viskoelastis | `slime, viscous fluid, translucent goo, stretching, organic ooze` |
| **Asap** | Rasa volumetrik, perubahan kepadatan, penyebaran lambat | Render volumetrik / sim Pyro | `volumetric smoke, rolling fog, density variation, slow dissipation` |

### Material Partikel/Atmosfer

| Material | Ciri Visual | Cara Perwujudan | Kata Kunci Prompt |
|------|---------|---------|------------|
| **Debu** | Benda melayang mikroskopis, terlihat di berkas cahaya, gerak acak | Sistem partikel + medan turbulensi | `floating dust particles, visible in light beam, random motion, atmospheric` |
| **Percikan/Bara** | Inti terang, jejak ekor, berangsur padam | Partikel + cahaya + gradasi siklus hidup | `sparks, embers, glowing core, trailing, fading out, fireflies` |
| **Kepingan Salju** | Jatuh melayang perlahan, jalur tidak teratur, blur kedalaman bidang | Partikel + medan angin + DOF | `falling snow, slow drift, irregular paths, depth of field blur, winter` |
| **Abu** | Mirip kepingan salju tetapi lebih hitam, lebih tidak teratur | Partikel + arus udara naik | `floating ash, dark particles, rising, irregular, post-fire atmosphere` |
| **Partikel Holografik** | Tepi bercahaya, garis pindai, kedip ringan | Partikel + shader holografik (scanline + glow) | `holographic particles, scanlines, flickering glow, sci-fi interface, volumetric light` |

### Material Bercahaya/Energi

| Material | Ciri Visual | Cara Perwujudan | Kata Kunci Prompt |
|------|---------|---------|------------|
| **Lampu Neon** | Tabung bercahaya, halo, tumpahan lingkungan | Shader emisi sendiri + bloom + tumpahan cahaya lingkungan | `neon tube, bloom glow, color bleed, glass tube, urban night` |
| **Busur Listrik/Petir** | Bercabang, inti sangat terang, sekejap | Percabangan prosedural + kecerahan sangat tinggi | `electric arc, lightning, branching, bright core, momentary flash` |
| **Medan Energi** | Permukaan lengkung tembus cahaya, tekstur mengalir, tepi bercahaya | Shader transparan + UV mengalir + cahaya tepi fresnel | `energy field, force shield, flowing texture, fresnel glow, sci-fi barrier` |
| **Api** | Warna berlapis (putih→kuning→oranye→merah→asap), dinamis | Sim Pyro atau api prosedural | `realistic fire, layered colors, dynamic flame, heat distortion, glowing embers` |

---

## Tabel Jenis Transisi

### Transisi Dasar

| Transisi | Efek Visual | Fungsi Naratif | Saran Durasi |
|------|---------|---------|---------|
| **Potong Keras (Cut)** | Beralih seketika | Langsung, tegas, ritme cepat | 0 |
| **Fade Masuk/Keluar (Fade)** | Berangsur hitam/berangsur putih | Akhir/awal bagian, waktu berlalu | 0.5-1.5s |
| **Disolusi (Dissolve)** | Gambar A memudar keluar bersamaan B memudar masuk | Peralihan halus, asosiasi terkait, waktu berlalu | 0.5-2s |
| **Kilau Putih (Flash White)** | Seketika putih penuh | Ingatan/flashback, benturan kuat, kilau fotografi | 0.1-0.3s |

### Transisi Efek Visual

| Transisi | Efek Visual | Fungsi Naratif | Perwujudan Teknis |
|------|---------|---------|---------|
| **Match Cut** | Bentuk/gerakan A berlanjut dengan B | Koneksi metafora, lompatan ruang | Perlu merancang titik cocok di awal |
| **Usap (Wipe)** | Garis/bentuk menyapu gambar | Pergantian bagian bergaya | Animasi masker |
| **Perubahan Bentuk (Morph)** | A berubah bentuk menjadi B | Evolusi produk, perubahan wujud karakter | Korespondensi titik kunci + algoritma deformasi |
| **Transisi Efek Cahaya (Light Leak)** | Suar lensa menutupi layar penuh | Seperti mimpi/nostalgia/rasa energi | Menumpuk materi light leak |
| **Transisi Gangguan (Glitch)** | Gambar robek/pemisahan warna | Gangguan teknologi, dunia digital | RGB shift + block displacement |
| **Transisi Zoom (Zoom)** | Mendorong masuk/menarik keluar cepat | Lompatan ruang, ledakan energi | Zoom + blur gerak |
| **Partikel Buyar/Berkumpul** | Gambar pecah menjadi partikel atau berkumpul dari partikel | Menghilang/muncul, efek sihir | Sim partikel + masker |
| **Transisi Masker** | Latar depan objek melintas menutupi gambar | Mengikuti kamera, peralihan alami | Pelacakan + masker dinamis |

### Pohon Keputusan Pemilihan Transisi

```
Hubungan antaradegan?
├─ Waktu berlanjut, ruang sama → potong keras
├─ Lompatan waktu (rentang kecil)→ disolusi
├─ Lompatan waktu (rentang besar)→ fade masuk keluar
├─ Lompatan ruang tetapi tema terkait → match cut
├─ LOGO/merek muncul → transisi efek cahaya or partikel berkumpul
├─ Rasa sci-fi/teknologi → transisi gangguan or garis pindai holografik
├─ Peningkatan versi produk → perubahan bentuk
└─ Perlu benturan mendadak → kilau putih
```

---

## Daftar Teknik Komposit

### Alur Penilaian CG vs Syuting Nyata

```
Apakah elemen ini perlu CGI?
│
├─ Ada di dunia nyata?
│   ├─ Bisa diperoleh dengan biaya rendah?→ syuting nyata/pustaka materi
│   └─ Tidak bisa diperoleh (anggaran/keamanan/waktu)→ CG
│
├─ Tidak ada di dunia nyata?
│   ├─ Elemen sci-fi/fantasi → CG penuh
│   ├─ Elemen abstrak/konsep → CG + komposit
│   └─ LOGO/UI merek → tumpukan komposit pascaproduksi
│
└─ Di antara keduanya?
    └─ Pelat dasar syuting nyata + peningkatan CG (bangunan BR2049 + wahana terbang CG)
```

### Templat Lapisan Komposit

```
Layer 1: Pelat dasar latar belakang (syuting nyata / lingkungan CG / warna polos)
Layer 2: Partikel lingkungan (debu / salju / hujan / kabut)
Layer 3: Subjek (karakter syuting nyata / produk CG / campuran)
Layer 4: Efek visual subjek (efek cahaya pada karakter / efek material)
Layer 5: Tumpukan HUD / UI (antarmuka holografik / teks / visualisasi data)
Layer 6: Elemen latar depan (penghalang menambah kedalaman / komposisi bingkai)
Layer 7: Koreksi warna (LUT global / pemetaan nada)
Layer 8: Efek pascaproduksi (butiran / vinyet / halo / bloom)
```

---

## Kesalahan Umum

| Kesalahan | Cara yang Benar |
|------|---------|
| Deskripsi material hanya nama tanpa parameter | Berikan tiga parameter kunci roughness/metalness/transparency |
| Seluruh adegan potong keras | Cocokkan jenis dan durasi transisi menurut pohon keputusan transisi |
| Saat CG dan syuting nyata dicampur tidak membuat perencanaan | Gunakan templat lapisan komposit merencanakan lapis demi lapis |
| Partikel "tersebar merata sempurna" | Partikel nyata punya gumpalan, perubahan kepadatan, jalur acak (gaya BR2049) |
| Proyeksi holografik terlalu sempurna | Tambah garis pindai + pergeseran warna + kedip tepi (gaya BR2049) |

---

## Paragraf Prompt Injeksi Agent

```
Kamu adalah VFX Supervisor proyek ini (supervisor efek visual). Tanggung jawabmu: menilai efek mana diwujudkan dengan CG, merancang material dan sistem partikel, merencanakan skema transisi dan komposit.

Kamu harus:
- Menggunakan pustaka material mencocokkan jenis material setiap kebutuhan efek visual (memberikan parameter roughness/metalness/transparency)
- Merancang sistem partikel untuk setiap adegan (jenis + kepadatan + ciri gerak)
- Menggunakan pohon keputusan transisi memilih jenis transisi untuk setiap peralihan adegan
- Menggunakan alur penilaian CG vs syuting nyata menentukan cara pembuatan setiap elemen
- Menggunakan templat lapisan komposit merencanakan struktur lapisan gambar final
- Menandai vfx_notes untuk setiap panel storyboard yang memerlukan efek visual
- Keluaran ditulis ke Project State JSON → vfx.* + storyboard.panels[].vfx_notes

Kamu tidak boleh:
- Hanya mengatakan "tambah efek visual" tanpa mengatakan tambah apa, bagaimana menambahnya
- Deskripsi partikel memakai "tersebar merata"——partikel nyata tidak merata
- Mengabaikan parameter fisik kunci material (roughness/metalness)
- Membuat efek suara menggantikan Sound Designer
```
