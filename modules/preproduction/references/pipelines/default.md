# Pipeline Standar — Default Pipeline (8 tahap + 1 cadangan)

> **Posisi**: Ini tabel penjadwalan alur kreasi lengkap. Ia menetapkan WHEN peran mana diaktifkan, menghasilkan apa, siapa yang meninjau — tidak menetapkan HOW (HOW ada di references/roles/).
> **Penggunaan**: proyek multi-scene / ada penetapan karakter / perlu perencanaan mendalam / pengguna tidak secara eksplisit meminta percepatan.
> **Batasan konstitusi**: tiap tahap ≤2 putaran loop revisi, Director adalah satu-satunya peninjau, semua hasil peran ditulis ke Project State JSON.

---

## Ringkasan tahap

```
Phase 1: Komunikasi kebutuhan → Director mewawancarai pengguna, menetapkan parameter dasar
Phase 2: Penataan konten      → Writer membuat struktur naratif, Director meninjau
Phase 3: Pengembangan visual  → Art Director menetapkan palet warna/gaya/penataan scene, Director meninjau
Phase 3.5: Penetapan gaya     → pilih model gambar dulu (lihat references/image-gen-routing.md) → image_gen membuat moodboard scene + gambar konsep karakter, pengguna melihat gambar dan mengonfirmasi (subtahap kondisional)
Phase 4: Skrip                → Writer→DP→Director hasil berantai, termasuk bahasa shot
Phase 5: Arah suara           → Sound Designer menetapkan nada musik latar/efek suara/narasi
Phase 6: Storyboard           → perakitan Storyboard + pembuatan gambar (suntik gambar referensi → daftarkan ke file_registry) → Director meninjau
Phase 7: Perakitan+penyetelan → prompt_assembler.py menghasilkan Creative Pack → gerbang konfirmasi HTML storyboard
Phase 7.5: Kompilasi model    → Model Compiler mengompilasi menjadi instruksi pemanggilan model (hanya Seedance 2.0)
Phase 8: Panduan tool hilir   → [cadangan] pemilihan tool dan estimasi biaya (tidak dieksekusi)
```

---

## Phase 1: Komunikasi kebutuhan

| Dimensi | Isi |
|------|------|
| **Peran aktif** | Director (satu-satunya) |
| **Kondisi pemicu** | Pengguna meminta perencanaan video, di-routing ke pipeline ini |
| **Input** | Permintaan asli pengguna (bahasa alami) |
| **Hasil** | Project State JSON: project.* (aspect_ratio, duration_est, genre, tone, platform), director_notes.vision, director_notes.constraints, director_notes.has_characters (bool/null, diekstrak dari field "kebutuhan karakter" di template vision) |
| **Peninjauan Director** | Tahap ini lolos otomatis (Director sendiri yang menjalankan, tidak perlu meninjau diri) |
| **Aturan loop** | Tanpa batas — tahap ini klarifikasi kebutuhan, sampai pengguna mengonfirmasi arah |

### Urutan operasi

1. Director memuat `references/roles/director.md` → template vision
2. Director mewawancarai pengguna, mengonfirmasi satu per satu: rasio aspek / estimasi durasi / genre / nada emosi / platform target

2.5 **[Pembongkaran video referensi]** Jika pengguna memberikan video referensi (pesan berisi path file lokal `*.mp4/*.mov` atau URL yang bisa diunduh seperti YouTube/Bilibili) → picu subalur berikut. Deskripsi teks tidak lewat cabang ini, lewat langkah 3 pencocokan kasus.

   **a. Pengambilan + pra-pemrosesan**
   - File lokal: baca langsung
   - URL: unduh dengan `yt-dlp` (Android client untuk menghindari deteksi bot, memakai kembali pengalaman yang ada di `references/media/case-study-workflow.md`)
   - Pra-pemrosesan: `ffprobe` memeriksa codec → av1 wajib dikonversi `ffmpeg` ke H.264 (CRF 26-28); periksa ukuran file → >30MB kompres ke 720p
   - Unduhan gagal → beri tahu pengguna: "Tidak bisa mengunduh, bisakah memberikan file lokal / deskripsi gaya dalam teks / tautan lain?". Jika pengguna tidak bisa memberikan ketiganya → lewati pembongkaran, lanjut langkah 3

   **b. Pembongkaran per shot + ekstraksi frame (pekerjaan internal)**
   - Panggil `video_analyze` dua kali: pertama analisis keseluruhan, kedua ekstraksi presisi per shot
   - Buat tabel breakdown shot — format lihat `_TEMPLATE.md` §Lampiran breakdown: ringkasan urutan shot (11 kolom, sehomogen dengan pustaka kasus)
   - `ffmpeg` mengekstrak frame per shot → gambar storyboard disematkan ke tabel breakdown (`![]`(tmp/frame_XX.jpg))
   - Tabel breakdown adalah draf kerja Agent, tidak masuk Project State

   **c. Kalibrasi tabel breakdown**
   - Tampilkan tabel breakdown ke pengguna, minta pengguna memverifikasi apakah pemahaman AI akurat
   - Pengguna mengoreksi kesalahan → perbaiki lalu agregasi; pengguna mengonfirmasi → masuk agregasi

   **d. Agregasi menjadi ringkasan teknik**
   - Dari tabel breakdown ekstrak pola lintas shot, rangkum menjadi teknik 6 peran (kondisional):
     narrative / cinematography / color+scene / character (jika ada karakter) / sound / vfx
   - Strukturnya berkorespondensi 1:1 dengan field `techniques` kasus statis (hanya nama teknik + parameter kunci, tanpa detail lapisan breakdown)
   - Tabel breakdown (termasuk frame hasil ekstraksi) disimpan sebagai file sementara, peran berikutnya langsung mengambil frame referensi darinya, tidak perlu mengekstrak lagi

   **e. Konfirmasi ringkasan teknik**
   - Tampilkan ringkasan teknik ke pengguna, konfirmasi arah yang terutama dipinjam (teknik mana dipakai / mana diabaikan)
   - Setelah dikonfirmasi tulis ke Project State: `reference_analysis.techniques` (ringkasan teknik)
   - Tulis `_meta: { phase: 1, action: "reference_deconstruct" }`

