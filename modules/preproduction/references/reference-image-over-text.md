# Gambar Referensi Lebih Utama daripada Deskripsi Teks — Reference Image Over Text

> **Peran**: Sumber otoritatif rantai referensi gambar referensi —— disiplin referensi seluruh pipeline + aturan deteksi compiler. Informasi visual dalam foto referensi yang disediakan pengguna (penampilan karakter, lokasi nyata adegan) tidak boleh dideskripsikan ulang dengan teks panjang lebar di Project State atau prompt; gambar referensi langsung disambungkan ke tool hilir (Seedance reference_image), lapisan teks hanya menangani bagian yang tidak tercakup gambar referensi (komposisi / tone warna / gerakan kamera / suasana).
> **Diandalkan oleh**: roles/art-director.md (langkah 0) · roles/dp.md
> **Posisi konstitusi**: `references/reference-image-over-text.md` — cross-cutting concern, ditaruh di root references.
> **Terakhir diperbarui**: 2026-09-29 | v0.33.0

---

## Disiplin Eksekusi Seluruh Pipeline

> Gambar referensi adalah **data**, bukan **metadata**: didaftarkan ke `file_registry` tingkat atas, setiap tahap mereferensikannya dengan nama logis, tidak menceritakannya ulang.

| Phase | Peran | Disiplin |
|-------|------|------|
| 1 | Director | Pengguna menyediakan foto referensi → daftarkan ke `file_registry` tingkat atas (logical_name → local_path / role / source) |
| 3 | Art Director | **Langkah 0**: periksa `file_registry` —— jika ada gambar referensi, hanya referensikan file_id / local_path, tidak menguraikan ulang ciri penampilan |
| 4 | DP | Deskripsi gerakan kamera / komposisi tidak menguraikan ulang isi yang sudah ada di gambar referensi (informasi komposisi diteruskan lewat image_ref) |
| 6 | Storyboard | Prompt panel hanya menulis yang **tidak ada** di gambar referensi (komposisi / gerakan kamera / tone warna / suasana); gambar referensi direferensikan dengan file_id / placeholder |
| 7.5 | Model Compiler | Referensikan file_id `file_registry` → `image_ref_N`; jika compiled_prompt mendeskripsikan ulang ciri yang sudah ada di gambar referensi → tambahkan peringatan `_quality` |

### Aturan Deteksi Compiler (Phase 7.5)

- Dalam `compiled_prompt` muncul penguraian ulang lewat teks atas ciri visual yang sudah ada di gambar referensi → tambahkan ke `_quality.warnings`: "image_ref_N sudah mengandung [ciri tersebut], prompt mendeskripsikannya berulang → disarankan hapus"
- Daftar dry-run sudah mengandung "semua file_id image_ref bisa dicari di file_registry" (lihat `references/model-compiler.md` §Daftar Validasi Dry-Run)

---

## Protokol Referensi Aset (Batch F1 / v0.33.0)

> Gambar referensi dan hasil generate gambar didaftarkan terklasifikasi sebagai "aset", direferensikan secara seragam. Titik simpan registrasi = tiga kunci `asset` pada entri `file_registry` tingkat atas (asset_type / asset_id / is_canonical); gate generate dan aksi registrasi lihat `pipelines/default.md` (Phase 3.5 langkah 0.5 / 3.5 · Phase 6 langkah 5b).

| Tipe aset | `asset_type` | Spesifikasi `asset_id` | Bentuk generate gambar representatif (canonical) | Phase registrasi |
|---------|--------------|----------------|---------------------------|---------|
| Citra tokoh kunci | `character` | `char_<character_id>` | Tiga tampang (didahulukan; depan/samping/belakang atau gabungan wajah+seluruh badan+ciri) | Phase 3.5 (dipilih lewat gate) |
| Subjek produk | `product` | `prod_<slug>` | Tiga tampang, tampang atas, dll. | Phase 3.5 (dipilih lewat gate) |
| Storyboard kunci | `key_shot` | `shot_p<panel_id>` | Gambar hasil generate panel storyboard | Phase 6 langkah 5b |
| Properti kunci | `prop` | `prop_<slug>` | Dicadangkan (sementara tidak aktif di-generate) | Dicadangkan |
| Aset audio | `audio` | `audio_<slug>` | Hasil musik / voice-over / efek suara (didaftarkan setelah di-generate menurut rute —— lihat `audio-gen-routing.md`) | Setelah Phase 5 (menurut rute) |

