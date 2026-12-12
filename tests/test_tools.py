import json, os, sys, unittest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "scripts"))

import check_story, timeline, voice, assemble  # noqa: E402

STORY = json.load(open(os.path.join(ROOT, "scenes", "eddystone.story.json"), encoding="utf-8"))
WORDS = json.load(open(os.path.join(ROOT, "scenes", "eddystone.words.json"), encoding="utf-8"))


class CheckStory(unittest.TestCase):
    def test_example_passes(self):
        problems, stats = check_story.check(STORY)
        self.assertEqual(problems, [])
        self.assertEqual(stats["words"], 54)
        self.assertEqual(stats["last_line_words"], 3)

    def test_long_last_line_fails(self):
        s = json.loads(json.dumps(STORY))
        s["lines"][-1]["text"] = "And in the end nobody ever saw him again."
        problems, _ = check_story.check(s)
        self.assertTrue(any("last line" in p for p in problems))

    def test_missing_beat_and_sources(self):
        s = {"lines": [{"beat": "claim", "text": "word " * 45}], "sources": []}
        problems, _ = check_story.check(s)
        self.assertTrue(any("missing beat: twist" in p for p in problems))
        self.assertTrue(any("two sources" in p for p in problems))

    def test_out_of_order(self):
        s = json.loads(json.dumps(STORY))
        s["lines"][0]["beat"], s["lines"][1]["beat"] = "doubt", "claim"
        problems, _ = check_story.check(s)
        self.assertTrue(any("order" in p for p in problems))


class Timeline(unittest.TestCase):
    def test_shots_from_real_words(self):
        shots = timeline.shots(STORY, WORDS)
        self.assertEqual(len(shots), 7)
        self.assertEqual(shots[0]["first"], 1)
        for a, b in zip(shots, shots[1:]):
            self.assertEqual(b["first"], a["last"] + 1)
        self.assertAlmostEqual(shots[-1]["last"] / 24, WORDS[-1][2] + 1.2, delta=0.1)

    def test_even_mode(self):
        shots = timeline.shots(STORY, timeline.even_words(STORY))
        self.assertEqual(len(shots), 7)
        self.assertTrue(all(s["last"] >= s["first"] for s in shots))

    def test_bad_words_raise(self):
        with self.assertRaises(ValueError):
            timeline.shots(STORY, [["Hello", 0.0, 0.5]])


class Voice(unittest.TestCase):
    def test_alignment_to_words(self):
        al = {"characters": list("So was he."), "character_start_times_seconds": [i * 0.1 for i in range(10)],
              "character_end_times_seconds": [i * 0.1 + 0.08 for i in range(10)]}
        w = voice.to_words(al)
        self.assertEqual([x[0] for x in w], ["So", "was", "he."])
        self.assertEqual(w[0][1], 0.0)


class Captions(unittest.TestCase):
    def test_spans_strip_punctuation_and_never_overlap(self):
        sp = assemble.caption_spans(WORDS)
        self.assertEqual(sp[1][2], "1698")
        for a, b in zip(sp, sp[1:]):
            self.assertLessEqual(a[1], b[0] + 1e-9)


if __name__ == "__main__":
    unittest.main()
