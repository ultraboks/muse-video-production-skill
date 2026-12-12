# Indeks Compiler Model — Compilers Index

> File ini dibuat otomatis oleh `scripts/build_index.py --write` dari YAML Frontmatter di `references/compilers/<id>.md`.
> **Dilarang mengedit manual** — untuk menambah adaptasi model baru, cukup salin `references/compilers/_TEMPLATE.md` lalu jalankan ulang `build_index.py --write`.

---

## 1. Matriks Dialek Model yang Sudah Diadaptasi

| ID | Keluarga Model | ID Model Representatif | Status | Channel Default | Dialek Prompt | Durasi | Batas Slot Gambar | Audio Native | Multi-Shot | Skenario Penggunaan | File Adaptasi |
|------|------|------|------|------|------|------|------|------|------|------|------|
| `generic-agent` | Agent Eksekusi Umum (WorkBuddy / OpenClaw, dll.) | `workbuddy-generic`, `generic-video-agent` | ✅ Teruji | `agent_handoff` | Motion-first / terstruktur umum | 3–30s | 5 | ✅ | — | Diserahkan ke agent umum lokal seperti WorkBuddy untuk dieksekusi per scene secara batch, otomatis menyesuaikan dua jalur first frame / multi-referensi | `references/compilers/generic-agent.md` |
| `google-flow-veo` | Google Flow (Omni 1.2 Flash / Veo 3.1) (dua jalur: kartu operasi studio + API) | `google-flow-omni1.2-flash`, `google-flow-veo3.1` (+3) | ✅ Teruji | `studio_runbook` | Narasi bahasa Inggris ala sutradara film Flow / Veo | 4s/6s/8s | 3 | ✅ | — | Kualitas cahaya sinematik, ingest batch di browser + penguncian first frame / fallback gambar referensi + penyempurnaan ala sutradara di SceneBuilder, atau batch run API Gemini/Vertex Veo 3.1 | `references/compilers/google-flow-veo.md` |
| `seedance` | Seedance 2.0 / 2.5 (Volcengine Ark) | `doubao-seedance-2-0-260128`, `doubao-seedance-2.5` (+1) | ✅ Teruji | `api_bundle` | Enam bagian / narasi multi-babak | 4–30s | 30 | ✅ | ✅ | Konsistensi karakter/produk yang kuat, sinkronisasi audio-visual native, output akhir 4K, dan narasi multi-babak dalam shot panjang | `references/compilers/seedance.md` |
| `alibaba-wan` | Alibaba Tongyi Wanxiang Wan (2.6 / 2.7+ · DashScope) | `wan2.7-i2v`, `wan2.7-r2v` (+3) | 📄 Terverifikasi dokumen | `api_bundle` | Sub-routing Wan I2V/R2V + label posisi characterN / Multi-Shot | 5–15s | 5 | ✅ | ✅ | Pemahaman semantik bahasa Mandarin, pemisahan fleksibel first/last frame I2V dan referensi karakter R2V, multi-shot native (Multi-Shot), dan API yang hemat biaya | `references/compilers/alibaba-wan.md` |
| `kling` | Kling (2.5 / 3.0 / Omni / 4.0) | `kling-v3-omni`, `kling-v3` (+2) | 📄 Terverifikasi dokumen | `api_bundle` | Narasi sinematik + `camera_control` terstruktur + batasan negatif | 5–30s | 10 | ✅ | ✅ | Gerakan kamera parametrik 3D yang presisi, referensi elemen multi-subjek (Omni), dinamika manusia berkualitas tinggi, dan film komersial 4K HDR | `references/compilers/kling.md` |
| `minimax-hailuo` | MiniMax Hailuo (Hailuo 2.3 / H3 / S2V-01) | `MiniMax-Hailuo-2.3`, `MiniMax-Hailuo-2.3-Fast` (+3) | 📄 Terverifikasi dokumen | `api_bundle` | 15 perintah gerakan kamera kurung siku MiniMax ([Push in], dll.) | 6s/10s | 2 | ❌ | — | Ketegangan aksi yang kuat, kontrol gerakan kamera presisi dengan sintaks kurung siku, transisi first/last frame, dan konsistensi subjek manusia (S2V-01) | `references/compilers/minimax-hailuo.md` |
| `sand-magi2` | Sand.ai MAGI-2 | `magi-2`, `sand-ai/magi-2/image-to-video` (+1) | 📄 Terverifikasi dokumen | `api_bundle` | Enam elemen ala sutradara MAGI-2 (termasuk petunjuk suara asli) | 4–30s | 10 | ✅ | ✅ | Shot panjang sinematik 4–30s, sinkronisasi dialog/soundscape native, mendukung akses dua API: native dan kompatibel Ark | `references/compilers/sand-magi2.md` |

---

## 2. Channel Pengiriman Ortogonal (Delivery Channels)

| ID Channel | Posisi | Cara Eksekusi yang Cocok | File Spesifikasi |
|------|------|------|------|
| `api_bundle` | Paket engineering CLI / REST / SDK | Batch run terprogram (API Seedance / MAGI-2 / Kling / Wan / MiniMax / Veo) | `references/channels/api-bundle.md` |
| `studio_runbook` | Kartu operasi studio kreasi Web | Studio klik-pilih di browser (Google Flow / Jimeng Web / Kling Web / Hailuo Web) | `references/channels/studio-runbook.md` |
| `agent_handoff` | Paket serah terima agent eksekusi umum | Agent dengan kemampuan baca/tulis disk lokal seperti WorkBuddy / OpenClaw / Claude Code | `references/channels/agent-handoff.md` |

---

## 3. Perintah Validasi dan Ekspor Deterministik

```bash
python scripts/validate_compilation.py --input <project-state.json>
python scripts/export_html.py --input <project-state.json> --compilation <exports/compilation-preview.html>
python scripts/export_handoff.py --input <project-state.json> --out-dir <exports/>
```

---

*Dibuat otomatis pada 2026-12-09 | build_index.py v0.2.0 | Total adapter compiler: 7*
