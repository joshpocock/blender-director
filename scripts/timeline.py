"""Turn a story and its word timings into one shot per line, in frames. Standard library only.

    python scripts/timeline.py story.json --words work/words.json      # from real voice timings
    python scripts/timeline.py story.json --even                       # silent draft, even pacing
words.json = [["In", 0.0, 0.151], ["1698,", 0.209, 1.231], ...]  (word, start s, end s)
"""
import argparse, json, re, sys


def norm(w):
    return re.sub(r"[^a-z0-9']", "", w.lower())


def even_words(story, wps=2.8, gap=0.35):
    out, t = [], 0.0
    for line in story["lines"]:
        for w in line["text"].split():
            d = 1.0 / wps
            out.append([w, round(t, 3), round(t + d * 0.9, 3)])
            t += d
        t += gap
    return out


def shots(story, words, fps=24, tail=1.2):
    """First frame of each shot = first word of its line. The last shot holds `tail` seconds."""
    flat = [norm(w[0]) for w in words]
    i, starts = 0, []
    for line in story["lines"]:
        first = norm(line["text"].split()[0])
        while i < len(flat) and flat[i] != first:
            i += 1
        if i >= len(flat):
            raise ValueError(f"could not find the start of line: {line['text']!r}")
        starts.append(words[i][1])
        i += len(line["text"].split())
    end_s = words[-1][2] + tail
    out = []
    for n, (line, s) in enumerate(zip(story["lines"], starts)):
        e = starts[n + 1] if n + 1 < len(starts) else end_s
        f0 = 1 if n == 0 else int(round(s * fps)) + 1
        f1 = int(round(e * fps))
        out.append({"shot": n + 1, "beat": line.get("beat"), "text": line["text"], "first": f0, "last": f1,
                    "seconds": round((f1 - f0 + 1) / fps, 2)})
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description="One shot per story line, timed in frames.")
    ap.add_argument("story")
    ap.add_argument("--words", help="words.json from voice.py or your own timings")
    ap.add_argument("--even", action="store_true", help="no voice yet: even pacing")
    ap.add_argument("--fps", type=int, default=24)
    ap.add_argument("--out", help="write shots.json here")
    ap.add_argument("--words-out", help="with --even: write the even word timings here (for a silent draft mp4)")
    a = ap.parse_args(argv)
    story = json.load(open(a.story, encoding="utf-8"))
    if a.words:
        words = json.load(open(a.words, encoding="utf-8"))
    elif a.even:
        words = even_words(story)
        if a.words_out:
            json.dump(words, open(a.words_out, "w", encoding="utf-8"))
    else:
        ap.error("give --words or --even")
    result = shots(story, words, a.fps)
    text = json.dumps(result, indent=1)
    if a.out:
        open(a.out, "w", encoding="utf-8").write(text)
    print(text)
    print(f"total frames: {result[-1]['last']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
