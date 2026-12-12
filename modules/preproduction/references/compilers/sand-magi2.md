---
id: "sand-magi2"
name: "Sand.ai MAGI-2"
provider: "sand-ai"
models:
  - "magi-2"
  - "sand-ai/magi-2/image-to-video"
  - "magi-2/text-to-video"
adapter_status: "doc-inferred"
default_channel: "api_bundle"
supported_channels:
  - "api_bundle"
  - "agent_handoff"
prompt_style: "Enam elemen ala sutradara MAGI-2 (termasuk petunjuk suara asli)"
capabilities:
  min_duration: 4
  max_duration: 30
  durations: []
  resolutions: ["1080p"]
  aspect_ratios: ["16:9", "9:16", "1:1", "4:3", "3:4", "21:9"]
  max_image_refs: 10
  max_video_refs: 5
  max_audio_refs: 5
  supports_first_frame: true
  supports_last_frame: true
  supports_native_audio: true
  supports_multi_shot: true
  supports_camera_control: false
  supports_ref_weight: false
  supports_video_ref: true
  billing_unit: "seconds"
  currency: "USD"
best_for: "Shot panjang sinematik 4–30s, sinkronisasi dialog/soundscape native, mendukung akses dua API: native dan kompatibel Ark"
---

# Adaptasi Model: Sand.ai MAGI-2

> **ID Model**: `magi-2`｜**Channel Default**: `api_bundle`｜**Status Pengujian**: 📄 Terverifikasi dokumen · belum teruji (disusun berdasarkan dokumentasi resmi pada 2026-12-08; naik ke ✅ Teruji setelah trial shot pertama)
> **Dokumentasi Resmi**: https://platform.sand.ai/docs/get-started/
> **Sorotan dua jalur**: selain API native (`https://api.sand.ai`), Sand.ai secara resmi menyediakan **endpoint kompatibel Ark SDK** (`https://api.sand.ai/compatible/ark/api/v3`), sehingga workflow yang sudah terhubung ke Volcengine Ark bisa dipakai ulang dengan mulus.

---

## 1. Batas Kemampuan dan Batasan Keras

| Dimensi | Batasan | Catatan |
|---|---|---|
| **Durasi** | `4`–`30` detik (detik bulat) | Mendukung narasi panjang satu shot atau penampilan multi-shot berurutan bertimestamp |
| **Resolusi** | **Hanya `1080p`** (25 FPS, MP4 H.264) | Tidak bisa memasukkan `720p` / `4k`; jika dihilangkan, default `1080p` |
| **Rasio gambar** | `16:9` / `9:16` / `1:1` / `4:3` / `3:4` / `21:9` | `aspectRatio` wajib diisi, mendukung native layar lebar sinematik `21:9` |
| **Multimodal `parts[]`** | 1–21 item (sesuai urutan input) | Wajib berisi tepat 1 blok `text` + ≤10 `reference_image` + ≤5 `reference_video` (dan audio referensi opsional) |
| **Audio native** | ✅ Aktif secara default (`generateAudio: true`) | Dialog, efek suara lingkungan, dan musik latar dibuat sinkron; untuk proyek murni visual/musik eksternal, atur eksplisit `generateAudio: false` |
| **Batas prompt** | Maksimal 15.000 karakter | Mendukung `enhancePrompt` (sakelar ekspansi otomatis) dan `seed` (bilangan bulat tetap bisa direproduksi, `-1` acak) |

---

## 2. Dialek Kompilasi Prompt (urutan ala sutradara)

### 2.1 Mode Visual Penuh (`prompt_mode: "full_visual"`)
MAGI-2 direkomendasikan memakai **urutan enam elemen ala sutradara** yang alami dan koheren:
**Subject → Scene / Environment → Action → Lighting → Camera Movement → Sound Description**

- **Subject + Action**: pertahankan kata jangkar emosi Narrative Anchor; saat ada gambar referensi, rujuk langsung subjek di gambar, jangan ulangi detail wajah dalam teks.
- **Camera**: pakai langsung tabel terjemahan bahasa Inggris gerakan kamera umum di `references/model-compiler.md`.
- **Sound Description (keunggulan kunci)**:
  - Saat `audio_gen.route == "native"`, masukkan dialog yang presisi ke dalam tanda kutip ganda bahasa Inggris (misalnya `She whispers, "Are you still awake?"`), tuliskan efek suara lingkungan secara eksplisit (`rain tapping on window glass, distant traffic hum`); saat tidak butuh musik latar, tuliskan dengan jelas `no background music`.
  - Saat `audio_gen.route` adalah `external` / `none`, atur API `"generateAudio": false`, dan di akhir prompt jangan tulis deskripsi musik latar.

