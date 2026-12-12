# Overlay Hidup (Living World)

Lapisan kehidupan untuk semua format produksi lokal — dan sebagai
panduan prompt untuk cabang model AI. Diadaptasi dari skill `/hidup` di
bungrahman/muse-video-skills (MIT).

Overlay ini **bukan pipeline sendiri dan tidak menambah gate**. Ia
menambah isi wajib di dalam gate yang sudah ada: baris HIDUP di scene
table (gate scene table), aset kehidupan di Asset Gate, dan HIDUP Check
di QC final. Lihat `references/quality-gates.md` di root skill.

Prinsip inti: **kehidupan ada di antara aksi besar.** Tokoh yang hanya
bergerak saat plot bergerak, dunia yang hanya berubah saat kamera cut,
dan kamera yang meluncur seperti robot akan terbaca sebagai diorama
mati — sebagus apa pun ceritanya. Penonton harus merasa tempat itu sudah
hidup sebelum adegan mulai dan tetap hidup setelah adegan selesai.

## Lima sistem kehidupan

### 1. Tokoh bernapas

- **Napas:** siklus napas halus terus-menerus pada setiap tokoh bernama
  di layar, sekitar 3–4 detik per siklus. Fase antar-tokoh tidak boleh
  sinkron; beri offset per tokoh.
- **Kedip:** tiap 2,5–5 detik, pseudo-random deterministik per tokoh
  (seeded, agar render bisa diulang persis). Tokoh yang tidak pernah
  berkedip terbaca seperti mayat di close-up.
- **Idle pool:** tokoh yang sedang bukan aktor beat melakukan idle kecil
  bertujuan: geser berat badan, melirik, menggaruk, membetulkan topi,
  menyeruput, menguap, melihat properti. Satu idle sekali waktu, tidak
  mencuri fokus dari pembicara/aktor.
- **Reaction delay:** tidak ada yang bereaksi di frame yang sama dengan
  stimulus. Suara/peristiwa mendarat dulu, lalu 0,25–0,4 detik kemudian
  kepala menoleh, ekspresi berganti, badan tersentak. Reaksi instan
  terbaca seperti naskah; jeda terbaca seperti pikiran.
- **Follow-through:** bagian sekunder tertinggal dari gerak utama —
  tepi topi/syal, rambut, properti yang dipegang menetap beberapa frame
  setelah badan berhenti.

### 2. Dunia jalan sendiri

- Setiap lokasi punya **minimal 2 gerak ambient** yang berjalan tanpa
  peduli plot: uap kopi naik, daun bergoyang, jemuran bergerak, asap
  dapur, riak air, debu di berkas cahaya, kipas berputar, awan melintas.
- **Kehidupan latar:** figur/hewan latar murah menjalani loop kecilnya
  sendiri (orang lewat jauh, ayam mematuk, kucing melintas). Mereka
  tidak melintasi aksi utama, tidak berbicara, dan lebih redup dari
  pemeran utama.
- **Cahaya hidup:** lampu berkedip sangat halus, awan menggeser exposure
  sedikit. Jaga tetap halus; bila penonton menyadari kedipnya sebagai
  efek, itu terlalu kuat (klimaks horor adalah pengecualian).
- **Aturan horor:** kehidupan ambient adalah bahan bakar ketakutan.
  Ia harus hadir dan normal lebih dulu, agar **berhenti totalnya**
  0,5–1 detik sebelum reveal terasa sebagai kengerian.

### 3. Kamera bernapas

- Shot POV: micro-drift handheld kecil (ayunan napas ±2–4 px, lambat,
  noise seeded — bukan jitter/shake-cam).
- Shot non-POV: gerak kamera tetap memakai easing formatnya, tetapi
  mulai/berhenti dengan sedikit settle/overshoot seperti operator
  sungguhan.
- Keadaan takut mengubah tubuh kamera: tenang = drift minimal; tegang =
  drift lebih kecil tapi lebih cepat (napas ditahan); panik/lari = shake
  sungguhan boleh. Tulis keadaan tubuh kamera di scene table untuk
  horor.
- **Still-lock adalah kontras, bukan default:** nol gerak kamera dan nol
  gerak dunia hanya untuk beat hening/reveal. Bila semuanya selalu
  diam, kediaman tidak berarti apa-apa.

### 4. Suara hidup berlapis

Tiga lapisan, selalu:

1. **World bed** — jangkrik/angin/room tone/gumam pasar, kontinu
   melintasi cut di lokasi yang sama. Bed tidak hard-cut antar-scene di
   lokasi sama; crossfade.
2. **Mid life** — motor jauh, suara jauh, ayam berkokok, piring dari
   rumah tetangga.
3. **Detail foley** — kontak yang terlihat di frame: langkah di
   permukaan aslinya, gesekan kain, derit kayu, cangkir diletakkan.
   Sentuhan terlihat yang sunyi terbaca palsu; foley kontak wajib ada.

