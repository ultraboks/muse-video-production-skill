# Panduan Integrasi API Generate Video Volcengine (Ark)

> Terakhir diperbarui: 2026-06-29 | Berdasarkan verifikasi operasi nyata arkcli v1.0.1 + image-to-image Seedream 4.5/5.0 + generate video Seedance 2.0 4K

## Keputusan Routing arkcli vs LibTV

| Skenario | Pilih arkcli | Pilih LibTV |
|---|---|---|
| Storyboard presisi Muse Video (kontrol prompt per shot) | ✅ | ❌ Agent backend akan menguraikannya ulang |
| Satu kalimat jadi film (tanpa kebutuhan storyboard) | ⚠️ Terlalu berat | ✅ |
| Perlu image-to-video (gambar referensi/frame pertama) | ✅ `--input ref:URL` | ✅ Perlu unggah ke OSS dulu |
| Batch konkuren banyak shot | ✅ Loop shell memanggil satu per satu | ❌ Satu sesi serial |
| Debug shot yang gagal | ✅ Retry satu shot | ❌ Kotak hitam |
| Harga transparan | ✅ `arkcli pricing` | ❌ |
| Integrasi tanpa kode | ✅ CLI satu baris perintah | ✅ 3 baris Python |
| Agregasi multi-model (Kling/Wan) | ❌ Hanya seri Doubao | ✅ |

> **Aturan besi**: pipeline Muse Video menghasilkan storyboard → arkcli. Pengguna bilang "bantu saya cepat buat video pendek" → LibTV.

## Mengapa Memilih Koneksi Langsung Volcengine, Bukan LibTV

| Pertimbangan | Koneksi langsung Volcengine | LibTV (LiblibAI) |
|---|---|---|
| **Presisi storyboard Muse Video** | ✅ Per shot satu-satu bersesuaian, tidak menulis ulang prompt | ❌ Agent backend menguraikan ulang, kehilangan kontrol |
| **Konsistensi gaya video** | ✅ Seed yang sama + template, seluruh film seragam | ⚠️ Agent backend setiap kali mungkin memakai strategi berbeda |
| **Transparansi biaya** | ✅ Ditagih per token | ❌ Tidak transparan |
| **Debug** | ✅ Lihat hasil per shot, yang gagal bisa retry satu shot | ❌ Kotak hitam |
| **Pemrosesan batch** | ✅ Panggil N shot secara konkuren | ❌ Satu sesi serial |
| **Kompleksitas integrasi** | ✅ `arkcli +gen` satu baris perintah | ✅ 3 baris perintah |

> **Keputusan routing**: pipeline storyboard presisi Muse Video → koneksi langsung Volcengine. Pengguna bilang "bantu saya cepat generate video pendek" (tanpa kebutuhan storyboard) → LibTV.

## Informasi Platform

- **Nama platform**: Volcengine Ark
- **Pintu masuk dokumentasi**: https://www.volcengine.com/docs/82379
- **Konsol**: https://console.volcengine.com/ark
- **Tool CLI** (direkomendasikan): `npm i -g @volcengine/ark-cli` → nama binary `arkcli` (bukan `ark`)
- **SDK** (alternatif): `pip install volcenginesdkarkruntime`
- **Base URL**: `https://ark.cn-beijing.volces.com/api/v3/`
- **Autentikasi**: `arkcli auth login --no-browser` (SSO, direkomendasikan) atau AK/SK (dibuat di IAM konsol)

## Memulai Cepat dengan arkcli

`arkcli` adalah tool CLI resmi (v0.1.17+), **satu baris perintah beres untuk generate gambar/video**, menghilangkan kebutuhan skrip orkestrasi Python ~150 baris yang sebelumnya disarankan panduan ini.

```bash
# Instalasi
npm i -g @volcengine/ark-cli@latest

# Login (lingkungan agent/sandbox pakai --no-browser)
arkcli auth login --no-browser
# → Browser menyelesaikan SSO → dapat kode otorisasi base64 →
arkcli auth login --no-browser --code <kode otorisasi>

# Gambar storyboard (Seedream 4.5) ⚠️ wajib tambah --modality image
arkcli +gen --model doubao-seedream-4-5-251128 --modality image --size 2048x2048 \
  "Pemandangan malam kota cyberpunk, hujan lampu neon, sudut rendah menengadah"

# Generate video (Seedance 2.0, tunggu sinkron)
arkcli +gen --model doubao-seedance-2-0-260128 \
  --duration 10 --resolution 4k --ratio 16:9 --generate-audio --wait \
  "prompt"

# Image-to-video (pakai gambar storyboard sebagai frame pertama; kanal file lokal lihat §Jebakan Integrasi dan Solusi Terverifikasi)
arkcli +gen --model doubao-seedance-1-5-pro-251215 \
  --input 'first:https://<URL gambar yang bisa diakses publik>' --duration 5 --wait \
  "Pertahankan komposisi gambar, kamera perlahan maju mendekat"

# Iterasi cepat pakai mode draft (lebih cepat lebih murah)
arkcli +gen --model doubao-seedance-1-5-pro-251215 --draft --duration 3 --wait "..."

# Kirim asinkron (tidak memblokir) + polling berikutnya
arkcli +gen --model doubao-seedance-2-0-260128 --duration 5 "..."  # → task_id
arkcli gen get <task_id>  # Unduh video setelah selesai
arkcli gen list            # Lihat semua tugas asinkron
```

