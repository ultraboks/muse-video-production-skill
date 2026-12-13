# Muse Video Production Skill

Satu skill gabungan untuk produksi video dari ide sampai file final:
pra-produksi, film animasi pendek, prompt engineering video, dan render
lokal (stickman, motion graphics, overlay hidup) dalam satu router yang
memilih jalur paling ringan untuk tiap proyek.

📖 **Panduan lengkap Bahasa Indonesia: [docs/PANDUAN.md](docs/PANDUAN.md)** —
instalasi, memilih jalur, gate kualitas, adaptasi setup, troubleshooting.
Hasil tiga produksi uji cabang lokal ada di [docs/VALIDASI.md](docs/VALIDASI.md).

Proyek ini **terinspirasi oleh dan mengadaptasi** empat proyek open source
MIT — muse-video-skill, Muse-animated-short-film,
muse-video-prompt-skill, dan muse-video-skills — lalu menyempurnakannya menjadi satu pipeline
berurutan dengan router, template, dan tooling sendiri. Ini bukan kloning
salah satu proyek tersebut: ketiganya diposisikan sebagai modul tahap
produksi yang berbeda, dengan aturan integrasi yang menyelesaikan tumpang
tindih di antara mereka. Atribusi lengkap ada di
[`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md).

> A unified AI video production skill: pre-production (script, storyboard,
> art direction, virtual film crew), animated short film pipeline, and
> video prompt engineering (generate, stitch, verify) behind one router.

## Kenapa digabung?

Tiga skill asal sebenarnya mengisi tiga tahap berbeda:

| Tahap | Modul | Isi |
| --- | --- | --- |
| Pra-produksi | `modules/preproduction/` | Konsep, naskah, storyboard, art direction, 6 peran kru virtual, quality gates, compiler untuk model video eksternal |
| Produksi animasi | `modules/animated-short-film/` | Character sheet, story bible, keyframe, mega prompt, VO, assembly sampai MP4 |
| Eksekusi klip | `modules/video-prompt/` | Template prompt enam bagian, generate, stitching multi-segmen, verifikasi frame |

`SKILL.md` di root adalah router-nya: proyek sederhana lewat fast-track,
proyek kompleks lewat pipeline lengkap, dan keputusan yang sudah dikunci di
satu tahap dibawa ke tahap berikutnya tanpa ditanyakan ulang.

## Urutan produksi

Untuk film animasi, ketiga modul berjalan berurutan, bukan sendiri-sendiri:

```text
0 Intake
→ 1 Konsep & naskah            (pra-produksi)
→ 2 Storyboard & art direction (pra-produksi)
→ 3 Character sheet & story bible (animasi)
→ 4 Keyframe                   (animasi)
→ 5 Prompt final               (animasi + prompt video)
→ 6 Eksekusi klip / handoff model eksternal (prompt video)
→ 7 Verifikasi frame & retake  (prompt video)
→ 8 VO & audio                 (animasi)
→ 9 Assembly & QC              (animasi + prompt video)
→ 10 Delivery & case card
```

Detail input, output terkunci, dan gate tiap tahap ada di
[`references/production-sequence.md`](references/production-sequence.md).
Fast-track memadatkan tahap 1–2 menjadi brief + beat sheet tanpa melompati
urutannya.

## Penyempurnaan edisi gabungan

- **Router satu pintu** dengan intake singkat dan pemilihan jalur
  fast-track/lengkap, menggantikan tiga entry point yang tumpang tindih.
- **Satu sumber kebenaran per keputusan**: naskah, karakter, dan prompt
  final masing-masing dikunci sekali oleh modul pemilik tahapnya.
- **Urutan yang dikoreksi**: compiler model eksternal berada di tahap
  eksekusi (bukan sesudah generate), dialog lip-sync diputuskan sebelum
  prompt, dan retake kembali ke tahap pemilik masalah.
- **Bahasa mengikuti user** untuk balasan dan dialog, menggantikan default
  bahasa penulis modul asal.
- **Template siap pakai** di `templates/`: brief, storyboard, prompt final,
  QC checklist, case card, dan paket posting siap tayang.
- **Tooling sendiri** di `scripts/`: `scaffold_project.py` membuat struktur
  folder proyek tanpa menimpa file, dan `validate_skill.py` memeriksa
  struktur skill, frontmatter, dan tautan lokal.
- **Versi ramping**: galeri docs, otomasi GitHub, contoh proyek berat, dan
  gambar frame kasus dari repo asal tidak disertakan.

## Format dan jalur

| Jalur | Isi | Kapan dipakai |
| --- | --- | --- |
| Pipeline lengkap | Tahap 0–10: konsep sampai delivery | Film animasi, proyek multi-adegan |
| Fast-track | Brief + scene table + gate terkompresi | Episode serial, revisi cepat |
| Model AI | Prompt, generate, stitching, handoff eksternal | Bila model video tersedia |
| Lokal: stickman | Line art digambar kode, kamera 2D | Cerita/edukasi/horor vertikal |
| Lokal: motion graphics | Kinetic typography, diagram, presenter | Explainer, promo, produk |
| Overlay hidup | Napas/kedip, ambient, foley, prop beringatan | Semua format, agar terasa hidup |

## Showcase

Produksi nyata yang dibuat dengan skill ini — promo motion graphic,
promo stick figure, dan serial horor vertikal yang tayang publik — ada
di [`examples/`](examples/README.md), lengkap dengan poster contoh dan
catatan produksinya. Repo tetap ramping: MP4 besar tidak disimpan di git.

## Cara install

**Jalur tercepat:** minta Muse memasangnya dari URL repo ini:

> "Install skill dari https://github.com/ultraboks/muse-video-production-skill"

**Jalur manual:** clone lalu salin ke direktori skills agent kamu:

```bash
git clone https://github.com/ultraboks/muse-video-production-skill.git
cp -R muse-video-production-skill ~/workspace/custom-skills/muse-video-production
python3 ~/workspace/custom-skills/muse-video-production/scripts/validate_skill.py \
  ~/workspace/custom-skills/muse-video-production
```

Validasi harus mencetak `validasi lolos`. Verifikasi terdeteksi: tanya
Muse skill video apa yang tersedia, atau beri contoh permintaan di bawah
dan pastikan intake berjalan.

**Update:** pull/clone ulang lalu salin lagi, atau minta Muse
meng-update skill ini dari repo. Kustomisasi lokal di folder skill bisa
tertima saat update; simpan penyesuaian pribadi di luar folder skill.

### Prasyarat

| Kebutuhan | Untuk jalur | Wajib? |
| --- | --- | --- |
| Python 3 | Scaffold, validator, script modul | Ya |
| PyYAML (`pip install -r requirements.txt`) | Script indeks/validasi pra-produksi | Hanya pipeline pra-produksi |
| ffmpeg + ffprobe | Assembly, QC teknis, render lokal | Hanya produksi sampai MP4 |
| Pillow | Render lokal stickman/motion graphics | Hanya cabang lokal |

Fast-track berupa rencana/prompt tidak membutuhkan ffmpeg maupun Pillow.

## Cara pakai

Lalu minta seperti biasa, contoh:

- "Buatkan episode horor vertikal 80 detik, cliffhanger di akhir."
- "Saya mau buat film animasi pendek 60 detik, 9:16, bahasa Indonesia."
- "Rancang storyboard iklan produk 30 detik gaya Apple."
- "Buatkan prompt video untuk adegan ini, lalu sambung jadi 30 detik."
- "Siapkan paket handoff storyboard ini untuk Google Flow."
- "/stickman cerita pos ronda, 60 detik."
- "/motion cara kerja fitur ini, 30 detik."
- "/hidup tambahkan ke episode ini biar terasa hidup."

Untuk proyek sederhana agent memakai fast-track; untuk proyek multi-adegan
atau brand film agent memakai pipeline pra-produksi lengkap.

## Struktur

```text
muse-video-production-skill/
├── SKILL.md                  # Router gabungan (entry point)
├── CHANGELOG.md              # Riwayat versi
├── requirements.txt          # Dependensi Python opsional
├── references/
│   ├── production-sequence.md # Urutan tahap 0–10 + gate
│   ├── fast-track.md         # Jalur ringan episode/video pendek
│   └── quality-gates.md      # Gate, asset gate, QC tiga lapis
├── templates/                # Brief, scene table, asset checklist, QC, dll.
├── docs/PANDUAN.md           # Panduan Bahasa Indonesia
├── examples/                 # Showcase: poster + catatan produksi nyata
├── scripts/                  # Scaffold proyek + validasi skill
├── modules/
│   ├── preproduction/        # Virtual film crew + compiler eksternal
│   ├── animated-short-film/  # Pipeline animasi ide → MP4
│   ├── video-prompt/         # Prompt → generate → stitch → verify
│   └── local-production/     # Render lokal: stickman, motion graphics
├── THIRD_PARTY_NOTICES.md    # Atribusi proyek asal
└── LICENSE                   # MIT
```

## Catatan

- Skill ini menyiapkan rencana, prompt, dan paket handoff; generate video
  memakai tool/model yang tersedia di agent kamu.
- Eksekusi model berbayar dan publikasi tetap butuh persetujuanmu.
- Face lock dan kemiripan referensi tidak dijanjikan; verifikasi frame dan
  cek audio akhir adalah bagian dari workflow.

## Kredit dan lisensi

Terinspirasi oleh dan mengadaptasi empat proyek MIT:

- [LuoJiangYong/muse-video-skill](https://github.com/LuoJiangYong/muse-video-skill)
- [sonlovinbot-team/Muse-animated-short-film](https://github.com/sonlovinbot-team/Muse-animated-short-film)
- [masonmosen/muse-video-prompt-skill](https://github.com/masonmosen/muse-video-prompt-skill)
- [bungrahman/muse-video-skills](https://github.com/bungrahman/muse-video-skills) — fondasi kualitas, format stickman, motion graphics, dan overlay hidup lokal

Detail penulis, commit asal, dan perubahan ada di
[`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md). Lisensi proyek ini MIT;
lihat [`LICENSE`](LICENSE).
