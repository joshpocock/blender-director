"""Check a story.json against the four-beat formula. Standard library only.

    python scripts/check_story.py story.json
Exit code 0 = passes, 1 = fix the listed problems.
"""
import argparse, json, re, sys

BEATS = ("claim", "doubt", "boast", "twist")
WORDS_MIN, WORDS_MAX, LAST_MAX, LINE_MAX = 40, 65, 5, 18
WPS = 2.4  # spoken words per second: two real runs with the default voice measured 2.3 to 2.8


def words(text):
    return re.findall(r"[A-Za-z0-9']+", text)


def check(story):
    problems = []
    lines = story.get("lines") or []
    if not lines:
        return ["no lines"], {}
    total = sum(len(words(l.get("text", ""))) for l in lines)
    beats = [l.get("beat", "") for l in lines]
    for b in BEATS:
        if b not in beats:
            problems.append(f"missing beat: {b}")
    order = [BEATS.index(b) for b in beats if b in BEATS]
    if order != sorted(order):
        problems.append("beats out of order (claim, doubt, boast, twist)")
    if total < WORDS_MIN:
        problems.append(f"too short: {total} words (min {WORDS_MIN})")
    if total > WORDS_MAX:
        problems.append(f"too long: {total} words (max {WORDS_MAX})")
    last = len(words(lines[-1].get("text", "")))
    if last > LAST_MAX:
        problems.append(f"last line has {last} words; the twist lands harder at {LAST_MAX} or fewer")
    for i, l in enumerate(lines, 1):
        n = len(words(l.get("text", "")))
        if n > LINE_MAX:
            problems.append(f"line {i} has {n} words; split it so each line is one picture")
    if len(story.get("sources") or []) < 2:
        problems.append("fewer than two sources listed")
    if "—" in json.dumps(story, ensure_ascii=False):
        problems.append("contains an em dash")
    stats = {"words": total, "lines": len(lines), "seconds_est": round(total / WPS, 1), "last_line_words": last}
    return problems, stats


def main(argv=None):
    ap = argparse.ArgumentParser(description="Check a story.json against the four-beat twist formula.")
    ap.add_argument("story", help="path to story.json")
    a = ap.parse_args(argv)
    with open(a.story, encoding="utf-8") as f:
        story = json.load(f)
    problems, stats = check(story)
    print(json.dumps(stats))
    for p in problems:
        print("FIX:", p)
    print("PASS" if not problems else f"{len(problems)} problem(s)")
    return 0 if not problems else 1


if __name__ == "__main__":
    sys.exit(main())
