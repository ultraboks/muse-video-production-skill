#!/usr/bin/env python3
"""
Muse Video Skill — validate_compilation.py
Deterministic dry-run validator for Phase 7.5 model_compilation outputs.

Checks:
  1. model_compilation & shots[] presence
  2. Target compiler capability contract (loaded from references/compilers/*.md YAML frontmatter):
     - duration range / discrete duration list
     - resolution & aspect_ratio support
     - reference image slot ceiling (max_image_refs)
     - native audio conflict (audio_gen.route == "native" vs supports_native_audio)
  3. Asset registry & local disk existence for every referenced image/video/audio
  4. Execution payload presence + JSON validity (for http_json or --extra-body '{...}')
  5. Subtitle binding integrity (model_compilation.subtitles[].panel_id)
  6. Quality gate (INSUFFICIENT shots block unless --allow-insufficient)

Usage:
  python scripts/validate_compilation.py --input projects/guangdong-slipper/project-state.json
  python scripts/validate_compilation.py --input state.json --project-root "D:/my/project"
  python scripts/validate_compilation.py --input state.json --json

Exit codes:
  0 — PASS (0 hard errors; may include warnings)
  1 — FAIL (1+ hard errors or INSUFFICIENT shots)
  2 — FATAL (missing file / invalid JSON)
"""

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Optional

try:
    import yaml
except ImportError:
    raise SystemExit("PyYAML belum terpasang. Jalankan: pip install -r requirements.txt")

VERSION = "0.1.0"


# ─── Frontmatter & compiler spec loader ───────────────────────────────────────

def parse_frontmatter(filepath: Path) -> Optional[dict]:
    """Parse leading YAML frontmatter from a compiler markdown file."""
    content = filepath.read_text(encoding="utf-8")
    if not content.startswith("---"):
        return None
    nl = content.find("\n")
    if nl == -1:
        return None
    rest = content[nl + 1 :]
    m = re.search(r"(?m)^---\s*$", rest)
    if not m:
        return None
    try:
        return yaml.safe_load(rest[: m.start()])
    except yaml.YAMLError:
        return None


def load_compiler_specs(skill_root: Path) -> list[dict]:
    """Load all compiler YAML specs from references/compilers/*.md."""
    comp_dir = skill_root / "references" / "compilers"
    specs = []
    if not comp_dir.exists():
        return specs
    for fp in sorted(comp_dir.glob("*.md")):
        if fp.name.startswith("_") or fp.name == "INDEX.md":
            continue
        fm = parse_frontmatter(fp)
        if isinstance(fm, dict) and fm.get("id"):
            fm["_file"] = str(fp.relative_to(skill_root)).replace("\\", "/")
            specs.append(fm)
    return specs


def match_compiler_spec(specs: list[dict], target_model: str, provider: str = "") -> Optional[dict]:
    """Match a compiler spec by provider id, compiler id, or model id substring."""
    tm_low = (target_model or "").strip().lower()
    prov_low = (provider or "").strip().lower()

    # 1. Exact match on compiler id or model list
    for sp in specs:
        if prov_low and (sp.get("id", "").lower() == prov_low or sp.get("provider", "").lower() == prov_low):
            if not tm_low or any(m.lower() == tm_low for m in (sp.get("models") or [])):
                return sp
        for m in sp.get("models") or []:
            if m.lower() == tm_low:
                return sp

    # 2. Match on compiler id / provider alone
    for sp in specs:
        if prov_low and (sp.get("id", "").lower() == prov_low or sp.get("provider", "").lower() == prov_low):
            return sp
        if tm_low and sp.get("id", "").lower() == tm_low:
            return sp

    # 3. Fuzzy keyword match on target_model
    keyword_map = [
        ("seedance", "seedance"),
        ("magi", "sand-magi2"),
        ("sand", "sand-magi2"),
        ("kling", "kling"),
        ("wan", "alibaba-wan"),
        ("hailuo", "minimax-hailuo"),
        ("minimax", "minimax-hailuo"),
        ("s2v-01", "minimax-hailuo"),
        ("veo", "google-flow-veo"),
        ("flow", "google-flow-veo"),
        ("workbuddy", "generic-agent"),
        ("generic", "generic-agent"),
    ]
    for kw, cid in keyword_map:
        if kw in tm_low:
            for sp in specs:
                if sp.get("id") == cid:
                    return sp
    return None


# ─── Path resolution ──────────────────────────────────────────────────────────

def resolve_local_asset(raw_path: str, input_dir: Path, skill_root: Path, project_root: Optional[Path] = None) -> tuple[Path, bool]:
    """Resolve a registry local_path to a real filesystem path if possible."""
    p = Path(raw_path)
    if p.is_absolute():
        return p, p.exists()

    candidates = []
    if project_root:
        candidates.append(project_root / p)
    candidates.append(input_dir / p)
    candidates.append(skill_root / p)
    candidates.append(Path.cwd() / p)

    for c in candidates:
        if c.exists():
            return c.resolve(), True

    fallback = (project_root or skill_root) / p
    return fallback.resolve(), False


