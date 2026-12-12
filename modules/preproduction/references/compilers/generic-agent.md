---
id: "generic-agent"
name: "Agent Eksekusi Umum (WorkBuddy / OpenClaw, dll.)"
provider: "generic-agent"
models:
  - "workbuddy-generic"
  - "generic-video-agent"
adapter_status: "measured"
default_channel: "agent_handoff"
supported_channels:
  - "agent_handoff"
  - "studio_runbook"
prompt_style: "Motion-first / terstruktur umum"
capabilities:
  min_duration: 3
  max_duration: 30
  durations: []
  resolutions: ["720p", "1080p", "2K", "4k"]
  aspect_ratios: ["16:9", "9:16", "1:1", "4:3", "3:4", "21:9"]
  max_image_refs: 5
  max_video_refs: 2
  max_audio_refs: 1
  supports_first_frame: true
  supports_last_frame: true
  supports_native_audio: true
  supports_multi_shot: false
  supports_camera_control: false
  supports_ref_weight: false
  supports_video_ref: false
  billing_unit: "runs"
  currency: "CNY"
best_for: "Diserahkan ke agent umum lokal seperti WorkBuddy untuk dieksekusi per scene secara batch, otomatis menyesuaikan dua jalur first frame / multi-referensi"
---

# Adaptasi Model: Agent Eksekusi Umum (WorkBuddy / OpenClaw, dll.)

> **ID Model**: `workbuddy-generic` / `generic-video-agent`｜**Channel Default**: `agent_handoff` (`references/channels/agent-handoff.md`)
> **Status Pengujian**: ✅ Lolos uji nyata pada 2026-09-30 (film penuh `guangdong-slipper` S1–S6, beberapa putaran run nyata dan iterasi optimasi channel)

---

## 1. Skenario Penggunaan dan Prinsip Desain Inti

Adapter ini dipakai saat pengguna ingin **menyalin-tempel hasil kompilasi dengan satu klik ke agent eksekusi umum yang punya akses file lokal, seperti WorkBuddy / OpenClaw / Claude Code**.

Empat pengalaman inti dari run film nyata `guangdong-slipper`:
1. **Setiap shot dibuat terpisah, dilarang keras menggabungkan sendiri**: di kepala lembar tugas wajib dinyatakan "buat satu per satu secara terpisah, jangan digabung, jangan diedit, jangan color grading".
2. **Tandai prioritas channel tiap shot secara eksplisit (`shot_intent`)**:
   - `first_frame_lock` (**fidelitas first frame**): beri tahu agent eksekusi untuk memprioritaskan jalur I2V penguncian first frame, memastikan komposisi awal terkunci 100%;
   - `subject_fidelity` (**reproduksi produk/karakter**): beri tahu agent eksekusi untuk memprioritaskan jalur multi-gambar-referensi, menjaga konsistensi penampilan produk atau tokoh.
3. **Weight terdegradasi menjadi urutan**: kebanyakan antarmuka agent umum tidak mengekspos parameter weight numerik → gunakan `ordered_assets[]` yang diurutkan berdasarkan prioritas 1 → 2 → 3, dan nyatakan "gambar ke-1 berpengaruh paling kuat; jika backend mendukung weight, aculah nilai saran dalam kurung, jika tidak, masukkan sesuai urutan".
4. **Saat first frame sudah terkunci, wajib beralih ke prompt "motion-first"**: hindari menulis ulang penampilan yang membuat model backend menggambar ulang hingga menyimpang.

---

## 2. Template Prompt Dua Mode

### 2.1 Mode Motion-First (`prompt_mode: "motion_first"`, default penguncian first frame)
Digunakan saat `first_frame_ref` ada dan `shot_intent == "first_frame_lock"`:
```xml
<Camera>Exact camera movement, constant speed, starting exactly from the first-frame composition.</Camera>
<Rhythm>Continuous pacing and hold timing; no unwanted acceleration or abrupt cuts.</Rhythm>
<Subject>Change nothing in the scene: keep the exact subject, props, and framing from the first frame; describe only the subtle intended physical motion.</Subject>
```

### 2.2 Mode Visual Penuh (`prompt_mode: "full_visual"`, reproduksi subjek/tanpa first frame terkunci)
Gunakan label XML enam bagian yang jelas (`<Subject>` / `<Action>` / `<Scene>` / `<Camera>` / `<Lighting>` / `<Style>`), memastikan berbagai model backend (Seedance / Kling / Hailuo / Wan) semuanya bisa mem-parse dengan stabil.

---

## 3. Pengemasan per Scene dan Aturan Path

1. **Kemasan per scene (`batch_groups[]`)**: secara default dikelompokkan berdasarkan `scene_id` (tiap paket paling baik 3–5 shot; jika satu scene melebihi 6 shot, otomatis dipecah menjadi `s<id>-a` / `s<id>-b`), untuk menghindari terlalu banyak shot ditempel sekaligus yang membuat agent eksekusi melewatkan shot atau timeout.
2. **Path absolut lokal lengkap**: semua gambar first frame, gambar referensi, dan direktori output di-resolve oleh `export_handoff.py` / `export_html.py` menjadi path absolut lokal Windows yang benar-benar ada (misalnya `D:\...\frames\storyboard_p4.png`, `D:\...\renders\s2\`).
3. **Kontrak penamaan yang ketat**: tiap shot secara eksplisit menentukan `shot_p<panel_id>.mp4` (atau `shot_<shot_id>.mp4`), dan agent eksekusi diminta mengembalikan "nama file aktual + status generasi (berhasil/gagal)" setelah selesai.
4. **Petunjuk batas resolusi**: jika channel hulu WorkBuddy mendukung 2K / 1080p, cantumkan resolusi di persyaratan umum sesuai kebutuhan proyek; pada tahap komposit pascaproduksi, transcode diselaraskan secara seragam.

---

## 4. Pagar Pembatas Audio dan Subtitle

- `audio_gen.route == "external"` atau `"none"`: di lembar tugas tuliskan secara eksplisit "jangan buat audio (boleh output bisu), audio dibuat terpisah di pascaproduksi".
- `audio_gen.route == "native"`: di lembar tugas tuliskan secara eksplisit "aktifkan sinkronisasi audio-visual native, buat persis sesuai persyaratan soundscape di prompt".
- Subtitle tidak pernah masuk ke gambar video: wajib tuliskan "tanpa watermark, jangan ada teks apa pun di gambar".
