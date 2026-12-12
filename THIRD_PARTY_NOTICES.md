# Third-Party Notices

Proyek ini adalah gabungan dan adaptasi dari empat proyek open source
berlisensi MIT. Copyright dan lisensi masing-masing penulis tetap berlaku
untuk materi mereka; salinan lisensi ada di folder modul terkait.

## 1. muse-video-skill (modul pra-produksi)

- Repo: https://github.com/LuoJiangYong/muse-video-skill
- Copyright: © 2026 Jiang Yong Luo
- Lisensi: MIT (`modules/preproduction/LICENSE`)
- Commit asal: `5eca3a098a2bd25d989cdd3ffe614380c724b999`
- Dipakai sebagai: `modules/preproduction/`
- Perubahan: `SKILL.md` diganti nama menjadi `MODULE.md` agar tidak
  terdaftar sebagai skill terpisah; folder galeri `docs/`, otomasi
  `.github/`, contoh proyek berat di `assets/examples/`, dan gambar frame
  kasus di `references/cases/assets/` tidak ikut disertakan.

## 2. Muse-animated-short-film (modul animasi)

- Repo: https://github.com/sonlovinbot-team/Muse-animated-short-film
- Copyright: © 2026 Đặng Hữu Sơn (sonlovinbot)
- Lisensi: MIT (`modules/animated-short-film/LICENSE`)
- Commit asal: `72561de52eb8e9ee240f5f79d0485e8d584912a8`
- Dipakai sebagai: `modules/animated-short-film/`
- Perubahan: `SKILL.md` diganti nama menjadi `MODULE.md`; file website dan
  otomasi GitHub repo asal tidak disertakan.

## 3. muse-video-prompt-skill (modul prompt video)

- Repo: https://github.com/masonmosen/muse-video-prompt-skill
- Copyright: © 2026 Mason Mosen
- Lisensi: MIT (`modules/video-prompt/LICENSE`)
- Commit asal: `e184502501b0c2599117d5b6d1540797922c9792`
- Dipakai sebagai: `modules/video-prompt/`
- Perubahan: `SKILL.md` diganti nama menjadi `MODULE.md`; aturan balasan
  berbahasa Mandarin sederhana dan default dialog Mandarin aksen Taiwan
  diganti menjadi mengikuti bahasa user dan permintaan proyek; deskripsi
  skill ditambah kata kunci Bahasa Indonesia.

## 4. muse-video-skills (fondasi kualitas)

- Repo: https://github.com/bungrahman/muse-video-skills
- Copyright: © 2026 the repository owner
- Lisensi: MIT (teks lisensi sama dengan `LICENSE` root; copyright penulis
  asal dipertahankan di pemberitahuan ini)
- Commit asal: `0c8f3c76b6149b6852f5cef2f4acc81ca7c18020`
- Dipakai sebagai: sistem gate, Asset Gate, Isaac Check, Send Check, dan
  QC tiga lapis di `references/quality-gates.md`; template
  `templates/ASSET_CHECKLIST.md`, `templates/SCENE_TABLE.md`, dan perluasan
  `templates/QC_CHECKLIST.md`; serta format stickman line art, motion graphics, dan overlay hidup di
  `modules/local-production/` (salinan lisensi di folder modul itu).
- Perubahan: aturan gate lima tahap diadaptasi menjadi gate terkompresi
  untuk fast-track; pemeran, maskot, profil suara, path, dan webhook
  kreator aslinya tidak ikut disertakan; skill per formatnya tidak
  disalin sebagai skill terpisah.

## Materi baru proyek ini

Router gabungan (`SKILL.md` root), urutan produksi
(`references/production-sequence.md`), jalur fast-track
(`references/fast-track.md`), fondasi kualitas hasil adaptasi di atas,
template lain di `templates/`, script di
`scripts/` root, catatan integrasi di tiap `MODULE.md`, README, dan
penataan modul adalah materi baru proyek ini dan dilisensikan MIT; lihat
`LICENSE`.
