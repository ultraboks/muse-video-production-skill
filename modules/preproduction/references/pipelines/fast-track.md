# Pipeline Cepat — Fast-Track Pipeline (3 tahap)

> **Posisi**: Varian percepatan dari pipeline standar. Menggabungkan tahap untuk mengurangi jumlah putaran dan peninjauan. Tetap mematuhi konstitusi — Director tidak dilewati, hasil ditulis ke Project State JSON.
> **Kondisi penggunaan**: 1-2 scene / tanpa penetapan karakter / pengguna minta cepat / brief lengkap sudah diberikan.
> **Ambang keputusan**: memenuhi ≥2 kondisi penggunaan → pipeline cepat aktif otomatis.

---

## Deteksi kondisi penggunaan (untuk routing Agent)

```python
# Agent mengevaluasi kondisi berikut saat routing, memenuhi ≥2 → fast-track
conditions = [
    scene_count <= 2,                # jumlah scene ≤ 2
    not has_characters,              # tidak perlu penetapan karakter
    user_wants_fast,                 # pengguna bilang "cepat / yang simpel saja / terserah"
    user_provided_full_brief,        # pengguna sudah memberi brief lengkap di permintaan
]
```

---

## Strategi penggabungan tahap

```
Standar 8 tahap:  1 → 2 → 3 → 4 → 5 → 6 → 7 → 7.5

Cepat 3 tahap:    1 → [2+3+4 digabung] → [5+6+7 digabung]

Logika penggabungan:
  Tahap A (satu set hasil + satu kali peninjauan) = Phase 2+3+4 digabung (Writer + Art Director + DP paralel)
  Tahap B (satu set hasil + satu kali peninjauan) = Phase 5+6+7 digabung (Sound + Storyboard + Assembly)
```

---

## Tahap A: "Sekali jadi" konten + visual + skrip

| Dimensi | Isi |
|------|------|
| **Peran aktif** | Writer + Art Director + DP (hasil paralel) → Director (peninjauan sekali) |
| **Kondisi pemicu** | Setelah pengguna mengonfirmasi arah di Phase 1 |
| **Input** | director_notes.vision, project.* (dari Phase 1) |
| **Hasil** | script.logline, script.synopsis, script.scenes[] (termasuk dialog + aksi), visual_dev.* (palet warna + gaya + penataan scene), cinematography.shot_list[] (shot untuk tiap scene) |
| **Peninjauan Director** | ✅ Ditinjau sekali (peninjauan setelah digabung) |
| **Aturan loop** | 1 putaran revisi (bukan 2 putaran) |

### Urutan operasi

1. **Director membagikan vision brief ke 3 peran lebih dulu** (sekali bagikan, tidak menunggu hasil)
2. Writer memuat `references/roles/writer.md` → menghasilkan logline + synopsis + scene + dialog
3. Art Director memuat `references/roles/art-director.md` → menghasilkan skema palet warna + arah gaya
4. DP memuat `references/roles/dp.md` → menghasilkan rancangan shot + arah pencahayaan
5. **Catatan**: 3 peran berjalan paralel — masing-masing hanya membaca `director_notes.vision`, tidak saling menunggu
6. Director mengumpulkan 3 hasil → meninjau sekali (menurut standar peninjauan director.md)
   - **Approve** → masuk Tahap B
   - **Revise (1 putaran)** → tandai masalah, peran merevisi lalu menyerahkan lagi → Director harus approve
   - **Reject** → kembali ke Phase 1, tulis ulang vision

### Aturan paralel

| Aturan | Penjelasan |
|------|------|
| **Input bersama** | Ketiga peran hanya membaca `director_notes.vision` + `project.*`. Tidak membaca hasil satu sama lain |
| **Penanganan konflik** | Jika Writer bilang "close-up intim" sedangkan DP bilang "wide shot sudut lebar" → Director memutuskan saat peninjauan, pilih salah satu, tidak dikembalikan |
| **Kemandirian** | Mengikuti prinsip konstitusi 2: file peran tidak saling merujuk, hasil tidak saling menunggu |
| **Pemanggilan tool** | Art Director boleh memanggil `image_gen` di tahap ini untuk membuat moodboard (jika kondisi pemicunya mengizinkan) |

---

## Tahap B: Suara + storyboard + perakitan

| Dimensi | Isi |
|------|------|
| **Peran aktif** | Sound Designer + VFX → perakitan Storyboard → Director (peninjauan sekali) |
| **Kondisi pemicu** | Peninjauan Director di Tahap A lolos |
| **Input** | Project State lengkap (termasuk script.* + visual_dev.* + cinematography.*) |
| **Hasil** | sound.* + storyboard.panels[] + creative_pack (lengkap) |
| **Peninjauan Director** | ✅ Peninjauan akhir (peninjauan setelah digabung) |
| **Aturan loop** | 1 putaran revisi |

### Urutan operasi

1. Sound Designer membaca script.scenes[] → menghasilkan arah sound.*
2. VFX memuat `references/roles/vfx.md` → menandai efek khusus ke storyboard panels
3. Merakit storyboard: buat 1-2 panel kunci per scene (pipeline standar 1-3, pipeline cepat separuhnya)
4. Director meninjau akhir: apakah seluruh hasil konsisten?
   - **Approve** → rakit Creative Pack
   - **Revise (1 putaran)** → tandai lalu revisi dan serahkan lagi

---

## Perbedaan dengan pipeline standar (ringkasan cepat)

| Dimensi | Pipeline standar | Pipeline cepat |
|------|---------|---------|
| Jumlah tahap | 8 | 3 |
| Relasi Phase 2-4 | Berurutan, masing-masing ditinjau sekali | Digabung, hasil paralel, ditinjau sekali |
| Batas putaran revisi | 2 putaran | 1 putaran |
| Jumlah panel storyboard/scene | 1-3 | 1-2 |
| Pemanggilan image_gen | Opsional (Phase 3 + Phase 6) | Hanya sekali di Tahap A |
| File ekspor | Format ganda HTML + Excel | Default hanya JSON, ekspor saat pengguna meminta |
| Skenario penggunaan | Proyek kompleks | Kebutuhan sederhana |
| Keterlibatan Director | Meninjau tiap tahap | 3 kali peninjauan (Phase 1 + Tahap A + Tahap B) |

---

## Aturan penurunan tingkat

Jika selama pipeline cepat berjalan muncul keadaan berikut → **otomatis turun ke pipeline standar**:

- Director saat meninjau Tahap A menemukan lebih dari 3 hal yang perlu direvisi → "Kompleksitas kreatif melampaui kemampuan pipeline cepat, turun ke pipeline standar, kembali ke Phase 2"
- Pengguna setelah peninjauan Tahap A bilang "ubah lagi" lebih dari 1 kali → turun tingkat
- Pengguna di tengah jalan menambah kebutuhan (mis. "tambah satu karakter", "tambah satu scene lagi") → turun tingkat

Saat turun tingkat: bagian yang sudah selesai dipertahankan di Project State JSON (ditandai `_meta.pipeline: "fast-track→default"`), lanjut dari tahap yang bersesuaian di pipeline standar.
