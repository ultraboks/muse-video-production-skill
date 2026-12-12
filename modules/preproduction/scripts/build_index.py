#!/usr/bin/env python3
"""
Muse Video Skill — build_index.py
Automatically generate references/cases/INDEX.md from case file YAML frontmatter.

Usage:
  python scripts/build_index.py --check       # validate only, exit 1 on errors
  python scripts/build_index.py --write       # validate + write INDEX.md
  python scripts/build_index.py --diff        # show diff without writing

All case files must have YAML frontmatter (delimited by ---) with:
  id, name, type, year, director, primary_scene, secondary_scene, tags,
  techniques: {narrative, cinematography, color, vfx, sound, creative},
  styles: [...],
  scene_relations: {extra_strong: [...], extra_reference: [...]}
"""

import argparse
import os
import re
import sys
import textwrap
from collections import defaultdict
from datetime import datetime, timezone
from dataclasses import dataclass, field
from difflib import unified_diff
from pathlib import Path
from typing import Optional

try:
    import yaml
except ImportError:
    raise SystemExit("PyYAML belum terpasang. Jalankan: pip install -r requirements.txt")

VERSION = "0.2.0"

# ─── Constants ────────────────────────────────────────────────────────────────

CASE_TYPES = [
    "film", "commercial", "short-film", "music-video",
    "animation", "documentary", "experimental", "logo-animation",
]

# ─── SCENE_TYPES: parsed dynamically from SKILL.md routing tree ──────────────


def parse_scene_types_from_skill_md(skill_md_path: Path) -> list[str]:
    """Parse scene type identifiers from SKILL.md routing tree.

    Reads lines matching:  │   scene-id: "kata pemicu"
    Falls back to hardcoded list on any failure.
    """
    hardcoded = ["studio-ad", "logo-animation", "product-demo", "sci-fi", "custom"]

    try:
        content = skill_md_path.read_text(encoding="utf-8")
    except Exception as e:
        print(f"⚠ Cannot read {skill_md_path} for scene type parsing: {e}",
              file=sys.stderr)
        print("  Falling back to hardcoded SCENE_TYPES.", file=sys.stderr)
        return hardcoded

    # Match lines like "                │   studio-ad:      \"iklan/studio/TVC/brand film\""
    pattern = re.compile(r'^\s*│\s{3}([a-z][a-z0-9_-]+):\s')
    scene_types = []
    for line in content.splitlines():
        m = pattern.match(line)
        if m:
            scene_types.append(m.group(1))

    if not scene_types:
        print("⚠ No scene types found in SKILL.md routing tree.",
              file=sys.stderr)
        print("  Falling back to hardcoded SCENE_TYPES.", file=sys.stderr)
        return hardcoded

    return scene_types


def _resolve_skill_md_path() -> Path:
    """Resolve SKILL.md path: try repo root then installed location."""
    script_dir = Path(__file__).resolve().parent
    skill_root = script_dir.parent

    # Try repo root first
    repo_path = skill_root / "SKILL.md"
    if repo_path.exists():
        return repo_path

    # Try installed Hermes skills directory
    installed = Path.home() / "AppData" / "Local" / "hermes" / "skills" / "creative" / "muse-video" / "SKILL.md"
    if installed.exists():
        return installed

    return repo_path  # will fail gracefully in parse function


SCENE_TYPES = parse_scene_types_from_skill_md(_resolve_skill_md_path())


ROLE_LABELS = {
    "narrative": ("Teknik Naratif", "Writer"),
    "cinematography": ("Bahasa Kamera", "DP"),
    "color": ("Warna/Artistik", "Art Director"),
    "vfx": ("Bahasa Efek Visual", "VFX Supervisor"),
    "sound": ("Desain Suara", "Sound Designer"),
    "creative": ("Khusus Iklan Kreatif", "Studio-Ad, Product-Demo"),
}

