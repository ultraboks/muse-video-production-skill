---
id: "google-flow-veo"
name: "Google Flow (Omni 1.2 Flash / Veo 3.1) (dua jalur: kartu operasi studio + API)"
provider: "google-flow"
models:
  - "google-flow-omni1.2-flash"
  - "google-flow-veo3.1"
  - "gemini-omni-1.2-flash"
  - "veo-3.1-generate-001"
  - "veo-3.1-fast-generate-001"
adapter_status: "measured"
default_channel: "studio_runbook"
supported_channels:
  - "studio_runbook"
  - "api_bundle"
  - "agent_handoff"
prompt_style: "Narasi bahasa Inggris ala sutradara film Flow / Veo"
capabilities:
  min_duration: 4
  max_duration: 8
  durations: [4, 6, 8]
  resolutions: ["360p", "720p", "1080p", "4k"]
  aspect_ratios: ["16:9", "9:16"]
  max_image_refs: 3
  max_video_refs: 1
  max_audio_refs: 0
  supports_first_frame: true
  supports_last_frame: true
  supports_native_audio: true
  supports_multi_shot: false
  supports_camera_control: false
  supports_ref_weight: false
  supports_video_ref: true
  billing_unit: "credits"
  currency: "CREDITS"
best_for: "Kualitas cahaya sinematik, ingest batch di browser + penguncian first frame / fallback gambar referensi + penyempurnaan ala sutradara di SceneBuilder, atau batch run API Gemini/Vertex Veo 3.1"
---

# Adaptasi Model: Google Flow (Omni 1.2 Flash / Veo 3.1) (adaptasi dua jalur)

> **Posisi dua jalur**:
> - **Jalur A (default): `studio_runbook` — kartu operasi studio kreasi Google Flow Web** (aplikasi Web murni cloud, tanpa kemampuan baca file lokal langsung; output daftar ingest batch Step 0 + kartu salin satu klik penguncian first frame / fallback gambar referensi per shot + kartu penghubung SceneBuilder, semuanya dilengkapi path absolut lokal).
> - **Jalur B: `api_bundle` — API Veo 3.1 / Omni (Gemini API / Vertex AI SDK `google-genai`)**, untuk batch run otomatis.
> **Status Pengujian**: ✅ Jalur Flow Web sudah teruji ujung ke ujung sampai menghasilkan film (2026-12-09, verifikasi hasil produksi nyata S01 1080p "Taoyun Qijing": penagihan presisi Omni 1.2 Flash 12 Credits/4s, first frame dan kartu karakter saling eksklusif, video dari gambar referensi fidelitas komposisi 1:1 + pengikatan karakter, kepala perintah tanpa pertanyaan balik untuk asisten percakapan, output langsung 1080p yang sudah di-upscale HD); jalur B API masih 📄 terverifikasi dokumen.

---

## 1. Batas Kemampuan dan Batasan Keras (termasuk kalibrasi film hasil produksi nyata Flow 2026-12-09)

