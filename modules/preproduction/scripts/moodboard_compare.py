#!/usr/bin/env python3
"""
Muse Video Skill — moodboard_compare.py
Input:  2+ visual direction definitions (via Project State JSON or dedicated input)
Output: Comparison matrix — side-by-side analysis of competing visual directions

Role: One job — compare visual directions and produce a structured comparison matrix.
      Used during Phase 3 (pengembangan visual) when Director wants to evaluate multiple
      Art Director proposals before committing to one.

Schema-driven: reads visual_dev data from Project State JSON.
"""

import json
import sys
import argparse
from datetime import datetime, timezone
from pathlib import Path

VERSION = "0.3.0"


def safe_str(val, default: str = "—") -> str:
    if val is None:
        return default
    s = str(val).strip()
    return s if s else default


def compare_palettes(a: list, b: list) -> str:
    """Compare two palettes and return brief analysis."""
    a_hex = [p.get("hex", "") for p in a]
    b_hex = [p.get("hex", "") for p in b]
    overlap = set(a_hex) & set(b_hex)
    if overlap:
        return f"Berbagi {len(overlap)} warna ({', '.join(sorted(overlap))})"
    else:
        return "Palet warna sepenuhnya independen, tanpa tumpang tindih"


def similarity_assessment(a: dict, b: dict) -> str:
    """Return a qualitative similarity assessment between two visual directions."""
    reasons = []

    a_mood = safe_str(a.get("mood"), "")
    b_mood = safe_str(b.get("mood"), "")
    if a_mood and b_mood:
        # Simple keyword overlap
        a_words = set(a_mood.lower().split())
        b_words = set(b_mood.lower().split())
        common = a_words & b_words
        if len(common) >= 3:
            reasons.append(f"Nada emosi sangat tumpang tindih (kata kunci bersama: {', '.join(sorted(common))})")
        elif len(common) >= 1:
            reasons.append(f"Nada emosi sebagian tumpang tindih (kata kunci bersama: {', '.join(sorted(common))})")
        else:
            reasons.append("Nada emosi sangat berbeda")

    a_palette = a.get("palette", [])
    b_palette = b.get("palette", [])
    if a_palette and b_palette:
        reasons.append(f"Palet warna: {compare_palettes(a_palette, b_palette)}")

    a_chars = len(a.get("characters", []))
    b_chars = len(b.get("characters", []))
    if a_chars or b_chars:
        reasons.append(f"Jumlah karakter: {a_chars} vs {b_chars}")

    if not reasons:
        return "Informasi tidak cukup untuk menilai"
    return "; ".join(reasons)


