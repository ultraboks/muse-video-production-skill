# {{project.title}} — Creative Pack

> **Paket Kreatif Muse Video Skill**
> File ini adalah keluaran pra-produksi video yang lengkap, berisi naskah, storyboard, arahan artistik, desain suara, dan prompt tool hilir.
> Dapat diimpor ke tool hilir seperti ComfyUI / HyperFrames / Kling / Runway untuk eksekusi produksi.

---

<!--
  Keterangan template: 
  - Template ini dibaca dan diisi oleh prompt_assembler.py.
  - Project State JSON lengkap → Creative Pack Markdown.
  - Semua bagian dipetakan ke field tingkat atas Project State JSON.
-->

## 1. Ringkasan proyek

| Item | Isi |
|------|------|
| **Judul** | {{project.title}} |
| **Jenis** | {{project.scene_type}} |
| **Rasio aspek** | {{project.aspect_ratio}} |
| **Perkiraan durasi** | {{project.duration_est}} |
| **Gaya** | {{project.genre}} |
| **Platform** | {{project.platform}} |
| **Bahasa** | {{project.language}} |

---

## 2. Pernyataan sutradara

> **Vision**: {{director_notes.vision}}

| Dimensi | Isi |
|------|------|
| **Nada emosi** | {{director_notes.tone}} |

### Batasan kreatif
{{#each director_notes.constraints}}
- {{this}}
{{/each}}

### Keputusan kunci
{{#each director_notes.decisions}}
- **Phase {{phase}}**: {{decision}} (Alasan: {{rationale}})
{{/each}}

---

## 3. Naskah

> **Logline**: {{script.logline}}
> **Struktur naratif**: {{script.structure}}

### Penguraian adegan

{{#each script.scenes}}

#### {{scene_id}} Adegan — {{scene_title}} ({{duration}})

**Lokasi**: {{location}} · **Waktu**: {{time_of_day}}

**Aksi**: {{action}}

**Dialog**: {{dialogue}}

| Shot | Gerakan kamera | Panjang fokal | Pencahayaan | Efek visual | Suara |
|------|------|------|------|------|------|
| {{camera.shot_type}} | {{camera.movement}} | {{camera.lens}} | {{camera.lighting}} | {{vfx_notes}} | {{sound_notes}} |

{{/each}}

---

## 4. Pengembangan visual

> **Nada visual**: {{visual_dev.mood}}

### Skema warna
{{#each visual_dev.palette}}
| `{{hex}}` | **{{name}}** | {{usage}} |
{{/each}}

### Referensi gaya
{{#each visual_dev.style_refs}}
- **{{ref_type}}** — *{{name}}*: {{description}}
{{/each}}

### Pengaturan tokoh
{{#each visual_dev.characters}}

#### {{name}} ({{role}})
| Item | Isi |
|------|------|
| **Ciri visual** | {{traits}} |
| **Arah emosi** | {{mood}} |
| **Poin konsistensi** | {{consistency_notes}} |
| **Prompt generate gambar** | `{{ref_image_prompt}}` |

{{/each}}

### Gambar referensi
{{#each visual_dev.image_refs}}
- `{{prompt}}` → {{generated_url}} ({{#if approved}}✅ Lolos{{else}}⏳ Menunggu tinjauan{{/if}})
{{/each}}

### Pembangunan adegan
{{#each visual_dev.scene_composition}}

#### Scene {{scene_id}}
| Lapisan | Isi |
|----|------|
| **Latar depan** | {{spatial_layout.foreground}} |
| **Latar tengah** | {{spatial_layout.midground}} |
| **Latar jauh** | {{spatial_layout.background}} |
| **Properti inti** | {{#each key_props}}{{name}} ({{material}}，{{placement}}){{/each}} |
| **Pusat visual** | Titik pandang pertama: {{visual_focus.primary}} → Titik pandang kedua: {{visual_focus.secondary}} → Titik pandang ketiga: {{visual_focus.tertiary}} |
| **Jalur pandangan** | {{visual_focus.eye_path}} |
| **Strategi kedalaman** | {{depth_strategy}} |

> {{rationale}}

{{/each}}

---

## 5. Arahan sinematografi

| Dimensi | Arahan |
|------|------|
| **Gaya sinematografi** | {{cinematography.camera_style}} |
| **Filosofi pencahayaan** | {{cinematography.lighting_philosophy}} |
| **Preferensi panjang fokal** | {{cinematography.lens_preference}} |
| **Grading warna** | {{cinematography.color_grading}} |
| **Bahasa gerakan kamera** | {{cinematography.movement_language}} |

---

## 6. Desain suara

| Dimensi | Arahan |
|------|------|
| **Gaya musik latar** | {{sound.music_style}} |
| **Lagu referensi** | {{#each sound.music_refs}}{{this}}, {{/each}} |
| **Catatan efek suara** | {{#each sound.sfx_notes}}- {{this}}\\n{{/each}} |
| **Nada narasi** | {{sound.narration_tone}} |
| **Bahasa narasi** | {{sound.narration_language}} |
| **Penggunaan keheningan** | {{sound.silence_usage}} |

---

## 7. Efek visual

| Teknik | Kegunaan | Adegan terkait |
|------|------|----------|
| {{#each vfx.techniques}}{{name}} | {{usage}} | {{scene_ids}} |
{{/each}}

### Desain transisi
{{#each vfx.transitions}}
- {{from_scene}} Adegan → {{to_scene}} Adegan: **{{type}}** — {{description}}
{{/each}}

### Daftar material
{{#each vfx.materials}}
- **{{name}}**: {{properties}} (adegan {{scene_ids}})
{{/each}}

---

## 8. Storyboard

> **Total shot**: {{_panels_count}} | **Tata letak grid**: {{_grid_layout}}

{{#each storyboard}}

### Panel {{panel_id}} — {{scene_id}} Adegan ({{layout}})

| Item | Isi |
|------|------|
| **Deskripsi** | {{description}} |
| **Prompt** | `{{prompt}}` |
| **Gambar hasil generate** | {{generated_url}} |
| **Status** | {{#if approved}}✅{{else}}⏳{{/if}} |

{{/each}}

---

## 9. Catatan penyesuaian akhir

{{#each tuning_notes}}
- **[{{priority}}] {{category}}**: {{note}}
{{/each}}

---

## 10. Integrasi tool hilir

### ComfyUI Workflow
```json
{{creative_pack.comfyui_workflow}}
```

### HyperFrames Konfigurasi
```json
{{creative_pack.hyperframes_config}}
```

### Kling Prompt
{{#each creative_pack.kling_prompts}}
- {{this}}
{{/each}}

### Runway Prompt
{{#each creative_pack.runway_prompts}}
- {{this}}
{{/each}}

---

## Meta-informasi

| Field | Nilai |
|------|-----|
| **Waktu generate** | {{_generated_at}} |
| **Tool generate** | Muse Video Skill — prompt_assembler.py v{{_version}} |
| **Tinjauan penulis naskah** | {{script._meta.director_approved}} |
| **Tinjauan artistik** | {{visual_dev._meta.director_approved}} |
| **Tinjauan sinematografi** | {{cinematography._meta.director_approved}} |
| **Tinjauan suara** | {{sound._meta.director_approved}} |
| **Tinjauan efek visual** | {{vfx._meta.director_approved}} |
| **Tinjauan storyboard** | {{_storyboard_approved}} |