3. Jika pengguna menyebut gaya/kasus tertentu → muat `references/cases/INDEX.md` → cocokkan kasus → suntik referensi
4. Director menulis hasil konfirmasi ke `project.*` dan `director_notes.*`
4b. Agent mengekstrak field terstruktur dari template vision: director_notes.has_characters ("ada karakter"→true, "tidak ada karakter"→false, "tidak yakin"→null)
4c. Jika pengguna memberikan foto referensi (field "foto referensi" di template vision) → daftarkan ke `file_registry` tingkat atas (logical_name → local_path / role / source: "user")
5. Ulangi parameter yang sudah dikonfirmasi ke pengguna, tunggu pengguna bilang "konfirmasi / mulai / oke"

---

## Phase 2: Penataan konten

| Dimensi | Isi |
|------|------|
| **Peran aktif** | Writer (menghasilkan) → Director (meninjau) |
| **Kondisi pemicu** | Setelah pengguna mengonfirmasi di Phase 1 |
| **Input** | director_notes.vision, project.genre, project.tone |
| **Hasil** | script.logline, script.synopsis, script.structure, script.scenes[] (scene_title/location/summary tiap scene, tanpa dialog spesifik), script.character_bible[] (jika ada karakter, mendefinisikan identity + voice) |
| **Peninjauan Director** | ✅ Wajib ditinjau |
| **Aturan loop** | ≤2 putaran revisi. Setelah putaran ke-2 Director harus approve (boleh dengan conditions) atau reject dan mulai ulang |

### Urutan operasi

0. **[Pemeriksaan gerbang]** Jalankan `python scripts/validate_state.py --phase 2`
   - Jika BLOCKED → keluarkan alasan pemblokiran (biasanya project.* atau director_notes.vision Phase 1 belum diisi), kembali ke Phase 1 untuk melengkapi
   - Jika PASS → lanjut
1. Writer memuat `references/roles/writer.md` → pustaka struktur naratif
2. Writer membaca `director_notes.vision`, membuat logline + synopsis + structure
2b. Jika ada kebutuhan karakter (`director_notes.has_characters = true`) → Writer menurut template §Definisi identitas karakter menghasilkan `script.character_bible[]` (identity + voice)
3. Writer menulis hasil ke field `script.*` Project State JSON
4. Director meninjau (menurut standar peninjauan director.md: lolos/revisi/tolak)
   - Jika ada kebutuhan karakter (has_characters = true), periksa terutama apakah identity di character_bible[] konkret dan voice bisa diterjemahkan
   - **Approve** → masuk Phase 3
   - **Revise** → Writer merevisi lalu menyerahkan lagi (≤2 putaran)
   - **Reject** → tulis ulang vision lalu mulai ulang Phase 2

---

## Phase 3: Pengembangan visual

| Dimensi | Isi |
|------|------|
| **Peran aktif** | Art Director (menghasilkan) → Director (meninjau) |
| **Kondisi pemicu** | Peninjauan Director Phase 2 lolos |
| **Input** | director_notes.vision, script.logline, script.scenes[], script.character_bible[] (jika ada karakter), project.genre, project.tone |
| **Hasil** | visual_dev.palette[], visual_dev.style_direction, visual_dev.style_refs[], visual_dev.scene_composition[] (tata ruang/prop inti/pusat visual tiap scene), visual_dev.characters[] (jika ada karakter), visual_dev.world_building (menumpuk aturan sci-fi di atas scene_composition) |
| **Peninjauan Director** | ✅ Wajib ditinjau |
| **Aturan loop** | ≤2 putaran revisi |

### Urutan operasi

0. **[Pemeriksaan gerbang]** Jalankan `python scripts/validate_state.py --phase 3`
   - Jika BLOCKED → keluarkan alasan pemblokiran, kembali ke Phase 2 selesaikan hasil Writer lalu coba lagi
   - Jika PASS → lanjut
1. Art Director memuat `references/roles/art-director.md` → aturan palet warna + pustaka gaya + template penataan scene
2. Jika pengguna menyebut kasus → muat bagian warna/artistik kasus terkait
3. Art Director menghasilkan skema palet warna (termasuk nilai hex), arah gaya, referensi emosi
3b. Art Director untuk tiap scene menghasilkan scene_composition: tata ruang / prop inti / pusat visual / strategi kedalaman (umum, tidak terbatas jenis scene)
4. Opsional: buat gambar referensi moodboard — sebelum pembuatan pertama pilih model gambar dulu (`references/image-gen-routing.md` §Pemilihan model gambar); boleh menyuntikkan gambar referensi scene; aturan pendaftaran hasil lihat Phase 3.5 langkah 3.5
5. Director meninjau: apakah palet warna cocok dengan vision? Apakah gaya bertabrakan? Apakah ruang scene masuk akal, pusat visual jelas?
   - Jika ada kebutuhan karakter, periksa tambahan: apakah terjemahan visual characters[] setia pada character_bible[].identity (mis.: character_bible bilang "tertutup dan terkendali", AD tidak boleh memberi pakaian warna cerah dan terbuka)
   - **Approve** → masuk Phase 4
   - **Revise** → Art Director menyesuaikan lalu menyerahkan lagi
   - **Reject** → tetapkan nada ulang

---

### Phase 3.5: Penetapan gaya (subtahap kondisional)

| Dimensi | Isi |
|------|------|
| **Kondisi aktivasi** | Kemampuan pembuatan gambar tersedia (pemilihan model selesai menurut `references/image-gen-routing.md`). Jika tidak tersedia lewati, catat secara eksplisit `style_sample.skipped: true, reason: "no image_gen available"` |
| **Kondisi pemicu** | Peninjauan Director Phase 3 lolos |
| **Input** | visual_dev.palette[], visual_dev.style_direction, visual_dev.style_refs[], visual_dev.scene_composition[], visual_dev.characters[] (jika ada karakter) |
| **Hasil** | style_sample.scenes[] (2-3 moodboard scene), style_sample.characters[] (jika ada karakter, 1-2 gambar konsep per karakter), style_sample.user_decision (approved / revise / skipped) |
| **Peninjauan Director** | Setelah pengguna mengonfirmasi, Director mencatat keputusan |
| **Aturan loop** | ≤2 putaran penyesuaian. Revise → tandai masalah spesifik (mis. "biru scene 3 terlalu dingin", "pakaian karakter tidak cocok dengan worldview") → kembali ke Phase 3 hanya sesuaikan dimensi yang ditandai, tidak perlu mengerjakan ulang semuanya |