- **Prioritas canonical**: foto asli pengguna > gambar hasil generate —— gambar hasil generate tidak boleh menggantikan foto asli pengguna sebagai `image_ref`; setiap aset paling banyak 1 canonical.
- **Enum bisa diperluas**: di atas adalah himpunan awal "enum terpisah, tidak didaftar semuanya", penambahan baru diperluas secara additive (tambahkan ke schema enum).
- **Resolusi fallback (kompatibilitas dua jalur)**: entri tidak punya kunci `asset` → resolve menurut konvensi penamaan yang sudah ada (`char_*_concept` / `mood_sc*` / `first_frame_p*` / nama logis kustom pengguna), perilakunya sama dengan v0.32.x.
- **Disiplin referensi**: referensi aset juga tunduk pada §Disiplin Eksekusi Seluruh Pipeline di file ini (tidak diuraikan ulang, tidak diceritakan ulang); aset dari sumber pencarian mempertahankan credit / origin_url.

---

## Mengapa

1. **Deskripsi teks adalah kehilangan informasi**. Satu foto 200KB mengandung informasi presisi jutaan piksel, teks paling banyak menangkap puluhan ciri kasar. Mendeskripsikan ulang gambar referensi dengan teks = sengaja menurunkan presisi informasi.
2. **Model AI mengonsumsi gambar referensi lebih akurat daripada mengonsumsi deskripsi teks**. `reference_image_weight=0.9` Seedance lebih bisa diandalkan daripada "mata bulat amber gelap, ujung hidung kecil merah muda" dalam prompt.
3. **Pengguna menyediakan gambar referensi justru untuk menghemat deskripsi teks**. Pengguna sudah menghabiskan waktu mencari/memotret gambar referensi, Agent tidak seharusnya menghabiskan lebih banyak token lagi untuk mendeskripsikannya.

## Cara yang Benar

### Referensi Karakter (Kucing, Tokoh, dll.)

```json
// ✅ Benar —— hanya referensikan file, tidak mendeskripsikan ciri
{
  "traits": "Mengacu pada foto asli pengguna 080ffe6c...jpg",
  "ref_image_prompt": "Mengacu pada foto asli",
  "consistency_notes": "Foto asli langsung dijadikan Seedance reference_image (weight=0.9)"
}

// ❌ Salah —— teks panjang lebar mendeskripsikan ulang isi yang sudah ada di gambar referensi
{
  "traits": "Kucing ras Persia berbulu panjang putih bersih, mata bulat besar amber gelap, ujung hidung kecil merah muda, wajah bulat seperti bayi, telinga bulat kecil dengan bulu hiasan telinga yang panjang, bulu kerah putih tebal, tubuh agak pendek gemuk membulat. Memakai gaun lolita biru muda-putih (badan gaun biru muda #B0C4DE, kerah renda putih)..."
}
```

### Referensi Adegan (Landmark, Pemandangan di Luar Jendela, dll.)

```json
// ✅ Benar —— referensikan path file + deskripsi komposisi/tone warna
{
  "prompt": "Komposisi simetris Wes Anderson. Kucing tampak dari belakang duduk di kursi gerbong, menatap ke luar jendela kereta. Pemandangan di luar jendela mengacu pada gambar referensi langit Guangzhou pengguna. Cahaya hangat 3200K di dalam gerbong vs cahaya matahari 5500K di luar jendela. Spektrum warna macaron PUDONG-CAT."
}

// ❌ Salah —— mendeskripsikan ulang bangunan dalam gambar referensi
{
  "prompt": "Di luar jendela garis langit matahari terbenam Guangzhou —— badan menara Guangzhou Tower abu-abu perak di tengah agak ke kiri, jembatan lengkung merah Liede Bridge membentang menyeberangi sungai, menara timur dan barat berdiri di kedua sisi, matahari keemasan menyinari deretan gedung CBD, langit bergradasi biru muda ke oranye-merah muda..."
}
```

## Tabel Pembagian Kerja Prompt

| Sumber isi | Ditaruh di mana | Tidak ditaruh di mana |
|---------|--------|--------|
| Penampilan kucing | File gambar referensi → Seedance `reference_image` | ❌ Teks panjang lebar characters[].traits |
| Pemandangan di luar jendela | File gambar referensi → referensi file | ❌ Mendeskripsikan bangunan satu per satu dalam prompt |
| Struktur jembatan | File gambar referensi → referensi file | ❌ Mendeskripsikan lengkungan/kabel satu per satu dalam scene_composition |
| Komposisi/simetri/sumbu tengah | ✅ prompt / camera_notes | — |
| Tone warna/temperatur warna | ✅ palette / lighting | — |
| Gerakan kamera/ukuran shot | ✅ shot_list | — |
| Suasana/emosi | ✅ mood / visual_cause | — |

