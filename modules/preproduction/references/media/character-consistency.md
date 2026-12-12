# Strategi Konsistensi Karakter — Character Consistency

> **Posisi**: masalah tersulit dalam generate gambar AI — karakter yang sama tetap konsisten penampilannya di shot/scene/pose yang berbeda. Dokumen ini menilai secara jujur batas kemampuan dan keterbatasan tiap strategi.
> **Batasan konstitusi**: pada Phase 3 (pengembangan visual) wajib menyampaikan secara jujur kepada pengguna: konsistensi karakter AI paling tinggi mencapai 70-80%. Jangan menjanjikan 100%.

---

## Definisi Masalah

### Mengapa konsistensi karakter adalah "cawan suci" generate gambar AI

1. **Esensi model difusi adalah sampling acak** — prompt + seed yang sama pada resolusi yang sama dapat menghasilkan gambar yang sama, tetapi begitu pose/camera/lighting diubah, sekalipun seed sama, karakter akan berubah
2. **Tidak ada konsep "ID karakter"** — model tidak memahami "ini karakter yang sama", ia hanya memahami "perempuan berambut pendek bermata biru"
3. **Lintas resolusi/lintas aspect ratio** — mengubah resolusi mengubah latent space, makin memperparah ketidakkonsistenan

### Dimensi penilaian konsistensi

| Dimensi | Penjelasan | Standar kelulusan |
|------|------|---------|
| **Fitur wajah** | Pancaindra/bentuk wajah/warna kulit | Keterkenalan sebagai wajah orang yang sama |
| **Bentuk tubuh** | Tinggi/gemuk-kurus/lebar bahu | Proporsi konsisten |
| **Gaya dan warna rambut** | Panjang/warna/tekstur | Konsisten secara visual |
| **Pakaian** | Model/warna/bahan | Presisi sampai item |
| **Aksesori/tanda** | Tato/bekas luka/kacamata | Replika presisi |

---

## Matriks Strategi (batas kemampuan ditandai secara jujur)

### Strategi 1: Penguncian Seed (Seed Fixing)

| Dimensi | Penilaian |
|------|------|
| **Prinsip** | Seed sama + prompt sama + parameter sama = gambar sama. Mengubah pose/lens/camera → seed tidak berlaku |
| **Biaya** | Nol |
| **Konsistensi wajah** | ❌ Buruk (tidak bisa dipertahankan lintas prompt) |
| **Konsistensi bentuk tubuh** | ❌ Buruk |
| **Konsistensi rambut** | ❌ Buruk |
| **Konsistensi pakaian** | ❌ Buruk |
| **Skenario yang cocok** | Hanya cocok untuk rerun komposisi yang sama (mis. menyesuaikan CFG/steps), bukan solusi konsistensi karakter |
| **Penilaian jujur** | ⭐ Ini bukan strategi konsistensi karakter, ini strategi rerun gambar yang sama |

### Strategi 2: IP-Adapter (ComfyUI)

| Dimensi | Penilaian |
|------|------|
| **Prinsip** | Memakai satu gambar referensi (foto karakter final) sebagai "prompt gambar", memengaruhi gaya visual hasil generate |
| **Biaya** | Rendah (butuh 1 gambar referensi berkualitas tinggi) |
| **Konsistensi wajah** | ⭐⭐⭐ Sedang-tinggi (tergantung kualitas gambar referensi + bobot IP-Adapter) |
| **Konsistensi bentuk tubuh** | ⭐⭐ Sedang (IP-Adapter paling efektif untuk wajah, bentuk tubuh lebih banyak dipengaruhi prompt) |
| **Konsistensi rambut** | ⭐⭐⭐ Sedang-tinggi |
| **Konsistensi pakaian** | ⭐ Rendah (IP-Adapter terutama memengaruhi gaya, bukan mereplika benda secara presisi) |
| **Skenario yang cocok** | Solusi umum yang paling direkomendasikan. Cocok untuk: karakter sama di banyak shot, karakter sama berganti pakaian |
| **Saran parameter** | IP-Adapter weight: 0.6-0.8 (terlalu tinggi → overfit ke gambar referensi, terlalu rendah → efek tidak terasa) |
| **Penilaian jujur** | ⭐⭐⭐⭐ Direkomendasikan. Solusi konsistensi karakter AI dengan rasio harga-kinerja terbaik saat ini |

### Strategi 3: FaceID / InstantID (ComfyUI)

| Dimensi | Penilaian |
|------|------|
| **Prinsip** | Mengekstrak embedding wajah tokoh referensi, "menyuntikkan" fitur wajah target selama proses generate |
| **Biaya** | Rendah-sedang (butuh model embedding wajah + gambar referensi) |
| **Konsistensi wajah** | ⭐⭐⭐⭐ Tinggi (presisi pancaindra jauh di atas IP-Adapter) |
| **Konsistensi bentuk tubuh** | ⭐ Rendah (hanya mengontrol wajah, tidak mengontrol bentuk tubuh) |
| **Konsistensi rambut** | ⭐⭐ Sedang-rendah (tergantung apakah embedding wajah memuat informasi rambut) |
| **Konsistensi pakaian** | ❌ Tidak ada |
| **Skenario yang cocok** | Shot close-up wajah, banyak emosi/sudut dengan wajah yang sama |
| **Saran parameter** | FaceID weight: 0.8-1.0 |
| **Penilaian jujur** | ⭐⭐⭐⭐ Khusus wajah. Efek terbaik bila dipadukan dengan IP-Adapter |

### Strategi 4: Pelatihan LoRA Kustom

