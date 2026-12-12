# Muse Video Skill — Design Constitution

> **Muse** = dewi inspirasi. Skill ini adalah katalis bagi kreativitas yang melambung bebas, bukan sangkar yang membatasi kreativitas.

## Five Principles (The Law)

### 1. KOHESI TINGGI HIGH COHESION — One file, one job.

- A role's domain knowledge lives in exactly one file under `references/roles/<name>.md`. Never duplicated.
- A scene template is self-contained in `references/scenes/<type>.md`. It imports roles by reference, not by copy-paste.
- A pipeline definition lives in `references/pipelines/<name>.md` and describes WHEN to activate which roles — not HOW each role works.
- Role files know nothing about pipelines. Scene files know nothing about other scenes.
- Scripts under `scripts/` do ONE thing: format_script.py formats scripts, not storyboards.

**Violation signal:** You're pasting the same camera movement table into two role files. → Extract to a shared reference or pick one canonical home.

### 2. KOPEL RENDAH LOW COUPLING — Change one without touching others.

- Adding a new scene type (`references/scenes/<new-scene-type>.md`) requires ZERO changes to any role file or pipeline file.
- Changing the Director's review criteria does not affect how the Writer generates scripts.
- The Project State JSON schema is the ONLY interface between roles. Roles read from project state, write to project state. They never call each other directly.
- SKILL.md routes to scenes and pipelines. It does NOT contain scene-specific logic.

**Violation signal:** You add a new role and must edit 3 scene files to make it work. → The role activation should be pipeline-driven, not hardcoded per scene.

### 3. DAPAT DIPERLUAS EXTENSIBLE — New capability = new file + one-line registration.

- **New scene type:** Create `references/scenes/<type>.md` + add one entry to the route table in SKILL.md.
- **New role:** Create `references/roles/<name>.md` + add one entry to role activation list in SKILL.md.
- **New pipeline variant:** Create `references/pipelines/<variant>.md`. No other files change.
- **New output format:** Create `assets/templates/<format>.md`. No code changes needed.
- The `assets/examples/` directory grows organically — each completed project adds one example folder.

**Violation signal:** You add a scene type and need to modify `prompt_assembler.py`. → The assembler should be schema-driven, reading from Project State, not scene-type-aware.

### 4. MUDAH DIRAWAT MAINTAINABLE — Traceability over cleverness.

- Every creative output in the final package MUST be traceable to the role that produced it.
- Project State JSON is the single source of truth. All roles read from and write to it.
- Each role's output section in Project State includes a `_meta` field: `{ "role": "writer", "revision": 2, "director_approved": true }`.
- Agent prompts are stored as markdown in references, not embedded in code. Non-technical users can read and edit them.
- All file paths are relative to the skill root. No absolute paths, no environment assumptions.

**Violation signal:** You can't tell whether a line of dialogue came from the Writer or was added by the Director. → Missing `_meta` traceability.

### 5. EFISIEN & RINGKAS LEAN — Fewer than 3 consumers? No abstraction.

- If only ONE pipeline phase uses a helper function → inline it in that phase's script.
- If only TWO scene types share a pattern → duplicate it. Extraction is premature until the third consumer.
- Markdown-first. No YAML config files, no JSON schemas, no Python classes — until a real problem demands them.
- `references/` files are loaded by the Agent ON DEMAND. The Agent never loads all role files at once — only the ones needed for the current pipeline phase.
- SKILL.md stays under 3,000 characters (~1,200 tokens). If it grows past that, you're putting reference material in the wrong place.

**Violation signal:** A shared utility module with one caller. → Delete the module, inline the code.

---

## Directory Layout

