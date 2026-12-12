"""Frames + voice + one-word captions (+ optional sound effects) into the finished mp4.
Needs ffmpeg on PATH and Pillow (pip install pillow).

    python scripts/assemble.py --frames frames/ --words work/words.json --voice work/vo.mp3 --out short.mp4
        [--sfx sfx.json] [--font path/to/font.ttf] [--caption-y 0.75] [--fps 24]
sfx.json = [{"file": "storm.mp3", "at": 9.5, "volume": 0.5, "length": 5.9}, ...]   (seconds)
"""
import argparse, glob, json, os, re, shutil, subprocess, sys, tempfile


def caption_spans(words, hold=0.35):
    """One caption per word: from its start until the next word starts (or hold seconds after it ends)."""
    spans = []
    for i, (w, s, e) in enumerate(words):
        nxt = words[i + 1][1] if i + 1 < len(words) else e + 0.4
        spans.append((s, min(nxt, e + hold), re.sub(r"[.,!?;:]", "", w).upper()))
    return spans


def find_font(given):
    if given:
        return given
    for p in (r"C:\Windows\Fonts\arialbd.ttf", "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
              "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"):
        if os.path.exists(p):
            return p
    return None


def main(argv=None):
    ap = argparse.ArgumentParser(description="Burn one-word captions and mix the sound into the final mp4.")
    ap.add_argument("--frames", required=True)
    ap.add_argument("--words", required=True)
    ap.add_argument("--voice", help="voice track; leave out for a silent draft")
    ap.add_argument("--out", required=True)
    ap.add_argument("--sfx")
    ap.add_argument("--font")
    ap.add_argument("--caption-y", type=float, default=0.75)
    ap.add_argument("--fps", type=int, default=24)
    a = ap.parse_args(argv)
    from PIL import Image, ImageDraw, ImageFont
    if not shutil.which("ffmpeg"):
        print("ffmpeg not found on PATH")
        return 2
    frames = sorted(glob.glob(os.path.join(a.frames, "f_*.png")))
    if not frames:
        print("no f_*.png frames in", a.frames)
        return 2
    words = json.load(open(a.words, encoding="utf-8"))
    need = int(words[-1][2] * a.fps) if words else 0
    if len(frames) < need:
        print(f"WARNING: {len(frames)} frames cover {len(frames) / a.fps:.1f} s but the words run to {words[-1][2]:.1f} s ({need} frames). Captions after that are cut.")
    spans = caption_spans(words)
    tmp = tempfile.mkdtemp(prefix="bd_", dir=os.path.dirname(os.path.abspath(a.out)) or ".")  # next to the output, not the system drive
    W, H = Image.open(frames[0]).size
    fp = find_font(a.font)
    font = ImageFont.truetype(fp, int(W * 0.11)) if fp else ImageFont.load_default()
    for n, f in enumerate(frames):
        t = n / a.fps + 0.02
        im = Image.open(f).convert("RGB")
        for s, e, w in spans:
            if s <= t < e:
                ImageDraw.Draw(im).text((W // 2, int(H * a.caption_y)), w, font=font, fill="white", anchor="mm",
                                        stroke_width=max(4, W // 108), stroke_fill="black")
                break
        im.save(os.path.join(tmp, f"c_{n + 1:04d}.jpg"), quality=95)
    dur = len(frames) / a.fps
    ins = ["-i", a.voice] if a.voice else ["-f", "lavfi", "-t", f"{dur:.3f}", "-i", "anullsrc=r=44100:cl=stereo"]
    fc, labels = [], ["[1:a]"]
    for i, s in enumerate(json.load(open(a.sfx, encoding="utf-8")) if a.sfx else []):
        ins += ["-i", s["file"]]
        trim = f"atrim=0:{s['length']}," if s.get("length") else ""
        fc.append(f"[{i + 2}:a]{trim}volume={s.get('volume', 0.5)},adelay={int(s['at'] * 1000)}:all=1[s{i}]")
        labels.append(f"[s{i}]")
    fc.append("".join(labels) + f"amix=inputs={len(labels)}:normalize=0,alimiter=limit=0.9,apad,atrim=0:{dur}[a]")
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(a.fps), "-i", os.path.join(tmp, "c_%04d.jpg")] + ins + [
        "-filter_complex", ";".join(fc), "-map", "0:v", "-map", "[a]", "-c:v", "libx264", "-crf", "17",
        "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-t", f"{dur:.3f}", a.out]
    subprocess.run(cmd, check=True)
    shutil.rmtree(tmp, ignore_errors=True)
    print(f"{a.out}: {len(frames)} frames, {dur:.1f} s")
    return 0


if __name__ == "__main__":
    sys.exit(main())
