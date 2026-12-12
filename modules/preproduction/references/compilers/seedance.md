---
id: "seedance"
name: "Seedance 2.0 / 2.5 (Volcengine Ark)"
provider: "volcengine"
models:
  - "doubao-seedance-2-0-260128"
  - "doubao-seedance-2.5"
  - "doubao-seedance-1-5-pro-251215"
adapter_status: "measured"
default_channel: "api_bundle"
supported_channels:
  - "api_bundle"
  - "agent_handoff"
  - "studio_runbook"
prompt_style: "Enam bagian / narasi multi-babak"
capabilities:
  min_duration: 4
  max_duration: 30
  durations: []
  resolutions: ["480p", "720p", "1080p", "4k"]
  aspect_ratios: ["16:9", "9:16", "1:1", "4:3", "3:4", "21:9", "adaptive"]
  max_image_refs: 30
  max_video_refs: 10
  max_audio_refs: 10
  supports_first_frame: true
  supports_last_frame: true
  supports_native_audio: true
  supports_multi_shot: true
  supports_camera_control: false
  supports_ref_weight: true
  supports_video_ref: true
  billing_unit: "tokens"
  currency: "CNY"
best_for: "Konsistensi karakter/produk yang kuat, sinkronisasi audio-visual native, output akhir 4K, dan narasi multi-babak dalam shot panjang"
---

# Adaptasi Model: Seedance 2.0 / 2.5 (Volcengine Ark)

> **ID Model**: `doubao-seedance-2-0-260128` (✅ lolos uji nyata 2026-06-23, 10s 4K tiga babak)｜`doubao-seedance-2.5` (📄 terverifikasi dokumen · belum teruji)
> **Dokumentasi**: https://www.volcengine.com/docs/82379/2291680 ｜ detail integrasi platform lihat `references/volcano-engine-integration.md`
> **Channel Default**: `api_bundle` (`arkcli` / Ark Python SDK); bisa juga dipadukan dengan `agent_handoff` (WorkBuddy) atau `studio_runbook` Jimeng Web.

---

## 1. Tingkatan Kemampuan per Versi (2.0 vs 2.5)

| Kemampuan | Seedance 2.0 (`doubao-seedance-2-0-260128`) | Seedance 2.5 (`doubao-seedance-2.5`) |
|---|---|---|
| **Status pengujian** | ✅ Lolos uji nyata | 📄 Terverifikasi dokumen · belum teruji |
| **Durasi** | 4–12s (teruji 4–10s, batas bawah keras 4s) | **4–30s** (mendukung narasi panjang satu shot atau multi-shot N:1 jadi satu) |
| **Resolusi** | `480p` / `720p` / `1080p` / `4k` (teruji `4k` valid, menolak `2160p`/`3840x2160`/`1440p`) | `480p` / `720p` / `1080p` / `4k` (4K mendukung kedalaman warna 10-bit) |
| **Mode draft** | 1.5 Pro mendukung `--draft` | **4K `draft_mode: true`** (jalankan dulu 480p untuk meninjau storyboard dengan cepat, lalu naik ke render akhir 4K) |
| **Rasio** | `16:9` / `9:16` / `1:1` / `4:3` / `3:4` (⚠️ menolak `2.39:1`, perlu 16:9 lalu crop pascaproduksi) | Menambah `21:9` dan `adaptive` adaptif |
| **Batas referensi multimodal** | Tiap shot maksimal **5 gambar** `image_ref` (algoritma alokasi 5 slot) + `first_frame` / `last_frame` / `video_ref` / `audio_ref` | Total aset referensi hingga **50** (gambar ≤30 / video ≤10 / audio ≤10), menembus batas 5 slot |
| **Batas prompt** | Direkomendasikan bahasa Inggris ringkas enam bagian | Mendukung hingga 20.000 karakter, mendukung narasi multi-babak/multi-shot per rentang waktu |
| **Sinkronisasi audio-visual native** | ✅ `--generate-audio` | ✅ `generate_audio: true` (dialog / efek suara / musik latar sinkron) |

> **Pengingat batasan versi**: saat `target_model == "doubao-seedance-2-0-260128"`, tetap lakukan validasi ketat berdasarkan **batas 5 slot** dan **4–12s**; setelah beralih ke `doubao-seedance-2.5`, longgarkan hingga 30s dan slot yang diperluas.

---

## 2. Template Kompilasi Prompt

### 2.1 Mode Visual Penuh (enam bagian, tanpa first frame terkunci atau interpretasi gaya yang kuat)
Struktur yang direkomendasikan Seedance: **Subject → Action → Scene → Camera → Lighting → Style**