#### Urutan operasi

0. **[Pemilihan model gambar — sebelum pembuatan pertama]** Baca `references/image-gen-routing.md` §Pemilihan model gambar: deteksi kemampuan yang tersedia → tampilkan kandidat → aturan bertanya (≥2 tanya / hanya 1 beri tahu dan konfirmasi / tidak terdeteksi langsung tanya pengguna); model yang belum diadaptasi → Agent membaca dokumentasi resmi dan merangkum parameter (set parameter sementara + label "📄 belum teruji"). Pilihan ditulis ke `image_gen.target_model` (+ `_meta`), dipakai ulang di Phase 6/7
0.5 **[Gerbang pembuatan aset — batch F1]** Daftarkan kandidat aset — rupa tokoh kunci (`visual_dev.characters[]`) · subjek produk (jika proyek berisi produk/subjek, sumber: materi dari pengguna atau yang ditetapkan vision) · prop kunci (`scene_composition[].key_props[]`, kategori cadangan) — tanya pengguna: "Apakah dilakukan pembuatan aset? Cakupan pembuatan: semua / subset tertentu / tidak dibuat". Hanya cakupan terpilih yang dibuat sebagai aset dan didaftarkan (tokoh → prioritaskan tampang tiga sisi; produk → tampang tiga sisi, tampang atas, dll.); objek yang tidak dipilih diproses menurut alur biasa, tidak diberi label `asset`
1. **Pemilihan scene**: dari visual_dev.scene_composition[] pilih 2-3 scene representatif
   - Wajib: scene pembuka (menetapkan nada)
   - Wajib: scene peralihan emosi/klimaks (memverifikasi pemetaan mood→visual_cause)
   - Opsional: scene penutup (memverifikasi konsistensi global)
2. **Membuat moodboard scene**: buat menurut model terpilih, 1 gambar per scene (**suntikkan gambar referensi lokasi asli scene tersebut** — entri role=reference_image scene itu di file_registry; aturan penyuntikan lihat `references/image-gen-routing.md`)
   - Sumber prompt: kata kunci style_direction + deskripsi hex palette + visual_cause + ringkasan spatial_layout
   - Gambar disertai informasi overlay palet warna (label nilai hex)
3. **Jika ada karakter → buat gambar konsep karakter** (hanya saat has_characters = true dan characters[] tidak kosong)
   - 2 gambar per karakter: potret wajah (face_features + distinguishing_marks) + penampilan seluruh badan (height_build + wardrobe + silhouette)
   - Prompt memakai palette + style_direction yang sama dengan scene — memverifikasi konsistensi warna karakter dan scene
   - **Suntikkan foto referensi pengguna untuk karakter tersebut** (entri jangkar karakter di file_registry; tidak ada foto → pembuatan murni teks)
   - **Bentuk aset (batch F1)**: gerbang (langkah 0.5) memilih karakter tersebut → buat tambahan **tampang tiga sisi** (depan/samping/belakang, atau gabungan wajah+seluruh badan+fitur) sebagai gambar representatif aset (canonical), pendaftaran lihat langkah 3.5
3b. **Jika ada subjek produk (dipilih di gerbang) → buat gambar aset produk** (batch F1): tampang tiga sisi, tampang atas, dll. (materi produk dari pengguna diprioritaskan; tidak ada → buat); pendaftaran lihat langkah 3.5
3.5 **[Pendaftaran hasil — tindakan atomik]** Setelah pembuatan berhasil: gambar disimpan ke `projects/<name>/frames/` → daftarkan ke `file_registry` tingkat atas:
   - Moodboard scene → `mood_sc<scene_id>` (role: "reference_image"; source: "generated"; file_id: "PENDING")
   - Gambar konsep karakter → `char_<character_id>_concept` (role: "reference_image"; prioritas alokasi: foto asli pengguna > gambar konsep)
   - **Hasil aset (batch F1)**: tampang tiga sisi → `char_<character_id>_3view`; gambar aset produk → `prod_<slug>_<tampang>` (mis. `_3view` / `_top`) — semuanya role: "reference_image", source: "generated", dan tambahkan kunci `asset` (`{asset_type: "character"|"product", asset_id: "char_<character_id>"|"prod_<slug>", is_canonical: …}`). **Aturan canonical**: aset sudah punya foto asli pengguna → entri foto asli ditambah `is_canonical: true` (gambar hasil pembuatan hanya pelengkap, tidak boleh menggantikan foto asli sebagai image_ref); tidak ada foto asli → tampang tiga sisi/gambar aset `is_canonical: true`
   - `style_sample.*` yang ada ditulis normal (didaftarkan sebagai sumber referensi rantai kompilasi)
4. **Tampilkan ke pengguna** (format terstruktur):
   ```
   [Penetapan gaya]

   Moodboard scene:
   - [nama scene]: [gambar] + palet warna + visual_cause

   Konsep karakter (jika ada):
   - [nama karakter]: [potret wajah] [penampilan seluruh badan] + sumber desain

   Mohon konfirmasi:
   - ✅ Arah palet warna/gaya benar → Phase 4
   - 🔄 Perlu penyesuaian: [scene/karakter mana, dimensi apa]
   - ⏭ Lewati sampel, langsung masuk Phase 4 (tidak disarankan — biaya pengerjaan ulang Phase 6 lebih tinggi)
   ```
5. **Gerbang**:
   - Approved → `style_sample.user_decision = "approved"` → masuk Phase 4
   - Revise → tandai masalah spesifik → kembali ke Phase 3 sesuaikan dimensi yang ditandai → setelah disesuaikan tetapkan gaya lagi (≤2 putaran)
   - Skipped (pengguna insist) → peringatan eksplisit: `"Kalau baru di Phase 6 ketahuan gaya melenceng, Phase 4-5 harus dikerjakan ulang"` → catat lalu masuk Phase 4
6. **Transparansi biaya**: sebelum membuat beri tahu pengguna anggarannya (2-4 gambar ≈ $0.02-0.10), eksekusi setelah pengguna mengonfirmasi

#### Aturan degradasi saat dilewati

