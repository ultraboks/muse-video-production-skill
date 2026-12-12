# {{project.title}} — Storyboard

> **Jenis adegan**: `{{project.scene_type}}` | **Durasi**: `{{project.duration_est}}` | **Rasio aspek**: `{{project.aspect_ratio}}`
> **Tata letak grid**: {{_grid_layout}} ({{_panels_count}} panel)

---

<!--
  Keterangan template: 
  - Template ini dibaca dan diisi oleh storyboard_grid.py.
  - Mendukung dua tata letak grid: 2×3 (6 panel) atau 3×3 (9 panel).
  - Tiap panel dipetakan ke array storyboard[] pada Project State JSON.
  - _grid_layout dan _panels_count disuntikkan oleh skrip.
-->

## Grid gambar

{{#each storyboard}}

### [Panel {{panel_id}}]— {{scene_id}} Adegan

| Item | Isi |
|------|------|
| **Ukuran shot** | {{layout}} |
| **Deskripsi gambar** | {{description}} |

#### Prompt generate AI
```
{{prompt}}
```

#### Catatan teknis
| Item | Isi |
|------|------|
| **Catatan shot** | {{camera_notes}} |
| **Catatan efek visual** | {{vfx_notes}} |
| **Tokoh terkait** | {{character_ids}} |
| **Gambar referensi** | {{generated_url}} |
| **Status** | {{#if approved}}✅ Sudah ditinjau{{else}}⏳ Menunggu tinjauan{{/if}} |

| **Versi tinjauan** | {{_meta.revision}} |
| **Persetujuan sutradara** | {{_meta.director_approved}} |

---

{{/each}}

## Meta-informasi

| Field | Nilai |
|------|-----|
| **Total shot** | {{_panels_count}} |
| **Tata letak grid** | {{_grid_layout}} |
| **Waktu generate** | {{_generated_at}} |
| **Tool generate** | Muse Video Skill — storyboard_grid.py v{{_version}} |