### Flag Kunci arkcli

| Flag | Kegunaan |
|---|---|
| `--model <id>` | ID model (seedance-2-0 / seedance-1-5-pro / seedream-5-0) |
| `--duration <detik>` | Durasi video |
| `--wait` | Memblokir sampai generate video selesai |
| `--draft` | Mode draft: lebih cepat lebih murah, untuk iterasi |
| `--input @file` | ⚠️ Gambar/video referensi —— awalan `@` di Windows ada bug parsing (v0.1.17-v1.0.1), lihat §Jebakan Integrasi dan Solusi Terverifikasi |
| `--input first:URL` | Referensi frame pertama (URL jarak jauh) |
| `--generate-audio` | Generate audio sinkron |
| `--camera-fixed` | Kunci kamera virtual agar tidak bergerak |
| `--save-to <dir>` | Direktori penyimpanan (default direktori saat ini) |
| `--seed <int>` | Seed tetap menjamin bisa direproduksi |
| `--ratio 16:9` | Rasio gambar |

### Perintah Berguna Lainnya dari arkcli

| Perintah | Kegunaan |
|---|---|
| `arkcli models search seedance` | Cek versi model Seedance yang tersedia |
| `arkcli pricing models` | Cek harga akun saat ini |
| `arkcli usage balance` | Cek kuota gratis/saldo paket sumber daya |
| `arkcli usage stats --start ... --end ...` | Cek statistik pemakaian |
| `arkcli resources list` | Daftar sumber daya yang tersedia untuk profile saat ini |
| `arkcli profile create` | Beralih multi-proyek/region |
| `arkcli helper configure hermes` | Konfigurasi integrasi Hermes Agent Plan |

## Jebakan Integrasi dan Solusi Terverifikasi

### ⚠️ Bug Path Windows --input @file (v0.1.17-v1.0.1)

`--input @file` di Windows saat mengubah path backslash menjadi URL `file://D:\\...` parsingnya gagal (error `invalid port`). **Workaround**: pakai URL HTTP sebagai nilai --input (`--input "https://url/to/image.png"`). Model bisa menerima URL yang bisa diakses publik. Juga bisa memakai Python SDK lewat Base64 untuk meneruskan gambar guna menghindari batasan ini. `--input` mendukung awalan role: `first:` / `last:` / `ref:` / `none:`.

> **Pembaruan teruji 2026-09-29**: kanal file lokal sisi gambar (Seedream) sudah dipatok —— `--input 'ref:file://D:/<path dengan slash miring>'` (dua slash) bisa dipakai, bentuk tiga slash `file:///` dan `@` keduanya gagal; detail lihat `references/image-gen-routing.md` §Adaptasi: Seedream. Bentuk file lokal sisi video (`first:` / `last:` / `ref:`) belum teruji —— sementara lewat URL publik atau file_id Files API.

### ⚠️ --ratio 2.39:1 Tidak Didukung seedance 2.0

Rasio layar lebar `--ratio 2.39:1` API melaporkan `not valid for model`. Pakai `--ratio 16:9` untuk generate, lalu crop dalam compositing pascaproduksi.

### ⚠️ ID Model Wajib Membawa Nomor Versi

Nama polos seperti `doubao-seedance-2-0` melaporkan `does not exist`. Format yang benar: `doubao-seedance-2-0-260128`, `doubao-seedance-1-5-pro-251215`, `doubao-seedream-4-5-251128`. Lewat `arkcli models search <name>` cek field `primary_version` atau dapatkan dari dokumentasi konsol.

### ⚠️ Seedream Wajib Tambah --modality image

Tanpa flag ini → arkcli secara default masuk endpoint video → `model_not_found (terlihat di control plane tapi not found di data plane)`. Ini bukan model belum diaktifkan —— tambahkan `--modality image` langsung tembus. ID yang benar: `doubao-seedream-4-5-251128` / `doubao-seedream-5-0-260128`.

### SSO + Pembuatan Profile (Terminal Non-Interaktif)

Alur integrasi lengkap di lingkungan Agent (terminal non-interaktif) (2026-06-21 benar-benar tembus):

```bash
# Step 1: Dapatkan URL otorisasi
arkcli auth login --no-browser
# → Browser membuka authorize_url → selesaikan login → salin kode otorisasi

# Step 2: Kirim kode otorisasi (langkah ini SSO berhasil tapi pemilihan proyek di lingkungan agent akan gagal, normal)
arkcli auth login --no-browser --code "<kode otorisasi>"

# Step 3: Buat Profile manual (hindari pemilihan proyek interaktif)
arkcli profile create \
  --type platform \
  --project default \
  --region cn-beijing \
  --no-interactive \
  --set-default

# Verifikasi
arkcli auth status    # → logged_in: true
arkcli profile show   # → base_url + api_key
```