| Skenario | Perilaku |
|------|------|
| image_gen semuanya tidak tersedia | Lewati Phase 3.5, `style_sample.skipped: true, reason: "no image_gen available"`. Tidak memblokir pipeline |
| image_gen tersedia, pengguna minta lewati | Agent wajib menyampaikan peringatan lalu mencatat. Setelah pengguna insist, lewati |
| Pembuatan gambar karakter gagal (tetapi gambar scene berhasil) | Gambar scene ditetapkan normal, gambar karakter ditandai `generation_failed`, Writer Phase 4 lanjut berdasarkan teks characters |
| Model tidak mendukung penyuntikan gambar referensi | Turun ke pembuatan murni teks + peringatan eksplisit (lihat `references/image-gen-routing.md` §Aturan penyuntikan gambar referensi) |
| Pipeline Fast-Track | Phase 3.5 tidak diaktifkan — pipeline cepat secara default menerima hasil pertama AD |

---

## Phase 4: Skrip

| Dimensi | Isi |
|------|------|
| **Peran aktif** | Writer (teks) → DP (shot) → Director (meninjau), urutan berantai |
| **Kondisi pemicu** | Peninjauan Director Phase 3 lolos |
| **Input** | script.* hasil Phase 2 + visual_dev.* hasil Phase 3 |
| **Hasil** | script.scenes[].dialogue, script.scenes[].action, subtitles[] (lapisan subtitle tingkat atas — turunan dialogue sebagai default / design ditulis manual; atribut famili font/posisi/bahasa, batch F2), cinematography.shot_list[], cinematography.camera_notes[] (shot type/movement/lens/lighting tiap scene) |
| **Peninjauan Director** | ✅ Wajib ditinjau |
| **Aturan loop** | ≤2 putaran revisi |

### Urutan operasi

0. **[Pemeriksaan gerbang]** Jalankan `python scripts/validate_state.py --phase 4`
   - Jika BLOCKED → keluarkan alasan pemblokiran (biasanya skema palet warna visual_dev Phase 3 belum selesai), kembali ke Phase 3 selesaikan lalu coba lagi
   - Jika PASS → lanjut
1. Writer berdasarkan struktur naratif Phase 2, untuk tiap scene melengkapi: dialog / deskripsi aksi / estimasi durasi
1b. **Lapisan subtitle (batch F2)**: Writer menurunkan entri subtitle dari dialogue (source: "dialogue"; atribut: famili font serif/sans · posisi bottom/top/center · bahasa zh/en/bilingual — jika tidak ditetapkan pakai default atau tanya); subtitle desain (kartu judul/slogan) ditulis manual dengan source: "design"; sinkronisasi narasi opsional source: "narration". Tulis ke subtitles[] tingkat atas (panel_id menunggu pengikatan Phase 6)
2. DP memuat `references/roles/dp.md` → bahasa shot + template pencahayaan
3. DP untuk tiap shot di tiap scene melengkapi: shot type / movement / lens / lighting setup
4. **Catatan**: Writer dan DP berjalan berurutan (DP bergantung pada struktur scene Writer, tetapi DP tidak mengubah dialog)
5. Director meninjau: apakah ritme skrip masuk akal? Apakah bahasa shot cocok dengan emosi?
   - Jika ada kebutuhan karakter, periksa tambahan: apakah gaya dialog konsisten dengan character_bible[].voice? (tidak boleh semua karakter bernada sama)
   - Pemeriksaan subtitle (batch F2): salah ketik / kualitas terjemahan / konsistensi dengan dialog (saat source=dialogue teks harus konsisten dengan scenes[].dialogue atau secara eksplisit ditandai sebagai penulisan ulang)
   - **Approve** → masuk Phase 5
   - **Revise** → tandai masalah, Writer/DP masing-masing merevisi
   - **Reject** → kembali ke Phase 2 tulis ulang vision (jarang)

---

## Phase 5: Arah suara

| Dimensi | Isi |
|------|------|
| **Peran aktif** | Sound Designer (menghasilkan) → Director (meninjau) |
| **Kondisi pemicu** | Peninjauan Director Phase 4 lolos |
| **Input** | script.* lengkap + project.tone + visual_dev.* |
| **Hasil** | sound.music_style, sound.music_refs[], sound.sfx_notes[] (pemetaan scene→efek suara), sound.narration_tone, sound.narration_language, sound.silence_usage, sound.narration (objek parameter narasi — batch F3) |
| **Peninjauan Director** | ✅ Wajib ditinjau |
| **Aturan loop** | ≤2 putaran revisi |

### Urutan operasi

0. **[Pemeriksaan gerbang]** Jalankan `python scripts/validate_state.py --phase 5`
   - Jika BLOCKED → keluarkan alasan pemblokiran (biasanya script.scenes atau cinematography Phase 4 belum selesai), kembali ke Phase 4 selesaikan lalu coba lagi
   - Jika PASS → lanjut
1. Sound Designer memuat `references/roles/sound-designer.md`
2. Baca nada emosi tiap scene → cocokkan gaya musik latar → petakan jenis efek suara
3. Hasilkan arah suara (bukan trek audio final, melainkan panduan arah)
3b. **[Pertanyaan rute audio — batch F3]** (akhir Phase 5) Menurut `references/audio-gen-routing.md` §Pemilihan rute audio tanyakan rute audio: R1 bawaan model video (Seedance 2.0/2.5, MAGI-2, Veo 3.1, Wan 2.6/2.7+, Kling 3.0+ dll. sinkronisasi audio-visual bawaan, tanpa biaya tambahan; saat pemilihan model Phase 7.5, `validate_compilation.py` otomatis memeriksa kompatibilitas audio bawaan) / R2 pembuatan eksternal (musik + sulih suara) / R3 tanpa audio / R4 campuran (pembagian tugas wajib dinyatakan jelas). Pilihan ditulis ke `audio_gen.route` (+ `_meta`); pemilihan model R2 / R4 ditanyakan dan dipandu setelah kompilasi Phase 7.5 (langkah 7b)
4. Director meninjau: apakah arah suara memperkuat, bukan mengalihkan perhatian?
   - Jika ada kebutuhan karakter, periksa tambahan: apakah motif musik latar diturunkan dari character_bible[].voice (bukan diturunkan terbalik dari visual_profile)? Apakah tiap karakter punya tanda tangan suara sendiri?
   - **Approve** → masuk Phase 6
   - **Revise** → Sound Designer menyesuaikan
   - **Reject** → tetapkan nada ulang

---

