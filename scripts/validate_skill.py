#!/usr/bin/env python3
"""Validasi struktur skill gabungan.

Memeriksa: file wajib, frontmatter root + modul, tautan lokal di seluruh
repo (relatif terhadap folder dokumen, termasuk di dalam modul), kata
terlarang nama personal, dan peringatan progres terjemahan (file .md
yang masih mengandung teks Mandarin/CJK).

Pemakaian: validate_skill.py [folder-skill] [--strict-cjk]
Keluar dengan kode 1 bila ada error. Peringatan CJK tidak menggagalkan
kecuali --strict-cjk dipakai.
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
    "templates/POSTING_PACKAGE.md",
    "references/model-matrix.md",
    "CHANGELOG.md",
    "requirements.txt",
    "docs/PANDUAN.md",
    "docs/VALIDASI.md",
    "examples/README.md",
    "evals/routing-cases.md",
]

# Nama personal dari adaptasi awal tidak boleh bocor ke repo publik.
FORBIDDEN = ["Baba", "钱多多", "C:\\Users\\"]
FORBIDDEN_EXEMPT = {"THIRD_PARTY_NOTICES.md", "CHANGELOG.md"}
# Dokumen kerja internal yang tidak ikut ter-push.
SKIP_FILES = {"RENCANA-INTEGRASI-BUNGRAHMAN.md"}

LINK_RE = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
CJK_RE = re.compile(r"[\u4e00-\u9fff]")


def frontmatter_keys(text):
    if not text.startswith("---"):
        return None
    parts = text.split("---", 2)
    if len(parts) < 3:
        return None
    return {line.split(":", 1)[0].strip()
             for line in parts[1].splitlines() if ":" in line}


def main() -> int:
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    strict_cjk = "--strict-cjk" in sys.argv
    root = Path(args[0]).expanduser() if args else (
        Path(__file__).resolve().parent.parent
    )
    errors, warnings = [], []

    for rel in REQUIRED:
        if not (root / rel).is_file():
            errors.append(f"file wajib hilang: {rel}")

    skill_md = root / "SKILL.md"
    if skill_md.is_file():
        keys = frontmatter_keys(skill_md.read_text(encoding="utf-8"))
        if keys is None:
            errors.append("SKILL.md tidak diawali frontmatter")
        else:
            for key in ("name", "description", "version"):
                if key not in keys:
                    errors.append(f"frontmatter SKILL.md kehilangan {key}:")

    for module_md in sorted(root.glob("modules/*/MODULE.md")):
        keys = frontmatter_keys(module_md.read_text(encoding="utf-8"))
        if keys is not None:  # modul lokal tanpa frontmatter juga sah
            for key in ("name", "description"):
                if key not in keys:
                    errors.append(
                        f"frontmatter {module_md.relative_to(root)} "
                        f"kehilangan {key}:")

    excluded_assets = []
    docs = [p for p in sorted(root.rglob("*.md"))
            if ".git" not in p.parts and p.name not in SKIP_FILES]
    cjk_files = []
    for doc in docs:
        rel = doc.relative_to(root).as_posix()
        text = doc.read_text(encoding="utf-8", errors="replace")
        if CJK_RE.search(text):
            cjk_files.append(rel)
        if doc.name not in FORBIDDEN_EXEMPT:
            for word in FORBIDDEN:
                # Kata ASCII dicek per kata utuh; pola lain (nama CJK,
                # path personal) dicek sebagai substring.
                found = (re.search(rf"\b{re.escape(word)}\b", text)
                         if word.isascii() and word.isalpha()
                         else word in text)
                if found:
                    errors.append(f"kata terlarang '{word}' di {rel}")
        for target in LINK_RE.findall(text):
            target = target.strip().split("#", 1)[0].strip("<>")
            if not target or "://" in target or target.startswith(
                    ("mailto:", "data:", "#")):
                continue
            if not (doc.parent / target).exists():
                # Gambar/galeri upstream sengaja dikecualikan dari edisi
                # ramping ini; tautan dokumen yang rusak tetap error.
                if Path(target).suffix.lower() in {
                        ".jpg", ".jpeg", ".png", ".gif", ".svg", ".webp"} \
                        or "assets/" in target or "/docs/" in target:
                    excluded_assets.append(f"{rel}: {target}")
                else:
                    errors.append(f"tautan rusak di {rel}: {target}")

    if cjk_files:
        msg = (f"{len(cjk_files)} dari {len(docs)} file .md masih "
               f"mengandung teks Mandarin (progres Issue 10)")
        (errors if strict_cjk else warnings).append(msg)

    if excluded_assets:
        warnings.append(
            f"{len(excluded_assets)} tautan gambar upstream menunjuk aset "
            "yang dikecualikan dari edisi ramping")
    for warn in warnings:
        print("PERINGATAN:", warn)
    if errors:
        print("VALIDASI GAGAL")
        for err in errors:
            print("-", err)
        return 1
    print(f"validasi lolos: {root}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
