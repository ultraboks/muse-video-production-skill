# Panduan Generate Gambar — Image Generation Guide

> **Posisi**: pusat template prompt tiap skenario + referensi cepat parameter tool generate gambar AI. Bukan mengajarkan "cara memakai ComfyUI" — mengajarkan "cara menulis prompt yang bisa dipakai".
> **Tool yang berlaku**: ComfyUI (Flux/SDXL/SD1.5) / ChatGPT Image (GPT-4o) / Midjourney / DALL-E / NanoBanana (Google) / Jimeng. Berpatokan pada Flux/SDXL, perbedaan tool lain ditandai.
> **Batasan konstitusi**: file ini adalah referensi silang — template prompt Art Director dan tiap dokumen skenario pada akhirnya bermuara ke sini.
> **Routing dan parameter**: model mana yang dipakai / gambar referensi apa yang dibawa / parameter apa → lihat `references/image-gen-routing.md` (panduan ini fokus pada "cara menulis prompt").

---

## Referensi Cepat Tool

| Tool | Kegunaan terbaik | Ciri prompt | Resolusi output | Catatan |
|------|---------|------------|-----------|------|
| **Flux (ComfyUI)** | Still frame sinematik, gambar konsep | Prompt bahasa alami, pemahaman tekstur dan pencahayaan terbaik | 1024-2048px | Pemahaman wajah tidak sedetail SDXL |
| **SDXL (ComfyUI)** | Desain karakter, gambar bergaya | Prompt gaya tag + sintaks bobot | 1024×1024 | Butuh negative prompt |
| **SD1.5 (ComfyUI)** | Generate cepat, VRAM rendah | Prompt gaya tag, butuh lebih banyak panduan | 512×768 | Batas atas kualitas rendah, konsistensi karakter sulit |
| **Midjourney** | Konsep kreatif, gambar suasana | Bahasa alami + parameter (--ar, --style) | 1024-2048px | Kontrolabilitas rendah, cocok untuk eksplorasi arah |
| **DALL-E 3** | Validasi cepat, rendering teks | Bahasa alami, pemahaman teks terbaik | 1024×1024 | Kemampuan stilisasi lebih lemah dari Flux |
| **ChatGPT Image (GPT-4o)** | Rendering teks, penyuntingan multi-putaran, generate gambar percakapan | Bahasa alami, mendukung modifikasi iteratif percakapan, rendering teks terkuat | 1024×1024 / 1024×1536 | Stilisasi cenderung konservatif; penyuntingan multi-putaran adalah keunggulan inti |
| **Nano Banana (Google)** | Potret manusia real shoot komersial tiga tampak, badan botol produk dan label teks Mandarin presisi, penyuntingan multi-referensi | Bahasa alami, rasa realistis kuat, **rendering teks Mandarin sangat baik, tanpa watermark** | 1K–4K (`gemini-nano-banana-2.1`) | Proyek realistis hindari kata seperti `concept art/Miyazaki` untuk mencegah drift ke 2D; kanal gratis bawaan ada cooldown kuota |
| **Seedream 5.5 (Volcengine Ark)** | VFX real shoot sinematik, kaustik fluida, generate storyboard multi-referensi secara massal | Bahasa alami Mandarin-Inggris, mendukung injeksi multi-gambar `ref:file://D:/...` | 2K–4K (16:9 disarankan `2560x1440` PNG lossless) | Secara default ada penanda abu-abu muda "AI-generated" di kanan bawah; generate massal wajib tiap shot direktori tersendiri dan ganti nama |
| **Jimeng (Jimeng/ByteDance)** | Generate gambar/video semantik Mandarin, materi media sosial | Bahasa alami Mandarin, pemahaman elemen Tiongkok baik | 1024-2048px | Kemampuan generate video menonjol; terintegrasi ekosistem Douyin |

---

## Template Prompt

### Template sinematik umum (Flux/SDXL)

```
[deskripsi subjek], [lingkungan], [skema pencahayaan], [tone warna], [metode komposisi], [aspect ratio], [kata kunci kualitas gambar]

Elemen penyusun:
1. Subjek: apa / bahan apa / keadaan apa / sedang melakukan apa
2. Lingkungan: di mana / cuaca apa / waktu apa / suasana apa
3. Pencahayaan: jenis sumber cahaya utama + arah + suhu warna (detail lihat template skema pencahayaan DP)
4. Tone warna: hex warna utama atau deskripsi warna (detail lihat skema tone warna Art Director)
5. Komposisi: metode komposisi + ukuran shot (detail lihat glosarium shot DP)
6. Aspect ratio: 16:9 / 9:16 / 1:1 / 2.39:1
7. Kualitas gambar: 8K, cinematic, photorealistic, film grain, volumetric lighting
```

### Template gambar storyboard (satu baris per panel storyboard)

```
[nomor panel]: [slug scene]
[subjek] di dalam [lingkungan], [aksi], [pencahayaan] dari [arah], [tone warna], [ukuran shot], [metode komposisi], [aspect ratio], gambar sinematik

Contoh:
"Panel 03: s02_confrontation
Karakter laki-laki mengenakan trench coat panjang di dalam koridor beton raksasa, berdiri menyamping memandang ke kejauhan, satu cahaya atas oranye tunggal menyiram dari atas menghasilkan bayangan panjang, tone warna oranye debu + biru hitam, wide shot, rule of thirds (tokoh di 1/3 kiri), 2.39:1, gambar sinematik, volumetric dust particles"
```

### Template gambar produk