# ─── JSON payload helpers ─────────────────────────────────────────────────────

def extract_extra_body_json(cmd: str) -> Optional[str]:
    """Extract JSON string after --extra-body '...' or --extra-body \"...\" if present."""
    if "--extra-body" not in cmd:
        return None
    m = re.search(r"--extra-body\s+'([\s\S]*?)'(?:\s+--|\s+\"|\s*$)", cmd)
    if m:
        return m.group(1)
    m2 = re.search(r'--extra-body\s+"(\{[\s\S]*?\})"(?:\s+--|\s*$)', cmd)
    if m2:
        return m2.group(1).replace('\\"', '"')
    return None


# ─── Core validation ──────────────────────────────────────────────────────────

def validate_compilation(
    state: dict,
    input_path: Path,
    skill_root: Path,
    project_root: Optional[Path] = None,
    allow_insufficient: bool = False,
) -> dict:
    """Validate model_compilation in Project State. Returns structured report dict."""
    errors: list[str] = []
    warnings: list[str] = []
    info: list[str] = []

    mc = state.get("model_compilation")
    if not isinstance(mc, dict) or not mc:
        return {
            "passed": False,
            "target_model": "—",
            "matched_compiler": None,
            "errors": ["model_compilation tidak ada atau kosong (kompilasi Phase 7.5 belum dijalankan)"],
            "warnings": [],
            "info": [],
        }

    meta = mc.get("_meta") if isinstance(mc.get("_meta"), dict) else {}
    target_model = mc.get("target_model") or meta.get("target_model") or ""
    provider = mc.get("provider") or meta.get("provider") or ""
    delivery_channel = mc.get("delivery_channel") or meta.get("delivery_channel") or ""
    shots = mc.get("shots")

    if not target_model:
        errors.append("model_compilation.target_model kosong")

    if not isinstance(shots, list) or len(shots) == 0:
        errors.append("model_compilation.shots kosong (butuh minimal 1 shot hasil kompilasi)")
        shots = []

    # Resolve project root from state if not passed on CLI
    if project_root is None and mc.get("project_root"):
        pr = Path(mc["project_root"])
        if pr.exists():
            project_root = pr

    # Load compiler spec
    specs = load_compiler_specs(skill_root)
    spec = match_compiler_spec(specs, target_model, provider)
    caps = (spec or {}).get("capabilities") or {}
    if spec:
        info.append(f"Adaptor cocok: {spec['id']} ({spec.get('name')} | status: {spec.get('adapter_status', 'unknown')})")
        if spec.get("adapter_status") != "measured":
            warnings.append(f"Adaptor {spec['id']} saat ini berstatus {spec.get('adapter_status')} (terverifikasi dari dokumentasi, belum teruji), disarankan uji coba shot pertama dengan biaya minimum")
    else:
        warnings.append(f"Adaptor terdaftar untuk '{target_model}' tidak ditemukan di references/compilers/, hanya menjalankan validasi umum")

    # Channel compatibility check
    if spec and delivery_channel:
        supported_ch = spec.get("supported_channels") or []
        if supported_ch and delivery_channel not in supported_ch:
            warnings.append(
                f"delivery_channel='{delivery_channel}' tidak ada dalam daftar dukungan {spec['id']} {supported_ch}"
            )

    # Native audio route conflict check
    audio_route = ((state.get("audio_gen") or {}).get("route")) or ""
    if audio_route == "native" and spec and caps.get("supports_native_audio") is False:
        warnings.append(
            f"Konflik jalur audio: audio_gen.route='native', tetapi adaptor tujuan {spec['id']} tidak mendukung sinkronisasi audio-visual native → disarankan beralih ke external (musik/voice-over eksternal)"
        )

    # Aspect ratio check
    aspect_ratio = ((state.get("project") or {}).get("aspect_ratio")) or ""
    if aspect_ratio and caps.get("aspect_ratios"):
        allowed_ratios = [str(r).lower() for r in caps["aspect_ratios"]]
        if aspect_ratio.lower() not in allowed_ratios:
            warnings.append(
                f"project.aspect_ratio='{aspect_ratio}' tidak termasuk rasio yang didukung {spec['id']} {caps['aspect_ratios']} (disarankan kembali ke 16:9 dan crop di pascaproduksi)"
            )

    # Registry resolution (top-level authoritative, fallback legacy)
    registry = state.get("file_registry")
    if not isinstance(registry, dict) or not registry:
        registry = mc.get("file_registry") if isinstance(mc.get("file_registry"), dict) else {}

    input_dir = input_path.resolve().parent

    # Model-specific tight rules (e.g., Seedance 2.0 5-slot cap vs 2.5 30-slot)
    is_seedance_20 = "seedance-2-0" in target_model.lower()
    max_img_refs = 5 if is_seedance_20 else caps.get("max_image_refs")
    min_dur = caps.get("min_duration")
    max_dur = 12 if is_seedance_20 else caps.get("max_duration")
    discrete_durs = caps.get("durations") or []
    allowed_res = caps.get("resolutions") or []
    allowed_res_low = [str(r).lower() for r in allowed_res]

    # Per-shot checks
    shot_panel_ids = set()
    checked_paths: dict[str, bool] = {}

    for idx, shot in enumerate(shots):
        if not isinstance(shot, dict):
            errors.append(f"shots[{idx}] bukan objek")
            continue
        sid = shot.get("shot_id") or f"shots[{idx}]"

        # Panel IDs tracking
        if shot.get("panel_id") is not None:
            shot_panel_ids.add(shot.get("panel_id"))
        for pid in (shot.get("panel_ids") or []):
            shot_panel_ids.add(pid)

        # Prompt presence
        prompt = (shot.get("compiled_prompt") or "").strip()
        if not prompt:
            errors.append(f"{sid}: compiled_prompt kosong")

        # Duration validation
        dur = shot.get("duration")
        if dur is not None:
            try:
                dur_val = float(dur)
                if discrete_durs:
                    if dur_val not in [float(x) for x in discrete_durs]:
                        errors.append(f"{sid}: duration={dur}s tidak termasuk durasi diskret yang diizinkan {spec['id']} {discrete_durs}")
                else:
                    if min_dur is not None and dur_val < float(min_dur):
                        errors.append(f"{sid}: duration={dur}s lebih kecil dari batas bawah {spec['id']} {min_dur}s")
                    if max_dur is not None and dur_val > float(max_dur):
                        errors.append(f"{sid}: duration={dur}s melebihi batas atas {spec['id']} {max_dur}s")
            except (TypeError, ValueError):
                errors.append(f"{sid}: duration={dur!r} bukan angka")

        # Resolution validation
        res = shot.get("resolution")
        if res and allowed_res:
            if str(res).lower() not in allowed_res_low:
                errors.append(f"{sid}: resolution='{res}' tidak ada dalam daftar dukungan {spec['id']} {allowed_res}")
            elif str(res) not in [str(r) for r in allowed_res]:
                warnings.append(f"{sid}: kapitalisasi resolution='{res}' tidak sesuai standar {allowed_res}, disarankan mengikuti standar kapitalisasi antarmuka")

        # MiniMax 1080P duration lock heuristic
        if spec and spec.get("id") == "minimax-hailuo" and res and str(res).lower() == "1080p":
            try:
                if dur is not None and float(dur) > 6:
                    errors.append(f"{sid}: MiniMax Hailuo 1080P hanya mendukung 6s (saat ini {dur}s); jika butuh 10s, beralihlah ke 768P")
            except (TypeError, ValueError):
                pass

        # Asset / multimodal_refs checks
        mr = shot.get("multimodal_refs") or {}
        img_refs = mr.get("image_refs") if isinstance(mr.get("image_refs"), list) else []
        ff = mr.get("first_frame_ref")
        lf = mr.get("last_frame_ref")

        # Count image slots (for Seedance 2.0 first_frame counts toward 5-slot budget; for others check image_refs)
        total_ref_count = len(img_refs) + (1 if (ff and is_seedance_20) else 0)
        if max_img_refs is not None and total_ref_count > int(max_img_refs):
            errors.append(
                f"{sid}: jumlah gambar referensi ({total_ref_count}) melebihi batas atas {spec['id'] if spec else target_model} ({max_img_refs})"
            )

        if lf and spec and caps.get("supports_last_frame") is False:
            warnings.append(f"{sid}: menentukan last_frame_ref='{lf}', tetapi {spec['id']} tidak mendukung kontrol frame terakhir")

        # Validate every registry key + local file existence
        ref_keys = []
        if ff:
            ref_keys.append(("first_frame_ref", ff))
        if lf:
            ref_keys.append(("last_frame_ref", lf))
        for r in img_refs:
            ref_keys.append(("image_ref", r))
        for oa in (shot.get("ordered_assets") or []):
            if isinstance(oa, dict) and oa.get("registry_key"):
                ref_keys.append(("ordered_asset", oa["registry_key"]))

        seen_keys = set()
        for label, key in ref_keys:
            if not key or key in seen_keys:
                continue
            seen_keys.add(key)
            entry = registry.get(str(key))
            if not isinstance(entry, dict):
                errors.append(f"{sid}: {label}='{key}' belum terdaftar di file_registry")
                continue
            lp = entry.get("local_path")
            if lp:
                if lp not in checked_paths:
                    resolved, exists = resolve_local_asset(lp, input_dir, skill_root, project_root)
                    checked_paths[lp] = exists
                    if not exists:
                        warnings.append(f"{sid}: file lokal aset referensi '{key}' tidak ada → {resolved}")

        # Execution payload checks (dual-read: execution.command_or_payload -> arkcli_command)
        exec_obj = shot.get("execution") if isinstance(shot.get("execution"), dict) else {}
        cmd_or_payload = (exec_obj.get("command_or_payload") or shot.get("arkcli_command") or "").strip()
        exec_fmt = exec_obj.get("format") or ("cli" if shot.get("arkcli_command") else "")

        if not cmd_or_payload:
            warnings.append(f"{sid}: tidak ada execution.command_or_payload (atau arkcli_command versi lama)")
        else:
            # Windows arkcli @file bug guard
            if "arkcli" in cmd_or_payload and re.search(r"--input\s+['\"]?@", cmd_or_payload):
                errors.append(f"{sid}: terdeteksi sintaks arkcli '--input @file-lokal' yang dilarang (bug parsing path Windows)")

            # JSON validation for http_json or --extra-body
            if exec_fmt == "http_json":
                try:
                    json.loads(cmd_or_payload)
                except json.JSONDecodeError as e:
                    errors.append(f"{sid}: sintaks JSON execution.command_or_payload tidak valid ({e})")
            else:
                eb = extract_extra_body_json(cmd_or_payload)
                if eb is not None:
                    try:
                        json.loads(eb)
                    except json.JSONDecodeError as e:
                        errors.append(f"{sid}: sintaks JSON --extra-body tidak valid ({e})")

        # Quality flag check
        q_overall = ((shot.get("_quality") or {}).get("overall")) or ""
        if q_overall == "INSUFFICIENT":
            msg = f"{sid}: penanda kualitas INSUFFICIENT (harus berhenti dan dikonfirmasi pengguna)"
            if allow_insufficient:
                warnings.append(msg)
            else:
                errors.append(msg)

    # Subtitle orphan check
    mc_subs = mc.get("subtitles")
    if isinstance(mc_subs, list):
        for sub in mc_subs:
            if not isinstance(sub, dict):
                continue
            pid = sub.get("panel_id")
            if pid is not None and shot_panel_ids and pid not in shot_panel_ids:
                warnings.append(
                    f"Subtitle {sub.get('subtitle_id', '?')} terpasang pada panel_id={pid} yang tidak memiliki shot terkait di shots[] (subtitle yatim)"
                )

    info.append(f"Total {len(shots)} shot divalidasi, {len(checked_paths)} path aset referensi lokal diperiksa")
    passed = len(errors) == 0

    return {
        "passed": passed,
        "target_model": target_model or "—",
        "matched_compiler": spec["id"] if spec else None,
        "delivery_channel": delivery_channel or "legacy",
        "errors": errors,
        "warnings": warnings,
        "info": info,
    }


