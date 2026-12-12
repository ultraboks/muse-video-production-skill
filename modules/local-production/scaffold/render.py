#!/usr/bin/env python3
"""Scaffold render lokal: scene spec JSON -> MP4 vertikal terverifikasi.

Pemakaian:
    python3 render.py scene-spec.json              # render penuh 720x1280
    python3 render.py scene-spec.json --preview    # 360x640, maks 20 detik
    python3 render.py scene-spec.json --estimate   # estimasi waktu saja

Format scene yang didukung starter ini:
    stickman  karakter garis berjalan/berdiri + ambient + caption
    motion    kinetic typography + kartu langkah berurutan + caption
    horror    pintu, hujan ambient, ketukan, still-lock hening

Audio: nada/bed sintesis per scene (bukan VO). Ganti dengan VO/music
CC0 proyekmu pada tahap assembly; lihat ../render-patterns.md.
Keluar: <judul>.mp4 + <judul>-contact-sheet.jpg di folder output spec.
"""
import argparse
import json
import math
import subprocess
import sys
import time
from pathlib import Path

try:
    from PIL import Image, ImageDraw, ImageFont
except ImportError:
    raise SystemExit("Pillow belum terpasang. Jalankan: pip install Pillow")

FPS = 24
# Patokan kasar hasil ukur scaffold ini di VM 1,5 CPU: ~28 ms/frame 720x1280.
MS_PER_FRAME = {720: 28, 360: 9}
FONT_CANDIDATES = [
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
]