```
muse-video/
│
├── CONSTITUTION.md              ← THIS FILE. Design law. Read first.
├── SKILL.md                     ← Thin center: routing, decisions, phase triggers. ≤3000 chars.
├── README.md                    ← GitHub project page. Feature overview + quick start.
├── README.en.md                 ← English README (same structure as README.md).
├── LICENSE                      ← MIT License.
│
├── references/                  ← THICK RADIATION. Domain knowledge, loaded on demand.
│   ├── roles/                   ← Each role's expertise, prompt templates, quality standards.
│   │   ├── director.md          # Vision setting, review criteria, iteration strategy
│   │   ├── writer.md            # Narrative structures, dialogue craft, emotional pacing
│   │   ├── dp.md                # Camera language, lighting setups, composition grids
│   │   ├── art-director.md      # Color theory, style library, world-building visuals
│   │   ├── vfx.md               # Materials, particles, transitions, compositing
│   │   └── sound-designer.md    # Music direction, SFX mapping, narration tone
│   │
│   ├── scenes/                  ← Scene-type-specific templates and constraints.
│   │   ├── _TEMPLATE.md         # Scene file template — copy and fill for each new scene type
│   │   ├── studio-ad.md         # Studio advertising: lighting, camera, props, talent
│   │   ├── logo-animation.md    # Logo motion: material types, dynamic rhythm, brand rules
│   │   ├── product-demo.md      # Product showcase: feature→shot mapping, B-roll, CTA
│   │   └── sci-fi.md            # Sci-fi world-building: tech rules, VFX language, alienation
│   │
│   ├── cases/                   ← Case studies: films + commercials analyzed by role dimension.
│   │   ├── INDEX.md             # Multi-dimensional cross-reference (teknik×scene×gaya×peran)
│   │   ├── _TEMPLATE.md         # Case file template — copy and fill for each new case
│   │   ├── BR2049.md            # Blade Runner 2049 — cyberpunk visual language
│   │   ├── ...                  # One file per case, infinite expansion
│   │   └── assets/              # Case frame captures (select cases, e.g. LJZ-COFFEE)
│   │
│   ├── pipelines/               ← WHEN to activate roles, in what order, with what loop rules.
│   │   ├── default.md           # Standard pipeline (8 phases + 1 reserved; full creative process)
│   │   └── fast-track.md        # Accelerated pipeline for simple/single-scene requests
│   │
│   ├── compilers/               ← Model dialect adapters (YAML frontmatter + prompt/constraint rules, loaded on demand).
│   │   ├── INDEX.md             # Auto-generated capability matrix (build_index.py — never edit manually)
│   │   ├── _TEMPLATE.md         # Adapter template — copy and fill for each new video model
│   │   ├── seedance.md          # Volcengine Seedance 2.0 & 2.5
│   │   ├── sand-magi2.md        # Sand.ai MAGI-2 (native /v2/generations + Ark-compatible endpoint)
│   │   ├── kling.md             # Kling 2.5 / 3.0 / Omni / 4.0 (camera_control + multi-element)
│   │   ├── alibaba-wan.md       # Alibaba DashScope Wan 2.6 / 2.7+ (I2V/R2V sub-routing + Multi-Shot)
│   │   ├── minimax-hailuo.md    # MiniMax Hailuo 2.3 / H3 / S2V-01 (15 bracket camera commands)
│   │   ├── google-flow-veo.md   # Dual-track: Google Flow Web runbook + Veo 3.1 SDK/API
│   │   └── generic-agent.md     # Model-agnostic motion-first/structured dialect for WorkBuddy etc.
│   │
│   ├── channels/                ← Orthogonal delivery channel specs (how compiled outputs are handed off).
│   │   ├── api-bundle.md        # CLI / REST JSON / Python SDK + upload steps
│   │   ├── studio-runbook.md    # Web Studio copy-paste cards (Google Flow / Web UIs)
│   │   └── agent-handoff.md     # Copy-paste scene task packs with local abs paths (WorkBuddy etc.)
│   │
│   ├── media/                   ← Cross-cutting media generation knowledge.
│   │   ├── case-study-workflow.md  # Case study creation — video analysis & candidate discovery
│   │   ├── image-gen-guide.md   # Prompt engineering for AI image generation
│   │   ├── character-consistency.md  # Strategies for character consistency (the hard problem)
│   │   └── tool-matrix.md       # When to use ComfyUI vs Kling vs Runway vs HyperFrames
│   │
│   ├── meta/                    ← Process quality gates — self-verification before delivery.
│   │   └── verification-checklist.md  # Director's pre-delivery verification checklist
│   │
│   ├── audio-gen-routing.md     # Audio-gen model routing — selection + adapters (music / voice)
│   ├── cover-design-guide.md    # Video cover design spec (WeChat Channels / RED covers)
│   ├── downstream-integration.md  # Post-package downstream tools (HyperFrames / ComfyUI / Kling / Ark)
│   ├── free-image-sources.md    # Free image sourcing — search fallback chain (Wikimedia → key sources → user fallback)
│   ├── image-gen-routing.md     # Image-gen model routing — selection + adapters (reference-image injection)
│   ├── model-compiler.md        # Phase 7.5 thin compiler hub — IR + routing to compilers/ & channels/
│   ├── reference-image-over-text.md  # Reference image over text — citation discipline (authoritative source)
│   └── volcano-engine-integration.md  # Volcano Ark API guide (arkcli, Seedream / Seedance)
│
├── scripts/                     ← DETERMINISTIC LOGIC. Agent calls, does not rewrite.
│   ├── build_index.py           # Auto-generate cases/INDEX.md & compilers/INDEX.md from YAML frontmatter
│   ├── inventory.py             # Dynamic file registry — replaces static registry.yaml
│   ├── validate_state.py        # Input: Project State + phase → Output: PASS/BLOCKED gate verdict
│   ├── validate_compilation.py  # Input: Project State → Output: PASS/FAIL deterministic Phase 7.5 dry-run check
│   ├── format_script.py         # Input: scene array → Output: formatted shooting script
│   ├── storyboard_grid.py       # Input: storyboard array → Output: grid layout (2×3, 3×3)
│   ├── prompt_assembler.py      # Input: full Project State → Output: Creative Pack JSON
│   ├── moodboard_compare.py     # Input: 2+ visual directions → Output: comparison matrix
│   ├── export_html.py           # Input: Project State JSON → Output: literary / storyboard / compilation console HTML
│   ├── export_handoff.py        # Input: Project State JSON → Output: WorkBuddy handoff / Flow runbook / API bundle MD
│   └── export_xlsx.py           # Input: Project State JSON → Output: tech breakdown Excel
│
├── assets/                      ← TEMPLATES, SCHEMAS, EXAMPLES, FONTS.
│   ├── templates/               ← Output templates. Agent fills in the blanks.
│   │   ├── script.md            # Shooting script template
│   │   ├── storyboard.md        # Storyboard panel template
│   │   ├── creative-pack.md     # Final deliverable template
│   │   └── export/              ← Export format templates (JSON → human-readable)
│   │       ├── script-literary.html     # Literary script HTML (Courier, industry-standard)
│   │       ├── script-storyboard.html   # Storyboard gallery HTML (card grid)
│   │       ├── script-tech.xlsx         # Technical breakdown Excel (camera, lighting, VFX)
│   │       └── script-compilation.html  # Compilation preview HTML (Phase 7.5 — model call instructions)
│   │
│   ├── schemas/                 ← Data contracts.
│   │   └── project-state.json   # Project State JSON Schema (THE interface between roles)
│   │
│   └── examples/                ← Real-world complete examples. Grows with usage.
│       ├── studio-ad-full/      # Complete studio ad project (all phases)
│       └── sci-fi-short/        # Complete sci-fi short project (all phases)
│
├── metadata/                    ← METADATA. Tool-driven, minimal static footprint.
│   ├── fields.yaml              # Field metadata: JSON field → affected roles + phases
│   ├── phase_gates.yaml         # Declarative phase-gate rules (validate_state.py rule source)
│   └── CHANGELOG.md             # Version history with migration guides
│
├── .github/workflows/           ← CI quality gate — syntax / index / contracts
├── docs/                        ← README gallery (real-project shots) + Pages preview packages
├── .gitignore
```