Jarak suara cocok dengan jarak gambar: peristiwa jauh pelan dan
bergema, peristiwa dekat kering dan hadir. Untuk horor, bed **hilang
total** pada beat hening, dan suara pertama yang kembali adalah
ketakutan itu sendiri atau satu detail tunggal.

### 5. Prop punya ingatan

- Properti mempertahankan keadaan yang diberikan cerita: isi kopi
  berkurang saat diminum, pintu yang dibuka tetap terbuka, lilin
  memendek, kartu/checklist yang sudah dicentang tetap tercentang.
- Tulis catatan keadaan prop satu baris per scene di scene table/ledger
  kontinuitas. Prop yang reset antar-scene adalah pembunuh kehidupan,
  sama seperti tokoh yang teleportasi.
- Jejak pemakaian: sepeda yang dikendarai berdebu, bangku yang diduduki
  berderit/bergeser sedikit, tanah basah tetap basah. Satu-dua per
  video cukup; pilih prop yang disentuh cerita.

## Integrasi scene table

Tambahkan satu kolom/baris `HIDUP:` per beat di scene table, diisi
minimal:

```text
HIDUP: tokoh idle/napas · dunia gerak · kamera body · foley/bed
```

Beat dengan baris HIDUP kosong gagal cek pra-render, sama seperti
spesifikasi kamera yang hilang. Elemen kehidupan yang perlu dibangun
(loop uap, set kedip, file foley) masuk `ASSET_CHECKLIST.md` sebagai
item bernama berstatus belum ada, dibangun dan diverifikasi sebelum
render — tidak ditemukan di tengah render.

Gerak ambient **tidak** dihitung sebagai progres gambar untuk aturan
ritme format stickman (≤2,5 detik).

## Adaptasi per format

- **Stickman:** napas = garis torso naik-turun 1–2 px; kedip = ganti
  garis mata; follow-through di garis topi/syal/rambut; gerak dunia
  digambar sederhana di lapisan latar agar parallax membawanya; drift
  kamera sub-pixel hanya di Medium/Wide, Macro tetap stabil.
- **Motion graphics:** presenter mendapat kedip + skala napas + lirikan
  sesekali lewat transform/overlay pada aset terkunci, tidak digambar
  ulang; dekor panggung drift di kecepatan parallax plus satu gerak
  ambient per scene; lapisan SFX ditambah foley kontak di layar dan
  room tone sangat rendah agar cut tidak jatuh ke sunyi digital mati.
  Motion offset latar vs presenter tetap berlaku.
- **Serial horor/motion lokal:** ambient normal lebih dulu (hujan,
  jangkrik, lampu), lalu berhenti total sebelum reveal; bed hilang pada
  beat hening; prop kunci (foto, pintu, lemari) mempertahankan
  keadaannya antar-episode.
- **Cabang model AI:** minta kehidupannya di prompt generate
  ("breathing, blinking, steam rising, leaves moving, slight handheld
  feel") dengan pose awal/akhir klip yang sama; saat menyambung klip,
  cocokkan fase gerak ambient sebisa mungkin.

## HIDUP Check (di dalam QC final)

1. **Mute test:** tonton MP4 final tanpa suara 1×. Rentang 3 detik mana
   pun di luar beat still-lock yang disengaja, tanpa micro-motion tokoh
   DAN tanpa gerak dunia, berarti gagal.
2. **Eyes test:** dengarkan suara saja 1×. Bed terasa kontinu per
   lokasi, kontak terdengar, hening horor adalah lubang sungguhan.
3. **Spot-check kedip/napas:** di close-up terpanjang, kedip dan napas
   terlihat tapi tidak kartun; dua tokoh tidak bernapas sinkron.
4. **Reaction check:** di peristiwa terbesar, reaksi mendarat
   0,25–0,4 detik sesudah stimulus, bukan di frame yang sama.
5. **Prop-state check:** bandingkan still pertama dan terakhir tiap
   prop yang disentuh; keadaannya berevolusi atau bertahan, tidak reset.

Hasil HIDUP Check dilaporkan jujur satu baris di delivery, bersama hasil
QC lainnya.

## Batas dan kejujuran

- Kehidupan adalah bumbu, bukan hidangan utama. Bila gerak ambient
  bersaing dengan aktor, caption, atau keterbacaan, aktor yang menang:
  redupkan/jeda dunianya, bukan ceritanya.
- Jaga tetap murah: loop dan offset seeded, bukan animasi unik per
  frame untuk kehidupan latar. Bila elemen kehidupan akan meledakkan
  anggaran render, katakan di tahap scene table dan pilih yang murah.
- Jangan mengklaim elemen kehidupan ada di video bila dipotong atau
  tidak pernah dibangun. Baris delivery menyebut yang benar-benar
  dipakai: set napas/kedip, gerak dunia, lapisan foley.