| Dimensi | Penilaian |
|------|------|
| **Prinsip** | Melatih model LoRA ringan dengan 10-30 gambar karakter tersebut |
| **Biaya** | Sedang (butuh 10-30 gambar latih + waktu latih 30min-2h) |
| **Konsistensi wajah** | ⭐⭐⭐⭐ Tinggi (jika data latih mencukupi) |
| **Konsistensi bentuk tubuh** | ⭐⭐⭐ Sedang-tinggi |
| **Konsistensi rambut** | ⭐⭐⭐⭐ Tinggi |
| **Konsistensi pakaian** | ⭐⭐⭐⭐ Tinggi (jika data latih memuat banyak sudut pakaian tersebut) |
| **Skenario yang cocok** | Proyek jangka panjang yang butuh generate dalam jumlah besar (mis. iklan berseri, film pendek multi-episode) |
| **Kekurangan** | Perlu gambar karakter dari banyak sudut terlebih dahulu (masalah ayam-telur), pelatihan butuh waktu, ganti pakaian perlu latih ulang |
| **Penilaian jujur** | ⭐⭐⭐⭐⭐ Kualitas terbaik. Biaya tertinggi, cocok untuk proyek serius dengan karakter tampil 5+ kali |

### Strategi 5: Reroll Gambar Referensi (Reference Reroll)

| Dimensi | Penilaian |
|------|------|
| **Prinsip** | Tanpa cara teknis apa pun, memilih manual hasil generate yang tampak seperti karakter yang sama |
| **Biaya** | Rendah (tetapi butuh generate banyak + seleksi manual) |
| **Konsistensi wajah** | ⭐⭐ Sedang-rendah (tergantung keberuntungan dan jumlah generate) |
| **Konsistensi bentuk tubuh** | ⭐⭐ Sedang-rendah |
| **Konsistensi rambut** | ⭐⭐⭐ Sedang (rambut adalah fitur yang relatif mudah konsisten) |
| **Konsistensi pakaian** | ⭐⭐⭐ Sedang (konsistensi lebih baik bila prompt pakaian didefinisikan secara presisi) |
| **Skenario yang cocok** | Prototipe cepat, proyek beranggaran rendah, hanya butuh 2-3 gambar dan tuntutan konsistensinya tidak tinggi |
| **Penilaian jujur** | ⭐⭐ Bisa dipakai tapi tidak direkomendasikan. Cocok untuk skenario "kira-kira saja cukup" |

### Strategi 6: ControlNet + Panduan Line Art

| Dimensi | Penilaian |
|------|------|
| **Prinsip** | Memakai line art/depth map karakter yang sama sebagai input ControlNet, membatasi siluet dan pose hasil generate |
| **Biaya** | Rendah (butuh line art/depth map) |
| **Konsistensi wajah** | ⭐⭐ Sedang-rendah (ControlNet membatasi siluet, tidak membatasi detail wajah) |
| **Konsistensi bentuk tubuh** | ⭐⭐⭐⭐ Tinggi (pembatasan siluet sangat efektif) |
| **Konsistensi rambut** | ⭐⭐ Sedang |
| **Konsistensi pakaian** | ⭐⭐⭐ Sedang-tinggi (jika siluet pakaian tetap) |
| **Skenario yang cocok** | Banyak sudut/variasi pencahayaan dengan pose tetap |
| **Penilaian jujur** | ⭐⭐⭐ Khusus pose/siluet. Efeknya baik bila dipadukan dengan IP-Adapter |

---

## Strategi Kombinasi yang Direkomendasikan

### Kombinasi optimal (direkomendasikan ke pengguna)

```
Proyek serius → LoRA (bila ada sumber daya) + IP-Adapter (lintas shot) + FaceID (close-up wajah)
Proyek umum → IP-Adapter + prompt presisi + reroll gambar referensi (seleksi gambar)
Prototipe cepat → prompt presisi + reroll gambar referensi
```

### Contoh penggunaan kombinasi

```
1. Pertama, pada tahap Art Director Phase 3, generate 1 foto karakter final (pakai Flux, kualitas terbaik)
2. Jadikan foto final ini sebagai gambar referensi IP-Adapter
3. Pada tahap storyboard Phase 6, setiap panel storyboard yang memuat karakter itu memakai IP-Adapter + gambar referensi yang sama
4. Jika ada kebutuhan close-up wajah, tambahkan modul FaceID
5. Setelah generate, pilih manual gambar dengan konsistensi terbaik — jangan berasumsi gambar pertama adalah yang terbaik
```

---

## Template Penandaan Jujur

> Agent setelah menyelesaikan desain karakter Phase 3 wajib menampilkan naskah jujur berikut kepada pengguna.

```markdown
### Penjelasan Konsistensi Karakter

Foto final telah digenerate untuk karakter "[nama karakter]". Karakter ini akan muncul [N] kali dalam storyboard berikutnya.

⚠️ **Batasan konsistensi (mohon diketahui)**:
- Mempertahankan karakter 100% konsisten lintas shot dalam generate gambar AI adalah tantangan teknis yang saat ini belum terpecahkan sepenuhnya
- Tingkat konsistensi yang dapat dicapai dalam proyek ini: sekitar 70-80% (memakai [IP-Adapter / LoRA / prompt presisi])
- Konsistensi fitur wajah ≈ [tinggi/sedang/rendah], konsistensi pakaian ≈ [tinggi/sedang/rendah]

**Strategi yang telah diambil**:
- [Strategi 1 + parameter]
- [Strategi 2 + parameter]

**Saran**:
- Jika butuh konsistensi lebih tinggi, pertimbangkan melatih LoRA karakter (sekitar 10-30 foto final + pelatihan 1-2h)
- Atau pada penyuntingan akhir pilih shot dengan kemunculan karakter paling konsisten untuk dipakai
```