---

## Data Flow (The Central Nervous System)

```
USER: "Buatkan iklan ponsel cyberpunk untukku"
          │
          ▼
┌─────────────────────────────────────────────────────┐
│ SKILL.md — Router                                   │
│ 1. Detect: scene type → route to pipeline           │
│ 2. Load: scenes/<type>.md + pipelines/default.md    │
│ 3. Init: Project State JSON (empty skeleton)        │
└──────────────────────┬──────────────────────────────┘
                       │
                       ▼
┌──────────────────────────────────────────────────────┐
│ PHASE 1: Komunikasi kebutuhan (Director)              │
│ Director interviews user → fills:                    │
│   project.* (aspect_ratio, duration_est, genre,      │
│             tone, platform, audience)                │
│   director_notes.vision, constraints                 │
│   [Optional] Pembedahan video referensi →            │
│              reference_analysis                      │
│                                                       │
│ Director mengonfirmasi → Phase 2                      │
└──────────────────────┬───────────────────────────────┘
                       │
                       ▼
┌──────────────────────────────────────────────────────┐
│ PHASE 2: Penataan konten (Writer → Director)          │
│ Writer reads director_notes.vision → produces:       │
│   script.logline, synopsis, structure                │
│   script.scenes[] (scene_title/location/summary)     │
│   script.character_bible[] (bila ada karakter)       │
│                                                       │
│ Director review → Phase 3                             │
└──────────────────────┬───────────────────────────────┘
                       │
                       ▼
┌──────────────────────────────────────────────────────┐
│ PHASE 3: Pengembangan visual (Art Director → Director)│
│ AD reads vision + scenes → produces:                 │
│   visual_dev.palette[] (termasuk hex + visual_cause) │
│   visual_dev.style_direction, style_refs[]           │
│   visual_dev.scene_composition[] (ruang/properti/    │
│                                   pusat visual)      │
│   visual_dev.characters[] (bila ada karakter)        │
│                                                       │
│ Director review → Phase 3.5 (bila tersedia) / Phase 4 │
└──────────────────────┬───────────────────────────────┘
                       │
                       ▼
┌──────────────────────────────────────────────────────┐
│ PHASE 3.5: Penetapan gaya (kondisional — image_gen    │
│            tersedia)                                  │
│ Moodboard 2-3 scene + gambar konsep karakter (bila ada)│
│   → user melihat gambar, mengonfirmasi tone/arah gaya │
│   → Approved → Phase 4                               │
│   → Revise → kembali ke Phase 3 untuk penyesuaian    │
│   → image_gen tidak tersedia → lewati, catat eksplisit│
└──────────────────────┬───────────────────────────────┘
                       │
                       ▼
┌──────────────────────────────────────────────────────┐
│ PHASE 4: Naskah (Writer → DP → Director)              │
│ Writer melengkapi dialog/aksi/durasi dari struktur   │
│ Phase 2                                              │
│   → DP melapiskan bahasa kamera (shot type/movement/ │
│     lens/light)                                      │
│   → output: script.scenes[].dialogue/action          │
│           cinematography.shot_list/camera_notes       │
│                                                       │
│ Director review → Phase 5                             │
└──────────────────────┬───────────────────────────────┘
                       │
                       ▼
┌──────────────────────────────────────────────────────┐
│ PHASE 5: Arah suara (Sound Designer → Director)       │
│ SD reads script + tone + visual_dev → produces:      │
│   sound.music_style, sfx_notes[], narration_tone     │
│   sound.silence_usage, music_refs[]                  │
│                                                       │
│ Director review → Phase 6                             │
└──────────────────────┬───────────────────────────────┘
                       │
                       ▼
┌──────────────────────────────────────────────────────┐
│ PHASE 6: Storyboard (Storyboard Assembly + VFX →      │
│          Director)                                    │
│ Integrasikan semua output sebelumnya → hasilkan      │
│ panel storyboard[]                                   │
│   tiap panel berisi: description / camera / lighting │
│               art_direction / vfx_notes / image_prompt│
│   VFX melengkapi material/partikel/transisi untuk    │
│   panel yang membutuhkan efek                        │
│                                                       │
│ Director review → Phase 7                             │
└──────────────────────┬───────────────────────────────┘
                       │
                       ▼
┌──────────────────────────────────────────────────────┐
│ PHASE 7: Perakitan+penyetelan (Director)              │
│ prompt_assembler.py → Creative Pack JSON              │
│ Director: tuning_notes (color/pacing/effects)         │
│ export_html.py / export_xlsx.py → file ekspor        │
│                                                       │
│ ┌──────────────────────────────────────────────────────┐
│ PHASE 7.5: Kompilasi model (Model Compiler)           │
│ Membaca semua output peran → mengompilasi menjadi    │
│ instruksi pemanggilan model target                   │
│ Output: model_compilation (termasuk compiled_prompt +│
│       multimodal_refs + arkcli_cmd + penanda kualitas)│
│                                                       │
│ Tidak mengubah data hulu, tidak menjalankan          │
│ permintaan jaringan                                  │
└──────────────────────┬───────────────────────────────┘
                       │
                       ▼
OUTPUT: Creative Package → penyambungan alat hilir      │
│   (HyperFrames / ComfyUI / Kling / Volcengine / dll.) │
└──────────────────────────────────────────────────────┘
```

