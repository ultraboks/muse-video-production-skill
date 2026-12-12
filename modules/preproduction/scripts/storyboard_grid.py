#!/usr/bin/env python3
"""
Muse Video Skill — storyboard_grid.py
Input:  Project State JSON (stdin or --input file)
Output: Storyboard grid layout — 2×3 or 3×3 (Markdown)

Role: One job — storyboard array → grid layout. Not scripts, not formats.
Schema-driven: reads storyboard[] from Project State JSON, no scene-type logic.
"""

import json
import sys
import argparse
from datetime import datetime, timezone
from pathlib import Path

VERSION = "0.3.0"

# Grid layout configuration
GRID_CONFIG = {
    6: {"name": "2×3", "cols": 3, "rows": 2, "max_panels": 6},
    9: {"name": "3×3", "cols": 3, "rows": 3, "max_panels": 9},
}


def safe_str(val, default: str = "—") -> str:
    """Return string value or default if None/empty."""
    if val is None:
        return default
    s = str(val).strip()
    return s if s else default


def resolve(data: dict, path: str, default="—") -> str:
    """Resolve a dotted path in a nested dict."""
    keys = path.split(".")
    current = data
    for k in keys:
        if isinstance(current, dict):
            current = current.get(k)
        else:
            return default
        if current is None:
            return default
    return safe_str(current, default)


def determine_grid(panel_count: int) -> dict:
    """Determine best grid layout for the number of panels.

    Strategy:
      - ≤6 panels → 2×3 grid
      - ≤9 panels → 3×3 grid
      - >9 panels → 3×3 grid with overflow note
    """
    if panel_count <= 6:
        return GRID_CONFIG[6]
    else:
        return GRID_CONFIG[9]


def format_panel_text(panel: dict, idx: int) -> str:
    """Format a single storyboard panel as Markdown."""
    lines = []
    panel_id = panel.get("panel_id", idx + 1)
    scene_id = panel.get("scene_id", "—")

    total_panels = idx + 1  # will be replaced by caller
    lines.append(f"### [Panel {panel_id}] — Adegan {scene_id}\n")
    lines.append("| Item | Isi |")
    lines.append("|------|------|")
    lines.append(f"| **Ukuran Shot** | {safe_str(panel.get('layout'))} |")
    lines.append(f"| **Deskripsi Visual** | {safe_str(panel.get('description'))} |")
    lines.append("")

    # AI prompt
    prompt = safe_str(panel.get("prompt"), "")
    if prompt:
        lines.append("#### Prompt Generasi AI")
        lines.append("```")
        lines.append(prompt)
        lines.append("```")
        lines.append("")

    # Technical notes
    lines.append("| Item | Isi |")
    lines.append("|------|------|")
    lines.append(f"| **Catatan Kamera** | {safe_str(panel.get('camera_notes'))} |")
    lines.append(f"| **Catatan Efek Khusus** | {safe_str(panel.get('vfx_notes'))} |")

    char_ids = panel.get("character_ids", [])
    char_str = ", ".join(str(c) for c in char_ids) if char_ids else "—"
    lines.append(f"| **Karakter Terkait** | {char_str} |")

    gen_url = safe_str(panel.get("generated_url"), "—")
    lines.append(f"| **Gambar Referensi** | {gen_url} |")

    approved = panel.get("approved", False)
    status_icon = "✅ Sudah Ditinjau" if approved else "⏳ Menunggu Peninjauan"
    lines.append(f"| **Status** | {status_icon} |")
    lines.append("")

    meta = panel.get("_meta", {})
    lines.append(f"| **Versi Peninjauan** | {safe_str(meta.get('revision'), '1')} |")
    lines.append(f"| **Persetujuan Sutradara** | {safe_str(meta.get('director_approved'), 'false')} |")
    lines.append("")

    return "\n".join(lines)


def build_output(project_state: dict) -> str:
    """Build the complete storyboard grid Markdown output."""
    project = project_state.get("project", {})
    storyboard = project_state.get("storyboard", [])

    if not isinstance(storyboard, list):
        storyboard = []

    panel_count = len(storyboard)
    grid = determine_grid(panel_count)

    lines = []
    lines.append(f"# {safe_str(project.get('title'))} — Storyboard\n")
    lines.append(
        f"> **Jenis Adegan**: `{safe_str(project.get('scene_type'))}` | "
        f"**Durasi**: `{safe_str(project.get('duration_est'))}` | "
        f"**Rasio Aspek**: `{safe_str(project.get('aspect_ratio'), '16:9')}`"
    )
    lines.append(f"> **Tata Letak Grid**: {grid['name']} ({panel_count} panel)")
    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append("## Grid Visual")
    lines.append("")

    if panel_count == 0:
        lines.append("> ⚠️ Data storyboard kosong; pastikan storyboard[] dalam Project State JSON sudah diisi.")
    else:
        if panel_count > grid["max_panels"]:
            lines.append(
                f"> ⚠️ {panel_count} panel saat ini melebihi batas grid {grid['name']} ({grid['max_panels']} panel); "
                f"hanya {grid['max_panels']} panel pertama yang ditampilkan. Disarankan membaginya menjadi beberapa grid."
            )
            lines.append("")

        for i, panel in enumerate(storyboard[: grid["max_panels"]]):
            lines.append(format_panel_text(panel, i))

    # Metadata footer
    lines.append("---")
    lines.append("")
    lines.append("## Meta Informasi")
    lines.append("")
    lines.append("| Bidang | Nilai |")
    lines.append("|------|-----|")
    lines.append(f"| **Total Shot** | {panel_count} |")
    lines.append(f"| **Tata Letak Grid** | {grid['name']} |")
    lines.append(
        f"| **Waktu Pembuatan** | {datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')} |"
    )
    lines.append(f"| **Alat Pembuatan** | Muse Video Skill — storyboard_grid.py v{VERSION} |")

    return "\n".join(lines) + "\n"


def main():
    parser = argparse.ArgumentParser(
        description="Muse Video Skill — Storyboard array → grid layout (2×3 / 3×3) Markdown"
    )
    parser.add_argument(
        "--input", "-i",
        type=str,
        default=None,
        help="Path to Project State JSON file (default: stdin)",
    )
    parser.add_argument(
        "--output", "-o",
        type=str,
        default=None,
        help="Output file path (default: stdout)",
    )
    parser.add_argument(
        "--grid",
        type=str,
        choices=["2x3", "3x3", "auto"],
        default="auto",
        help="Force grid layout (default: auto-select based on panel count)",
    )
    args = parser.parse_args()

    # Load project state
    if args.input:
        with open(args.input, "r", encoding="utf-8") as f:
            project_state = json.load(f)
    else:
        project_state = json.load(sys.stdin)

    # Override grid if specified by user
    if args.grid != "auto":
        if args.grid == "2x3":
            project_state.setdefault("_grid_layout", "2×3")
        elif args.grid == "3x3":
            project_state.setdefault("_grid_layout", "3×3")

    # Build output
    output = build_output(project_state)

    # Output
    if args.output:
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(output)
        print(f"✅ Storyboard grid written to {args.output}", file=sys.stderr)
    else:
        print(output)


if __name__ == "__main__":
    main()
