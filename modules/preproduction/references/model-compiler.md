# Model Compiler (Pusat Compiler Multi-Model · Multi-Kanal)

> **Peran**: Membaca output semua peran kreatif di Project State, lalu mengompilasinya menurut pipeline ortogonal tiga lapis "**IR semantik universal → adapter dialek model → emitter kanal pengiriman**" menjadi instruksi pemanggilan / kartu operasi / brief tugas Agent untuk model video atau tool eksekusi target.
> **Pernyataan batasan**: Compiler ini hanya menghasilkan **deliverable eksekusi yang bisa disalin sekali klik atau disimpan ke disk** (perintah CLI, JSON API, Python SDK, kartu operasi workbench Web, brief tugas Agent universal), **tidak mengeksekusi request jaringan, tidak mengubah data hulu, tidak men-generate video/audio atas nama pengguna**.
> **Posisi konstitusi**: `references/model-compiler.md` — pusat tipis; aturan model spesifik dimuat sesuai kebutuhan dari `references/compilers/<id>.md` (ikhtisar kemampuan lihat `references/compilers/INDEX.md`); format kanal dimuat sesuai kebutuhan dari `references/channels/<channel>.md`.
> **Terakhir diperbarui**: 2026-12-08 | v0.37.0

---

## Pernyataan Batasan

1. **Konsumen read-only**: Compiler membaca field hulu Project State (`script` / `cinematography` / `visual_dev` / `sound` / `storyboard` / `subtitles` / `audio_gen` / `file_registry`), dan sama sekali tidak mengubah output hulu apa pun.
2. **Tidak mengeksekusi request jaringan**: tidak otomatis memanggil API, tidak mengunggah file atas nama pengguna. Resolusi registry dua jalur: utamakan membaca `file_registry` tingkat atas (sumber otoritatif), fallback ke `model_compilation.file_registry` (kompatibilitas path lama).
3. **Tidak menggantikan penilaian kreatif**: hanya melakukan konversi format, penerjemahan dialek, dan peringatan batasan, tidak sembarangan menulis ulang alur Writer atau pilihan gerakan kamera DP.
4. **Penanda kualitas tidak memblokir (kecuali `INSUFFICIENT`)**: `GOOD` / `DEGRADED` menghasilkan output normal disertai peringatan; `INSUFFICIENT` berhenti menunggu konfirmasi pengguna.

---

## Input (Field yang Dibaca dari Project State)

| Path field | Kegunaan | Dipetakan ke |
|---|---|---|
| `project.scene_type` / `aspect_ratio` / `language` | Pemilihan strategi dan spesifikasi dasar | `slot_allocation` / rasio target |
| `director_notes.vision` / `has_characters` | Arah kreatif dan strategi alokasi | `character_driven` vs `product_driven` vs `graphic_driven` |
| `script.scenes[]` (`location` / `action` / `dialogue` / `camera`) | Subjek gambar, aksi, shot, dan pencahayaan | IR semantik universal + tabel terjemahan gerakan kamera |
| `visual_dev.palette[]` / `visual_cause` / `mood` / `style_direction` | Penyebab fisik cahaya-bayangan dan estetika keseluruhan | Segmen semantik Lighting + Style |
| `visual_dev.characters[]` / `scene_composition[]` | Penampilan karakter dan tata ruang | Segmen semantik Subject + Scene (patuhi disiplin tidak menguraikan ulang gambar referensi) |
| `cinematography.camera_style` / `movement_language` | Preferensi sinematografi dan gerakan global | Disambiguasi terjemahan gerakan kamera |
| `sound.*` + `audio_gen.route` | Arah dan rute audio (`native`/`external`/`mixed`/`none`) | Cabang kompilasi audio + pemeriksaan konflik audio native model target |
| `storyboard[]` | Panel storyboard (`panel_id` / `prompt` / `generated_url` / `refs_used`) | Resolusi `first_frame_ref` + penentuan `shot_intent` |
| `subtitles[]` | Lapisan subtitle independen | Spec burn-in `model_compilation.subtitles[]` (**sama sekali tidak masuk video prompt**) |
| `file_registry` tingkat atas | Registry gambar referensi/gambar hasil generate/track audio (termasuk `local_path` / `remote_refs` / `asset`) | `ordered_assets[]` + `multimodal_refs` + resolusi path absolut mesin ini |