### Key rules of the data flow:

1. **Project State JSON is the ONLY shared state.** Roles never communicate directly. They read state, produce output, write state.
2. **Director is the gatekeeper.** No role output becomes "approved" without Director sign-off.
3. **Max 2 revision loops per phase.** After two rounds of "revise", Director must either approve with notes or restart the phase.
4. **Phases are serial; Phase 4 has an internal chain.** Phases execute one at a time, each building on prior outputs. Within Phase 4 only, Writer → DP is a sequential chain: Writer produces dialogue first, then DP layers cinematography on top. No other phase has internal role chains.
5. **Phase 3.5 is conditional.** Active only when image_gen is available. Skipped otherwise with explicit record. Fast-Track pipeline skips it entirely.
6. **Storyboard is the integration point.** All prior outputs (script, cinematography, visual_dev, vfx) converge into Phase 6 storyboard panels.

---

## Forbidden Patterns (What NOT to Do)

1. **SKILL.md exceeding 3,000 characters.** Cut it. Move content to references/.
2. **Role files referencing other role files.** Roles are independent. Only Director orchestrates.
3. **Hardcoding scene-specific logic in scripts.** Scripts read from Project State JSON, which is schema-driven, not scene-type-aware.
4. **Loading all reference files at start.** Agent must load references ON DEMAND as pipeline phases activate.
5. **Skipping Director review.** Every creative phase ends with Director sign-off. No exceptions, even for fast-track.
6. **Generating actual video/audio.** This Skill produces a Creative PACKAGE (prompts + references + script). Actual generation is delegated to ComfyUI/HyperFrames/Kling/etc.
7. **Inventing project requirements.** If user hasn't specified aspect ratio, genre, or platform — ASK. Director phase is mandatory.
8. **Exceeding 3 revision rounds.** Max 2 rounds of REVISE per phase. After 2 rounds, Director must APPROVE (with conditions) or REJECT.
9. **Putting detailed techniques in SKILL.md.** Techniques belong in references/cases/ or references/roles/, never in SKILL.md.
10. **Citing case techniques without loading the case file.** Always load the case via references/cases/<id>.md before referencing its techniques.
11. **Promising character consistency beyond AI limits.** Be honest: AI character consistency is ~70-80% at best. Never promise 100%.
12. **Manually editing INDEX.md.** INDEX.md is auto-generated by scripts/build_index.py from case YAML frontmatter. Manual edits will be overwritten.