**Jebakan**:
- Flag `--no-browser` ada di lapisan `login`, **bukan** di lapisan sub-perintah `volc-sso`
- Pemilihan proyek interaktif setelah SSO di lingkungan agent pasti gagal → wajib buat manual `profile create --no-interactive`
- Kode otorisasi hanya berlaku 10 menit
- Skill instalasi `+connect` dalam binary versi publik tidak mengandung skill tertanam (perlu versi internal)

### Batas Bawah Ukuran Seedream

`doubao-seedream-4-5` mensyaratkan minimum **3.686.400 piksel** (≈ 2048×2048). 1280×720 = 921.600 akan error:
```
image size must be at least 3686400 pixels
```
Solusi: `--size 2048x2048` atau `--size 2K`.

| Model | ID | Kegunaan | Catatan |
|---|---|---|---|
| **Seedance 2.0** | `doubao-seedance-2-0-260128` | Generate video (4K) | --resolution 4k, ~785K tokens/4s |
| **Seedance 1.5 Pro** | `doubao-seedance-1-5-pro-251215` | Generate video (draft) | draft + camera_fixed didukung |
| **Seedream 5.5** | `doubao-seedream-5-5-261028` | Generate gambar (andalan terbaru) | ✅ 2026-12-09 teruji; wajib `--modality image`, 16:9 pakai `2560x1440`, output `ark-gen.png` |
| **Seedream 5.0** | `doubao-seedream-5-0-260128` | Generate gambar | ⚠️ Wajib --modality image |
| **Seedream 4.5** | `doubao-seedream-4-5-251128` | Generate gambar | ⚠️ Wajib --modality image, ≥2048×2048, output `ark-gen.jpeg` |

## Penagihan

Seedance 2.0: input 45 yuan/M token, output 45 yuan/M token.

**Biaya referensi video 5 detik:**
- 480p: ~2,31 yuan
- 720p: ~4,97 yuan
- 1080p: ~12,26 yuan

Pengguna baru punya kuota uji coba gratis.

## Contoh Pemanggilan (Python)

```python
import os
from volcenginesdkarkruntime import Ark

client = Ark(
    ak=os.environ["VOLC_ACCESSKEY"],
    sk=os.environ["VOLC_SECRETKEY"]
)

# Image-to-video (keyframe storyboard → klip video)
response = client.responses.create(
    model="doubao-seedance-2-0-260128",
    input="Pemandangan malam kota cyberpunk, kamera perlahan naik dari tanah, cahaya neon terpantul dalam air hujan",
    video={
        "duration": 5,
        "resolution": "720p",
        "reference_image": ref_img_url  # Berasal dari gambar storyboard Seedream
    }
)

# Generate keyframe storyboard
img_response = client.images.generate(
    model="doubao-seedream-5-0-260128",
    prompt="Pemandangan malam kota cyberpunk, hujan lampu neon, sudut rendah menengadah, 16:9",
    size="1280x720"
)
```

## Posisi dalam Alur Kerja Muse Video

```
Muse Video Creative Package
        │
        ├─ Kompilasi model Phase 7.5 → JSON model_compilation
        │                        (prompt enam segmen + image_ref + perintah arkcli)
        │
        ├─ Storyboard Phase 6 → Seedream 5.0 generate keyframe storyboard
        │                  (menggantikan pemanggilan image_gen semula)
        │
        ├─ Generate per shot → Seedance 2.0 image-to-video
        │              (memakai perintah arkcli dalam model_compilation)
        │
        └─ Compositing akhir → HyperFrames
```

## Gagasan Desain Prompt Compiler

Yang dihasilkan Muse Video adalah deskripsi storyboard yang dibaca manusia (termasuk bahasa shot, cahaya-bayangan, komposisi), perlu dikompilasi menjadi format yang bisa dikonsumsi Seedance:

```json
{
  "shot_id": "S03",
  "model": "doubao-seedance-2.0",
  "prompt": "Pemandangan malam kota cyberpunk, hujan lampu neon, sudut rendah menengadah, kamera perlahan naik...",
  "reference_image": "storyboard_S03.png",
  "duration": 5,
  "resolution": "720p",
  "motion": "camera_pan_up"
}
```

Tanggung jawab Prompt Compiler: dari deskripsi storyboard + catatan sutradara Creative Package → ekstrak elemen visual inti → buang bahasa naratif → rakit menjadi prompt Inggris/Mandarin. Kuncinya adalah **tidak kehilangan maksud sutradara tahap Muse Video**.

> **Pembaruan v0.30.0**: Prompt Compiler sudah resmi ditingkatkan menjadi Model Compiler Phase 7.5 (lihat `references/model-compiler.md`). Di sini teks asli gagasan desain dipertahankan sebagai referensi historis.