## Pengecualian

Keadaan berikut boleh memakai teks untuk melengkapi deskripsi:
- Elemen yang **tidak ada** dalam gambar referensi (mis. "lampu indikator pintu kereta menampilkan 'Selamat datang di Guangzhou'")
- Elemen dalam gambar referensi yang **perlu diubah** (mis. dalam kasus PUDONG-CAT "di luar jendela diganti dari Lujiazui Shanghai menjadi Zhujiang New Town Guangzhou" —— cukup katakan "mengacu pada gambar referensi langit Guangzhou pengguna", tidak perlu mendaftar nama bangunan)
- **Saran komposisi** gambar referensi itu sendiri (mis. "mengacu pada komposisi PUDONG-CAT S2 —— kucing duduk membelakangi kamera di kursi menatap ke luar jendela")

## Referensi Gambar Referensi dalam Prompt Seedance

> **Aturan**: dalam prompt enam segmen Seedance, saat mereferensikan isi gambar referensi gunakan placeholder `image_ref_N` (bersesuaian dengan urutan `image_url` dalam `--extra-body`), bukan mendeskripsikan ulang isi dalam gambar referensi.

### Contoh

```text
// ✅ Benar —— gunakan placeholder untuk mereferensikan gambar referensi
Subject: kucing putih dalam image_ref_1 (foto asli pengguna), memakai gaun lolita biru muda-putih,
tampak dari belakang duduk tegak di kursi kereta berwarna hangat.

Scene: Pemandangan di luar jendela kereta mengacu pada image_ref_2 (gambar referensi garis langit matahari terbenam Guangzhou pengguna).
Komposisi dan suasana di dalam gerbong mengacu pada image_ref_3 (komposisi gerbong kasus PUDONG-CAT S2).

// ❌ Salah —— mendeskripsikan ulang ciri kucing dan bangunan di luar jendela yang sudah ada dalam gambar referensi
Subject: kucing ras Persia berbulu panjang putih bersih, mata bulat besar amber gelap, ujung hidung kecil merah muda...
Scene: Di luar jendela badan menara Guangzhou Tower abu-abu perak di tengah agak ke kiri, jembatan lengkung merah Liede Bridge membentang menyeberangi sungai...
```

### Tabel Pemetaan Placeholder (Wajib Sama dengan Urutan --extra-body)

| Placeholder | Kegunaan | File | weight |
|--------|------|------|--------|
| `image_ref_1` | Penjangkaran karakter | Foto asli kucing pengguna | 0.9 |
| `image_ref_2` | Suasana adegan | Referensi langit di luar jendela | 0.6 |
| `image_ref_3` | Gaya komposisi | Frame kasus PUDONG-CAT | 0.4 |

## Sumber Pelajaran

> Sumber pelajaran: proyek Kucing Berwisata ke Guangzhou 2026-06-30 Phase 7.5. Saat meninjau prompt, pengguna menunjukkan "di prompt tidak terlihat dikatakan langsung mengacu pada kucing dalam foto, komposisinya juga tidak terlihat mengacu pada yang sudah ada". Setelah diperbaiki menjadi placeholder `image_ref_N`, lolos.

Proyek Kucing Berwisata ke Guangzhou 2026-06-30. Pengguna berulang kali mengoreksi deskripsi teks Agent atas gambar referensi di Phase 3/3.5/6:
- "Ciri kucing tidak usah diuraikan panjang lebar, langsung diteruskan ke hilir"
- "Tidak perlu ekstra menggekstrak dengan teks panjang ciri adegan/tokoh/objek nyata yang referensinya sudah ada itu sendiri"
- "Deskripsi di luar jendela kereta juga langsung referensikan gambar referensi, prompt terutama mendeskripsikan komposisi gambar, tone warna, gerakan kamera, dll., yang sudah ada di gambar referensi tidak perlu diuraikan lagi"

---

> Terkait: `references/free-image-sources.md` (sumber gambar bebas hak cipta —— gambar lokasi nyata yang diperoleh lewat pencarian juga tunduk pada disiplin referensi ini).