---

## Tata Kelola Metadata METADATA GOVERNANCE

> Metadata dinamis yang digerakkan alat: `scripts/inventory.py` menggantikan `registry.yaml` statis, `scripts/build_index.py --check --deps` menggantikan `dependencies.yaml`. `metadata/fields.yaml` mempertahankan kerangkanya (enum_values ditandai sebagai hasil generate otomatis). `metadata/CHANGELOG.md` dipertahankan.

### Struktur Tiga Lapis

| Lapis | Alat/File | Pertanyaan yang dijawab |
|------|----------|-----------|
| **Level file** | `scripts/inventory.py --json` | 「File apa saja yang ada? Bagaimana klasifikasinya menurut peran?」 |
| **Level field** | `metadata/fields.yaml` | 「Mengubah field X pada Schema, peran dan tahap apa yang terdampak?」 |
| **Level dependensi** | `scripts/build_index.py --check --deps` | 「Mengubah file X, file apa yang merujuknya? Adakah tautan mati?」 |

### Disiplin Pembaruan

```
Setiap git commit yang melibatkan perubahan substantif:

1. File ditambah/dihapus/diubah → inventory.py --json mencerminkannya otomatis (tidak perlu pembaruan manual)
2. Field Schema ditambah/dihapus/diubah → perbarui metadata/fields.yaml
   - Field baru: tambah satu baris (path + type + default + affected_roles + affected_phases)
   - Field dihapus: hapus baris terkait + tandai breaking_change: true
   - Field diubah: perbarui baris terkait + bila tipenya berubah, tandai breaking_change: true
3. Validasi dependensi → build_index.py --check --deps
   - Mendeteksi otomatis tautan mati di dalam references/ (merujuk file yang tidak ada)
   - Melewati placeholder templat (rujukan yang mengandung < >)
4. Rilis versi → perbarui metadata/CHANGELOG.md
   - Catat: ditambah/diubah/dihapus + analisis dampak + panduan migrasi
5. VERSION skrip (konstanta di dalam scripts/*.py) → terpisah dari versi skill, hanya dinaikkan saat antarmuka skrip berubah
```

