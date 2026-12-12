# Routing dan Adaptasi Generasi Audio — Audio-Gen Routing

> **Peran**: Pusat pemilihan rute dan adaptasi audio — pertanyaan rute + bagian adaptasi (satu bagian per model, judul bagian adalah registrasinya) + aturan pencatatan trek audio. Setelah arah suara difinalkan, file ini menentukan "bagaimana audio dibuat, model apa yang dipakai, dan bagaimana diserahkan".
> **Batasan**: File ini mendefinisikan pilihan dan ketentuan; **batasan eksekusi = hanya mengompilasi instruksi, tidak ikut menggenerasi** (keputusan 2026-09-29) — generasi sebenarnya dilakukan oleh pengguna/alat downstream. File ini tidak memuat logika eksekusi.
> **Dipakai oleh**: `pipelines/default.md` (Phase 5 langkah 3b pertanyaan rute / Phase 7.5 langkah 7b panduan model)
> **Posisi konstitusi**: `references/audio-gen-routing.md` — perhatian lintas bagian, diletakkan di root references (mencerminkan pola adaptasi `image-gen-routing.md` / `model-compiler.md`).
> **Terakhir diperbarui**: 2026-09-29 | v0.35.1

---

## Pemilihan Rute Audio (Alur)

> Isomorfik dengan sisi generasi gambar/video: tentukan rute dulu, baru pilih model. Ditanyakan di akhir Phase 5 (langkah 3b), pilihan ditulis ke `audio_gen.route`.

1. **Tampilkan kandidat rute** (≤3 + lainnya/penjelasan):
   - **R1 Bawaan model video**: Seedance `--generate-audio` sinkronisasi audio-visual — tanpa biaya tambahan; musik tidak bisa dikustomisasi, tanpa lirik
   - **R2 Generasi eksternal**: model musik + pengisi suara (TTS/alat khusus) + pustaka efek suara → file trek audio → penyelarasan dan penggabungan di tahap akhir
   - **R3 Tanpa audio** (visual saja)
   - **R4 Campuran**: misalnya suara lingkungan bawaan + musik latar eksternal (**pembagian tugas wajib dinyatakan eksplisit**, agar dua trek tidak bertabrakan)
2. **Aturan bertanya**: kandidat ≥2 → tanyakan secara eksplisit; jika tidak yakin, saran defaultnya "butuh musik kustom → R2; cukup sinkronisasi audio-visual → R1"
3. **Waktu pemilihan model**: R2 / R4 → tanyakan sebagai panduan setelah kompilasi Phase 7.5 selesai (langkah 7b) — adaptasi batch pertama musik lihat §Adaptasi: MiniMax Music 3.0; perencanaan pengisi suara lihat §Adaptasi: Pengisi Suara (TTS)
4. **Titik penulisan**: `audio_gen.route` (+ `_meta`); produk trek audio dicatat di `file_registry` tingkat atas (`asset_type: "audio"`, protokol lihat `references/reference-image-over-text.md` §Protokol Referensi Aset)

> **Pengingat lisensi komersial (lampirkan setiap kali bertanya/memilih)**: Ketentuan lisensi layanan generasi musik dan pengisi suara berbeda-beda — sebelum memilih, pastikan "apakah boleh untuk komersial / apakah wajib atribusi / kepemilikan output".

> **Pengingat ketersediaan musik (terverifikasi 2026-09-29)**: API musik MiniMax (antarmuka berbayar `music-3.0`) sejak 2026-08-20 **tidak lagi untuk pengguna baru**, dan antarmuka gratisnya sudah berhenti beroperasi — sebelum memakai rute R2 / R4, periksa dulu ketersediaan akun; jalur alternatif lihat §Adaptasi: MiniMax Music 3.0.

---

## Penanganan Model yang Belum Teradaptasi

> Mencerminkan image-gen-routing: jika belum ada parameter yang tersedia → cari dokumentasi resmi model terkait.

1. **Agent membaca dokumentasi resmi**: buka dokumentasi resmi model dengan `web_extract` / `browser_navigate`
2. **Saring lima elemen**: ID model / cara pemanggilan (CLI / API) / format input (prompt / lirik / audio referensi) / durasi dan spesifikasi output / **ketentuan lisensi komersial**
3. **Bangun set parameter sementara**: tandai **"📄 Inferensi dokumentasi · belum teruji"**
4. **Uji coba kasus pertama**: generasi 1 segmen dengan biaya minimal + konfirmasi pengguna, baru masuk ke batch
5. **Jalur peningkatan**: setelah uji coba lolos, bekukan parameter ke bagian "Adaptasi" baru di dokumen ini (tandai ✅ teruji)

---

## Aturan Pencatatan Trek Audio

