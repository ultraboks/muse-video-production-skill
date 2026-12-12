# Scaffold Render Lokal

Mesin render starter untuk cabang lokal: scene spec JSON menjadi MP4
vertikal terverifikasi, tanpa menulis mesin dari nol tiap proyek.
Diadaptasi dari pola produksi uji skill ini (PIL + ffmpeg).

## Pakai

```bash
pip install Pillow          # + ffmpeg/ffprobe terpasang di sistem
cp -R scaffold/ proyekku/   # salin ke folder proyekmu
cd proyekku
python3 render.py scene-spec.example.json --estimate   # estimasi waktu
python3 render.py scene-spec.example.json --preview    # gate 360x640 ≤20 dtk
python3 render.py scene-spec.example.json              # render penuh 720x1280
```

Hasil di `output/`: MP4 (H.264 + AAC), verifikasi ffprobe tercetak, dan
contact sheet JPG untuk QC visual frame per scene. Lihat contact sheet
pada ukuran penuh sebelum menyatakan video lolos — tumpang tindih teks
dan karakter adalah cacat yang paling sering lolos dari cek teknis.

## Scene spec

```json
{
  "title": "nama-output",
  "output_dir": "output",
  "scenes": [
    {"type": "stickman", "duration": 4, "headline": "...", "caption": "..."},
    {"type": "motion", "duration": 5, "headline": "...",
     "steps": ["Langkah 1", "Langkah 2"], "caption": "..."},
    {"type": "horror", "duration": 5, "headline": "...", "caption": "..."}
  ]
}
```

- `stickman` — karakter garis terkunci (rambut jabrik, kacamata kotak,
  hoodie) berjalan lalu berhenti, napas/kedip, awan dan daun ambient.
- `motion` — headline + kartu langkah stagger dengan centang berurutan,
  bayangan offset satu arah cahaya.
- `horror` — pintu, hujan dan lampu ambient, lalu still-lock hening
  dengan bayangan kaki pada sepertiga akhir scene.

Audio bawaan adalah bed sintesis pelan per scene, **bukan VO**. Untuk
produksi nyata ganti dengan VO per scene dan musik CC0/sintesis proyekmu
pada tahap assembly (lihat `../render-patterns.md`), dan jalankan gate
di `../../../references/quality-gates.md`: Asset Gate sebelum render,
preview 20 detik untuk video >60 detik, QC tiga lapis sebelum delivery.

## Mengembangkan

Tambahkan format scene baru sebagai fungsi `scene_<nama>(scene, t, dur,
w, h)` yang mengembalikan `PIL.Image`, daftarkan di `RENDERERS` dan
`AUDIO`. Jaga aturan formatnya di `../stickman.md`,
`../motion-graphics.md`, dan `../hidup-overlay.md`: satu ide per scene,
zona teks/karakter terpisah, gerak ambient tidak dihitung progres,
prop mempertahankan keadaannya.
