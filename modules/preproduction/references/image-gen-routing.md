# Routing & Adaptasi Model Generate Gambar — Image-Gen Routing

> **Peran**: Pusat pemilihan model generate gambar dan adaptasi parameter —— alur pemilihan + bab adaptasi (satu bab per model, judul bab = registrasi) + aturan injeksi gambar referensi. Sebelum generate gambar pertama, putuskan "model apa yang dipakai, gambar referensi apa saja yang dibawa, parameter apa".
> **Batasan**: File ini mendefinisikan spesifikasi pemilihan dan parameter (termasuk template perintah yang sudah terverifikasi); pemanggilan generate gambar yang sebenarnya dijalankan Agent dalam urutan Phase 3.5 / 6 / 7 (memanggil tool yang dikonfigurasi pengguna). File ini tidak memegang logika eksekusi.
> **Diandalkan oleh**: `pipelines/default.md` (Phase 3 langkah 4 / 3.5 / 6 langkah 5 / 7 opsi C)
> **Posisi konstitusi**: `references/image-gen-routing.md` — cross-cutting concern, ditaruh di root references (mencerminkan pola adaptasi multi-model `model-compiler.md`).
> **Terakhir diperbarui**: 2026-12-09 | v0.37.1

---

## Pemilihan Model Generate Gambar (Alur)

> Isomorfik dengan sisi video Phase 7.5 `model-compiler.md` §Pemilihan Model: **pilih model dulu, baru generate**; daftar yang sudah teradaptasi di-parse dari judul bab "Adaptasi: <nama model>" di dokumen ini.

**Waktu pemicu**: sebelum generate gambar pertama —— biasanya Phase 3.5 langkah 0; jika 3.5 dilewati (image_gen tidak tersedia atau pengguna minta lewati), digeser ke titik generate paling awal (Phase 3 langkah 4 / Phase 6 langkah 5) dan dipicu bersama generate pertama. Hasil pemilihan dipakai ulang lintas Phase, tidak ditanyakan berulang (kecuali pengguna aktif mengganti).

1. **Deteksi kemampuan yang tersedia** (lingkungan sesi saat ini):
   - `arkcli` (tersedia saat `arkcli auth status` → `logged_in: true`; model = default profile atau yang ditentukan pengguna)
   - ComfyUI (lokal, dinyatakan pengguna atau terdeteksi)
   - Tool generate gambar yang tersedia di dalam sesi (sesuai lingkungan nyata)
   - Yang ditentukan pengguna (termasuk tool bawaan sendiri)
2. **Tampilkan kandidat**: ≤3 + "Lainnya (beri tahu saya nama model/tool)" + "Bantu rekomendasikan"
3. **Aturan bertanya**:
   - Kandidat ≥2 → **tanyakan secara eksplisit**; hanya 1 → beri tahu dan konfirmasi, jangan tanya berulang
   - Tidak terdeteksi apa pun → langsung tanyakan ke pengguna "tool atau model generate gambar apa yang kamu konfigurasi / rencanakan pakai?"
   - "Bantu rekomendasikan" → rekomendasikan berdasarkan karakter proyek: lokal gratis utamakan ComfyUI; kualitas cloud → Seedream; prototipe cepat → tool ringan
4. **Routing**: cocok dengan bab "Adaptasi: <nama model>" → muat parameternya; **tidak ada bab adaptasi → masuk §Penanganan Model Belum Teradaptasi**
5. **Titik simpan**: tulis ke Project State `image_gen.target_model` (+ `_meta.selected_phase`)

---

## Penanganan Model Belum Teradaptasi

> "Yang skill belum punya parameternya → cek dokumentasi model terkait" (keputusan 2026-09-28).

1. **Agent membaca dokumentasi resmi**: buka dokumentasi resmi model dengan `web_extract` / `browser_navigate`
2. **Saring lima elemen**: ID model / cara pemanggilan (CLI / API) / kemampuan input gambar referensi (jumlah / parameter kekuatan / tipe input) / batasan ukuran dan rasio / parameter kunci
3. **Bangun set parameter sementara**: rakit template pemanggilan dari hasil saringan, tandai **"📄 Inferensi dokumentasi · belum teruji"**
4. **Uji coba kasus pertama**: generate 1 gambar dengan biaya minimum + setelah pengguna konfirmasi, baru masuk generate batch
5. **Jalur peningkatan**: setelah uji coba lolos, parameter bisa dibakukan pada iterasi berikutnya menjadi bab "Adaptasi" baru di dokumen ini (tandai ✅ teruji)

