# Sumber Gambar Bebas Hak Cipta — Free Image Sources

> **Peran**: Panduan memperoleh gambar referensi pemandangan nyata — rantai degradasi pencarian + penandaan sumber + disiplin penggunaan. Untuk Phase 1 / 3 / 3.5 / 6 dalam mencari foto referensi adegan nyata (landmark / bangunan / lanskap alam / pemandangan jalan kota), menutupi penyimpangan generasi gambar AI pada pemandangan nyata.
> **Batasan**: Hanya pencarian dan pengunduhan (setelah diperoleh, dilokalkan); tidak mengubah batasan compiler "tidak menjalankan permintaan jaringan". Hak cipta tidak dijadikan syarat penyaringan/pemblokiran (keputusan 2026-09-28: semua sumber boleh dimasukkan ke model; informasi lisensi hanya sebagai catatan fakta).
> **Posisi konstitusi**: `references/free-image-sources.md` — perhatian lintas bagian, diletakkan di root references.
> **Terakhir diperbarui**: 2026-09-28 | v0.31.0

---

## Skenario yang Cocok

Dipakai saat storyboard / pengarahan artistik membutuhkan **referensi adegan nyata** (landmark, bangunan, lanskap alam, pemandangan jalan kota) dan pengguna belum menyediakan foto pemandangan nyata. Titik pemicu utama:

- **Phase 6 sub-langkah 4.5** (storyboard membutuhkan referensi landmark/elemen tertentu — pintu masuk utama)
- Phase 1 pengguna mendeskripsikan lokasi konkret tetapi belum menyediakan foto (referensi suasana)
- Phase 3 referensi mood adegan AD / Phase 3.5 perbandingan pemandangan nyata vs generasi AI

> ⚠️ Pelajaran (uji langsung "Kucing Keliling Guangzhou" 2026-06-30): lengkungan jembatan / posisi stasiun metro hasil generasi gambar AI menyimpang dari struktur aslinya. Prioritas referensi adegan nyata: **foto asli pengguna > gambar pemandangan nyata hasil pencarian > moodboard generasi AI (hanya upaya terakhir, dan wajib ditandai "generasi AI, bukan pemandangan nyata")**.

## Rantai Degradasi Pencarian (Urutan Default)

```
① Wikimedia Commons (tanpa key, platform terbuka, cakupan landmark Mandarin bagus)
     │ Tidak ditemukan atau cakupan tidak cukup
     ▼
② Unsplash → Pexels → Pixabay (API resmi, butuh key tingkat sesi —— keputusan 7A)
     │ Tidak ditemukan
     ▼
③ Cadangan: minta pengguna melengkapi
   "Tidak dapat menemukan foto pemandangan nyata [nama landmark]. Disarankan Anda menyediakan satu foto lokal,
     atau memilih moodboard generasi AI sebagai pengganti (⚠️ adegan generasi AI mungkin menyimpang dari pemandangan nyata)"
```

> Urutan disusun menurut **ketersediaan rekayasa** (sumber tanpa key didahulukan), bukan urutan lisensi.

## Poin Penting Sumber Gambar

| Sumber gambar | Key | Batas laju (referensi) | Cakupan landmark Mandarin | Catatan |
|------|-----|------------|-------------|------|
| **Wikimedia Commons** | Tanpa key | Longgar (platform terbuka) | ✅ Bagus (mis. "Menara Guangzhou" "Jembatan Liede") | Pilihan utama default; API mengembalikan metadata terstruktur (penulis bisa diekstrak dari extmetadata) |
| Unsplash | Butuh key | 50 req/jam | ⚠️ Didominasi bangunan Barat | API resmi |
| Pexels | Butuh key | 200 req/jam | ⚠️ Sama seperti di atas | API resmi |
| Pixabay | Butuh key | 100 req/jam | ⚠️ Sama seperti di atas | API resmi |

**Perhatian anti-scraping**: Sumber tanpa API resmi seperti Baidu Images / Google Images **tidak di-scrape secara otomatis** (anti-scraping ketat, hak cipta tidak jelas) — bila diperlukan, cukup minta pengguna melengkapi secara manual.

### Poin Penting Pencarian Wikimedia Commons

- Coba kata kunci Mandarin dan Inggris sekaligus ("Menara Guangzhou" / "Canton Tower")
- Setelah entri pencarian ditemukan, ambil tautan langsung gambar (imageinfo.url) + URL halaman (descriptionurl) + penulis (extmetadata.Artist)
- Penandaan sumber: penulis + platform ditulis ke `credit` / `origin_url` pada `file_registry` (metadata penelusuran asal)

### Poin Penting Sumber Key Tingkat Sesi (Keputusan 7A)

- Key disediakan pengguna dalam sesi (variabel lingkungan sementara), **tidak disimpan ke repositori, tidak ditulis ke file skill mana pun**
- Pengguna tidak menyediakan key → lewati lapisan ini, langsung ke cadangan
- Setelah ditemukan, tandai menurut sumber: `source: "search"` + `credit: "<penulis> · <platform>"` + `origin_url`

## Disiplin Penggunaan

1. **Unduh ke lokal baru direferensikan**: Hasil pencarian **wajib diunduh** ke `projects/<name>/frames/` (URL jarak jauh bisa kedaluwarsa), disematkan dengan path lokal ke storyboard / file_registry —— tidak diperbolehkan menulis URL jarak jauh langsung ke panel storyboard.
2. **Pencatatan registri**: Setiap gambar yang diperoleh dicatat ke **`file_registry` tingkat atas** Project State (entri memuat `local_path` / `role` / `weight` / `source: "search"` / `credit` / `origin_url`).
3. **Memasukkan ke model**: Gambar hasil pencarian **setara** dengan yang disediakan pengguna / hasil generasi gambar dalam memasuki jalur referensi model `image_ref` (keputusan 2026-09-28; penandaan sumber hanya untuk penelusuran asal).
4. **Disiplin batas laju** (mencegah pipeline macet):
   - Sekali menjalankan pipeline ≤10 panggilan API (pilihan terkurasi, bukan pencarian menyeluruh)
   - Hasil kata kunci yang sama di-cache selama 1 jam, tidak meminta ulang
   - Pelampauan batas / timeout apa pun → degradasi ke permintaan cadangan, **tidak memblokir pipeline**
5. **Hanya cari yang belum dimiliki pengguna**: Pengguna sudah menyediakan gambar referensi → lewati pencarian.

## Hubungan dengan Rantai Kompilasi

Gambar referensi pemandangan nyata yang diperoleh pada Phase 7.5 menjadi input `image_ref` (saran weight: mood adegan 0.5-0.7). Compiler hanya mengonsumsi entri yang sudah ada di file_registry; semua aksi pencarian / pengunduhan diselesaikan Agent sebelum kompilasi.

> Terkait: `references/model-compiler.md` §Strategi Konsistensi Karakter (gambar referensi diteruskan langsung ke downstream, tidak diceritakan ulang).
