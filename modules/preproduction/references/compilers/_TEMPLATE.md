---
id: "<compiler-id>"
name: "<nama tampilan keluarga model>"
provider: "<provider-slug>"
models:
  - "<model-id-1>"
  - "<model-id-2>"
adapter_status: "doc-inferred" # measured | doc-inferred
default_channel: "api_bundle"  # api_bundle | studio_runbook | agent_handoff
supported_channels:
  - "api_bundle"
  - "studio_runbook"
  - "agent_handoff"
prompt_style: "<label dialek, misalnya: enam bagian / ala sutradara / gerakan kamera kurung siku>"
capabilities:
  min_duration: 4
  max_duration: 10
  durations: []                # jika hanya menerima durasi diskret (misalnya [4, 6, 8]), isi item ini; untuk rentang detik bulat kontinu, kosongkan
  resolutions: ["720p", "1080p"]
  aspect_ratios: ["16:9", "9:16", "1:1"]
  max_image_refs: 3
  max_video_refs: 0
  max_audio_refs: 0
  supports_first_frame: true
  supports_last_frame: false
  supports_native_audio: false
  supports_multi_shot: false
  supports_camera_control: false
  supports_ref_weight: false
  supports_video_ref: false
  billing_unit: "seconds"      # tokens | seconds | credits | runs
  currency: "USD"              # CNY | USD | CREDITS
best_for: "<skenario penggunaan dalam satu kalimat>"
---

# Adaptasi Model: <nama model>

> **ID Model**: `<model-id-1>`｜**Channel Default**: `api_bundle`｜**Status Pengujian**: 📄 Terverifikasi dokumen · belum teruji (naik ke ✅ Teruji setelah trial shot pertama lolos)
> **Dokumentasi Resmi**: `<official-docs-url>`

---

## 1. Batas Kemampuan dan Batasan Keras

| Dimensi | Batasan | Catatan |
|---|---|---|
| Durasi | `min_duration`–`max_duration`s | Tingkat diskret atau detik kontinu |
| Resolusi | `resolutions` | Perhatikan sensitivitas huruf besar/kecil dan aturan pengikatan resolusi×durasi |
| Rasio gambar | `aspect_ratios` | Solusi penurunan (fallback) saat rasio tidak didukung (misalnya 16:9 + crop pascaproduksi) |
| Batas aset referensi | Gambar ≤N / Video ≤N / Audio ≤N | Kelebihan masuk ke `slot_allocation.overflow` |
| Audio native | Didukung / tidak didukung | Jika tidak didukung dan `audio_gen.route == "native"`, peringatan DEGRADED wajib dipicu |

---

## 2. Dialek Kompilasi Prompt

### 2.1 Mode Visual Penuh (`prompt_mode: "full_visual"`)
- Digunakan saat tidak ada first frame terkunci. Jelaskan struktur paragraf, urutan, dan batas jumlah kata dari Project State IR ke prompt model ini.
- Pertahankan kata jangkar emosi Narrative Anchor; subtitle **jangan pernah masuk** ke prompt video.

### 2.2 Mode Motion-First (`prompt_mode: "motion_first"`)
- Digunakan saat `shot_intent == "first_frame_lock"` dan `first_frame_ref` sudah terkunci.
- Fokus pada lintasan gerakan kamera, kecepatan/ritme, perubahan fisik subjek, dan pernyataan penguncian gambar; hindari mengulang deskripsi penampilan yang sudah ada di first frame.

---

## 3. Aturan Pemetaan Gerakan Kamera

- Jelaskan apakah model ini memakai gerakan kamera bahasa alami, perintah kurung siku, atau JSON `camera_control` terstruktur.
- Jika langsung memakai ulang tabel terjemahan kamera umum di `references/model-compiler.md`, cukup catat item perbedaan yang menimpa (override).

---

## 4. Referensi Multimodal dan Routing Sub-Model

| Slot Muse Video | Field/Slot Model Ini | Keterangan |
|---|---|---|
| `first_frame_ref` | `<field>` | Jangkar komposisi first frame |
| `last_frame_ref` | `<field>` | Last frame (jika ada) |
| `image_refs[]` | `<field>` | Diurutkan berdasarkan prioritas; jelaskan apakah mendukung weight atau perlu penyebutan posisi kembali di prompt |
| `video_ref` / `audio_ref` | `<field>` | Jika didukung |

---

## 5. Template Channel Eksekusi (`execution`)

### 5.1 Channel API / CLI (`api_bundle`)
- Cara autentikasi, endpoint, langkah prasyarat unggah aset (dengan aturan path lokal), dan template request generasi.

### 5.2 Channel Non-API (`studio_runbook` / `agent_handoff`, jika berlaku)
- Jelaskan bagaimana konsep dan parameter khas model ini dipetakan di studio web atau agent umum.

---

## 6. Rumus Estimasi Biaya dan Jebakan yang Diketahui

- Berikan aturan perhitungan `cost_estimate` (`unit` / `currency` / `approx_display`).
- Daftarkan jebakan API / platform yang diketahui dan hal-hal yang perlu diperhatikan soal path Windows.
