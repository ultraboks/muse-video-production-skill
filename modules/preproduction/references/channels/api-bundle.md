# Media Pengiriman: Paket Rekayasa API / CLI (`api_bundle`)

> **Posisi**: Untuk model pembuatan video yang memiliki API / CLI / SDK resmi (Seedance 2.0/2.5, Sand.ai MAGI-2, Kling, Alibaba Tongyi Wanxiang Wan, MiniMax Hailuo, Google Veo 3.1 API).
> **Batasan**: hanya menghasilkan teks perintah, payload JSON, cuplikan Python SDK, atau kerangka skrip yang dapat disalin/disimpan dalam sekali klik, **tidak pernah menjalankan permintaan jaringan atas nama pengguna**.

---

## 1. Spesifikasi keluaran media

Setiap shot harus menuliskan hal berikut di `model_compilation.shots[].execution`:

```jsonc
"execution": {
  "format": "cli | http_json | python_sdk",
  "endpoint": "POST https://api.sand.ai/v2/generations",
  "upload_steps": [
    "ASSET_ID=$(curl -fsS https://api.sand.ai/v1/assets -H \"Authorization: Bearer $SAND_API_KEY\" -F \"file=@D:/.../storyboard_p1.png\" | python -c \"import json,sys; print(json.load(sys.stdin)['id'])\")"
  ],
  "command_or_payload": "...",
  "output_filename": "shot_p1.mp4",
  "output_dir": "renders/s1",
  "notes": "Tugas asinkron, perlu melakukan polling task_id untuk memperoleh URL MP4"
}
```

---

## 2. Path aset lokal dan aturan lintas platform

1. **Path lokal yang ditampilkan untuk disalin manusia** (area aset HTML / petunjuk pengoperasian): utamakan mempertahankan path asli Windows yang mudah dibaca (misalnya `D:\hermes workspace\...\frames\storyboard_p1.png`), agar pengguna mudah menempelkannya di File Explorer atau kotak file.
2. **Path file yang disematkan dalam CLI / `curl` / SDK**:
   - `arkcli` (Volcano Ark): **dilarang menggunakan `@path lokal`** (bug Windows), sisi video menggunakan `file_id` dari Files API atau URL publik;
   - `curl -F "file=@..."` (misalnya Sand.ai `/v1/assets`): gunakan secara seragam **garis miring** `D:/.../file.png` dan tambahkan tanda kutip ganda, untuk menghindari kegagalan akibat spasi dan escape garis miring terbalik;
   - API yang hanya menerima URL publik (DashScope Wan / MiniMax / Kling): `upload_steps` harus secara jelas mengingatkan untuk mengunggah lebih dulu ke OSS / penyimpanan objek atau layanan hosting gambar, lalu mengisi URL tersebut kembali ke `file_registry[].remote_refs.public_url`.

---

## 3. Bentuk artefak ekspor

Saat menjalankan `scripts/export_html.py --compilation` dan `scripts/export_handoff.py --format api`, hasilkan secara bersamaan:
1. **Konsol kompilasi HTML interaktif**: setiap shot dilengkapi tombol "📋 Salin perintah unggah", "📋 Salin instruksi pembuatan", "📋 Salin Prompt", dan "📋 Salin path aset lokal", serta menyorot aset `PENDING` / yang belum memiliki URL.
2. **Kerangka skrip per shot atau satu batch penuh (opsional disimpan ke disk)**: misalnya `exports/api-bundle-<provider>.md` atau file payload JSON per shot, agar pengguna mudah mengauditnya lalu menjalankannya sendiri.