```
[nama/deskripsi produk], [kata kunci bahan], sudut pandang [sudut], pencahayaan [pencahayaan], [latar], fotografi produk, iklan komersial, [aspect ratio], 8K HD

Referensi kata kunci bahan (pustaka bahan VFX):
- Kaca: glass material, caustics, transparent, refractive, clean edges
- Logam: polished metal, chrome reflection, brushed aluminum, metallic sheen
- Plastik: matte plastic, soft highlights, satin finish, smooth surface
- Keramik: ceramic, matte glaze, subtle texture, warm white
```

### Template gambar desain karakter

```
[deskripsi karakter], [usia+jenis kelamin], [bentuk tubuh], [gaya rambut+warna rambut], [gaya pakaian], [pose], [pencahayaan], [latar], desain karakter, seni konsep, [gaya]

Contoh:
"Perempuan hacker cyberpunk 25 tahun, bentuk tubuh ramping, rambut pendek asimetris dicat biru, mengenakan jaket hitam gaya techwear + inner turtleneck, berdiri menyamping memeriksa gelang hologram, cahaya bawah biru + cahaya lingkungan magenta, latar gelap, desain karakter, seni konsep, cyberpunk style, character turnaround sheet"
```

---

## Referensi Cepat Parameter

### Parameter yang disarankan Flux (ComfyUI)

| Parameter | Nilai yang disarankan | Penjelasan |
|------|--------|------|
| **Steps** | 20-28 | 25 langkah adalah titik keseimbangan kualitas gambar/kecepatan |
| **CFG** | 3.5-5.0 | CFG Flux jauh lebih rendah dari SDXL |
| **Resolution** | 1024×576 (16:9) / 1024×1792 (9:16) | Flux mendukung resolusi native non-1:1 |
| **Sampler** | Euler / DPM++ 2M | Euler paling stabil |
| **Scheduler** | Simple / Beta | Simple lebih cepat, Beta detail sedikit lebih baik |

### Parameter yang disarankan SDXL

| Parameter | Nilai yang disarankan | Penjelasan |
|------|--------|------|
| **Steps** | 25-40 | Langkah tinggi memperbaiki detail |
| **CFG** | 5-8 | Terlalu tinggi akan oversaturasi/distorsi |
| **Resolution** | 1024×1024 (native) / 896×1152 (9:16) | Non-1:1 butuh Hires fix |
| **Sampler** | DPM++ 2M Karras / Euler A | DPM++ detail baik, Euler A kreativitas banyak |
| **Hires Fix** | 1.5-2x upscale + 15-20 steps | Aspect ratio non-1:1 wajib diaktifkan |

### Parameter yang disarankan SD1.5

| Parameter | Nilai yang disarankan | Penjelasan |
|------|--------|------|
| **Steps** | 20-30 | Di atas 30 langkah hasilnya menurun |
| **CFG** | 7-9 | SD1.5 butuh CFG lebih tinggi |
| **Resolution** | 512×768 (vertikal) / 768×512 (horizontal) | Resolusi native terbaik |
| **Hires Fix** | Wajib diaktifkan | Generate resolusi tinggi langsung akan berkepala/beranggota banyak |

---

## Strategi Negative Prompt

### Negative Prompt umum (SDXL/SD1.5)

```
ugly, deformed, blurry, low quality, bad anatomy, extra limbs, 
poorly drawn face, disfigured, watermark, text, signature, 
out of frame, cropped, jpeg artifacts, bad proportions,
duplicate, cloned face, extra fingers, mutated hands
```

> Flux biasanya tidak butuh negative prompt (Flux tidak sensitif terhadap negative prompt). Jika hasil gambar Flux bermasalah, menyesuaikan CFG lebih efektif daripada menambah kata negatif.

### Negative prompt khusus skenario

| Skenario | Tambahan Negative |
|------|--------------|
| Iklan studio | `cluttered background, harsh shadows, uneven lighting, amateur snapshot` |
| Demo produk | `blurry product, distorted shape, wrong color, reflection artifacts` |
| Penampilan LOGO | `unreadable text, wrong font, messy background, low contrast` |
| sci-fi | `cartoon, anime, illustration, low poly, video game graphics, unreal engine look` |
| Desain karakter | `asymmetrical face, crossed eyes, bad hands, extra fingers, inconsistent clothing` |

---

## Pemeriksaan Kualitas Prompt

- [ ] Memuat 7 elemen: subjek + lingkungan + pencahayaan + tone warna + komposisi + aspect ratio + kualitas gambar
- [ ] Pencahayaan punya arah jelas (bukan "good lighting" melainkan "key light from top-left")
- [ ] Tone warna punya kata warna (bukan "nice colors" melainkan "warm amber tones")
- [ ] Komposisi punya metode konkret (bukan "good composition" melainkan "rule of thirds")
- [ ] Kata kunci kualitas gambar ≤ 5 (jangan menumpuk "8K, 4K, HD, high quality, ultra detailed, masterpiece")
- [ ] Negative prompt hanya menyasar masalah yang diketahui (jangan asal menulis "bad, ugly, worst")
- [ ] Jika gambar produk → nama produk/bahan/sudut/latar semuanya jelas
- [ ] Jika karakter → usia/jenis kelamin/bentuk tubuh/gaya rambut/pakaian/pose semuanya dideskripsikan

---

## Paragraf Prompt Injeksi Agent

```
Ketika kamu perlu generate gambar AI:

1. Ekstrak template prompt dari dokumen skenario/dokumen karakter yang bersesuaian
2. Isi 7 elemen (subjek+lingkungan+pencahayaan+tone warna+komposisi+aspect ratio+kualitas gambar)
3. Pilih parameter menurut tool target (Flux: steps=25, CFG=4 / SDXL: steps=30, CFG=6)
4. SDXL/SD1.5 tambahkan negative prompt umum
5. Panggil tool image_gen untuk generate
6. Setelah generate periksa apakah sesuai deskripsi prompt (jangan berasumsi generate berhasil)
```