| Dimensi | Batasan | Kesimpulan Uji Nyata dan Catatan |
|---|---|---|
| **Durasi sekali generasi** | Tingkat diskret **`4s` / `6s` / `8s`** | Shot yang melebihi 8s harus dipecah atau diperpanjang lewat **Extend** di SceneBuilder / API |
| **Resolusi dan upscaling (teruji)** | **Omni 1.2 Flash native `720p` / `360p`**, menu unduhan langsung berisi bawaan **`1080p sudah di-upscale HD`** (teruji `1920×1080, 24fps, ~10 Mbps`) dan `upgrade 4K` | Perintah percakapan seragam meminta `720p`; setelah film jadi, di menu unduhan kanan atas langsung pilih `1080p sudah di-upscale HD` untuk mengunduh, dan upscale HD sekalian bisa menghapus tanda AI samar di sudut gambar asli |
| **Penagihan presisi teruji** | **Omni 1.2 Flash `3 Credits / detik`** (teruji 4s 720p = **12 Credits**, 6s ≈ 18 Credits) | Unduhan upscale HD 1080p tidak memotong Credits kedua kalinya; upgrade 4K memerlukan paket yang bersesuaian |
| **Rasio gambar** | **`16:9`** (film horizontal) / **`9:16`** (video pendek vertikal) | Tidak mendukung 1:1 / 4:3 / 21:9 (perlu dibuat dalam 16:9 atau 9:16 lalu di-crop) |
| **First frame vs gambar referensi/kartu karakter saling eksklusif (kunci teruji!)** | **Video dari first frame tidak mendukung pengikatan kartu karakter atau gambar referensi tambahan secara bersamaan**; tetapi **video dari gambar referensi (Omni 1.2 Flash) mendukung pengiriman bersama gambar storyboard + kartu karakter + gambar produk (total gambar terlampir ≤ 3, termasuk gambar storyboard itu sendiri)** | **Cara emas teruji (S01 10/10 sekali lolos)**: bangun tokoh utama inti ke aset "Karakter" di sebelah kiri, seret batch seluruh gambar storyboard dan gambar produk ke "Pustaka" → di kotak percakapan lampirkan bersama `gambar storyboard + kartu karakter (+ gambar produk)` (total ≤3 item), pakai **mode video dari gambar referensi** dan tambahkan kepala kontrol tanpa pertanyaan balik di depan prompt; teruji bisa mewujudkan penguncian komposisi mendekati 1:1 + konsistensi karakter/produk sekaligus! Mode first frame gambar tunggal murni hanya dipakai saat sambungan mulus absolut piksel frame ke-0 benar-benar dibutuhkan |
| **Interaksi file lokal (teruji)** | **Aplikasi Web murni cloud, tanpa App desktop native** | Asisten percakapan Flow dibatasi sandbox keamanan browser sehingga **tidak bisa membaca path lokal `D:\...`**; pada Step 0, pilih semua materi `frames/` sekali jalan lalu seret ke kanvas tengah atau "Pustaka" di sebelah kiri, dan bangun tiga tampilan karakter ke "Karakter" di sebelah kiri |
| **Sinkronisasi audio-visual native** | ✅ Output teruji AAC 48kHz stereo | Untuk proyek musik latar eksternal, di akhir prompt catat `no background music` untuk mendapatkan suara lingkungan alami yang bersih dan terkendali (teruji rata-rata S01 -34,3 dB, berisi suara kucing dan angin yang presisi, tanpa musik latar yang berantakan) |

---

## 2. Dialek Kompilasi Prompt (narasi bahasa Inggris ala sutradara film)

Veo 3.1 / Flow merespons paling baik terhadap **bahasa Inggris sinematik yang alami dan koheren** (tidak perlu label XML, hindari menumpuk kata kunci pembuatan gambar):

### 2.1 Mode Visual Penuh (`Ingredients to Video` / `Text to Video`)
Struktur kalimat yang direkomendasikan:
`[Shot type & camera movement] of [Subject & subtle emotion/Narrative Anchor] [performing Action] in [Scene/Environment]. [Lighting & color cause]. [Lens/texture aesthetic]. [Audio cue if native].`

- Contoh:
  `A slow dolly-in medium close-up of a craftsman examining a translucent red plastic flip-flop on a matte charcoal workbench. Warm 3200K tungsten softbox light catches the ridged texture while shallow depth of field softens the background. Cinematic 35mm film texture, crisp studio foley of plastic flexing, no background music.`

### 2.2 Mode Motion-First (`Frames to Video`, mengunci Start Frame)
Saat memilih `Frames to Video` dan memasukkan `first_frame_ref`:
- Fokuskan deskripsi pada **transisi fisik dan gerakan kamera antara frame awal dan keadaan akhir**, hindari menggambar ulang subjek gambar;
- Jika `last_frame_ref` juga dimasukkan, jelaskan dengan gamblang jalur aksi di bagian tengah (misalnya `Smoothly transition from the wide silhouette to the sunlit macro texture as the camera glides forward at an even pace.`).

---

## 3. Jalur A: Kartu Operasi Studio Google Flow Web (`studio_runbook`, default)

Ikuti alur gerak teruji tiga tahap di `references/channels/studio-runbook.md`:
1. **Step 0 · Seret batch ke pustaka + bangun arsip karakter (masuk dalam 10 detik)**:
   - Bangun tiga tampilan tokoh utama ke aset **"Karakter"** di sebelah kiri (mendapatkan pengikatan konsistensi karakter lintas shot);
   - Buka direktori `frames/`, pilih semua gambar storyboard dan gambar produk/suasana yang tersisa, seret sekali jalan ke kanvas Flow atau **"Pustaka"** di sebelah kiri;
   - `export_html.py` / `export_handoff.py` secara sinkron mencantumkan laci aset referensi global dan tombol salin path absolut gambar tunggal.
