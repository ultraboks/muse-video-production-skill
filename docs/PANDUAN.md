# Panduan Penggunaan — Muse Video Production Skill

Satu skill untuk produksi video dari ide sampai file final: pra-produksi,
film animasi, prompt model AI, dan render lokal (stickman, motion
graphics, overlay hidup), dengan gate persetujuan dan QC tiga lapis.

## 1. Instalasi

```bash
git clone https://github.com/ultraboks/muse-video-production-skill.git
cp -R muse-video-production-skill ~/workspace/custom-skills/muse-video-production
python3 ~/workspace/custom-skills/muse-video-production/scripts/validate_skill.py \
  ~/workspace/custom-skills/muse-video-production
```

Validasi harus mencetak `validasi lolos`. Setelah itu minta seperti
biasa dalam bahasa natural; perintah pintas opsional juga dikenal:
`/stickman`, `/motion`, `/hidup`.

Untuk membuat struktur folder proyek baru:

```bash
python3 ~/workspace/custom-skills/muse-video-production/scripts/scaffold_project.py \
  ~/workspace/video-tests/proyek-baru
```

Scaffold membuat template brief, storyboard, scene table, asset
checklist, prompt, QC, case card, dan paket posting tanpa menimpa
file yang ada.

## 2. Memilih jalur

| Kebutuhan | Jalur | Contoh permintaan |
| --- | --- | --- |
| Ide film animasi dari nol | Pipeline lengkap tahap 0–10 | "Buat film animasi pendek 60 detik, 9:16, bahasa Indonesia." |
| Episode serial/revisi cepat | Fast-track | "Buatkan episode horor vertikal 80 detik, cliffhanger di akhir." |
| Prompt/generate model AI | Modul video-prompt | "Buatkan prompt adegan ini, lalu sambung jadi 30 detik." |
| Handoff model eksternal | Compiler pra-produksi | "Siapkan paket handoff storyboard ini untuk Google Flow." |
| Stick figure lokal | Modul local-production | "/stickman cerita pos ronda" |
| Explainer/promo lokal | Modul local-production | "/motion cara kerja fitur ini" |
| Video terasa hidup | Overlay hidup | "/hidup tambahkan ke episode ini" |

Router memilih jalur paling ringan yang tetap menjaga kualitas. Bila
model video AI tidak tersedia di akun/wilayahmu, cabang render lokal
tetap bisa menyelesaikan produksi tanpa kredit generate.

## 3. Gate dan kualitas

Produksi lengkap berjalan lewat lima gate: intake, aset & karakter,
scene table, produksi, QC final. Jawab **APPROVE**, **REVISE**, atau
**REGENERATE** di tiap gate. Fast-track memadatkan gate menjadi dua
titik persetujuan, tetapi Asset Gate dan QC final tidak dilewati.

Dua aturan yang paling sering menyelamatkan render:

- **Asset Gate** — semua aset wajib terdaftar, ada, dan terverifikasi
  still-nya sebelum render dimulai.
- **QC tiga lapis** — teknis (ffprobe), visual (frame dilihat), dan
  tontonan (ritme/kejelasan), dilaporkan terpisah.

Detail: [`../references/quality-gates.md`](../references/quality-gates.md).

## 4. Menyesuaikan ke setup sendiri

- **Karakter:** bila kamu punya template library karakter, skill memakai
  template yang sesuai tema dan mengunci identitasnya antar-episode.
  Bila belum ada, karakter terkunci dibuat pada produksi pertama.
- **Suara:** narasi bisa TTS atau rekaman suaramu sendiri. Skill tidak
  akan mengklaim video memakai suaramu bila sebenarnya TTS.
- **Musik dan SFX:** hanya CC0, berlisensi jelas, atau sintesis sendiri;
  sumbernya dicatat di proyek.
- **Brand:** visual brand harus aset resmi atau tipografi polos; logo
  tiruan tidak dibuat.
- **Biaya dan publikasi:** eksekusi model berbayar dan posting selalu
  menunggu persetujuanmu.

## 5. Troubleshooting

- **Skill tidak terpicu:** sebut formatnya secara eksplisit ("video
  stickman lokal", "motion graphics", "overlay hidup") atau pakai
  perintah pintas `/stickman`, `/motion`, `/hidup`.
- **Generate video ditolak wilayah:** itu pembatasan akun, bukan
  gangguan. Pakai cabang render lokal atau paket handoff model
  eksternal.
- **Render selesai tapi aset hilang:** itu kegagalan Asset Gate. Catat
  di asset checklist, buat dan verifikasi asetnya, perbaiki hanya shot
  yang terdampak, dan laporkan jujur di delivery.
- **Subtitle menutupi aksi:** pindah band caption atau kecilkan isi
  kartu; jangan mengecilkan subtitle di bawah ukuran terbaca.
- **Karakter berubah antar-scene:** kembali ke character sheet terkunci
  dan deskripsi verbatim; retake shot yang meleset, bukan menambal di
  assembly.

## 6. Lisensi dan kredit

MIT. Proyek ini terinspirasi oleh dan mengadaptasi empat proyek MIT;
penulis, commit asal, dan perubahan ada di
[`../THIRD_PARTY_NOTICES.md`](../THIRD_PARTY_NOTICES.md).
