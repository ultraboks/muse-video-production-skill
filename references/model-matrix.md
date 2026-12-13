# Matriks Model Eksternal dan Estimasi Biaya

Kemampuan dan harga model video berubah cepat. Dokumen ini adalah
snapshot bertanggal, bukan kebenaran abadi: setiap baris menyebut kapan
terakhir diverifikasi dan dari sumber apa. Angka biaya adalah kisaran
per klip untuk perencanaan; harga yang benar-benar ditagih adalah harga
di rute yang dipakai (aplikasi kredit vs API bisa beda jauh untuk model
yang sama).

**Aturan kesegaran:** informasi model yang lebih tua dari 90 hari
ditandai **"perlu verifikasi ulang"** saat dipakai, dan tidak boleh
dijadikan dasar persetujuan biaya sebelum dicek ke halaman harga resmi
rute yang akan dipakai. Snapshot ini diverifikasi **2026-12-13**, jadi
mulai **2027-03-14** seluruh baris di bawah perlu verifikasi ulang.

## Matriks (diverifikasi 2026-12-13)

| Model / rute | Durasi klip | Rasio | Referensi gambar / first-last frame | Audio & lip-sync | Ketersediaan wilayah | Kisaran biaya per klip |
| --- | --- | --- | --- | --- | --- | --- |
| Muse Video (bawaan Muse) | ±10 detik per segmen, disambung multi-segmen | 9:16, 16:9, 1:1 | Referensi gambar didukung; face-lock tidak dijanjikan | Audio bawaan; lip-sync tidak dijanjikan | **Terbatas wilayah** — sebagian akun/negara ditolak generate; selalu cek sebelum menjanjikan | Termasuk langganan Muse; tidak ada tarif per klip terpisah |
| Google Flow / Veo 3.1 Lite | 4, 6, atau 8 detik (harga kredit sama, ambil 8) | 16:9, 9:16 | Ingredients/referensi; first-last frame didukung | Audio native termasuk dialog | Flow tersedia luas; tier Fast/Quality keluar dari Flow 2026-12-05, tersisa Lite | Flow: 10 kredit/klip (≈$0,20 di AI Pro; 50 kredit gratis/hari). Cloud API: $0,05/detik 720p dengan audio (≈$0,40 per 8 detik) |
| Google Cloud Veo 3.1 Fast / Standard | 4, 6, atau 8 detik (referensi gambar: 8 detik) | 16:9, 9:16 | Referensi gambar, first-last frame | Audio native termasuk dialog | API Google Cloud (Vertex/Agent Platform); Gemini API Veo ditutup 2026-10-22 | Fast $0,10/detik 720p (≈$0,80/8 dtk); Standard $0,40/detik (≈$3,20/8 dtk), 4K lebih mahal |
| Kling (Kuaishou) | 5 atau 10 detik (2.5/2.6); 4/8/12 detik (3.0) | 16:9, 9:16, 1:1 | Image-to-video, first-last frame (elements/karakter di tier atas) | Audio native mulai 2.6; lip-sync tersedia sebagai fitur terpisah | Global via aplikasi/API; kredit aplikasi dan unit API terpisah | API: $0,042/detik (2.6/2.5 Turbo 720p tanpa audio) s.d. ±$0,16–0,55/detik (4.0, 720p–4K). Aplikasi: paket kredit bulanan |
| Seedance (ByteDance, via BytePlus ModelArk) | 2–12 detik | 16:9, 9:16, 1:1, dll | Image-to-video; first-last frame di 1.0 Pro | 1.x senyap; 1.5 Pro ke atas audio native | API internasional BytePlus (endpoint Singapura); katalog Volcengine Tiongkok terpisah | Per token video: 1.0 Pro Fast ±$0,10 per 5 dtk 720p; 1.0 Pro ±$0,26; 2.5 ±$1,16 per 5 dtk 720p |
| Wan (Alibaba) | 2.2: tetap 5 detik; seri lebih baru sampai 10–30 detik | Mengikuti resolusi (480P–1080P) | Image-to-video; animate/character-replacement di varian khusus | 2.2 senyap; 2.5+ audio native / audio_url | API DashScope/Model Studio (Singapura = scope internasional); bobot 2.2 open-source Apache 2.0 bisa self-host | API internasional: 2.2 $0,02/detik 480P, $0,10/detik 1080P; 2.5–2.7 ±$0,05–0,15/detik |
| Hailuo (MiniMax) | 6 atau 10 detik (1080P hanya 6 detik) | 16:9, 9:16, 1:1 | Image-to-video; first-last frame di Hailuo-02 | 02/2.3 senyap; seri H3 audio native | Global via aplikasi/API; 02/2.3 kini berstatus legacy | Pay-as-you-go: $0,10 (512P 6 dtk) s.d. $0,56 (768P 10 dtk); 1080P 6 dtk $0,49 |
| Render lokal (modul local-production) | Bebas (scene table) | Bebas, master vertikal 1080×1920 | Karakter terkunci dari template user | VO/sintesis sendiri; lip-sync ilustratif | Di mana saja, tanpa akun model | $0 biaya generate; biaya hanya waktu render |