TYPE_ENUM_TABLE = """### Enum Tipe

| Singkatan | Arti | Ciri Khas |
|------|------|---------|
| film | Film | Busur naratif lengkap, ±2 jam, banyak adegan |
| commercial | Iklan | Durasi pendek (15 dtk–3 mnt), tujuan brand, daya ingat kuat |
| short-film | Film pendek | ±15 mnt, cerita lengkap, sering eksperimental |
| music-video | Video musik | Didorong musik, ritme visual diutamakan |
| experimental | Karya eksperimental | Mendobrak konvensi, eksplorasi teknik, non-naratif |
| animation | Animasi | CGI penuh / gambar tangan / stop-motion |
| documentary | Dokumenter | Materi nyata, wawancara, arsip |
| logo-animation | Animasi logo | Pengolahan identitas brand, motion graphics, durasi pendek (5–90 dtk)"""


# ─── Data model ───────────────────────────────────────────────────────────────

@dataclass
class Case:
    id: str
    name: str
    type: str
    year: str
    director: str
    primary_scene: str
    secondary_scene: str
    tags: list = field(default_factory=list)
    techniques: dict = field(default_factory=dict)
    styles: list = field(default_factory=list)
    scene_relations: dict = field(default_factory=dict)

    @classmethod
    def from_frontmatter(cls, fm: dict, case_id: str) -> "Case":
        techniques = fm.get("techniques", {})
        scene_relations = fm.get("scene_relations", {})

        # Derive base scene relations from primary/secondary
        primary = fm.get("primary_scene", "")
        secondary = fm.get("secondary_scene", "")

        strong = [primary] if primary else []
        reference = [secondary] if secondary else []

        # Merge extra relations (handle both [] and null)
        extra_strong = scene_relations.get("extra_strong") or []
        for s in extra_strong:
            if s and s not in strong:
                strong.append(s)
        extra_reference = scene_relations.get("extra_reference") or []
        for s in extra_reference:
                if s and s not in reference:
                    reference.append(s)

        return cls(
            id=case_id,
            name=fm.get("name", case_id),
            type=fm.get("type", ""),
            year=str(fm.get("year", "")),
            director=fm.get("director", "—"),
            primary_scene=primary,
            secondary_scene=secondary,
            tags=fm.get("tags", []),
            techniques=techniques,
            styles=fm.get("styles", []),
            scene_relations={"strong": strong, "reference": reference},
        )


# ─── Frontmatter parser ──────────────────────────────────────────────────────

def parse_frontmatter(filepath: Path) -> Optional[dict]:
    """Parse YAML frontmatter from a markdown file. Returns None if no frontmatter found.

    Handles two formats:
    1. Frontmatter at the very start:   ---\n...\n---\n
    2. Frontmatter after title:        # Title\n---\n...\n---\n
    """
    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()

    # Find the first --- that opens a YAML block
    # Look for --- at position 0, or after a # heading line
    fm_start = -1
    for match in re.finditer(r'(?m)^---\s*$', content):
        pos = match.start()
        # Accept if it's at position 0 or preceded by a heading line
        if pos == 0:
            fm_start = pos
            break
        # Check if preceding line is a # heading
        before = content[:pos].rstrip()
        prev_line = before.split("\n")[-1] if before else ""
        if re.match(r'^# .+', prev_line):
            fm_start = pos
            break

    if fm_start == -1:
        return None

    # Find closing --- (must be on its own line, after fm_start)
    fm_open_end = content.index("\n", fm_start) + 1  # end of the opening --- line
    rest = content[fm_open_end:]
    close_match = re.search(r'(?m)^---\s*$', rest)
    if not close_match:
        return None

    close_pos = fm_open_end + close_match.start()
    yaml_str = content[fm_open_end:close_pos].strip()

    if not yaml_str:
        return None

    try:
        return yaml.safe_load(yaml_str)
    except yaml.YAMLError as e:
        print(f"⚠ YAML parse error in {filepath.name}: {e}", file=sys.stderr)
        return None


# ─── Loader ───────────────────────────────────────────────────────────────────

def load_all_cases(cases_dir: Path) -> list[Case]:
    """Scan cases_dir for .md files and parse their frontmatter."""
    cases = []
    errors = []

    for filepath in sorted(cases_dir.glob("*.md")):
        # Skip template and index files
        if filepath.name.startswith("_") or filepath.name == "INDEX.md":
            continue

        fm = parse_frontmatter(filepath)
        if fm is None:
            errors.append(f"  ✗ {filepath.name}: no valid YAML frontmatter found")
            continue

        case_id = fm.get("id", "")
        if not case_id:
            errors.append(f"  ✗ {filepath.name}: missing 'id' in frontmatter")
            continue

        try:
            case = Case.from_frontmatter(fm, case_id)
            cases.append(case)
        except Exception as e:
            errors.append(f"  ✗ {filepath.name}: {e}")
            continue

    if errors:
        print("ERROR: Failed to load cases:", file=sys.stderr)
        for e in errors:
            print(e, file=sys.stderr)
        sys.exit(1)

    return cases


