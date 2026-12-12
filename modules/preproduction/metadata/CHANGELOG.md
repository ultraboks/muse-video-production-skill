# Changelog — Catatan Perubahan Versi

> Mencatat motivasi, isi, cakupan dampak, dan panduan migrasi setiap perubahan.
> Perbarui file ini setiap kali git commit melibatkan perubahan substantif.
> Format: `## [version] — YYYY-MM-DD`

---

## [0.37.3] — 2026-12-09

### Umpan balik produksi nyata Google Flow S01 1080p: instruksi dialog tanpa pertanyaan balik yang dapat disalin sekali klik + penagihan presisi 3 poin/detik

**Latar belakang**: S01 di Google Flow (`Omni 1.2 Flash`) melalui "gambar storyboard + kartu karakter Flow `Tokoh Utama Teh Oolong`" menggunakan reference-to-video dan berhasil dalam sekali percobaan (`1920×1080, 24fps, 9.96 Mbps, AAC 48kHz` stereo, 4 detik benar-benar memotong 12 poin dan dilengkapi `1080p telah ditingkatkan ke definisi tinggi`), tetapi menempelkan Prompt bahasa Inggris murni secara langsung akan memicu asisten Flow berulang kali menanyakan mode dan parameter.

**Perubahan**:
- `scripts/export_handoff.py` & `scripts/export_html.py` (v0.6.1) & `assets/templates/export/script-compilation.html`: menambahkan `build_flow_chat_prompt()`, di Tab 3 konsol pengiriman dan kartu operasi Markdown secara default menyediakan **"📋 Salin instruksi dialog Flow"** (secara otomatis merangkai mode, Omni 1.2 Flash, penguncian komposisi gambar pertama, durasi, rasio, 720p, jumlah generasi 1 buah + Prompt bahasa Inggris, tempelkan ke kotak dialog Flow lalu langsung tekan Enter tanpa memicu pertanyaan balik), dan mempertahankan tombol **"📋 Salin Prompt bahasa Inggris murni saja"**; sekaligus memperbaiki validasi batas total 3 gambar lampiran Flow (gambar storyboard + maksimal 2 referensi karakter/produk).
- `references/compilers/google-flow-veo.md` & `references/channels/studio-runbook.md`: menuliskan kesimpulan validasi hasil nyata S01 (penagihan presisi `3 Credits/s`, fidelitas komposisi Reference-to-Video hampir 1:1 + pengikatan kartu karakter, unduhan dilengkapi `1080p telah ditingkatkan ke definisi tinggi`, konfirmasi pertama dapat mengklik "Setujui selalu di proyek").
- `README.md` / `README.en.md` / `docs/preview/peach-oolong-wonderland/`: menyinkronkan versi dan konsol pratinjau daring.

---

## [0.37.2] — 2026-12-09

### Penulisan kembali aturan pengujian nyata Google Flow Web (`google-flow-veo` naik ke `measured`)

**Latar belakang**: Saat menghubungkan Google Flow di browser untuk proyek nyata "Satu Suapan Terjatuh ke Negeri Ajaib Aroma Persik", pengujian nyata mengonfirmasi 3 batasan keras yang berbeda dari asumsi di atas kertas (sandbox Web murni tidak dapat langsung membaca path disk lokal, model default telah ditingkatkan ke `Omni 1.2 Flash` yang hanya mendukung native 720p/360p sehingga memerlukan upscaling 1080p di antarmuka, "image-to-video frame pertama" dan "reference-to-video" saling eksklusif).

**Perubahan**:
- `references/compilers/google-flow-veo.md` & `references/compilers/INDEX.md`: `adapter_status` naik ke `measured` (menandai jalur Flow Web telah diuji nyata / jalur Veo API merupakan verifikasi dokumentasi); melengkapi pengenal model `google-flow-omni1.2-flash` / `gemini-omni-1.2-flash` dan item resolusi `360p`; mematenkan alur kerja teruji tiga langkah "Step 0 seret massal ke pustaka → prioritaskan image-to-video satu gambar frame pertama murni (hasil 720p + upscaling 1080p) → shot yang bergeser beralih ke reference-to-video sebagai cadangan".
- `references/channels/studio-runbook.md`, `assets/templates/export/script-compilation.html`, `scripts/export_html.py`, `scripts/export_handoff.py`: di Step 0 kartu operasi Web memberikan petunjuk memilih semua `frames/` secara massal lalu menyeretnya ke kanvas/pustaka Flow, dan pada kartu yang sekaligus memiliki Start Frame dan Ingredients secara otomatis menampilkan petunjuk saluran eksklusif Flow dan upscaling.
- `README.md` & `README.en.md` & `docs/preview/peach-oolong-wonderland/`: menyinkronkan pembaruan status matriks kemampuan dan paket pratinjau interaktif daring.

---

## [0.37.1] — 2026-12-09

### Peningkatan umpan balik pengujian nyata: adaptor model pembuatan gambar (Seedream 5.5 + Google Nano Banana) & keterkaitan real-time dua arah Konsol Pengiriman × Papan Storyboard

**Latar belakang**: Dalam pengujian nyata proyek riil Google Flow (Veo 3.1), model pembuatan gambar utama terbaru (Volcano Engine Seedream 5.5 dan Google Nano Banana) telah divalidasi, sekaligus ditemukan 4 titik sakit UX praktis pada konsol pengiriman interaktif Phase 7.5 dan papan storyboard (kurang penghitungan referensi aset, kurang path output lokal lengkap dan penyalinan, kurang keterkaitan dua arah konsol dan papan storyboard serta papan storyboard `{{else}}` memiliki Bug bingkai placeholder berulang, kurang penyalinan sekali klik satu set lengkap yang mencakup semua gambar referensi/gambar storyboard/path output/Prompt).

**Perubahan**:
- **Pembaruan adaptasi model pembuatan gambar (didorong pengujian nyata)**:
  - `references/image-gen-routing.md`, `references/media/image-gen-guide.md`, `references/volcano-engine-integration.md`: memperbarui model pembuatan gambar utama default Volcano Engine menjadi **Seedream 5.5** (`doubao-seedream-5-5-261028`, teruji mendukung `--size 2560x1440`, output PNG lossless `ark-gen.png` dan penerusan langsung path multi-gambar referensi, mempertahankan penurunan ke 5.0-lite/4.5); menambahkan berkas teruji **Google Nano Banana** (`image-generator` bawaan Antigravity / Gemini API `gemini-nano-banana-2.1`), mendukung penataan kemasan berbahasa Mandarin dengan fidelitas tinggi dan output aset tanpa watermark, serta merangkum alur kerja teruji campuran "aset jangkar Nano Banana + frame pertama multi-referensi massal Seedream 5.5".
- **Keterkaitan dua arah Konsol Pengiriman × papan storyboard 3×3 dan peningkatan penyalinan sekali klik (`export_html.py v0.6.0`)**:
  - `scripts/export_html.py`: memperbaiki Bug pemisahan `_fill_item()` dan mesin template tingkat atas `{{#if}}...{{else}}...{{/if}}` (menghilangkan masalah papan storyboard yang sudah memiliki gambar tetapi masih me-render berulang blok placeholder `🎬 Menunggu dibuat` / `⏳ Menunggu ditinjau`); menambahkan penemuan otomatis HTML saudara di direktori yang sama dan tautan jangkar dua arah (`storyboard.html#panel-N` ↔ `compilation-console-*.html#shot-S0N` / `#studio-S0N`); menambahkan lencana penghitungan referensi aset, penghitungan path/direktori output lokal lengkap, serta pembuatan payload penyalinan sekali klik tingkat film penuh (`master-bundle-md` / `all-paths-txt`) dan tingkat shot tunggal (`shot-pack-*` / `studio-pack-*`).
  - `scripts/export_handoff.py`: menambahkan `infer_output_root()` / `resolve_output_dir()`, memperbaiki risiko penyambungan bersarang kedua `renders/renders` ketika `model_compilation.output_root` sudah mengandung `renders`; `build_studio_runbook_markdown()` secara sinkron melengkapi statistik referensi aset global, direktori akar output video, dan path output lengkap per shot.
  - `assets/templates/export/script-compilation.html` & `assets/templates/export/script-storyboard.html`: menambahkan navigasi lompat timbal balik di bagian atas, lencana statistik aset global, penyalinan sekali klik direktori akar output, tombol penyalinan sekali klik paket eksekusi lengkap film penuh dan daftar semua path, tombol penyalinan satu set lengkap shot tunggal, thumbnail Start Frame / Ingredients kartu Google Flow dan tombol penyalinan path terpisah, strip pratinjau storyboard, serta sinkronisasi real-time lintas halaman status hasil video berdasarkan `localStorage` (`muse_video_done::<title>`).

**Validasi**: `python -m compileall -q scripts`, `python scripts/build_index.py --check --deps --quiet`, `python scripts/validate_compilation.py` semuanya lulus; mengekspor ulang HTML proyek 9 shot untuk memeriksa 0 placeholder yang belum diganti, 0 bingkai placeholder berulang, 0 anomali path bersarang.

---

## [0.37.0] — 2026-12-08

### Peningkatan kompiler hilir: arsitektur ortogonal tiga lapis (dialek multi-model × tiga wahana pengiriman utama + konsol interaktif penyalinan sekali klik)

**Latar belakang**: Kompiler Phase 7.5 asli serta Schema dan template HTML terikat mendalam pada Seedance 2.0 (enum nilai tunggal, hardcode `arkcli_command` / 5 slot / 6 segmen / CNY), sulit diperluas ke ekosistem video beragam seperti Seedance 2.5, Sand.ai MAGI-2, Kling, Alibaba Tongyi Wanxiang Wan, MiniMax Hailuo, Google Flow/Veo 3.1, juga tidak dapat secara otomatis mengeluarkan kartu operasi meja kerja web Google Flow dan surat tugas per adegan penyalinan sekali klik untuk Agent eksekusi umum seperti WorkBuddy.

**Perubahan**:
- **Dekopling Schema & metadata field (100% kompatibel ke belakang)**:
  - `assets/schemas/project-state.json` & `metadata/fields.yaml`: `model_compilation.target_model` diubah menjadi string bebas; menambahkan `provider`, `delivery_channel` (`api_bundle` / `studio_runbook` / `agent_handoff`), `adapter_status`, `project_root`, `batch_groups`, penyimpanan multi-target `compilations`; `shots[]` melonggarkan batasan `duration` / `resolution` serta menambahkan `panel_ids`, `shot_intent`, `prompt_mode` (`motion_first` / `full_visual`), `sub_model`, `negative_prompt`, `camera_control`, `ordered_assets`, `execution`, `cost_estimate`; `file_registry` menambahkan pemetaan kredensial jarak jauh multi-platform `remote_refs`. Field lama `arkcli_command` / `estimated_tokens` / `estimated_cost_cny` seluruhnya dipertahankan dengan kompatibilitas pembacaan jalur ganda.
- **Pemecahan kompiler sesuai kebutuhan (pusat ramping + 7 adaptor + 3 wahana)**:
  - `references/model-compiler.md` direstrukturisasi menjadi pusat ramping (IR semantik umum + perutean pemilihan model/wahana + pintu masuk validasi deterministik);
  - `references/compilers/` (menambah 9 file): `_TEMPLATE.md`, `INDEX.md` (dibuat otomatis), `seedance.md` (2.0 & 2.5), `sand-magi2.md` (native `/v2/generations` + `/v1/assets` + endpoint kompatibel Ark), `kling.md` (2.5/3.0/Omni/4.0 + JSON `camera_control`), `alibaba-wan.md` (sub-perutean otomatis I2V/R2V Wan 2.6/2.7+ + label `characterN` + Multi-Shot), `minimax-hailuo.md` (15 tabel gerakan kamera kurung siku resmi + validasi keras 1080P=6 detik + pemisahan S2V), `google-flow-veo.md` (jalur ganda kartu operasi Flow Web + SDK Veo 3.1), `generic-agent.md` (mematenkan aturan teruji WorkBuddy yang mengutamakan gerakan + saluran prioritas);
  - `references/channels/` (menambah 3 file): `api-bundle.md`, `studio-runbook.md`, `agent-handoff.md`.
- **Rantai alat deterministik & konsol pengiriman interaktif**:
  - `scripts/validate_compilation.py` (baru): membaca batas kemampuan Frontmatter YAML adaptor, menjalankan validasi keberadaan path disk lokal, batasan keras durasi/resolusi/rasio/slot, konflik audio native, sintaks JSON, dan dry-run pemasangan subtitle;
  - `scripts/export_handoff.py` (baru): secara deterministik membuat paket tugas Markdown per adegan/film penuh WorkBuddy dengan path absolut mesin ini yang lengkap, kartu operasi Google Flow Web, dan daftar proyek API;
  - `scripts/export_html.py` (v0.5.0) + `assets/templates/export/script-compilation.html`: ditingkatkan menjadi konsol pengiriman interaktif satu file tanpa dependensi (peralihan Tab tiga tampilan, penulisan ulang real-time path akar mesin ini global, tombol penyalinan sekali klik Prompt/path/API/surat tugas satu adegan penuh, escape label XML yang benar, centang kemajuan `localStorage`);
  - `scripts/build_index.py` (v0.2.0) + `scripts/inventory.py`: secara otomatis memvalidasi dan membuat `references/compilers/INDEX.md`, menambahkan kategori `compiler` / `channel`.
- **Sinkronisasi pipeline dan dokumentasi**: memperbarui `references/pipelines/default.md`, `references/downstream-integration.md`, `references/media/tool-matrix.md`, `CONSTITUTION.md`, `SKILL.md`.

**Validasi**: tiga pemeriksaan CI (`compileall` / `build_index.py --check --deps` / meta-schema JSON Schema + validasi semua contoh) + pemeriksaan `SKILL.md` ≤3000 karakter + validasi ujung ke ujung proyek nyata `guangdong-slipper` dan ekspor tiga wahana + kasus validasi sintesis multi-target (MAGI-2 / MiniMax / Wan / Kling / Google Flow) semuanya lulus.

**Migrasi**: proyek Seedance 2.0 yang sudah ada tanpa kerusakan, dapat langsung menjalankan `validate_compilation.py`, `export_html.py --compilation`, dan `export_handoff.py` yang baru.

---

## [0.36.7] — 2026-09-30

### Penyesuaian tata letak README: hasil teruji didahulukan

**Latar belakang**: Pengguna meminta "Hasil Teruji" (hasil film jadi) disesuaikan sebelum "Pengujian Proyek" (tangkapan layar proses pembuatan)——film jadi diprioritaskan, lihat hasil terlebih dahulu.

**Perubahan**:
- `README.md` / `README.en.md`: bagian "Hasil Teruji / Rendered Shots" dipindahkan ke sebelum bagian "Pengujian Proyek / Project Showcase"; baris versi diperbarui

**Cakupan dampak**: 2 file (penyesuaian urutan bagian kedua README, tidak termasuk matriks versi).

**Validasi**: pemeriksaan ulang urutan simpul (film jadi → pengujian → alur kerja) · build_index 0/0 · EOL 0 MIXED · pemeriksaan ulang raw daring menyertai push.

**Migrasi**: Tidak ada.

---
## [0.36.6] — 2026-09-30

### Peluncuran hasil teruji: 3 segmen shot render (loop GIF inline + pemutaran MP4 daring)

**Latar belakang**: Pengguna memilih 3 segmen shot render teruji (proyek total me-render 13 shot) → README menambahkan tampilan "Hasil Teruji" (disetujui pengguna: skema GIF inline + klik untuk melihat film asli).

**Perubahan**:
- `docs/preview/guangdong-slipper/renders/` (baru): 3 segmen MP4 film asli disalin langsung tanpa transkode (s1/shot_p3 · s2/shot_p5 · s3/shot_p10, total ≈12MB); pemutaran daring Pages (S2/S3 mengandung stereo)
- `docs/images/renders-0{1,2,3}-*.gif` (menambah 3 buah): pratinjau GIF 600px / 10fps / 128 warna (total ≈9.7MB, loop otomatis)
- `README.md` / `README.en.md`: menambahkan bagian "Hasil Teruji / Rendered Shots" (GIF inline + klik → MP4); baris versi diperbarui
- `.gitignore`: pengecualian `!docs/**/*.mp4` (pengabaian global `*.mp4` adalah desain yang sudah ada)

**Cakupan dampak**: 12 file (menambah 6 = MP4 ×3 + GIF ×3; mengubah 6 = kedua README / .gitignore / SKILL / CONSTITUTION / CHANGELOG, tidak termasuk entri ini).

**Validasi**: pemeriksaan visual GIF (pengambilan frame tanpa pita warna / mosaik; dithering terkendali) · byte salinan langsung MP4 identik · pemutaran daring dan pemeriksaan ulang tautan (6 tautan) · build_index 0/0 · EOL 0 MIXED.

**Migrasi**: Tidak ada.

---
## [0.36.5] — 2026-09-30

### Peluncuran tabel bedah film: pratinjau daring halaman pembedahan Phase 1 + README 06 ditingkatkan dapat diklik

**Latar belakang**: Analisis bedah film Phase 1 juga menghasilkan HTML lengkap (`shotlist_v1.html`)——diluncurkan dengan perlakuan yang sama seperti 01–04 "gambar = tangkapan layar halaman + klik untuk membuka halaman lengkap" (keputusan pengguna: skema A).

**Perubahan**:
- `docs/preview/guangdong-slipper/reference/` (paket pratinjau baru): `shotlist_v1.html` + 80 frame (dikemas secara presisi menurut referensi halaman, 2.97MB); mandiri, tanpa dependensi eksternal
- `docs/images/gallery-06-reference-deconstruction.jpg`: gambar galeri 06 diganti menjadi tangkapan layar tabel bedah film (1239×1495; judul + penjelasan pembedahan + bagian 1 lengkap)
- `README.md` / `README.en.md`: baris 06 diubah menjadi "gambar → tautan halaman lengkap tabel bedah film" (sama seperti 01–04); pengantar diubah menjadi "klik 01–04, 06"; baris versi diperbarui

**Cakupan dampak**: 87 file (menambah 81 = paket pratinjau reference; mengubah 6 = kedua README / penggantian gambar 06 / SKILL / CONSTITUTION / CHANGELOG, tidak termasuk entri ini).

**Validasi**: paket pratinjau tabel bedah film render lokal 80/80 termuat penuh tanpa kerusakan · pemindaian privasi clean (html tanpa path mesin ini) · build_index 0 errors / 0 dead links · EOL 0 MIXED · tautan Pages diperiksa ulang menyertai push (shotlist + gallery-06).

**Migrasi**: Tidak ada.

---
## [0.36.4] — 2026-09-30

### Galeri pengujian proyek: tangkapan layar nyata README (satu kolom) + pratinjau daring GitHub Pages

**Latar belakang**: Setelah satu pengujian lengkap (guangdong-slipper "Memfilmkan Sandal Guangdong Menjadi Film Iklan Barang Mewah" rantai penuh iklan studio 90 detik) galeri dicairkan——keputusan pengguna (①6 gambar ②tata letak satu kolom ③skema B pratinjau daring paling lengkap); README ditingkatkan dari teks murni menjadi galeri nyata + halaman produk lengkap yang dapat dibuka dengan klik.

**Perubahan**:
- `docs/images/` (menambah 6 tangkapan layar nyata · lebar 1185px): ikhtisar storyboard / bagian tengah storyboard / pratinjau kompilasi (keadaan S01 terbuka) / naskah sastra (halaman judul+adegan 1) / sampul film jadi (gabungan vertikal+horizontal) / pembedahan video referensi (susunan frame bedah film)
- `docs/preview/guangdong-slipper/` (menambah paket pratinjau daring mandiri): halaman storyboard + pratinjau kompilasi (akordeon details native) + naskah sastra + 24 frame terkompresi (1200px / q5) + poster referensi; penulisan ulang referensi salinan HTML (.png→.jpg)
- `README.md` / `README.en.md`: menambahkan bagian galeri satu kolom "Pengujian Proyek" (6 gambar + keterangan gambar + 01–04 klik pratinjau daring) + pendaftaran baris docs/ di pohon direktori + pembaruan baris versi
- `.nojekyll` (baru): keluaran statis langsung Pages (melewati pemrosesan render md oleh Jekyll)
- `.gitignore`: pengecualian daftar putih gambar docs/ (`!docs/**/*.png` / `!docs/**/*.jpg`, mengikuti konvensi pengecualian assets/examples / cases/assets yang sudah ada)
- `CONSTITUTION.md`: pendaftaran docs/ di pohon direktori + catatan akhir versi v0.36.4

**Cakupan dampak**: 41 file (menambah 35 = docs 34 + .nojekyll; mengubah 6 = kedua README / CONSTITUTION / SKILL / CHANGELOG / .gitignore, tidak termasuk entri ini).

**Validasi**: pengujian nyata render lokal paket pratinjau (storyboard 19/19 · pratinjau kompilasi 51/51 gambar termuat penuh tanpa kerusakan · accordion 19 grup normal) · pemindaian privasi (tiga HTML tanpa path mesin ini) · build_index 0 errors / 0 dead links · EOL 0 MIXED · Pages diaktifkan menyertai push dan tautan diperiksa ulang.

**Migrasi**: Tidak ada.

---
## [0.36.3] — 2026-09-29

### Gerbang kualitas repositori: GitHub Actions CI (sintaks / indeks / kontrak)

**Latar belakang**: Pelengkapan gerbang kualitas repositori publik (disetujui pengguna 2026-09-29, paket 3)—— sebelumnya pemeriksaan bergantung pada eksekusi manual sesi lokal; setelah CI daring, setiap push / PR divalidasi otomatis.

**Perubahan**:
- `.github/workflows/quality-gate.yml` (baru): Python 3.11 —— ① pemeriksaan sintaks semua skrip (compileall) ② build_index --check --deps (gerbang tautan mati) ③ validasi kontrak proyek contoh × schema (Draft 2020-12 termasuk pemeriksaan mandiri meta-schema; dependensi pyyaml + jsonschema)
- `README.md` / `README.en.md`: pendaftaran baris CI di pohon direktori
- `CONSTITUTION.md`: pendaftaran .github/workflows/ di pohon direktori + catatan akhir versi

