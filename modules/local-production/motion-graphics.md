# Motion Graphics Lokal

Format explainer/promo berbasis tipografi kinetik, kartu, diagram, dan
presenter terkunci, dirakit lokal dengan kode. Diadaptasi dari skill
`/motion` di bungrahman/muse-video-skills (MIT), disesuaikan dengan gate
dan stack proyek ini: Remotion adalah opsi, jalur PIL/Canvas + ffmpeg
adalah default (lihat `render-patterns.md`).

## Kapan format ini menang

- Materinya konsep, produk, proses, atau data yang lebih jelas sebagai
  teks besar + diagram daripada adegan karakter.
- Teks harus akurat persis: nama, tautan, angka, kode, langkah.
- Butuh hasil rapi dan profesional tanpa generate klip AI.

## Intake berkode (opsional)

```text
1) PANGGUNG — 1A Kertas grid + browser bar 1B Polos studio
              1C Background visual topik per scene
2) DURASI — 2A Ikuti suara 2B ±60 detik 2C ±30 detik 2D Custom
3) PALET — 3A Palet brand proyek 3B Custom
4) PRESENTER — 4A Karakter terkunci user 4B Tanpa presenter
5) VISUAL TEKNIS — 5A Campuran per scene 5B Mock UI 5C Diagram
                   5D Screenshot produk asli
6) ENGAGEMENT — 6A Pertanyaan komentar 6B Kata kunci + nomor
                6C Save & share 6D Follow
```

Yang tidak disebut memakai default; jawaban bahasa natural tetap
diterima. Pilihan yang sudah disetujui tidak diubah diam-diam di tengah
produksi.

## Struktur naskah

Hook berupa pertanyaan → sanggahan singkat → daftar teaser bernomor →
satu fitur/poin per scene → CTA penutup. Engagement ditanam dua kali:
sekali di awal, sekali besar di akhir. Satu scene sekitar 20–25 kata
narasi (7–10 detik); jumlah scene mengikuti durasi target. Bahasa
sederhana dan satu analogi sehari-hari per poin untuk explainer awam.

## Panggung dan aset

- **Kertas grid + browser bar:** panggung terang bergrid samar dengan
  bilah browser di atas; cocok untuk topik digital/produk.
- **Polos studio:** latar bersih satu warna lembut; cocok untuk promo
  dan pengumuman.
- **Background visual topik per scene:** setiap scene memakai gambar
  latar full-stage yang sesuai topik scene itu, berbeda antar-scene,
  dengan zoom Ken Burns pelan (1,0 → ±1,07) dan veil gelap lembut di
  atas/bawah bila gambar ramai agar teks tetap terbaca. Scene bertopik
  konkret tidak boleh tampil sebagai kartu tipografi di panggung kosong.
- Vektor digambar orisinal dalam palet terpilih: outline tinta tebal,
  sambungan membulat, fill datar. Validasi SVG sebagai XML sebelum
  dipakai. Aset eksternal gratis hanya bila user meminta, dan sumbernya
  dicatat di kredit proyek.
- **Akurasi brand:** bila naskah menyebut brand/produk tertentu, visual
  brand harus aset resmi dari sumber resmi atau dari user. Jangan
  menggambar logo tiruan. Bila aset resmi tidak bisa didapat, tampilkan
  nama brand sebagai tipografi polos dan tandai di gate.
- **Akurasi teknis:** scene teknis memakai diagram/skema/grafik akurat
  atau screenshot antarmuka aslinya, bukan kartun generik dekoratif.
  Vektor generik hanya untuk konsep abstrak.

## Presenter terkunci

- Presenter memakai karakter terkunci user (template library bila ada),
  identitas sama di semua scene; jangan digambar ulang per scene.
- Bila ada loop animasi presenter yang sudah terkunci, pakai ulang apa
  adanya. Loop baru hanya dibuat bila belum ada atau varian berubah.
  Gerakan bibir loop bersifat ilustratif; jangan mengklaim lip-sync
  persis mengikuti kata narasi.
- Presenter diam dengan bobbing hanya fallback, dan dinyatakan jujur
  di gate bila itu yang dipakai.
