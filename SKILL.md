---
name: "muse_video_production"
version: "0.2.0"
description: "Unified AI video production skill: pre-production (idea, script, storyboard, art direction, virtual film crew), animated short film pipeline, and video prompt engineering (generate, multi-segment stitching, frame verification). Gunakan untuk urutan produksi film animasi, pra-produksi video, naskah, storyboard, character sheet, keyframe, film animasi pendek, serial horor/misteri, episode horor vertikal cliffhanger, iklan video, handoff storyboard model eksternal (Google Flow, Kling, Veo), prompt video AI, generate video, menyambung klip, konsistensi karakter, verifikasi frame, gate persetujuan, mode gated, intake berkode, asset gate, QC video tiga lapis, paket posting siap tayang, matriks model dan estimasi biaya generate, video stickman/stick figure lokal, motion graphics/kinetic typography lokal, animasi karakter 2D rapi/halus berbasis aset sprite sheet dan rig, dan overlay hidup/living world tanpa generate AI."
---

# Muse Video Production

Skill gabungan untuk membawa ide video dari konsep sampai file final, tanpa
memaksa semua proyek melewati pipeline terpanjang. Pilih jalur paling ringan
yang tetap menjaga kualitas, lalu naikkan kompleksitas hanya bila proyeknya
memang membutuhkan.

## Bahasa dan aturan utama

1. Balas dalam bahasa yang dipakai user. Bila user berbahasa Indonesia,
   gunakan Bahasa Indonesia santai kecuali diminta lain.
2. Bahasa, aksen, dan gaya dialog mengikuti permintaan proyek. Jangan
   menerapkan default bahasa dari penulis modul upstream.
3. Aturan di file ini menang atas aturan modul bila ada konflik. Instruksi
   user dan aturan keselamatan sistem tetap yang tertinggi.
4. Jangan menjanjikan *face lock*, kemiripan referensi, sinkronisasi bibir,
   atau hasil audio yang tidak bisa diverifikasi.
5. Jangan menjalankan model berbayar, API eksternal, atau publikasi tanpa
   persetujuan user untuk tindakan dan biayanya. Menyiapkan prompt/paket
   handoff tidak sama dengan mengeksekusinya.
6. Jangan menyimpan kredensial, token, atau data pribadi di project state,
   prompt pack, atau repo.

## Intake singkat

Ambil dari permintaan user dulu; tanyakan hanya yang belum jelas dan
memengaruhi hasil:

- tujuan/platform dan penonton;
- durasi target;
- rasio aspek (mis. 9:16, 16:9, 1:1);
- bahasa dialog/narasi;
- gaya visual dan referensi;
- apakah output akhirnya cukup berupa rencana/prompt, atau harus sampai MP4.

Untuk proyek sederhana, nyatakan asumsi yang masuk akal dan lanjut. Untuk
film animasi dari nol, durasi + bahasa + rasio aspek wajib dikunci sebelum
produksi; bila user sudah menyebutkannya, jangan tanyakan ulang.

## Kontrak output dan cabang eksekusi (wajib)

Skill ini **bukan mesin render**. Ia sutradara/pipeline: output intinya
adalah keputusan produksi yang bisa dieksekusi siapa pun. Setiap proyek
wajib menghasilkan, sebelum eksekusi apa pun:

1. **Naskah** — logline, beat per adegan, dialog/VO persis.
2. **Storyboard** — shot list per adegan/klip: visual, kamera, lighting,
   audio, durasi, plus gambar storyboard/keyframe bila formatnya visual.
3. **Keyframe** — K1..K(N+1) satu rasio terkunci; frame akhir adegan N
   menjadi frame awal adegan N+1.

Setelah naskah + storyboard + keyframe selesai (gate G3 pada mode gated;
titik persetujuan pertama pada fast-track), **wajib tanyakan cabang
eksekusinya sebelum memberikan hasil akhir** — kecuali user sudah
memilihnya di permintaan awal:

> "Mau dibuatkan prompt untuk generate eksternal, atau generate langsung
> oleh Muse?"

- **Cabang A — Prompt eksternal.** Output akhir adalah paket produksi
  lengkap siap eksekusi di model/platform eksternal (Google Flow/Veo,
  Kling, Seedance, Wan, Hailuo, agent lain): `PROJECT_BRIEF.md`,
  naskah, `STORYBOARD.md`, keyframe/referensi visual, `PROMPTS.md`
  (prompt final per klip dalam format model tujuan, urutan referensi,
  negative prompt, parameter), estimasi biaya dari
  `references/model-matrix.md`, instruksi stitching dan verifikasi
  frame, serta checklist QC. Agent tidak mengeksekusi generate berbayar
  di cabang ini; user yang menjalankan paketnya, atau menyetujui
  eksekusi terpisah.
