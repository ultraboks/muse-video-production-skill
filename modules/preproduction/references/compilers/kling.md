---
id: "kling"
name: "Kling (2.5 / 3.0 / Omni / 4.0)"
provider: "kling"
models:
  - "kling-v3-omni"
  - "kling-v3"
  - "kling-v4"
  - "kling-v2-5"
adapter_status: "doc-inferred"
default_channel: "api_bundle"
supported_channels:
  - "api_bundle"
  - "studio_runbook"
  - "agent_handoff"
prompt_style: "Narasi sinematik + camera_control terstruktur + batasan negatif"
capabilities:
  min_duration: 5
  max_duration: 30
  durations: []
  resolutions: ["720p", "1080p", "4k"]
  aspect_ratios: ["16:9", "9:16", "1:1"]
  max_image_refs: 10
  max_video_refs: 5
  max_audio_refs: 2
  supports_first_frame: true
  supports_last_frame: true
  supports_native_audio: true
  supports_multi_shot: true
  supports_camera_control: true
  supports_ref_weight: true
  supports_video_ref: true
  billing_unit: "seconds"
  currency: "CNY"
best_for: "Gerakan kamera parametrik 3D yang presisi, referensi elemen multi-subjek (Omni), dinamika manusia berkualitas tinggi, dan film komersial 4K HDR"
---

# Adaptasi Model: Kling (2.5 / 3.0 / Omni / 4.0)

> **ID Model**: `kling-v3-omni` (andalan multi-referensi) / `kling-v3` / `kling-v4` (shot panjang 4K HDR) / `kling-v2-5`
> **Channel Default**: `api_bundle` (REST asinkron); bisa juga beralih ke `studio_runbook` (kartu operasi Kling Web) atau `agent_handoff`.
> **Status Pengujian**: 📄 Terverifikasi dokumen · belum teruji (disusun berdasarkan dokumentasi resmi pada 2026-12-08; naik ke ✅ Teruji setelah trial shot pertama)

---

## 1. Tingkatan Kemampuan per Versi

| Kemampuan | Kling 2.5 | Kling 3.0 / 3.0 Omni | Kling 4.0 / Flash |
|---|---|---|---|
| **Durasi** | 5s / 10s | 5–15s (mendukung narasi multi-shot ≤6 shot) | **5–30s** |
| **Resolusi** | 720p / 1080p | 1080p | **Hingga 4K + HDR 10-bit** |
| **Multi-referensi / elemen** | `subject_image_list` multi-gambar | **Fusi multi-elemen Omni** (tokoh/properti/scene dijangkar terpisah) | Multi-keyframe (≤10) + aset campuran Omni (≤15) |
| **Sinkronisasi audio-visual native** | ❌ (perlu R2 eksternal) | ✅ Didukung | ✅ Didukung |
| **Gerakan kamera terstruktur** | ✅ JSON `camera_control` | ✅ JSON `camera_control` | ✅ JSON `camera_control` |

---

## 2. Dialek Kompilasi Prompt (termasuk `negative_prompt` dan `camera_control`)

### 2.1 Prompt Positif (bahasa Mandarin/Inggris sama-sama bisa; untuk kontrol shot komersial yang detail direkomendasikan bahasa Inggris)
- **Mode visual penuh**: `[Subject + Appearance/Action] + [Environment & Props] + [Lighting & Atmosphere] + [Cinematography & Texture]`, pertahankan jangkar emosi Narrative Anchor.
- **Mode motion-first**: saat first frame terkunci, ringkas deskripsi penampilan, fokus pada dinamika mikro fisik, aliran cahaya, dan ritme gerakan kamera.
- **Batasan negatif (`negative_prompt`)**: otomatis tuliskan item penghindaran jebakan khusus shot tersebut, kerangka default:
  `blurry, distorted anatomy, flickering texture, watermark, on-screen text, subtitles, sudden morphing`

### 2.2 Kemampuan Khas: Pemetaan JSON `camera_control` Terstruktur
Kling mendukung kompilasi parameter gerakan kamera DP menjadi **objek numerik terpisah** yang ditulis ke `shots[].camera_control` (bukan hanya mengandalkan tebakan bahasa alami):

