---
id: "alibaba-wan"
name: "Alibaba Tongyi Wanxiang Wan (2.6 / 2.7+ · DashScope)"
provider: "alibaba-dashscope"
models:
  - "wan2.7-i2v"
  - "wan2.7-r2v"
  - "wan2.6-i2v"
  - "wan2.6-r2v"
  - "wan2.6-t2v"
adapter_status: "doc-inferred"
default_channel: "api_bundle"
supported_channels:
  - "api_bundle"
  - "studio_runbook"
  - "agent_handoff"
prompt_style: "Sub-routing Wan I2V/R2V + label posisi characterN / Multi-Shot"
capabilities:
  min_duration: 5
  max_duration: 15
  durations: []
  resolutions: ["720P", "1080P"]
  aspect_ratios: ["16:9", "9:16", "1:1", "4:3", "3:4"]
  max_image_refs: 5
  max_video_refs: 3
  max_audio_refs: 1
  supports_first_frame: true
  supports_last_frame: true
  supports_native_audio: true
  supports_multi_shot: true
  supports_camera_control: false
  supports_ref_weight: false
  supports_video_ref: true
  billing_unit: "seconds"
  currency: "CNY"
best_for: "Pemahaman semantik bahasa Mandarin, pemisahan fleksibel first/last frame I2V dan referensi karakter R2V, multi-shot native (Multi-Shot), dan API yang hemat biaya"
---

# Adaptasi Model: Alibaba Tongyi Wanxiang Wan (2.6 / 2.7+ · DashScope)

> **Keluarga Model**: `wan2.7-i2v` (first frame / first+last frame / kelanjutan)｜`wan2.7-r2v` (video dari multi-referensi)｜`wan2.6-*`
> **Platform**: Alibaba Cloud Bailian Model Studio / DashScope｜**Channel Default**: `api_bundle` (REST asinkron)
> **Status Pengujian**: 📄 Terverifikasi dokumen · belum teruji (disusun berdasarkan dokumentasi resmi pada 2026-12-08; naik ke ✅ Teruji setelah trial shot pertama)

---

## 1. Ciri Arsitektur Inti: Routing Sub-Model Otomatis per Shot (`sub_model`)

API Tongyi Wanxiang membagi sub-model menurut bentuk tugas; compiler harus menentukan `shots[].sub_model` secara otomatis berdasarkan `shot_intent` dan aset tiap shot:

| Ciri Shot / `shot_intent` | Routing Otomatis `sub_model` | Field Input Kunci |
|---|---|---|
| Ada first frame terkunci (atau first+last frame), mengutamakan fidelitas komposisi (`first_frame_lock`) | **`wan2.7-i2v`** | `first_image_url` + `last_image_url` opsional + `audio_url` opsional |
| Ada 1–5 referensi karakter/produk/video, perlu interpretasi aksi yang bebas (`subject_fidelity`) | **`wan2.7-r2v`** | `reference_urls[]` (≤5 campuran gambar/video) + **prompt wajib menulis label posisi** |
| Murni text-to-video tanpa gambar referensi (`free_generation`) | **`wan2.6-t2v`** (atau T2V Wanxiang terbaru) | `prompt` + `shot_type: "multi"` opsional |

---

## 2. Dialek Kompilasi Prompt

### 2.1 Aturan Wajib R2V: Label Referensi Posisi (`character1` / `character2`)
Saat `sub_model` di-routing ke `wan2.7-r2v` / `wan2.6-r2v`, **semua subjek referensi yang dimasukkan ke `reference_urls[]` wajib disebut secara eksplisit di prompt sesuai urutannya**, jika tidak model akan mengabaikan gambar referensi terkait:
- `reference_urls[0]` → di prompt tulis `character1` (dan catat sebagai `character1` di `ordered_assets[0].model_slot`);
- `reference_urls[1]` → di prompt tulis `character2`;
- Contoh:
  `character1 sits at a warm wooden cafe table sipping espresso. Slow dolly in. Cut to character2 pushing open the glass door and smiling at character1.`

### 2.2 Mode Multi-Shot Native (`shot_intent: "multi_shot"`)
Saat beberapa panel pendek berurutan dikemas menjadi satu generasi 10–15s, atur parameter `"shot_type": "multi"`, dan prompt memakai struktur storyboard bertimestamp:
```text
Overall visual tone: <style & lighting>.
Shot 1 [0-4s] Wide tracking shot: character1 walking down a rain-slicked neon alley.
Shot 2 [4-8s] Close-up shot: character1 pauses and looks up, neon reflections in eyes.
Shot 3 [8-12s] High-angle crane up revealing the cyberpunk skyline.
```