---

## Aturan Injeksi Gambar Referensi

> Saat generate, pilih gambar referensi dari `file_registry` tingkat atas untuk diinjeksi (pemetaan kegunaan → gambar referensi); bentuk file lokal diseragamkan `file://D:/<path dengan slash miring>` (Seedream lihat §Adaptasi; model lain mengikuti bab masing-masing).

| Kegunaan generate | Gambar referensi yang diinjeksi | Saran kekuatan |
|---------|-------------|---------|
| Gambar konsep karakter | Foto referensi pengguna untuk karakter itu (role=reference_image, jangkar karakter dengan weight 0.8-1.0); tidak ada foto pengguna → teks murni | Sesuai kemampuan model (ComfyUI IP-Adapter 0.6-0.8) |
| Moodboard adegan | Gambar referensi lokasi nyata adegan itu (pengguna / pencarian, role=reference_image) | 0.5-0.7 semantik |
| Panel storyboard (dengan karakter) | Refs jangkar karakter + refs adegan (multi-referensi) | Karakter tinggi / adegan sedang |
| Panel storyboard (shot kosong) | Refs adegan | 0.5-0.7 semantik |
| Gambar aset produk / gambar aset properti (dipilih lewat gate) | Material produk/properti yang disediakan pengguna (role=reference_image); tidak ada → teks murni | 0.5-0.7 semantik |

- **Pemetaan kekuatan**: `file_registry.weight` adalah semantik **sisi video** (Seedance reference_image_weight); kekuatan sisi generate gambar dipetakan menurut parameter kemampuan masing-masing model (Seedream tidak punya parameter kekuatan eksplisit —— dikendalikan lewat redaksi prompt; ComfyUI memakai IP-Adapter weight). **Nilai weight tidak boleh dicampuradukkan**.
- **Model tidak mendukung input gambar referensi** → turunkan ke prompt teks murni + peringatan eksplisit "model tidak mendukung gambar referensi, konsistensi karakter/adegan menurun".
- **Disiplin referensi**: refs yang diinjeksi tunduk pada `references/reference-image-over-text.md` (tidak diuraikan ulang, tidak diceritakan ulang).
- **Tulis balik registrasi**: hasil generate didaftarkan ke `file_registry` tingkat atas menurut urutan `pipelines/default.md` (`source: "generated"`; mulai batch F1, hasil yang masuk cakupan aset pilihan gate ditambah tiga kunci `asset`, protokolnya lihat `references/reference-image-over-text.md` §Protokol Referensi Aset); refs apa saja yang dipakai panel ini dicatat ke `storyboard[].refs_used`.

---

## Adaptasi: Seedream (arkcli)

> **Tool pemanggilan**: `arkcli +gen --modality image`｜**Status teruji**: ✅ 2026-12-09 teruji lolos (Seedream 5.5 16:9 `2560x1440` VFX live-action + injeksi multi gambar referensi; 2026-09-29 Seedream 4.5 teruji referensi tunggal/ganda)

### Matriks Kemampuan Gambar Referensi

| Kemampuan | Teruji/Keterangan |
|------|----------|
| Jumlah gambar referensi | Banyak (`--input` bisa diulang; referensi tunggal/ganda/tiga teruji bisa; batas atas mengikuti dokumentasi resmi) |
| Parameter kekuatan | Tidak ada parameter eksplisit —— kekuatan referensi dikendalikan lewat redaksi prompt dan urutan input |
| Bentuk input | **`ref:file://D:/<path absolut dengan slash miring>` (kanal yang dipatok, path yang mengandung spasi diberi tanda kutip ganda)** / URL publik |
| Ukuran output | `--size` (minimum ≈3.69M px: `2048x2048` 1:1 / **`2560x1440` 16:9 2.5K teruji lolos** / `1440x2560` 9:16) |
| Format output | **5.5 secara default mengeluarkan PNG lossless (`ark-gen.png`)**; 4.5 secara default mengeluarkan JPEG (`ark-gen.jpeg`) |
| Watermark | Sudut kanan bawah secara default ada tanda "AI-generated" abu-abu muda (perhatikan saat compositing lanjutan atau menyisakan margin komposisi) |

