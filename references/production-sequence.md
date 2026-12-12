# Urutan Produksi Film Animasi (Edisi Gabungan)

Urutan ini adalah sumber kebenaran untuk proyek film animasi. Tiga modul
tidak berjalan sebagai tiga pipeline terpisah; masing-masing memegang tahap
yang memang menjadi keahliannya, dan hasil satu tahap menjadi input tahap
berikutnya.

## Prinsip penyempurnaan

- **Satu sumber kebenaran per keputusan.** Konsep/naskah dikunci sekali,
  karakter dikunci sekali, prompt final dicatat sekali. Modul berikutnya
  memakai hasil kunci itu, bukan membuat versi saingan.
- **Gate sebelum lanjut.** Tahap berikutnya hanya mulai bila output tahap
  ini lolos ceknya. Kegagalan kembali ke tahap pemiliknya, bukan ditambal
  di tahap akhir.
- **Jalur ringan tetap berurutan.** Fast-track memadatkan tahap, bukan
  melompatinya: brief → beat → kunci visual → prompt → generate → verifikasi
  → assembly tetap dalam urutan yang sama.

## Tahap 0–10

| Tahap | Pemilik | Input | Output terkunci | Gate |
| --- | --- | --- | --- | --- |
| 0. Intake | Router | Permintaan user | Durasi, rasio, bahasa, platform, gaya, output akhir | Tiga kunci animasi (durasi/bahasa/rasio) jelas |
| 1. Konsep & naskah | Pra-produksi | Brief tahap 0 | Logline, struktur, naskah/beat, arah suara | Cerita bisa diceritakan ulang dalam 2 kalimat |
| 2. Storyboard & art direction | Pra-produksi | Naskah | Shot list, palet, lighting, referensi gaya | Setiap beat punya shot dan durasi |
| 3. Character sheet & story bible | Animasi | Naskah + storyboard | Deskripsi karakter verbatim, sheet, continuity rules | Karakter konsisten di semua sudut/ekspresi |
| 4. Keyframe | Animasi | Story bible + shot list | K1..K(N+1), semua satu rasio | Frame akhir adegan N = frame awal adegan N+1 |
| 5. Prompt final | Animasi + Prompt video | Keyframe + beat | Mega prompt per klip dalam format enam bagian | Aksi fisik masuk akal, referensi terurut |
| 6. Eksekusi klip | Prompt video | Prompt final | Klip per segmen, atau paket handoff model eksternal | Model/target jelas; biaya disetujui bila berbayar |
| 7. Verifikasi & retake | Prompt video | Klip | Frame cek, daftar lolos/retake | Karakter, rasio, aksi, kontinuitas lolos |
| 8. VO & audio | Animasi | Naskah VO + klip lolos | VO, musik, SFX, timing | VO tidak menabrak dialog; audio ditandai untuk cek user |
| 9. Assembly | Animasi + Prompt video | Klip lolos + audio | MP4 final + subtitle | Resolusi/fps/durasi/stream audio terverifikasi ffprobe |
| 10. Delivery & pelajaran | Router | MP4 final | File, caption, catatan QC, case card | Kekurangan dinyatakan, bukan disembunyikan |

## Pemetaan gate kualitas

Lima gate di `quality-gates.md` memetakan ke tahap di atas: G1 Intake
(tahap 0), G2 Aset & karakter (tahap 2–3, termasuk Asset Gate), G3 Scene
table (tahap 2–4), G4 Produksi (tahap 5–6), G5 QC final (tahap 7–10,
QC tiga lapis). Fast-track memadatkan presentasi gate, bukan
pemeriksaannya.

## Cabang yang sering salah urutan

- **Compiler model eksternal ada di tahap 6, bukan sesudah generate.**
  Bila targetnya Seedance/Kling/Wan/Hailuo/Google Flow/agent lain, prompt
  tahap 5 dikompilasi menjadi paket handoff tahap 6. Eksekusi berbayar
  tetap menunggu persetujuan user.
- **Dialog lip-sync diputuskan di tahap 1–5, bukan tahap 8.** Bila karakter
  harus berbicara di dalam klip, dialog masuk prompt tahap 5. VO narator
  yang menimpa gambar direkam/dimix di tahap 8.
- **Storyboard mendahului character sheet final.** Art direction menentukan
  dunia visualnya dulu; character sheet mengunci karakter di dalam dunia
  itu. Untuk serial dengan karakter yang sudah terkunci dari episode
  sebelumnya, tahap 3 cukup memakai sheet lama dan memverifikasinya.
- **Retake kembali ke pemilik masalah.** Karakter meleset → tahap 3/4.
  Aksi/kamera meleset → tahap 5. Klip bagus tapi sambungan kasar → tahap 9.

## Pemetaan fast-track

Untuk episode harian, tahap 1–2 dipadatkan menjadi brief + beat sheet,
tahap 3–4 memakai kunci karakter/keyframe yang sudah ada, lalu tahap 5–10
berjalan seperti biasa dalam bentuk ringkas. Lihat `fast-track.md`.