### 2.2 Mode Motion-First (`prompt_mode: "motion_first"`)
Saat `shot_intent == "first_frame_lock"` dan gambar referensi first frame dimasukkan:
- Awali dengan kalimat penguncian yang jelas: `Keep the exact framing, subject, lighting, and composition of the reference image.`
- Langsung ikuti dengan lintasan gerakan kamera yang presisi, perubahan fisik, dan kontrol ritme, tanpa menggambar ulang penampilan.

---

## 3. Referensi Multimodal dan Jalur Unggah Aset

Antarmuka native MAGI-2 memakai **mekanisme aset dua langkah** (isomorfik dengan Volcengine Files API, tidak perlu image host publik):

| Slot Muse Video | Pemetaan Native MAGI-2 | Keterangan |
|---|---|---|
| `first_frame_ref` | `reference_image` pertama di `parts[]` (atau field first frame gateway `image`) | Di `text` catat untuk mempertahankan komposisi first frame; urutan paling depan weight-nya paling tinggi |
| `last_frame_ref` | Gambar referensi last frame (gateway `last_image` / `reference_image` posisi terakhir) | Hanya diaktifkan saat interpolasi first/last frame dibutuhkan |
| `image_refs[]` | `{"type": "reference_image", "image": {"assetId": "<ID>"}}` di `parts[]` | Maksimal 10 gambar, diurutkan berdasarkan prioritas `ordered_assets[]` |
| `video_ref` | `{"type": "reference_video", "video": {"assetId": "<ID>"}}` di `parts[]` | Maksimal 5 klip, untuk ritme aksi atau kelanjutan gaya |

---

## 4. Template Eksekusi (`api_bundle`)

### Step 1 · Perintah Prasyarat Unggah Aset (tulis ke `execution.upload_steps[]`)
> Di Windows, path `curl -F "file=@..."` seragam memakai garis miring dan tanda kutip ganda (misalnya `D:/.../storyboard_p1.png`).

```bash
# Unggah gambar referensi lokal → dapatkan assetId numerik
ASSET_ID_1=$(curl -fsS "https://api.sand.ai/v1/assets" \
  -H "Authorization: Bearer $SAND_API_KEY" \
  -F "file=@D:/<project_root>/frames/storyboard_p1.png" \
  | python -c "import json,sys; print(json.load(sys.stdin)['id'])")
```

### Step 2 · Request Generasi Native (`POST https://api.sand.ai/v2/generations`)
Tulis ke `execution.command_or_payload` (`format: "http_json"` atau `cli`):

```json
{
  "model": "magi-2",
  "parts": [
    {
      "type": "text",
      "text": "<compiled_prompt>"
    },
    {
      "type": "reference_image",
      "image": {
        "assetId": "<ASSET_ID_1>"
      }
    }
  ],
  "duration": 6,
  "aspectRatio": "16:9",
  "resolution": "1080p",
  "generateAudio": true,
  "enhancePrompt": false,
  "seed": -1
}
```

### Jalur Alternatif · Endpoint Kompatibel Ark SDK
Jika tim sudah punya skrip batch run `volcenginesdkarkruntime`, cukup ganti `base_url` dan `api_key`:
```python
import os
from volcenginesdkarkruntime import Ark

client = Ark(
    base_url="https://api.sand.ai/compatible/ark/api/v3",
api_key=<redacted>
)
```

---

## 5. Estimasi Biaya dan Hal yang Diketahui Perlu Diperhatikan

- **Titik penagihan**: ditulis ke `cost_estimate: { "unit": "seconds", "amount": <duration>, "currency": "USD", "approx_display": "Ditagih per detik (1080p / <N>s, mengacu pada harga di konsol Sand.ai)" }`.
- **Hal yang diketahui perlu diperhatikan**:
  1. `resolution` hanya mendukung `1080p` (jika butuh film akhir 4K, perlu super-resolusi pascaproduksi atau beralih ke Seedance 2.5 / Kling 4.0);
  2. Di `parts[]` **wajib dan hanya boleh ada 1** item `type: "text"`;
  3. Saat mengontrol storyboard secara detail, disarankan mematikan `"enhancePrompt": false`, hindari ekspansi otomatis platform mengubah perintah pencahayaan/gerakan kamera sutradara;
  4. Saat `audio_gen.route != "native"`, wajib tuliskan eksplisit `"generateAudio": false` (karena default platform `true`).