- **Cabang B — Generate langsung oleh Muse.** Agent langsung membuat
  videonya berdasarkan naskah, storyboard, dan keyframe yang sama,
  memakai skill pendukung yang terpasang di lingkungan user (mis.
  video-motion-craft untuk eksekusi motion/editing, motion-design untuk
  prinsip timing/easing, nb3-live2d-studio untuk rig Live2D,
  video-podcast-maker untuk format podcast, local render
  stickman/motion/rig dari modul `local-production`). Bila generate
  video native tidak tersedia di akun/region user, katakan terus terang
  dan eksekusi lewat jalur lokal/skill pendukung — jangan mengklaim
  hasil lokal sebagai generate native. Output cabang ini: MP4 final +
  preview + cover + paket posting, dengan QC tiga lapis.

Jangan melompat ke eksekusi sebelum cabang dipilih, dan jangan
menyerahkan prompt lepas tanpa paketnya di cabang A, atau storyboard
tanpa video di cabang B.

## Dua mode: fast-track dan gated

- **Fast-track (default)** untuk proyek sederhana: episode serial, video
  pendek satu ide, revisi cepat. Gate dipadatkan jadi dua titik
  persetujuan; Asset Gate dan QC final tetap tidak boleh dilewati.
- **Gated** untuk proyek yang butuh titik kontrol formal sebelum biaya
  atau waktu besar dikeluarkan. Naik ke mode gated bila salah satu
  terpenuhi: durasi target di atas ±90 detik, lebih dari 6 adegan/klip,
  ada generate model eksternal berbayar, proyek klien/berbayar, atau user
  memintanya secara eksplisit. Proyek sederhana tidak dipaksa gated.

Mode gated memakai lima gate berurutan, terpetakan ke tahap 0–10. User
menjawab **APPROVE**, **REVISE**, atau **REGENERATE**; pekerjaan tahap
berikutnya tidak dimulai sebelum gate lolos, dan REVISE/REGENERATE
mengulang gate yang sama.

| Gate | Isi paket | Tahap |
| --- | --- | --- |
| G1 Brief & konsep | Brief, logline, durasi/rasio/bahasa/gaya terkunci | 0–1 |
| G2 Naskah & storyboard | Naskah, beat, shot list, art direction | 1–2 |
| G3 Karakter & keyframe | Character sheet, keyframe, **gambar storyboard** (bukan hanya tabel), `ASSET_CHECKLIST.md` bersih | 3–4 |
| G4 Prompt final & estimasi biaya | Prompt/spesifikasi render per segmen + estimasi biaya | 5 |
| G5 QC final & delivery | MP4 final, QC tiga lapis, paket posting | 7–10 |

Aturan keras mode gated: **generate berbayar tidak pernah dimulai
sebelum G4 disetujui**, termasuk estimasi biayanya (jumlah klip × biaya
per klip + anggaran retake 30%, dari `references/model-matrix.md`).
Setiap rekomendasi model eksternal menyebut tanggal verifikasi baris
matriksnya; baris lebih tua dari 90 hari diverifikasi ulang dulu.
Detail gate ada di `references/quality-gates.md`.

### Intake berkode

Untuk pilihan yang berulang, tawarkan checklist berkode dengan
rekomendasi agent ter-cek (✓) lebih dulu. User cukup menjawab kode
singkat seperti `1A 2B 3D`, atau **"gas"** untuk menerima semua
rekomendasi. Jawaban bahasa natural tetap diterima; kode hanya jalan
pintas, dan yang tidak disebut memakai rekomendasi.

```text
1) FORMAT   — 1A ✓ Vertikal 9:16   1B Horizontal 16:9   1C Kotak 1:1
2) DURASI   — 2A ±30 detik   2B ✓ ±60 detik   2C ±90 detik
3) GAYA     — 3A ✓ <rekomendasi>   3B <alternatif>
4) SUARA    — 4A ✓ Narasi   4B Dialog   4C Tanpa VO
5) OUTPUT   — 5A Rencana/prompt saja   5B ✓ Sampai MP4 + paket posting
```

Modul lokal punya varian intake berkode yang lebih spesifik (stickman,
motion graphics); format umumnya sama.

## Routing modul

Path relatif di dalam sebuah modul diselesaikan relatif terhadap folder modul
itu, bukan root skill ini.

