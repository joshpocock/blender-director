# Install test from the public repo

Date 2026-12-12, one Windows 11 PC, Python 3.13. A fresh, empty temporary home folder, so nothing already installed
could help. The skill was cloned from the public repo (https://github.com/joshpocock/blender-director, commit
ac4e652), the same install the one prompt asks Claude Code to do.

| Step | Result | Seconds |
|---|---|---|
| `git clone` into `~/.claude/skills/blender-director` | ok, SKILL.md frontmatter ok | 0.7 |
| `python scripts/doctor.py` | python, ffmpeg, Pillow and Blender 5.2.1 found; bridge not listening (expected: the test does not start Blender); "READY FOR HEADLESS ONLY" | 2.3 |
| `--help` on all 6 scripts | all exit 0 | 0.6 |
| `python -m unittest discover -s tests` | 9 tests, OK | 0.2 |
| **Total, clone start to tests done** | **0 failures** | **3.9** |

Not part of this test:
- The Blender selftest render (`scripts/selftest.py`). It is the step that makes the first frames; its own timing
  is in the README ("renders its first frame in seconds").
- Pasting the prompt into Claude Code itself, so Claude's own reading and talking time is not counted.
- Installing Blender, the MCP add-on, git, uv and Blender Lab's server, and connecting them. That depends on your
  downloads and is not timed here.
