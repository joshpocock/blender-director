---
name: blender-director
description: Turns one true story into a finished 20 second 3D animated Short (vertical mp4 with voice, one-word captions and optional sound effects), built by Claude driving Blender through the Blender connector, in a toy look made of simple shapes. Finds a true story with a twist (or takes yours) in a four-beat formula, checks the facts in two sources, picks the objects, plans one shot per line, builds and animates the scene, renders a few frames and fixes what it sees before the full render, then assembles the video. Use when someone says "make a 3D Short", "make an animated Short in Blender", "Blender Director", "turn this story into a 3D Short", "make a toy 3D video", "Claude and Blender Short", or "run the Blender Director selftest".
---

# Blender Director

Type `/blender-director` (or say "make a 3D Short about ..."). One true story in, one finished 3D animated Short out, built in Blender by Claude. Claude never
posts or uploads anything. You get an mp4 and the frames.

The tools actually run: `scripts/check_story.py` and `scripts/timeline.py` are plain Python
(standard library). `scripts/voice.py` uses your own ElevenLabs key if you have one. `scripts/assemble.py`
needs ffmpeg and Pillow. `kit/toybox.py` runs inside Blender. Run `python scripts/doctor.py` first.

## Steps

1. **Doctor.** `python scripts/doctor.py`. It checks Python, ffmpeg, Pillow and Blender. Then check the
   connector: ask Blender what is in the scene. If it does not answer, walk the user through
   `references/connector-setup.md` (the usual snag: Blender refuses to start the bridge until
   Preferences > System > Network > Allow Online Access is ticked). No connector? Use the headless
   route in that file instead.
2. **The story.** Ask for a topic or offer three true stories with a twist ending and let the user pick.
   Write it in the four beats from `references/story-formula.md` (claim, doubt, boast, twist), 40 to 65
   words, last line 5 words or fewer. Check every fact in two independent sources and list them.
   Save `story.json` and run `python scripts/check_story.py story.json`. Fix until it passes.
3. **The voice.** Either ElevenLabs (the user's key in `ELEVENLABS_API_KEY`): run
   `python scripts/voice.py story.json --out work/` first, which spends nothing and prints the character count;
   tell the user that number and only rerun with `--yes` after they say yes. Or the user records the lines and
   gives word timings. Or a free silent draft: `python scripts/timeline.py story.json --even --words-out work/words.json`.
4. **The shot list.** `python scripts/timeline.py story.json --words work/words.json --out work/shots.json` gives one shot per
   line with its first and last frame. Write what you see and what the camera does for each shot.
   Show the user the shot list before building.
5. **Pick the objects.** List every noun the story needs and turn each into simple shapes with
   `references/prop-recipes.md`; write `cast.json` (name, recipe, which shots) and show the user before building.
6. **Build.** Load `kit/toybox.py` into Blender through the connector (the load line is at the top of the
   file). Each connector call starts with a fresh namespace, so put the load line at the top of EVERY call that
   uses the kit. Set `sc.frame_end` to the last frame in `shots.json` and write ONE scene script with it, following `references/look-rules.md`. Rebuild the whole
   scene from that script after every change; never patch by hand. `scenes/eddystone.py` is a full
   worked example written before the kit (self-contained); `scenes/eiffel-kit.py` is one made with the kit
   (and `tests/outputs/emu-war/scene.py` has a running animal and a story with several sets).
   Words on a sign or building (SOLD, POLICE) may be Blender text objects: keep them to one or two words. Return only small dicts from Blender, never print the scene.
7. **Look, then fix.** `check_frames([...], folder)` renders 8 to 13 stills at half size. Open every one
   and list what is wrong before touching anything (the usual faults are in
   `references/render-look-fix.md`). Fix in the script, rebuild, look again. Two or three passes.
8. **Render.** `render_all(folder)` renders every frame without freezing Blender and writes `DONE.txt`
   when finished. Before you call it, tell the user the frame count and an estimate: the check stills are half size, so a full frame takes
   about twice as long, and more objects means slower frames. Measured on an RTX 5070: 153 objects, 1 s a frame,
   7 minutes for 18 s; 869 objects, 2.4 s a frame, 23 minutes for 24 s. Safest: time one full-size frame first.
   Then stop and wait for the user's yes. Only call `render_all` after they say yes; if they say no or want changes,
   go back to step 7.
9. **Assemble.** `python scripts/assemble.py --frames <folder> --words work/words.json --voice work/vo.mp3
   --out short.mp4` burns one-word captions and mixes the voice (and any sound files in `--sfx`). Leave out
   `--voice` for a silent draft.
10. **Hand back** the mp4 with a short honest list of what still looks weak.

## Hard rules

- Simple shapes only. No downloaded models, no AI image or video generation. The style hides the simplicity.
- Facts in two sources or they do not go in the voice. Real people only from the public record.
- Always look at rendered frames before saying something looks right. A script that runs is not a picture that works.
- Never start a full render without telling the user how long it will take.
- Never start a full render without the user's yes. Tell them the frame count and the estimate, then wait.
- Nothing is posted, uploaded or shared. Keys stay in the user's environment, never in files.
- Never spend anything (ElevenLabs characters, a paid render service) without the user's yes for that exact run.
- Work in a new Blender file: the kit's `new_scene()` clears the open scene and its unused data.
- No beams, smoke, water spray or realistic people: simple shapes fail there (`render-look-fix.md`).

## Limits (say these plainly when asked)

- It makes 15 to 30 second toy-look Shorts from simple shapes. Not realistic people, water, smoke or glowing beams.
- The connector lets Claude run Python inside Blender. Only use it with Blender files you can afford to lose.
- The full render keeps the graphics card busy for about 7 to 30 minutes depending on the card and the length.
- Tested on Windows 11 with Blender 5.2. Mac and Linux should work but are untested.

## What to hand back

The mp4 path, the story with its two sources, the shot list, how many problems the look-and-fix passes
found and fixed, total render time, and what is still weak.

**Want a second version with a different story, or changes to this one?**