---

## Pipeline Kompilasi Ortogonal Tiga Lapis

```text
Project State (Phase 1–7)
        │
        ▼
[Stage A · IR semantik universal (independen model, didefinisikan file ini)]
  1. Penentuan maksud shot (shot_intent): first_frame_lock / subject_fidelity / multi_shot / free_generation
  2. Ekstraksi semantik Prompt dua mode:
     - prompt_mode: "motion_first" (frame pertama sudah terkunci → fokus gerakan kamera/kecepatan/ritme/perubahan fisik + pernyataan penguncian, hindari drift akibat menggambar ulang)
     - prompt_mode: "full_visual" (tidak ada frame pertama terkunci → enam elemen lengkap + jangkar emosi Narrative Anchor)
  3. Penempatan prioritas aset (ordered_assets[]): canonical diutamakan, foto asli pengguna > gambar hasil generate + pemeriksaan anti-penguraian-ulang teks
  4. Spec decoupling subtitle (subtitles[]) + pemeriksaan rute audio (audio_gen.route)
  5. Topologi penyambungan antar-shot (shot_chain): cut / first_last_bridge / video_ref / extend / jump_to / multi_shot_pack
        │
        ▼
[Stage B · Adapter dialek model (muat 1 references/compilers/<id>.md sesuai kebutuhan)]
  - Validasi kemampuan (durasi/resolusi/rasio/batas atas slot/konflik audio native)
  - Penerjemahan dialek Prompt (enam segmen / gaya sutradara MAGI-2 / Wan characterN / MiniMax [kurung siku] / Kling camera_control / narasi Inggris Flow / versi gerakan universal)
  - Pemangkasan slot dan pencatatan overflow (slot_allocation.allocated + overflow)
  - Routing sub-model (mis. Wan I2V vs R2V, MiniMax I2V vs S2V, Flow Frames vs Ingredients) dan estimasi biaya
        │
        ▼
[Stage C · Emitter kanal pengiriman (muat 1 references/channels/<channel>.md sesuai kebutuhan)]
  - api_bundle     → CLI / REST JSON / Python SDK + langkah prasyarat unggah aset (references/channels/api-bundle.md)
  - studio_runbook → Kartu operasi salin sekali klik workbench Web (Google Flow dll., references/channels/studio-runbook.md)
  - agent_handoff  → Brief tugas per adegan untuk Agent eksekusi universal (WorkBuddy dll., membawa path absolut mesin ini, references/channels/agent-handoff.md)
        │
        ▼
[Stage D · Validasi deterministik dan ekspor]
  1. python scripts/validate_compilation.py --input <project-state.json>
  2. python scripts/export_html.py --input <project-state.json> --compilation <out.html>
  3. python scripts/export_handoff.py --input <project-state.json> --out-dir <exports/>
```

---

## Pemilihan Model dan Kanal (Dijalankan Sebelum Sub-langkah Phase 7 6.5)

> **Aturan besi**: tentukan "model target" dan "kanal pengiriman" dulu, baru masuk kompilasi Phase 7.5. Matriks kemampuan teradaptasi lengkap lihat `references/compilers/INDEX.md` (dipelihara otomatis oleh `scripts/build_index.py`).

### Alur Pemilihan
1. **Kumpulkan kandidat**: baca daftar teradaptasi di `references/compilers/INDEX.md` + model atau tool eksekusi yang secara eksplisit ditentukan pengguna (mis. WorkBuddy / Google Flow).
2. **Aturan bertanya**:
   - Tampilkan ≤4 rekomendasi kombinasi yang paling sesuai proyek + "Model/tool lain" + "Bantu rekomendasikan";
   - Sekaligus konfirmasi **kanal pengiriman**: paket engineering API/CLI (`api_bundle`), kartu operasi workbench Web (`studio_runbook`), atau brief tugas salin sekali klik untuk Agent universal (`agent_handoff`, mis. WorkBuddy).
