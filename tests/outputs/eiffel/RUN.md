# Blender Director proof run: "The man who sold the Eiffel Tower"

Date 2026-11-16, one Windows 11 PC, Blender 5.2.1 LTS with the MCP bridge on localhost:9876.
Fresh copy of the skill in a temporary folder (no earlier outputs), and a separate
work folder. Model: Claude Opus 5.5. Nothing was borrowed from earlier runs.

## Clock

| Step (SKILL.md) | Start | End | Minutes |
|---|---|---|---|
| 0. Fresh copy of the skill (request start) | 00:01:49 | 00:01:49 | 0.0 |
| 1. Doctor + connector check | 00:01:59 | 00:02:18 | 0.3 |
| 2. Story: two-source fact check, story.json, check_story.py | 00:02:18 | 00:03:21 | 1.1 |
| 3. Voice: dry run (241 chars), then --yes | 00:03:38 | 00:03:56 | 0.3 |
| 4. Shot list: timeline.py + read references and kit + shots.json | 00:04:07 | 00:05:37 | 1.5 |
| 5. Cast: cast.json | 00:05:37 | 00:05:53 | 0.3 |
| 6. Build: scene.py with kit/toybox.py, first build in Blender | 00:05:53 | 00:07:15 | 1.4 |
| 7. Look then fix: 4 check passes of 12 stills | 00:07:15 | 00:13:30 | 6.3 |
| 8. Render: render_all, wait for DONE.txt | 00:13:36 | 00:20:57 | 7.4 |
| 9. Assemble: assemble.py (voice + words + frames, no sfx) | 00:21:14 | 00:22:23 | 1.2 |
| 10. Hand back: caption spot check of the mp4, receipts | 00:22:40 | 00:23:30 | 0.8 |

Total from the request to the finished mp4: **00:01:49 to 00:22:23 = 20.6 minutes**. Gaps between rows were
reading files.

## Numbers
- Render: 447 frames at 1080x1920, EEVEE, 32 samples. DONE.txt = 437.6 s = **7.3 minutes, 0.98 s per frame**.
- Check renders (half size): 0.42 to 0.79 s per still, 12 stills per pass, 4 passes (48 stills).
- Estimate given before the full render: about 2 s per frame (4x the pixels of a 0.5 s half-size still), so about
  15 minutes. Real: 7.3 minutes. The SKILL.md "about half an hour" line (SKILL.md:64) is pessimistic for this PC.
- Voice: **241 ElevenLabs characters**, default voice and model (eleven_v4), 49 words, 17.4 s.
- Final: `short.mp4`, 1080x1920, h264 + aac, 18.6 s, 6.9 MB. 153 objects in the scene.

## The story (story.json)
Lines as voiced:
1. claim: In 1925, a man sold the Eiffel Tower for scrap metal.
2. doubt: He did not own it.
3. boast: He told the buyer the government wanted it gone, and to keep it secret.
4. twist: The buyer was too embarrassed to go to the police.
5. twist: Soon after, he came back.
6. twist: And tried it again.

Sources: https://en.wikipedia.org/wiki/Victor_Lustig and
https://www.mentalfloss.com/crime/smooth-operator-how-victor-lustig-sold-eiffel-tower

Wording changed from the user's draft because the sources disagree or say otherwise:
- "the city wanted it gone" became "the government wanted it gone": both sources say he posed as a government
  official selling it for the government.
- "So a few months later, he came back" became "Soon after, he came back": Wikipedia says later that year, Mental
  Floss says six months later.
- "And did it again" became "And tried it again": Wikipedia says the second attempt failed when the police were
  told; Mental Floss says he sold it again and that buyer went to the police. Both agree it ended with the police
  and him fleeing to the US, so "sold it again" is not safe in two sources.
check_story.py: PASS, 49 words, last line 4 words.

## Shot list (shots.json, shown here as the approval the user pre-approved)
1. f1-119 claim: tower pops in piece by piece; con man (gold cube, bowler) and buyer (blue cube) at its foot; SOLD
   sign pops on "sold", coin pile on "scrap metal". Low wide 28 mm, slow push in.
2. f120-157 doubt: close on the con man, shifty eyes, blink. 50 mm push in.
3. f158-267 boast: two-shot, he hops on "gone", leans in on "secret", buyer's eyes dart. 40 mm push in.
4. f268-342 twist: buyer shuffles to a POLICE house, turns red on "embarrassed", lamp blinks on "police", he shrinks
   and turns away. 40 mm push in.
5. f343-388 twist: cut to a lavender later-in-the-day sky, con man hops back in. 28 mm push in.
6. f389-447 twist: three new buyer cubes pop in, SOLD sign returns, con man winks and tips his hat. 35 mm push in.

Cast (cast.json): tower, con man, buyer, SOLD sign, coins, police house, three new buyers, Paris backdrop
(houses, trees, clouds), time of day.

## Look and fix: every fault and the fix

Pass 1 (check1, contact sheet check-pass1.jpg; all 12 stills opened one by one)
1. Tower legs and both decks rendered as big floating brown cubes. Cause: kit `pop_in()` always ends at scale
   (1, 1, 1), wiping the scale given to the leg and deck boxes. Fix: a `pop_to()` in the scene that pops to the
   object's own scale.
2. Shot 1 wide: camera too high and far, the characters tiny, bottom third empty path. Fix: low 28 mm camera close
   to the characters, tower behind them.
3. Shot 2 close-up too tight, eye cut at the right edge. Fix: camera pulled back.
4. Shot 3: characters on the bottom edge, feet cut (camera tilted up too far). Fix: new framing.
5. Shot 4: POLICE sign cut by the right edge, buyer jammed on the left. Fix: police house moved in, 40 mm lens.
6. Shot 5: con man tiny in a far wide. Fix: same low 28 mm framing as shot 1.
7. Shot 6: con man half out of frame, new buyers huge, overlapping, third one off frame. Fix: smaller buyers,
   new camera.