**Cakupan dampak**: 4 file (3 diubah + 1 baru, tidak termasuk entri ini dan matriks versi).

**Validasi**: dry-run lokal tiga langkah semuanya lulus (compileall ✓ / build_index 0 errors 0 dead links ✓ / kontrak 2 contoh 0 errors + meta-schema OK ✓) · parsing YAML ✓ · run pertama CI diperiksa ulang melalui gh run ✓

**Migrasi**: Tidak ada (murni penambahan infrastruktur).

---
## [0.36.2] — 2026-09-29

### Penutupan tampilan repositori: penulisan ulang README dwibahasa Mandarin-Inggris + MIT LICENSE + pembaruan deskripsi repositori

**Latar belakang**: Penyegaran tampilan repositori publik (disetujui pengguna 2026-09-29——galeri batch terpisah, About menggunakan naskah versi penyesuaian). README membeku pada v0.8.1 (standar lama 54 file / 16 kasus / 7 fase + hantu registry.yaml); repositori tanpa LICENSE (GitHub menilai NULL) dan versi bahasa Inggris; deskripsi repositori berformat lama (bukan konvensi keluarga "Mandarin｜English").

**Perubahan**:
- `README.md`: penulisan ulang menyeluruh (kerangka 13 bagian)——pembaruan standar 38 kasus / 6 peran / 8+1 fase / 4 format ekspor; penempatan Agent Skills umum (beradaptasi dengan AI Agent apa pun, Hermes hanya contoh); menambahkan bagian keluaran / gerbang / pemeriksaan mandiri pengembangan / ucapan terima kasih / lisensi
- `README.en.md` (baru): versi bahasa Inggris struktur sama + tautan bahasa timbal balik
- `LICENSE` (baru): MIT © 2026 Jiang Yong Luo
- `CONSTITUTION.md`: pendaftaran dua baris README.en.md / LICENSE di pohon direktori + catatan akhir versi
- GitHub About: pembaruan description (naskah Mandarin｜English versi penyesuaian)

**Cakupan dampak**: 5 file (penulisan ulang README + penambahan README.en + penambahan LICENSE + CONSTITUTION + matriks versi).

**Validasi**: pemeriksaan tautan timbal balik dua arah ✓ · pemeriksaan tautan mati tautan relatif ✓ · pemeriksaan git grep MIT (tidak ada tempat ketiga) ✓ · EOL dipertahankan ✓ · build_index --check --deps 0/0 ✓ · description gh dibaca kembali ✓

**Migrasi**: Tidak ada (murni lapisan dokumentasi; skrip / schema / pipeline tanpa perubahan).

---
## [0.36.1] — 2026-09-29

### Pelunasan utang D2: pemeriksaan lunak pengikatan subtitle validate_state (pelengkap kaki ketiga mitigasi B-3)

**Latar belakang**: Temuan baru pemindaian utang putaran F——tiga mitigasi laporan evaluasi §2.3 B-3 (yatim pemasangan) di antaranya "pemeriksaan lunak validate_state" belum diimplementasikan (batch F2 tidak menyentuh validate_state.py). Keputusan D2:a——melengkapi: mencerminkan pola check_first_frame_registry, pemeriksaan lunak tidak memblokir Phase 7.

**Perubahan**:
- `scripts/validate_state.py`: menambahkan `check_subtitle_bindings` (pemeriksaan lunak Phase 7——① panel_id menggantung (tanpa panel storyboard yang sesuai) → peringatan; ② penghitungan entri belum terikat tanpa panel_id → peringatan; keduanya tidak memblokir) +menghubungkannya ke `validate()` item ke-8

**Cakupan dampak**: 1 file +48/−0 baris (tidak termasuk entri ini dan matriks versi).

**Validasi**: uji unit 6 kasus (kosong / tanpa subtitle / menggantung / belum terikat / normal / campuran) semuanya PASS + asersi isi ✓ · regresi dua proyek phase 2–7 konsisten dengan baseline (wes-cat P7 mempertahankan 1 peringatan yang sudah ada, guangzhou 0, pemeriksaan subtitle nol peringatan baru) ✓ · salinan injeksi (pengikatan ada) nol peringatan baru ✓ · py_compile ✓ · build_index --check --deps 0/0 ✓ · EOL dipertahankan (LF) ✓

**Migrasi**: Tidak ada perubahan yang merusak (murni penambahan pemeriksaan lunak; perilaku proyek tanpa subtitle tidak berubah).

---

## [0.36.0] — 2026-09-29

### Pelunasan utang D1: penyelarasan data contoh × enum schema — perluasan additive storyboard[].layout (didorong pemindaian)

**Latar belakang**: Temuan baru pemindaian utang putaran F (interval b01acf6..3ed32cc + seluruh repositori)——dua proyek contoh `assets/examples/` masing-masing 4 tempat `storyboard[].layout` menggunakan `extreme-wide` / `extreme-close-up` / `medium-close-up`, melampaui enum minimal (wide / close-up / medium / detail / establishing); standar validasi sebelumnya (dua proyek) belum mencakup contoh. Keputusan D1:a——memperluas enum secara additive menurut nilai teruji (produk pengajaran contoh tidak disentuh).

**Perubahan**:
- `assets/schemas/project-state.json`: enum `storyboard[].layout` additive +3 nilai (extreme-wide / extreme-close-up / medium-close-up) + catatan description (gerbang pembuatan hanya bergantung pada wide / establishing)

**Cakupan dampak**: 1 file +1/−1 baris (tidak termasuk entri ini dan matriks versi).

**Validasi**: meta-schema (Draft 2020-12) ✓ · jsonschema empat standar——wes-cat 0/0 · guangzhou 0/0 (dipertahankan) · sci-fi-short 4→0 · studio-ad-full 4→0 (hanya item perbaikan, nol penambahan) ✓ · build_index --check --deps 0/0 ✓ · EOL dipertahankan (LF) ✓

**Migrasi**: Tidak ada —— pelonggaran enum (additive), data yang sudah ada nol dampak.

---

## [0.35.1] — 2026-09-29

### F3.1: Pengisian kembali parameter adaptasi audio — verifikasi dokumentasi resmi (kelanjutan kebutuhan C)

**Latar belakang**: Saat pengiriman v0.35.0 dua bagian adaptasi berstatus "📄 rancangan"; pengguna menyediakan tautan dokumentasi resmi (pembuatan musik MiniMax / pembuatan audio HTTP Volcano DoubaoVoice) → mengisi kembali parameter menurut dokumentasi. Belum diuji nyata (ditingkatkan menjadi ✅ setelah uji coba khusus).

**Perubahan**:
- **audio-gen-routing.md**:
  - §Adaptasi: MiniMax Music 3.0——endpoint `POST https://api.minimax.cn/v1/music_generation`, keluarga model `music-3.0` (Token Plan / berbayar, RPM 120), tabel parameter `prompt` (≤2000) / `lyrics` (label struktur; wajib untuk non-musik murni ≤3500) / `is_instrumental` / `lyrics_optimizer` / `audio_setting` (44100 · 256000 · mp3) / `output_format` (hex / url 24 jam) + contoh pemanggilan resmi; **memuat pengumuman ketersediaan** (sejak 2026-08-20 antarmuka berbayar tidak dibuka untuk pengguna baru, antarmuka gratis dihentikan——alternatif: produk MiniMax Audio / model sumber terbuka `MiniMax-Music3` (HF / ModelScope))
  - §Adaptasi: sulih suara (TTS)——pembuatan audio Volcano DoubaoVoice: endpoint `POST https://openspeech.bytedance.com/api/v3/tts/create`, autentikasi `X-Api-Key`, `seed-audio-1.0` (16 bahasa + kontrol garis waktu), tiga mode `text_prompt` (teks murni / audio referensi `@AudioN`≤3 / gambar referensi≤1), `audio_config` (format / sample_rate / speech_rate / loudness_rate / pitch_rate / cap waktu tingkat kata `enable_subtitle`), sekali ≤120 detik, field watermark dan informasi pembuatan konten + saran pemetaan dengan `sound.narration` (perincian khusus)
  - §Pemilihan rute audio: menambahkan paragraf "Petunjuk ketersediaan musik"
- **downstream-integration.md**: pembaruan dua baris MiniMax / Volcano Ark (termasuk peringatan ketersediaan dan alternatif sumber terbuka)

**Cakupan dampak**: 2 file + matriks versi.

**Validasi**: pengambilan dua sumber dokumentasi resmi berhasil (saluran render r.jina.ai, MiniMax 8.1KB / Volcano 7.8KB) ✓ · EOL dipertahankan ✓ · build_index 0/0 ✓

**Migrasi**: Tidak ada (pembaruan isi dokumentasi, tanpa perubahan schema / pipeline).

---

## [0.35.0] — 2026-09-29

### Batch F3: Musik latar dan sulih suara video — rute opsional + dekopling (kebutuhan C)

**Latar belakang**: Keputusan tiga kebutuhan baru grup C——pertanyaan rute di akhir Phase 5 (C1); registry file trek audio + daftar audio_gen (C2); membuat baru audio-gen-routing.md (C3); batas eksekusi = hanya instruksi kompilasi + panduan pertanyaan setelah kompilasi; musik batch pertama beradaptasi dengan MiniMax Music 3.0; sulih suara direncanakan Volcano Ark·belum diuji sementara (C4); pengobjekan sound.narration (C5); pencerminan aturan pertanyaan + baris lisensi komersial (C6); pergeseran penamaan sound diperbaiki menyertai batch (D1).

**Perubahan**:
- **Menambahkan `references/audio-gen-routing.md`**: §Pemilihan rute audio (R1 native / R2 external / R3 none / R4 mixed) + §Penanganan model yang belum beradaptasi + §Aturan pendaftaran trek audio + §Adaptasi: MiniMax Music 3.0 (📄 rancangan·menunggu khusus) + §Adaptasi: sulih suara (rencana Volcano Ark) + petunjuk lisensi komersial
- schema: tingkat atas `audio_gen` (route / music{target_model, brief, segments} / voice{target_tool, params, lines} / sfx{sources} / _meta); objek `sound.narration` (8 parameter); enum `file_registry.asset.asset_type` + `audio`
- fields.yaml: audio_gen ×4 + sound.narration + pendaftaran tambahan 3 item sound (music_refs / narration_language / silence_usage) + pembaruan deskripsi file_registry.asset
- default.md: perbaikan penamaan baris keluaran Phase 5 + langkah 3b (pertanyaan rute audio); masukan/keluaran Phase 7.5 + langkah 4h + langkah 7b (panduan model audio)
- sound-designer.md: perbaikan penamaan posisi keluaran + sfx_notes + catatan pengobjekan template narasi + kemampuan brief pembuatan audio
- tool-matrix.md / CONSTITUTION (pohon direktori + garis bingkai aliran data): perbaikan pergeseran penamaan + audio-gen-routing masuk pohon
- reference-image-over-text.md: tabel protokol aset + baris aset audio
- model-compiler.md: tabel masukan + §Kompilasi audio (percabangan + disiplin penyelarasan trek)
- validate_state.py: pemeriksaan aset mendukung tipe/prefiks `audio`
- script-storyboard.html + export_html.py: area desain suara (music / refs / narration / silence / sfx / rute; proyek tanpa suara disembunyikan otomatis)

**Cakupan dampak**: 13 file (12 diubah + 1 baru) +317/−15 (tidak termasuk entri ini dan matriks versi).

**Validasi**: meta-schema ✓ · dua proyek 0/0 ✓ · parsing 79 path fields (sisa 1 bersifat desain) ✓ · EOL 0 MIXED ✓ · py_compile ×2 ✓ · unit pemeriksaan aset audio 1/1 ✓ · **smoke render** (dua keadaan ada/tanpa suara: area suara tampil-sembunyi dengan benar, 0 kebocoran placeholder) ✓ · build_index 0/0 ✓

**Migrasi**: Tidak ada perubahan yang merusak (semuanya additive); penamaan dokumen suara diselaraskan dengan implementasi (nama dokumen lama sfx_map / silence_strategy / reference_tracks dihapus——data lama proyek uji tidak dimigrasi, mengikuti jalur ganda deprecated).

---

## [0.34.0] — 2026-09-29

### Batch F2: Naskah subtitle video — lapisan dekopling + keterkaitan storyboard (kebutuhan B)

**Latar belakang**: Keputusan tiga kebutuhan baru grup B——dekopling tingkat atas `subtitles[]` (B1); pengiriman hilir = spec kompilasi + tampilan (B2, SRT opsional berikutnya); panel sebagai pemasangan utama + kompatibilitas scene (B3); set minimal atribut serif/sans · bottom/top/center · zh/en/bilingual (B4); sumber naskah turunan dialogue sebagai default + design/narration opsional + dimasukkan ke peninjauan (B5).

**Perubahan**:
- schema: menambahkan tingkat atas `subtitles[]` (optional)——subtitle_id / panel_id (pemasangan utama) / scene_id / text_zh / text_en / language_mode / font_family / position / source / timing_note / speaker; `model_compilation.subtitles[]` (spec penggabungan subtitle: garis waktu nominal + gaya + style_note)
- fields.yaml: mendaftarkan `subtitles` + `model_compilation.subtitles` (version_added 0.34.0)
- default.md: baris keluaran Phase 4 + langkah 1b (Writer menurunkan/menulis manual subtitle) + pemeriksaan subtitle peninjauan; baris masukan/keluaran Phase 6 + langkah 2b (pengikatan panel); naskah gerbang konfirmasi Phase 7 mencakup subtitle; masukan/keluaran Phase 7.5 + langkah 4g + pemeriksaan langkah 8
- script-storyboard.html + export_html.py: kartu menambahkan baris subtitle `_subtitles` (`build_subtitle_line`: teks / bahasa·keluarga font·posisi; entri belum terikat dilewati)
- script-compilation.html: kartu shot menambahkan blok "Subtitle (spec burn-in)"
- model-compiler.md: menambahkan §Spec penggabungan subtitle (disiplin: **subtitle tidak masuk video prompt**; peringatan yatim pemasangan; SRT opsional berikutnya)
- verification-checklist.md: tiga pemeriksaan subtitle (menggantung / konsistensi dialogue / pencocokan dwibahasa)

**Cakupan dampak**: 8 file +161/−11 (tidak termasuk entri ini dan matriks versi).

**Validasi**: meta-schema ✓ · dua proyek 0/0 ✓ · parsing 71 path fields (sisa 1 bersifat desain) ✓ · EOL 0 MIXED ✓ · py_compile ✓ · **smoke render** (injeksi subtitle uji: kartu storyboard + blok pratinjau kompilasi ter-render dengan benar, entri belum terikat dilewati) ✓ · build_index 0/0 ✓

**Migrasi**: Tidak ada perubahan yang merusak (semuanya additive; perilaku proyek tanpa subtitle tidak berubah).

---

## [0.33.0] — 2026-09-29

### Batch F1: Pengasetan produk gambar referensi/pembuatan gambar (kebutuhan A)

**Latar belakang**: 18 titik keputusan evaluasi tiga kebutuhan baru seluruhnya memperoleh keputusan (2026-09-29); F1 = kebutuhan A "manajemen pengasetan gambar referensi dan pembuatan gambar storyboard"——enum asset_type terpisah (character / product / key_shot / prop (cadangan)) + gerbang pembuatan aset + penamaan char_ / prod_ / shot_ / prop_.

**Perubahan**:
- schema: entri `file_registry` menambahkan tiga kunci `asset` (semuanya optional additive)——`asset_type` (character citra tokoh kunci / product subjek produk / key_shot storyboard kunci (termasuk adegan dan properti) / prop properti kunci (cadangan); enum terpisah, dapat diperluas), `asset_id` (prefiks char_ / prod_ / shot_ / prop_), `is_canonical` (penanda gambar representatif, setiap aset maksimal 1; prioritas karakter: foto asli pengguna > gambar hasil pembuatan)
- fields.yaml: mendaftarkan `file_registry.asset` (version_added 0.33.0)
- default.md: Phase 3.5 menambahkan langkah 0.5 "Gerbang pembuatan aset" (daftar kandidat → keputusan pengguna "apakah membuat + cakupan"); langkah 3 melengkapi bentuk pengasetan tiga tampilan; menambahkan 3b gambar aset produk; langkah 3.5 melengkapi pendaftaran `asset` dan aturan canonical; langkah 5b Phase 6 melengkapi kunci `asset` key_shot (`shot_p<panel_id>`)
- image-gen-routing.md: aturan injeksi melengkapi baris aset produk/properti; penulisan kembali pendaftaran melengkapi tiga kunci asset
- model-compiler.md: slot 5 P4 melengkapi parsing properti canonical; pemetaan referensi multimodal melengkapi baris protokol aset
- reference-image-over-text.md: menambahkan §Protokol referensi aset (tabel empat jenis aset + prioritas canonical + parsing fallback jalur ganda)
- validate_state.py: menambahkan pemeriksaan lunak Phase 7 `check_asset_registry` (legalitas enum / konsistensi prefiks / keunikan canonical; tidak memblokir)

**Kompatibilitas jalur ganda**: Entri tanpa kunci `asset` di-parsing menurut konvensi penamaan yang sudah ada (perilaku konsisten dengan v0.32.x); penamaan lama (cat_ref dll.) nol kerusakan.

**Cakupan dampak**: 7 file +121/−9 (tidak termasuk entri ini dan matriks versi).

**Validasi**: meta-schema (Draft 2020-12) ✓ · dua proyek wes-cat 0/0, guangzhou 0/0 ✓ · parsing 69 path fields (hanya `_meta_per_section` yang bersifat desain) ✓ · EOL konvensi setiap file dipertahankan 0 MIXED ✓ · py_compile ✓ · smoke validate_state Phase 7 + contoh positif pemeriksaan aset 4/4 ✓ · build_index --check --deps 0/0 ✓

**Migrasi**: Tidak ada perubahan yang merusak (semuanya additive).

---

## [0.32.1] — 2026-09-29

### Batch pelunasan utang E: Kelompok celah segmen script Schema + konsistensi dokumentasi (didorong pemindaian)

**Latar belakang**: Pemindaian utang baseline v0.32.0 (buku besar §11.14)——setelah 8 peninjauan independen + pemeriksaan satu per satu enam item terbuka handoff + audit commit v0.31.0..v0.32.0 (12 peninjauan semuanya lulus), dua batch disetujui untuk dilaksanakan (E1/E2); penyegaran README, pengujian nyata saluran lokal sisi video, peningkatan build_index G5 tidak disetujui (mempertahankan keadaan saat ini).

**E1 — Pelengkapan kekurangan Schema (kelompok celah sisa kelas T1)**:
- `assets/schemas/project-state.json`:
  - `script.character_bible[]` melengkapi definisi lengkap (character_id / name / identity{archetype, personality, background, motivation, flaw, role_arc} / voice{speech_style, pace, catchphrase, vocal_quality})——template definisi identitas karakter § writer.md + struktur teruji dua proyek
  - `script.synopsis`, `script.scenes[].summary / emotional_curve / narrative_function` melengkapi definisi (menurut pengujian nyata)
  - `vfx.transitions[].to_scene` → `["integer", "null"]` (transisi penutup tanpa adegan target; data lama guangzhou 1→0 loop tertutup)
- `metadata/fields.yaml`: mendaftarkan baru 4 item (synopsis / summary / emotional_curve / narrative_function; version_added=0.2.0 nilai bukti nyata) + catatan vfx.transitions

**E2 — Konsistensi dokumentasi (7 file 17 tempat)**:
- Standar jumlah fase disatukan "8 fase + 1 cadangan" 6 tempat (judul default.md / komentar direktori CONSTITUTION / fast-track 2 tempat / dua README examples)
- `narrative_structure` → `structure` (konsisten tiga pihak dengan schema/fields.yaml/data teruji) 4 tempat: garis bingkai aliran data CONSTITUTION / default.md 2 tempat / writer.md
- Penyelarasan redaksi 2 tempat: `slug/setting/summary` → `scene_title/location/summary` (default.md + garis bingkai CONSTITUTION, panjang garis bingkai dipertahankan sama)
- `volcano-engine-integration.md` diselaraskan dengan pengujian nyata D0 7 tempat: contoh @ → bentuk `first:URL` / tabel flag penandaan bug @ / bagian Workaround melengkapi pembaruan pengujian nyata 2026-09-29 (sisi gambar `ref:file://D:/` dipatenkan, sisi video belum diuji nyata) / nama model telanjang 3 tempat melengkapi nomor versi

**Belum ditangani (tidak disetujui/dipertahankan)**: Penyegaran README (pembekuan v0.8.1 N1); pengujian nyata saluran lokal sisi video; peningkatan build_index G5; pengecualian karakter SKILL.md dipertahankan (≈3,754 karakter); 180 peringatan kemiripan teknik dipertahankan.

**Cakupan dampak**: 9 file (E1 2 file +75/−2; E2 7 file +19/−17; tidak termasuk entri ini).

**Validasi (semuanya pengujian nyata)**: meta-schema (Draft 2020-12) ✓ · validasi jsonschema dua proyek wes-cat 0/0, guangzhou 1→0 ✓ · parsing 68 path fields.yaml (sisa 1 bersifat desain `_meta_per_section`) ✓ · EOL setiap file dipertahankan menurut konvensi yang sudah ada (0 MIXED) ✓ · build_index --check --deps 0/0 ✓ · pemindaian sisa kembali nol (kecuali item yang dipertahankan README/CHANGELOG) ✓

**Migrasi**: Tidak ada perubahan yang merusak (semuanya additive; to_scene null adalah pelonggaran tipe).

---

## [0.32.0] — 2026-09-29

### Batch D: Perutean model pembuatan gambar (dekopling) + gambar referensi langsung terhubung pembuatan gambar + produk pembuatan gambar masuk rantai kompilasi