def format_report(report: dict) -> str:
    status = "✅ PASS — Validasi dry-run kompilasi lolos" if report["passed"] else "❌ FAIL — Validasi dry-run kompilasi tidak lolos"
    lines = [
        status,
        "━" * 60,
        f"  Model tujuan: {report['target_model']}  |  Saluran: {report.get('delivery_channel', '—')}",
    ]
    for e in report["errors"]:
        lines.append(f"  ✗ {e}")
    for w in report["warnings"]:
        lines.append(f"  ⚠  {w}")
    for i in report["info"]:
        lines.append(f"  ℹ  {i}")
    lines.append("━" * 60)
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(
        description="Muse Video Skill — Deterministic Phase 7.5 compilation validator"
    )
    parser.add_argument("--input", "-i", required=True, help="Path to Project State JSON")
    parser.add_argument("--project-root", type=str, default=None, help="Optional project root directory for local asset path resolution")
    parser.add_argument("--allow-insufficient", action="store_true", help="Treat INSUFFICIENT quality shots as warnings instead of blocking errors")
    parser.add_argument("--json", action="store_true", help="Output JSON report")
    args = parser.parse_args()

    input_path = Path(args.input)
    if not input_path.exists():
        print(f"FATAL: File not found: {input_path}", file=sys.stderr)
        sys.exit(2)

    try:
        state = json.loads(input_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        print(f"FATAL: Invalid JSON in {input_path}: {e}", file=sys.stderr)
        sys.exit(2)

    skill_root = Path(__file__).resolve().parent.parent
    project_root = Path(args.project_root) if args.project_root else None

    report = validate_compilation(
        state=state,
        input_path=input_path,
        skill_root=skill_root,
        project_root=project_root,
        allow_insufficient=args.allow_insufficient,
    )

    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        print(format_report(report))

    sys.exit(0 if report["passed"] else 1)


if __name__ == "__main__":
    main()
