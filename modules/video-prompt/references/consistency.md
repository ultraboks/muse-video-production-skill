# Strategi Praktis Konsistensi Tokoh

> Garis kejujuran: tidak ada teknik prompt yang bisa memaksa platform mengunci wajah. Konsistensi adalah "disiplin + probabilitas", bukan jaminan.

## Cara yang efektif (urut dari yang terbukti paling efektif)
1. **Deskripsi tokoh dipakai ulang kata per kata**: paragraf deskripsi tokoh yang sama ditempel apa adanya ke prompt tiap segmen; menulis ulang adalah pemicu utama wajah berubah.
2. **Gambar referensi (lemah)**: gambar referensi video bawaan bantuannya terbatas untuk face-lock (eksperimen Yiqing 2026-10-05: instruksi face-lock kuat tetap tidak mirip orang aslinya). Boleh dipakai, tapi jangan berharap banyak.
3. **Instruksi face-lock kuat** (lumayan daripada tidak ada, tempel di awal prompt):
   ```
   Tokoh dalam video harus orang yang sama dengan gambar referensi. Bentuk wajah, fitur wajah, jarak alis-mata, proporsi hidung-bibir,
   kontur wajah harus persis sama dengan gambar referensi, sepanjang video tidak boleh bergeser, tidak boleh berubah jadi wajah lain, tidak boleh jadi wajah selebgram.
   Identitas wajah dari gambar referensi adalah prioritas tertinggi.
   ```
4. **Deklarasi cakupan gambar referensi**: hanya referensikan bagian yang dideklarasikan ("hanya referensikan fitur wajah, jangan referensikan pakaian, aksesori, gaya rambut, latar"), mengurangi model menyalin sembarangan.
5. **Penyambungan snapshot**: film panjang multi-segmen digenerate berantai dengan `resume_from_snapshot_id` (uji mahjong 30 detik: tiga segmen tokoh tampak koheren).
6. **Penjangkaran negatif**: `jangan ada pergeseran wajah, jangan ada perubahan proporsi tubuh, jangan ada deformasi pakaian, jangan ada jari cacat` masukkan ke daftar batasan.

## Jalur eskalasi (skill ini tidak mengerjakan, beri tahu user)
- Kebutuhan face-lock serius → Seedance 2.0 omni-reference / model video pihak ketiga (aset yang sudah dimiliki user).
- Tokoh jangka panjang → LoRA / FaceID (solusi berat, dinilai terpisah).

## Template kalimat (ucapkan sebelum mulai)
> Konsistensi tokoh video bawaan adalah titik lemahnya: antar-segmen wajah bisa berganti, gambar referensi bisa tidak mirip. Saya akan pakai pemakaian ulang kata per kata + penyambungan snapshot + instruksi face-lock kuat untuk menstabilkan semaksimal mungkin, tapi tidak menjanjikan 100%. Kalau mau face-lock, jalurnya Seedance.
