# Matriks Tool — Tool Selection Matrix

> **Posisi**: membantu Agent dan pengguna memutuskan "proyek/tahap ini pakai tool apa?". Bukan tutorial tool — ini panduan keputusan.
> **Tool yang dicakup**: Seedance 2.0/2.5 / Sand.ai MAGI-2 / Kling / Alibaba Tongyi Wanxiang Wan / MiniMax Hailuo / Google Flow (Veo 3.1) / WorkBuddy Agent umum / ComfyUI / HyperFrames / Suno. Matriks kemampuan compiler video lengkap lihat `references/compilers/INDEX.md`.
> **Batasan konstitusi**: Muse Video tidak generate video/audio sebenarnya — hanya menghasilkan Creative Package. Matriks ini membantu pengguna menghubungkan tiap bagian Package ke tool yang tepat.

---

## Gambaran Kemampuan Tool

| Tool | Bisa melakukan | Tidak bisa melakukan | Kurva belajar | Biaya |
|------|------|--------|---------|------|
| **Seedance 2.0 / 2.5 (Volcengine Ark)** | Output komersial 4K 10-bit, long take multi-babak 4–30s, penjangkaran karakter/produk kuat, sinkronisasi audio-visual native, pratinjau `draft_mode` | Tidak ada (mendukung `arkcli`/SDK + `agent_handoff`) | Rendah | Ditagih per token |
| **Sand.ai MAGI-2** | Long take 1080p sinematik 4–30s, sinkronisasi dialog/soundscape native, 10 gambar + 5 referensi video, API ganda native/kompatibel Ark | Resolusi terkunci 1080p | Rendah | Ditagih per detik |
| **Kling (3.0 Omni / 4.0)** | `camera_control` 3D terstruktur, referensi Omni multi-elemen, 4K HDR, audio native | — | Rendah | Bayar per detik/tingkatan |
| **Alibaba Tongyi Wanxiang Wan (2.6 / 2.7+)** | Semantik Mandarin kuat, I2V frame awal-akhir dan R2V `characterN` pemisahan otomatis, Multi-Shot native | Butuh URL publik/OSS | Rendah | Ditagih per detik |
| **MiniMax Hailuo (2.3 / H3 / S2V-01)** | 15 kontrol gerakan kamera kurung siku resmi, performa dinamika kuat, konsistensi subjek manusia (S2V-01) | 1080P terkunci 6s; I2V utama butuh sulih suara dan musik eksternal | Rendah | Bayar per pemakaian |
| **Google Flow / Veo 3.1** | Workbench browser Ingredients(≤3)+Frames+SceneBuilder penyempurnaan sutradara, atau batch run SDK `google-genai` | Flow tidak punya API publik (lewat kartu operasi); hanya 16:9/9:16 | Rendah | Flow Credits / per detik |
| **WorkBuddy dan Agent umum lainnya** | Langsung membaca hard disk lokal, output massal per scene, salin satu klik lembar tugas per scene (`agent_handoff`) | Routing lapisan bawah relatif black box (mengandalkan maksud kanal dan gambar referensi berurutan untuk menjaga stabilitas) | Sangat rendah | Menurut paket host |
| **ComfyUI** | Generate still frame, transfer gaya, inpainting lokal, workflow video open source (Wan/Hunyuan) | Rendering real-time, overlay subtitle | Curam (berbasis node) | Lokal gratis / cloud berbayar |
| **HyperFrames** | Komposisi video HTML (scene+animasi+burn-in subtitle+musik), orkestrasi campuran teks/gambar/audio | Generate gambar/video AI (ini compositor, bukan generator) | Sedang | Lokal gratis |
| **Suno / MiniMax Music** | Generate musik AI (termasuk lirik+vokal) | Video, gambar | Rendah | Kuota gratis+berbayar |

---

## Pohon Keputusan: dari Creative Package ke Tool

```
Creative Package-ku memuat [X], harus pakai tool apa untuk generate?

1. Gambar referensi storyboard (storyboard image_prompt)
   → ComfyUI (Flux/SDXL) generate still frame
   Alasan: kualitas tertinggi, kontrolabilitas terkuat, bisa dipadukan dengan tool konsistensi seperti IP-Adapter

2. Klip video dinamis (perlu generate dari nol)
   ├─ Prioritas kualitas, anggaran cukup → Kling / Runway Gen-3
   │   Alasan: batas atas kualitas generate video saat ini
   ├─ Prototipe cepat / biaya rendah → Pika
   │   Alasan: tercepat dari teks ke video
   └─ Butuh kontrol presisi (menentukan gerakan kamera, timeline) → ComfyUI + AnimateDiff
       Alasan: paling bisa dikontrol, tetapi butuh kemampuan teknis

3. Komposisi video (materi yang ada → penyambungan+efek khusus+subtitle+musik)
   → HyperFrames
   Alasan: dirancang untuk komposisi video HTML, mendukung native sinkronisasi subtitle+animasi+audio

4. Musik pengiring/musik latar
   → Suno AI
   Alasan: pilihan terbaik generate musik AI, mendukung kustomisasi gaya+vokal

5. Desain efek suara
   ├─ Efek suara umum → pustaka materi efek suara (Artlist/Epidemic Sound)
   └─ Efek suara khusus (suara proyeksi hologram/suara medan energi) → synthesizer / pascaproduksi
```