def build_comparison_matrix(directions: list) -> str:
    """Build a Markdown comparison matrix for 2+ visual directions."""
    if len(directions) < 2:
        return "⚠️ Dibutuhkan setidaknya 2 arah visual untuk melakukan perbandingan."

    lines = []
    lines.append("# Matriks Perbandingan Skema Artistik\n")
    lines.append(f"> Waktu pembuatan: {datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')}")
    lines.append(f"> Jumlah skema: {len(directions)}")
    lines.append("")
    lines.append("---")
    lines.append("")

    # ── Overview table ──
    lines.append("## Ringkasan Skema\n")
    headers = ["Dimensi"] + [f"Skema {i+1}" for i in range(len(directions))]
    lines.append("| " + " | ".join(headers) + " |")
    lines.append("|" + "|".join(["------"] * len(headers)) + "|")

    compare_fields = [
        ("Nada Emosi", "mood"),
        ("Jumlah Karakter", lambda d: str(len(d.get("characters", [])))),
        ("Jumlah Warna", lambda d: str(len(d.get("palette", [])))),
        ("Jumlah Referensi Gaya", lambda d: str(len(d.get("style_refs", [])))),
        ("Jumlah Gambar Referensi", lambda d: str(len(d.get("image_refs", [])))),
        ("Persetujuan Sutradara", lambda d: "✅" if d.get("_meta", {}).get("director_approved") else "⏳"),
    ]

    for label, field in compare_fields:
        row = [f"**{label}**"]
        for d in directions:
            if callable(field):
                val = field(d)
            else:
                val = safe_str(d.get(field, ""))
            row.append(val)
        lines.append("| " + " | ".join(row) + " |")

    lines.append("")

    # ── Palette comparison ──
    lines.append("## Perbandingan Palet Warna\n")
    all_palettes = []
    for i, d in enumerate(directions):
        for p in d.get("palette", []):
            all_palettes.append({
                "Skema": f"Skema {i+1}",
                "Nama": p.get("name", "—"),
                "Nilai Warna": p.get("hex", "—"),
                "Kegunaan": p.get("usage", "—"),
            })

    if all_palettes:
        lines.append("| Skema | Nama | Nilai Warna | Kegunaan |")
        lines.append("|------|------|------|------|")
        for p in all_palettes:
            hex_val = p["Nilai Warna"]
            color_preview = f"![{hex_val}](https://singlecolorimage.com/{hex_val.lstrip('#')}/16x16)" if hex_val != "—" else ""
            lines.append(f"| {p['Skema']} | {p['Nama']} | `{hex_val}` {color_preview} | {p['Kegunaan']} |")
        lines.append("")

    # ── Style references comparison ──
    lines.append("## Perbandingan Referensi Gaya\n")
    for i, d in enumerate(directions):
        refs = d.get("style_refs", [])
        lines.append(f"### Skema {i+1}\n")
        if refs:
            for r in refs:
                lines.append(f"- **{r.get('ref_type', '—')}** — *{r.get('name', '—')}*: {r.get('description', '—')}")
        else:
            lines.append("- Tidak ada referensi gaya")
        lines.append("")

    # ── Pairwise similarity ──
    lines.append("## Analisis Kesamaan\n")
    for i in range(len(directions)):
        for j in range(i + 1, len(directions)):
            assessment = similarity_assessment(directions[i], directions[j])
            lines.append(f"**Skema {i+1} vs Skema {j+1}**: {assessment}")
    lines.append("")

    # ── Recommendation ──
    lines.append("## Arah yang Direkomendasikan\n")
    lines.append("> Berikut adalah data perbandingan objektif; keputusan akhir ditentukan oleh Director berdasarkan `director_notes.vision`.")
    lines.append("")
    lines.append("| Dimensi Penilaian | Bobot | Saran Pemilihan Skema |")
    lines.append("|----------|------|-------------|")
    criteria = [
        ("Kesesuaian Merek", "Tinggi", "Bandingkan apakah palet warna tiap skema sesuai dengan standar warna merek"),
        ("Penyampaian Emosi", "Tinggi", "Bandingkan keselarasan deskripsi mood dengan director_notes.tone"),
        ("Kelayakan", "Sedang", "Bandingkan kesesuaian kompleksitas karakter/adegan dengan constraints proyek"),
        ("Keunikan", "Sedang", "Bandingkan keragaman referensi gaya"),
        ("Biaya Iterasi", "Rendah", "Bandingkan jumlah _meta.revision"),
    ]
    for criterion, weight, note in criteria:
        lines.append(f"| {criterion} | {weight} | {note} |")
    lines.append("")

    lines.append("---")
    lines.append(f"*Generated by Muse Video Skill — moodboard_compare.py v{VERSION}*")

    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(
        description="Muse Video Skill — Compare 2+ visual directions → comparison matrix"
    )
    parser.add_argument("--input", "-i", type=str, default=None,
                        help="Path to JSON file containing an array of visual direction objects")
    parser.add_argument("--output", "-o", type=str, default=None,
                        help="Output file path (default: stdout)")
    parser.add_argument("--from-project-state", type=str, default=None,
                        help="Extract visual_dev from a full Project State JSON (single-direction mode)")
    parser.add_argument("--compare-with", type=str, default=None,
                        help="Second visual_dev JSON to compare against --from-project-state")
    args = parser.parse_args()

    directions = []

    # Mode 1: Full comparison of an array of visual directions
    if args.input:
        with open(args.input, "r", encoding="utf-8") as f:
            data = json.load(f)
        if isinstance(data, list):
            directions = data
        elif isinstance(data, dict):
            # Could be a single direction or project state
            if "visual_dev" in data:
                directions = [data.get("visual_dev", {})]
            else:
                directions = [data]

    # Mode 2: Compare two project states
    if args.from_project_state:
        with open(args.from_project_state, "r", encoding="utf-8") as f:
            ps1 = json.load(f)
        directions.append(ps1.get("visual_dev", {}))

        if args.compare_with:
            with open(args.compare_with, "r", encoding="utf-8") as f:
                ps2 = json.load(f)
            directions.append(ps2.get("visual_dev", {}))

    # Mode 3: stdin (expects array or project state)
    if not directions and not sys.stdin.isatty():
        data = json.load(sys.stdin)
        if isinstance(data, list):
            directions = data
        elif isinstance(data, dict):
            if "visual_dev" in data:
                directions = [data.get("visual_dev", {})]
            else:
                directions = [data]

    if len(directions) < 2:
        print("ERROR: Need at least 2 visual directions to compare.", file=sys.stderr)
        print("Provide --input with an array, or --from-project-state + --compare-with", file=sys.stderr)
        sys.exit(1)

    output = build_comparison_matrix(directions)

    if args.output:
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(output)
        print(f"✅ Comparison matrix → {args.output}", file=sys.stderr)
    else:
        print(output)


if __name__ == "__main__":
    main()