# ─── Validator ────────────────────────────────────────────────────────────────

def validate(cases: list[Case]) -> tuple[list[str], list[str]]:
    """Validate all cases. Returns (errors, warnings)."""
    errors = []
    warnings = []

    # Check required fields
    for c in cases:
        if not c.type:
            errors.append(f"  ✗ {c.id}: missing 'type'")
        if not c.name:
            errors.append(f"  ✗ {c.id}: missing 'name'")
        if not c.primary_scene:
            errors.append(f"  ✗ {c.id}: missing 'primary_scene'")

    # Check scene type validity
    for c in cases:
        if c.primary_scene and c.primary_scene not in SCENE_TYPES:
            errors.append(
                f"  ✗ {c.id}: primary_scene '{c.primary_scene}' "
                f"not in allowed scenes: {', '.join(SCENE_TYPES)}"
            )
        if c.secondary_scene and c.secondary_scene not in SCENE_TYPES:
            errors.append(
                f"  ✗ {c.id}: secondary_scene '{c.secondary_scene}' "
                f"not in allowed scenes: {', '.join(SCENE_TYPES)}"
            )

    # Check duplicate IDs
    ids = [c.id for c in cases]
    dupes = [id for id in set(ids) if ids.count(id) > 1]
    for d in dupes:
        errors.append(f"  ✗ Duplicate case ID: '{d}'")

    # Collect all technique names for similarity checking
    all_techs: dict[str, list[str]] = defaultdict(list)
    for c in cases:
        for role, techs in c.techniques.items():
            for t in techs:
                t_clean = t.strip()
                if t_clean:
                    all_techs[t_clean].append(c.id)

    # Check for near-duplicate technique names
    tech_names = sorted(all_techs.keys())
    for i, t1 in enumerate(tech_names):
        for t2 in tech_names[i + 1 :]:
            # Simple heuristic: if one is a substring of the other, or edit distance <= 3
            if t1 in t2 or t2 in t1:
                warnings.append(
                    f"  ⚠ Technique name overlap: '{t1}' and '{t2}' — consider merging"
                )
            elif _edit_distance(t1, t2) <= 3 and len(t1) > 4 and len(t2) > 4:
                warnings.append(
                    f"  ⚠ Similar technique names: '{t1}' vs '{t2}' — "
                    f"may be duplicates"
                )

    # Check style name consistency (case-insensitive)
    all_styles: dict[str, str] = {}
    for c in cases:
        for s in c.styles:
            lower = s.lower().strip()
            if lower in all_styles and all_styles[lower] != s:
                warnings.append(
                    f"  ⚠ Style case mismatch: '{s}' in {c.id} vs "
                    f"'{all_styles[lower]}' elsewhere"
                )
            all_styles[lower] = s

    return errors, warnings


def _edit_distance(s1: str, s2: str) -> int:
    """Levenshtein distance (simple implementation)."""
    if len(s1) < len(s2):
        return _edit_distance(s2, s1)
    if len(s2) == 0:
        return len(s1)
    prev = list(range(len(s2) + 1))
    for i, c1 in enumerate(s1):
        curr = [i + 1]
        for j, c2 in enumerate(s2):
            curr.append(min(
                curr[j] + 1,
                prev[j + 1] + 1,
                prev[j] + (0 if c1 == c2 else 1),
            ))
        prev = curr
    return prev[-1]


# ─── Markdown helpers ─────────────────────────────────────────────────────────

def md_table(headers: list[str], rows: list[list[str]]) -> str:
    """Generate a markdown table."""
    lines = []
    lines.append("| " + " | ".join(headers) + " |")
    lines.append("|" + "|".join("------" for _ in headers) + "|")
    for row in rows:
        lines.append("| " + " | ".join(str(c) for c in row) + " |")
    return "\n".join(lines)