**Latar belakang**: Setelah batch C masih ada dua rantai terputus——①gambar referensi tidak dapat diinjeksikan ke model pembuatan gambar (pembuatan gambar storyboard); ②produk pembuatan gambar (moodboard / gambar storyboard) tidak dapat masuk rantai kompilasi untuk memberi makan model video. Keputusan pengguna: **dekopling** (tidak mengunci Seedream; mencerminkan perutean §Pemilihan model sisi video; biarkan pengguna memilih model pembuatan gambar terlebih dahulu; skill tanpa parameter memeriksa dokumentasi model).

**Baru**:
- `references/image-gen-routing.md`: pusat perutean dan adaptasi model pembuatan gambar——proses pemilihan (mencerminkan model-compiler §Pemilihan model) + bagian adaptasi ("Adaptasi: Seedream" ✅ dipatenkan pengujian nyata 2026-09-29; "Adaptasi: ComfyUI" 📄 rangkuman) + aturan injeksi gambar referensi + penanganan model yang belum beradaptasi (membaca dokumentasi resmi) + panduan perluasan
- Tingkat atas Project State `image_gen` (optional): titik pendaratan pemilihan model pembuatan gambar (`target_model` string bebas, tanpa enum)
- `storyboard[].refs_used` (optional): penelusuran masukan pembuatan panel
- `model_compilation.shots[].panel_id` (optional): kunci parsing first_frame_ref

**Diubah**:
- `references/pipelines/default.md`: Phase 3.5 menambahkan langkah 0 (pemilihan model pembuatan gambar) + pembuatan menginjeksi gambar referensi + pendaftaran produk langkah 3.5; langkah 4 Phase 3 diubah; langkah 5 Phase 6 injeksi + menambahkan pendaftaran 5b (tindakan atomik); aturan cakupan opsi C Phase 7; penunjuk parsing langkah 4f Phase 7.5; dependensi lintas fase melengkapi baris
- `references/model-compiler.md`: §Pemetaan referensi multimodal (aturan parsing first_frame_ref + klarifikasi pembagian kerja first_frame / reference_image) + pembaruan tabel masukan / tabel label / tabel 5 slot + daftar dry-run +2
- `scripts/validate_state.py`: pemeriksaan lunak Phase 7——panel yang sudah dibuat tetapi belum terdaftar → WARNING (tidak memblokir)
- `scripts/export_html.py` (v0.4.1) + `assets/templates/export/script-compilation.html`: perluasan pemetaan referensi multimodal pratinjau kompilasi (baris frame pertama / frame terakhir + penanda belum terdaftar)
- `SKILL.md` / `CONSTITUTION.md` / `metadata/fields.yaml` / `references/media/image-gen-guide.md` / `references/downstream-integration.md`: perutean masuk pohon + pendaftaran field + tautan silang + matriks versi

**Pematenan pengujian nyata D0 (2026-09-29, Windows / arkcli v1.0.1)**:
- **Saluran**: `--input 'ref:file://D:/<path garis miring>'` (dua garis miring + huruf drive) ✅ pengujian nyata lulus (referensi tunggal / ganda); seluruh seri `@path` ✗ (invalid port, v1.0.1 belum diperbaiki); tiga garis miring `file:///` ✗; `data:` ✗
- **Parameter**: Seedream 4.5 `--modality image` / `--size 2048x2048` (batas bawah ≈3.69M px) / multi-referensi ✓ / nama keluaran tetap `ark-gen.jpeg` (harus diganti nama) / watermark "Dibuat AI" tidak dapat dihilangkan (`--watermark=false` tidak efektif)
- **Jebakan**: dry-run `validated: true` tidak memeriksa kemampuan jalan nyata (berdasarkan eksekusi nyata); `arkcli docs *` memerlukan ARK_DOCS_MCP_URL (belum dikonfigurasi)
- **Biaya**: 2 gambar uji (dalam anggaran yang disetujui)

**Cakupan dampak**: 12 file (+325/−32, tidak termasuk entri ini).

**Migrasi**: Tidak ada perubahan yang merusak (field baru semuanya optional; proyek lama nol migrasi; ketiadaan first_frame hanya peringatan lunak).

---
## [0.31.0] — 2026-09-28

### Batch C: Rantai referensi gambar referensi + sumber gambar bebas hak cipta + konfirmasi kompilasi + pemilihan model didahulukan

**Latar belakang**: Umpan balik pengujian nyata Kucing Berkeliling Guangzhou (2026-06-30) dan tiga peningkatan utama audit empat putaran (§tujuh-§sebelas)——referensi eksplisit rantai penuh gambar referensi, sumber gambar pemandangan nyata bebas hak cipta, konfirmasi kompilasi Phase 7.5 + pemilihan model didahulukan. Setelah pelunasan utang batch A/B dilaksanakan di atas baseline bersih (keputusan 1-11 seluruhnya terwujud).

**Baru**:
- `assets/schemas/project-state.json`: tingkat atas `file_registry` (optional)——registri gambar referensi seluruh pipeline (file_id / local_path / role / weight / source / credit / origin_url); `model_compilation.file_registry` dipertahankan sebagai path lama (kompatibilitas pembacaan jalur ganda)
- `assets/templates/export/script-compilation.html`: template halaman konfirmasi pratinjau kompilasi (HTML terpisah, skema A)
- `references/free-image-sources.md`: panduan sumber gambar bebas hak cipta——rantai penurunan pencarian (Wikimedia Commons tanpa key → key tingkat sesi Unsplash/Pexels/Pixabay → petunjuk cadangan meminta pengguna melengkapi) + penandaan sumber + disiplin pelokalan unduhan
- `references/reference-image-over-text.md`: sumber otoritatif rantai referensi gambar referensi (registry dipindahkan masuk + menambahkan bagian "Disiplin eksekusi seluruh pipeline": aturan per Phase + aturan deteksi kompiler)

**Diubah**:
- `references/pipelines/default.md`: langkah 7-8 Phase 7.5 diubah (mengekspor HTML pratinjau kompilasi → konfirmasi kedua pengguna); sub-langkah 6.5 Phase 7 (pemilihan model didahulukan); langkah 4.5 Phase 6 (perolehan gambar referensi pemandangan nyata, opsional); langkah 4c Phase 1 (pendaftaran foto referensi); perbaikan flag `--mode` (→ `--storyboard` / `--literary`); perbaikan penomoran ganda "3."
- `references/model-compiler.md`: bagian §Pemilihan model (didahulukan sebelum kompilasi) + parsing jalur ganda file_registry + tabel masukan melengkapi baris
- `references/roles/{art-director,director,dp}.md`: disiplin referensi gambar referensi (langkah 0 / field Vision "Foto referensi" / DP tidak mengulang isi gambar referensi)
- `scripts/export_html.py`: ekspor pratinjau kompilasi `--compilation` (v0.4.0) + perbaikan blok kondisional mesin template (penyarangan `{{#if}}` di dalam each dan if/else tingkat atas——ekspor storyboard / literary sama-sama diuntungkan: kebocoran penanda dan blok kondisional yang tidak berfungsi dihilangkan)
- `scripts/validate_state.py`: WARNING Phase 3——file_registry mengandung gambar referensi karakter (weight≥0.8) tetapi characters belum mereferensikannya (bukan BLOCKING, keputusan 4/B)
- `SKILL.md`: pembaruan empat poin deskripsi pipeline (file_registry / sumber gambar pemandangan nyata / pemilihan model / ekspor pratinjau kompilasi). Catatan: menurut instruksi pengguna 2026-09-28 tidak lagi memaksakan ≤3,000 karakter (efek diprioritaskan), versi ini bersih +174 (pembaruan penanganan G4)
- `metadata/fields.yaml`: pendaftaran file_registry tingkat atas + penandaan jalur ganda baris lama
- `CONSTITUTION.md`: tata letak direktori melengkapi 3 item (script-compilation / free-image-sources / reference-image-over-text)

**Cakupan dampak**: 14 file (+685/−38, tidak termasuk entri ini). Semuanya perubahan kelas additive / perbaikan cacat.

