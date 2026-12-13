# Blender Director

Make a 20 second 3D animated story Short for YouTube Shorts, Reels or TikTok without knowing Blender.
One Claude skill that turns one true story into a finished Short, built in Blender by Claude. It writes the story with a twist ending, checks the facts in two sources, plans one shot per
line, builds and animates a toy world out of simple shapes through the Blender connector, looks at its own
renders and fixes what's wrong, then hands you a vertical mp4 with the voice and one-word captions. Sound effects are your own files, added
through `--sfx`.
Free, MIT, no signup. Blender is free. No 3D experience needed. It runs in Claude Code (a paid Claude plan; Pro is
the cheapest that includes it), in the terminal or the Claude desktop app's Code tab, not in claude.ai in a browser. The optional narrator voice
uses your own ElevenLabs account (241 and 299 characters in the two test runs) and the skill asks before spending.
ElevenLabs' free plan does not include a commercial license; see the costs below.

**Claude never posts or uploads anything. You get an mp4 and the frames.**

[![The example Short (click to play)](examples/eddystone-poster.jpg)](examples/eddystone-preview.mp4)

The example is "The man who wished for the storm" (Eddystone lighthouse, 1703): 7 shots, 189 objects,
every one a cube, cone, cylinder, ball or flat card. 37.5 minutes from picking the story to the finished
file on one Windows PC, 27 of them rendering. Claude made it on 2026-11-14, before this skill existed; the skill
is that run's method written down, and the exact scene script is in `scenes/eddystone.py`.

**Made by the skill itself** (run logs: [Eiffel Tower](tests/outputs/eiffel/RUN.md), [Emu War](tests/outputs/emu-war/RUN.md); fresh runs from a clean copy of the skill, 2026-11-16): "The man who sold the Eiffel Tower"
(given a story, 20.6 minutes from the request to the finished mp4) and "The war Australia lost to birds" (given only the
topic, 36.5 minutes). About 20 to 40 minutes for your first Short once Blender is connected; the selftest renders its
first frame in seconds. The Emu War scene script is in `tests/outputs/emu-war/scene.py`.

[![Eiffel Tower Short](examples/eiffel-poster.jpg)](https://github.com/joshpocock/blender-director/releases/download/v1.0/eiffel-short.mp4) [![Emu War Short](examples/emu-war-poster.jpg)](https://github.com/joshpocock/blender-director/releases/download/v1.0/emu-war-short.mp4)

The full step-by-step guide (setup, prompts, what to expect, fixes): https://strideaiacademy.com/r/blender-director

## Install

Paste this into Claude Code and it does the rest.

    https://github.com/joshpocock/blender-director
    Install this skill, then run its doctor and selftest and show me the selftest frame. Then help me connect Claude to Blender.

Then type `/blender-director` and give it a topic. Tested on Windows 11; the Mac and Linux paths are untested.

It runs in Claude Code, either in the terminal or in the Code tab of the Claude desktop app. The install and the
scripts need Claude Code; it does not run in claude.ai in a browser.

Tested from the public repo on 2026-12-12: the clone into a fresh, empty home folder plus the doctor, every script's
`--help` and the unit tests took 3.9 seconds on Windows 11 ([log](tests/outputs/install/RUN.md)). Installing
Blender, the add-on and the connector comes on top and was not timed.

### By hand

    git clone https://github.com/joshpocock/blender-director.git ~/.claude/skills/blender-director

Then connect Claude to Blender: see `references/connector-setup.md`. You need Blender 5.1 or newer, the free
**MCP** add-on and MCP server from Blender Lab (https://www.blender.org/lab/mcp-server/), and one tick box most
people miss: Preferences > System > Network > Allow Online Access. The Claude Code side needs git and uv;
`references/connector-setup.md` has the official install commands and the config for Windows, Mac and Linux.

## What you need

| Thing | Why | Cost |
|---|---|---|
| Blender 5.1+ | builds and renders the scene | free |
| The MCP add-on and MCP server from Blender Lab ([blender.org/lab/mcp-server](https://www.blender.org/lab/mcp-server/)) | lets Claude drive Blender | free |
| Claude Code (terminal or the desktop app's Code tab) | writes, builds, looks, fixes | Claude Code needs a paid plan. Pro is the cheapest that includes it: $20 a month billed monthly, or $17 a month billed yearly ([claude.com/pricing](https://claude.com/pricing), checked 2026-12-12) |
| ffmpeg and Pillow | the final mp4 with captions | free |
| An ElevenLabs key | the narrator voice | optional. The test runs used 241 and 299 characters. Free plan: 10,000 credits a month, no commercial license. Starter, the cheapest plan with a commercial license: $6 a month ($1 the first month), 30,000 credits ([elevenlabs.io/pricing](https://elevenlabs.io/pricing), checked 2026-12-12). The skill asks before spending. Or record your own, or make a silent draft |

`python scripts/doctor.py` checks all of it.

## How it works

1. **The story.** Four beats: claim, doubt, boast, twist. 40 to 65 words, the last line five words or fewer.
   `check_story.py` enforces it. Facts need two sources.
2. **The voice.** ElevenLabs with word timings (`voice.py`), your own recording, or a silent draft.
3. **The shot list.** One shot per line, cut on the first word (`timeline.py`).
4. **The build.** Claude writes one scene script with the toybox kit (`kit/toybox.py`): characters that are
   cubes with eyes, hats, boats, towers, clouds, a wavy sea, rain, lightning, day to storm to dawn,
   camera moves. It rebuilds the whole scene after every change.
5. **Look, then fix.** It renders 8 to 13 stills, looks at every one, lists what's wrong and fixes it before
   the full render. `references/render-look-fix.md` lists the 13 kinds of fault found building the test shot and the example Short.
6. **Render and assemble.** Every frame, then `assemble.py` adds the captions and the voice. Sound effects are your
   own files, added through `--sfx`.

## The tools

| Script | What it does | Needs |
|---|---|---|
| `scripts/doctor.py` | checks Python, ffmpeg, Pillow, Blender | standard library |
| `scripts/check_story.py` | checks the story against the formula | standard library |
| `scripts/timeline.py` | one shot per line, in frames | standard library |
| `scripts/voice.py` | narrator voice and word timings | standard library, your ElevenLabs key |
| `scripts/assemble.py` | captions and sound into the mp4 | ffmpeg, Pillow |
| `scripts/selftest.py` | builds a small scene in headless Blender and renders 3 frames | Blender |
| `kit/toybox.py` | the building blocks, runs inside Blender | Blender |

Tests: `python -m unittest discover -s tests`.

## The fine print

- What simple shapes can't do: light beams, smoke, water spray, fire, realistic people. The skill leaves them out.
- Render time depends on your graphics card. The example took about 1.3 seconds a frame at 1080x1920 on its own, and 3.4 with other work sharing the card.
- Your key stays in your environment. Nothing is uploaded. Real people appear only from the public record.

Made by Josh Pocock. More free skills and the step-by-step page: https://strideaiacademy.com/r/blender-director