---

## Rekomendasi Rantai Tool per Jenis Skenario

| Jenis skenario | Gambar referensi | Klip video | Komposisi+subtitle+musik | Efek suara |
|---------|--------|---------|--------------|------|
| **Iklan studio** | ComfyUI (Flux) generate moodboard + gambar storyboard | Kling/Runway (jika membuat iklan dinamis) | HyperFrames | Pustaka materi |
| **Demo produk** | ComfyUI (SDXL) + prompt produk presisi | Kling (tampilan dinamis produk) | HyperFrames | Pustaka materi + efek suara UI |
| **Penampilan LOGO** | ComfyUI (Flux/SDXL) | ComfyUI + AnimateDiff atau HyperFrames (animasi CSS) | HyperFrames | Synthesizer |
| **Setting sci-fi** | ComfyUI (Flux) still frame sinematik | Kling / Runway | HyperFrames | Synthesizer + pustaka materi |

---

## Sinyal Pergantian Tool

| Tool saat ini | Sinyal | Target pergantian |
|---------|------|---------|
| **ComfyUI** | Gaya gambar hasil generate tidak stabil, kualitas gambar mencapai bottleneck | Periksa prompt dan parameter → pertimbangkan upgrade ke Flux (jika memakai SDXL) |
| **Kling** | Gerakan video tidak alami, karakter berubah bentuk | Runway (konsistensi karakter Gen-3 Alpha lebih baik) |
| **Runway** | Scene terlalu kompleks, durasi terlalu panjang | Kling (batas atas scene kompleks lebih tinggi) |
| **HyperFrames** | Butuh transformasi 3D kompleks/efek khusus CG | ComfyUI + AnimateDiff / Blender |
| **Suno** | Gaya musik kurang presisi, durasi kurang | Penyambungan multi-segmen atau pertimbangkan musik berlisensi pustaka materi |

---

## Pemetaan Creative Package → Input Tool

| Field Creative Package | Tool yang bersesuaian | Cara input |
|----------------------|---------|---------|
| `storyboard.panels[].image_prompt` | ComfyUI | Langsung sebagai input positive prompt |
| `visual_dev.palette[]` | ComfyUI / HyperFrames | ComfyUI pakai color LUT; HyperFrames pakai variabel CSS |
| `cinematography.shot_list[]` | Semua tool video | Diinjeksikan sebagai deskripsi shot ke prompt generate video |
| `script.scenes[]` | HyperFrames | Sebagai deskripsi scene timeline |
| `storyboard.panels[].camera` | HyperFrames / Kling | HyperFrames pakai CSS transform untuk simulasi; Kling pakai deskripsi camera control |
| `sound.music_style` | Suno AI | Sebagai input prompt gaya |
| `sound.sfx_notes[]` | Pustaka materi | Sebagai kata kunci pencarian |
| `sound.narration_tone` | Tool TTS mana pun | Sebagai parameter sintesis suara (kecepatan nada/intonasi/warna suara) |

---

## Trade-off Biaya-Kualitas

```
                         Biaya tinggi × Kualitas tinggi
                              │
                    Kling ────┼──── Runway Gen-3
                              │
              ComfyUI+LoRA ───┼──── ComfyUI+Flux
                              │
        ComfyUI+SDXL ─────────┼──── Suno Pro
                              │
   HyperFrames ───────────────┼──── Pika
                              │
                         Biaya rendah × Cepat
```

### Skema awal yang direkomendasikan (anggaran nol)

1. **Gambar referensi**: ComfyUI (lokal gratis) + model Flux/SDXL
2. **Komposisi video**: HyperFrames (lokal gratis)
3. **Musik**: kuota gratis Suno
4. **Efek suara**: pustaka materi gratis (Freesound.org / Pixabay)

### Skema lanjutan yang direkomendasikan (ada anggaran)

1. **Gambar referensi**: ComfyUI + LoRA kustom (konsistensi karakter)
2. **Klip video**: Kling (klip dinamis kualitas tinggi)
3. **Komposisi video**: HyperFrames
4. **Musik**: Suno Pro (lisensi komersial)
5. **Efek suara**: langganan Artlist / Epidemic Sound

---

## Paragraf Prompt Injeksi Agent

```
Ketika pengguna perlu memilih tool hilir:

1. Konfirmasi bagian Creative Package mana yang perlu digenerate
2. Cocokkan tool terbaik dengan pohon keputusan
3. Berikan opsi dengan merujuk tabel trade-off biaya-kualitas (setidaknya berikan dua opsi "skema gratis" dan "skema kualitas terbaik")
4. Jika pengguna berkata "aku tidak tahu pakai yang mana" → rekomendasi default: ComfyUI (gambar referensi) + HyperFrames (komposisi) + Suno (musik)
5. Jangan memutuskan anggaran untuk pengguna — daftarkan opsi, biarkan pengguna memilih
```