def sort_case_ids(case_ids: list[str], all_cases: list[Case]) -> list[str]:
    """Sort case IDs by type then alphabetical."""
    case_map = {c.id: c for c in all_cases}
    type_order = {t: i for i, t in enumerate(CASE_TYPES)}

    def sort_key(cid):
        c = case_map.get(cid)
        if c:
            return (type_order.get(c.type, 99), cid)
        return (99, cid)

    return sorted(case_ids, key=sort_key)


# ─── Table builders ───────────────────────────────────────────────────────────

def build_master_registry(cases: list[Case]) -> str:
    """§1 Registri Utama"""
    headers = ["ID", "Nama", "Tipe", "Tahun", "Sutradara/Studio", "Scene Utama", "Scene Pendukung", "Tag Teknik Inti"]

    type_order = {t: i for i, t in enumerate(CASE_TYPES)}
    sorted_cases = sorted(cases, key=lambda c: (type_order.get(c.type, 99), -int(c.year) if c.year.isdigit() else 0, c.id))

    rows = []
    for c in sorted_cases:
        key_tags = ", ".join(c.tags[:6]) if c.tags else "—"
        rows.append([
            c.id, c.name, c.type, c.year, c.director,
            c.primary_scene, c.secondary_scene, key_tags,
        ])

    return f"""## 1. Registri Utama (Master Registry)

{md_table(headers, rows)}

{TYPE_ENUM_TABLE}"""


def build_technique_tables(cases: list[Case]) -> str:
    """§2 Pemetaan teknik→kasus (6 sub-tabel)"""
    # Build reverse index: role → {technique: [case_ids]}
    index: dict[str, dict[str, list[str]]] = defaultdict(lambda: defaultdict(list))
    for c in cases:
        for role, techs in c.techniques.items():
            if role not in ROLE_LABELS:
                continue
            # creative only applies to commercial type
            if role == "creative" and c.type != "commercial":
                continue
            for t in techs:
                t_clean = t.strip()
                if t_clean:
                    index[role][t_clean].append(c.id)

    sections = []
    for role in ["narrative", "cinematography", "color", "vfx", "sound", "creative"]:
        label, owner = ROLE_LABELS[role]
        tech_map = index[role]

        if not tech_map:
            continue

        section = f"### {label} (→ {owner})\n\n"
        rows = []
        for tech_name in sorted(tech_map.keys()):
            case_ids = tech_map[tech_name]
            rows.append([tech_name, ", ".join(sort_case_ids(case_ids, cases))])

        section += md_table(["Teknik", "ID Kasus"], rows)
        sections.append(section)

    return f"""## 2. Pemetaan Teknik → Kasus

> Jalur kueri agent: pengguna menyebut suatu teknik → cek tabel ini → muat file kasus terkait → baca bedah teknik tersebut.

{chr(10).join(sections)}"""


def build_scene_mapping(cases: list[Case]) -> str:
    """§3 Pemetaan tipe scene→kasus"""
    # Collect all scene types used
    scene_index: dict[str, dict[str, list[str]]] = defaultdict(lambda: {"strong": [], "reference": []})

    for c in cases:
        for strength in ["strong", "reference"]:
            for scene in c.scene_relations.get(strength, []):
                if scene:
                    scene_index[scene][strength].append(c.id)

    # Sort scene types: known ones first, then alphabetical
    known_order = {s: i for i, s in enumerate(SCENE_TYPES)}
    sorted_scenes = sorted(
        scene_index.keys(),
        key=lambda s: (known_order.get(s, 99), s),
    )

    rows = []
    for scene in sorted_scenes:
        entry = scene_index[scene]
        strong = ", ".join(sort_case_ids(entry["strong"], cases)) if entry["strong"] else "—"
        reference = ", ".join(sort_case_ids(entry["reference"], cases)) if entry["reference"] else "—"
        rows.append([scene, strong, reference])

    return f"""## 3. Pemetaan Tipe Scene → Kasus

> Jalur kueri agent: pengguna memilih/cocok dengan suatu tipe scene → cek tabel ini → muat kasus paling relevan untuk scene tersebut.

{md_table(["Tipe Scene", "Kasus Sangat Relevan", "Kasus Referensi"], rows)}"""


