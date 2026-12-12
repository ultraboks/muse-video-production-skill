# Integrasi Alat Downstream — Downstream Integration

> **Posisi**: Jalur alat downstream setelah Muse Video menghasilkan Creative Package. Mencantumkan opsi integrasi yang tersedia beserta panduan pemilihannya.
> **Disiplin pembaruan**: Saat menambah alat downstream baru, perbarui file ini dan jaga daftar alat tetap konsisten dengan konfigurasi sebenarnya.

---

## Penggabungan dan Rendering

| Alat | Jenis | Skenario yang cocok | Prasyarat |
|------|------|---------|---------|
| **HyperFrames** | Penggabungan video HTML | Animasi adegan, subtitle, transisi, musik latar, render MP4 | `npx hyperframes` sudah terpasang |
| **FFmpeg** | Penggabungan baris perintah | Penyambungan sederhana, pembakaran subtitle, pascaproduksi manual | Binary `ffmpeg` (hampir selalu tersedia) |
| Produksi manual | — | Memakai HTML/Excel hasil ekspor sebagai referensi pengambilan gambar | Tidak ada |

## Generasi Video AI

> Matriks kemampuan lengkap compiler yang sudah teradaptasi dan carrier penyerahan ortogonal lihat `references/compilers/INDEX.md` (dipelihara otomatis oleh `scripts/build_index.py`).

| Alat / Keluarga model | Carrier penyerahan | Skenario yang cocok | Prasyarat |
|---|---|---|---|
| **Volcengine Ark Seedance 2.0 / 2.5** | `api_bundle` (`arkcli` / Ark SDK) | Konsistensi karakter/produk yang kuat, hasil akhir presisi 4K 10-bit, bidikan panjang multi-babak 4–30 dtk, sinkronisasi audio-visual bawaan | `npm i -g @volcengine/ark-cli` + API key |
| **Sand.ai MAGI-2** | `api_bundle` (REST asli + endpoint kompatibel Ark) | Bidikan panjang sinematik 1080p 4–30 dtk, kontrol dialog/suasana suara bawaan, maks. 10 gambar + 5 video referensi | `SAND_API_KEY` (`platform.sand.ai`) |
| **Kling (2.5 / 3.0 Omni / 4.0)** | `api_bundle` / `studio_runbook` | `camera_control` parametrik 3D yang presisi, referensi Omni multi-elemen, film komersial 4K HDR | API key Kling atau akun versi web |
| **Alibaba Tongyi Wanxiang Wan (2.6 / 2.7+)** | `api_bundle` (REST asinkron DashScope) | Pemahaman semantik Mandarin, pengalihan otomatis I2V frame awal-akhir dan R2V `characterN`, Multi-Shot bawaan | API key DashScope + URL publik OSS |
| **MiniMax Hailuo (2.3 / H3 / S2V-01)** | `api_bundle` / `studio_runbook` | Kontrol presisi gerakan kamera kurung siku resmi 15 jenis, performa dinamis yang kuat, konsistensi subjek manusia (S2V-01) | API key MiniMax atau akun versi web |
| **Google Flow / Veo 3.1** | `studio_runbook` (kartu operasi Flow Web) / `api_bundle` (SDK `google-genai`) | Ingredients sisi browser (≤3) + Frames + penyempurnaan SceneBuilder, atau batch Veo 3.1 API | Akun Google AI / Flow atau API key Gemini/Vertex |
| **Agent Eksekusi Umum (WorkBuddy, dll.)** | `agent_handoff` (lembar tugas per adegan sekali salin) | Agent desktop dengan izin hard disk lokal menjalankan batch otomatis per adegan, membawa path absolut materi lokal dan penamaan penyimpanan | WorkBuddy / OpenClaw, dll. sudah terkonfigurasi |
| **ComfyUI** | Alur kerja lokal/cloud | Kontrol node presisi lokal untuk model video open source (Wan / Hunyuan) | GPU ≥6GB atau Comfy Cloud |