def font(size):
    for path in FONT_CANDIDATES:
        if Path(path).exists():
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def wrap(draw, text, fnt, max_width):
    lines, current = [], ""
    for word in text.split():
        trial = (current + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_width:
            current = trial
        else:
            lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def caption(draw, text, w, h, fill=(32, 38, 44)):
    fnt = font(max(16, w // 21))
    y = h - int(h * 0.105)
    for line in wrap(draw, text, fnt, int(w * 0.86)):
        draw.text((w / 2, y), line, font=fnt, fill=fill, anchor="mm")
        y += int(w * 0.058)


def headline(draw, text, w, y_ratio=0.20, fill=(35, 42, 48)):
    fnt = font(max(20, w // 14))
    draw.text((w / 2, 0), "", font=fnt)  # warm-up untuk anchor
    lines = wrap(draw, text, fnt, int(w * 0.88))
    y = y_ratio
    for line in lines:
        draw.text((w / 2, y), line, font=fnt, fill=fill, anchor="mm")
        y += w * 0.085


def grid(draw, w, h, bg, line):
    step = max(24, w // 12)
    for x in range(0, w, step):
        draw.line([x, 0, x, h], fill=line)
    for y in range(0, h, step):
        draw.line([0, y, w, y], fill=line)


def character(draw, x, y, s, t, walking):
    """Karakter garis terkunci: rambut jabrik, kacamata kotak, hoodie."""
    ink = (35, 35, 42)
    breath = math.sin(t * 2 * math.pi / 3.5) * 3 * s
    blink = (t % 3.7) < 0.12
    walk = t * 7 if walking else 0
    swing = math.sin(walk) * 38 * s
    swing2 = math.sin(walk + math.pi) * 38 * s
    hip = (x, y - 45 * s)
    draw.line([hip, (x + swing + 20 * s, y + 150 * s)], fill=ink, width=max(3, int(9 * s)))
    draw.line([hip, (x + swing2 - 20 * s, y + 150 * s)], fill=ink, width=max(3, int(9 * s)))
    draw.rounded_rectangle([x - 72 * s, y - 185 * s + breath, x - 28 * s, y - 55 * s],
                           18 * s, outline=ink, width=max(3, int(6 * s)))
    draw.rounded_rectangle([x - 48 * s, y - 195 * s + breath, x + 48 * s, y - 45 * s],
                           24 * s, fill=(255, 255, 255), outline=ink, width=max(3, int(7 * s)))
    draw.line([x - 42 * s, y - 170 * s + breath, x - 82 * s, y - 95 * s + swing * 0.4],
              fill=ink, width=max(3, int(8 * s)))
    draw.line([x + 42 * s, y - 170 * s + breath, x + 82 * s, y - 95 * s + swing2 * 0.4],
              fill=ink, width=max(3, int(8 * s)))
    head = (x, y - 245 * s + breath)
    r = 58 * s
    draw.ellipse([head[0] - r, head[1] - r, head[0] + r, head[1] + r],
                 fill=(255, 240, 225), outline=ink, width=max(3, int(7 * s)))
    for dx in range(-45, 50, 15):
        draw.line([head[0] + dx * s, head[1] - 48 * s,
                   head[0] + (dx + 8) * s, head[1] - 78 * s],
                  fill=ink, width=max(3, int(7 * s)))
    for cx in (-27, 27):
        draw.rounded_rectangle([head[0] + (cx - 24) * s, head[1] - 18 * s,
                                head[0] + (cx + 24) * s, head[1] + 22 * s],
                               8 * s, outline=ink, width=max(2, int(5 * s)))
        if blink:
            draw.line([head[0] + (cx - 12) * s, head[1] + 2 * s,
                       head[0] + (cx + 12) * s, head[1] + 2 * s],
                      fill=ink, width=max(2, int(4 * s)))
        else:
            draw.ellipse([head[0] + cx * s - 5 * s, head[1] - 3 * s,
                          head[0] + cx * s + 5 * s, head[1] + 7 * s], fill=ink)
    draw.arc([head[0] - 22 * s, head[1] + 12 * s, head[0] + 22 * s, head[1] + 42 * s],
             15, 165, fill=ink, width=max(2, int(4 * s)))


def scene_stickman(scene, t, dur, w, h):
    img = Image.new("RGB", (w, h), (255, 253, 246))
    d = ImageDraw.Draw(img)
    grid(d, w, h, None, (238, 240, 232))
    s = w / 720
    cx = (t * 18 * s) % (w + 180 * s) - 90 * s
    d.ellipse([cx, 120 * s, cx + 150 * s, 180 * s], fill=(225, 238, 248))
    for i in range(12):
        lx = (i * 83 + t * 35) * s % w
        ly = (210 + ((i * 57 + t * 22) % 260)) * s
        d.ellipse([lx, ly, lx + 16 * s, ly + 8 * s], fill=(150, 190, 120))
    ground = h * 0.765
    d.line([0, ground, w, ground], fill=(70, 70, 75), width=max(3, int(6 * s)))
    progress = min(1.0, t / max(0.1, dur * 0.7))
    x = (0.18 + 0.5 * progress) * w
    character(d, x, h * 0.625, 1.05 * s, t, walking=progress < 1)
    headline(d, scene.get("headline", ""), w, h * 0.20)
    caption(d, scene.get("caption", ""), w, h)
    return img


def scene_motion(scene, t, dur, w, h):
    img = Image.new("RGB", (w, h), (248, 250, 247))
    d = ImageDraw.Draw(img)
    grid(d, w, h, None, (232, 238, 232))
    s = w / 720
    d.rounded_rectangle([45 * s, 55 * s, w - 45 * s, 125 * s], 18 * s,
                        fill=(255, 255, 255), outline=(45, 55, 60), width=max(2, int(4 * s)))
    for i, color in enumerate([(240, 110, 90), (245, 200, 80), (90, 180, 110)]):
        d.ellipse([(75 + i * 42) * s, 80 * s, (103 + i * 42) * s, 108 * s], fill=color)
    headline(d, scene.get("headline", ""), w, h * 0.20)
    steps = scene.get("steps", [])
    for i, label in enumerate(steps[:5]):
        p = max(0.0, min(1.0, (t - 0.4 - i * 0.45) / 0.45))
        if p <= 0:
            continue
        y = (360 + i * 120) * s
        x = (62 - (1 - p) * 80) * s
        d.rounded_rectangle([x + 8 * s, y + 8 * s, x + 508 * s, y + 92 * s],
                            20 * s, fill=(45, 55, 60))
        d.rounded_rectangle([x, y, x + 500 * s, y + 84 * s], 20 * s,
                            fill=(255, 255, 255), outline=(45, 55, 60),
                            width=max(2, int(4 * s)))
        d.text((x + 55 * s, y + 42 * s), str(i + 1), font=font(int(38 * s)),
               fill=(45, 140, 85), anchor="mm")
        d.text((x + 105 * s, y + 42 * s), label, font=font(int(34 * s)),
               fill=(35, 45, 50), anchor="lm")
        if t > 1.1 + i * 0.45:
            d.text((x + 455 * s, y + 42 * s), "✓", font=font(int(42 * s)),
                   fill=(45, 140, 85), anchor="mm")
    caption(d, scene.get("caption", ""), w, h)
    return img


def scene_horror(scene, t, dur, w, h):
    s = w / 720
    silence = t > dur * 0.66
    flicker = 0 if silence else math.sin(t * 37) * 6
    base = int(18 + max(0, flicker))
    img = Image.new("RGB", (w, h), (base, base + 3, base + 9))
    d = ImageDraw.Draw(img)
    if not silence:
        for i in range(60):
            x = (i * 47 + t * 90) * s % w
            y = (i * 91 + t * 420) * s % h
            d.line([x, y, x - 8 * s, y + 34 * s], fill=(90, 110, 130), width=2)
    d.rectangle([235 * s, 250 * s, 485 * s, 980 * s], fill=(52, 42, 38),
                outline=(105, 88, 72), width=max(3, int(8 * s)))
    for yy in (330, 560, 790):
        d.rectangle([275 * s, yy * s, 445 * s, (yy + 170) * s],
                    outline=(80, 66, 56), width=max(2, int(5 * s)))
    d.ellipse([440 * s, 610 * s, 468 * s, 638 * s], fill=(190, 160, 90))
    lamp = 70 if silence else int(210 + flicker * 4)
    d.ellipse([585 * s, 210 * s, 645 * s, 270 * s], fill=(lamp, int(lamp * 0.78), 90))
    if silence:
        d.ellipse([300 * s, 955 * s, 405 * s, 992 * s], fill=(5, 5, 8))
        d.ellipse([390 * s, 955 * s, 495 * s, 992 * s], fill=(5, 5, 8))
    headline(d, scene.get("headline", ""), w, h * 0.11, fill=(232, 226, 208))
    caption(d, scene.get("caption", ""), w, h, fill=(225, 220, 205))
    return img


RENDERERS = {"stickman": scene_stickman, "motion": scene_motion, "horror": scene_horror}
AUDIO = {  # bed sintesis per format; ganti dengan VO/CC0 proyekmu
    "stickman": "sine=frequency=392",
    "motion": "sine=frequency=440",
    "horror": "sine=frequency=55",
}


def load_spec(path):
    spec = json.loads(Path(path).read_text(encoding="utf-8"))
    scenes = spec.get("scenes") or []
    if not scenes:
        raise SystemExit("spec tidak punya scenes")
    for scene in scenes:
        if scene.get("type") not in RENDERERS:
            raise SystemExit(f"type scene tidak dikenal: {scene.get('type')!r} "
                             f"(pilihan: {', '.join(RENDERERS)})")
        scene["duration"] = float(scene.get("duration", 4))
    spec.setdefault("title", "video-lokal")
    spec.setdefault("output_dir", "output")
    return spec


def estimate(spec, width):
    total = sum(sc["duration"] for sc in spec["scenes"])
    frames = int(total * FPS)
    seconds = frames * MS_PER_FRAME[width] / 1000
    return total, frames, seconds


def render(spec, preview):
    width, height = (360, 640) if preview else (720, 1280)
    scenes = [dict(sc) for sc in spec["scenes"]]
    if preview:  # gate preview: maks 20 detik pertama
        budget, kept = 20.0, []
        for sc in scenes:
            if budget <= 0:
                break
            sc["duration"] = min(sc["duration"], budget)
            budget -= sc["duration"]
            kept.append(sc)
        scenes = kept
    total = sum(sc["duration"] for sc in scenes)
    out_dir = Path(spec["output_dir"])
    out_dir.mkdir(parents=True, exist_ok=True)
    suffix = "-preview" if preview else ""
    out = out_dir / f"{spec['title']}{suffix}.mp4"

    audio_inputs, filters, maps = [], [], ["-map", "0:v"]
    for i, sc in enumerate(scenes):
        audio_inputs += ["-f", "lavfi", "-i",
                         f"{AUDIO[sc['type']]}:duration={sc['duration']}"]
        filters.append(f"[{i + 1}:a]volume=0.05[a{i}]")
    filters.append("".join(f"[a{i}]" for i in range(len(scenes)))
                   + f"concat=n={len(scenes)}:v=0:a=1[a]")
    cmd = ["ffmpeg", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
           "-s", f"{width}x{height}", "-r", str(FPS), "-i", "-",
           *audio_inputs, "-filter_complex", ";".join(filters),
           *maps, "-map", "[a]", "-t", str(total),
           "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac",
           "-shortest", str(out)]
    started = time.time()
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE,
                            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    posters = []
    elapsed = 0.0
    for sc in scenes:
        frames = int(sc["duration"] * FPS)
        for i in range(frames):
            frame = RENDERERS[sc["type"]](sc, i / FPS, sc["duration"], width, height)
            if i == int(frames * 0.62):
                posters.append(frame.resize((270, 480)))
            proc.stdin.write(frame.tobytes())
        elapsed += sc["duration"]
    proc.stdin.close()
    if proc.wait() != 0:
        raise SystemExit("ffmpeg gagal; periksa ffmpeg terpasang dan spec valid")
    sheet = Image.new("RGB", (270 * len(posters), 480), "white")
    for i, poster in enumerate(posters):
        sheet.paste(poster, (i * 270, 0))
    sheet_path = out_dir / f"{spec['title']}{suffix}-contact-sheet.jpg"
    sheet.save(sheet_path, quality=88)
    probe = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration,size",
         "-show_entries", "stream=codec_type,width,height",
         "-of", "default=noprint_wrappers=1", str(out)],
        capture_output=True, text=True)
    print(f"selesai {time.time() - started:.1f} dtk render -> {out}")
    print(probe.stdout.strip())
    print(f"contact sheet QC: {sheet_path}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("spec", help="file scene-spec JSON")
    parser.add_argument("--preview", action="store_true",
                        help="render 360x640 maks 20 detik sebagai gate")
    parser.add_argument("--estimate", action="store_true",
                        help="cetak estimasi waktu render saja")
    args = parser.parse_args()
    spec = load_spec(args.spec)
    width = 360 if args.preview else 720
    total, frames, seconds = estimate(spec, width)
    print(f"durasi {total:.1f} dtk · {frames} frame · estimasi render "
          f"±{seconds:.0f} dtk pada {width}px")
    if not args.estimate:
        render(spec, args.preview)
    return 0


if __name__ == "__main__":
    sys.exit(main())