Sumber snapshot 2026-12-13 (halaman harga resmi yang dilaporkan dan
dicek ulang dari ringkasan bertanggal): Google Flow Help dan Google
Cloud Agent Platform pricing (dicek 2026-11-18 s.d. 2026-12-12), Kling
API pricing docs (dicek 2026-12-11), BytePlus ModelArk pricing (dicek
2026-11-09 s.d. 2026-12-04), Alibaba Cloud Model Studio pricing scope
internasional (dicek 2026-08-16 s.d. 2026-11-04), MiniMax pay-as-you-go
pricing (dicek 2026-09-19 s.d. 2026-11-24). Ketersediaan wilayah Muse
Video dari pengalaman akun yang ditolak generate karena negara/wilayah
(2026-12-12/13); jangan menggeneralisasi ke semua akun.

## Estimasi biaya di brief dan gate

Setiap rekomendasi model eksternal disertai tanggal verifikasi barisnya
dan estimasi yang bisa disetujui atau ditolak user **sebelum** eksekusi
berbayar (gate G4 di mode gated; titik persetujuan sebelum produksi di
fast-track):

```text
estimasi = jumlah klip × biaya per klip (rute & tier yang dipilih)
           × 1,3   (anggaran retake +30%)
```

- Jumlah klip = durasi target ÷ durasi klip model, dibulatkan ke atas.
- Pakai biaya rute yang benar-benar akan ditagih, bukan rute termurah
  di matriks.
- Bila baris model sudah lebih tua dari 90 hari, verifikasi ulang dulu
  ke halaman harga resmi, perbarui baris dan tanggalnya di dokumen ini,
  baru ajukan estimasi.
- Estimasi yang disetujui adalah plafon: bila retake melewati anggaran,
  berhenti dan minta persetujuan baru, jangan diam-diam lanjut.

Contoh: episode 60 detik vertikal di Veo 3.1 Lite via Flow = 8 klip ×
10 kredit × 1,3 ≈ 104 kredit (≈$2,08 nilai kredit AI Pro, atau tertutup
kredit gratis harian dalam ±3 hari). Contoh yang sama di Kling 2.6 API
720p tanpa audio = 6 klip 10 detik × $0,42 × 1,3 ≈ $3,28. Di render
lokal = $0.

## Memilih model

- Butuh dialog/lip-sync native: Veo 3.1, Kling 2.6+, Seedance 1.5 Pro+,
  Wan 2.5+.
- Butuh first-last frame untuk kontinuitas keyframe: Veo, Kling,
  Seedance 1.0 Pro, Hailuo-02.
- Anggaran paling ketat: Wan 2.2 480P, Seedance 1.0 Pro Fast, Hailuo
  512P, atau render lokal.
- Teks/angka/tautan harus akurat persis: render lokal (motion graphics),
  bukan model generatif.
- Model bawaan Muse tidak tersedia di wilayah akun: jangan memaksa;
  tawarkan handoff model eksternal atau cabang lokal.
