#!/usr/bin/env python3
"""Validasi struktur skill gabungan: file wajib, frontmatter, tautan lokal.

Pemakaian: validate_skill.py [folder-skill]
Keluar dengan kode 1 bila ada error.
"""
import re
import sys
from pathlib import Path

REQUIRED = [
    "SKILL.md",
    "README.md",
    "LICENSE",
    "THIRD_PARTY_NOTICES.md",
    "references/fast-track.md",
    "references/production-sequence.md",
    "references/quality-gates.md",
    "templates/ASSET_CHECKLIST.md",
    "templates/SCENE_TABLE.md",
    "modules/preproduction/MODULE.md",
    "modules/preproduction/LICENSE",
    "modules/animated-short-film/MODULE.md",
    "modules/animated-short-film/LICENSE",
    "modules/video-prompt/MODULE.md",
    "modules/video-prompt/LICENSE",
    "modules/video-prompt/bin/extract_frames.py",
    "modules/local-production/MODULE.md",
    "modules/local-production/stickman.md",
    "modules/local-production/motion-graphics.md",
    "modules/local-production/hidup-overlay.md",
    "modules/local-production/scaffold/render.py",
    "modules/local-production/scaffold/scene-spec.example.json",
    "modules/local-production/scaffold/README.md",
    "modules/local-production/render-patterns.md",
    "modules/local-production/LICENSE",
    "templates/PROJECT_BRIEF.md",
    "templates/STORYBOARD.md",
    "templates/PROMPTS.md",
    "templates/QC_CHECKLIST.md",
    "CHANGELOG.md",
    "requirements.txt",
    "docs/PANDUAN.md",
    "docs/VALIDASI.md",
    "examples/README.md",
]

LINK_RE = re.compile(r"\[[^\]]*\]\(([^)]+)\)")


def main() -> int:
    root = Path(sys.argv[1]).expanduser() if len(sys.argv) > 1 else (
        Path(__file__).resolve().parent.parent
    )
    errors = []
    for rel in REQUIRED:
        if not (root / rel).is_file():
            errors.append(f"file wajib hilang: {rel}")

    skill_md = root / "SKILL.md"
    if skill_md.is_file():
        text = skill_md.read_text(encoding="utf-8")
        if not text.startswith("---"):
            errors.append("SKILL.md tidak diawali frontmatter")
        for key in ("name:", "description:"):
            if key not in text.split("---", 2)[1]:
                errors.append(f"frontmatter SKILL.md kehilangan {key}")

    # Tautan lokal hanya dicek pada dokumen root/references/templates,
    # bukan isi modul upstream yang path-nya relatif ke modulnya.
    docs = [root / "README.md", root / "SKILL.md"]
    docs += sorted((root / "references").glob("*.md"))
    docs += sorted((root / "templates").glob("*.md"))
    docs += sorted((root / "docs").glob("*.md"))
    docs += sorted((root / "examples").glob("*.md"))
    for doc in docs:
        if not doc.is_file():
            continue
        for target in LINK_RE.findall(doc.read_text(encoding="utf-8")):
            target = target.strip().split("#", 1)[0]
            if not target or "://" in target or target.startswith("mailto:"):
                continue
            if not (doc.parent / target).exists():
                errors.append(f"tautan rusak di {doc.name}: {target}")

    if errors:
        print("VALIDASI GAGAL")
        for err in errors:
            print("-", err)
        return 1
    print(f"validasi lolos: {root}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