def build_style_mapping(cases: list[Case]) -> str:
    """§4 Pemetaan gaya/mood→kasus"""
    style_index: dict[str, list[str]] = defaultdict(list)
    for c in cases:
        for s in c.styles:
            s_clean = s.strip()
            if s_clean:
                style_index[s_clean].append(c.id)

    if not style_index:
        return """## 4. Pemetaan Gaya/Mood → Kasus

> Belum ada data tag gaya. Tambahkan field frontmatter `styles:` pada kasus, lalu bagian ini dibuat otomatis."""

    rows = []
    for style in sorted(style_index.keys()):
        case_ids = style_index[style]
        rows.append([style, ", ".join(sort_case_ids(case_ids, cases))])

    return f"""## 4. Pemetaan Gaya/Mood → Kasus

{md_table(["Gaya/Mood", "ID Kasus"], rows)}"""


def build_role_section() -> str:
    """§5 Pemetaan dimensi peran→kasus (statis)"""
    return """## 5. Pemetaan Dimensi Peran → Kasus

> **Aturan default**: semua kasus mencakup 5 dimensi peran (Writer / DP / Art Director / VFX Supervisor / Sound Designer).
> Rekomendasi kasus spesifik ada di [§2 tabel teknik→kasus](#2-pemetaan-teknik--kasus), sudah dibagi per peran:
> - Teknik Naratif → Writer
> - Bahasa Kamera → DP
> - Arah Warna/Artistik → Art Director
> - Teknik Efek Visual → VFX Supervisor
> - Desain Suara → Sound Designer
>
> **Dimensi "sintesis kreatif iklan"**: hanya berlaku untuk tipe commercial. Tipe lain (film / short-film / experimental / animation / documentary / music-video / logo-animation) tidak ikut dimensi ini."""


def build_sop_section(case_count: int, recent_ids: list[str]) -> str:
    """§6 SOP alur pembaruan"""
    recent_str = " + ".join(recent_ids[:4]) if recent_ids else "—"
    date_str = datetime.now(timezone.utc).strftime("%Y-%m-%d")

    return f"""## 6. Alur Pembaruan (SOP)

### Menambah Kasus Baru

```
1. Agent atau pengguna menemukan karya yang layak dikoleksi
2. Agent memeriksa apakah folder cases/ sudah ada
3. Bila belum ada → konfirmasi pengoleksian
4. Agent menonton/meneliti karya → membedahnya mengikuti format _TEMPLATE.md
5. Agent membuat references/cases/<id>.md dan mengisi YAML frontmatter
6. Agent menjalankan python scripts/build_index.py --check  → validasi
7. Agent menjalankan python scripts/build_index.py --write  → INDEX.md dibuat otomatis
8. git commit + push
```

### Mengubah/Membatalkan Kasus yang Ada

```
1. Tunjukkan masalah spesifiknya (analisis teknik mana yang keliru, bagian peran mana yang tidak akurat)
2. Agent mengubah references/cases/<id>.md (isi + frontmatter)
3. Agent menjalankan python scripts/build_index.py --write
4. git commit + push
```

### Pemeriksaan Konsistensi Indeks (Otomatis)

```
python scripts/build_index.py --check
```
Skrip memeriksa otomatis:
□ Semua kasus punya YAML frontmatter yang valid
□ Field wajib lengkap (id / name / type / primary_scene)
□ Tidak ada ID kasus duplikat
□ Konsistensi penamaan teknik (nama mirip terdeteksi otomatis)
□ Konsistensi huruf besar/kecil tag gaya

---

*Dibuat otomatis pada {date_str} | build_index.py v{VERSION} | Total kasus: {case_count} ({recent_str})*"""


# ─── Assembler ────────────────────────────────────────────────────────────────

def assemble_index(cases: list[Case], recent_ids: list[str] = None) -> str:
    """Assemble the complete INDEX.md."""
    if recent_ids is None:
        recent_ids = []

    sections = [
        "# Indeks Kasus — Case Index\n",
        "> Koleksi dua jalur: karya film/televisi + iklan kreatif. Setiap kasus baru ditambahkan → file ini dibuat otomatis oleh `scripts/build_index.py`.\n"
        ">\n"
        "> **Cara memperbarui**: edit YAML frontmatter file kasus → jalankan `python scripts/build_index.py --write`.\n"
        "> **Dilarang mengedit file ini manual** — semua data berasal dari frontmatter file kasus.\n",
        "---\n",
        build_master_registry(cases),
        "---\n",
        build_technique_tables(cases),
        "---\n",
        build_scene_mapping(cases),
        "---\n",
        build_style_mapping(cases),
        "---\n",
        build_role_section(),
        "---\n",
        build_sop_section(len(cases), recent_ids),
    ]

    return "\n".join(sections)