```xml
<Subject>Deskripsi subjek inti (termasuk jangkar emosi Narrative Anchor)</Subject>
<Action>Aksi subjek dan detailnya</Action>
<Scene>Scene dan lingkungan</Scene>
<Camera>Gerakan kamera dan ukuran shot</Camera>
<Lighting>Kondisi cahaya (visual_cause diprioritaskan)</Lighting>
<Style>Gaya artistik</Style>
```

| Bagian | Field Sumber | Aturan Kompilasi |
|---|---|---|
| Subject | Subjek `script.scenes[].action` + `visual_dev.characters[].traits` | Ekstrak ciri penampilan karakter; saat ada foto referensi asli, hanya tulis perbedaan kostum/keadaan, jangan ulangi wajah; kata jangkar emosi wajib dipertahankan di akhir bagian ini |
| Action | Bagian aksi `script.scenes[].action` | Pertahankan kata kerja aksi dan kata keterangan waktu, jaga ketegangan naratif |
| Scene | `script.scenes[].location` + `visual_dev.scene_composition` | Foreground, midground, background ruang + properti kunci + waktu |
| Camera | `script.scenes[].camera` + `cinematography` | Diterjemahkan ke bahasa Inggris lewat tabel terjemahan kamera umum `references/model-compiler.md` (untuk shot tetap tambahkan `--camera-fixed`) |
| Lighting | `script.scenes[].camera.lighting` + `visual_dev.palette[].visual_cause` | `visual_cause` diprioritaskan (arah cahaya/suhu warna/intensitas) |
| Style | `visual_dev.style_direction` + `visual_dev.mood` | Ringkasan gaya visual 1–2 kalimat |

### 2.2 Mode Motion-First (`prompt_mode: "motion_first"`, I2V penguncian first frame)
Saat `shot_intent == "first_frame_lock"` dan `first_frame_ref` ada, jangan ulangi deskripsi penampilan yang sudah ada di first frame; padatkan menjadi perintah gerakan terstruktur tiga bagian:
```xml
<Camera>Exact lens movement, constant speed, starting from the first-frame composition.</Camera>
<Rhythm>Pacing, hold duration, emotional cadence; no unwanted acceleration.</Rhythm>
<Subject>Preserve the first-frame subject and environment unchanged; specify only the intended physical motion.</Subject>
```

### 2.3 Mode Multi-Shot Jadi Satu Seedance 2.5 (`shot_intent: "multi_shot"`)
Saat beberapa panel pendek dikemas menjadi satu request 10–30s (`panel_ids: [1, 2, 3]`), gunakan penulisan timestamp per babak:
```text
[0-4s] Shot 1: ...
[4-9s] Shot 2: Cut to ...
[9-15s] Shot 3: ...
```
Saran default: proyek penyempurnaan komersial prioritaskan **kompilasi per shot 1:1** (memudahkan retry shot tunggal); adegan aksi berkesinambungan yang ritmenya ketat dan sensitif anggaran bisa memilih **pengemasan multi-shot N:1**.

---

## 3. Pemetaan Referensi Multimodal dan Alokasi Slot

### Pemetaan Label
| Label | Kegunaan | Sumber Muse Video |
|---|---|---|
| `first_frame_ref` | Jangkar komposisi gambar awal | `file_registry["first_frame_p<panel_id>"]` |
| `last_frame_ref` | Jangkar gambar akhir | First frame shot berikutnya atau `last_frame_p<panel_id>` |
| `image_ref_1..N` | Referensi karakter / produk / scene / gaya | `file_registry` tingkat atas (prioritaskan `asset.is_canonical: true`) |
| `video_ref` | Output video shot sebelumnya → pewarisan gaya lintas shot | Output shot sebelumnya di `shot_chain` |
| `audio_ref` | Audio menggerakkan bibir / ritme | Audio referensi Phase 5 |

### Algoritma Alokasi 5 Slot Seedance 2.0 (2.5 bisa memakai urutan prioritas yang sama dan melonggarkan jumlah slot)

| Strategi | Kondisi Pemicu | P0 | P1 | P2 | P3 | P4 |
|---|---|---|---|---|---|---|
| `character_driven` | `director_notes.has_characters = true` | Jangkar karakter (≤2, weight 0.8–1.0) | `first_frame_ref` | Mood scene (0.5–0.7) | Referensi gaya (0.4–0.5) | Properti/kostum (canonical prop, 0.5) |
| `product_driven` | `project.scene_type = product-demo` | Referensi produk (0.9) | `first_frame_ref` | Mood scene (0.6) | Gaya brand (0.4) | Close-up material (0.5) |
| `graphic_driven` | `project.scene_type = logo-animation` | `first_frame_ref` | Referensi gaya (0.4) | Referensi material (0.5) | Kosong | Kosong |