## Phase 6: Storyboard

| Dimensi | Isi |
|------|------|
| **Peran aktif** | Perakitan Storyboard (peran terpadu) → VFX (penandaan efek khusus) → Director (meninjau) |
| **Kondisi pemicu** | Peninjauan Director Phase 5 lolos |
| **Input** | Semua hasil sebelumnya: script.* + subtitles[] (batch F2) + cinematography.* + visual_dev.* + vfx.* |
| **Hasil** | storyboard.panels[] (tiap panel: nomor / scene terkait / deskripsi shot / camera / lighting / vfx / image_prompt / URL gambar referensi / refs_used; pengikatan subtitle — panel_id entri subtitles[] tingkat atas diisi, batch F2) |
| **Peninjauan Director** | ✅ Wajib ditinjau |
| **Aturan loop** | ≤2 putaran revisi |

### Urutan operasi

0. **[Pemeriksaan gerbang]** Jalankan `python scripts/validate_state.py --phase 6`
   - Jika BLOCKED → keluarkan alasan pemblokiran (biasanya sound.music_style Phase 5 belum diisi), kembali ke Phase 5 selesaikan lalu coba lagi
   - Jika PASS → lanjut
1. Untuk tiap scene skrip buat 1-3 panel storyboard kunci
2. Tiap panel mengambil informasi terkait dari Project State JSON:
   - script (dialog/aksi) → panel.description
   - cinematography (shot/pencahayaan) → panel.camera, panel.lighting
   - visual_dev (palet warna/gaya/penataan scene) → panel.art_direction
   - vfx (penandaan efek khusus) → panel.vfx_notes
2b. **Pengikatan subtitle (batch F2)**: ikatkan entri subtitles[] tingkat atas ke panel menurut progres gambar (isi panel_id; satu panel boleh menampung 0-N entri); entri tanpa panel terkait di Phase 7 diingatkan sebagai belum terikat
3. VFX memuat `references/roles/vfx.md` → untuk panel yang perlu efek khusus lengkapi penjelasan material/partikel/transisi
4. Untuk tiap panel buat `image_prompt` (prompt lengkap yang bisa disuntikkan ke image_gen)
4.5 **[Pengambilan gambar referensi lokasi asli — opsional]** Jika storyboard perlu acuan scene nyata (landmark / bangunan / lanskap alam) dan pengguna belum memberikan foto lokasi asli:
   - Menurut rantai degradasi `references/free-image-sources.md` cari: Wikimedia Commons (tanpa key) → Unsplash / Pexels / Pixabay (key tingkat sesi) → cadangan: minta pengguna melengkapi
   - Ketemu → unduh ke `projects/<name>/frames/` (jangan sematkan URL jarak jauh langsung) → daftarkan ke `file_registry` tingkat atas (source: "search" + credit)
   - Gambar boleh dipakai untuk ilustrasi panel, dan masuk jalur referensi model `image_ref` Phase 7.5 (keputusan 2026-09-28)
   - Disiplin batas laju: ≤10 pemanggilan API/pipeline + cache kata kunci sama 1 jam; melampaui batas tidak memblokir, turun menjadi pengingat
   - Tidak ketemu → minta pengguna memberikan foto, atau moodboard buatan AI sebagai pengganti (⚠️ mungkin menyimpang dari lokasi asli)
5. **[Konfirmasi eksplisit: pembuatan gambar storyboard]** Tampilkan ke pengguna ringkasan panel storyboard yang sudah dirakit (jumlah panel / deskripsi gambar kunci / parameter shot).
   Tanya pengguna: "Apakah memanggil image_gen untuk membuat gambar referensi panel storyboard kunci? (Setelah dibuat, HTML storyboard Phase 7 akan berisi pratinjau gambar sebenarnya)"
   - Pilih "**Buat**" → untuk panel storyboard yang ditandai `layout: "wide"` atau `"establishing"` buat ilustrasinya (saat membuat suntikkan gambar referensi: panel karakter ← jangkar karakter + refs scene; shot kosong ← refs scene)
   - Pilih "**Lewati**" → lanjut. HTML storyboard Phase 7 akan memakai placeholder teks
   - Petunjuk: jika dilewati, saat konfirmasi Phase 7 masih bisa kembali ke langkah ini untuk membuat ulang secara terarah (struktur naskah dan storyboard yang sudah dikonfirmasi tidak hilang)
5b. **[Pendaftaran hasil — tindakan atomik, tidak boleh dilewati]** Setiap gambar panel yang berhasil dibuat: simpan/ganti nama ke `projects/<name>/frames/` → tulis ke `storyboard[panel].generated_url` (path relatif lokal) → **daftarkan ke `file_registry` tingkat atas**: `first_frame_p<panel_id>` (role: "first_frame"; source: "generated"; file_id: "PENDING") → catat nama logis gambar referensi yang disuntikkan ke `storyboard[panel].refs_used` → tambahkan kunci `asset` (batch F1): `{asset_type: "key_shot", asset_id: "shot_p<panel_id>", is_canonical: true}` (aset storyboard kunci)
6. Director meninjau: apakah storyboard menceritakan kisahnya dengan jelas? Apakah komposisi gambar konsisten?
   - **Approve** → masuk Phase 7
   - **Revise** → sesuaikan deskripsi/prompt panel
   - **Reject** → kembali ke Phase 4 tulis ulang scene kunci

---

## Phase 7: Perakitan+penyetelan

| Dimensi | Isi |
|------|------|
| **Peran aktif** | Director (penyetelan) |
| **Kondisi pemicu** | Peninjauan Director Phase 6 lolos |
| **Input** | Project State JSON lengkap (hasil semua phase) |
| **Hasil** | Creative Package lengkap (JSON + kumpulan gambar storyboard), termasuk tuning_notes.* |
| **Peninjauan Director** | Tahap ini peninjauan akhir, Director sendiri yang menjalankan |

### Urutan operasi

0. **[Pemeriksaan gerbang]** Jalankan `python scripts/validate_state.py --phase 7`
   - Jika BLOCKED → keluarkan alasan pemblokiran (storyboard belum selesai/belum disetujui/hilang), kembali ke Phase 6 perbaiki lalu coba lagi
   - Jika PASS → lanjut