| Kebutuhan | Modul utama | File yang dibaca |
| --- | --- | --- |
| Pra-produksi lengkap: konsep, naskah, storyboard, art direction, virtual crew, quality gates, compiler model eksternal | `modules/preproduction/` | `MODULE.md`, lalu references yang relevan saja |
| Film animasi pendek dari ide sampai MP4: character sheet, story bible, keyframe, mega prompt, VO, assembly | `modules/animated-short-film/` | `MODULE.md`, lalu references per tahap |
| Prompt video, generate klip, stitching multi-segmen, konsistensi, verifikasi frame | `modules/video-prompt/` | `MODULE.md`, lalu references yang relevan saja |
| Episode serial sederhana/harian, iklan pendek, atau revisi cepat | Jalur fast-track di bawah | `references/fast-track.md` |
| Gate persetujuan, asset gate, QC tiga lapis | Fondasi kualitas | `references/quality-gates.md` |
| Pilihan model eksternal, kemampuan, harga, estimasi biaya | Matriks model | `references/model-matrix.md` |
| Video stickman/stick figure dirakit lokal dengan kode | `modules/local-production/` | `MODULE.md`, lalu `stickman.md` dan `render-patterns.md` |
| Motion graphics, kinetic typography, explainer/promo lokal | `modules/local-production/` | `MODULE.md`, lalu `motion-graphics.md` dan `render-patterns.md` |
| Animasi karakter 2D rapi/halus berbasis aset dan rig | `modules/local-production/` | `MODULE.md`, lalu `character-rig.md` dan `render-patterns.md` |
| Video terasa hidup, overlay living world, ambient, foley | `modules/local-production/` | `hidup-overlay.md` bersama format host-nya |

Jangan memuat semua references sekaligus. Baca modul yang dipilih, lalu buka
reference tahap yang sedang dikerjakan.

Perintah pintas yang dikenali router:

- `/stickman <judul>` → `modules/local-production/stickman.md`
- `/motion <judul>` → `modules/local-production/motion-graphics.md`
- `/rig <judul>` → `modules/local-production/character-rig.md`
- `/hidup` → `modules/local-production/hidup-overlay.md` bersama format host

## Skill terkait (opsional)

Modul video-prompt menyebut dua skill eksternal dari upstream:
`cinematic-shot-design` (desain shot sebelum generate) dan
`ai-director-video-review` (review sesudah generate). Keduanya **opsional
dan tidak disertakan di repo ini**; skill ini berjalan penuh tanpanya.
Gunakan hanya bila memang terpasang di lingkungan user.

Pada cabang generate langsung, skill pendukung yang terpasang dipakai
sebagai kru eksekusi di bawah arahan skill ini — contohnya
`video-motion-craft` (motion/editing), `motion-design` (prinsip
timing/easing), `nb3-live2d-studio` (rig Live2D), dan
`video-podcast-maker` (format podcast). Skill ini tetap memegang
naskah, storyboard, keyframe, gate, dan QC; skill pendukung tidak
mengambil alih keputusan produksi.

## Jalur fast-track (default untuk proyek sederhana)

Gunakan untuk episode serial, video pendek satu ide, atau kebutuhan cepat:

1. Kunci brief satu paragraf: hook, konflik/aturan, payoff/cliffhanger,
   durasi, rasio, bahasa, gaya.
2. Buat beat sheet ringkas per adegan/klip. Satu klip generate umumnya
   sekitar 10 detik; jumlah klip = durasi target dibagi durasi klip,
   dibulatkan ke atas.
3. Kunci karakter dan visual: deskripsi karakter yang dipakai verbatim,
   palet, pencahayaan, dan **aspect ratio lock** untuk semua referensi.
4. Tulis prompt per klip dengan struktur modul video-prompt: durasi/rasio,
   karakter, setting, beat bertimestamp, kamera, audio/dialog, batasan.
5. Tanyakan cabang eksekusi (prompt eksternal atau generate langsung
   oleh Muse; lihat Kontrak output), lalu generate atau siapkan paket
   handoff lengkap sesuai pilihan. Jaga kontinuitas: frame akhir klip N
   menjadi acuan frame awal klip N+1 bila formatnya bersambung.
6. Verifikasi frame tiap klip sebelum assembly. Catat yang sesuai prompt,
   yang meleset, dan yang harus dicek user (audio, lip-sync, detail gerak).
7. Assembly: normalisasi resolusi/fps, sambung klip, mix VO/musik/SFX,
   subtitle bila diminta, lalu verifikasi file final dengan ffprobe.

Detailnya ada di `references/fast-track.md`.

## Urutan produksi film animasi (jalur lengkap)

Tiga modul berjalan berurutan sebagai satu pipeline, bukan tiga pipeline
terpisah. Detail input/output/gate tiap tahap ada di
`references/production-sequence.md`.

0. **Intake** (router) — kunci durasi, rasio, bahasa, platform, gaya.
1. **Konsep & naskah** (pra-produksi) — logline, struktur, beat, arah suara.
2. **Storyboard & art direction** (pra-produksi) — shot list, palet,
   lighting, referensi gaya.
3. **Character sheet & story bible** (animasi) — kunci karakter verbatim
   dan aturan kontinuitas di dalam dunia visual tahap 2.