3. **Routing rekomendasi cepat**:
   - **Konsistensi karakter/produk kuat + output halus 4K / shot panjang multi-babak** → Seedance 2.0 / 2.5 (`references/compilers/seedance.md`)
   - **Durasi panjang 4–30s sinematik + audio native + kompatibel Ark/API native** → Sand.ai MAGI-2 (`references/compilers/sand-magi2.md`)
   - **Parameter gerakan kamera 3D presisi / referensi multi-elemen / 4K HDR** → Kling (`references/compilers/kling.md`)
   - **Urutan multi-shot Mandarin / API hemat biaya / campuran frame awal-akhir dan R2V** → Wan dari Alibaba Tongyi (`references/compilers/alibaba-wan.md`)
   - **Kontrol gerakan kamera kurung siku yang eksplisit / tegangan dinamis** → MiniMax Hailuo (`references/compilers/minimax-hailuo.md`)
   - **Penyuntingan halus timeline browser (Ingredients + SceneBuilder) atau ekosistem Gemini** → Google Flow / Veo 3.1 (`references/compilers/google-flow-veo.md`)
   - **Serahkan ke Agent universal desktop seperti WorkBuddy / OpenClaw untuk langsung dijalankan batch** → paket handoff Agent universal (`references/compilers/generic-agent.md` + `agent_handoff`)
4. **Penanganan model belum teradaptasi**: **Agent** (bukan compiler) membaca dokumentasi resmi dan menyaring "ID model / antarmuka dan autentikasi / slot multimodal / durasi resolusi rasio / audio native dan penagihan" → membangun parameter adaptasi sementara untuk dimasukkan ke compiler, menandai `_quality.overall = DEGRADED` + `adapter_status = "doc-inferred"`.
5. **Kompilasi ulang multi-target**: jika satu Creative Package yang sama perlu mengeluarkan beberapa target (mis. satu untuk uji jalan WorkBuddy, satu untuk output halus MAGI-2), target historis bisa disimpan ke `model_compilation.compilations["<provider>__<channel>"]`, field utama saat ini selalu menyimpan target aktif terbaru.

---

## Aturan Kompilasi Universal Stage A (Dibagi Semua Model)

### 1. Maksud Shot (`shot_intent`) dan Prompt Dua Mode (`prompt_mode`)
- **`first_frame_lock` → default `motion_first`**: shot ini sudah di-generate dan dikonfirmasi `first_frame_p<panel_id>`, dan kebutuhan intinya adalah menjaga komposisi/produk/gaya gambar 100% bergerak mulus dari frame pertama. Saat itu Prompt **sedikit menulis penampilan yang sudah dipatok frame pertama**, fokus menulis "cara gerakan kamera, kurva kecepatan, ritme gambar, perubahan fisik, kalimat penguncian untuk tidak mengubah subjek/komposisi".
- **`subject_fidelity` → default `full_visual`**: tidak ada frame pertama terkunci, atau amplitudo aksi subjek besar, sudut berubah besar, sehingga perlu mengandalkan banyak gambar referensi karakter/produk untuk menyusun ulang komposisi. Tulis elemen visual lengkap, dan patuhi secara ketat `references/reference-image-over-text.md` (tidak menguraikan ulang lewat teks detail wajah/bangunan yang sudah ada di gambar referensi).
- **`multi_shot`**: hanya diaktifkan saat model target `supports_multi_shot: true` dan pengguna memilih pengemasan multi-shot, tulis `panel_ids[]` dan pakai sintaks pembagian babak timestamp model target.
- **`free_generation`**: teks-ke-video murni, lewat `full_visual`.

### 2. Aturan Mempertahankan Jangkar Emosi Narrative Anchor
Jika `script.scenes[].action` dari Writer mengandung kata jangkar emosi berikut, **wajib** mempertahankan daya ungkap Inggris yang bersesuaian dalam Prompt hasil kompilasi, dilarang mengompresinya secara abstrak hingga menghilangkan ketegangan atau jeda:
```text
Kosakata jangkar emosi: terpaku / ragu-ragu / tiba-tiba / perlahan / bergetar / menatap / menahan napas / mundur / menerjang / menerkam / kaku / tercengang / bengong
```
- ✅ `A man pushes open a door. He freezes, stunned.`
- ❌ `A man enters a room.`

