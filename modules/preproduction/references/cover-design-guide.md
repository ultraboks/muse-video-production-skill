# Ketentuan Desain Sampul Video

> **Kegunaan**: Ekstensi Muse Video — setelah proyek selesai, otomatis menggenerasi HTML sampul untuk WeChat Channels/Xiaohongshu
> **Waktu pemanggilan**: Setelah gerbang konfirmasi Phase 7 lolos (langkah 7 ekspor deliverable), pengguna memilih secara eksplisit untuk menggenerasi
> **Sumber data**: `project.*` (judul/tag) / `visual_dev.*` (palet warna/mood) / `storyboard[]` (frame gambar) — semuanya siap saat konfirmasi Phase 7
> **Tidak bergantung pada**: `model_compilation` (produk kompilasi Phase 7.5)
> **Tidak mengubah struktur pipeline yang ada**

---

## Jenis Sampul

| Jenis | Spesifikasi | Platform yang cocok | Tata letak |
|------|------|---------|------|
| Sampul vertikal | 1080×1440 (3:4) | Halaman utama WeChat Channels | Judul→gambar→tag (vertikal) |
| Sampul horizontal | 1440×1080 (4:3) | Daftar WeChat Channels | Area judul→gambar (tata letak atas-bawah) |

---

## Sistem Palet Warna

Mengacu pada palet warna bumi / pastel Morandi, selaras dengan nada emosi video:

| Emosi video | Warna dasar sampul | Warna judul |
|---------|---------|--------|
| Hangat/puitis | `#D5C8BD` (merah muda keabuan) | `#ffffff` |
| Dingin/teknologi | `#2C2C32` (abu arang) | `#ffffff` |
| Alami/segar | `#C5D0C0` (hijau sage) | `#ffffff` |

---

## Ketentuan Tipografi

```
Keluarga font: "PingFang SC", "Noto Sans SC", "Microsoft YaHei", sans-serif
Judul: weight 700, 96-108px
Subjudul: weight 400, 36-42px
Tag: weight 600, 30-44px, format < nama tag >
```

---

## Templat Konten

### Judul
- Format: `Uji langsung {nama model} {keunggulan inti}` atau `{nama proyek}——{ringkasan satu kalimat}`
- Jumlah baris: vertikal 3 baris / horizontal 2 baris
- Isi sebelum setiap `<br>` tidak melebihi lebar satu baris

### Subjudul
- Format: `Dipadukan dengan muse video skill` atau kustom
- Jika sebaris dengan tag: subjudul rata kiri, tag rata kanan

### Tag
- Format: `< tag1 > < tag2 >`
- Sumber: diekstrak otomatis dari informasi project (nama model, resolusi, jenis proyek)

### Gambar
- Sumber: gambar storyboard Phase 6 atau tangkapan layar frame kunci video
- Posisi: vertikal di tengah / horizontal di separuh bawah
- Radius sudut: 4px

---

## Templat Struktur HTML

```html
<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{jenis} Sampul WeChat Channels</title>
<style>
  * { margin: 0; padding: 0; box-sizing: border-box; }
  body {
    display: flex; justify-content: center; align-items: center;
    min-height: 100vh; background: #1a1a1a;
  }
  .card {
    width: {lebar}px; height: {tinggi}px;
    background: {warna dasar};
    font-family: "PingFang SC", "Noto Sans SC", "Microsoft YaHei", sans-serif;
  }
  .title { font-size: {ukuran font judul}px; font-weight: 700; color: #ffffff; }
  .subtitle { font-size: {ukuran font subjudul}px; font-weight: 400; color: rgba(255,255,255,0.70); }
  .tag { font-size: {ukuran font tag}px; font-weight: 600; color: #ffffff; }
</style>
</head>
<body>
<div class="card">
  <!-- Isi menurut jenis tata letak -->
</div>
</body>
</html>
```

---

## Cara Pemanggilan

Setelah perakitan Creative Package selesai:

1. Ekstrak informasi judul dan tag dari `project.*`
2. Pilih frame gambar dari Phase 6/7
3. Cocokkan warna dasar menurut `project.tone`
4. Render HTML → tangkapan layar browser → serahkan

---

## Daftar Verifikasi

- [ ] Jumlah baris judul benar, tidak ada pemutusan baris di tengah
- [ ] Palet warna konsisten dengan emosi video
- [ ] Gambar jernih, tanpa gangguan figur manusia (jika diperlukan)
- [ ] Format tag `< tag >` 
- [ ] Ukuran tangkapan layar presisi (1080×1440 atau 1440×1080)
- [ ] Tidak ada bilah hitam atau area berlebih

---

## Kasus Referensi

- Sampul WeChat Channels Jianzhu Uookarch: warna bumi minimalis + huruf besar putih + format `< tag >`
- File ini berdasarkan verifikasi uji langsung proyek Seedance-2.0 pada 2026-06-23