| Jenis trek audio | Kunci pencatatan (file_registry tingkat atas) | Keterangan |
|---------|------------------------------|------|
| Musik latar (segmen musik) | `audio_music_<slug>` | Produk tingkat segmen (digenerasi per segmen scene; musik utuh yang menyambung sepanjang film wajib dipotong dan diselaraskan) |
| Pengisi suara (narasi/dialog) | `audio_vo_<seq>` | Produk per kalimat/per segmen; parameter berasal dari `sound.narration` |
| Efek suara | `audio_sfx_<slug>` | Diambil dari pustaka materi atau digenerasi; kata kunci berasal dari `sound.sfx_notes` |

- Semuanya dicatat dengan kunci `asset`: `{asset_type: "audio", asset_id: "audio_<slug>", is_canonical: …}`; `source` diisi menurut sumbernya (`generated` / `search` / `user`)
- **Disiplin penyelarasan**: durasi video AI tidak presisi → trek audio dibuat pada "tingkat segmen", setelah diserahkan dipotong / di-loop mengikuti durasi sebenarnya (**tidak menjanjikan sinkronisasi tingkat frame**)

---

## Adaptasi: MiniMax Music 3.0 (Musik · Batch Pertama)

> **Endpoint**: `POST https://api.minimax.cn/v1/music_generation` (Bearer API_key)｜**Status pengujian**: 📄 Terverifikasi dari dokumentasi · belum teruji (2026-09-29 diisi ulang berdasarkan dokumentasi resmi; setelah uji coba naik menjadi ✅)

