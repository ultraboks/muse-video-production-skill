---
name: muse-video
description: "When the user asks to plan/conceive/design/script/storyboard a video project — e.g. 'rancangkan konsep iklan untukku' 'video demo produk ini sebaiknya dibuat bagaimana' 'buatkan storyboard film pendek sci-fi' 'beri arahan art direction untuk TVC brand ini'. Not for actual video rendering/compositing or AI image/video generation."
version: 0.37.0
author: Hermes Agent (upstream; lihat THIRD_PARTY_NOTICES.md)
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [video, creative, pre-production, storyboard, script, art-direction, filmmaking]
---

# Muse Video — Mesin Perencanaan Pra-Produksi Video AI

> **Catatan integrasi (edisi gabungan):** modul ini memegang tahap 1–2
> (konsep, naskah, storyboard, art direction) dan compiler tahap 6 untuk
> model eksternal dalam urutan produksi di `../../references/production-sequence.md`.
> Output terkuncinya menjadi input modul animasi; jangan membuat versi
> naskah/storyboard saingan di modul lain. Bahasa balasan mengikuti user,
> bukan bahasa dokumen modul ini.

> **Posisi**: menghasilkan Creative Package (naskah + storyboard + art direction + prompt), yang diimpor user ke alat hilir untuk diproduksi.
> **Tidak mengerjakan**: rendering video sungguhan, generate gambar/video AI. Bila alat hilir seperti HyperFrames/ComfyUI tersedia, bisa disambungkan; bila tidak, hasilkan dokumen perencanaan untuk produksi manual.
> **Konstitusi**: muat `CONSTITUTION.md` untuk 5 prinsip desain + aliran data + pola terlarang.

## Pohon Keputusan Routing

```
User meminta kreasi terkait video
        │
        ├─ "Saya sudah membuat video, bantu edit/tambah efek/tambah subtitle" → ini bukan Skill ini. Bila alat compositing video seperti HyperFrames sudah dikonfigurasi, boleh diarahkan ke sana; kalau tidak, beri tahu user bahwa Skill ini menghasilkan naskah storyboard sebagai referensi.
        ├─ "Buatkan/generate video/gambar untukku" → ini bukan Skill ini. Bila ComfyUI/image_gen sudah dikonfigurasi, boleh dipanggil sesuai kebutuhan pada tahap visual; kalau tidak, ganti dengan deskripsi teks.
        │
        └─ "Rancangkan/desainkan/konsepkan video untukku" → ✅ aktifkan Skill ini
                │
                ├─ User menyediakan video referensi (file lokal / URL yang bisa diunduh)?
                │   → picu sub-alur pembedahan Phase 1 (lihat default.md §Phase 1 langkah 2.5)
                │   → bedah per shot menjadi tabel shot-by-shot → kalibrasi user → agregasi menjadi ringkasan teknik
                │   → ringkasan teknik ditulis ke Project State, peran berikutnya langsung mengonsumsinya
                │   → unduhan gagal: beri peringatan + tanya alternatif, jangan menurunkan kualitas diam-diam, jangan menebak
                │
                ├─ User menyebut kasus/gaya tertentu?
                │   → muat references/cases/INDEX.md
                │   → cocokkan kasus → muat references/cases/<id>.md
                │
                ├─ Deteksi tipe scene (pencocokan kata kunci):
                │   studio-ad:      "iklan/studio/TVC/film brand"
                │   logo-animation: "LOGO/opening/brand reveal/animasi"
                │   product-demo:   "produk/demo/pengenalan fitur/unboxing"
                │   sci-fi:         "sci-fi/Cyberpunk/futuristik/cyber"
                │   custom:         tidak ada yang cocok → pakai alur umum
                │   tipe scene baru → references/scenes/_TEMPLATE.md
                │
                └─ Deteksi kompleksitas:
                    1-2 scene / tanpa karakter / user minta cepat → pipeline fast-track
                    banyak scene / ada karakter / perlu perencanaan mendalam → pipeline default
```

## Aktivasi Pipeline