1. Periksa kelengkapan Project State JSON: semua `_meta.director_approved` = true
2. Muat `references/meta/verification-checklist.md` periksa satu per satu
3. Jalankan `scripts/prompt_assembler.py` → hasilkan Creative Pack JSON
3b. Director menambahkan `tuning_notes.*`: saran koreksi warna / penyesuaian ritme / penyetelan halus efek khusus / konfirmasi akhir

4. **[Gerbang konfirmasi HTML Storyboard — satu-satunya gerbang konfirmasi akhir]**
   Jalankan `scripts/export_html.py --storyboard <out.html>` untuk membuat HTML pratinjau storyboard lengkap.
   Tampilkan ke pengguna path HTML storyboard + ringkasan parameter kunci (total shot / total durasi / saran resolusi).
   Ingatkan secara eksplisit: "Silakan lihat HTML storyboard, konfirmasi **isi storyboard** (urutan shot / deskripsi komposisi / ukuran shot / gerakan kamera / durasi / ritme / label subtitle). Tata letak HTML dibuat otomatis, hanya untuk pratinjau cepat, tidak mewakili kualitas visual akhir. **Setiap gambar referensi yang Anda konfirmasi akan langsung masuk kompilasi model Phase 7.5, akhirnya diberikan ke model video AI.**"

5. **[Tindakan pengguna — empat opsi + default]**

   ┌─────────────────────────────────────────────────────────────────┐
   │ **Opsi A: "Konfirmasi, masuk kompilasi"**                        │
   │   → setujui storyboard._meta.director_approved = true            │
   │   → kunci storyboard (setelah dikonfirmasi hanya-baca, perubahan harus lewat opsi D pengembalian penuh) │
   │   → masuk langkah 6 ekspor hasil penyerahan                      │
   │                                                                 │
   │ **Opsi B: "Ubah teks/urutan storyboard" (lapisan pertama — ubah di tempat)** │
   │   → pengguna menetapkan panel_id yang diubah + isi perubahan     │
   │   → Director langsung mengedit storyboard[].prompt / scenes[].duration │
   │   → ⚠️ Boleh diubah: teks prompt / durasi / urutan panel / tuning_notes │
   │   → ❌ Tidak boleh diubah: camera.movement / palette / struktur naratif scene (perlu opsi D) │
   │   → perubahan selesai → ekspor ulang HTML → kembali ke langkah 4 gerbang konfirmasi │
   │                                                                 │
   │ **Opsi C: "Buat ulang suatu gambar" (lapisan kedua — pembuatan ulang terarah)** │
   │   → pengguna menetapkan panel_id (boleh pilih banyak, mis. S03, S05) │
   │   → kembali ke Phase 6 langkah 5 (termasuk penyuntikan + pendaftaran 5b), hanya buat ulang panel terpilih │
   │   → gambar baru ditulis ke generated_url; first_frame kunci sama ditimpa (file_id lama hangus) │
   │   → ⚠️ Panel tetangga mungkin gayanya tidak konsisten → ingatkan tetapi tidak dilarang │
   │   → pembuatan ulang selesai → ekspor ulang HTML → kembali ke langkah 4 gerbang konfirmasi │
   │                                                                 │
   │ **Opsi D: "Sesuaikan gerakan kamera/palet warna/struktur" (lapisan ketiga — pengembalian penuh)** │
   │   → pengguna menjelaskan dimensi yang tidak memuaskan            │
   │   → Director menentukan Phase tujuan pengembalian (3/4/5/6)       │
   │   → jalankan "pengembalian dengan mempertahankan": hanya ubah scene/panel terdampak, tidak membongkar semuanya │
   │   → kembali ke Phase 3 (palet warna) → AD menetapkan ulang palette → berjenjang ke Phase 6/7 │
   │   → kembali ke Phase 4 (gerakan kamera/naskah) → Writer/DP menulis ulang → berjenjang ke Phase 6/7 │
   │   → pembaruan berjenjang selesai → kembali ke langkah 4 gerbang konfirmasi │
   │                                                                 │
   │ **Default (30 detik tanpa tindakan)** → setara opsi A, otomatis masuk langkah 6 │
   │   → kompilasi adalah transformasi deterministik, tidak menimbulkan biaya, masalah bisa ditemukan di penanda kualitas Phase 7.5 │
   └─────────────────────────────────────────────────────────────────┘

6. Konfirmasi lolos → Director menyetujui storyboard._meta.director_approved = true
   → masuk langkah 6.5 (pemilihan model)

6.5 **[Pemilihan model dan media — prasyarat kompilasi]** Baca `references/model-compiler.md` §Pemilihan model dan media serta `references/compilers/INDEX.md`:
   - Secara eksplisit tanya pengguna untuk mengonfirmasi dua hal: ① **model target/tool eksekusi** (Seedance 2.0/2.5 / Sand.ai MAGI-2 / Kling / Alibaba Tongyi Wanxiang Wan / MiniMax Hailuo / Google Flow·Veo 3.1 / WorkBuddy Agent umum, atau "tolong rekomendasikan"); ② **media penyerahan** (`api_bundle` paket proyek CLI·REST·SDK / `studio_runbook` kartu operasi workbench Web / `agent_handoff` buku tugas salin-sekali-klik Agent umum)
   - Model yang belum diadaptasi → Agent membaca dokumentasi resmi, merangkum parameter lalu memasukkannya ke kompiler (kompiler mempertahankan batas "tidak menjalankan permintaan jaringan", ditandai `adapter_status: "doc-inferred"` + `DEGRADED`)
   - Hasil pilihan ditulis ke `model_compilation.target_model`, `provider`, `delivery_channel` (sinkronkan `_meta`); jika satu perencanaan perlu menghasilkan banyak target, kompilasi historis boleh diarsipkan ke `model_compilation.compilations`
   - Penjelasan sublangkah: tidak memakai loop peninjauan, tidak mengubah jumlah tahap
   - Setelah selesai → masuk langkah 7 (ekspor hasil penyerahan)

