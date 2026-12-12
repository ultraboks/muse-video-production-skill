---
id: "minimax-hailuo"
name: "MiniMax Hailuo (Hailuo 2.3 / H3 / S2V-01)"
provider: "minimax"
models:
  - "MiniMax-Hailuo-2.3"
  - "MiniMax-Hailuo-2.3-Fast"
  - "MiniMax-Hailuo-02"
  - "S2V-01"
  - "MiniMax-H3"
adapter_status: "doc-inferred"
default_channel: "api_bundle"
supported_channels:
  - "api_bundle"
  - "studio_runbook"
  - "agent_handoff"
prompt_style: "15 perintah gerakan kamera kurung siku MiniMax ([Push in], dll.)"
capabilities:
  min_duration: 6
  max_duration: 10
  durations: [6, 10]
  resolutions: ["768P", "1080P"]
  aspect_ratios: ["16:9", "9:16", "1:1", "4:3", "3:4"]
  max_image_refs: 2
  max_video_refs: 0
  max_audio_refs: 0
  supports_first_frame: true
  supports_last_frame: true
  supports_native_audio: false
  supports_multi_shot: false
  supports_camera_control: true
  supports_ref_weight: false
  supports_video_ref: false
  billing_unit: "runs"
  currency: "CNY"
best_for: "Ketegangan aksi yang kuat, kontrol gerakan kamera presisi dengan sintaks kurung siku, transisi first/last frame, dan konsistensi subjek manusia (S2V-01)"
---

# Adaptasi Model: MiniMax Hailuo (Hailuo 2.3 / H3 / S2V-01)

> **Keluarga Model**: `MiniMax-Hailuo-2.3` (I2V/T2V andalan)｜`MiniMax-Hailuo-2.3-Fast` (iterasi cepat)｜`MiniMax-Hailuo-02` (first/last frame)｜`S2V-01` (konsistensi subjek)｜`MiniMax-H3` (multimodal terpadu generasi baru `content[]`)
> **Endpoint API**: `POST https://api.minimax.io/v1/video_generation` (di Tiongkok bisa memakai domain platform terbuka yang bersesuaian)｜polling `GET /v1/query/video_generation?task_id=<id>`
> **Status Pengujian**: 📄 Terverifikasi dokumen · belum teruji (disusun berdasarkan dokumentasi resmi pada 2026-12-08; naik ke ✅ Teruji setelah trial shot pertama)

---

## 1. Batasan Keras dan Peringatan Keterkaitan Audio (Kritis!)

| Dimensi | Batasan Keras | Penanganan Validasi |
|---|---|---|
| **Durasi×resolusi terikat kuat** | **`1080P` hanya mendukung `6` detik**; **`768P` mendukung `6` detik atau `10` detik** (24 FPS) | Jika terkompilasi `1080P` + `10s`, `validate_compilation.py` langsung **FAIL** dan mencegat, menyarankan turun ke `768P` atau beralih ke `6s` |
| **Batas prompt** | ≤ 2.000 karakter | Ekspresi ringkas, hindari pembuka yang bertele-tele |
| **Spesifikasi gambar referensi** | JPG / JPEG / PNG / WebP, ≤ 20MB, sisi pendek > 300px, rasio lebar-tinggi 2:5–5:2 | Rasio gambar output secara default mengikuti `first_frame_image` |
| **Audio native** | ❌ Antarmuka andalan Hailuo 2.3 / 02 / S2V tidak punya audio sinkron native | Jika `audio_gen.route == "native"` → wajib memicu peringatan konflik `DEGRADED`, menyarankan beralih ke `external` (lihat `references/audio-gen-routing.md`) |

---

## 2. Ciri Inti: Tabel Pemetaan 15 Perintah Gerakan Kamera Kurung Siku Resmi

MiniMax Hailuo mem-parse secara native **15 perintah kamera kurung siku** yang tertanam di string `prompt`. Saat kompilasi, istilah gerakan kamera DP wajib diubah menjadi perintah kurung siku resmi (bukan bahasa alami yang bertele-tele):