**Migrasi**: Tidak ada perubahan yang merusak. Kompatibilitas pembacaan jalur ganda file_registry (proyek lama `model_compilation.file_registry` nol migrasi; skrip migrasi P0#9 tidak dimasukkan); deklarasi jalur ganda deprecated penamaan lama dipertahankan.

---
## [0.30.4] — 2026-09-28

### Penutupan pelunasan utang Schema + pembersihan sisa tata kelola — pencatatan tambahan batch A · perbaikan kecil N2-N5 · penyelarasan N6 · pelengkapan tata letak

**Latar belakang**: Audit empat putaran mengonfirmasi schema tidak selaras dengan tiga lapisan kode/template/gerbang, tata letak direktori bergeser dari keadaan disk saat ini, sisa penamaan lama berada di 7 dokumen peran/pipeline. Batch A (`9cdc96c`) telah melengkapi 5 definisi tetapi belum masuk log ini; versi ini menyelesaikan seluruh pelunasan utang yang tersisa dan mencatatnya secara tambahan secara terpadu.

**Pencatatan tambahan (batch A, 9cdc96c)**:
- `assets/schemas/project-state.json`: melengkapi 5 definisi——`director_notes.has_characters` (tiga keadaan bool/null), `visual_dev.style_direction`, `palette[].visual_cause` + `visual_dev.visual_cause` (kompatibilitas penulisan ganda), `scene_composition` (subpohon lengkap), `world_building` (definisi toleran)
- `CONSTITUTION.md`: penyelarasan penamaan diagram aliran data + deklarasi deprecated penamaan lama
- `metadata/fields.yaml`: mendaftarkan 3 item (has_characters / style_direction / palette[].visual_cause)

**Diubah (versi ini)**:
- `assets/schemas/project-state.json`: `characters[]` melengkapi struktur rich (character_id / visual_profile / wardrobe / props / silhouette / generation_notes; visual_profile mendukung dua bentuk object karakter tunggal dan array kelompok); `palette[]` melengkapi struktur tingkat adegan (scene_id / scene_title / color_temp / mood / palette bersarang / rationale / reference)——gaya ganda swatch dan tingkat adegan hidup berdampingan
- Penyatuan penamaan lama seluruh repositori (31 tempat / 25 baris / 7 file): `color_palette→palette`, `mood_references→style_refs`, `character_design→characters` (4 tempat subfield `wardrobe.color_palette` dipertahankan)
- `scripts/prompt_assembler.py`: perbaikan pembacaan mati `core_props`——pembacaan, nama kunci keluaran, template fallback seluruhnya disatukan menjadi `key_props` (validasi smoke dua proyek teruji lulus)
- `CONSTITUTION.md`: tata letak direktori melengkapi 10 item (scripts/validate_state.py, metadata/phase_gates.yaml, README.md, references/meta/, cover-design-guide, downstream-integration, model-compiler, volcano-engine-integration, media/case-study-workflow, cases/assets); referensi menggantung car-commercial dijadikan placeholder
- `references/downstream-integration.md`: melengkapi tautan masuk volcano-engine-integration (melengkapi tautan masuk yang hilang)
- `metadata/fields.yaml`: pembaruan deskripsi palette/characters (penandaan gaya ganda) + menghapus blok statistik yang tidak dipelihara

**Cakupan dampak**: 13 file (+118/−48, tidak termasuk entri ini). schema adalah definisi dua bentuk additive, sisanya perubahan tingkat dokumentasi/komentar.

**Migrasi**: Tidak ada perubahan yang merusak. Penamaan lama mempertahankan kompatibilitas pembacaan jalur ganda (deprecated); kontrak keluaran `key_props` melalui pemindaian seluruh repositori dikonfirmasi tanpa kerusakan konsumen.

---

## [0.30.3] — 2026-06-30

### Integrasi hilir pembuatan sampul — melengkapi referensi silang dan deklarasi waktu pemicu

**Latar belakang**: Pembuatan sampul (cover-design-guide) kurang deklarasi eksplisit waktu pemicu, sumber data, dan atribut biaya, dokumen integrasi hilir belum menandai nol biaya.

**Diubah**:
- `references/cover-design-guide.md`: pembaruan kepala file——waktu pemanggilan (langkah 7 setelah gerbang konfirmasi Phase 7 lulus, pengguna secara eksplisit memilih membuat), sumber data (`project.*` / `visual_dev.*` / `storyboard[]`, siap saat konfirmasi Phase 7), tidak bergantung pada `model_compilation` (Phase 7.5)
- `references/downstream-integration.md`: bagian desain sampul menambahkan penjelasan waktu pemicu + penandaan nol biaya
- `references/pipelines/default.md`: opsi sampul langkah 7 Phase 7 menambahkan petunjuk konteks "disarankan dibuat sebelum diterbitkan"
- `SKILL.md`: versi 0.30.2→0.30.3

**Cakupan dampak**: 4 file (+10/−4), murni pelengkapan deklarasi dokumentasi, tanpa perubahan perilaku.

**Migrasi**: Tidak ada perubahan yang merusak.

---

## [0.30.2] — 2026-06-30

### Phase 7 Perbaikan urutan ekspor — ekspor dipindah ke setelah gerbang konfirmasi

**Latar belakang**: Langkah ekspor (tabel teknis storyboard Excel / naskah sastra HTML) semula berada sebelum gerbang konfirmasi Phase 7 (langkah 4), dan tidak secara eksplisit menanyakan format ekspor.

**Perubahan**:
- `references/pipelines/default.md`: langkah ekspor dipindah dari sebelum gerbang konfirmasi ke setelah konfirmasi lolos (langkah 4→langkah 7); secara eksplisit menanyakan pilihan format ekspor kepada pengguna (tabel teknis storyboard Excel / naskah sastra HTML / sampul video); storyboard HTML sudah dibuat di dalam gerbang, tidak diekspor ulang; penomoran langkah diperbarui di seluruh rantai (gerbang 4→5→6→7 ekspor→8 Phase 7.5)
- `SKILL.md`: versi 0.30.1→0.30.2
- `CONSTITUTION.md`: nomor versi disinkronkan

**Cakupan dampak**: 3 file (+30/−12), waktu ekspor dan alur pertanyaan berubah (berlaku mengikuti eksekusi pipeline).

**Migrasi**: Tidak ada perubahan yang merusak.

---

## [0.30.1] — 2026-06-29

### Gerbang konfirmasi Phase 6/7 + reservasi Phase 8

**Latar belakang**: Panggilan image_gen Phase 6 bersifat pasif sebagai "opsional", pengguna bisa melewatkannya; Phase 7 tidak memiliki pos konfirmasi dan langsung mengompilasi; setelah kompilasi tidak ada panduan alat hilir.

**Audit konstitusi**: Ketiga item lolos dengan suara bulat (5/5 prinsip). Phase 8 belum dibangun, hanya direservasi.

**Perubahan**:
- `references/pipelines/default.md`:
  - Phase 6 langkah 5: dari "opsional memanggil image_gen" → secara eksplisit bertanya secara interaktif kepada pengguna, termasuk petunjuk fallback setelah melewati
  - Phase 7 langkah 5-7: menambahkan gerbang konfirmasi storyboard HTML——satu-satunya pos konfirmasi akhir. Empat pilihan (konfirmasi/modifikasi di tempat/regenerasi terarah/rollback penuh) + lolos otomatis dalam 30s
  - Menambahkan reservasi Phase 8 (panduan alat hilir, hanya memandu tidak mengeksekusi, 4 batasan pembangunan)
  - Diagram ringkasan tahap / matriks peran / aturan Loop / dependensi lintas tahap diperbarui secara sinkron
- `SKILL.md`: deskripsi pipeline "8 tahap + 1 reservasi", versi 0.30.0→0.30.1
- `CONSTITUTION.md`: nomor versi disinkronkan

**Rantai kepercayaan**: Gambar referensi dalam storyboard HTML yang dikonfirmasi pengguna → file_id dalam model_compilation → gambar yang digunakan Seedance.

**Cakupan dampak**: 0 file peran, 0 file skrip. Phase 8 belum dibangun.

**Migrasi**: Tidak ada perubahan yang merusak.

---

## [0.30.0] — 2026-06-29

### Lapisan kompilasi model Phase 7.5 — Model Compiler baru

**Latar belakang**: Verifikasi pengujian nyata Seedance 2.0 4K——terdapat jurang format antara Creative Package (untuk dibaca manusia) dan instruksi pemanggilan model (untuk dikonsumsi model). Operasi seperti kompilasi prompt enam bagian, alokasi 5 slot, pengelolaan file_id Files API, konstruksi arkcli --extra-body, dan sebagainya setiap kali harus dilakukan manual, tanpa mekanisme sistematis.

**Audit konstitusi**: Kelima prinsip lolos dengan suara bulat (lihat `references/model-compiler.md` §Pernyataan batasan). Kompiler adalah konsumen hanya-baca, tidak memodifikasi data hulu, tidak mengeksekusi permintaan jaringan.

**Baru**:
- `references/model-compiler.md` (baru, ~500 baris): file peran kompiler. Berisi alur kompilasi umum, templat prompt enam bagian, tabel terjemahan istilah dua lapis, tiga strategi alokasi 5 slot (character/product/graphic), penanganan input jarang, aturan retensi Narrative Anchor, penanda kualitas (GOOD/DEGRADED/INSUFFICIENT), daftar periksa verifikasi dry-run, bab adaptasi Seedance 2.0, panduan ekstensi
- `assets/schemas/project-state.json`: menambahkan field `model_compilation` (termasuk `file_registry` / `shots[]` / `shot_chain`) + `$defs.trace_entry`
- `references/pipelines/default.md`: menambahkan definisi tahap Phase 7.5 secara lengkap (kondisi pemicu, urutan operasi, aturan peninjauan); matriks aktivasi peran menambahkan kolom Model Compiler; dependensi lintas tahap menambahkan satu baris

**Perubahan**:
- `SKILL.md`: deskripsi pipeline 7→8 tahap, nomor versi 0.29.0→0.30.0
- `CONSTITUTION.md`: diagram aliran data menambahkan kotak Phase 7.5, nomor versi disinkronkan
- `metadata/fields.yaml`: mendaftarkan `model_compilation` beserta 4 subfield-nya
- `references/volcano-engine-integration.md`: diagram alur kerja Muse Video menambahkan lapisan kompilasi Phase 7.5

**Dihapus**:
- `references/seedance-model-compiler.md`: isinya sudah sepenuhnya diserap ke `model-compiler.md`

**Catatan keputusan** (5/5 lolos dengan suara bulat):
1. Fast-Track tidak dimasukkan ke Phase 7.5 (lapisan kompilasi hanya untuk default pipeline)
2. prompt_trace disimpan di JSON utama (pada tahap MVP, ketertelusuran diprioritaskan)
3. Setelah konfirmasi Phase 7, otomatis masuk ke kompilasi
4. Level kualitas INSUFFICIENT dijeda menunggu konfirmasi pengguna
5. seedance-model-compiler.md langsung dihapus

**Cakupan dampak**: 0 file peran yang sudah ada terdampak. Pipeline Fast-Track tidak terdampak. Proyek yang sudah ada kompatibel ke belakang (field `model_compilation` optional).

**Migrasi**: Tidak ada perubahan yang merusak. Proyek yang sudah ada cukup melewati Phase 7.5.

---

## [0.29.0] — 2026-06-29

### File peran AD — aturan anti-subjektivitas CHAI (commit 048812d)

**Latar belakang**: Analisis arsitektur OpenMontage menemukan Anti-Subjective Rule-nya (penelitian CHAI CMU/Harvard)——kata sifat emosi tidak membatasi piksel, harus diganti dengan parameter penyebab visual.

**Perubahan**:
- `references/roles/art-director.md`:
  - Templat skema warna menambahkan field `visual_cause`, menerjemahkan label emosi menjadi parameter visual konkret (arah cahaya/temperatur warna/intensitas/efek atmosfer), untuk dikonsumsi langsung oleh DP dan kompiler model hilir
  - Algoritma pembuatan warna menambahkan Step 3b: label emosi→terjemahan penyebab visual→ditulis ke visual_cause
  - Daftar "Anda tidak boleh" pada Agent Prompt menambahkan: dilarang hanya menggunakan kata sifat emosi tanpa memberikan parameter penyebab visual

**Batasan desain**: AD mempertahankan tingkat abstraksi "emosi→warna", visual_cause adalah field tambahan dan tidak menggantikan mood. Kosakata lengkap (visual-vocabulary.md) ditinggalkan untuk dibangun secara terpadu saat pengembangan kompiler Phase 7.5.

### Penentuan gaya Phase 3.5 — sub-tahap kondisional (commit 45e7546)

**Latar belakang**: Protokol Sample-First OpenMontage——phase 3 menghasilkan teks, pengguna baru melihat gambar pada phase 6. Jika gaya melenceng, phase 4-5 sia-sia.

**Perubahan**:
- `references/pipelines/default.md`: antara Phase 3 dan Phase 4 menambahkan sub-tahap kondisional Phase 3.5——2-3 moodboard adegan + 1-2 gambar konsep per karakter, setelah pengguna melihat gambar dan mengonfirmasi, gaya dikunci
- `SKILL.md`: deskripsi pipeline dipecah menjadi "Phase 3 teks + Phase 3.5 penentuan gaya"

### Perbaikan diagram aliran data CONSTITUTION — sinkronisasi pipeline aktual (commit 99ec965)

**Latar belakang**: Diagram aliran data CON sejak v0.28.0 belum diperbarui, tidak konsisten dengan default.md aktual (Phase 2-3 ditandai paralel tetapi sebenarnya serial; Phase 4-5 digabung tetapi sebenarnya terpisah; tidak ada Phase 3.5 dan Phase 5).

**Perubahan**:
- `CONSTITUTION.md`: diagram aliran data ditulis ulang sepenuhnya menjadi 8 tahap yang dijabarkan secara mandiri; aturan 4 "tahap paralel"→"tahap serial + rantai internal Phase 4"; menambahkan aturan 5 kondisionalitas Phase 3.5
- `SKILL.md`: nomor versi 0.28.0 → 0.29.0

### Perampingan SKILL.md — kembali menjadi router ≤3.000 karakter (commits f0e029d + d5e4172)

**Latar belakang**: Body SKILL.md 4.010 chars, melampaui kuota konstitusi sebesar 34%. Referensi kasus/penghubungan hilir/otomatisasi INDEX/hal terlarang/verifikasi keluaran adalah bahan referensi yang menumpang di file routing.

**Perubahan**:
- `SKILL.md`: 4.010 → 2.664 chars (-34%)——5 bagian diringkas menjadi pointer 1 baris; hal terlarang dipindah ke CON
- `references/downstream-integration.md` (baru): 5 kategori alat hilir komposit/video/gambar/audio/sampul + panduan pemilihan
- `references/meta/verification-checklist.md` (baru): daftar periksa verifikasi penyerahan tiga tingkat CRITICAL/SUGGESTION/NITPICK
- `CONSTITUTION.md`: Forbidden Patterns 7→12 item (termasuk 5 item yang dipindah dari SKILL.md + batas atas 2 putaran yang baru)
- `references/pipelines/default.md`: urutan operasi Phase 7 secara eksplisit merujuk verification-checklist.md (perbaikan peninjauan adversarial)

### Klasifikasi tingkat keparahan peninjauan — penandaan tiga tingkat Director REVISE (commit 5923576)

**Latar belakang**: OpenMontage Reviewer Protocol — Director REVISE saat ini tidak membedakan ringan-berat, masalah koma dan kesalahan warna total mengonsumsi kuota loop yang sama.

**Perubahan**:
- `references/roles/director.md`:
  - Menambahkan §Level keparahan peninjauan: CRITICAL (menghambat) / SUGGESTION (kualitas) / NITPICK (pemolesan)
  - CRITICAL setelah 2 putaran belum diperbaiki → REJECT; SUGGESTION setelah 2 putaran belum diperbaiki → APPROVE with conditions
  - NITPICK tidak mengonsumsi kuota loop——jika hanya ada NITPICK, langsung APPROVE
  - Templat ucapan REVISE + Agent Prompt diperbarui secara sinkron (menambahkan label `[tingkat keparahan]` di depan finding)
- `references/pipelines/default.md`: tabel ringkas aturan Loop menambahkan "NITPICK tidak mengonsumsi loop"

## [0.28.0] — 2026-06-18

### Perbaikan pemeliharaan — penyelarasan nomor versi CONSTITUTION.md + perbaikan tautan mati (2026-06-19)

**Latar belakang**: build_index.py --check --deps menemukan 1 tautan mati; nomor versi CONSTITUTION.md tertinggal di v0.27.1, tidak konsisten dengan v0.28.0 pada SKILL.md/CHANGELOG.

**Perubahan**:
- `CONSTITUTION.md`: nomor versi v0.27.1 → v0.28.0, melengkapi ringkasan perubahan v0.28.0
- `references/batch-index-update.md`: dipindah dari skill registry untuk menghilangkan tautan mati → konten uniknya (jebakan pencocokan kabur) diserap ke `case-study-workflow.md` → file dihapus
- `references/media/case-study-workflow.md`: dirampingkan 433→233 baris (-46%), memangkas konten historis pengeditan manual INDEX.md (polusi nomor baris/patch batch/konsistensi pipeline/sinkronisasi AppData, dll. 200 baris), menulis ulang kepala file untuk memperjelas posisi runtime; mempertahankan analisis perolehan video + alat kandidat kasus
- Verifikasi: `build_index.py --check --deps` → 0 errors, 0 dead links ✓

### Pipeline pembongkaran video referensi (Phase 1 langkah 2.5) — lingkaran tertutup lengkap

**Latar belakang**: Saat pengguna menyediakan video referensi (file lokal / URL yang dapat diunduh) dan meminta replikasi, tidak ada alur pembongkaran terstruktur dari video ke ringkasan teknik.

**Perubahan**:
- Pohon routing `SKILL.md`: menambahkan cabang "pengguna menyediakan video referensi", posisinya sebelum cabang pencocokan kasus
- `default.md` Phase 1: menyisipkan langkah 2.5 (a→e), termasuk perolehan video/praproses/pembongkaran per shot/kalibrasi tabel pull-sheet/konfirmasi agregasi
- 6 dimensi agregasi (kondisional): narrative / cinematography / color+scene / character / sound / vfx
- Menambahkan indeks shot jarang (`shot_index[]`): timecode 3-5 frame referensi kunci, peran mengekstrak frame dengan `ffmpeg -ss` sesuai kebutuhan (**sudah dihapus**, lihat "Peninjauan ulang pemetaan konsumsi semua peran" di bawah)
- Penanganan kesalahan: unduhan gagal memberi peringatan + menanyakan alternatif, tidak menurunkan kualitas dan tidak menebak

### Lapisan pull-sheet kasus (Pull-Sheet Appendix) — pencatatan mendalam kasus berkualitas tinggi

**Latar belakang**: Kasus berkualitas tinggi yang ditetapkan pengguna memerlukan parameter teknis per shot + gambar storyboard, untuk dikonsumsi peran sesuai kebutuhan saat replikasi presisi.

**Perubahan**:
- `_TEMPLATE.md`: menambahkan kerangka §Lampiran pull-sheet (tabel ringkasan pengelompokan adegan + 6 segmen peran + templat frame pilihan storyboard)
- Bagian referensi kasus `SKILL.md`: menambahkan pintu masuk lampiran pull-sheet
- Membuat direktori baru `references/cases/assets/` (penyimpanan gambar storyboard)
- Tabel ringkasan dikelompokkan menurut adegan (skema B), nama kolom konsisten dengan field pipeline pembongkaran 2.5b

### Lampiran pull-sheet pertama LJZ-COFFEE — implementasi lengkap

**Latar belakang**: Implementasi lampiran pull-sheet kasus berkualitas tinggi pertama. Perbandingan silang dua putaran video_analyze + ekstraksi frame per shot dengan ffmpeg (14 gambar) + pencocokan konten-deskripsi per gambar dengan vision_analyze. vision_analyze menemukan 6 kesalahan identifikasi video_analyze (landmark/pergerakan kamera/bangunan), sudah ditandai dan diperbaiki di tabel pull-sheet.

**Perubahan**:
- `references/cases/LJZ-COFFEE.md`: menambahkan §Lampiran pull-sheet (ringkasan urutan shot + 6 segmen peran + frame pilihan storyboard + ringkasan pemetaan konsumsi), sekitar 180 baris, berisi parameter teknis lengkap 14 shot
- `references/cases/assets/LJZ-COFFEE/frame_*.jpg`: 14 keyframe per shot
- Alur kalibrasi dibakukan: tabel pull-sheet terlebih dahulu→konfirmasi pengguna→lalu ekstraksi frame batch→verifikasi per gambar dengan vision_analyze (menghindari masalah ketidaksejajaran konten-deskripsi akibat deviasi timecode video_analyze sebelumnya)
- `_TEMPLATE.md` §Lampiran pull-sheet: diperbarui besar-besaran berdasarkan pengalaman praktis LJZ-COFFEE——tabel ringkasan + gambar storyboard tertanam, 6 segmen peran dirinci (tabel ritme naratif/5 subitem bahasa shot/tabel 7 kolom warna adegan/tabel desain karakter/kolom tingkat kepercayaan efek suara/kurva densitas efek khusus), menambahkan ringkasan pemetaan konsumsi
- Iterasi format tabel ringkasan: daftar→tabel + gambar storyboard tertanam (2 kali perbaikan), menghapus blok catatan di bawah tabel (informasi koreksi ditandai ★ ke dalam sel)

**Item koreksi vision_analyze** (6 item):
- Shot 1 pergerakan kamera: tetap→dorong perlahan (dikonfirmasi oleh garis konvergensi perspektif + depth of field dangkal)
- Shot 5 latar belakang: Shanghai Grand Theatre→bangunan berbentuk piring terbang (gaya Mercedes-Benz Arena)
- Shot 8 landmark: jembatan layang melingkar Lujiazui→instalasi transparan berbentuk tamper merah muda yang berdiri sendiri
- Shot 10 latar belakang: Shanghai Museum→bangunan kubus modernis putih + kelompok bangunan Bund
- Shot 9 instalasi: moka pot→portafilter mesin kopi, gagang = saluran manusia kecil transparan
- Shot 6 pergerakan kamera: tetap→tracking shot (dikonfirmasi motion blur latar belakang)

### Peninjauan ulang pemetaan konsumsi semua peran + templatisasi pipeline pembongkaran

**Latar belakang**: Setelah implementasi lampiran pull-sheet LJZ-COFFEE, ditemukan tabel ringkasan pemetaan konsumsi `_TEMPLATE.md` mengalami penyempitan sistematis——AD hanya mencantumkan "pengambilan sampel spektrum warna", Writer/DP/Sound melewatkan §Urutan desain karakter. Pada saat yang sama `pull-sheet-layer-design.md` sebagai dokumen desain awal, isinya sudah sepenuhnya dicakup oleh `pull-sheet-implementation.md` + `_TEMPLATE.md`, dan tabel pemetaan konsumsinya adalah salah satu sumber drift.

**Perubahan**:
- `_TEMPLATE.md` §Ringkasan pemetaan konsumsi: peninjauan ulang semua peran——Writer menambahkan §Urutan desain karakter / DP menambahkan §Urutan desain karakter / AD diperluas menjadi warna + ruang + properti + material + sumber cahaya + karakter / Sound menambahkan §Urutan desain karakter / VFX menambahkan jenis + waktu + kurva densitas
- `default.md` §2.5b: nama kolom tabel pull-sheet diganti secara inline menjadi referensi eksplisit ke ringkasan urutan shot §Lampiran pull-sheet `_TEMPLATE.md` (isomorfik dengan pustaka kasus); menambahkan ekstraksi frame per shot dengan `ffmpeg` (sejajar sepenuhnya dengan pustaka kasus, peran tidak perlu lagi mengekstrak frame dengan `ffmpeg -ss` sesuai kebutuhan)
- `default.md` §2.5d/e: menghapus indeks shot jarang (`shot_index[]`). Tabel pull-sheet sudah masuk Project State, peran langsung mengekstrak frame sesuai kebutuhan dari timecode tabel pull-sheet, tidak perlu lagi memelihara indeks praseleksi 3-5 frame tambahan
- `LJZ-COFFEE.md` §Ringkasan pemetaan konsumsi: menyelaraskan dengan templat yang sudah diperbaiki (semua peran melengkapi §Urutan desain karakter, AD diperluas menjadi 6 item, kegunaan frame dirinci hingga poin teknik)
- `pull-sheet-layer-design.md`: **dihapus**. Dokumen desain, tidak berada di jalur runtime, isinya sudah sepenuhnya dicakup file berikutnya
- `pull-sheet-implementation.md`: **dihapus**. Alur kerja kalibrasi + kepatuhan format sudah dicakup di `_TEMPLATE.md`, referensi dalam `_TEMPLATE.md` dan `LJZ-COFFEE.md` dihapus secara sinkron
- `skill_manage` menghapus salinan di skill registry AppData secara sinkron

### Migrasi arsitektur

- `references/media/case-study-workflow.md`: dipindah dari salinan AppData ke workspace (konstitusi §Directory Layout sudah mereservasi `media/` sebagai pengetahuan media lintas peran)
- Jalur referensi langkah 2.5a `default.md` diperbarui menjadi `references/media/case-study-workflow.md`

### Lampiran pull-sheet PUDONG-CAT — kasus pull-sheet lengkap kedua

**Latar belakang**: Pengguna menetapkan PUDONG-CAT (bagian kucing oranye · lapisan teknik 303 baris lengkap) untuk dilengkapi analisis pull-sheet per shot. Video 80.9s, H.264 1080p 22MB. video_analyze ×2 + ekstraksi 28 frame dengan ffmpeg + verifikasi per gambar dengan vision_analyze. vision_analyze menemukan 9/28 kesalahan identifikasi video_analyze (tingkat kesalahan identifikasi 32%), termasuk 3 landmark yang sepenuhnya salah diidentifikasi (kastel Disney/Shanghai Astronomy Museum/menara Art Deco salah diidentifikasi sebagai koridor transparan/Mercedes-Benz Arena/China Art Museum).

**Perubahan**:
- `references/cases/PUDONG-CAT.md`: menambahkan §Lampiran pull-sheet (13 kelompok adegan/28 shot/28 frame storyboard), sekitar 340 baris, berisi parameter teknis lengkap + penandaan 9 koreksi vision
- `references/cases/assets/PUDONG-CAT/frame_*.jpg`: 28 keyframe per shot
- Tabel pull-sheet mengikuti format standar §Lampiran pull-sheet `_TEMPLATE.md`

**Item koreksi vision_analyze** (9 item):
- Shot 3 teks tanah: ada "PUDONG SHANGHAI"→tidak ada teks, hanya proyeksi Oriental Pearl
- Shot 5 ruang: di dalam lift→lobi lift (di luar pintu ada tombol pemanggil lift)
- Shot 8 bangunan: koridor transparan→Shanghai Disney Enchanted Storybook Castle
- Shot 9 bangunan: Mercedes-Benz Arena→Shanghai Astronomy Museum (struktur tiga benda)
- Shot 10 bangunan + postur: China Art Museum + kucing berdiri→menara Art Deco + kucing tergantung parasut melayang
- Shot 16 format: layar empat bagian makanan empat negara→satu frame tampilan atas penuh daging babi rebus merah + nasi
- Shot 19 aksi + elemen: kucing meniup dandelion + ada burung terbang di kanan→cakar kucing menekan dandelion, tidak ada burung terbang
- Shot 23 kualitatif warna: klimaks warna hangat tertinggi di seluruh film→didominasi warna dingin (langit malam biru tua #050A15 menempati 70%+ area)
- Shot 25 isi: wawancara sewa rumah dua lubang bundar→close-up ekstrem iris mata kucing (ilusi visual serat kayu)

### Pengikatan

- Gambar storyboard pipeline pembongkaran dan lapisan pull-sheet: pipeline pembongkaran mengekstrak frame per shot (isomorfik dengan pustaka kasus, default.md §2.5b), pustaka kasus pra-ekstrak + tertanam

---

## [0.27.1] — 2026-06-18

### Cakupan peninjauan khusus peran pada gerbang Director

**Latar belakang**: Audit rantai penuh v0.27.0 menemukan Director pada 4 titik gerbang (Phase 2/3/4/5) tidak memiliki instruksi peninjauan khusus peran. Kondisi APPROVE umum tidak mencakup kekonkretan identity/kemampuan penerjemahan voice, terdapat titik buta sistematis.

**Perubahan**:
- `director.md` Agent Prompt "Anda harus": menambahkan daftar periksa kualitas khusus peran (masing-masing 1 item untuk 4 Phase)
- `director.md` Agent Prompt "Anda tidak boleh": menambahkan "saat identity character_bible bersifat generik, tidak boleh approve Phase 2"
- Node peninjauan Phase 2/3/4/5 `default.md`: masing-masing menambahkan 1 baris petunjuk pemeriksaan khusus peran

### Lainnya

- Menambahkan `audit-handoff-v0.27.0.md`: file handoff audit rantai penuh

---

## [0.27.0] — 2026-06-18

### Skema A — lingkaran tertutup lintas peran lapisan identitas karakter (character_bible)

**Latar belakang**: `visual_dev.character_design[]` hanya memiliki dimensi visual (visual_profile + wardrobe). Identitas karakter (kepribadian/latar belakang/motivasi/cara berbicara) tidak ada di sumber data terstruktur mana pun. Writer P4, DP P4, Sound P5 masing-masing menyimpulkan identitas secara terbalik dari visual_profile, menimbulkan risiko inkonsistensi. Akar masalahnya ada di Phase 2 saat Writer menghasilkan adegan ia menyebutkan karakter tetapi tidak mendefinisikan siapa karakter itu——AD melakukan desain visual dalam vakum informasi.

**Skema**: Writer Phase 2 menambahkan keluaran `script.character_bible[]` (identity + voice), AD P3 menerjemahkannya menjadi visual, Writer P4 + Sound P5 menjadikan character_bible sebagai sumber otoritatif alih-alih menyimpulkan terbalik dari visual_profile.

**File yang diubah**:

| # | File | Jenis perubahan | Perubahan inti |
|---|------|---------|---------|
| **1** | `metadata/fields.yaml` | Baru | Field `script.character_bible`, affected_roles=[writer, art-director, sound-designer], phases=[2,3,4,5] |
| **2** | `writer.md` §Batasan konstitusi | Perbaikan | Membedakan peran P2/P4: P2 membaca vision→menghasilkan character_bible, P4 membaca character_bible+character_design |
| **3** | `writer.md` §Definisi identitas karakter | Baru | Templat identity (archetype/personality/background/motivation/flaw/role_arc) + templat voice + tabel hubungan konsumsi field |
| **4** | `writer.md` Agent Prompt | Perbaikan | P2 menambahkan instruksi keluaran character_bible; konsumsi P4 diubah dari character_design[] menjadi character_bible[].voice + character_design[] |
| **5** | `art-director.md` §Batasan konstitusi | Perbaikan | Mengejar masukan aktual Phase 3: menambahkan script.logline + script.scenes[] + character_bible[] |
| **6** | `art-director.md` §Terjemahan visual karakter | Baru | Tabel pemetaan identity→visual_profile + aturan pemetaan identity→wardrobe + aturan penerapan |
| **7** | `art-director.md` Agent Prompt | Perbaikan | Konsumsi karakter diubah dari "mengisi checklist secara membabi buta" menjadi "membaca character_bible → menerjemahkan dengan tabel pemetaan § → mengisi checklist" |
| **8** | `sound-designer.md` §Batasan konstitusi | Perbaikan | Menambahkan pembacaan script.character_bible[] |
| **9** | `sound-designer.md` §Tanda tangan suara karakter | Perluasan | Menambahkan pemetaan character_bible.voice→tanda tangan suara (sumber otoritatif); visual_profile diturunkan menjadi dimensi pendukung (hanya Foley langkah kaki) |
| **10** | `sound-designer.md` Agent Prompt | Perbaikan | Konsumsi diubah dari character_design[] menjadi character_bible[].voice + character_design[] |
| **11** | `default.md` Phase 2/3 | Sinkronisasi | Tabel keluaran Phase 2 menambahkan character_bible[]; tabel masukan Phase 3 menambahkan character_bible[]; urutan operasi Phase 2 menambahkan langkah 2b |
| **12** | `scripts/prompt_assembler.py` | Baru | expand_each mendukung script.character_bible |
| **13** | `writer.md` §Dialog yang digerakkan karakter | Perbaikan | Baris pemicu bagian teknik diubah dari `visual_dev.character_design[]` menjadi `character_bible[].voice + character_design[]`——sejajar dengan Agent Prompt L266 |

### Perluasan dimensi agregasi pipeline pembongkaran — 5→6 dimensi (kondisional)

**Latar belakang**: Setelah v0.27.0 menyelesaikan penutupan rantai penuh konsumsi karakter, dimensi agregasi langkah 2.5d pipeline pembongkaran memperlihatkan dua celah: ① tidak ada dimensi karakter (character)——Writer P2 menghasilkan character_bible, Art Director P3 melakukan character_design, DP P4 dan Sound P5 juga mengonsumsi data karakter; ② penamaan dimensi color terlalu sempit——Art Director sekarang mengelola warna + pembangunan adegan.

**File yang diubah**:

| # | File | Perubahan | Perubahan inti |
|---|------|------|---------|
| **14** | `default.md` Phase 1 langkah 2.5b+d | Perbaikan | Field tabel pull-sheet 2.5b `7→9` (color grading→warna + adegan, +karakter, +efek khusus); dimensi agregasi 2.5d `5→6`: `narrative / cinematography / color+scene / character (jika ada karakter) / sound / vfx`. Field tabel pull-sheet dan dimensi agregasi membentuk pemetaan 1:1 |
| **15** | `video-deconstruction-pipeline.md` | Sinkronisasi | Field tabel pull-sheet + dimensi agregasi disejajarkan dengan default.md; `color+scene_composition`→`color+scene` penamaan diseragamkan |
| **16** | `pull-sheet-layer-design.md` poin implementasi #6 | Pembaruan | Ditandai selesai, mencatat daftar dimensi baru dan logika ekstraksi kondisional karakter |

---

## [0.26.3] — 2026-06-18

### Perbaikan P0 + P1 — penutupan rantai penuh konsumsi karakter (versi arsitektur penurunan teknik)

**Latar belakang**: P0 v0.26.2 menyematkan detail HOW konsumsi karakter ke dalam Agent Prompt Writer/DP (seperti "tinggi kurus→sudut rendah", "matte→cahaya lembut"), melanggar aturan desain jebakan 4b `skill-maintenance.md`——Agent Prompt hanya boleh menyatakan WHAT (membaca apa, merujuk bagian mana), detail HOW harus diturunkan ke sub-bagian pustaka teknik. Pada saat yang sama P1 (konsumsi karakter Sound Designer + strukturisasi pipeline has_characters) belum dilaksanakan.

**Skema**: Berangkat dari perbaikan metadata `fields.yaml`, melaksanakan perbaikan rantai penuh mengikuti urutan standar `skill-maintenance.md §Empat`.

**File yang diubah**:

| # | File | Jenis perubahan | Perubahan inti |
|---|------|---------|---------|
| **1** | `metadata/fields.yaml` | Perbaikan | `visual_dev.characters` → `affected_roles` menambahkan dp+sound-designer, `affected_phases` menambahkan 5; statistik sound-designer 7→8 |
| **2** | `writer.md` §Batasan konstitusi | Perbaikan | Daftar baca secara eksplisit menambahkan `visual_dev.character_design[]` (jika ada karakter) |
| **3** | `writer.md` §Teknik dialog | Baru | §Dialog yang digerakkan karakter (tabel pemetaan usia/kepribadian/latar belakang→dialog + aturan penerapan) |
| **4** | `writer.md` Agent prompt | Perampingan | 4 baris detail HOW konsumsi karakter → 1 baris referensi `§Dialog yang digerakkan karakter` |
| **5** | `dp.md` §Batasan konstitusi | Perbaikan | `visual_dev.*` secara eksplisit mencantumkan `character_design[]` |
| **6** | `dp.md` §Skema pencahayaan | Baru | §Material karakter dan pencahayaan (matte/mengkilap/transparan/gelap→strategi pencahayaan) |
| **7** | `dp.md` §Komposisi | Baru | §Bentuk tubuh karakter dan sudut komposisi (bentuk tubuh→komposisi + penanda→waktu close-up) |
| **8** | `dp.md` Agent prompt | Perampingan | 5 baris detail HOW konsumsi karakter → 1 baris referensi dua bagian teknik |
| **9** | `sound-designer.md` §Batasan konstitusi | Perbaikan | `visual_dev.*` secara eksplisit mencantumkan `character_design[]` |
| **10** | `sound-designer.md` §Sistem efek suara | Baru | §Desain tanda tangan suara karakter (tabel pemetaan kepribadian/usia/bentuk tubuh/frasa khas→suara) |
| **11** | `sound-designer.md` Agent prompt | Penulisan ulang | + ambience lokasi adegan + 1 baris referensi konsumsi karakter + larangan homogenisasi suara |
| **12** | `default.md` Phase 1 | Baru | Tabel keluaran menambahkan `director_notes.has_characters` (bool/null); urutan operasi menambahkan langkah ekstraksi 4b |
| — | `director.md` | Tidak diubah | Templat vision sudah memiliki field "kebutuhan karakter", Agent prompt tetap bersih 5 item |

**Keputusan arsitektur**:
- Detail HOW konsumsi karakter dihapus dari Agent Prompt, diturunkan ke sub-bagian pustaka teknik masing-masing role doc (§Dialog yang digerakkan karakter / §Material karakter dan pencahayaan / §Bentuk tubuh karakter dan sudut komposisi / §Desain tanda tangan suara karakter)
- `has_characters` diekstrak oleh pipeline (default.md Phase 1), tidak mencemari Director Agent Prompt
- Perbaikan dimulai dari metadata `fields.yaml` (mendeklarasikan konsumen), bukan menambal dari Agent Prompt

**Hulu**: v0.26.2 (P0: versi awal konsumsi lokasi adegan + karakter Agent Prompt Writer/DP)
**Hilir**: Writer Phase 4 (dialog), DP Phase 4 (shot/pencahayaan), Sound Designer Phase 5 (tanda tangan suara)
**Migrasi**: Tidak ada perubahan yang merusak. Bagian teknik adalah konten baru, perampingan Agent Prompt tidak mengubah semantik perilaku.

---

## [0.26.2] — 2026-06-18

### P0 — Konsumsi lokasi adegan + karakter Agent Prompt Writer/DP; templat Director Vision menambahkan adegan/lokasi inti

**Latar belakang**: Templat Director Vision saat ini tidak memiliki field "di mana syuting". Writer/DP hilir masing-masing menebak adegan, menyebabkan dialog kekurangan konteks ruang, pencahayaan kekurangan motivasi sumber cahaya nyata. Karakter pun demikian——Director mengatakan "ada karakter" → Art Director menghasilkan desain karakter → tetapi Agent Prompt Writer/DP tidak memiliki instruksi untuk mengonsumsi desain karakter.

**Skema**: Tiga file terhubung, membangun rantai logika lengkap "lokasi adegan → karakter → konsumsi hilir".

| # | File | Jenis perubahan | Perubahan inti |
|---|------|---------|---------|
| **P0-1** | `writer.md` §Prompt injeksi Agent | Penggantian | "Anda harus" 7→9 item (+konsumsi lokasi adegan, +pencocokan gaya dialog karakter termasuk tiga dimensi usia/kepribadian/latar belakang); "Anda tidak boleh" 4→5 item (+batasan anti konsistensi nada karakter) |
| **P0-2** | `dp.md` §Prompt injeksi Agent | Penggantian | "Anda harus" 7→9 item (+lokasi adegan→motivasi sumber cahaya, +konsumsi empat dimensi visual_profile/wardrobe karakter); "Anda tidak boleh" 4→5 item (+item larangan mengabaikan ciri bentuk tubuh karakter) |
| **P0-3** | `director.md` §Templat Vision | Penyisipan | Menambahkan paragraf "Adegan/lokasi inti" (perkiraan jumlah adegan + lokasi/atmosfer adegan N + batasan adegan), disisipkan antara "Informasi inti" dan "Referensi gaya" |

**Prinsip desain**:
```
Director P1: "di mana syuting" → adegan/lokasi inti
  ├─→ Writer: lokasi adegan → konteks dialog (kafe=intim jarak dekat, stasiun luar angkasa=lapang mendesak)
  ├─→ DP:     lokasi adegan → jenis sumber cahaya yang tersedia (dalam ruangan/luar ruangan/luar angkasa)
  └─→ Art Director: jangkar lokasi → dasar nyata tata ruang

Director P1: "ada karakter" → Art Director menghasilkan visual_dev
  ├─→ Writer: usia/kepribadian/latar belakang → pencocokan gaya dialog
  └─→ DP:    visual_profile/wardrobe → sudut komposisi/waktu close-up/temperatur warna pencahayaan
```

**Hulu**: Tidak ada (ketiga peran dapat membaca director_notes.vision secara mandiri)
**Hilir**: Writer Phase 2/4 (pembuatan dialog), DP Phase 4 (skema shot/pencahayaan)
**Migrasi**: Tidak ada perubahan yang merusak. Field baru tidak mengubah perilaku Agent yang sudah ada, hanya meningkatkan presisi batasan.

### Pencatatan susulan CHANGELOG — parameter strategi visual dokumen adegan v0.26.1

- Mencatat susulan commit `e090718` (4 scene docs + _TEMPLATE melengkapi parameter strategi visual Art Director) ke entri v0.26.1, CHANGELOG asli hanya mencatat art-director.md / default.md / fields.yaml dan melewatkan perubahan dokumen adegan.

---

## [0.26.1] — 2026-06-18

### Perluasan tanggung jawab Art Director — pembangunan adegan umum (scene_composition)

**Latar belakang**: Art Director Phase 3 menghasilkan warna/gaya/emosi/karakter/world_building, tetapi world_building terbatas pada adegan sci-fi. Pembangunan adegan (tata ruang/properti inti/fokus visual) tidak memiliki kepemilikan umum, tersebar antara Writer/DP.

**Skema**: Menambahkan `visual_dev.scene_composition[]` sebagai keluaran umum Phase 3——Art Director untuk setiap adegan mendefinisikan tata letak latar depan/tengah/jauh, properti inti, fokus visual, dan strategi kedalaman. Tidak terbatas jenis adegan, world_building proyek sci-fi ditumpuk di atasnya.

**Ringkasan perubahan**:

| Kategori | Perubahan |
|------|------|
| **art-director.md** | Tabel tanggung jawab + menambahkan §Templat pembangunan adegan (templat JSON + pohon keputusan + prioritas fokus visual + pembagian kerja AD/DP); §Pandangan dunia ditandai sebagai lapisan tumpukan; kesalahan umum + Agent prompt diperbarui |
| **default.md** | Field keluaran Phase 3 + langkah urutan operasi 3b; titik konsumsi storyboard Phase 6 menyebutkan scene_composition |
| **fields.yaml** | Mendaftarkan `visual_dev.scene_composition` + `visual_dev.world_building` (melengkapi entri yang sebelumnya hilang) |

**Hulu**: Tidak ada (keluaran baru Phase 3)
**Hilir**: DP (fokus komposisi), storyboard Phase 6 (panel.art_direction), perakitan Phase 7 (prompt_assembler ditambahkan kemudian)
**Migrasi**: Tidak ada perubahan yang merusak. Project State JSON yang sudah ada tidak memiliki field scene_composition, alat memprosesnya sebagai array kosong.

### Pelengkapan parameter strategi visual dokumen adegan

**Latar belakang**: Keluaran `scene_composition` baru Art Director Phase 3 memerlukan setiap jenis adegan menyediakan parameter strategi visual pendukung (tata ruang/strategi kedalaman/properti inti/strategi warna/arahan material/prioritas fokus visual/emosi ruang), untuk dimuat dan dikonsumsi Writer/DP/Sound Designer menurut jenis adegan.

| File | Perubahan |
|------|------|
| `scenes/sci-fi.md` | Menambahkan sub-bagian §Strategi visual (tata ruang/strategi kedalaman/properti inti/strategi warna/arahan material/prioritas fokus visual/emosi ruang) |
| `scenes/studio-ad.md` | Menambahkan sub-bagian §Strategi visual (7 dimensi yang sama seperti di atas) |
| `scenes/product-demo.md` | Menambahkan sub-bagian §Strategi visual (7 dimensi yang sama seperti di atas) |
| `scenes/logo-animation.md` | Menambahkan sub-bagian §Strategi visual (7 dimensi yang sama seperti di atas) |
| `scenes/_TEMPLATE.md` | Menambahkan templat strategi visual + petunjuk penggunaan Agent melengkapi instruksi pemuatan AD Phase 3 |

**Hulu**: Keluaran scene_composition Art Director Phase 3
**Hilir**: Writer/DP/Sound Designer saat memuat parameter peran menurut jenis adegan, secara sinkron mengonsumsi strategi visual
**Migrasi**: Tidak ada perubahan yang merusak. Project State JSON yang sudah ada tidak memiliki field strategi visual, alat memprosesnya sebagai kosong.

### Penyelesaian P1 — pelengkapan konsumsi hilir scene_composition (7 titik)

| # | Titik konsumsi | Perubahan |
|---|--------|------|
| 1 | `default.md` Phase 3 step 1 | `aturan warna + pustaka gaya` → `aturan warna + pustaka gaya + templat pembangunan adegan` |
| 2 | Keluaran tahap A `fast-track.md` | `(warna+gaya)` → `(warna+gaya+pembangunan adegan)` |
| 3 | `phase_gates.yaml` Phase 4 warn_if_empty | Menambahkan `- visual_dev.scene_composition` |
| 4 | `prompt_assembler.py` fill_template() | Menambahkan `expand_each` for `visual_dev.scene_composition` + `visual_dev.world_building` |
| 4b | `prompt_assembler.py` _fallback_template() | Menambahkan bagian rendering §Visual Development (Scene Composition + World Building) |
| 5 | `dp.md` §Penempatan peran | Penjelasan masukan: keluaran Art Director → termasuk scene_composition (fokus visual → keputusan komposisi) |
| 5b | `dp.md` §Pohon keputusan komposisi | Referensi konsumsi prasyarat: terlebih dahulu membaca fokus visual/tata ruang scene_composition, komposisi ditumpuk di atasnya |
| 6 | `scenes/sci-fi.md` §Templat aturan pandangan dunia | Menandai scene_composition adalah lapisan dasar, aturan teknologi sci-fi ditumpuk di atasnya |
| 7 | `prompt_assembler.py` build_hyperframes_config() | scenes_cfg menambahkan field `spatial_layout/core_props/visual_focus/depth_strategy`, diisi melalui lookup scene_composition |

---

## [0.26.0] — 2026-06-18

### Optimisasi konsistensi arsitektur — penurunan parameter adegan + dinamisasi SCENE_TYPES + perkakas metadata

**Latar belakang**: CONSTITUTION terbalik——Role doc memegang tabel parameter khusus adegan (dp.md L90-97 / writer.md L145-152 / sound-designer.md L78-85), alih-alih Scene doc yang mandiri. Menambah adegan harus menyentuh 8 file, masalah intinya adalah item wajib jauh melampaui 2 item.

**Skema**: Parameter adegan diturunkan ke scene doc, SCENE_TYPES diubah dari hardcode menjadi parsing dinamis pohon routing SKILL.md, metadata YAML manual diganti dengan yang digerakkan alat.

**Ringkasan perubahan**:

| Kategori | Perubahan |
|------|------|
| **Penurunan parameter adegan** | 4 scene doc menambahkan bagian "parameter peran" (strategi pencahayaan + kurva emosi + densitas efek suara); 3 role doc menghapus tabel parameter adegan, diganti referensi scene doc |
| **Dinamisasi SCENE_TYPES** | `build_index.py` mem-parsing jenis adegan dari pohon routing SKILL.md (menambahkan `parse_scene_types_from_skill_md()`); nilai adegan `_TEMPLATE.md` diubah menjadi referensi SKILL.md |
| **Perkakas metadata** | Membuat `scripts/inventory.py` baru (daftar file dinamis, menggantikan registry.yaml); `build_index.py --check --deps` (deteksi tautan mati, menggantikan dependencies.yaml); menghapus `metadata/registry.yaml` + `dependencies.yaml`; enum_values `fields.yaml` ditandai dihasilkan otomatis |
| **Revisi CONSTITUTION** | Bab tata kelola metadata dari 3-YAML manual → digerakkan alat; Directory Layout diperbarui; nomor versi bump |

**File baru**:
- `scripts/inventory.py` — daftar file dinamis (160 baris, mendukung --json / --deps / --list-roles)

**File yang dihapus**:
- `metadata/registry.yaml` — registri file manual 713 baris
- `metadata/dependencies.yaml` — graf dependensi manual 149 baris

**File yang diubah** (total 12 file):
- `references/scenes/{studio-ad,product-demo,logo-animation,sci-fi}.md` — +120 baris parameter adegan
- `references/roles/{dp,writer,sound-designer}.md` — -24 baris tabel adegan, +9 baris instruksi referensi
- `scripts/build_index.py` — +117 baris (SCENE_TYPES dinamis + --deps + --list-scenes)
- `references/cases/_TEMPLATE.md` — nilai adegan merujuk SKILL.md
- `metadata/fields.yaml` — enum_values dihasilkan otomatis, affected_roles/phases diperbaiki
- `CONSTITUTION.md` — revisi 63 baris
- `SKILL.md` — nomor versi v0.25.1 → v0.26.0

**Dampak**:
- Menambah adegan dari 8 tempat → 2 tempat (scene doc + pohon routing SKILL.md menambahkan satu baris)
- SCENE_TYPES dari hardcode 4 salinan → pohon routing SKILL.md sebagai satu-satunya sumber otoritatif
- Metadata dari pemeliharaan manual → pemindaian otomatis alat

**Panduan migrasi**:
- Tidak perlu migrasi. Frontmatter semua 38 kasus tidak berubah, hasil pembuatan INDEX.md konsisten.
- Saat menambahkan jenis adegan baru: buat `references/scenes/<type>.md` + tambahkan satu baris di pohon routing SKILL.md → `build_index.py --check` mengenalinya secara otomatis.

## [0.25.0] — 2026-06-16

### Perubahan Besar — Otomatisasi INDEX.md (build_index.py)

**Latar belakang**: 6 tabel referensi silang INDEX.md (710+ pemetaan manual) lama dipelihara manual oleh Agent; setiap kasus baru harus mengubah 6-7 tabel, sering ada yang terlewat, duplikat, dan nama teknik tidak konsisten. 3 commit perbaikan INDEX membuktikan pemeliharaan manual tidak berkelanjutan.

**Solusi**: Semua file kasus ditambah YAML frontmatter, INDEX.md dihasilkan otomatis oleh `scripts/build_index.py`.

**File baru**:
- `scripts/build_index.py` — skrip inti pembuat indeks (629 baris)
  - Membaca meta info + label teknik + gaya + relasi scene dari YAML frontmatter kasus
  - Menghasilkan otomatis seluruh 6 tabel referensi silang
  - Validator bawaan: mendeteksi ketidakkonsistenan penamaan (jarak edit), ID duplikat, field wajib yang hilang
  - Tiga mode: `--check` (CI), `--write` (hasil), `--diff` (pratinjau)
- `scripts/migrate_to_frontmatter.py` — skrip migrasi satu kali (260 baris)
  - Mengurai tabel "Meta Info" dan bagian "Label Teknik" dari 38 kasus lama
  - Menghasilkan otomatis YAML frontmatter dan menyisipkannya ke file kasus

**File yang diubah**:
- `references/cases/*.md` — seluruh 38 kasus ditambah YAML frontmatter
  - Teknik dimigrasi otomatis dari format lama (tingkat keberhasilan penguraian 100%)
  - Membersihkan 8 ketidakkonsistenan penamaan substring containment (mis. "Epik Mikro"→"Narasi Epik Mikro")
- `references/cases/INDEX.md` — dari manual menjadi hasil otomatis (869→996 baris)
  - INDEX.md baru ditandai "File ini dihasilkan otomatis oleh skrip, dilarang diedit manual"
  - SOP diperbarui menjadi `python scripts/build_index.py --write`
- `SKILL.md` — v0.24.0→0.25.0, ditambah bab "Otomatisasi INDEX.md"
- `metadata/registry.yaml` — Total files 72→75, Phase 3: 12→13

**Format YAML frontmatter kasus**:
```yaml
---
id: BR2049
name: Blade Runner 2049
type: film
year: 2017
director: Denis Villeneuve
primary_scene: sci-fi
secondary_scene: studio-ad
tags: [estetika raksasa, sumber cahaya tunggal, narasi warna]
techniques:
  narrative: [dialog senyap, narasi estetika raksasa]
  cinematography: [sumber cahaya tunggal, komposisi melingkar]
  color: [narasi warna, kuning kabut asap+biru neon]
  vfx: [suasana partikel, proyeksi hologram]
  sound: [bass synthesizer+ruang hening]
  creative: []
styles: [cyberpunk, epic, gritty, dreamy]
scene_relations:
  extra_strong: []
  extra_reference: [studio-ad]
---
```

**Panduan migrasi**:
- Kasus yang sudah ada: sudah termigrasi otomatis, tidak perlu operasi manual.
- Kasus baru: setelah dibuat sesuai `_TEMPLATE.md`, jalankan `python scripts/build_index.py --check && python scripts/build_index.py --write`.
- Mengubah teknik kasus: edit frontmatter → jalankan build_index.py → commit file kasus + INDEX.md.
- **Dilarang mengedit INDEX.md manual** — semua data berasal dari frontmatter kasus.

**Kemampuan validasi**:
- ✅ 0 errors, 180 warnings (warnings mendeteksi pergeseran penamaan pada 710+ teknik)
- 8 duplikat substring containment berkeyakinan tinggi sudah diperbaiki
- 180 warnings tersisa sebagian besar false positive kata umum yang dipakai bersama teknik lintas peran (mis. "narasi tanpa dialog" vs "narasi visual murni tanpa dialog" adalah teknik berbeda)

### Cakupan Dampak
- File terdampak: SKILL.md, INDEX.md, registry.yaml, CHANGELOG.md, seluruh 38 file kasus
- File baru: scripts/build_index.py, scripts/migrate_to_frontmatter.py
- Dampak hilir: tidak ada. Format INDEX.md kompatibel ke belakang, cara Agent melakukan kueri tidak berubah.
- Perubahan alur kerja: saat menambah kasus tidak lagi memperbarui manual 6 tabel INDEX → cukup mengisi YAML frontmatter + menjalankan skrip.

### Perbaikan Lanjutan — Setelah Rilis v0.25.0 (2026-06-17)

- **build_index.py**: `=` → `→` (teks header INDEX.md menyelaraskan gaya penghubung)
- **_TEMPLATE.md** (5 commit fix):
  - Perbaikan format YAML frontmatter: komentar dipindah keluar frontmatter, indentasi/komentar sebaris dibersihkan, Block Style dinormalisasi
  - Kesalahan render setext heading: baris 19 `---` → `***` + baris kosong antara `extra_reference: []` dan `---`
  - `extra_strong`/`extra_reference` dikembalikan ke placeholder `[]` (konsisten dengan `styles`/`creative`)
- **build_index.py**: pertahanan terhadap `null` `scene_relations` (None → `[]`)

## [0.25.1] — 2026-06-17

### Validasi Keras Tipe Scene

- **build_index.py**: `validate()` menambah validasi tipe scene —— `primary_scene` tidak boleh kosong dan harus ada di `SCENE_TYPES`, hal yang sama untuk `secondary_scene` yang tidak kosong
- **WKW-ML.md**: `primary_scene` dari `custom (film seni / art-film)` → `custom`, "film seni" ditambahkan ke tags
- **PIXAR-LOGO.md**: `secondary_scene` dari `animation` → `studio-ad` (apakah animation dimasukkan ke SCENE_TYPES menunggu keputusan lanjutan)
- **_TEMPLATE.md**: baris penjelasan `primary_scene` / `secondary_scene` ditambah petunjuk batasan scene

---

## [0.24.0] — 2026-06-16

### Baru — Phase 14-17: 4 Kasus (Barang Mewah×CGI FMCG×Ekspansi Animasi LOGO)

**CHANEL-NO5-FILM — Chanel No.5 "The Film"**
- Tipe: commercial — kasus barang mewah pertama di pustaka kasus
- 203 baris / 14+ teknik × 5 dimensi peran × 2 strategi kreatif
- Inti: narasi bintang/pelarian=metafora produk, musikal tiga babak, Cinderella terbalik, backlight golden moment, Debussy Clair de Lune, strategi media $33M
- Mengisi: kategori barang mewah 0→1

**COCA-COLA-HAPPINESS-FACTORY — Coca-Cola "Happiness Factory"**
- Tipe: commercial — kasus FMCG CGI murni pertama di pustaka kasus
- 170 baris / 13+ teknik × 5 dimensi peran × 2 strategi kreatif
- Inti: epik mikro, produk=benda suci, pembangunan dunia CGI penuh, spektrum warna khusus lima dunia, visual murni tanpa dialog, render fluida+kaca
- Mengisi: ekspansi kategori CGI FMCG

**APPLE-EVENT-LOGO — Kumpulan LOGO Pembuka Apple Event**
- Tipe: logo-animation — kasus LOGO=merek acara
- 169 baris / 12+ teknik × 5 dimensi peran × 1 strategi kreatif
- Inti: LOGO=merek acara, kustomisasi per acara, sistem 17 gaya, partikel/logam cair/gambar tangan, 5 detik=busur emosi
- Mengisi: kutub kedua animasi LOGO (dibandingkan dengan NIO-10TH-LOGO)

**PIXAR-LOGO — LOGO Pembuka Pixar (Luxo Jr.)**
- Tipe: logo-animation — kasus LOGO=IP karakter
- 145 baris / 10+ teknik × 5 dimensi peran × 1 strategi kreatif
- Inti: LOGO=IP karakter, komedi fisik, IP merek 30 tahun, tanda suara tiga lapis, kustomisasi tiap film
- Mengisi: kutub ketiga animasi LOGO (karakterisasi)

### Cakupan Tipe
- commercial 23→25
- logo-animation 1→3
- Total kasus 32→38
- Kategori baru: barang mewah(1), CGI FMCG(1), ekspansi animasi LOGO(2)
- Spektrum tiga filosofi animasi LOGO selesai: NIO(wadah narasi) ↔ Apple(merek acara) ↔ Pixar(IP karakter)

---

## [0.23.0] — 2026-06-16

### Baru — Kasus NIO-10TH-LOGO (Sepuluh Tahun NIO × Grafis Gerak 3D × LOGO=Wadah Narasi)

**Kasus baru: NIO-10TH-LOGO — Terinspirasi dari 10, Pembaruan Identitas Sepuluh Tahun NIO**
- Tipe: logo-animation (animasi LOGO) — kasus animasi LOGO murni pertama di pustaka kasus
- 11+ teknik × 5 dimensi peran × 2 strategi kreatif
- Teknik inti: LOGO=wadah narasi, narasi potong cepat sembilan tonggak, transformasi material 3D berkelanjutan, render fisik nyata PBR, transisi portal bentuk O, komposisi tetap LOGO di tengah, progresi sembilan tahap spektrum warna khusus tonggak, jaringan cahaya partikel, sinkronisasi material SFX
- Ciri: 1:21, tahun 2024, Bilibili resmi NIO (76 ribu penayangan), 11 nilai merek di pembuka+9 tonggak di tengah+pengungkapan LOGO akhir, IO=10 (kreativitas tersembunyi), CGI 3D penuh tanpa pengambilan gambar nyata
- Nilai unik: kasus animasi LOGO murni pertama, kreativitas arkeologi LOGO IO=10, inovasi narasi transformasi material

### Cakupan Tipe
- label logo-animation 2→3 kasus (menambah animasi LOGO murni)
- Total kasus 31→32

---

## [0.22.0] — 2026-06-16

### Baru — Kasus ACHROMA (Grim Yacht Film × Generasi Alur Penuh AI × Narasi Metafora Warna × Film Pendek Sci-Fi)

**Kasus baru: ACHROMA — ACHROMA / Kehilangan Warna**
- Tipe: short-film (film pendek sci-fi AI) — kasus film pendek AI alur penuh+narasi lengkap pertama di pustaka kasus
- 11+ teknik × 5 dimensi peran
- Teknik inti: narasi metafora warna, busur narasi terkompresi enam bagian, estetika inkonsistensi AI, gerakan kamera virtual hasil AI, komposisi arsitektur simetris, gerakan kamera sudut rendah tekanan raksasa, narasi gradasi berwarna→skala abu, generasi alur penuh model difusi, ekstraksi warna transfer gaya, musik megah gaya Dune, desain senyap=keputusasaan
- Ciri: 2:03, tahun 2024, Grim Yacht Film, generasi alur penuh model difusi+transfer gaya, nyanyian etereal suara perempuan, busur narasi enam bagian(prolog→invasi→kehancuran→penemuan→perlawanan→kembali), narasi visual murni nol dialog
- Nilai unik: film pendek sci-fi AI alur penuh+narasi lengkap pertama, membentuk kontras "AI naratif vs AI eksperimental murni" dengan MACHINE-HALLUCINATION, penerapan tingkat buku teks metafora warna=harapan

### Cakupan Tipe
- short-film 1→2 (ekspansi film pendek sci-fi AI)
- Total kasus 30→31

---

## [0.21.0] — 2026-06-16

### Baru — Kasus MACHINE-HALLUCINATION (Refik Anadol × Patung Data AI × Penjelajahan Ruang Laten × Citra Eksperimental)

**Kasus baru: MACHINE-HALLUCINATION — Machine Hallucination / Halusinasi Mesin**
- Tipe: experimental (citra eksperimental) — tipe citra eksperimental pertama di pustaka kasus!
- 15+ teknik × 5 dimensi peran
- Teknik inti: narasi data, aliran visual murni non-naratif, halusinasi mesin sebagai struktur narasi, struktur progresi tiga bab, narasi non-antroposentris, gerakan kamera penjelajahan ruang virtual, perspektif kepadatan data, penerbangan berkelanjutan ruang laten, sudut pandang imersif orang pertama, progresi spektrum warna berbasis data, generasi berkelanjutan ruang laten GAN, medan partikel data, render patung data AI, pemetaan proyeksi multi-permukaan, musik elektronik ambien progresi tiga bab, sinkronisasi visual berbasis suara, musik generatif audio spasial
- Ciri: 5:36, pameran perdana ARTECHOUSE New York tahun 2019, Refik Anadol Studio, desain suara Kerim Karaoglu, proyeksi 360° 4 dinding+lantai, GAN dilatih pada 100M+ citra kota New York
- Nilai unik: memecah pola 29 kasus yang semuanya digerakkan narasi/iklan komersial/dokumenter, kasus patung data AI pertama, kasus visual murni tanpa dialog tanpa produk pertama, kasus proyeksi imersif 360° pertama, membentuk kontras "halusinasi mesin vs observasi manusia" dengan KOYAANISQATSI

### Cakupan Tipe
- experimental 0→1 (mengisi celah tipe terbesar pustaka kasus)
- Total kasus 29→30

---

## [0.20.0] — 2026-06-16

### Baru — Kasus APPLE-EDUCATION (Film Merek Pendidikan Apple × Narasi Kelas × Metafora CGI × Misi Merek)

**Kasus baru: APPLE-EDUCATION — Apple Education: Ready for every learning opportunity**
- Tipe: commercial (iklan tipe misi merek)
- 20+ teknik × 5 dimensi peran × 4 dimensi strategi kreatif
- Teknik inti: narasi cerita mikro kelas, narasi metafora CGI(kawanan burung beo Amazona), narasi misi merek, narasi produk mundur, narasi kreasi bersama guru-murid, fotografi kelas cahaya alami, gerakan kamera setinggi pandangan siswa, integrasi kawanan burung beo CGI, musik indie-pop orisinal
- Ciri: 1:47, 45,53 juta penayangan, guru Ms. Charlene, 15-20 siswa, metafora burung beo CGI untuk kreativitas, nol spesifikasi produk
- Nilai unik: kasus tipe misi merek pertama (berbeda dari film pengenalan produk 3C dan iklan kilat), kasus metafora hewan CGI pertama, kasus scene pendidikan pertama, kasus strategi "produk mundur=merek naik" pertama

### Baru — Kasus APPLE-EVENT-HIGHLIGHTS (Rangkuman Apple September Event × Tinjauan Cepat Produk × Narasi Kepadatan)

**Kasus baru: APPLE-EVENT-HIGHLIGHTS — Catch up quick | Apple September event highlights**
- Tipe: commercial (iklan tipe rangkuman acara peluncuran)
- 20+ teknik × 5 dimensi peran × 4 dimensi strategi kreatif
- Teknik inti: narasi tinjauan cepat produk, struktur kepadatan meningkat, penataan perbandingan produk, narasi informal suara perempuan, narasi informasi murni tanpa cerita,tembus pandang internal CGI, komposisi sejajar multi-produk, animasi visualisasi fungsi, narasi tempo cepat suara perempuan, strategi kompresi informasi
- Ciri: 2:35, 2,55 juta penayangan, 7 produk(2 menit 35 detik), pembuka Tim Cook, narasi tempo cepat suara perempuan(~190wpm), rasio kompresi 46:1
- Nilai unik: kasus rangkuman acara peluncuran pertama, kasus format tinjauan cepat multi-produk pertama, kasus narasi "tanpa cerita informasi murni" pertama, membentuk kontras ekstrem "misi vs informasi" "lambat vs cepat" "emosi vs fungsi" dengan APPLE-EDUCATION

### Cakupan Tipe
- commercial 20→23 (menambah film merek pendidikan×1 + rangkuman acara peluncuran×1)
- Total kasus: 27→29

## [0.19.0] — 2026-06-16

### Baru — Kasus APPLE-FLASH (Estetika Produk Kilat Apple × Perbandingan Dua Film AirPods Pro 3 + MacBook Neo all-new)

**Kasus baru: APPLE-FLASH — Estetika Produk Kilat Apple (analisis perbandingan dua video)**
- Tipe: commercial (iklan produk sangat pendek, total 1 menit 23 detik)
- 20+ teknik × 5 dimensi peran × 5 dimensi strategi kreatif
- Teknik inti: narasi daftar fitur, narasi digerakkan musik, narasi audiovisual murni tanpa voiceover, koreografi tangan pengambilan atas, tubuh sebagai wadah produk, spektrum warna elektronik neon, transisi glitch kerusakan digital, komposit animasi geometri abstrak, penggerak bass drum elektronik, musik indie-pop, pukulan sinkron foley
- Ciri: AirPods Pro 3 (48s, 2,81 juta penayangan) + MacBook Neo all-new (35s, 4,88 juta penayangan), keduanya tanpa voiceover tradisional, penyuntingan digerakkan musik, hamparan teks menyampaikan info produk
- Sumber: video resmi YouTube melalui analisis video_analyze dua putaran (pengodean H.264, berhasil menghindari jebakan av1)
- Nilai unik: kasus analisis perbandingan gabungan dua video pertama, mengekstrak "formula kilat" film sangat pendek Apple (digerakkan musik+tanpa voiceover+hamparan teks+interaksi tubuh), menunjukkan penerapan berbeda formula yang sama pada produk wearable vs laptop
- Penambahan cakupan tipe: commercial×21 (total 27 kasus, enumerasi tipe tidak berubah)

### Pelajaran Kunci

- **video_analyze dapat digunakan untuk video berkode H.264** (sebelumnya mengira DeepSeek tidak mendukung video_analyze, ternyata pengodean av1 menyebabkan error 400/413)
- **Android client dapat menghindari deteksi bot YouTube** (`--extractor-args "youtube:player_client=android"`)
- **Penggabungan film sangat pendek (<1 menit) efisien**: dua film pendek berpasangan diurai menjadi satu kasus, ekstraksi teknik fokus pada "formula bersama" bukan pengulangan per film

## [0.18.0] — 2026-06-15

### Baru — Kasus IPAD-AIR-M4 (iPad Air M4 × Narasi Integrasi Scene × Jangkar Visual Ungu × M4)

**Kasus baru: IPAD-AIR-M4 — Introducing iPad Air with M4**
- Tipe: commercial (film pengenalan produk 3C)
- 20 teknik × 5 dimensi peran × 4 dimensi strategi kreatif
- Teknik inti: narasi integrasi scene, montase kehidupan terfragmentasi, produk sebagai aksesori scene, sudut rendah menengadah keseharian, pencahayaan layar bercahaya sendiri, transisi scene tipe penghalang, musik folk indie, integrasi alami suara ambien
- Ciri: 1:10, iPad Air ungu, chip M4, Magic Keyboard, pergantian 6+ scene, narasi hidup adalah kreasi
- Sumber: video resmi YouTube melalui analisis multi-frame vision_analyze (DeepSeek tidak mendukung video_analyze, menggunakan ekstraksi frame 1fps+analisis vision sebagai pengganti)
- Nilai unik: kasus narasi "integrasi scene" pertama (produk disembunyikan dalam scene bukan diekstraksi untuk dipamerkan), kasus transisi tipe penghalang pertama, kasus strategi tanda visual ungu pertama, membentuk sistem kontras "melayang suci vs integrasi kehidupan" dengan IPHONE-AIR

### Baru — Kasus IPHONE-AIR (iPhone Air × Narasi Sangat Tipis × Estetika Melayang × A19 Pro)

**Kasus baru: IPHONE-AIR — Introducing iPhone Air**
- Tipe: commercial (film pengenalan produk 3C)
- 21 teknik × 5 dimensi peran × 4 dimensi strategi kreatif
- Teknik inti: narasi sangat tipis, metafora melayang tanpa bobot, narasi anatomi industri, pengungkapan sorotan chip, sudut pandang nol profil samping, CGI ledakan penguraian, render sorotan chip, narasi visual murni tanpa voiceover
- Ciri: 2:30, 8 juta penayangan, chip A19 Pro, tanpa voiceover, musik Clark "Lambent Rag"
- Sumber: video resmi YouTube melalui analisis multi-frame vision_analyze
- Nilai unik: kasus pembesaran ekstrem atribut tunggal "tipis adalah keyakinan" pertama, kasus narasi visual murni tanpa voiceover pertama, kasus pengungkapan sorotan chip (ritual pengungkapan jantung) pertama, membentuk sistem kontras "desain vs manufaktur" dengan IPHONE17PRO

---

## [0.16.0] — 2026-06-15

### Baru — Kasus MACBOOK-NEO (Pengenalan Produk MacBook Neo × Narasi Dekonstruksi-Rekonstruksi × Interaksi Tangan × $599)

**Kasus baru: MACBOOK-NEO — Hello, MacBook Neo**
- Tipe: commercial (film pengenalan produk 3C)
- 25+ teknik × 5 dimensi peran × 4 dimensi strategi kreatif
- Teknik inti: narasi dekonstruksi-rekonstruksi, narasi jangkar harga, gerakan kamera interaksi tangan, bidikan perakitan stop-motion, CGI komponen terbang masuk untuk perakitan, animasi perwujudan ikon, komposit interaksi tangan virtual-nyata, spektrum warna empat warna muda, voiceover suara pria hangat
- Ciri: 3:50, 4 pilihan warna(Citrus/Blush/Indigo/Silver), chip A18 Pro, daya tahan 16 jam, harga awal $599, tangan sekitar 40% bingkai
- Sumber: video resmi YouTube melalui analisis mendalam video_analyze dua putaran
- Nilai unik: kasus produk kelas pemula pertama, kasus strategi jangkar harga pertama, kasus digerakkan interaksi tangan pertama, kasus strategi empat warna muda pertama

**Pembaruan metadata**
- metadata/registry.yaml: +9 baris, Total files: 65→66, Phase 8: 8→9
- references/cases/INDEX.md: +1 baris registri utama, +4 teknik narasi, +5 teknik bidikan, +3 teknik warna, +5 teknik efek khusus, +4 teknik suara, +4 teknik iklan kreatif, perluasan 5 gaya, perluasan 6 dimensi peran
- SKILL.md: version 0.15.0→0.16.0

**Statistik**: kasus 25→26 (film×4, commercial×18, short-film×1, music-video×1, animation×1, documentary×1)

## [0.15.0] — 2026-06-15

### Baru — Kasus IPHONE17PRO (Pengenalan Produk iPhone 17 Pro × Narasi Proses Manufaktur × Estetika Industri 3C)

**Kasus baru: IPHONE17PRO — Introducing iPhone 17 Pro**
- Tipe: commercial (film pengenalan produk 3C)
- 25+ teknik × 5 dimensi peran × 4 dimensi strategi kreatif
- Teknik inti: narasi proses manufaktur, penuturan diri desain industri, makro CNC paduan aluminium, gerakan kameratembus pandang internal, larik bullet time, CGI pembentukan utuh Unibody, visualisasi sirkulasi uap-cair pelat uap, sinkronisasi multi-kamera Genlock, ritme digerakkan foley industri, voiceover penuturan diri VP perempuan
- Ciri: 3:57, struktur 5 bagian(proses manufaktur→kinerja inti→uji ketahanan→praktik pencitraan→pameran produk jadi), VP Molly Anderson tampil menjelaskan, 3 pilihan warna titanium
- Sumber: video resmi YouTube melalui analisis mendalam video_analyze dua putaran
- Nilai unik: kasus proses manufaktur produk 3C pertama, kasus proses pembentukan utuh Unibody pertama, kasus endorsement nyata VP pertama, kasus teknologi Genlock pertama

**Pembaruan metadata**
- metadata/registry.yaml: +9 baris, Total files: 64→65, Phase 8: 7→8
- references/cases/INDEX.md: +1 baris registri utama, +5 teknik narasi, +6 teknik bidikan, +3 teknik warna, +5 teknik efek khusus, +4 teknik suara, +4 teknik iklan kreatif, +1 label gaya(cinematic), perluasan 4 gaya, perluasan 6 dimensi peran
- SKILL.md: version 0.14.0→0.15.0, kasus 24→25

**Statistik**: kasus 24→25 (film×4, commercial×17, short-film×1, music-video×1, animation×1, documentary×1), menambah label gaya cinematic ✅

## [0.14.0] — 2026-06-15

### Baru — Kasus PUDONG-CAT (POV Kucing Oranye × Estetika Wes Anderson × Generasi AI × Peradaban Kota)

**Kasus baru: PUDONG-CAT — Pudong Beradab·Edisi Kucing Oranye**
- Tipe: commercial (film promosi peradaban kota)
- 20+ teknik × 5 dimensi peran × 4 dimensi strategi kreatif
- Teknik inti: narasi perilaku beradab, narasi hasil AI, estetika narasi Wes Anderson, sistem komposisi simetri absolut, gerakan kamera planar, montase layar terbagi banyak, spektrum warna makaron Wes Anderson, penggabungan material multi-pipeline AI, narasi peradaban tanpa birokrasi
- Ciri: 1:20, 16 scene, hasil AI penuh(Kling/Luma/Runway), kucing oranye sebagai duta peradaban, 7 kali montase layar terbagi
- Sumber: file video lokal melalui analisis mendalam video_analyze dua putaran
- Nilai unik: kasus film promosi hasil AI pertama, kasus estetika Wes Anderson pertama, kasus komunikasi pemerintah tanpa birokrasi pertama

**Pembaruan metadata**
- metadata/registry.yaml: +7 baris, Total files: 63→64, Phase 8: 6→7
- references/cases/INDEX.md: +1 baris registri utama, +3 teknik narasi(termasuk penggabungan duta hewan/POV kucing/simbolisasi landmark), +5 teknik bidikan, +3 teknik warna, +4 teknik efek khusus, +4 teknik suara, +4 teknik iklan kreatif, +1 label gaya(whimsical), perluasan 4 gaya
- SKILL.md: version 0.13.0→0.14.0

**Statistik**: kasus 23→24 (film×4, commercial×16, short-film×1, music-video×1, animation×1, documentary×1), menambah label gaya whimsical ✅

## [0.13.0] — 2026-06-15

### Baru — Kasus BJIFF-SWIFT (POV Burung Walet × Landmark Beijing × Film Bersarang × Festival Film Beijing)

**Kasus baru: BJIFF-SWIFT — Film Promosi Burung Walet Festival Film Internasional Beijing ke-16**
- Tipe: commercial (film promosi festival film)
- 20+ teknik × 5 dimensi peran × 4 dimensi strategi kreatif
- Teknik inti: narasi film bersarang, narasi penghormatan sejarah film, film adalah kota, POV burung walet pandangan burung, fisikalisasi film, transformasi bangunan→peralatan film, suara langsung lokasi syuting, keheningan napas bioskop, pengungkapan slogan tertunda
- Ciri: 1:31, 11 scene, penggabungan burung walet CG+pemandangan nyata, penghormatan Red Sorghum/Crouching Tiger, Hidden Dragon, progresi nada warna tiga tahap, transisi papan clapper
- Sumber: file video lokal melalui analisis mendalam video_analyze dua putaran
- Nilai unik: kasus film promosi festival film pertama, kasus narasi film bersarang pertama, kasus penggabungan hewan CG+pemandangan nyata pertama

**Pembaruan metadata**
- metadata/registry.yaml: +7 baris, Total files: 62→63, Phase 8: 5→6
- references/cases/INDEX.md: +1 baris registri utama, +3 teknik narasi(termasuk penggabungan duta hewan/simbolisasi landmark), +5 teknik bidikan, +4 teknik warna, +4 teknik efek khusus, +4 teknik suara, +4 teknik iklan kreatif, +1 label gaya(cinematic), perluasan 5 gaya
- SKILL.md: version 0.12.0→0.13.0

**Statistik**: kasus 22→23 (film×4, commercial×15, short-film×1, music-video×1, animation×1, documentary×1), menambah label gaya cinematic ✅

## [0.12.0] — 2026-06-15

### Baru — Kasus VOLCENGINE-FL (POV Roller Coaster × Landmark Wuhan × Cyber Guochai × Konferensi AI)

**Kasus baru: VOLCENGINE-FL — Film Promosi Tur Inovasi AI Volcano Engine Force Link·Stasiun Wuhan**
- Tipe: commercial (film promosi konferensi AI)
- 20+ teknik × 5 dimensi peran × 4 dimensi strategi kreatif
- Teknik inti: narasi POV roller coaster, narasi perjalanan ruang-waktu, narasi raksasa simbol budaya, narasi metafora kemampuan AI, bidikan subjektif POV sepanjang film, spektrum warna cyber guochao, pipeline POV roller coaster CG penuh, penggabungan musik Tiongkok+EDM
- Ciri: 1:04, 13 scene landmark Wuhan, POV tanpa putus sepanjang film, pergantian suhu warna 5 tahap hangat→dingin→hangat, jalur audio progresi lonceng bianzhong→elektronik
- Sumber: file video lokal melalui analisis mendalam video_analyze dua putaran (perlu kompresi ffmpeg sebelum analisis)
- Nilai unik: kasus POV roller coaster CG penuh pertama, kasus gaya cyber guochao pertama, kasus narasi undangan konferensi AI pertama

**Pembaruan metadata**
- metadata/registry.yaml: +7 baris (1 entri kasus), Total files: 61→62, Phase 8: 4→5
- references/cases/INDEX.md: +1 baris registri utama, +4 teknik narasi(termasuk penggabungan simbolisasi landmark), +5 teknik bidikan, +4 teknik warna, +4 teknik efek khusus, +4 teknik suara, +4 teknik iklan kreatif, +1 label gaya(futuristic), perluasan 6 gaya
- SKILL.md: version 0.11.0→0.12.0

**Statistik**: kasus 21→22 (film×4, commercial×14, short-film×1, music-video×1, animation×1, documentary×1), menambah label gaya futuristic ✅

## [0.11.0] — 2026-06-15

### Baru — Kasus LJZ-COFFEE (Model Miniatur × Festival Kopi × Narasi Merek Kota)

**Kasus baru: LJZ-COFFEE — Film Promosi Sepuluh Tahun Festival Budaya Kopi Lujiazui**
- Tipe: commercial (film promosi acara festival)
- 20+ teknik × 5 dimensi peran × 4 dimensi strategi kreatif
- Teknik inti: narasi kota miniatur, simbolisasi landmark, narasi perayaan merek, penambahan elemen per bidikan, tilt-shift pandangan atas miniatur, komposit cairan+penggabungan miniatur, sistem spektrum warna kopi, hegemoni emosi nada hangat, ritme digerakkan foley peralatan
- Ciri: 0:37, 14 scene miniatur, model skala 1:100-1:200, 90% nada hangat, visual murni tanpa voiceover+musik+penggerak foley
- Sumber: file video lokal dibuat melalui analisis mendalam video_analyze dua putaran
- Nilai unik: pertama kali memasukkan teknik seni model miniatur, narasi transformasi landmark kota, sistem spektrum warna kategori kopi

**Pembaruan metadata**
- metadata/registry.yaml: +7 baris (1 entri kasus), Total files: 60→61, Phase 8: 3→4
- references/cases/INDEX.md: +1 baris registri utama, +4 teknik narasi, +5 teknik bidikan, +4 teknik warna, +4 teknik efek khusus, +4 teknik suara, +4 teknik iklan kreatif, +1 label gaya(playful), perluasan 5 gaya(dreamy/colorful/heartwarming/surreal), tabel dimensi peran diperbarui seluruhnya
- SKILL.md: version 0.10.1→0.11.0

**Statistik**: kasus 20→21 (film×4, commercial×13, short-film×1, music-video×1, animation×1, documentary×1), menambah label gaya playful ✅

## [0.10.1] — 2026-06-15

### Baru — Kasus LOUVRE-MAP (Film Promosi Pameran × Narasi Sudut Pandang Kucing)

**Kasus baru: LOUVRE-MAP — Film Promosi Pameran Louvre×Museum Seni Pudong "Keajaiban Pola"**
- Tipe: commercial (film promosi pameran budaya)
- 16+ teknik × 5 dimensi peran × 2 dimensi strategi kreatif
- Teknik inti: narasi duta hewan, montase dua kota, transisi pantulan(permukaan air/kaca), transisi iris lingkaran piring porselen, penggabungan kucing CG+pemandangan nyata, hegemoni warna dua warna biru-emas
- Ciri: 1:18, kucing putih menghubungkan dua kota Paris→Shanghai, desain suara terkendali tanpa suara kucing, penggabungan tiga lapis CG+pengambilan nyata+ilustrasi
- Sumber: dibagikan pengguna X/Twitter @Khazix0918, setelah video diunduh dianalisis mendalam melalui video_analyze

**Pembaruan metadata**
- metadata/registry.yaml: +9 baris (1 entri kasus), Total files: 59→60
- references/cases/INDEX.md: +1 baris registri utama, +5 teknik narasi, +4 teknik bidikan, +2 teknik warna, +3 teknik efek khusus, +3 teknik suara, +2 teknik iklan kreatif, +1 label gaya(elegant)
- SKILL.md: version 0.10.0→0.10.1

**Statistik**: kasus 19→20, menambah label gaya elegant, pertama kali menggunakan cara unduh video+analisis AI untuk membuat kasus ✅

## [0.10.0] — 2026-06-15

### Baru — Phase 8: 3 Kasus × 3 Tipe Baru (music-video / animation / documentary)

**Kasus baru: OKGO-TOM — OK Go "The One Moment" (music-video)**
- Membuka contoh pertama tipe music-video
- 17+ teknik × 5 dimensi peran × 6 dimensi strategi kreatif
- Teknik inti: narasi waktu terkompresi ekstrem, fotografi kecepatan sangat tinggi 6000fps, rantai pewaktuan presisi 318 peristiwa, narasi visualisasi musik, pengambilan nyata penuh nol CGI
- Ciri: waktu nyata 4.2s→slow motion 4min, proyek satu bidikan sekali jalan, kehancuran adalah kreasi

**Kasus baru: PIPER — Pixar "Piper" (animation)**
- Membuka contoh pertama tipe animation
- 17+ teknik × 5 dimensi peran
- Teknik inti: narasi pertumbuhan tanpa dialog, render tingkat foto, epik mikro, hamburan bawah permukaan SSS bulu, Foley menggantikan dialog
- Ciri: 6min tanpa dialog, Film Animasi Pendek Terbaik Oscar 2017, gaya nada hangat+photorealistic

**Kasus baru: KOYAANISQATSI — "Koyaanisqatsi" (documentary)**
- Membuka contoh pertama tipe documentary
- 15+ teknik × 5 dimensi peran
- Teknik inti: montase adalah argumen, narasi fotografi selang waktu, musik minimalis Philip Glass, narasi epik tanpa protagonis, oposisi industri vs alam
- Ciri: 86min tanpa dialog tanpa voiceover, citra murni+musik, pengambilan nyata film murni tahun 1982

**Pembaruan metadata**
- metadata/registry.yaml: +24 baris (3 entri kasus), Total files: 56→59
- references/cases/INDEX.md: +3 baris registri utama, +13 teknik narasi, +11 teknik bidikan, +8 teknik warna, +9 teknik efek khusus, +9 teknik suara, +2 teknik iklan kreatif, +5 label gaya, tabel dimensi peran diperbarui seluruhnya
- SKILL.md: version 0.9.0→0.10.0

**Statistik**: kasus 16→19 (film×4, commercial×11, short-film×1, music-video×1, animation×1, documentary×1), tipe 5/8→8/8 cakupan penuh ✅

---

## [0.9.0] — 2026-06-15

### Baru — Phase 9: Sistem Validasi Gerbang Tahap

**metadata/phase_gates.yaml — Deklarasi aturan gerbang**
- Kondisi masuk 6 tahap (phase_2 ~ phase_7)
- Setiap tahap mendefinisikan: requires_approved_sections (rantai _meta.director_approved section prasyarat), required_fields (gerbang keras), warn_if_empty (pengingat lunak)
- YAML deklaratif, sumber aturan validate_state.py

**scripts/validate_state.py — Skrip validasi gerbang**
- Alat CLI: `python scripts/validate_state.py --input <project-state.json> --phase <2-7> [--quiet]`
- Isi pemeriksaan: kelengkapan rantai persetujuan section, field wajib tidak kosong, pengingat field yang disarankan, kelengkapan persetujuan storyboard panel (phase_7)
- Format keluaran: keluaran terstruktur yang dapat ditindaklanjuti Agent (berlapis BLOCKERS / WARNINGS / INFO)
- Kode keluar: 0=PASS (dapat masuk tahap), 1=BLOCKED (perlu memperbaiki tahap prasyarat)

**references/pipelines/default.md — Pembaruan dokumen pipeline**
- "Urutan operasi" Phase 2-7 masing-masing ditambah langkah 0: pemeriksaan gerbang
- Saat terblokir menunjukkan kembali ke tahap prasyarat mana untuk diperbaiki
- Gerbang Phase 7 menggantikan checklist manual `_meta.director_approved` semula (langkah 1 dipertahankan sebagai konfirmasi ganda)

**Pembaruan metadata**
- metadata/registry.yaml: +2 baris (phase_gates.yaml + validate_state.py), Total files: 54→56
- metadata/dependencies.yaml: +2 pasang relasi dependensi (phase_gates→validate_state / schema→validate_state), downstream default.md ditambah phase_gates.yaml

### Cakupan Dampak
- File baru: metadata/phase_gates.yaml, scripts/validate_state.py (2)
- File yang diubah: metadata/registry.yaml, metadata/dependencies.yaml, references/pipelines/default.md, metadata/CHANGELOG.md (4)
- Dampak hilir: tidak ada. validate_state.py adalah alat baca murni, tidak mengubah file apa pun yang sudah ada.

### Panduan Migrasi
- Tidak perlu migrasi. Kedua contoh project-state.json sudah lolos validasi semua tahap (exit_code=0).
- Dalam eksekusi pipeline ditambah langkah gerbang wajib, Agent perlu menjalankan skrip validasi sebelum masuk Phase 2-7.

---

## [0.8.1] — 2026-06-12

### Peningkatan Dokumen — README + Panduan Pembuatan Gambar + Matriks Alat

**README.md — Penambahan pengantar cakupan scene**
- Di antara "Alur Kerja" dan "Pustaka Kasus" ditambah tabel "Scene yang Dicakup"
- Mencakup 5 scene: iklan studio / demo produk /pertunjukan LOGO / pengaturan sci-fi / film pendek seni(kustom)
- Setiap scene ditandai posisi + satu kalimat + referensi dokumen scene

**image-gen-guide.md — Menambahkan tolok ukur model arus utama**
- Tabel referensi cepat alat ditambah: ChatGPT Image (GPT-4o), NanoBanana (Google), Jimeng
- Header alat yang berlaku diperbarui, mencakup 7 alat yang ada saat ini

**tool-matrix.md — Perluasan gambaran umum kemampuan alat**
- Menambahkan 4 alat domestik/baru: LibTV (liblib.tv), TAPNOW, Jimeng, happyhorse (Kuaima Alibaba)
- Header cakupan alat diperluas dari 6 menjadi 10

### Cakupan dampak
- README.md (+14 baris)
- references/media/image-gen-guide.md (+3 baris, pembaruan header)
- references/media/tool-matrix.md (+4 baris, pembaruan header)

## [0.8.0] — 2026-06-12

### Ditambahkan — Phase 7: Perluasan kasus iklan tolok ukur internasional (prioritas 2, 4 kasus)

**Honda — `references/cases/HONDA-COG.md` (330+ baris)**
- Disutradarai Antoine Bardou-Jacquet, epik rekayasa syuting nyata tanpa CGI dengan 84 komponen Accord
- 16+ teknik × 5 dimensi peran: narasi reaksi berantai / komponen produk sebagai karakter / struktur ketegangan domino / manajemen probabilitas 606 kali / pelacakan makro / perkusi mekanis / tanpa musik latar tanpa narasi / strategi kelaparan suara / komponen sebagai merek / penemuan informasi secara mandiri
- Tabel perbandingan nada warna 5 adegan (ruang minimalis putih polos) + teknik manajemen probabilitas syuting nyata 606 kali + strategi merek penemuan informasi secara mandiri
- Mengisi celah: 🎯 Iklan mesin Rube Goldberg (pertama di seluruh pustaka)

**Guinness — `references/cases/GUINNESS-SURFER.md` (370+ baris)**
- Disutradarai Jonathan Glazer, puncak mutlak iklan metafora murni — terpilih sebagai "iklan terbaik sepanjang masa"
- 17+ teknik × 5 dimensi peran: narasi metafora merek / menunggu sebagai narasi / sama sekali tanpa produk / narasi sastra ala Moby Dick / sinematografi epik hitam-putih / puncak ombak sebagai karakter / kontras ombak raksasa dan manusia kecil / dorongan elektronik gelap (Leftfield) / ritmisasi narasi / strategi universalitas rangkap tiga / mendobrak konvensi kategori
- Tabel perbandingan nada warna 5 adegan (estetika perak halida hitam-putih polos) + VFX kuda putih di dalam ombak + busur suara tiga tingkat
- Mengisi celah: 🎯 Iklan metafora murni tanpa produk (pertama di seluruh pustaka) / 🎯 Estetika iklan hitam-putih (pertama di seluruh pustaka)

**Apple — `references/cases/APPLE-1984.md` (400+ baris)**
- Disutradarai Ridley Scott, revolusi manifesto merek yang ditayangkan sekali saja di Super Bowl — menentukan positioning merek Apple selama 40 tahun ke depan
- 17+ teknik × 5 dimensi peran: narasi distopia / struktur manifesto merek / model konflik musuh vs kita / kompresi perjalanan pahlawan / estetika fiksi ilmiah industri / komposisi antrean vs individu / Big Brother berskala super / syuting nyata ledakan termit / drone industri yang menekan / mode narasi ramalan / strategi penayangan sekali saja / pembangunan mitos merek
- Tabel perbandingan nada warna 5 adegan (distopia biru-abu + simbol kebebasan putih-merah) + VFX syuting nyata murni tahun 1984 + strategi reframe konflik musuh vs kita
- Mengisi celah: 🎯 Iklan tipe manifesto merek (pertama di seluruh pustaka) / 🎯 Strategi penayangan sekali saja di Super Bowl (pertama di seluruh pustaka)

**IKEA — `references/cases/IKEA-LAMP.md` (380+ baris)**
- Disutradarai Spike Jonze, iklan anti-iklan — paruh pertama membuat penonton patah hati karena sebuah lampu meja, paruh kedua menertawakan emosi tersebut
- 16+ teknik × 5 dimensi peran: humanisasi benda / jebakan pembalikan emosi / narasi anti-iklan / peralihan nada puitis → satir / sudut pandang POV lampu meja / sinematografi emosi malam hujan / tanpa efek khusus adalah efek khusus / piano sangat emosional yang dipotong keras / narasi dry yang rasional / iklan anti-iklan / swacemooh konsumerisme / peledakan lembut dinding keempat
- Tabel perbandingan nada warna 5 adegan (malam hujan biru dingin vs interior kuning hangat) + transisi pemotongan keras musik "emosi → rasional" + strategi swacemooh konsumerisme
- Mengisi celah: 🎯 Anti-iklan/meta-iklan (pertama di seluruh pustaka) / 🎯 Narasi humanisasi benda (pertama di seluruh pustaka) / 🎯 Dua kasus sutradara Spike Jonze (membentuk kontras gaya dengan APPLE-WH)

### Diubah — Sinkronisasi seluruh tabel INDEX.md + registry

- Registri utama: +4 baris (total 16 kasus)
- Tabel teknik narasi: +17 entri → total 55 entri
- Tabel bahasa kamera: +15 entri → total 54 entri
- Tabel warna/desain artistik: +10 entri → total 37 entri
- Tabel bahasa efek khusus: +9 entri → total 38 entri
- Tabel desain suara: +12 entri → total 40 entri
- Tabel iklan kreatif: +13 entri → total 33 entri
- Tabel adegan→kasus: penguatan sci-fi/studio-ad/product-demo (+4 kasus)
- Tabel gaya/emosi: +tag poetic + penguatan kasus melancholic/surreal → total 17 tag
- Tabel dimensi peran: 6 peran semuanya diperbarui, kasus wajib tonton tiap peran bertambah menjadi 11-12

### Gambaran umum cakupan celah 4 kasus

| Celah | Kasus | Keunikan |
|------|------|--------|
| Iklan mesin Rube Goldberg | HONDA-COG | Tanpa CGI, 606 kali syuting nyata + rantai 84 komponen |
| Iklan metafora murni tanpa produk | GUINNESS-SURFER | Iklan terbaik sepanjang masa + epik selancar hitam-putih |
| Iklan tipe manifesto merek | APPLE-1984 | Penayangan sekali saja di Super Bowl + menentukan 40 tahun Apple |
| Anti-iklan/meta-iklan | IKEA-LAMP | Jebakan pembalikan emosi + peledakan lembut dinding keempat |

### Tonggak total kasus: 8 → 12 → 16

Phase 6: 8 kasus → Phase 7-P1: 12 kasus → Phase 7-P2: 16 kasus (pelipatgandaan selesai)

---

## [0.7.0] — 2026-06-12

### Ditambahkan — Phase 7: Perluasan kasus iklan tolok ukur internasional (4 file kasus, prioritas 1)

**Old Spice — `references/cases/OLDSPICE-MAN.md` (230+ baris)**
- Disutradarai Tom Kuntz, revolusi viral iklan komedi satu shot 33 detik
- 14+ teknik × 5 dimensi peran: transisi verbal tanpa jahitan / mendobrak dinding keempat / rantai logika absurd / rumus ritme komedi (1 punchline/3s) / ilusi satu shot berkelanjutan / tubuh sebagai wadah produk / ritme narasi bariton / strategi pembesaran absurd / rumus viral satu kalimat
- Tabel perbandingan nada warna 5 adegan (kamar mandi putih polos→pantai keemasan) + teknik penyambungan transisi frame matching + model penjualan humor 3 langkah
- Mengisi celah: 🎯 Iklan komedi/humor (pertama di seluruh pustaka)

**John Lewis — `references/cases/JOHNLEWIS-PENGUIN.md` (250+ baris)**
- Disutradarai Dougal Wilson, tolok ukur narasi emosional Natal 2 menit
- 15+ teknik × 5 dimensi peran: struktur akumulasi emosi (90% akumulasi→5% pelepasan) / sudut pandang anak / pelepasan 3 langkah akhir yang berbalik / juru bicara emosi nonmanusia / penggabungan animasi penguin CGI + syuting nyata / strategi aransemen lagu cover / narasi musik tanpa dialog / kemunculan merek dalam keheningan
- Tabel perbandingan nada warna 5 adegan (rumah hangat cokelat kayu gelap→pelepasan cahaya pagi keemasan) + teknik pencocokan pencahayaan HDRI + strategi merek tak terlihat
- Mengisi celah: 🎯 Iklan emosional narasi panjang (pertama di seluruh pustaka)

**Sony Bravia — `references/cases/SONY-BALLS.md` (230+ baris)**
- Disutradarai Nicolai Fuglsig, revolusi visual syuting nyata tanpa CGI dengan 250 ribu bola pantul
- 14+ teknik × 5 dimensi peran: visual murni tanpa narasi / progresi 4 langkah metafora produk / Show-Don't-Tell yang ekstrem / sinematografi kecepatan ultra-tinggi 1000fps / panorama sudut lebar 23 posisi kamera / aransemen spektrum warna / pengaturan syuting nyata tanpa CGI / strategi kontras musik (Heartbeats) / iklan tipe metafora murni
- Tabel perbandingan nada warna 6 adegan (pemandangan jalan abu-abu→pita warna spektrum) + rumus adaptasi lagu menjadi nonelektronik
- Mengisi celah: 🎯 Iklan tipe tontonan visual (pertama di seluruh pustaka)

**Volvo Trucks — `references/cases/VOLVO-SPLIT.md` (240+ baris)**
- Disutradarai Andreas Nilsson, Van Damme melakukan split di antara dua truk yang berjalan mundur
- 15+ teknik × 5 dimensi peran: desain informasi minimalis (3 titik informasi) / demonstrasi produk sebagai narasi / pengambilan udara satu shot sampai akhir / komposisi epik simetris / momen keemasan fajar / kontras musik Enya / pembuktian kepercayaan ekstrem / rumus viral satu kalimat
- Tabel perbandingan nada warna 4 adegan (minimalis tiga warna: emas/abu-abu/perak) + audio pemisahan spektrum lapisan informasi + model demonstrasi produk sebagai pertunjukan
- Mengisi celah: Peningkatan "performativisasi" iklan tipe demonstrasi produk

### Diubah — Sinkronisasi seluruh tabel INDEX.md + registry

- Registri utama: +4 baris (total 12 kasus)
- Tabel teknik narasi: +15 entri → total 38 entri
- Tabel bahasa kamera: +14 entri → total 39 entri
- Tabel warna/desain artistik: +13 entri → total 27 entri
- Tabel bahasa efek khusus: +12 entri → total 29 entri
- Tabel desain suara: +13 entri → total 28 entri
- Tabel iklan kreatif: +14 entri → total 20 entri
- Tabel adegan→kasus: penguatan studio-ad/product-demo (+4 kasus)
- Tabel gaya/emosi: +humorous + absurd + heartwarming → total 15 tag
- Tabel dimensi peran: 6 peran semuanya diperbarui, kasus wajib tonton tiap peran bertambah menjadi 7-9

### Tingkat cakupan celah

| Jenis celah | Phase 6 | Phase 7 | Status |
|---------|---------|---------|------|
| Iklan komedi/humor | 0 | 1 (OLDSPICE-MAN) | ✅ Sudah tercakup |
| Iklan emosional narasi panjang (60-120s) | 0 | 1 (JOHNLEWIS-PENGUIN) | ✅ Sudah tercakup |
| Iklan tipe tontonan visual (CG murni/sinematografi khusus) | 0 | 1 (SONY-BALLS) | ✅ Sudah tercakup |
| Tipe manifesto merek | 1 (sebagian) | 1 (NIKE-YCS) | ⚠️ Tercakup sebagian |
| Tipe viral/penyebaran sosial (≤30s) | 0 | 1 (OLDSPICE-MAN) | ✅ Sudah tercakup |

### Statistik

| Indikator | Phase 6 | Phase 7 | Kenaikan |
|------|---------|---------|------|
| Total kasus | 8 | 12 | +4 |
| Kasus iklan | 3 | 7 | +4 |
| Total file | 46 | 50 | +4 |
| Cakupan dimensi peran | 5/5 | 5/5 | — |
| Jumlah tabel indeks | 10 | 10 | — |

### Analisis dampak

- File yang terdampak: `SKILL.md`, `metadata/registry.yaml`, `metadata/CHANGELOG.md`, `references/cases/INDEX.md`
- File baru: 4 (OLDSPICE-MAN.md / JOHNLEWIS-PENGUIN.md / SONY-BALLS.md / VOLVO-SPLIT.md)
- Dampak hilir: tabel routing SKILL.md tidak perlu diubah (referensi silang INDEX.md berlaku otomatis)

### Panduan migrasi

- Tidak perlu migrasi. Semua file Phase 0-6 tetap tidak berubah, Phase 7 bersifat penambahan murni.
- Keempat file kasus semuanya mengikuti format `_TEMPLATE.md`, ≥200 baris / ≥12 teknik / cakupan penuh 5 dimensi peran.

---

## [0.6.0] — 2026-06-12

### Ditambahkan — Phase 6: Perluasan kasus film hardcore (3 file kasus)

**In the Mood for Love — `references/cases/WKW-ML.md` (240+ baris)**
- Spesimen pamungkas estetika Wong Kar-wai, 15+ teknik × 5 dimensi peran
- Teknik inti: narasi ruang kosong / struktur repetisi / komposisi bingkai (sudut pandang mengintip) / jejak langkah rana lambat / narasi warna cheongsam / jangkar musik
- Tabel perbandingan nada warna 7 adegan + sistem pemetaan 23 set cheongsam→emosi + analisis kepadatan visual kertas dinding
- Mengisi celah: genre film seni pertama kali dimasukkan ke pustaka kasus

**The Wandering Earth — `references/cases/WANDERING-E.md` (250+ baris)**
- Tolok ukur estetika rekayasa fiksi ilmiah hardcore Tiongkok, 16+ teknik × 5 dimensi peran
- Teknik inti: heroisme kolektif / rumus skala benda raksasa (manusia 1,8m→Bumi 12.742km) / sistem nada warna lima domain / VFX api mesin planet / infrasonik dengungan frekuensi rendah
- Tabel perbandingan nada warna 6 adegan + filosofi desain nuansa kehidupan kota bawah tanah + kawanan kendaraan pengangkut Boids
- Mengisi celah: estetika fiksi ilmiah Tiongkok pertama kali dimasukkan ke pustaka kasus (berbeda dari cyberpunk Barat)

**Pacific Rim — `references/cases/PACIFIC-RIM.md` (260+ baris)**
- Tolok ukur mecha raksasa Guillermo del Toro, 16+ teknik × 5 dimensi peran
- Teknik inti: sistem Drift pilot ganda / rumus gerak rasa berat (buffer inersia 2-3s) / nada warna malam hujan neon / simulasi fisika mekanis / desain suara khusus sendi
- Tabel perbandingan nada warna 5 adegan + prinsip desain monster "akrab+asing" + arsitektur tiga lapis sistem partikel air hujan
- Mengisi celah: genre mecha raksasa/rasa berat fisik pertama kali dimasukkan ke pustaka kasus

### Diubah — Sinkronisasi seluruh tabel INDEX.md

- Registri utama: +3 baris (total 8 kasus)
- Tabel teknik narasi: +12 entri → total 23 entri
- Tabel bahasa kamera: +12 entri → total 25 entri
- Tabel warna/desain artistik: +8 entri → total 14 entri
- Tabel bahasa efek khusus: +10 entri → total 17 entri
- Tabel desain suara: +9 entri → total 15 entri
- Tabel adegan→kasus: +custom (art-film) + penguatan sci-fi/logo-animation
- Tabel gaya/emosi: +nostalgic + melancholic + cyberpunk-adjacent → total 12 tag
- Tabel dimensi peran: 5 peran semuanya diperbarui, kasus wajib tonton tiap peran bertambah menjadi 4-5

### Statistik

| Indikator | Phase 5 | Phase 6 | Kenaikan |
|------|---------|---------|------|
| Total kasus | 5 | 8 | +3 |
| Kasus film | 1 | 4 | +3 |
| Total file | 43 | 46 | +3 |
| Cakupan dimensi peran | 5/5 | 5/5 | — |
| Jumlah tabel indeks | 8 | 10 | +2 |

---

## [0.5.0] — 2026-06-12

### Ditambahkan — Phase 5: Perluasan pustaka kasus (4 file kasus)

**Apple Welcome Home — `references/cases/APPLE-WH.md` (219 baris)**
- Film iklan kelas tolok ukur yang disutradarai Spike Jonze untuk Apple HomePod
- 14 teknik × 5 dimensi peran: narasi tanpa dialog / transisi yang digerakkan tubuh / penyambungan ilusi satu shot / tracking distorsi ruang / gerakan mengelilingi 360° / VFX peregangan ruang fisik / pantulan cermin tak berujung / transisi perembesan warna / ritme yang digerakkan musik / penempatan ruang soundscape lingkungan / penempatan produk tak terlihat / dukungan seniman / penggantian sensorik fungsi
- Tabel perbandingan nada warna 6 adegan (abu-abu→kuning→biru→merah muda→warna-warni→abu-abu)

**Nike You Can't Stop Us — `references/cases/NIKE-YCS.md` (217 baris)**
- Disutradarai Oscar Hudson, 24 atlet × 36 cabang olahraga × 53 set pencocokan split-screen
- 14 teknik × 5 dimensi peran: penyuntingan metafora / akumulasi tanpa narasi / narasi kolektif / presisi geometris pencocokan split-screen / penyatuan materi arsip / desain matematis ritme dinamis / seni menyembunyikan pencocokan split-screen / perubahan kecepatan ritme dinamis / kontrapung suara-gambar / ledakan keheningan / semangat merek menggantikan penayangan produk / resonansi kolektif / struktur akumulasi tenaga
- Tabel perbandingan nada warna 5 adegan + parameter ritme linimasa terperinci

**Apple Don't Blink — `references/cases/APPLE-DB.md` (226 baris)**
- Tinjauan produk akhir tahun Apple 2019, 107 detik menampilkan 80+ titik fitur
- 13 teknik × 5 dimensi peran: narasi fitur / aturan peluru narasi minimalis / kurva S peningkatan kepadatan / penyuntingan kecepatan tinggi frame pertama adalah frame terakhir / ruang kepadatan produk / visualisasi fitur makro / overlay anotasi UI / transisi produk kecepatan ekstrem / audio peningkatan ritme / simbolisasi suara produk / kepadatan produk=daya saing / manipulasi psikologis peningkatan ritme / membuktikan-tidak menjelaskan
- Tabel perbandingan nada warna 5 adegan + rumus pemetaan fitur→gambar

**Cosmos Laundromat — `references/cases/COSMOS-L.md` (225 baris)**
- Film pendek open source Blender Foundation, revolusi cahaya alami fiksi ilmiah bernada hangat
- 14 teknik × 5 dimensi peran: narasi lingkungan / emosi protagonis nonmanusia / progresi emosi tanpa dialog / revolusi CG simulasi cahaya alami / kontras skala benda raksasa / tatapan material makro / rasa fisik kamera virtual / realitas fisik rendering material / simulasi transpor cahaya / emosi efek cahaya volumetrik / soundscape dunia lain / panduan emosi musik / peta suara material
- Tabel perbandingan nada warna 7 adegan (dari "sangkar hijau" ke "kebebasan biru")

### Diubah

- `SKILL.md`: nomor versi 0.4.0 → 0.5.0
- `metadata/registry.yaml`: 4 file kasus status=complete, statistik Phase 5; total file 39→43
- `references/cases/INDEX.md`: tanggal pembaruan terakhir menandai status penyelesaian Phase 5

### Analisis dampak

- File yang terdampak: `SKILL.md`, `metadata/registry.yaml`, `metadata/CHANGELOG.md`, `references/cases/INDEX.md`
- File baru: 4 (APPLE-WH.md / NIKE-YCS.md / APPLE-DB.md / COSMOS-L.md)
- Dampak hilir: tabel routing SKILL.md tidak perlu diubah (referensi silang INDEX.md sudah selesai pada Phase 1); tabel referensi kasus dalam dokumen adegan sudah diisi sebelumnya dengan ID kasus ini

### Panduan migrasi

- Tidak perlu migrasi. Semua file Phase 0-4 tetap tidak berubah, Phase 5 bersifat penambahan murni.
- Keempat file kasus semuanya mengikuti format `_TEMPLATE.md`, dengan standar kedalaman yang sama seperti BR2049.md, dapat langsung dirujuk oleh Agent.

---

## [0.4.0] — 2026-06-12

### Ditambahkan — Phase 4: Proyek contoh (2 contoh, 16+ file)

**Kasus lengkap iklan studio — "Di Antara Cahaya dan Bayangan"**
- `assets/examples/studio-ad-full/README.md`: brief kreatif + catatan eksekusi pipeline + daftar hasil + panduan regenerasi skrip
- `assets/examples/studio-ad-full/project-state.json`: Project State JSON lengkap (5 adegan + 7 storyboard, 27KB, semua `_meta.director_approved=true`)
- Hasil skrip: `script.md` / `storyboard.md` / `creative-pack.json` + `.md` / `studio-ad-literary.html` + `-storyboard.html` / `tech-breakdown.xlsx`
- Ciri kreatif: filosofi pencahayaan subtraktif (sumber cahaya tunggal BR2049) + narasi material (8 suntingan makro) + dialog keheningan (hanya narasi 4 karakter) + transisi penerusan cahaya + partikel keemasan yang saling menyahut di awal-akhir

**Kasus lengkap film pendek fiksi ilmiah — "Penjual Kenangan Terakhir"**
- `assets/examples/sci-fi-short/README.md`: brief kreatif + catatan eksekusi pipeline + tabel pemetaan teknik BR2049 + daftar hasil
- `assets/examples/sci-fi-short/project-state.json`: Project State JSON lengkap (8 adegan + 8 storyboard + 1 karakter, 53KB, semua `_meta.director_approved=true`)
- Hasil skrip: `script.md` / `storyboard.md` / `creative-pack.json` + `.md` / `sci-fi-literary.html` + `-storyboard.html` / `tech-breakdown.xlsx`
- Ciri kreatif: penghormatan menyeluruh kepada BR2049 — 12 teknik diwarisi langsung (dialog keheningan/ritme pelepasan informasi/kontras skala benda raksasa/sumber cahaya tunggal/komposisi melingkar/pengekangan dolly/perbandingan nada warna adegan/atmosfer partikel/ketidaksempurnaan hologram/gerakan lambat benda raksasa/suara lingkungan industri/suara menggelegar yang meledak)
- Desain karakter: Kael (penjual kenangan) — wajah hanya ditampilkan sepenuhnya dalam 2 shot (sarana narasi)

### Diubah

- `SKILL.md`: nomor versi 0.3.0 → 0.4.0
- `metadata/registry.yaml`: 2 file contoh status not_started→complete, pelengkapan dependensi BR2049; pembaruan statistik Phase 4

### Analisis dampak

- File yang terdampak: `SKILL.md`, `metadata/registry.yaml`, `metadata/CHANGELOG.md`
- File baru: 10 (2 README + 2 project-state.json + 6 file hasil pelengkap)
- Dampak hilir: tidak ada (semua file baru adalah file yang baru dibuat, tidak mengubah file Phase 0-3 yang sudah ada)

### Panduan migrasi

- Tidak perlu migrasi. Semua file Phase 0-3 tetap tidak berubah.
- Kedua proyek contoh dapat berjalan secara mandiri: masuk ke direktori terkait, jalankan perintah "regenerasi skrip" dalam README.md untuk membuat ulang semua hasil.

---

## [0.3.0] — 2026-06-12

### Ditambahkan — Phase 3: Skrip+template+ekspor (12 file)

**Template Markdown (3)**
- `assets/templates/script.md`: template Markdown naskah, berisi penguraian adegan, catatan teknis, bagian metainformasi
- `assets/templates/storyboard.md`: template Markdown storyboard, mendukung grid 2×3/3×3, berisi prompt AI+status peninjauan
- `assets/templates/creative-pack.md`: template Markdown paket kreatif, struktur lengkap 10 bagian (gambaran umum proyek→koneksi alat hilir)

**Skrip inti (3)**
- `scripts/format_script.py`: scene array → format naskah Hollywood. schema-driven, mendukung perulangan {{#each}} dan blok kondisional {{#if}}, CLI mendukung --input/--output/--template
- `scripts/storyboard_grid.py`: storyboard array → Markdown grid 2×3/3×3. Memilih tata letak grid secara otomatis (≤6→2×3, ≤9→3×3), mendukung penimpaan paksa --grid
- `scripts/prompt_assembler.py`: Project State lengkap → Creative Pack JSON + Markdown. Membuat konfigurasi alat hilir ComfyUI/HyperFrames/Kling/Runway secara otomatis

**Skrip ekspor (3)**
- `scripts/export_html.py`: Project State → HTML naskah sastra (format standar Courier) + HTML tampilan storyboard (grid kartu, mendukung dark mode)
- `scripts/export_xlsx.py`: Project State → Excel tabel teknis storyboard (multi-Sheet: tabel storyboard/gambaran umum proyek/skema nada warna/daftar efek khusus/skema suara), bergantung pada openpyxl
- `scripts/moodboard_compare.py`: 2+ arah visual → matriks perbandingan (perbandingan nada warna/referensi gaya/analisis kemiripan/arah yang direkomendasikan)

**Template ekspor (3)**
- `assets/templates/export/script-literary.html`: template HTML naskah sastra, font Courier Prime, margin halaman naskah standar, mendukung optimasi cetak
- `assets/templates/export/script-storyboard.html`: template HTML tampilan storyboard, grid kartu responsif, berisi placeholder gambar, lencana status peninjauan
- `assets/templates/export/script-tech.xlsx`: definisi template Excel (digerakkan JSON), definisi kolom/baris 5 Sheet, pemformatan kondisional, gaya global

### Diubah

- `SKILL.md`: nomor versi 0.2.0 → 0.3.0
- `metadata/registry.yaml`: 12 file status not_started→complete; pembaruan statistik Phase 3

### Analisis dampak

- File yang terdampak: `SKILL.md`, `metadata/registry.yaml`, `metadata/CHANGELOG.md`
- Dependensi baru: format_script.py/storyboard_grid.py → templates/script.md/storyboard.md; prompt_assembler.py → templates/creative-pack.md
- Dampak hilir: tidak ada (semua file baru adalah file yang baru dibuat, tidak mengubah file yang sudah ada)

### Panduan migrasi

- Tidak perlu migrasi. Semua file Phase 0-2 tetap tidak berubah.
- export_xlsx.py memerlukan `pip install openpyxl` (hanya diperlukan saat menggunakan ekspor Excel)

---

## [0.2.0] — 2026-06-12

### Ditambahkan — Phase 2: Peran+adegan+pipeline+media (16 file)

**Dokumen pipeline (2)**
- `references/pipelines/default.md`: pipeline standar 7 tahap. Tabel aktivasi peran, definisi input/output, kondisi pemicu peninjauan Director, aturan loop (≤2 putaran), matriks aktivasi peran untuk setiap tahap
- `references/pipelines/fast-track.md`: pipeline cepat 3 tahap. Strategi penggabungan tahap (2+3+4→sekali jadi), aturan eksekusi paralel, kondisi penurunan otomatis

**Dokumen peran (6)**
- `references/roles/director.md`: template Vision (7 item konfirmasi), standar peninjauan (kondisi penilaian APPROVE/REVISE/REJECT), strategi iterasi (loop ≤2 putaran), naskah ucapan pengambilan keputusan (4 skenario)
- `references/roles/writer.md`: pustaka struktur narasi (6 jenis: tiga babak/perjalanan pahlawan/montase/masalah-solusi/pembalikan/progresi emosi), teknik dialog, rumus ritme emosi, template logline
- `references/roles/dp.md`: glosarium bahasa kamera (8 jenis shot types + 11 jenis movements + 6 jenis lens choices), template skema pencahayaan, grid komposisi (9 jenis), pohon keputusan gerakan kamera
- `references/roles/art-director.md`: tabel pemetaan emosi→nada warna (10 emosi), pustaka gaya (6 jenis: minimalist/cyberpunk/warm-cinematic/cold-dystopian/dreamy-surreal/gritty-realism), checklist penampilan karakter, template pembangunan dunia
- `references/roles/vfx.md`: pustaka material (padat/cairan/partikel/bercahaya, 4 kategori besar 25+ material, berisi parameter PBR), tabel jenis transisi (12 jenis+pohon keputusan), template hierarki kompositing, diagram alir penilaian CG vs syuting nyata
- `references/roles/sound-designer.md`: pustaka gaya musik latar (13 jenis, berisi tempo+instrumentation), sistem klasifikasi efek suara (6 kategori), pemilih nada narasi, strategi penempatan keheningan (lapisan suara ala BR2049), kata kunci pencarian trek referensi

**Dokumen adegan (4)**
- `references/scenes/studio-ad.md`: skema pencahayaan (pencahayaan tiga titik+pencahayaan subtraktif), template posisi kamera (5 posisi kamera), daftar properti, penjadwalan aktor, template prompt. Merujuk APPLE-WH/APPLE-DB/BR2049
- `references/scenes/product-demo.md`: pemetaan fitur→shot, rumus proporsi B-roll (berdasarkan durasi film), keputusan waktu CTA, 3 template narasi. Merujuk APPLE-DB/NIKE-YCS/COSMOS-L
- `references/scenes/sci-fi.md`: template aturan dunia, checklist konsistensi teknologi (6 item), parameter keindahan alienasi (7 strategi+3 intensitas), template prompt. Merujuk BR2049/COSMOS-L
- `references/scenes/logo-animation.md`: tabel asosiasi material-merek (8 jenis), model ritme tiga tahap, referensi cepat parameter dinamis, aturan pencocokan presisi warna merek. Merujuk NIKE-YCS/APPLE-WH/BR2049

**Referensi media (3)**
- `references/media/image-gen-guide.md`: template prompt ComfyUI/Flux/SDXL/SD1.5 (4 skenario), referensi cepat parameter, strategi prompt negatif, checklist pemeriksaan kualitas
- `references/media/character-consistency.md`: matriks 6 strategi (penguncian seed/IP-Adapter/FaceID/LoRA/pengiriman ulang gambar referensi/ControlNet), penandaan batas kemampuan yang jujur, strategi kombinasi yang direkomendasikan, template penandaan jujur untuk pengguna
- `references/media/tool-matrix.md`: pohon keputusan pemilihan ComfyUI vs HyperFrames vs Kling vs Runway vs Pika vs Suno, pemetaan Creative Package→input alat, trade-off biaya-kualitas

### Diubah

- `metadata/registry.yaml`: 16 file status not_started→complete; memperbaiki dependensi melingkar default.md↔director.md (default.md tidak lagi bergantung pada director.md)

### Analisis dampak

- File yang terdampak: `metadata/registry.yaml`, `metadata/CHANGELOG.md`
- Dependensi yang terdampak: daftar dependents `SKILL.md` (file pipeline + role + scene + media semuanya sudah siap)
- Dampak hilir: tidak ada (semua file baru adalah file yang baru dibuat, tidak mengubah file yang sudah ada)

### Panduan migrasi

- Tidak perlu migrasi. Semua file Phase 0-1 tetap tidak berubah.

---

## [0.1.0] — 2026-06-12

### Ditambahkan

- **CONSTITUTION.md**: 5 konstitusi desain + tata letak direktori lengkap + diagram aliran data + daftar pola terlarang
- **SKILL.md**: pusat routing (isi ≤3500 chars), berisi deteksi maksud, routing adegan, aktivasi pipeline, pemicu tahap
- **assets/schemas/project-state.json**: JSON Schema status proyek, satu-satunya antarmuka bersama untuk semua 6 peran. 50 field, mencakup project/director_notes/script/visual_dev/cinematography/sound/vfx/storyboard/creative_pack/tuning_notes
- **references/cases/INDEX.md**: indeks silang 6 tabel (registri utama + teknik→kasus + adegan→kasus + gaya→kasus + peran→kasus + SOP pembaruan)
- **references/cases/_TEMPLATE.md**: template penguraian kasus terstandardisasi (terstruktur berdasarkan dimensi peran)
- **references/cases/BR2049.md**: penguraian lengkap Blade Runner 2049 (12 teknik × 5 dimensi peran × perbandingan nada warna 6 adegan)
- **metadata/registry.yaml**: registri tingkat file (39 file, berisi status/dependensi/kepemilikan/deskripsi)
- **metadata/fields.yaml**: metadata tingkat field (50 field, berisi tipe/nilai default/peran yang terdampak/tahap yang terdampak)
- **metadata/dependencies.yaml**: grafik dependensi hulu-hilir (22 pasang hubungan dependensi, berisi tingkat dampak)
- **metadata/CHANGELOG.md**: file ini
- **.gitignore**: mengecualikan file hasil/lingkungan/IDE/OS

### Keputusan desain

1. **Penentuan nada artistik + pengaturan karakter digabungkan menjadi "pengembangan visual"** (mengadopsi saran #2 tahap evaluasi)
2. **Menambahkan peran "pengarah suara"** (mengadopsi saran #3 tahap evaluasi)
3. **Standardisasi Creative Package JSON** (mengadopsi saran #4 tahap evaluasi)
4. **Pustaka kasus menggunakan indeks silang 6 tabel + checklist pemeriksaan mandiri Agent** (menyelesaikan masalah pengindeksan dan pembaruan yang efisien)
5. **Format ekspor: HTML (naskah sastra + tampilan storyboard) + Excel (tabel teknis storyboard)** (mengadopsi saran tahap evaluasi)
6. **Sistem pemeliharaan metadata: struktur tiga lapis (registry + fields + dependencies)** (baru ditambahkan kali ini)

### Dependensi

- Tidak ada dependensi runtime eksternal
- Skill terkait hilir: HyperFrames, ComfyUI, image_gen

### Migrasi

- Versi awal, tidak perlu migrasi

---

## Template: format untuk versi mendatang

```markdown
## [X.Y.Z] — YYYY-MM-DD

### Ditambahkan
- 

### Diubah
- 

### Dihapus
- 

### Analisis dampak
- File yang terdampak: ...
- Field yang terdampak: ...
- Konten yang perlu dimigrasi: ...

### Panduan migrasi
1. ...
2. ...
```