7. **[Ekspor hasil penyerahan — konfirmasi eksplisit]**
   Tampilkan ke pengguna opsi ekspor yang tersedia (HTML storyboard sudah dibuat di gerbang konfirmasi, tidak diulang):

   ┌─────────────────────────────────────────────────────────────┐
   │ ✅ Pratinjau storyboard HTML — sudah dibuat (hasil gerbang konfirmasi langkah 4) │
   │                                                             │
   │ Ekspor opsional:                                            │
   │ 📊 Excel tabel teknis storyboard — `export_xlsx.py` nomor shot/ukuran shot/gerakan kamera/pencahayaan/VFX │
   │ 📜 HTML naskah sastra            — `export_html.py --literary <out>` │
   │ 🎬 Sampul video (3:4 WeChat Channels / 4:3 Xiaohongshu) — cover-design-guide.md │
   │    Disarankan dibuat sebelum diterbitkan ke WeChat Channels/Xiaohongshu. Semua materi sampul sudah tersedia (judul/label │
   │    /skema warna/keyframe), sampul HTML yang dibuat bisa langsung di-screenshot untuk dipakai. │
   └─────────────────────────────────────────────────────────────┘

   Tanya pengguna: "Apakah perlu membuat file ekspor di atas?"
   - Menurut pilihan pengguna jalankan skrip terkait satu per satu
   - Kembalikan path file yang dibuat ke percakapan
   - Pengguna boleh memilih "lewati semua" → langsung masuk Phase 7.5

8. Masuk Phase 7.5 (kompilasi model)

---

## Phase 7.5: Kompilasi model

| Dimensi | Isi |
|------|------|
| **Peran aktif** | Model Compiler |
| **Kondisi pemicu** | Creative Package Phase 7 selesai + Director mengonfirmasi |
| **Input** | Project State (script + subtitles + cinematography + visual_dev + sound + storyboard + audio_gen (jika ada)) |
| **Hasil** | JSON model_compilation (instruksi pemanggilan model hasil kompilasi + spec komposisi subtitle + panduan pembuatan audio (jika ada)) |
| **Peninjauan Director** | Opsional — hasil kompiler adalah transformasi deterministik. Pengguna boleh memilih "percaya kompiler" melewati peninjauan, atau memeriksa prompt_trace per shot |
| **Aturan loop** | Tidak berlaku — kompilasi adalah transformasi deterministik, tanpa penilaian kreatif. Jika pengguna tidak puas dengan hasil kompilasi → sesuaikan hasil hulu Phase 3/4/5/6 lalu kompilasi ulang |

### Urutan operasi

1. Model Compiler memuat hub tipis `references/model-compiler.md` + 1 adaptor model terpilih `references/compilers/<provider>.md` + 1 spesifikasi media terpilih `references/channels/<delivery_channel>.md` (muat sesuai kebutuhan, tidak memuat semua adaptor sekaligus)
2. Baca semua field terkait di Project State (lihat `references/model-compiler.md` §Input)
3. **Stage A (IR semantik umum)**: tentukan `shot_intent` tiap shot (`first_frame_lock` / `subject_fidelity` / `multi_shot` / `free_generation`) dan mode ganda `prompt_mode` (`motion_first` penguncian frame pertama mengutamakan gerakan vs `full_visual` visual penuh); pertahankan Narrative Anchor; susun prioritas `ordered_assets[]`; kompilasi `model_compilation.subtitles[]` (tidak masuk Prompt video); periksa `audio_gen.route`
4. **Stage B (adaptasi dialek model)**: menurut aturan adaptor terpilih kompilasi per shot `compiled_prompt`, gerakan shot (bahasa alami / kurung siku MiniMax / JSON `camera_control` Kling), sub-routing `sub_model` (mis. Wan I2V vs R2V, Flow Frames vs Ingredients), pemangkasan slot dan luapan, penyambungan antarshot `shot_chain`, penanda kualitas dan estimasi biaya multivaluta `cost_estimate`
5. **Stage C (emisi media penyerahan)**: tulis `shots[].execution` (`api_bundle` CLI/JSON/SDK + `upload_steps`; `studio_runbook` panduan operasi workbench Web; `agent_handoff` metadata buku tugas per scene `batch_groups`; Seedance 2.0 sekaligus mempertahankan `arkcli_command` untuk kompatibilitas mundur)
6. **Validasi dry-run deterministik**: jalankan `python scripts/validate_compilation.py --input <project-state.json>`, validasi keaslian path lokal di disk, batasan keras durasi/resolusi/rasio/slot model target, konflik audio bawaan, sintaks payload JSON dan pemasangan subtitle
7. **Ekspor konsol penyerahan interaktif + paket serah terima yang bisa disalin**:
   - Jalankan `python scripts/export_html.py --input <project-state.json> --compilation <exports/compilation-preview.html>` untuk me-render konsol interaktif multimedi (mendukung salin sekali klik Prompt / path absolut mesin ini / perintah API / buku tugas satu scene penuh WorkBuddy / kartu operasi Flow + centang progres)
   - Jalankan `python scripts/export_handoff.py --input <project-state.json> --out-dir <exports/>` untuk sekaligus menulis ke disk buku tugas Markdown / kartu operasi Web / paket proyek API
   - Tampilkan ke pengguna: path HTML dan paket serah terima + ringkasan (model target / media / status teruji / total durasi / estimasi biaya / penanda kualitas)
7b. **[Pertanyaan panduan model audio — batch F3]** (hanya route = external / mixed) Setelah kompilasi selesai, menurut `references/audio-gen-routing.md` tanya dan pandu pengguna memilih model musik dan sulih suara (adaptasi musik gelombang pertama: MiniMax Music 3.0; perencanaan sulih suara: Volcengine Ark — proyek khusus menunggu dibuka); pilihan ditulis ke `audio_gen.music.target_model` / `audio_gen.voice.target_tool`

8. **[Konfirmasi kedua pengguna — berdasarkan HTML konsol penyerahan kompilasi]**
   Periksa: Prompt hasil kompilasi / pemetaan path materi mesin ini / payload eksekusi atau buku tugas serah terima / estimasi biaya / spec subtitle (jika ada).
   - **Konfirmasi** → setujui `model_compilation._meta.director_approved = true` ("percaya kompiler" boleh langsung konfirmasi)
   - **Tidak puas** → kembali ke Phase hulu untuk menyesuaikan, atau ganti model target/media lalu kompilasi ulang (target historis boleh dipertahankan di `model_compilation.compilations`)
9. Jika `_quality.overall = INSUFFICIENT` pada shot mana pun → **jeda**, minta konfirmasi pengguna lalu lanjut

---

## Phase 8: Panduan tool hilir (cadangan — belum dibangun)

