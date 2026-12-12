# _TEMPLATE.md — Template Dokumen Scene

> Petunjuk penggunaan: salin file ini menjadi `references/scenes/<scene-id>.md`, lalu isi sesuai template.
> Scene ID harus sama dengan nilai yang didefinisikan di pohon routing SKILL.md. Jalankan `python scripts/build_index.py --list-scenes` untuk melihat nilai yang tersedia saat ini.
>
> **Prinsip penulisan**:
> - Karakteristik scene harus spesifik dan terukur ("tingkat kontrol pencahayaan 100%" 100 kali lebih efektif daripada "pencahayaannya bagus")
> - Setiap parameter diberi rentang nilai konkret (suhu warna memakai nilai K, rasio kontras memakai perbandingan, durasi memakai detik)
> - Prioritas aktivasi role diurutkan berdasarkan tingkat kepentingan sebenarnya, jangan menulis "semuanya sama penting"
> - Template prompt harus memuat format yang bisa langsung disalin ke image_gen, lengkap dengan contoh
> - Jebakan umum harus berasal dari pengalaman nyata di lapangan, bukan omong kosong seperti "perhatikan kualitas"

***

# —

> **Karakteristik scene**:
> **Prioritas aktivasi role**:

---

## Karakteristik Scene

| Dimensi | Deskripsi |
|------|------|
| **Ruang** | |
| **Waktu** | |
| **Tujuan inti** | |
| **Pembawa informasi** | |

### Parameter pembeda kunci (vs scene lain)

| Parameter | Khas scene ini | Perbandingan dengan scene lain |
|------|-----------|------------|
| **** | | |
| **** | | |
| **** | | |
| **** | | |
| **** | | |

> Isi minimal 4-5 parameter pembeda. Harus spesifik — bukan hanya "berbeda", tetapi "berbeda bagaimana".
> Lihat cara penulisan scene doc lain: studio-ad membandingkan tingkat kontrol pencahayaan dengan sci-fi, product-demo membandingkan konsep B-roll dengan studio-ad.

---

##

> Setiap scene punya keputusan teknis intinya sendiri. Tulis 2-4 bidang terpenting untuk scene kamu.
> Referensi: studio-ad punya skema pencahayaan/template posisi kamera/daftar properti/pengarahan aktor; product-demo punya pemetaan fitur/B-roll/CTA/template narasi; logo-animation punya klasifikasi material/ritme dinamis/warna brand; sci-fi punya aturan worldbuilding/estetika alienasi.

###



###



---

##

###



---

## Parameter Role

> Parameter berikut adalah konfigurasi default setiap role untuk tipe scene ini. Saat mengaktifkan role terkait, Agent perlu sekaligus merujuk parameter khusus scene di sini.

### Strategi pencahayaan

| Parameter | Nilai |
|------|-----|
| Strategi sumber cahaya utama | |
| Rasio kontras | |
| Suhu warna | |

### Kurva emosi

| Parameter | Nilai |
|------|-----|
| Bentuk kurva | |
| Karakteristik kunci | |

### Kepadatan efek suara

| Parameter | Nilai |
|------|-----|
| Kepadatan Foley | |
| Pentingnya Ambience | |
| Pemakaian Design SFX | |
| Efek suara UI | |

### Strategi visual

| Parameter | Nilai |
|------|-----|
| Tata letak ruang | |
| Strategi kedalaman | |
| Jenis properti inti | |
| Strategi warna | |
| Arah material | |
| Prioritas pusat perhatian visual | |
| Emosi ruang | |

> **Petunjuk penggunaan untuk Agent**: Art Director memuat §Strategi visual pada Phase 3; DP memuat §Strategi pencahayaan pada Phase 4; Writer memuat §Kurva emosi pada Phase 2; Sound Designer memuat §Kepadatan efek suara pada Phase 5.
> Agent Prompt di setiap role doc sudah memuat instruksi "muat scene doc untuk mendapatkan parameter khusus scene".

---

## Template Prompt

> Agent menggunakan template ini saat menghasilkan prompt image_gen untuk scene tersebut.

```


Contoh:
""
```

---

## Referensi Kasus

| ID Kasus | Isi yang bisa dirujuk | Lokasi rujukan |
|---------|-----------|---------|
| | | |

> Setelah menambahkan kasus baru ke references/cases/, jangan lupa mengisi kembali tabel ini.

---

## Jebakan Umum

| Jebakan | Cara menghindari |
|------|---------|
| | |
| | |
| | |

> Minimal 3 poin. Lihat cara penulisan jebakan di scene doc lain — setiap poin menunjuk satu kesalahan spesifik dan satu koreksi spesifik.