8. Dawn preset turned the whole world orange; bronze tower lost against an orange sky. Fix: new "later" preset
   (lavender sky) added to the kit's TIMES table from the scene.
9. SOLD sign drifted through the frame between shots: hide_until parks at (0, 0, -60) but I keyed (-60, 0, 0)
   for the return, so it interpolated across the world. Fix: same parking spot for both keys.
10. Faces sat at or below the 75 percent caption line in shots 3 and 6. Fix: wrote `aim()` that tilts each shot so
    the faces land at 55 to 62 percent down; lens keyed per shot.

Pass 2 (check2, check-pass2.jpg; all 12 opened)
11. Police house showed as a dark blue slab at the right edge of every shot 1 frame and in shot 6. Fix: police
    house only on screen in shot 4.
12. Coin pile cut by the right edge. Fix: pile moved to the middle, in front of the two characters.
13. Tower top ball cut at the end of the shot 1 push. Fix: shorter push.
14. Shot 5: con man faced away from where he was walking. Fix: turned 45 degrees towards his travel and the camera.
15. Shot 6: three buyers small, grey and squeezed into each other; lavender light murky. Fix: bigger, re-spaced;
    world light 0.8 to 1.1, sun 2.8 to 3.4, fill 450 to 650.

Pass 3 (check3, check-pass3.jpg; all 12 opened)
16. Shot 6: new buyers still overlapping in one flat row, con man touching the left edge. Fix: buyers staggered in
    depth, camera moved left.
17. Shot 1 last frame: tower ball still clipped. Fix: push ends further back.

Pass 4 (check4, check-pass4.jpg; contact sheet checked, stills 118, 405 and 440 opened one by one since nothing
else changed): no new faults; went to render.

Final mp4 caption check (final-captions.jpg, six frames from short.mp4): every caption sits on the path, clear of
faces. "EMBARRASSED" nearly fills the width but fits.

## What in the skill was unclear, wrong or missing
1. `kit/toybox.py` line 3 says "Load it once per Blender session", and SKILL.md:35 says the same. With this
   connector each `execute_blender_code` call gets a fresh namespace, so `check_frames` failed with NameError on
   the second call. Workaround: re-exec toybox.py at the top of every call. The skill should say so.
2. `kit/toybox.py:208` `pop_in()` ends at scale (1, 1, 1). Any scaled box (legs, decks, board) turns into a cube.
   It should pop to the object's own scale (`b = tuple(o.scale)`).
3. `kit/toybox.py:17` `new_scene()` sets fps but never `frame_end`. A kit scene that forgets to set it renders
   Blender's default 250 frames, which would silently cut this 447-frame Short. new_scene should take the frame
   count, or render_all should warn.
4. `kit/toybox.py:199` `hide_until()` takes home from the current location, so calling it after other location keys
   picks up the last keyed value and overwrites frame 1. Caught before building; worth a docstring line.
5. Key-order trap: `pose()` (toybox.py:249) keys scale, so a pose on frame 1 after `pop_in()` cancels the pop.
   Not documented.
6. SKILL.md:37 calls `scenes/eddystone.py` "a full worked example", but eddystone.py:2 says it is self-contained
   and does not use toybox. So there is no worked example of the kit itself, and its own `pop_in` bug never shows
   in the example.
7. No framing help: `shot()` (toybox.py:452) takes a raw tilt and `camera()` (toybox.py:443) one lens. Getting
   faces above the caption line took a hand-written `aim()` helper and per-shot lens keys. look-rules.md says
   captions must not cover the hero but gives no way to check; I drew a 75 percent line on the contact sheets.
8. No text helper; prop-recipes.md:33 says a sign is a thin box. A blank red board did not say "sold", so I used
   Blender text objects for SOLD and POLICE. That bends "simple shapes only"; the skill should say whether text
   on signs is allowed.
9. The `dawn` preset (TIMES in toybox) tints everything orange and a bronze prop vanishes against it. There is no
   "later the same day" preset; I added "later" from the scene script.
10. SKILL.md:43 says to quote seconds per frame from the check renders, but those are half size (SKILL.md:39).
    Quoting them straight would understate the render by about 2x. Here the full render was 0.98 s per frame
    against 0.5 s per check still.
11. SKILL.md:30 runs timeline.py without `--out`, so no shots.json file is written unless you know the flag.
12. Minor: story-formula.md talks about four beats, but a story with three twist lines passes fine. Doctor reports
    "elevenlabs key not set" when run before the key is exported, which is expected but reads like a problem.

Nothing failed outright. Every workaround is in scene.py (pop_to, aim, the "later" preset, the word helper).

## Files
- story.json, shots.json, cast.json, scene.py (the final scene), words.json
- check-pass1.jpg to check-pass4.jpg (contact sheets, magenta line = caption line at 75 percent)
- final-captions.jpg, short.mp4

## What is still weak
- Characters are small in the wide shots and the bottom third of the frame is empty path (it is the caption zone).
- Shot 6: the three new buyers still read as one blob in the lavender light.
- The buyer's walk in shot 4 is a slide with small hops, not a walk.
- No sound effects (optional in the skill; none were made).
- The tower is a chunky toy version: legs, two decks and a spire, no arches or lattice.

## Verdict
A clear, readable, correctly fact-checked 18.6 s toy Short made in 20.6 minutes with no manual Blender work. The
story lands, but the motion is simple and the last shot is the weakest picture.
