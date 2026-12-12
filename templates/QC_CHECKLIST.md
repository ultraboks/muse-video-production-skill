# QC Checklist

QC dilaporkan dalam tiga cek terpisah. Lolos satu lapis tidak menutupi
gagal lapis lain. Lihat `references/quality-gates.md`.

## Sebelum produksi (Asset Gate)

- [ ] Durasi, bahasa, rasio terkunci
- [ ] `ASSET_CHECKLIST.md` lengkap; tidak ada aset wajib yang belum ada
- [ ] Aset baru sudah diverifikasi still-nya
- [ ] Karakter dan palet terkunci, deskripsi verbatim siap pakai
- [ ] Semua referensi satu rasio dengan output
- [ ] Scene table lengkap: visual, kamera angle · lens · light, audio
- [ ] Aksi fisik di prompt/spesifikasi render masuk akal

## Cek teknis

- [ ] ffprobe: durasi, resolusi, fps, stream audio benar
- [ ] Format dan ukuran file sesuai platform tujuan
- [ ] Subtitle terpasang dan sinkron
- [ ] File segmen asli tetap disimpan

## Cek visual (per klip/adegan)

- [ ] Frame sudah diambil dan dilihat
- [ ] Karakter/kostum konsisten dengan sheet terkunci
- [ ] Aksi utama terbaca, kamera sesuai scene table
- [ ] Isaac Check: identitas terkunci, kamera spesifik, akting bermaksud
- [ ] Send Check: bahan, cahaya, dan kamera tidak datar
- [ ] Tidak ada teks acak/artefak mengganggu
- [ ] Frame akhir bersih untuk sambungan berikutnya

## Cek tontonan

- [ ] Hook terbaca di detik-detik awal
- [ ] Ritme terjaga, tidak ada bagian membosankan yang tidak disengaja
- [ ] Payoff/cliffhanger sampai ke penonton
- [ ] Subtitle terbaca di layar ponsel tanpa menutupi aksi penting
- [ ] Musik sesuai tema dan tidak menenggelamkan VO/dialog

## HIDUP Check (overlay hidup)

- [ ] Mute test: tidak ada rentang 3 detik mati di luar still-lock sengaja
- [ ] Eyes test: bed kontinu per lokasi, kontak terdengar, hening horor nyata
- [ ] Kedip/napas terlihat wajar, antar-tokoh tidak sinkron
- [ ] Reaksi mendarat 0,25–0,4 detik sesudah stimulus
- [ ] Keadaan prop tidak reset antar-scene

## Sebelum delivery

- [ ] Paket delivery lengkap: video, cover, judul, caption, hashtag
- [ ] Audio/aksen/lip-sync ditandai untuk verifikasi user bila belum terdengar
- [ ] Kekurangan hasil dinyatakan apa adanya
- [ ] Persetujuan gate: APPROVE / REVISE / REGENERATE