| Istilah DP | Perintah Kurung Siku MiniMax | Makna |
|---|---|---|
| Push (push-in) | `[Push in]` | Posisi kamera fisik bergerak maju |
| Pull (pull-out) | `[Pull out]` | Posisi kamera fisik bergerak mundur |
| Push-in cepat / zoom-in | `[Zoom in]` | Lensa mendekat secara optik |
| Zoom-out | `[Zoom out]` | Lensa menjauh secara optik |
| Pan kiri / pan kanan | `[Pan left]` / `[Pan right]` | Kamera diam, pan horizontal |
| Truck kiri / truck kanan | `[Truck left]` / `[Truck right]` | Posisi kamera bergerak horizontal secara keseluruhan |
| Naik / turun | `[Pedestal up]` / `[Pedestal down]` | Kamera naik/turun vertikal |
| Tilt up / tilt down | `[Tilt up]` / `[Tilt down]` | Lensa menengadah/menunduk vertikal |
| Tracking | `[Tracking shot]` | Mengikuti subjek secara dinamis |
| Guncangan handheld | `[Shake]` | Getaran mikro dokumenter handheld |
| Kamera tetap | `[Static shot]` | Tripod terkunci diam |

### Aturan Sintaks Kombinasi
- **Eksekusi bersamaan**: gabungkan ke dalam satu kelompok kurung siku yang sama, **maksimal 3 perintah** (hindari rel fisik yang bertabrakan), misalnya `[Pan left, Pedestal up]`;
- **Sambungan berurutan**: pecah menjadi beberapa kelompok kurung siku yang disisipkan di antara kalimat aksi, misalnya `... [Push in] She turns slowly toward the light [Static shot]`;
- **Struktur yang direkomendasikan**: `[Subject & Action] + [Setting & Lighting] + [Bracketed Camera Command]`, dan array perintah hasil parse bisa sekaligus dicatat ke `shots[].camera_control: {"brackets": ["Push in", "Tilt down"]}` untuk audit.

---

## 3. Routing Sub-Model dan Payload Multimodal (`api_bundle`)

| Kebutuhan Shot | `sub_model` | Field Multimodal |
|---|---|---|
| Image-to-video first frame tunggal (`first_frame_lock`) | `MiniMax-Hailuo-2.3` (untuk draft pakai `MiniMax-Hailuo-2.3-Fast`) | `first_frame_image` (URL publik) |
| Interpolasi terarah first frame + last frame | `MiniMax-Hailuo-02` (atau H3 `content[]`) | `first_frame_image` + `last_frame_image` |
| Konsistensi wajah tokoh lintas shot (`subject_fidelity`) | `S2V-01` | `subject_reference: [{"type": "character", "image": ["<URL>"]}]` |

### 3.1 Contoh I2V (`MiniMax-Hailuo-2.3`)
```json
{
  "model": "MiniMax-Hailuo-2.3",
  "prompt": "A close-up of a craftsman examining a translucent red flip-flop strap under warm 3200K tungsten light, subtle reflections gliding across the surface. [Push in, Tilt down]",
  "first_frame_image": "https://example.com/frames/storyboard_p1.png",
  "duration": 6,
  "resolution": "1080P"
}
```

### 3.2 Contoh Konsistensi Subjek (`S2V-01`)
```json
{
  "model": "S2V-01",
  "prompt": "The character pushes open the wooden door and freezes in surprise, warm dusk light spilling across the room. [Push in]",
  "subject_reference": [
    {
      "type": "character",
      "image": [
        "https://example.com/reference/char_01.jpg"
      ]
    }
  ]
}
```

---

## 4. Estimasi Biaya dan Hal yang Perlu Diperhatikan

- **Titik penagihan**: ditulis ke `cost_estimate: { "unit": "runs", "amount": 1, "currency": "CNY", "approx_display": "Ditagih per run (<sub_model> · <resolution> · <duration>s)" }`.
- **Hal yang perlu diperhatikan**:
  1. Jika durasi asli storyboard 4s atau 5s, saat dikompilasi ke Hailuo otomatis disejajarkan naik ke `6s` (dan di `_quality.warnings` catat "durasi disesuaikan dari 4s menjadi 6s, crop di pascaproduksi");
  2. Mode first frame tidak mendukung gambar referensi multi-weight tambahan (batas slot = first frame + last frame total 2 gambar), gambar referensi selebihnya masuk ke `slot_allocation.overflow`;
  3. Hanya menerima URL publik; di `upload_steps[]` beri petunjuk untuk mengunggah dulu ke image host/OSS dan memperbarui `remote_refs.public_url`.