### Referensi Cepat Parameter

| Parameter | Kegunaan |
|------|------|
| `--modality image` | **Wajib** (kalau tidak, defaultnya masuk endpoint video) |
| `--input "ref:file://D:/..."` | Gambar referensi (bisa diulang; saat path mengandung spasi pakai tanda kutip ganda) |
| `--size 2560x1440` | Ukuran output (andalan teruji 16:9: `2560x1440`; 1:1: `2048x2048`) |
| `--image-count/-n` | Output banyak gambar (belum teruji) |
| `--seed` | Bisa direproduksi (belum teruji) |
| `--save-to <dir>` | Direktori output (**nama file tetap `ark-gen.png` / `ark-gen.jpeg` —— generate batch wajib subdirektori terpisah atau langsung ganti nama**) |
| `--debug` | Tampilkan detail request/respons |
| `--dry-run` | Pratinjau gratis konstruksi request (⚠️ tidak menguji apakah benar-benar bisa jalan, lihat di bawah) |

### Perintah Teruji (2026-12-09 · Seedream 5.5)

```bash
arkcli +gen --model doubao-seedream-5-5-261028 --modality image --size 2560x1440 \
  --input "ref:file://D:/<path absolut>/char_lin_tao_3view.jpg" \
  --input "ref:file://D:/<path absolut>/prod_peach_oolong_bottle.jpg" \
  --save-to "<subdirektori output terpisah>" \
  "prompt..."
```

### ⚠️ Jebakan (Windows)

- **Jangan pakai `@path`** (backslash / slash miring / path relatif / path MSYS semuanya gagal —— bug `invalid port`, v1.0.1 belum diperbaiki)
- Tiga slash `file:///D:/...` juga tidak bisa dipakai (membuka `/D:/...` gagal) —— **wajib pakai bentuk dua slash + huruf drive `file://D:/...`**
- Nama file output tetap (5.5 adalah `ark-gen.png`, 4.5 adalah `ark-gen.jpeg`): saat generate batch, setiap gambar wajib memakai direktori sementara terpisah dan langsung diganti namanya
- dry-run `validated: true` ≠ benar-benar bisa jalan (bentuk `@` dry-run semua lolos, jalan beneran semua gagal)

### ID Model

| Model | ID | Status teruji & catatan |
|------|-----|------|
| **Seedream 5.5 (andalan terbaru)** | `doubao-seedream-5-5-261028` | ✅ 2026-12-09 teruji lolos (16:9 `2560x1440` output PNG lossless, tekstur VFX live-action dan fluida sangat kuat) |
| Seedream 5.0 | `doubao-seedream-5-0-260128` | Keluarga yang sama (belum teruji terpisah) |
| Seedream 4.5 | `doubao-seedream-4-5-251128` | ✅ 2026-09-29 teruji lolos (output `ark-gen.jpeg`) |

---

## Adaptasi: Google Nano Banana (`gemini-nano-banana-2.1` / bawaan Antigravity)

> **Kanal pemanggilan**: ① subagent `image-generator` bawaan Antigravity (tanpa konfigurasi Key); ② Gemini API resmi Google / CLI `gemini-api image` (perlu `GEMINI_API_KEY`)｜**Status teruji**: ✅ 2026-12-09 teruji lolos (tiga tampang karakter + botol standar produk dengan label Mandarin yang presisi)

### Matriks Kemampuan