- **Motion offset:** gerak latar per scene dan gerak presenter harus
  berbeda dan tidak mulai/memuncak di frame yang sama. Beri jeda
  sekitar 0,3–0,5 detik, arah dan easing berbeda, dan variasikan offset
  loop per scene. Scene yang latar dan presenternya bergerak sinkron
  gagal QC.

## Bahasa gerak

- **Kinetic typography:** kata headline muncul satu per satu dengan
  stagger sekitar 5 frame dan skala 0,7 → 1; highlight menyapu di
  belakang kata kunci sekitar 8 frame setelah kata mendarat; headline
  dipunch ke skala ±1,07 pada beat scene.
- **Kartu:** masuk dengan spring dari skala ±0,82 dan rotasi kecil;
  baris kartu/checklist stagger sekitar 9 frame; scene baru masuk
  dengan transisi geser dan label halaman bila gaya panggung memakainya.
- **Easing wajib:** tidak ada gerak linear kecuali loop konstan.
  Entrance memakai spring atau ease-out, exit ease-in, gerak kamera
  ease-in-out.
- **Parallax:** panggung berlapis kedalaman dan bergerak beda kecepatan:
  latar 30–50% kecepatan depan, kartu ±70%, headline/presenter/caption
  penuh. Posisi presenter dan band caption tetap terkunci.
- **Cahaya dan bayangan:** satu arah cahaya konsisten sepanjang video
  (default kiri atas). Kartu memakai bayangan offset keras warna tinta
  di kanan bawah; presenter punya bayangan lembut yang menjejakkannya.
  Bayangan memakai warna tinta palet dengan opasitas rendah, bukan blur
  hitam pekat.

## Suara, subtitle, SFX

- VO dibuat per scene, diukur dengan ffprobe; durasi scene = durasi
  audio + ±0,8 detik agar gambar dan suara sinkron. Bila user merekam
  suaranya sendiri, timing dibangun dari rekaman aslinya. Jangan pernah
  mengklaim video memakai suara user bila sebenarnya TTS.
- Subtitle stiker per kata dari naskah persis: tampilkan sekitar empat
  kata sekali waktu di band bawah, kata yang sedang diucapkan diberi
  highlight, timing proporsional terhadap panjang kata. Band caption
  tidak menabrak presenter dan kartu.
- SFX di setiap beat gerak: whoosh transisi, pop kartu, klik baris
  checklist, ding highlight, chime CTA. Hanya SFX CC0/berlisensi
  terverifikasi, dicatat sumbernya, dimix jauh di bawah narasi.
  Agent memilih SFX sendiri; jangan meminta user memilih suara.
- Musik latar tipis di bawah narasi, CC0/sintesis saja.

## Overlay hidup

Format ini memakai `hidup-overlay.md`: presenter bernapas/berkedip
lewat transform pada aset terkunci, satu gerak ambient per scene,
foley kontak dan room tone rendah, keadaan kartu/prop yang bertahan
antar-scene, dan HIDUP Check di QC final. Motion offset latar vs
presenter tetap berlaku.

## Cek dan delivery

- Render minimal tiga still dari scene berbeda dan lihat kembali untuk
  tumpang tindih kartu/caption/presenter sebelum render penuh. Perbaiki
  dengan memindah caption atau mengecilkan isi kartu, bukan mengecilkan
  subtitle di bawah ukuran terbaca.
- Cek safe zone dengan still overlay; laporkan jujur elemen yang di luar
  zona aman konservatif, jangan mengklaim lolos bila tidak.
- QC mengikuti tiga lapis di `references/quality-gates.md`, ditambah cek
  khusus format ini: motion offset, easing/parallax/cahaya konsisten,
  subtitle sinkron dan tidak mendahului suara, SFX di beat yang benar.
- Delivery adalah paket siap posting: video final, judul hook dengan
  kata kunci topik, deskripsi 1–3 kalimat diakhiri CTA yang sama dengan
  di video, dan 5–10 hashtag. Jangan menyerahkan video tanpa paketnya.

## Studi kasus proyek ini

Video promo repo versi motion graphic (27,8 detik, 1080×1920) memakai
pola ini: kinetic typography hook, kartu storyboard animasi, diagram
pipeline empat langkah, perbandingan fast-track vs pipeline lengkap,
jendela kode `git clone` yang diketik dengan stempel MIT, dan penutup
browser bar mengetik URL repo, dengan karakter stick figure sebagai
aksen presenter.