4. **Keyframe** (animasi) — K1..K(N+1), semua satu rasio; frame akhir
   adegan N menjadi frame awal adegan N+1.
5. **Prompt final** (animasi + prompt video) — mega prompt per klip ditulis
   dalam format enam bagian modul prompt video.
6. **Eksekusi klip** (prompt video / produksi lokal) — cabang dipilih
   user setelah keyframe (lihat Kontrak output): prompt eksternal atau
   generate langsung oleh Muse.
   Cabang model AI: generate per segmen, atau kompilasi paket handoff
   untuk model eksternal (Seedance/Kling/Wan/Hailuo/Google Flow/agent
   lain) memakai compiler modul pra-produksi; eksekusi berbayar hanya
   setelah persetujuan user. Cabang lokal: render dengan kode memakai
   modul `local-production` (stickman line art dan format lokal lain)
   bila model AI tidak tersedia atau hasil harus terkendali persis.
7. **Verifikasi & retake** (prompt video) — ambil frame, cek karakter/
   rasio/aksi/kontinuitas. Masalah kembali ke tahap pemiliknya: karakter
   ke tahap 3–4, aksi/kamera ke tahap 5, sambungan ke tahap 9.
8. **VO & audio** (animasi) — VO narator, musik, SFX, timing. Dialog yang
   harus lip-sync sudah diputuskan di tahap 1–5 dan masuk prompt, bukan
   ditambahkan di sini.
9. **Assembly** (animasi + prompt video) — normalisasi, stitching, mix,
   subtitle, verifikasi ffprobe.
10. **Delivery & pelajaran** (router) — paket posting siap tayang
    (`templates/POSTING_PACKAGE.md`: MP4 final, cover, 2–3 opsi judul
    hook, caption persis, hashtag, subtitle .srt bila ada dialog/VO,
    lisensi musik, catatan QC), lalu case card untuk proyek berikutnya.
    Delivery bukan file lepas; user tinggal menyetujui dan memposting.

Untuk video non-animasi, tahap 3–4 diganti kunci subjek/produk dan
referensi visual, urutan lainnya sama. Untuk proyek sederhana, tahap 1–2
dipadatkan menjadi brief + beat sheet (lihat fast-track); urutannya tidak
dilompati.

## Kontrak handoff antar-tahap

Setiap tahap menyerahkan artefak yang bisa dipakai tahap berikutnya tanpa
menebak ulang:

- `PROJECT_BRIEF.md` — tujuan, durasi, rasio, bahasa, gaya, batasan.
- `STORY.md` / naskah — logline, karakter, beat per adegan, dialog/VO.
- `STORYBOARD.md` — shot list: visual, kamera, lighting, audio, durasi.
- `PROMPTS.md` — prompt final per klip beserta urutan referensi.
- `project-state.json` — opsional, untuk pipeline pra-produksi lengkap.
- Folder output berisi klip per segmen, frame verifikasi, audio, dan MP4
  final. Pertahankan file segmen walau versi sambungan sudah jadi.

Template siap pakai ada di `templates/` (brief, storyboard, prompt, QC,
case card, paket posting). Untuk membuat struktur folder proyek baru tanpa menimpa file
yang sudah ada, jalankan `scripts/scaffold_project.py <folder-proyek>`.

## Quality gates

Detail lengkap ada di `references/quality-gates.md`.

- **Mode gated memakai lima gate:** brief & konsep, naskah & storyboard,
  karakter & keyframe, prompt final & estimasi biaya, QC final &
  delivery. User menjawab APPROVE, REVISE, atau REGENERATE; pekerjaan
  tahap berikutnya tidak dimulai sebelum gate lolos, dan generate
  berbayar tidak dimulai sebelum gate prompt & biaya disetujui.
- **Fast-track memakai gate terkompresi** dalam dua titik persetujuan,
  tetapi Asset Gate dan QC final tidak boleh dilewati.
- **Asset Gate:** sebelum render, semua aset wajib terdaftar di
  `ASSET_CHECKLIST.md`, berstatus ada, dan aset baru terverifikasi
  still-nya. Render tidak dimulai selama ada aset wajib yang belum ada.
- **QC tiga lapis, tidak digabung:** cek teknis (ffprobe), cek visual
  (frame dilihat), cek tontonan (ritme dan kejelasan sebagai penonton).
- **Audio:** bila agent tidak bisa mendengar hasil akhir, tandai audio,
  aksen, dan lip-sync sebagai perlu verifikasi user.

## Atribusi

Skill ini menggabungkan dan mengadaptasi empat proyek MIT. Lihat
`THIRD_PARTY_NOTICES.md` untuk penulis, repo asal, commit, dan perubahan
yang dilakukan.