> **Panduan khusus Volcengine Ark**: `references/volcano-engine-integration.md`; **ketentuan kompilasi dan carrier umum**: `references/model-compiler.md`.

## Generasi Gambar AI

| Alat | Jenis | Skenario yang cocok | Prasyarat |
|------|------|---------|---------|
| **ComfyUI** | Lokal/cloud | Gambar storyboard, moodboard, gambar konsep karakter | GPU ≥6GB |
| **FAL.ai / image_gen** | API cloud | Generasi gambar cepat (FLUX, dll.) | API key |
| **Seedream Volcengine** | CLI cloud | Gambar karakter/adegan berkualitas tinggi | `arkcli` + API key |

> **Routing model generasi gambar**: Pemilihan model / injeksi gambar referensi / parameter adaptasi, lihat `references/image-gen-routing.md`.

## Audio

| Alat | Jenis | Skenario yang cocok | Prasyarat |
|------|------|---------|---------|
| **HyperFrames Media** | Lokal | Kokoro TTS (54 suara) + subtitle Whisper | HyperFrames sudah terpasang |
| **Suno AI** | API cloud | Generasi musik AI | Akun Suno |
| **HeartMuLa** | Lokal | Generasi musik open source | GPU ≥8GB |
| Materi bebas royalti | Gratis | archive.org / Free Music Assembly | Tidak ada |
| **MiniMax Music 3.0** | API cloud / open source | Generasi musik (**adaptasi batch pertama**·📄 dokumentasi terverifikasi; ⚠️ API sejak 2026-08-20 tidak dibuka untuk pengguna baru — alternatif: MiniMax Audio / deploy sendiri model open source) | Verifikasi akun / ModelScope·HF |
| **Doubao Voice Volcengine Ark** (perencanaan pengisi suara) | API cloud | Generasi audio / TTS (`seed-audio-1.0`·📄 dokumentasi terverifikasi; tahap khusus belum dibuka) | X-Api-Key (konsol versi baru) |

> **Routing audio**: Pemilihan rute (R1 bawaan / R2 eksternal / R4 campuran / R3 tanpa) dan adaptasi model, lihat `references/audio-gen-routing.md` (batch F3); disiplin penyelarasan: potong / loop mengikuti durasi video sebenarnya, **tidak menjanjikan sinkronisasi tingkat frame**.

## Desain Sampul

| Alat | Jenis | Skenario yang cocok | Prasyarat |
|------|------|---------|---------|
| **cover-design-guide** | Templat HTML | Sampul WeChat Channels 3:4 + Xiaohongshu 4:3 | Lihat `references/cover-design-guide.md` |

> **Waktu pemicu**: Setelah konfirmasi storyboard Phase 7 (langkah 7 ekspor deliverable). Semua data sampul (judul/tag/palet warna/gambar) sudah siap saat konfirmasi Phase 7, tidak perlu menunggu kompilasi Phase 7.5. Sampul adalah rendering HTML lokal, tanpa biaya.

---

## Panduan Pemilihan

1. **Punya storyboard presisi + perlu batch terprogram** → pilih `api_bundle`: karakter kuat/4K pilih **Seedance 2.5**; sinematik suara asli 4–30 dtk pilih **MAGI-2**; gerakan kamera parametrik 3D pilih **Kling**; multi-bidikan Mandarin/hemat biaya pilih **Alibaba Wan**; gerakan kamera kurung siku presisi pilih **MiniMax Hailuo**
2. **Lebih suka penyetelan timeline visual di browser** → pilih `studio_runbook`: **Google Flow** (kartu operasi Ingredients + Frames + SceneBuilder) atau versi web Kling/Jimeng
3. **Serahkan batch ke Agent desktop umum seperti WorkBuddy** → pilih `agent_handoff`: lembar tugas per adegan sekali salin yang memuat path absolut lokal
4. **Prioritas lokal / tanpa biaya** → ComfyUI (butuh GPU) atau HyperFrames + materi bebas royalti + TTS lokal