### Konvensi Penamaan (penamaan lama deprecated)

`color_palette` / `mood_references` / `character_design` adalah penamaan lama sebelum v0.26, sudah deprecated: pertahankan kompatibilitas baca jalur ganda (data proyek lama nol kerusakan), output baru seragam memakai penamaan schema `palette` / `style_refs` / `characters`.

### Templat Kueri Cepat

**「File apa saja yang ada?」**
```bash
python scripts/inventory.py              # ringkasan terklasifikasi menurut peran
python scripts/inventory.py --json       # JSON lengkap
python scripts/inventory.py --deps <file>  # rujukan hulu-hilir
```

**「Adakah tautan mati?」**
```bash
python scripts/build_index.py --check --deps
```

**「Mengubah field Y pada Schema, apa dampaknya?」**
```bash
# periksa affected_roles di fields.yaml → daftar peran terdampak
# periksa affected_phases di fields.yaml → daftar tahap terdampak
```

### Daftar Periksa Mandiri

- [ ] Output `inventory.py --json` lengkap tanpa error
- [ ] `build_index.py --check --deps` 0 errors + 0 dead links
- [ ] Daftar field di `fields.yaml` sinkron dengan Schema aktual
- [ ] Nomor versi entri terakhir `CHANGELOG.md` konsisten dengan git tag
- [ ] Nomor versi tiga file `SKILL.md` / `CONSTITUTION.md` / `CHANGELOG.md` konsisten (paling mudah terlewat SKILL.md saat menaikkan versi)

---

## Manajemen Versi

- This constitution supersedes all prior design documents for this skill.
- Amendments require: (a) documented reason, (b) impact analysis on existing files, (c) commit with `docs: constitution amendment — <reason>`.
- Principle numbers 1-5 are immutable. Sub-sections can evolve.

---