### 3. Tabel Terjemahan Istilah Gerakan Kamera Universal (Default Bahasa Inggris Alami)
> Berlaku untuk model yang memakai gerakan kamera bahasa alami (Seedance / MAGI-2 / Wan / Veo / Generic Agent); MiniMax memakai tabel kurung siku khusus, Kling bisa sekaligus dipetakan menjadi JSON `camera_control` (lihat adapter masing-masing).

| Istilah DP | Ungkapan Inggris universal | Catatan / penanda |
|---|---|---|
| Dolly in (maju mendekat) | `Dolly in toward subject, smooth forward movement` | `product-demo` ditimpa menjadi `Smooth zoom in on product`; `logo-animation` menjadi `Elegant push-in toward logo center` |
| Dolly back (mundur menjauh) | `Dolly back, camera retreating from subject` | — |
| Pan (pan horizontal) | `Panning left` / `Panning right` | — |
| Lateral (geser menyamping) | `Lateral tracking shot, camera moving sideways` | — |
| Follow (mengikuti) | `Following subject, steady tracking shot` | Didisambiguasi oleh `movement_language` (`dolly precision` / `handheld intimate` / `steadicam smooth`) |
| Naik / Turun | `Crane up, camera rising vertically` / `Crane down, camera descending vertically` | — |
| Sudut rendah / Sudut tinggi | `Low angle shot, camera looking upward` / `High angle shot, camera looking downward` | — |
| Close-up / Medium shot / Wide shot | `Close-up shot` (`Extreme close-up`) / `Medium shot, waist-up framing` / `Wide establishing shot` | — |
| Statis | `Static camera, locked off tripod` | Seedance tambahkan `--camera-fixed`; `logo-animation` menjadi `Camera locked off, centered composition` |
| Handheld | `Handheld camera, subtle natural camera shake` | `handheld intimate` diperkuat menjadi `Natural handheld, documentary-style micro-jitter` |
| Orbit | `Orbiting camera, circling around subject` | `product-demo` ditimpa menjadi `Product turntable rotation, camera orbiting slowly` |
| Push cepat / Push lambat | `Snap zoom, rapid push-in` / `Slow creep zoom, barely perceptible forward motion` | — |
| Over-shoulder / POV / Bird's eye | `Over-the-shoulder shot` / `POV subjective camera, first person perspective` / `Bird's eye view, top-down aerial shot` | — |

Istilah yang belum tercakup → tambahkan peringatan `[TRANSLATION_AMBIGUITY]` untuk mengingatkan pengguna meninjau.

### 4. Penempatan Prioritas Aset Universal (`ordered_assets[]`)
1. Aset karakter/produk diutamakan mengambil `file_registry[].asset.is_canonical == true`; aset karakter **foto asli pengguna > gambar hasil generate** (sama sekali tidak memakai gambar hasil generate menggantikan foto asli sebagai referensi identitas).
2. Jangkar komposisi frame pertama selalu me-resolve `first_frame_p<panel_id>`; frame terakhir secara simetris me-resolve `last_frame_p<panel_id>`.
3. Urutkan dulu antrean prioritas lengkap menurut strategi universal (`character_driven` / `product_driven` / `graphic_driven`), baru adapter model target memangkasnya menurut `max_image_refs`-nya, item overflow dicatat ke `slot_allocation.overflow`.
4. Setiap item saat ditulis ke `ordered_assets[]`, catat sekaligus `priority`, `registry_key`, `role`, `model_slot`, `weight_hint`, `local_path` (skrip ekspor otomatis melengkapi path absolut mesin ini `abs_path`).

### 5. Penanganan Input Jarang dan Penanda Kualitas
| Tingkat | Kondisi | Perilaku |
|---|---|---|
| `GOOD` | Segmen semantik inti lengkap, ≤1 peringatan lunak | Output normal |
| `DEGRADED` | 2 peringatan lunak atau lebih, memakai nilai default, memakai adapter belum teruji, atau terjadi penurunan kemampuan (mis. konflik audio native/pemangkasan slot) | Output normal + daftar peringatan (HTML otomatis mengembangkannya) |
| `INSUFFICIENT` | ≥3 segmen semantik hilang menjadi placeholder, atau ada konflik keras yang tidak bisa diturunkan otomatis | **Berhenti**, tunggu konfirmasi pengguna baru lanjut |

### 6. Spec Compositing Subtitle (Batch F2) dan Kompilasi Audio (Batch F3)
- **Subtitle**: `subtitles[]` tingkat atas → dikompilasi menjadi `model_compilation.subtitles[]` (menurut akumulasi `shots[].duration` menjadi timeline nominal `start_s`/`end_s`, disertai `style_note`), **sama sekali tidak ditulis ke video Prompt**, diserahkan ke HyperFrames / FFmpeg untuk burn-in pascaproduksi.
- **Audio**: ditangani bercabang menurut `audio_gen.route`:
  - `native` → periksa `supports_native_audio` adapter target: jika `true` aktifkan parameter audio native/kontrol soundscape prompt; jika `false` laporkan peringatan `DEGRADED` dan sarankan pindah ke `external` (rujuk `references/audio-gen-routing.md`).
  - `external` / `mixed` → matikan secara eksplisit audio native model video (atau nyatakan bisu dalam prompt/brief tugas), dan hasilkan panduan musik latar/voice-over/efek suara eksternal serta petunjuk penyelarasan track tingkat segmen; hasil track audio didaftarkan ke `file_registry` tingkat atas (`asset_type: "audio"`).
  - `none` → generate bisu, lewati panduan track audio.

---

## Validasi Dry-Run (Utamakan Skrip Deterministik)

Setelah kompilasi selesai, wajib menjalankan skrip validasi deterministik dulu, baru mengekspor pratinjau dan paket handoff:

```bash
# 1. Validasi dry-run deterministik (validasi path disk, batasan keras kemampuan model, konflik audio, payload JSON dan pemasangan subtitle)
python scripts/validate_compilation.py --input <project-state.json>