> **Status**: ⚠️ Tahap cadangan, tidak dibangun. Pipeline saat ini berakhir setelah Phase 7.5, pengguna memilih sendiri tool hilir untuk eksekusi.
> **Prinsip desain**: Phase 8 adalah "papan penunjuk bandara" — memberi tahu gerbang keberangkatan mana, tidak ikut naik pesawat untukmu.

| Dimensi | Isi |
|------|------|
| **Peran aktif** | Tool Guide (belum dibangun) |
| **Kondisi pemicu** | Kompilasi Phase 7.5 selesai + Director mengonfirmasi (belum ditetapkan) |
| **Input** | JSON `model_compilation` |
| **Hasil** | Menu opsi tool (estimasi biaya / estimasi waktu / skenario penggunaan / skema rekomendasi) |
| **Batas** | **Hanya memandu pemilihan, tidak mengeksekusi tool**. Hak eksekusi diserahkan ke skill seperti `volcengine-ark` / `hyperframes` / `comfyui` |

### Batasan yang wajib dipatuhi saat dibangun

1. **Tidak mengeksekusi tool**. Phase 8 tidak memanggil arkcli, tidak memicu komposisi HyperFrames, tidak menjalankan ComfyUI
2. **Tidak mengulang fungsi skill**. Skill `volcengine-ark` sudah punya alur eksekusi arkcli lengkap, Phase 8 hanya melakukan "pemilihan + panduan"
3. **Estimasi biaya wajib konservatif**. Pakai `estimated_cost_cny` di `model_compilation` sebagai acuan
4. **Cadangkan routing multitool**. Ke depan mendukung: Seedance → komposisi HyperFrames, eksekusi arkcli langsung, pembuatan lokal ComfyUI

---

## Ringkasan cepat aturan loop

| Aturan | Penjelasan |
|------|------|
| **Tiap tahap maksimal 2 putaran revisi** | Berlaku seragam Phase 2-6. Putaran 1 Revise→revisi dan serahkan lagi; putaran 2 Revise→Director harus approve (boleh dengan conditions) atau reject dan mulai ulang |
| **NITPICK tidak memakai loop** | Putaran yang hanya berisi [NITPICK] tanpa [CRITICAL]/[SUGGESTION] tidak dihitung ke kuota 2 putaran — Director sebaiknya langsung APPROVE disertai NITPICK |
| **Akibat Reject** | Hasil tahap itu dibuang, kembali ke "kondisi pemicu" tahap tersebut dan jalankan ulang. Umumnya tidak boleh kembali lintas tahap |
| **Pengembalian lintas tahap Phase 7 (pengecualian)** | Saat pengguna di gerbang konfirmasi Phase 7 memilih "Opsi D: pengembalian penuh", Director boleh kembali ke Phase 3/4/5/6. Jalankan "pengembalian dengan mempertahankan" — hanya ubah scene/panel terdampak, tidak membongkar semuanya. Ini pengecualian yang dipicu aktif oleh pengguna, prioritasnya lebih tinggi dari aturan Reject umum |
| **Director sendiri tidak meninjau** | Phase 1 dan Phase 7 adalah tahap yang dijalankan Director sendiri, tidak perlu meninjau diri. Tetapi gerbang konfirmasi HTML storyboard Phase 7 adalah gerbang konfirmasi pengguna (bukan peninjauan diri Director) |
| **Approve with conditions** | Director boleh approve tetapi menambahkan syarat (mis. "palet warna approve, tetapi saturasi biru scene 3 turunkan 10%"), syarat dijalankan di tahap berikutnya |

---

## Matriks aktivasi peran

| Peran | Phase 1 | Phase 2 | Phase 3 | Phase 3.5 | Phase 4 | Phase 5 | Phase 6 | Phase 7 | Phase 7.5 | Phase 8 |
|------|:-------:|:-------:|:-------:|:---------:|:-------:|:-------:|:-------:|:-------:|:---------:|:-------:|
| Director | 🟢 Eksekusi | 🟡 Tinjau | 🟡 Tinjau | 🟡 Tinjau | 🟡 Tinjau | 🟡 Tinjau | 🟡 Tinjau | 🟢 Eksekusi | 🟡 Tinjau | — |
| Writer | — | 🟢 Hasilkan | — | — | 🟢 Hasilkan | — | — | — | — | — |
| Art Director | — | — | 🟢 Hasilkan | — | — | — | — | — | — | — |
| DP | — | — | — | — | 🟢 Hasilkan | — | — | — | — | — |
| Sound Designer | — | — | — | — | — | 🟢 Hasilkan | — | — | — | — |
| VFX | — | — | — | — | — | — | 🟢 Hasilkan | — | — | — |
| Model Compiler | — | — | — | — | — | — | — | — | 🟢 Eksekusi | — |
| Tool Guide | — | — | — | — | — | — | — | — | — | 🔵 Cadangan |

🟢 = eksekusi/hasilkan &nbsp;&nbsp; 🟡 = tinjau &nbsp;&nbsp; — = tidak diaktifkan

---

## Dependensi lintas tahap

- Phase 3 boleh membaca `script.scenes[]` Phase 2 (daftar scene), tetapi tidak membaca dialog Phase 4
- Phase 4 berurutan: Writer menghasilkan dulu → DP kemudian menumpuk shot (mencegah DP memengaruhi dialog)
- Phase 5 boleh membaca hasil lengkap Phase 4 (suara perlu tahu emosi tiap scene)
- Phase 6 membaca semua hasil sebelumnya (titik integrasi)
- VFX diaktifkan di Phase 6, penandaannya ditumpuk ke panel storyboard
- Phase 7.5 membaca semua hasil Phase 3/4/5/6, tidak mengubah field hulu mana pun
- first_frame_ref Phase 7.5 bergantung pada pendaftaran Phase 6 langkah 5b (file_registry `first_frame_p<panel_id>`); shot yang belum terdaftar → peringatan dry-run
- Gerbang konfirmasi Phase 7 mendukung kembali ke Phase 6 langkah 5 (pembuatan ulang terarah, opsi C) atau kembali ke Phase 3/4 (pengembalian penuh, opsi D). Saat kembali jalankan cara "mempertahankan" — bagian yang tidak terdampak tidak dibuang
- Phase 8 cadangan membaca JSON `model_compilation` → memandu pengguna memilih tool hilir (tidak mengeksekusi)
