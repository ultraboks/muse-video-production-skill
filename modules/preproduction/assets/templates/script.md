# {{project.title}} — Naskah

> **Jenis adegan**: `{{project.scene_type}}` | **Durasi**: `{{project.duration_est}}` | **Rasio aspek**: `{{project.aspect_ratio}}`
> **Logline**: {{script.logline}}
> **Struktur naratif**: {{script.structure}}
> **Bahasa**: {{project.language}}

---

<!-- 
  Keterangan template: 
  - Template ini dibaca dan diisi oleh format_script.py.
  - Format placeholder: {{section.field}}, dipetakan ke Project State JSON.
  - scenes adalah array; skrip perlu menelusuri dan mengisi tiap blok adegan.
  - Informasi _meta untuk penelusuran, hindari menghapusnya manual.
-->

## Penguraian adegan

{{#each script.scenes}}

### {{scene_id}} Adegan — {{scene_title}}

| Item | Isi |
|------|------|
| **Durasi** | {{duration}} |
| **Lokasi** | {{location}} |
| **Waktu** | {{time_of_day}} |

#### Deskripsi aksi
{{action}}

#### Dialog
{{dialogue}}

#### Catatan teknis
| Item | Isi |
|------|------|
| **Shot** | {{camera.shot_type}} |
| **Gerakan kamera** | {{camera.movement}} |
| **Panjang fokal** | {{camera.lens}} |
| **Pencahayaan** | {{camera.lighting}} |
| **Komposisi** | {{camera.composition_notes}} |
| **Efek visual** | {{vfx_notes}} |
| **Suara** | {{sound_notes}} |

---

{{/each}}

## Meta-informasi

| Field | Nilai |
|------|-----|
| **Versi penulis naskah** | {{script._meta.writer_revision}} |
| **Versi DP** | {{script._meta.dp_revision}} |
| **Persetujuan sutradara** | {{script._meta.director_approved}} |
| **Waktu generate** | {{_generated_at}} |
| **Tool generate** | Muse Video Skill — format_script.py v{{_version}} |
