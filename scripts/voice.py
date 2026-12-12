"""Make the narrator voice and its word timings with ElevenLabs (your own key). Standard library only.

    set ELEVENLABS_API_KEY=...        (Windows)   /   export ELEVENLABS_API_KEY=...   (Mac, Linux)
    python scripts/voice.py story.json --out work/                 (prints the character count, spends nothing)
    python scripts/voice.py story.json --out work/ --yes           (spends the characters after the user said yes)
Writes work/vo.mp3 and work/words.json. Uses ElevenLabs characters (about 240 to 300 for a 20 s Short; free tier
is 10,000 a month, paid plans from about $5 a month at elevenlabs.io/pricing).
"""
import argparse, base64, json, os, sys, urllib.request

DEFAULT_VOICE = "JBFqnCBsd6RMkjVDRZzb"  # a stock ElevenLabs narrator voice; pass --voice for your own


def to_words(alignment):
    words, w, st, end = [], "", None, 0.0
    for ch, s, e in zip(alignment["characters"], alignment["character_start_times_seconds"],
                        alignment["character_end_times_seconds"]):
        if ch.isspace():
            if w:
                words.append([w, round(st, 3), round(end, 3)])
            w, st = "", None
        else:
            st = s if st is None else st
            w += ch
            end = e
    if w:
        words.append([w, round(st, 3), round(end, 3)])
    return words


def main(argv=None):
    ap = argparse.ArgumentParser(description="Narrator voice + word timings via ElevenLabs.")
    ap.add_argument("story")
    ap.add_argument("--out", default="work")
    ap.add_argument("--voice", default=DEFAULT_VOICE)
    ap.add_argument("--speed", type=float, default=1.08)
    ap.add_argument("--model", default="eleven_v4")
    ap.add_argument("--yes", action="store_true", help="the user agreed to spend the characters")
    a = ap.parse_args(argv)
    key = os.environ.get("ELEVENLABS_API_KEY")
    if not key:
        print("No ELEVENLABS_API_KEY set. Record the lines yourself, or use timeline.py --even for a silent draft.")
        return 2
    story = json.load(open(a.story, encoding="utf-8"))
    text = " ".join(l["text"] for l in story["lines"])
    if not a.yes:
        print(f"This uses {len(text)} ElevenLabs characters from your account. Ask the user; rerun with --yes if they agree.")
        return 3
    body = json.dumps({"text": text, "model_id": a.model, "voice_settings": {
        "stability": 0.45, "similarity_boost": 0.75, "style": 0.3, "speed": a.speed}}).encode()
    req = urllib.request.Request(
        f"https://api.elevenlabs.io/v1/text-to-speech/{a.voice}/with-timestamps?output_format=mp3_44100_128",
        data=body, headers={"xi-api-key": key, "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=120) as r:
        data = json.load(r)
    os.makedirs(a.out, exist_ok=True)
    open(os.path.join(a.out, "vo.mp3"), "wb").write(base64.b64decode(data["audio_base64"]))
    words = to_words(data["alignment"])
    json.dump(words, open(os.path.join(a.out, "words.json"), "w"))
    print(f"{len(text)} characters, {len(words)} words, {words[-1][2]:.1f} s -> {a.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