# ─── Compiler adapters index builder ──────────────────────────────────────────

COMPILER_REQUIRED_FIELDS = [
    "id", "name", "provider", "models", "adapter_status",
    "default_channel", "supported_channels", "prompt_style",
    "capabilities", "best_for",
]


def load_all_compilers(compilers_dir: Path) -> tuple[list[dict], list[str]]:
    """Scan references/compilers/*.md and validate YAML frontmatter."""
    compilers: list[dict] = []
    errors: list[str] = []

    if not compilers_dir.exists():
        return compilers, errors

    seen_ids: set[str] = set()
    for filepath in sorted(compilers_dir.glob("*.md")):
        if filepath.name.startswith("_") or filepath.name == "INDEX.md":
            continue
        fm = parse_frontmatter(filepath)
        if not isinstance(fm, dict):
            errors.append(f"  ✗ compilers/{filepath.name}: missing valid YAML frontmatter")
            continue

        for req in COMPILER_REQUIRED_FIELDS:
            if req not in fm or fm[req] in (None, ""):
                errors.append(f"  ✗ compilers/{filepath.name}: missing required field '{req}'")

        cid = str(fm.get("id", "")).strip()
        if cid:
            if cid in seen_ids:
                errors.append(f"  ✗ Duplicate compiler ID: '{cid}'")
            seen_ids.add(cid)

        status = fm.get("adapter_status")
        if status and status not in ("measured", "doc-inferred"):
            errors.append(f"  ✗ compilers/{filepath.name}: invalid adapter_status '{status}' (expected measured | doc-inferred)")

        fm["_filename"] = filepath.name
        compilers.append(fm)

    return compilers, errors


def assemble_compilers_index(compilers: list[dict]) -> str:
    """Generate references/compilers/INDEX.md from compiler adapter frontmatter."""
    date_str = datetime.now(timezone.utc).strftime("%Y-%m-%d")

    headers = [
        "ID", "Keluarga Model", "ID Model Representatif", "Status", "Kanal Default",
        "Dialek Prompt", "Durasi", "Batas Slot Gambar", "Audio Native", "Multi-shot", "Skenario Cocok", "File Adapter",
    ]
    rows = []
    for c in sorted(compilers, key=lambda x: (0 if x.get("adapter_status") == "measured" else 1, str(x.get("id", "")))):
        caps = c.get("capabilities") or {}
        durs = caps.get("durations") or []
        if durs:
            dur_str = "/".join(f"{d}s" for d in durs)
        else:
            dur_str = f"{caps.get('min_duration', '?')}–{caps.get('max_duration', '?')}s"
        status_badge = "✅ Teruji" if c.get("adapter_status") == "measured" else "📄 Terverifikasi Dokumen"
        models = c.get("models") or []
        models_str = ", ".join(f"`{m}`" for m in models[:2]) + (f" (+{len(models)-2})" if len(models) > 2 else "")
        audio_str = "✅" if caps.get("supports_native_audio") else "❌"
        multi_str = "✅" if caps.get("supports_multi_shot") else "—"
        max_img = caps.get("max_image_refs", "—")
        rows.append([
            f"`{c['id']}`",
            c.get("name", c["id"]),
            models_str or "—",
            status_badge,
            f"`{c.get('default_channel', 'api_bundle')}`",
            c.get("prompt_style", "—"),
            dur_str,
            str(max_img),
            audio_str,
            multi_str,
            c.get("best_for", "—"),
            f"`references/compilers/{c['_filename']}`",
        ])

    ch_headers = ["ID Kanal", "Posisi", "Cara Eksekusi yang Cocok", "File Spesifikasi"]
    ch_rows = [
        ["`api_bundle`", "Paket engineering CLI / REST / SDK", "Batch terprogram (API Seedance / MAGI-2 / Kling / Wan / MiniMax / Veo)", "`references/channels/api-bundle.md`"],
        ["`studio_runbook`", "Kartu operasi studio web", "Workbench klik-di-browser (Google Flow / Jimeng Web / Kling Web / Hailuo Web)", "`references/channels/studio-runbook.md`"],
        ["`agent_handoff`", "Paket serah-terima agent eksekutor umum", "Agent dengan kemampuan baca/tulis disk lokal seperti WorkBuddy / OpenClaw / Claude Code", "`references/channels/agent-handoff.md`"],
    ]

    return "\n".join([
        "# Indeks Compiler Model — Compilers Index",
        "",
        "> File ini dibuat otomatis oleh `scripts/build_index.py --write` dari YAML frontmatter `references/compilers/<id>.md`.",
        "> **Dilarang mengedit manual** — untuk adapter model baru, cukup salin `references/compilers/_TEMPLATE.md` lalu jalankan ulang `build_index.py --write`.",
        "",
        "---",
        "",
        "## 1. Matriks Dialek Model yang Sudah Diadaptasi",
        "",
        md_table(headers, rows),
        "",
        "---",
        "",
        "## 2. Kanal Pengiriman Ortogonal (Delivery Channels)",
        "",
        md_table(ch_headers, ch_rows),
        "",
        "---",
        "",
        "## 3. Perintah Validasi Deterministik dan Ekspor",
        "",
        "```bash",
        "python scripts/validate_compilation.py --input <project-state.json>",
        "python scripts/export_html.py --input <project-state.json> --compilation <exports/compilation-preview.html>",
        "python scripts/export_handoff.py --input <project-state.json> --out-dir <exports/>",
        "```",
        "",
        "---",
        "",
        f"*Dibuat otomatis pada {date_str} | build_index.py v{VERSION} | Total adapter compiler: {len(compilers)}*",
        "",
    ])