*Last amended: 2026-12-08. Author: Director-Agent (Hermes). v0.37.0 (arsitektur kompilasi hilir multi-model · multi-wadah) — Phase 7.5 ditingkatkan menjadi arsitektur ortogonal tiga lapis 「IR semantik umum × adaptor dialek model (`references/compilers/`) × emitor wadah penyerahan (`references/channels/`)」; Schema / fields.yaml terpisah secara kompatibel ke belakang; gelombang pertama menghadirkan 7 adaptor (Seedance 2.0/2.5 · Sand.ai MAGI-2 · Kling · Alibaba Tongyi Wanxiang Wan · MiniMax Hailuo · Google Flow/Veo 3.1 jalur ganda · WorkBuddy Agent eksekusi umum) + 3 wadah besar (paket proyek API/CLI · kartu operasi Web Studio · surat tugas sekali salin Agent umum); menambah validasi dry-run deterministik `validate_compilation.py` + emitor paket serah-terima `export_handoff.py`; `export_html.py` ditingkatkan menjadi konsol penyerahan interaktif dengan sekali salin, path absolut lokal dinamis, dan centang progres lokal; `build_index.py` diperluas memelihara `compilers/INDEX.md` secara otomatis. Mewarisi v0.36.7 (tata letak README: hasil render teruji di depan) — bagian hasil render teruji dipindah sebelum uji proyek nyata (urutan bagian dua README ditukar). Mewarisi v0.36.6 (hasil render teruji diterbitkan) — docs/preview/…/renders (MP4 asli ×3) + docs/images (GIF hasil jadi ×3) + bagian 「Hasil Render Teruji」 README + pengecualian mp4 .gitignore. Mewarisi v0.36.5 (tabel shot-by-shot diterbitkan) — paket pratinjau docs/preview/…/reference (shotlist_v1.html + 80 frame) + README 06 ditingkatkan menjadi halaman lengkap yang bisa diklik. Mewarisi v0.36.4 (galeri uji proyek nyata + pratinjau online Pages) — 6 tangkapan layar nyata docs/images (galeri satu kolom) + paket pratinjau mandiri docs/preview/guangdong-slipper (storyboard / pratinjau kompilasi / naskah sastra + 24 frame) + .nojekyll + pendaftaran pohon direktori. Mewarisi v0.36.3 (gerbang kualitas repo · CI) — .github/workflows/quality-gate.yml (tiga pemeriksaan sintaks / indeks / kontrak) + pendaftaran pohon direktori. Mewarisi v0.36.2 (wajah repo · README dwibahasa) — README ditulis ulang menyeluruh (38 kasus / 8+1 tahap / posisi Agent Skills umum) + README.en.md + MIT LICENSE + pembaruan deskripsi repo. Mewarisi v0.36.1 (pelunasan utang D2 · pemeriksaan lunak subtitle) — validate_state menambah check_subtitle_bindings (Phase 7 menggantung/tidak terikat, non-pemblokir — kaki ketiga mitigasi B-3 dilengkapi). Mewarisi v0.36.0 (pelunasan utang D1 · enumerasi contoh) — enum storyboard[].layout diperluas aditif (extreme-wide / extreme-close-up / medium-close-up, menurut nilai terukur contoh; gerbang generate hanya bergantung pada wide / establishing). Mewarisi v0.35.1 (F3.1 · pengisian adaptasi audio) — MiniMax Music 3.0 (endpoint `music-3.0` / parameter / output + pengumuman ketersediaan 2026-08-20 dan jalur alternatif) dan sulih suara (Volcengine DoubaoVoice `seed-audio-1.0`) diisi kembali ke `audio-gen-routing.md` menurut dokumentasi resmi; tabel alat hilir diperbarui. Mewarisi v0.35.0 (gelombang F3) audio-gen-routing + audio_gen + sound.narration + penyambungan Phase 5/7.5 + koreksi penamaan suara + v0.34.0 (gelombang F2) lapis pemisahan subtitle + v0.33.0 (gelombang F1) asetisasi + v0.32.1 (gelombang E) pelunasan utang + v0.32.0 (gelombang D) routing dan adaptasi generate gambar + injeksi gambar referensi + hasil generate gambar masuk rantai kompilasi + v0.31.0 rantai rujukan gambar referensi + konfirmasi kompilasi + pemilihan model di depan + v0.30.4 penuntasan utang Schema + v0.30.3 integrasi sampul + v0.30.2 urutan ekspor + v0.30.1 gerbang konfirmasi + Phase 8 cadangan.*
