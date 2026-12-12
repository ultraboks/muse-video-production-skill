#!/usr/bin/env python3
"""Buat struktur folder proyek video dari template skill ini.

Pemakaian: scaffold_project.py <folder-proyek>
Tidak menimpa file yang sudah ada.
"""
import shutil
import sys
from pathlib import Path

SUBDIRS = [
    "character_sheets",
    "keyframes",
    "videos",
    "audio",
    "frames",
    "output",
]


def main() -> int:
    if len(sys.argv) != 2:
        print("usage: scaffold_project.py <folder-proyek>")
        return 1
    skill_root = Path(__file__).resolve().parent.parent
    templates = skill_root / "templates"
    target = Path(sys.argv[1]).expanduser()
    target.mkdir(parents=True, exist_ok=True)
    for sub in SUBDIRS:
        (target / sub).mkdir(exist_ok=True)
    created, skipped = [], []
    for template in sorted(templates.glob("*.md")):
        dest = target / template.name
        if dest.exists():
            skipped.append(template.name)
        else:
            shutil.copyfile(template, dest)
            created.append(template.name)
    print(f"proyek: {target}")
    print("dibuat:", ", ".join(created) or "-")
    print("dilewati (sudah ada):", ", ".join(skipped) or "-")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