# ─── CLI ─────────────────────────────────────────────────────────────────────

def check_deps(skill_root: Path) -> list[str]:
    """Check cross-file markdown references for dead links.

    Scans references/ for inline file references like `references/roles/dp.md`
    and verifies they exist on disk.
    """
    errors = []
    ref_pattern = re.compile(r'`(references/[^`]+\.(?:md|py|yaml|json))`')

    refs_dir = skill_root / "references"
    if not refs_dir.exists():
        return errors

    for fpath in sorted(refs_dir.rglob("*.md")):
        # Skip INDEX.md.bak
        if fpath.suffix == ".bak":
            continue
        try:
            content = fpath.read_text(encoding="utf-8")
        except Exception:
            continue

        for m in ref_pattern.finditer(content):
            ref = m.group(1)
            # Skip template placeholders like <id>.md and glob patterns like *.md
            if "<" in ref or ">" in ref or "*" in ref:
                continue
            target = skill_root / ref
            if not target.exists():
                rel = fpath.relative_to(skill_root)
                errors.append(f"  ✗ {rel}: dead link → {ref}")

    return errors


def main():
    parser = argparse.ArgumentParser(
        description="Muse Video Skill — Auto-generate INDEX.md from case file frontmatter"
    )
    parser.add_argument(
        "--check", action="store_true",
        help="Validate only (exit 1 on errors, 0 on pass)",
    )
    parser.add_argument(
        "--write", action="store_true",
        help="Validate + write INDEX.md",
    )
    parser.add_argument(
        "--diff", action="store_true",
        help="Show diff between current and generated INDEX.md without writing",
    )
    parser.add_argument(
        "--cases-dir", type=str, default=None,
        help="Path to references/cases/ directory",
    )
    parser.add_argument(
        "--output", type=str, default=None,
        help="Path to output INDEX.md (default: cases-dir/INDEX.md)",
    )
    parser.add_argument(
        "--quiet", "-q", action="store_true",
        help="Suppress non-error output",
    )
    parser.add_argument(
        "--list-scenes", action="store_true",
        help="List available scene types parsed from SKILL.md routing tree",
    )
    parser.add_argument(
        "--deps", action="store_true",
        help="Check cross-file references for dead links (implies --check)",
    )
    parser.add_argument(
        "--compilers-only", action="store_true",
        help="Only validate/write references/compilers/INDEX.md without rewriting cases/INDEX.md",
    )
    args = parser.parse_args()

    # Determine paths
    script_dir = Path(__file__).resolve().parent
    skill_root = script_dir.parent

    # --list-scenes: print scene types and exit
    if args.list_scenes:
        for s in SCENE_TYPES:
            print(s)
        return
    cases_dir = Path(args.cases_dir) if args.cases_dir else (skill_root / "references" / "cases")
    output_path = Path(args.output) if args.output else (cases_dir / "INDEX.md")

    if not cases_dir.exists():
        print(f"ERROR: Cases directory not found: {cases_dir}", file=sys.stderr)
        sys.exit(1)

    # Load
    cases = load_all_cases(cases_dir)
    if not args.quiet:
        print(f"✓ Loaded {len(cases)} cases from {cases_dir}", file=sys.stderr)

    # Validate
    errors, warnings = validate(cases)
    if warnings and not args.quiet:
        for w in warnings:
            print(w, file=sys.stderr)

    if errors:
        print(f"\n❌ {len(errors)} validation error(s):", file=sys.stderr)
        for e in errors:
            print(e, file=sys.stderr)
        sys.exit(1)

    if not args.quiet:
        print(f"✓ Validation passed (0 errors, {len(warnings)} warnings)", file=sys.stderr)

    # Validate compilers (if references/compilers/ exists)
    compilers_dir = skill_root / "references" / "compilers"
    compilers_index_path = compilers_dir / "INDEX.md"
    compilers, comp_errors = load_all_compilers(compilers_dir)
    if comp_errors:
        print(f"\n❌ {len(comp_errors)} compiler validation error(s):", file=sys.stderr)
        for e in comp_errors:
            print(e, file=sys.stderr)
        sys.exit(1)
    if compilers and not args.quiet:
        print(f"✓ Loaded {len(compilers)} compiler adapter(s) from {compilers_dir}", file=sys.stderr)

    # --deps: check cross-file references
    if args.deps:
        dep_errors = check_deps(skill_root)
        if dep_errors:
            print(f"\n❌ {len(dep_errors)} dead link(s):", file=sys.stderr)
            for e in dep_errors:
                print(e, file=sys.stderr)
            sys.exit(1)
        if not args.quiet:
            print("✓ Dependency check passed (0 dead links)", file=sys.stderr)

    # Generate
    new_index = assemble_index(cases)
    new_compilers_index = assemble_compilers_index(compilers) if compilers else ""

    # --check mode: exit here
    if args.check:
        if compilers and not compilers_index_path.exists():
            print(f"❌ Missing generated index: {compilers_index_path} (run --write)", file=sys.stderr)
            sys.exit(1)
        print("✓ All checks passed. INDEX.md would be generated successfully.", file=sys.stderr)
        return

    # --diff mode: show diff
    if args.diff:
        old_content = ""
        if output_path.exists():
            old_content = output_path.read_text(encoding="utf-8")
        diff = unified_diff(
            old_content.splitlines(keepends=True),
            new_index.splitlines(keepends=True),
            fromfile=str(output_path),
            tofile=f"{output_path} (generated)",
        )
        sys.stdout.writelines(diff)
        return

    # --write mode: write file(s)
    if args.write:
        if not args.compilers_only:
            # Backup old file if it exists
            if output_path.exists():
                backup_path = output_path.with_suffix(".md.bak")
                output_path.replace(backup_path)
                if not args.quiet:
                    print(f"  Backed up old INDEX.md → {backup_path.name}", file=sys.stderr)

            output_path.write_text(new_index, encoding="utf-8")
            if not args.quiet:
                print(f"✅ INDEX.md generated → {output_path}", file=sys.stderr)
                print(f"   {len(cases)} cases, {len(new_index.splitlines())} lines", file=sys.stderr)

        if compilers:
            compilers_index_path.write_text(new_compilers_index, encoding="utf-8")
            if not args.quiet:
                print(f"✅ compilers/INDEX.md generated → {compilers_index_path}", file=sys.stderr)
                print(f"   {len(compilers)} compiler adapter(s)", file=sys.stderr)
        return

    # Default: print to stdout
    print(new_index)


if __name__ == "__main__":
    main()