### 2.3 Mode Motion-First I2V (`prompt_mode: "motion_first"`)
Saat memakai penguncian first frame `wan2.7-i2v`, bahasa Mandarin/Inggris sama-sama bisa (untuk proyek berbahasa Mandarin, keluarkan langsung bahasa Mandarin yang presisi atau dwibahasa, hindari distorsi terjemahan citra budaya), fokus mendeskripsikan gerakan kamera, dinamika fisik, dan transisi awal-akhir.

---

## 3. Batasan Kemampuan dan Endpoint Wilayah

| Dimensi | Batasan | Keterangan |
|---|---|---|
| **Endpoint wilayah** | Beijing `cn-beijing` / Singapura `ap-southeast-1` | ⚠️ API Key terikat kuat ke wilayah; pemakaian campur pasti memicu kegagalan autentikasi |
| **Header request asinkron** | **Wajib membawa** `X-DashScope-Async: enable` | Jika dihilangkan request gagal; setelah submit mengembalikan `task_id`, lakukan polling `GET` sampai `SUCCEEDED` |
| **Penulisan resolusi** | **Huruf besar `P`**: `720P` / `1080P` | Perhatikan bedanya dengan huruf kecil `1080p` di Seedance |
| **Transfer aset** | URL HTTP/HTTPS yang bisa diakses publik (direkomendasikan Alibaba Cloud OSS) | File lokal harus diunggah dulu ke OSS, dan didaftarkan di `file_registry[].remote_refs.oss_url` |
| **Input audio** | `audio_url` mendukung trek audio kustom dan sinkronisasi bibir multibahasa | Sinkronisasi audio-visual native juga bisa diaktifkan |

---

## 4. Template Eksekusi (`api_bundle`)

### 4.1 Endpoint dan Header Request
- **Wilayah Beijing**: `POST https://dashscope.aliyuncs.com/api/v1/services/aigc/video-generation/video-synthesis` (atau domain workspace khusus `https://{WorkspaceId}.cn-beijing.maas.aliyuncs.com/api/v1/services/aigc/video-generation/video-synthesis`)
- **Headers**: `Authorization: Bearer <DASHSCOPE_API_KEY>`, `Content-Type: application/json`, `X-DashScope-Async: enable`

### 4.2 Payload First/Last Frame I2V (`wan2.7-i2v`)
```json
{
  "model": "wan2.7-i2v",
  "input": {
    "prompt": "<compiled_prompt>",
    "first_image_url": "https://<oss-bucket>/frames/storyboard_p1.png",
    "last_image_url": "https://<oss-bucket>/frames/storyboard_p2.png"
  },
  "parameters": {
    "resolution": "1080P",
    "duration": 5,
    "watermark": false
  }
}
```

### 4.3 Payload Multi-Referensi R2V (`wan2.7-r2v`)
```json
{
  "model": "wan2.7-r2v",
  "input": {
    "prompt": "character1 holds the red flip-flop under warm 3200K studio softbox light, slow dolly in.",
    "reference_urls": [
      "https://<oss-bucket>/reference/char_01.jpg",
      "https://<oss-bucket>/reference/prod_slipper.jpg"
    ]
  },
  "parameters": {
    "resolution": "1080P",
    "aspect_ratio": "16:9",
    "duration": 10,
    "shot_type": "multi",
    "watermark": false
  }
}
```

---

## 5. Estimasi Biaya dan Jebakan

- **Titik penagihan**: ditagih per detik × resolusi, ditulis ke `cost_estimate: { "unit": "seconds", "amount": <duration>, "currency": "CNY", "approx_display": "DashScope ditagih per detik (<sub_model> · <resolution> · <duration>s)" }`.
- **Jebakan umum**:
  1. R2V sudah memasukkan `reference_urls` tapi prompt lupa menulis `character1` → gambar referensi tidak berlaku;
  2. Lupa menambahkan `X-DashScope-Async: enable` → antarmuka langsung menolak panggilan sinkron;
  3. Memasukkan path lokal, bukan URL publik/OSS → unduhan gagal (beri petunjuk perintah unggah OSS di `upload_steps[]`).
