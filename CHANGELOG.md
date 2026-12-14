# Changelog

Semua perubahan penting skill ini dicatat di sini. Format mengikuti
[Keep a Changelog](https://keepachangelog.com/id/1.1.0/); versi mengikuti
Semantic Versioning.

## [Belum dirilis]

### Ditambahkan

- Kontrak output dan cabang eksekusi di root `SKILL.md`: output inti
  skill adalah naskah, storyboard, dan keyframe; setelah ketiganya
  selesai agent wajib menanyakan cabang eksekusi — prompt eksternal
  (paket produksi lengkap + prompt per klip + estimasi biaya) atau
  generate langsung oleh Muse (video dibuat memakai skill pendukung
  terpasang di bawah arahan skill ini).

- Issue 12: `references/model-matrix.md` — matriks kemampuan dan kisaran
  biaya per klip untuk Muse Video, Google Flow/Veo 3.1, Kling, Seedance,
  Wan, Hailuo, dan render lokal, diverifikasi 2026-12-13 dengan sumber;
  aturan verifikasi ulang 90 hari dan rumus estimasi biaya (klip ×
  biaya/klip + retake 30%) yang wajib disetujui di gate G4 sebelum
  eksekusi berbayar.

- Issue 5 dan 7 tuntas: mode gated didefinisikan eksplisit di root
  (pemicu naik mode, lima gate terpetakan ke tahap 0–10, generate
  berbayar tidak sebelum gate prompt & biaya disetujui) dengan format
  intake berkode umum (rekomendasi ter-cek, jawaban kode atau "gas");
  template `templates/POSTING_PACKAGE.md` untuk delivery paket posting
  siap tayang (judul hook, caption persis, hashtag, subtitle .srt,
  lisensi musik, catatan QC, persetujuan jadwal).

- `skill.yaml` deskriptor skill custom (nama, judul, deskripsi, kategori)
  di samping `SKILL.md`; tanpa file ini indeks pencarian skill hanya
  menampilkan judul. Eval routing run ulang: kasus 1, 2, 3, 4, 6 kini
  hasil pencarian teratas.
- Issue 10 tuntas: metadata, skema, dan seluruh script diterjemahkan;
  validator lolos mode `--strict-cjk` (sisa aksara Mandarin hanya pola
  deteksi prompt lama dan kata terlarang di validator).
- Issue 11: pustaka kasus pra-produksi dikurasi dari 38 menjadi 12 kasus
  lintas tipe/scene (sisanya tersedia di repo upstream), 12 kasus dan
  template diterjemahkan, indeks diregenerasi berbahasa Indonesia.
- Issue 10 tahap 2: seluruh referensi kerja non-kasus (peran kru,
  compiler model, pustaka scene, media, pipeline, channel, referensi
  video-prompt, template aset) diterjemahkan ke Bahasa Indonesia.
- Issue 10 tahap 1: `MODULE.md` dan `CONSTITUTION.md` modul pra-produksi
  dan video-prompt serta README video-prompt diterjemahkan ke Bahasa
  Indonesia.
- Jejak personal penulis upstream (nama dan path lokal) dibersihkan dari
  modul pra-produksi; validator kini juga melarangnya.
- Eval routing `evals/routing-cases.md`: 10 prompt uji emas fast-track,
  pipeline lengkap, handoff eksternal, retake, dan cabang lokal.
- Validator diperluas: tautan lokal seluruh repo, frontmatter modul,
  kata terlarang nama personal, peringatan progres terjemahan Mandarin,
  dan CI GitHub Actions (`.github/workflows/validate.yml`) dengan smoke
  test scaffold. Dua tautan dokumen rusak warisan upstream diperbaiki.
- Scaffold kode render lokal di `modules/local-production/scaffold/`:
  scene spec JSON (stickman/motion/horror) menjadi MP4 vertikal
  terverifikasi, dengan estimator waktu render, mode preview
  360×640 ≤20 detik, dan contact sheet QC otomatis.

## [0.2.0] - 2026-12-13

### Ditambahkan

- Fondasi kualitas: lima gate persetujuan, gate terkompresi fast-track,
  Asset Gate, dan QC tiga lapis (`references/quality-gates.md`,
  `templates/ASSET_CHECKLIST.md`, `templates/SCENE_TABLE.md`).
- Cabang render lokal `modules/local-production/`: stickman line art,
  motion graphics/kinetic typography, overlay hidup (living world), dan
  pola render PIL/ffmpeg — adaptasi MIT dari bungrahman/muse-video-skills.
- Showcase produksi nyata di `examples/` dengan poster SVG, panduan
  Bahasa Indonesia `docs/PANDUAN.md`, dan hasil validasi tiga produksi
  uji di `docs/VALIDASI.md`.
- Perintah pintas router `/stickman`, `/motion`, `/hidup`.
- `requirements.txt` dan tabel prasyarat per jalur di README.
- Jalur install satu perintah (minta Muse install dari URL repo),
  langkah verifikasi, dan cara update di README.

### Diubah

- Deskripsi skill dan routing mencakup cabang lokal dan overlay hidup.
- Validator mewajibkan file gate/modul lokal/docs/examples dan memeriksa
  tautan di `docs/` serta `examples/`.

### Diperbaiki

- Sisa nama personal dari adaptasi awal dibersihkan; skill eksternal
  opsional dinyatakan eksplisit di root `SKILL.md`.

## [0.1.0] - 2026-12-12

### Ditambahkan

- Rilis awal: router Bahasa Indonesia satu pintu dengan fast-track dan
  pipeline tahap 0–10, menggabungkan modul pra-produksi, film animasi
  pendek, dan prompt video dari tiga proyek MIT.
- Template brief/storyboard/prompt/QC/case card dan script
  `scaffold_project.py` + `validate_skill.py`.