Gambar referensi yang melebihi batas seragam ditulis ke `slot_allocation.overflow`, untuk diganti manual oleh pengguna sesuai kebutuhan.

### Disiplin Inti Konsistensi Karakter (terverifikasi uji nyata 2026-06-23)
- **Dilarang** memakai Seedream untuk menggambar ulang gambar karakter dari foto pengguna sebagai pengganti foto asli untuk dijadikan `image_ref`.
- **Yang benar**: foto asli pengguna langsung dijadikan `image_ref` (`role: reference_image`, `weight: 0.9`); jika berganti kostum, di prompt tuliskan dengan jelas `The character does NOT wear the clothes from the reference image — instead, ...`.
- Gambar mood scene memakai shot kosong tanpa tokoh (`weight: 0.6`); gambar storyboard Phase 6 memakai jalur `first_frame`, tidak bertabrakan dengan foto asli karakter.

---

## 4. Template Perintah Eksekusi (`api_bundle`)

### 4.1 Seedance 2.0 — `arkcli` (path aman Windows)
> ⚠️ `--input @file-lokal` di Windows (v0.1.17–v1.0.1) punya bug parsing path `invalid port`, **dilarang digunakan**. Selalu pakai **Files API `file_id` + `--extra-body`** atau URL publik.

```bash
# Step 1: unggah gambar referensi lokal lewat Volcengine Files API untuk mendapatkan file_id (file_registry mempertahankan cadangan local_path, berlaku dalam beberapa jam)
# Step 2: perintah generasi (tulis ke execution.command_or_payload, sekaligus cerminkan ke legacy arkcli_command)
arkcli +gen \
  --model doubao-seedance-2-0-260128 \
  --duration {shot.duration} --resolution {shot.resolution} --ratio {project.aspect_ratio} \
  --generate-audio \
  --extra-body '{
    "input":[
      {"type":"input_image","image_url":"file-{character_file_id}","role":"reference_image","reference_image_weight":0.9},
      {"type":"input_image","image_url":"file-{scene_mood_file_id}","role":"reference_image","reference_image_weight":0.6}
    ]
  }' \
  --force --wait "{compiled_prompt}"
```
- `--force` wajib dibawa (field `--extra-body` mungkin tidak ada dalam validasi schema lokal arkcli).
- Jika `audio_gen.route` adalah `external` atau `none`, hilangkan `--generate-audio`.

### 4.2 Seedance 2.5 — Ark Python SDK (termasuk `draft_mode` dan parameter shot panjang)
```python
import os
from volcenginesdkarkruntime import Ark

client = Ark(
    base_url="https://ark.cn-beijing.volces.com/api/v3",
api_key=<redacted>
)

task = client.videos.create(
    model="doubao-seedance-2.5",
    prompt="{compiled_prompt}",
    duration={shot.duration},          # 4..30
    resolution="{shot.resolution}",    # 480p | 720p | 1080p | 4k
    aspect_ratio="{project.aspect_ratio}",
    generate_audio={true_or_false},
    draft_mode={true_for_preview},     # workflow 4K disarankan true dulu untuk pratinjau 480p, lalu false untuk render akhir
    reference_images=["{file_id_or_url_1}", "{file_id_or_url_2}"],
)
print("Submitted task_id:", task.id)
```

---

## 5. Konsistensi Lintas Shot (rantai `video_ref`) dan Referensi Biaya

### Rantai `video_ref`
Shot yang berdekatan dicatat di `shot_chain` sebagai `S01 → S02 (video_ref=S01)`, dengan syarat shot yang berdekatan dalam rantai **resolusinya konsisten** (2.0 dan 2.5 sama-sama mendukung; 1.5 Pro tidak mendukung).

### Estimasi Biaya (patokan uji nyata Seedance 2.0, 45 yuan/M tokens)

| resolution | Durasi Terpendek | tokens/4s | Biaya Referensi 5s (CNY) | Biaya Relatif | Penggunaan yang Disarankan |
|---|---|---|---|---|---|
| `4k` | 4s | ~785.700 | ~49 yuan | 4× | Output film akhir (2.5 dipadukan `draft_mode` untuk hemat biaya) |
| `1080p` | 4s | ~196.425 | ~12,26 yuan | 1× | Iterasi storyboard / output andalan |
| `720p` | 4s | ~98.000 | ~4,97 yuan | 0,5× | Prototipe cepat |
| `480p` | 4s | ~49.000 | ~2,31 yuan | 0,25× | Draft super cepat |

### Tabel Uji Nyata Resolusi 4K
- ✅ `4k` (output 3840×2160 HEVC)
- ❌ `2160p` / `3840x2160` / `1440p` (API langsung menolak)