### Default Pipeline (8 tahap + 1 cadangan, kreasi lengkap)
1. **Komunikasi kebutuhan** (Director) → konfirmasi rasio/kegunaan/scene/batasan
2. **Penataan konten** (Writer + Director) → cerita, scene, struktur naratif
3. **Pengembangan visual** (Art Director + Director) → tone warna, gaya, pembangunan scene, penetapan karakter. Termasuk aturan anti-subjektivitas: label emosi dipetakan ke field visual_cause (lihat `references/roles/art-director.md`)
3.5 **Penetapan gaya** (kondisional) → sebelum generate gambar, pilih model dulu (`references/image-gen-routing.md`) → image_gen menghasilkan moodboard scene + gambar konsep karakter → user melihat gambar dan mengonfirmasi → arah gaya dikunci. Lewati bila tidak tersedia
4. **Naskah** (Writer → DP → review Director) → dialog, bahasa kamera, aksi, durasi
5. **Arah suara** (Sound Designer) → gaya musik, efek suara, tone narasi
6. **Storyboard** (Storyboard Assembly) → storyboard grid 6/9 panel + tanya user secara eksplisit apakah image_gen dipanggil untuk menghasilkan gambar storyboard + pengambilan gambar referensi nyata opsional (`references/free-image-sources.md`); hasil generate didaftarkan ke `file_registry` tingkat atas
7. **Perakitan+penyetelan** (Director) → `prompt_assembler.py` menghasilkan Creative Pack → gerbang konfirmasi HTML storyboard (empat opsi + default, satu-satunya gerbang konfirmasi akhir). Gambar referensi dirujuk di seluruh rantai lewat `file_registry` tingkat atas (tanpa diceritakan ulang), konfirmasi berarti terkunci
7.5 **Kompilasi model** (Model Compiler) → pilih model dan wadah penyerahan dulu (Phase 7 sub-langkah 6.5, `references/compilers/INDEX.md`); dikompilasi lewat 「IR semantik umum → dialek model → wadah penyerahan」, divalidasi dry-run dengan `validate_compilation.py`, diekspor dengan `export_html.py --compilation` + `export_handoff.py` menjadi konsol interaktif dan paket serah-terima sekali salin. Sudah diadaptasi untuk Seedance 2.0/2.5 · MAGI-2 · Kling · Alibaba Wan · MiniMax · Google Flow/Veo · WorkBuddy Agent umum
8 **Panduan alat hilir** (cadangan) → pemilihan alat dan estimasi biaya (tidak dieksekusi, saat dibangun ikuti prinsip 「papan petunjuk bandara」)

**Setiap tahap**: output peran → review Director. Lolos → tahap berikutnya. Revisi ≤2 putaran. Ditolak → mulai ulang tahap itu.
**File peran**: muat `references/roles/<name>.md` sesuai kebutuhan, jangan dimuat semua sekaligus.

### Fast-Track Pipeline (versi ringkas)
Gabungkan tahap 2+3+4 → satu draf langsung jadi, lewati review Director berputaran. Hanya untuk kebutuhan sederhana.

## Referensi Kasus

> Pencocokan kasus → muat `references/cases/INDEX.md`. Kasus baru → `references/cases/_TEMPLATE.md`. Indeks dihasilkan otomatis oleh `scripts/build_index.py`, dilarang mengedit INDEX.md manual.

## Format Ekspor

`scripts/export_html.py` → HTML naskah sastra / tampilan storyboard / konsol penyerahan kompilasi (`--literary` / `--storyboard` / `--compilation`)
`scripts/export_handoff.py` → paket serah-terima sekali salin (surat tugas WorkBuddy / kartu operasi Flow / paket proyek API)
`scripts/export_xlsx.py` → Excel tabel teknis storyboard (nomor shot/ukuran shot/pergerakan/pencahayaan/VFX)
User berkata "ekspor naskah/tabel storyboard" → picu skrip terkait secara otomatis.

## Penyambungan Hilir

> Setelah menghasilkan Creative Package, sambungkan ke alat hilir menurut `references/downstream-integration.md` (HyperFrames / ComfyUI / Kling / Volcengine / dll.).

## Otomatisasi INDEX.md

> Lihat `CONSTITUTION.md` §Tata Kelola Metadata. `build_index.py --check` memvalidasi, `--write` menghasilkan ulang. Dilarang mengedit manual.

## Verifikasi Output

> Lihat `references/meta/verification-checklist.md`.