| Istilah Gerakan Kamera DP | Objek `camera_control` yang Disarankan |
|---|---|
| Pan kiri / kanan horizontal | `{"type": "pan_left", "horizontal": -40, "vertical": 0, "zoom": 0, "speed": "medium"}` / `horizontal: +40` |
| Push-in perlahan / push-in cepat | `{"type": "zoom_in", "horizontal": 0, "vertical": 0, "zoom": 25, "speed": "slow"}` / `zoom: 65, speed: "fast"` |
| Pull-out | `{"type": "zoom_out", "horizontal": 0, "vertical": 0, "zoom": -30, "speed": "medium"}` |
| Naik / turun | `{"type": "tilt_up", "vertical": 35, "speed": "slow"}` / `tilt_down, vertical: -35` |
| Orbit | `{"type": "orbit", "horizontal": 45, "speed": "slow"}` |
| Kamera tetap | `{"type": "static", "horizontal": 0, "vertical": 0, "zoom": 0}` |

> Catatan: nama field yang persis bisa sedikit berbeda antara koneksi langsung resmi Kling dan gateway pihak ketiga; sebelum eksekusi, cocokkan field dengan dokumentasi gateway yang dipilih akun saat ini; sekaligus pertahankan deskripsi gerakan kamera dalam teks sebagai pengaman ganda.

---

## 3. Pemetaan Referensi Multimodal

| Slot Muse Video | Field API Kling | Keterangan |
|---|---|---|
| `first_frame_ref` | `image` / `first_frame_image` | URL publik atau Base64, mengunci komposisi awal |
| `last_frame_ref` | `image_tail` / `last_frame_image` | Mengunci frame akhir, mewujudkan interpolasi first/last frame yang mulus |
| `image_refs[]` (karakter/properti) | `subject_image_list[]` | Tiap item berisi URL `subject_image` + `weight` (0.0–1.0), karakter 0.85, properti 0.75 |
| `image_refs[]` (mood scene) | `scene_image` | Penjangkaran latar lingkungan terpisah (mode Omni) |

---

## 4. Template Eksekusi (`api_bundle` + `studio_runbook`)

### 4.1 Payload REST Asinkron (submit `POST` + polling `GET`)
- **Autentikasi**: `Authorization: Bearer <KLING_API_KEY>` + `Content-Type: application/json`
- **Prasyarat aset**: jika gambar lokal tidak punya URL publik, di `execution.upload_steps[]` beri petunjuk untuk mengunggah dulu ke object storage atau mengonversi ke Base64, dan daftarkan ke `file_registry[].remote_refs.public_url`.

```json
{
  "model_name": "kling-v3-omni",
  "prompt": "<compiled_prompt>",
  "negative_prompt": "blurry, distorted, watermark, on-screen text, subtitles",
  "subject_image_list": [
    {
      "subject_image": "https://example.com/character-anchor.png",
      "weight": 0.85
    }
  ],
  "scene_image": "https://example.com/scene-mood.jpg",
  "duration": 5,
  "aspect_ratio": "16:9",
  "camera_control": {
    "type": "zoom_in",
    "horizontal": 0,
    "vertical": 0,
    "zoom": 20,
    "speed": "slow"
  }
}
```

### 4.2 Kartu Operasi Kling Web (`studio_runbook`)
Jika pengguna memakai Kling versi web (tanpa API Key):
- Step 0 unggah elemen subjek ke "Pustaka Subjek / Referensi Multi-Gambar", path lokal bisa disalin satu klik;
- Tiap shot tandai "Image-to-Video (first/last frame)" atau "Referensi Multi-Gambar / Omni", nilai slider kontrol gerakan kamera yang bersesuaian, prompt positif dan negatif, serta tingkat kualitas (kualitas tinggi/edisi master).

---

## 5. Estimasi Biaya dan Hal yang Perlu Diperhatikan

- **Titik penagihan**: ditagih per detik/tingkat kualitas, ditulis ke `cost_estimate: { "unit": "seconds", "amount": <duration>, "currency": "CNY", "approx_display": "Ditagih per detik/tingkat (<model_name> · <duration>s)" }`.
- **Hal yang perlu diperhatikan**:
  1. Saat memilih `kling-v2-5` dan `audio_gen.route == "native"`, perlu peringatan penurunan untuk beralih ke audio eksternal R2 (baru 3.0+ yang native membawa audio);
  2. Dalam mode first/last frame, jika perubahan gambar first ke last terlalu melonjak, naikkan durasi ke ≥8s atau pecah menjadi 2 shot.