| Kemampuan | Teruji/Keterangan |
|------|----------|
| **ID model yang direkomendasikan** | `gemini-nano-banana-2.1` (andalan) / `gemini-3-pro-image` / `gemini-3.1-flash-lite-image` |
| **Input gambar referensi** | API resmi / `gemini-api image -i <file>` mendukung injeksi referensi multi-gambar (bisa mengulang `-i`, satu file ≤14MB); `image-generator` bawaan mendukung edit dengan membaca gambar langsung |
| **Rasio dan ukuran output** | Mendukung `16:9` / `9:16` / `1:1` / `4:3` / `3:4` dll., CLI resmi mendukung `--image-size 512..4K` |
| **Keunggulan inti** | Konsistensi tiga tampang potret live-action komersial sangat tinggi, **render label kemasan Mandarin jernih tanpa karakter rusak**, **tanpa watermark** |
| **Batasan yang diketahui** | ① Kanal bawaan Antigravity punya rate limit kapasitas gratis per siklus (3–4 gambar berturut-turut bisa memicu cooldown `HTTP 429 RESOURCE_EXHAUSTED` ~4 jam, saat itu pindah ke `GEMINI_API_KEY` resmi atau cadangan Seedream 5.5); ② prompt proyek realistis dilarang keras mencampur kata seperti `concept art / Miyazaki`, kalau tidak mudah bergeser jadi gaya ilustrasi animasi 2D |

### Contoh Pemanggilan (CLI resmi `gemini-api`)

```bash
gemini-api image "16:9 photorealistic commercial still..." \
  -m gemini-nano-banana-2.1 \
  -i "D:/<path absolut>/char_lin_tao_3view.jpg" \
  -i "D:/<path absolut>/prod_peach_oolong_bottle.jpg" \
  --aspect-ratio 16:9 --image-size 2K \
  --out "./frames/storyboard_p1.png"
```

---

## Adaptasi: ComfyUI (Flux / SDXL + IP-Adapter / FaceID)

> **Tool pemanggilan**: workflow lokal ComfyUI｜**Status teruji**: 📄 Dirangkum menurut material yang sudah ada di repo ini (`media/character-consistency.md` / `media/image-gen-guide.md`); belum teruji di mesin ini (perlu lingkungan GPU lokal)

### Matriks Kemampuan Gambar Referensi

| Kemampuan | Keterangan |
|------|----------|
| Jumlah gambar referensi | Tergantung workflow (IP-Adapter bisa multi-jalur) |
| Parameter kekuatan | IP-Adapter weight 0.6-0.8 / FaceID weight 0.8-1.0 (lihat `references/media/character-consistency.md`) |
| Bentuk input | Path file lokal (node LoadImage workflow) |
| Ukuran output | 1024×576 (16:9) / 1024×1792 (9:16) (Flux) |
| Format output | PNG (termasuk metadata workflow) |

### Poin Penting

- Kombinasi konsistensi karakter: IP-Adapter (lintas shot) + FaceID (close-up wajah) (matriks strategi lihat `references/media/character-consistency.md`)
- Referensi cepat parameter (Flux: steps 20-28 / CFG 3.5-5.0; SDXL: steps 25-40 / CFG 5-8) lihat `references/media/image-gen-guide.md`
- Template prompt: pakai template gambar storyboard / desain karakter di `media/image-gen-guide.md`

---

## Panduan Ekstensi

> Saat menambah dukungan model generate gambar baru, tambahkan bab "Adaptasi: <nama model>" di akhir file ini (judul bab = registrasi —— alur pemilihan meng-parse-nya otomatis).

### Item Wajib

1. **Identitas model**: ID model / tool pemanggilan
2. **Matriks kemampuan gambar referensi**: batas atas jumlah / parameter kekuatan / tipe input / batas bawah ukuran / format output
3. **Referensi cepat parameter + contoh pemanggilan**
4. **Penandaan status teruji**: ✅ teruji (≥1 kasus nyata) atau 📄 inferensi dokumentasi

### Syarat Pengujian

5. **Minimal 1 kasus teruji**: generate dengan gambar referensi nyata dan periksa efek injeksinya secara visual

---

> Terkait: `references/media/image-gen-guide.md` (cara menulis prompt) · `references/media/character-consistency.md` (strategi konsistensi) · `references/free-image-sources.md` (dari mana gambar referensi berasal) · `references/model-compiler.md` (kompilasi sisi video, pola routing isomorfik)