> ⚠️ **Pengumuman ketersediaan (poin utama teks asli resmi)**: Sejak **2026-08-20**, antarmuka berbayar (generasi musik / generasi lirik) **tidak lagi melayani pengguna baru** (pengguna berbayar lama tetap bisa memakai); antarmuka gratis (`Music-3.0-free` / `Music-2.6-free` / `music-cover-free`) **sudah berhenti beroperasi**. Jalur alternatif: ① produk [MiniMax Audio](https://www.minimax.cn/audio); ② **model open source** `MiniMax-Music3` ([Hugging Face](https://huggingface.co/MiniMaxAI/MiniMax-Music3) / [ModelScope](https://modelscope.cn/models/MiniMax/MiniMax-Music3), bisa di-deploy sendiri). **Sebelum memakai, periksa dulu ketersediaan akun.**

| Item | Isi |
|----|------|
| Identitas model | `music-3.0` (direkomendasikan; pengguna Token Plan / berbayar, RPM 120)｜Sefamili: `music-2.6` (generasi sebelumnya) · `music-cover` (cover, butuh audio referensi) |
| Format input | `prompt` deskripsi gaya/emosi/suasana (≤2000 karakter) + `lyrics` lirik (`\n` untuk pindah baris; tag struktur `[Intro]` `[Verse]` `[Pre Chorus]` `[Chorus]` `[Interlude]` `[Bridge]` `[Outro]` `[Post Chorus]` `[Transition]` `[Break]` `[Hook]` `[Build Up]` `[Inst]` `[Solo]`; wajib untuk non-instrumental ≤3500) |
| Instrumental / lirik otomatis | `is_instrumental: true` → tanpa lirik (prompt wajib); `lyrics_optimizer: true` + lyrics kosong → lirik digenerasi otomatis dari prompt |
| Parameter kunci | `model` / `prompt` / `lyrics` / `is_instrumental` / `lyrics_optimizer` / `stream` (default false) / `output_format` (`hex` default · `url` 24 jam) / `audio_setting` (`sample_rate` 44100 · `bitrate` 256000 · `format` mp3) / `aigc_watermark` (default false, berlaku untuk non-streaming) |
| Output | Respons `data.audio` (hex atau url) + `extra_info` (`music_duration` milidetik · `sample_rate` · `channel` 2 · `bitrate` · `size`); url berlaku 24 jam |
| Durasi dan spesifikasi | Ditentukan oleh lirik / deskripsi; contoh output mp3 44.1kHz stereo 256kbps |
| Lisensi komersial | ⚠️ **Wajib diperiksa**: verifikasi cakupan komersial dan kewajiban atribusi menurut ketentuan layanan MiniMax (`aigc_watermark` default mati) |
| Status pengujian | 📄 Terverifikasi dari dokumentasi · belum teruji — **setelah uji coba khusus (1 segmen biaya minimal) lolos, naik menjadi ✅** |

Contoh pemanggilan (dokumentasi resmi):

```bash
curl --request POST \
  --url https://api.minimax.cn/v1/music_generation \
  --header 'Authorization: Bearer <API_KEY>' \
  --header 'Content-Type: application/json' \
  --data '{
    "model": "music-3.0",
    "prompt": "folk indie, melankolis, introspektif, rindu, berjalan sendiri, kafe",
    "lyrics": "[verse]\nLampu jalan redup angin malam membelai\nBayangan memanjang berjalan sendiri",
    "audio_setting": {"sample_rate": 44100, "bitrate": 256000, "format": "mp3"}
  }'
```

> Disiplin tingkat segmen: antarmuka menggenerasi satu lagu utuh dalam sekali panggilan — setelah digenerasi, potong / selaraskan per segmen scene menurut §Aturan Pencatatan Trek Audio (tidak menjanjikan sinkronisasi tingkat frame).
> Keterkaitan: `model-compiler.md` §Kompilasi Audio menghasilkan "instruksi generasi audio + panduan penyelarasan" menurut rute; parameter bagian ini sudah diisi ulang (2026-09-29), setelah uji coba naik menjadi ✅.

---

## Adaptasi: Pengisi Suara (TTS) — Generasi Audio DoubaoVoice Volcengine

> **Endpoint**: `POST https://openspeech.bytedance.com/api/v3/tts/create` (non-streaming)｜**Status pengujian**: 📄 Terverifikasi dari dokumentasi · belum teruji (khusus belum dibuka — "belum diuji dulu", keputusan 2026-09-29)

| Item | Isi |
|----|------|
| Autentikasi | Header permintaan `X-Api-Key` (satu header konsol versi baru; dua header versi lama `X-Api-App-Id` + `X-Api-Access-Key` akan dihentikan) + `X-Api-Request-Id` (ID pelacakan) |
| Identitas model | `seed-audio-1.0` — bahasa: Mandarin / Inggris / Jepang / Korea / rumpun Spanyol / Jerman / Prancis / Portugis Brasil / Thai / Vietnam / Melayu / Filipino / Italia / Rusia / Belanda / Polandia / Turki; mendukung **kontrol timeline** (mengontrol durasi total dan rentang waktu suara manusia dengan bahasa natural) |
| Input | `text_prompt` ≤3000 karakter — tiga mode: teks murni / audio referensi (referensi `@audioN`, ≤3 buah, per buah ≤30 dtk / ≤10MB, wav·mp3·pcm·ogg_opus) / gambar referensi (≤1 gambar ≤10MB, jpeg·png·webp); `speaker` (ID timbre) / `audio_data` / `audio_url` pilih satu, saling eksklusif; referensi gambar dan audio tidak boleh dicampur |
| Konfigurasi output | `audio_config`: `format` (default wav) / `sample_rate` / `speech_rate` [-50,100] / `loudness_rate` [-50,100] / `pitch_rate` [-12,12] / `enable_subtitle` (**timestamp tingkat kalimat / kata**) |
| Output | `audio` (Base64) + `url` (berlaku 2 jam) + `original_duration` (**dasar penagihan, batas sekali panggilan 120 detik**); `enable_subtitle: true` → `subtitle` (timestamp milidetik sentences / words) |
| Watermark | `watermark.aigc_watermark` (eksplisit, penanda ritme di akhir) / `aigc_metadata` (implisit); `content_producer` · `produce_id` · `content_propagator` · `propagate_id` (informasi produksi / penyebaran konten) |
| Lisensi komersial | ⚠️ Verifikasi menurut ketentuan layanan Volcengine (watermark dan informasi konten diaktifkan sesuai kebutuhan kepatuhan) |
| Status pengujian | 📄 Terverifikasi dari dokumentasi · belum teruji — **setelah uji coba khusus, naik menjadi ✅** |

**Keterkaitan dengan arah suara** (saran pemetaan, dirinci pada tahap khusus): `sound.narration.tone` → kontrol deskriptif `text_prompt`; `pace` → `speech_rate`; `distance` / `reverb` → deskripsi `text_prompt`; daftar dialog (`audio_gen.voice.lines[]`) → panggilan per kalimat + penyambungan dan penyelarasan. Timestamp tingkat kata `enable_subtitle` bisa dipakai untuk **penyelarasan suara-teks** (terkait penyelarasan tahap akhir pada spec sintesis subtitle `model-compiler.md` §Sintesis Subtitle).

- Alternatif lokal (catatan fakta, bukan rekomendasi): alat `text_to_speech` Hermes saat ini tersedia (provider edge, gratis; untuk Mandarin harus mengganti timbre zh-CN di konfigurasi) — dievaluasi sesuai kebutuhan pada tahap khusus
- Titik penulisan parameter: `sound.narration`; titik penulisan daftar dialog: `audio_gen.voice.lines[]`

---

## Panduan Ekstensi

> Saat menambah dukungan model audio baru, tambahkan bagian "Adaptasi: <nama model>" di akhir file ini (judul bagian adalah registrasinya — alur pemilihan akan mem-parsing-nya secara otomatis).

### Item wajib

1. **Identitas model**: ID model / alat pemanggilan
2. **Kemampuan input**: dukungan prompt / lirik / audio referensi
3. **Referensi cepat parameter + contoh pemanggilan**
4. **Lisensi komersial** (wajib untuk kategori musik)
5. **Penanda status pengujian**: ✅ teruji (≥1 kasus nyata) atau 📄 inferensi dokumentasi

---

> Terkait: `references/roles/sound-designer.md` (output arah suara) · `references/model-compiler.md` (kompilasi audio) · `references/media/tool-matrix.md` (alat musik/efek suara downstream) · `references/image-gen-routing.md` (routing isomorfik sisi generasi gambar)