# 2. Ekspor HTML konsol kompilasi interaktif (dengan salin sekali klik, path absolut mesin ini dan centang progres)
python scripts/export_html.py --input <project-state.json> --compilation <exports/compilation-preview.html>

# 3. Ekspor paket tugas Markdown yang bisa disalin / kartu operasi / kerangka skrip API
python scripts/export_handoff.py --input <project-state.json> --out-dir <exports/>
```

---

## Hal yang Dilarang

- ❌ Mengubah field output peran hulu mana pun
- ❌ Otomatis mengeksekusi request jaringan atau memanggil API generate berbayar (hanya menghasilkan teks/skrip/kartu operasi)
- ❌ Menulis ulang teks asli `original` dalam `prompt_trace`
- ❌ Menulis teks subtitle ke dalam Prompt generate video
- ❌ Melewati shot `INSUFFICIENT` tanpa konfirmasi pengguna
- ❌ Mereferensikan kunci material yang tidak ada di `file_registry`, atau di Windows men-generate sintaks `--input @file lokal` untuk `arkcli`
- ❌ Mengedit manual `references/compilers/INDEX.md` (di-generate otomatis oleh `scripts/build_index.py --write`)

---

## Panduan Ekstensi (Model Video Baru = 1 File)

1. Salin `references/compilers/_TEMPLATE.md` menjadi `references/compilers/<id>.md`;
2. Isi lengkap YAML Frontmatter di bagian atas (ID model, status teruji, batas kemampuan, kanal yang didukung) dan 6 bagian isi;
3. Jalankan `python scripts/build_index.py --write --deps` untuk otomatis memperbarui `references/compilers/INDEX.md` dan memvalidasi tidak ada tautan mati;
4. Pakai proyek nyata menjalankan `validate_compilation.py`, `export_html.py --compilation`, dan `export_handoff.py` untuk memvalidasi lolos; setelah uji nyata satu shot, naikkan `adapter_status` dari `doc-inferred` menjadi `measured`.
