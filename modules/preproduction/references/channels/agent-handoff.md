# Media Pengiriman: Paket Serah Terima Agent Umum (`agent_handoff`)

> **Posisi**: Untuk **Agent desktop/eksekusi umum** yang mampu membaca dan menulis file lokal serta menghasilkan video (misalnya **WorkBuddy**, OpenClaw, Claude Code, dan sejenisnya).
> **Konsep inti**: Mengubah spesifikasi brief tugas per adegan, yang telah diasah lewat banyak pengujian nyata pada proyek sesungguhnya (berasal dari pengalaman praktik `guangdong-slipper`), menjadi **paket serah terima terstandar yang dapat disalin dalam sekali klik**, lengkap dengan path absolut aset di komputer lokal, direktori penyimpanan, kontrak penamaan, prioritas kanal, dan persyaratan tanda terima penyelesaian.

---

## 1. Mengapa Agent umum memerlukan spesifikasi serah terima tersendiri?

Pengujian nyata (beberapa putaran iterasi pembuatan video dengan WorkBuddy) menemukan 4 karakteristik inti yang sangat berbeda dari API langsung:
1. **Membaca hard disk lokal secara langsung**: tidak perlu mengunggah lebih dulu ke OSS/Files API cloud; memberikan **path absolut lokal yang lengkap** adalah cara paling stabil;
2. **Perutean kotak hitam multikanal**: Agent umum biasanya terhubung secara internal ke kanal frame pertama dan kanal multireferensi sekaligus — setiap shot harus menandai secara eksplisit maksud prioritasnya (`kesetiaan frame pertama` vs `pemulihan karakter/produk`), agar Agent memilih kanal yang tepat;
3. **Umumnya tanpa parameter bobot numerik**: gunakan **daftar gambar referensi terurut (① terkuat → ② berikutnya → ③ pendukung)** sebagai pengganti `weight: 0.9`;
4. **Batas konteks sekali jalan dan konkurensi**: menempelkan 15–20 shot sekaligus ke Agent eksekusi mudah menyebabkan shot terlewat atau terpotong — secara default **dibagi per adegan (Scene)** (setiap paket disarankan 3–5 shot), sekaligus mendukung satu paket untuk seluruh film.

---

## 2. Struktur standar paket serah terima (dapat langsung disalin dan ditempel dalam sekali klik)

Dihasilkan secara deterministik oleh `scripts/export_handoff.py --format agent`, dan disediakan tombol "📋 Salin brief tugas satu adegan penuh" di konsol HTML:

```markdown
# Paket Tugas <Nama Agent Eksekusi> · S<nomor adegan> (<judul adegan>)

> Cara pakai: beralih ke mode "Hasilkan Video" → langsung tempel seluruh blok di bawah ini.
> Direktori keluaran: `D:\<project_root>\renders\s<scene>\`

---

Mohon hasilkan <N> video shot berikut (hasilkan satu per satu secara terpisah, jangan digabungkan menjadi satu):

**Persyaratan umum (berlaku untuk semua shot)**:
- Rasio <aspect_ratio> ｜ Resolusi <resolution> ｜ Keluaran MP4 (H.264) ｜ Tanpa watermark, jangan ada teks apa pun pada gambar
- Persyaratan audio: <keluaran senyap, audio dibuat terpisah pada tahap pascaproduksi / hasilkan audio sinkron bawaan>
- Jangan mengedit, jangan melakukan color grading, jangan menambahkan transisi atau trek audio atas inisiatif sendiri: pertahankan keluaran aslinya
- Setiap shot telah ditandai prioritasnya: "kesetiaan frame pertama" → utamakan kanal penguncian frame pertama; "pemulihan subjek/produk" → utamakan kanal multireferensi
- Gambar referensi dimasukkan menurut urutan prioritas: gambar ke-1 berpengaruh paling kuat (jika bobot didukung, gunakan nilai saran dalam tanda kurung; jika tidak didukung, nyatakan prioritas melalui urutan)
- Mohon beri nama file keluaran secara ketat sebagai `shot_p1.mp4`, `shot_p2.mp4`... dan letakkan di direktori:
  `D:\<project_root>\renders\s<scene>\`
  (jika nama file tidak dapat disesuaikan, mohon kumpulkan semuanya di direktori tersebut dan beri tahu pemetaan nama file sebenarnya dalam balasan)

---

## Shot 1 → `shot_p1.mp4` (durasi 5 detik)｜Prioritas: **kesetiaan frame pertama**

- **Gambar frame pertama**: `D:\<project_root>\frames\storyboard_p1.png`
- **Gambar referensi (diurutkan menurut prioritas)**:
  1. `D:\<project_root>\frames\storyboard_p1.png` (jangkar komposisi frame pertama)
  2. `D:\<project_root>\reference\ref_product.jpg` (acuan tampilan produk, bobot yang disarankan 0.9)
  3. `D:\<project_root>\frames\mood_sc1.png` (acuan suasana cahaya dan bayangan, bobot yang disarankan 0.6)

**Prompt video (prioritas gerakan / visual lengkap)**:
```
<compiled_prompt>
```

---

**Setelah selesai mohon balas**: nama file sebenarnya, path penyimpanan, dan status pembuatan (berhasil/gagal/saran percobaan ulang) untuk semua shot.
```

---

## 3. Disiplin path dan pagar pengaman

- **Resolusi otomatis path absolut lokal**: `export_handoff.py` dan `export_html.py` mengubah path relatif menjadi path absolut Windows lokal yang benar-benar ada, berdasarkan `model_compilation.project_root` (atau akar repo/proyek yang terdeteksi otomatis); jika file target tidak ada di disk, tandai secara eksplisit dengan `⚠️ File tidak ditemukan`, jangan pernah mengeluarkan path rusak secara diam-diam.
- **Dilarang keras mengeluarkan teks subtitle ke dalam Prompt video**: subtitle seluruhnya melalui pembakaran pada tahap pascaproduksi lewat `model_compilation.subtitles[]`; dalam persyaratan umum brief tugas wajib ditulis "jangan ada teks apa pun pada gambar".
- **Dapat dikombinasikan dengan dialek model tertentu**: jika WorkBuddy secara jelas menjalankan Seedance 2.5 / Kling / Hailuo di lapisan bawahnya, muat `references/compilers/<model>.md` yang bersangkutan untuk menghasilkan Prompt dialek, lalu bungkus dengan media ini menjadi brief tugas yang dapat ditempel; jika model lapisan bawah tidak dipedulikan, langsung padukan dengan `references/compilers/generic-agent.md`.
