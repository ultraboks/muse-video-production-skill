# Muse Video Prompt Skill

**A battle-tested workflow skill for Muse's built-in video generation (Muse Video): from prompt to final cut.**

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE) [![GitHub stars](https://img.shields.io/github/stars/masonmosen/muse-video-prompt-skill.svg)](https://github.com/masonmosen/muse-video-prompt-skill/stargazers)

## Demo

> **Text-only demo for now.** Muse built-in video generation is currently blocked upstream by region (403 `video_not_available`, still blocked as of 2026-12-01). No new demo clip can be generated until it is unblocked, so this section quotes the case library instead of showing a clip.
>
> - **Hangzhou National Day trip, 30.04s, 9:16** — full-chain case: prompt → multi-segment stitching → frame verification (see `references/cases/`).
> - **Mahjong, 30s** — negative case, kept as a limit: snapshot does not lock faces; the three segments used different people.

## Install

```bash
git clone https://github.com/masonmosen/muse-video-prompt-skill.git
# Drop into your agent's skills directory, e.g.:
#   Claude Code → ~/.claude/skills/muse-video-prompt-skill/
```

[English](#english) | [Bahasa Indonesia](#bahasa-indonesia)

## Security note

This skill ships one small helper script, `bin/extract_frames.py` (30 lines). It only calls your local `ffprobe` (to read the video duration) and `ffmpeg` (to extract frames as PNGs). It makes no network requests, downloads nothing, reads no credentials, and writes nothing except the PNG frames you ask for. If your agent asks for confirmation before installing or running it, that is its normal safety check for third-party code — you can safely approve. Prefer not to run scripts? The skill works fine without it: the six-part prompt template and the manual frame checks in `references/` need no scripts at all.

---

## English

The hardest part of AI short video isn't hitting "generate" — it's **writing prompts that land, stitching long videos coherently, and keeping characters consistent**.
This skill is a production-hardened workflow for Muse's built-in video generation:

- **Six-part prompt template**: duration & aspect / character / setting / timed beats / camera language / audio / dialogue / restrictions — plus POV lifestyle, talking-head, and multi-segment variants
- **Multi-segment stitching**: ~10s per clip is a hard limit? Split by beats, chain with snapshot IDs for continuity, stitch losslessly with ffmpeg into 30s+
- **Frame-extraction verification**: auto-extract frames after every generation; what matched the prompt and what drifted, in writing
- **Honesty-first**: face-lock is weak on built-in video, reference likeness isn't guaranteed — limits stated upfront, never oversold
- **Growing case library**: every experiment becomes a case card (prompt points / result / drift / lesson)

### How it differs from `muse-video-skill`

[LuoJiangYong/muse-video-skill](https://github.com/LuoJiangYong/muse-video-skill) (MIT) is an excellent **pre-production engine** (script / storyboard / art direction → compiled downstream model calls); its engineering ideas (thin center + on-demand loading + deterministic scripts) are this skill's architectural blueprint.
This skill is positioned differently: **a hands-on closed loop for built-in video** — write the prompt, generate, stitch, verify, all in one place, no downstream tools required.

### Layout

```
muse-video-prompt-skill/
├── SKILL.md                  # Entry: workflow + operating rules (Agent Skills format)
├── CONSTITUTION.md           # Design constitution: honesty / final cut / short loop / compound / lean
├── README.md
├── LICENSE                   # MIT
├── references/               # On-demand domain knowledge
│   ├── prompt-template.md    # Six-part prompt template + three variants
│   ├── model-notes.md        # Built-in Muse Video capability limits (measured)
│   ├── consistency.md        # Character-consistency tactics
│   ├── dialogue.md           # Dialogue conventions (Taiwan-accented Mandarin default)
│   ├── stitch-workflow.md    # Segment → stitch → verify
│   └── cases/                # Case library (INDEX + dated case cards)
└── bin/
    └── extract_frames.py     # Frame-extraction self-check script
```

### Install

```bash
git clone https://github.com/masonmosen/muse-video-prompt-skill.git
# Drop into your agent's skills directory, e.g.:
#   Claude Code → ~/.claude/skills/muse-video-prompt-skill/
```

### Fits / doesn't fit

- ✅ Video prompt experiments, short video generation, multi-segment long videos, prompt craft
- ❌ Projects needing strong face-lock → use Seedance / third-party video models (this skill will tell you so)

---

## Bahasa Indonesia

Bagian tersulit video pendek AI bukanlah menekan tombol "generate", melainkan **prompt yang tepat sasaran, video panjang yang tersambung mulus, dan karakter yang tidak berubah**.
Skill ini adalah alur kerja praktik yang diasah untuk video bawaan Muse:

- **Template prompt enam bagian**: durasi dan rasio / karakter / latar / beat berurutan waktu / bahasa kamera / audio / dialog / daftar batasan, ditambah varian POV gaya hidup, talking-head, dan video panjang multi-segmen
- **Penyambungan multi-segmen**: satu klip 10 detik adalah batas keras? Pecah mengikuti beat, lanjutkan dengan snapshot agar berkesinambungan, lalu sambung tanpa kehilangan kualitas dengan ffmpeg menjadi 30 detik+
- **Verifikasi ekstraksi frame**: setiap segmen diekstrak frame-nya untuk diperiksa sendiri; bagian yang sesuai prompt dan yang menyimpang ditulis hitam di atas putih
- **Garis kejujuran**: face-lock video bawaan lemah dan gambar referensi belum tentu mirip — batasnya disampaikan sebelum mulai bekerja, tidak dikemas dengan kata-kata manis
- **Perpustakaan kasus**: setiap eksperimen didokumentasikan menjadi kartu kasus (poin penting prompt / hasil / penyimpangan / pelajaran) dan tumbuh seiring pemakaian

### Perbedaannya dengan `muse-video-skill`

[LuoJiangYong/muse-video-skill](https://github.com/LuoJiangYong/muse-video-skill) (MIT) adalah **mesin pra-produksi** yang sangat baik (naskah/storyboard/art direction → dikompilasi menjadi instruksi model downstream); gagasan rekayasanya (thin center + pemuatan sesuai kebutuhan + script deterministik) adalah cetak biru arsitektur skill ini.
Posisi skill ini berbeda: **alur praktik utuh untuk video bawaan** — setelah prompt selesai ditulis, langsung generate, sambung, dan verifikasi, seluruh proses dalam satu paket tanpa bergantung pada tool downstream.

### Cocok dan tidak cocok

- ✅ Eksperimen prompt video, generate video pendek, video panjang hasil penyambungan multi-segmen, mengasah cara menulis prompt
- ❌ Proyek yang membutuhkan face-lock kuat → gunakan Seedance / model video pihak ketiga (skill ini akan menyampaikannya dengan jelas)

### Catatan keamanan

Skill ini hanya membawa satu script kecil 30 baris, `bin/extract_frames.py`: hanya memanggil `ffprobe` lokal (membaca durasi video) dan `ffmpeg` (mengekstrak frame menjadi PNG). Tidak mengakses jaringan, tidak mengunduh apa pun, tidak membaca akun atau kata sandi apa pun, dan selain PNG yang kamu tentukan tidak menulis file apa pun. Bila agent kamu meminta konfirmasi sebelum memasang atau menjalankannya, itu pemeriksaan keamanan rutinnya terhadap kode pihak ketiga dan aman untuk disetujui. Tidak ingin menjalankan script juga tidak masalah: template enam bagian dan pemeriksaan frame manual di `references/` sama sekali tidak membutuhkan script.

## License

MIT © 2026 Mason Mosen

---

## More from MOSEN

- [ip-picture-workshop](https://github.com/masonmosen/ip-picture-workshop) — Photo + text → multi-page illustrated IP carousel.
- [mason-opc-motion-video](https://github.com/masonmosen/mason-opc-motion-video) — Talking-head video + script → editable motion-graphics video.
- [mosen-ad-studio](https://github.com/masonmosen/mosen-ad-studio) — Brand ads & product promos made entirely as code.
- [remake-depth-breakdown](https://github.com/masonmosen/remake-depth-breakdown) — Reference video → depth video + Seedance-ready prompts.
- [cueshot-starter-skills](https://github.com/masonmosen/cueshot-starter-skills) — Free starter skills for AI video shot planning & review.
- [reference-video-blueprint](https://github.com/masonmosen/reference-video-blueprint) — Authorized reference video → original Prompt Contract.