2. **Step 1..N · Kartu per shot (kirim langsung satu klik tanpa pertanyaan balik ke asisten percakapan Flow)**:
   - **Jalur utama default (ada gambar storyboard + referensi karakter/produk) → video dari gambar referensi (`Reference to Video · Omni 1.2 Flash`)**: lampirkan `gambar storyboard + kartu karakter (+ gambar produk)`, **total gambar terlampir ≤ 3 item**;
   - **Jalur first frame murni (hanya satu gambar storyboard, tanpa referensi tambahan) → video dari first frame (`Frames to Video`)**;
   - **Kepala kontrol tanpa pertanyaan balik**: Tab 3 konsol secara default menyediakan **"📋 Salin perintah percakapan Flow (termasuk mode/durasi/rasio/prompt)"** (otomatis menyambungkan mode, model, penguncian komposisi, durasi, 16:9, 720p, jumlah generasi 1 di depan prompt bahasa Inggris; tempel ke kotak percakapan Flow lalu langsung Enter tanpa memicu pertanyaan balik; tombol "hanya salin prompt bahasa Inggris murni" juga dipertahankan); pada popup pemotongan Credits pertama, bisa klik **`✓ Setujui selalu di proyek ini`** untuk mempercepat;
   - Setelah film keluar, klik unduh di kanan atas → langsung pilih **`1080p sudah di-upscale HD`** dan simpan ke path output yang disarankan.
3. **Step terakhir · Kartu perakitan SceneBuilder**:
   - Di `model_compilation.shot_chain`, tandai per shot strategi `Hard Cut` / `Extend` (lanjutkan shot >8s) / `Jump To` (lompat scene tanpa sambungan).

---

## 4. Jalur B: Template API Veo 3.1 (`api_bundle` · SDK `google-genai`)

Saat pengguna memilih `delivery_channel: "api_bundle"`, tulis ke `execution` (`format: "python_sdk"`):

```python
import time
from google import genai
from google.genai import types

client = genai.Client()  # membaca variabel lingkungan GEMINI_API_KEY

operation = client.models.generate_videos(
    model="veo-3.1-generate-001",  # untuk pratinjau cepat bisa memakai veo-3.1-fast-generate-001
    prompt="<compiled_prompt>",
    config=types.GenerateVideosConfig(
        negative_prompt="blurry, distorted, watermark, on-screen text, subtitles",
        aspect_ratio="16:9",
        resolution="1080p",
        duration_seconds=6,  # 4 | 6 | 8
    ),
)

while not operation.done:
    time.sleep(10)
    operation = client.operations.get(operation)

video = operation.response.generated_videos[0]
client.files.download(file=video.video)
video.video.save("renders/s1/shot_p1.mp4")
```
> Jika perlu memasukkan first frame/gambar referensi (Ingredients-to-Video / First & Last Frame), masukkan `types.Image.from_file(location=r"D:\...\storyboard_p1.png")` yang dimuat lokal lewat parameter `image` / `reference_images` SDK `google-genai` (di `execution.upload_steps[]` tandai path absolut lokal).

---

## 5. Estimasi Biaya dan Hal yang Perlu Diperhatikan

- **Penagihan teruji jalur Flow (Omni 1.2 Flash)**: `cost_estimate: { "unit": "credits", "amount": <duration * 3>, "currency": "CREDITS", "approx_display": "~<duration*3> Flow Credits (Omni 1.2 Flash 720p + upscale 1080p)" }` (teruji 4s = 12 Credits, 6s ≈ 18 Credits);
- **Penagihan jalur API Veo**: `cost_estimate: { "unit": "seconds", "amount": <duration>, "currency": "USD", "approx_display": "API Veo 3.1 ditagih per detik (<duration>s)" }`;
- **Hal yang perlu diperhatikan**:
  1. Jika naskah asli berisi shot 5s atau 10s: 5s disarankan disejajarkan ke `6s` (crop 1s di pascaproduksi), 10s disarankan dipecah menjadi `6s + 4s Extend` atau 2 shot terpisah;
  2. Total gambar terlampir Reference-to-Video (termasuk gambar storyboard itu sendiri) kendalikan ketat di **≤ 3 item**; prioritaskan mempertahankan "gambar storyboard shot saat ini + kartu karakter + gambar produk" (gambar suasana bisa dihilangkan saat sudah terpanggang ke gambar storyboard);
  3. Saat mengunduh, seragam pilih **`1080p sudah di-upscale HD`** (upgrade 4K memerlukan langganan tingkat lebih tinggi).
