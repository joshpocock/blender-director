# Blender Director proof run: The Great Emu War (1932)

Request: "/blender-director Make a Short about the Great Emu War of 1932 in Australia. Find the story with a twist, show me the shot list first, then build it."

The skill was freshly installed into a temporary folder with no earlier outputs, and the run used only that copy, with a separate work folder. Blender 5.2.1 LTS ran with the connector on localhost:9876, on an NVIDIA GeForce RTX 5070. No outputs were borrowed from earlier runs. The scene is new and built with `kit/toybox.py`.

## Steps and wall times (from `date +%H:%M:%S`)

| Step | Start | End | Min |
|---|---|---|---|
| Setup: fresh install, read SKILL.md and the 4 references | 00:25:51 | 00:26:02 | 0.2 |
| 1 Doctor (`doctor.py` ALL GOOD) plus a connector check (Blender answered with scene "Short", 156 objects) | 00:26:02 | 00:26:10 | 0.1 |
| 2 Story: 3 web searches and fetches, story.json written, `check_story.py` PASS (53 words, 6 lines, last line 3 words) | 00:26:10 | 00:27:39 | 1.5 |
| 3 Voice: `voice.py` without --yes printed 299 characters, then ran with --yes | 00:27:54 | 00:28:05 | 0.2 |
| 4 Shot list: `timeline.py` (574 frames) plus what you see and what the camera does for each shot, shown in the log | 00:28:12 | 00:30:03 | 1.9 |
| 5 Cast: cast.json, 13 entries, shown in the log | 00:30:17 | 00:30:20 | 0.1 (the planning happened during step 4) |
| 6 Build: one scene.py with the kit, 869 objects | 00:30:20 | 00:33:38 | 3.3 |
| 7 Look and fix: 5 check passes, 53 stills | 00:33:38 | 00:37:42 | 4.1 |
| 8 Render: `render_all`, then waited for DONE.txt | 00:37:50 | 01:00:53 | 23.1 |
| 9 Assemble: `assemble.py`, then looked at frames pulled from the mp4 | 01:01:16 | 01:02:23 | 1.1 |
| 10 Hand back: copied the files and wrote RUN.md | 01:02:23 | 01:04 | about 2 |

**Total from request to finished mp4: 00:25:51 to 01:02:23, 36.5 minutes.** The render took 23 of those minutes.

## Numbers
- **Render:** 574 frames at 1080x1920. DONE.txt reports 1367.9 s (22.8 min), so 2.38 s a frame. The check stills (half size) took 0.45 to 2.5 s, and the first still of each pass was slowest because the shaders compile then.
- **Before the render I estimated** 1 to 2 s a frame, or 10 to 19 minutes. The actual was 23 minutes, so the estimate was low.
- **Voice:** 299 ElevenLabs characters (about 250 expected), with the default voice and model (eleven_v4, speed 1.08). The audio is 22.7 s.
- **Final mp4:** `short.mp4`, 1080x1920, h264 plus aac, 23.9 s, 10.2 MB.

## Story (four beats) and sources
1. **claim:** In 1932, Australia sent soldiers with machine guns to fight twenty thousand emus.
2. **doubt:** The birds were too fast. They even outran the army truck.
3. **boast:** Their commander said soldiers as tough as these birds could face any army in the world.
4. **twist:** After two tries, the soldiers went home.
5. **twist:** The emus stayed.
6. **twist:** The emus won.

**Sources:**
- Wikipedia, "Emu War"
- Australian Geographic, "Looking back: Australia's Emu Wars"
- History Hit, "The Great Emu War"

Every fact appears in at least two of them. The details are in story.json under `fact_check`.

**The quote:** Major G.P.W. Meredith, the commander, said this about the emus: "If we had a military division with the bullet-carrying capacity of these birds it would face any army in the world." All three sources carry it. Wikipedia credits it to a 1953 Sunday Herald account. The voice paraphrases it and keeps the speaker (Meredith) and the subject (the birds) right.

**Left out on purpose:**
- **The final recall date** (10 December 1932) is in Wikipedia only, so the voice says "after two tries" rather than naming a month. Both tries are in two sources.
- **Kill counts** disagree between the sources (50 to 500 in the first phase, 986 claimed overall), so no number is used.

## Look-and-fix passes: every fault and its fix

I opened every still, through a contact sheet per pass plus individual full stills where I needed detail. Each pass has a check-passN.jpg sheet. Every fix was made in scene.py and the whole scene rebuilt from it.

### Pass 1 (00:33:38 to 00:35:02; 13 stills: 20 100 150 190 250 290 360 420 470 495 518 545 570)
1. **Shot 2:** no emus visible at all. The runners were behind the truck and the camera was too low. Fix: runners further back, camera higher.
2. **Shot 2:** the truck sat on the right edge with the cab cut off. Fix: the camera now tracks the truck.
3. **All day shots:** the sun rendered as a blown pure-white disc that read as a hole. Fix: warm yellow #FFD46A, strength 1.2.
4. **Shot 1:** the soldiers were small and crammed at the left edge with 2 of 3 faces turned away, and the herd was only on the right. Fix: soldiers turned to 30 to 40 degrees, a closer and lower camera, and the herd spread across the whole background.
5. **Shot 4:** both watcher emus were half out of frame. Fix: camera pulled back, emus moved inward.
6. **Shot 6:** a herd emu's head poked in across the hero's body. Fix: a keep-out box behind the hero.
7. **Shot 3:** the emu's head was too near the top edge. Fix: camera raised 0.12.

### Pass 2 (00:35:02 to 00:36:07; 13 stills)
Confirmed fixed: 2 through 7.
1. **Shot 2:** the runners were still hidden by the cab and ran out of frame by mid-shot. Fix: camera at z 4.6 with an 18 degree down tilt, a 28 mm lens for this shot, runners spread back, and a shorter run.
2. **Shot 3:** the commander was cut in half at the left edge after the push in. Fix: camera x 120.05 and a shorter push.
3. **Shot 2:** the truck gun's stock floats as a brown block. Judged minor and left.

### Pass 3 (00:36:07 to 00:36:52; 13 stills)
Confirmed fixed: shot 3 framing; the runners are visible.
1. **Shot 2:** the runners bunched on the cab and never clearly got ahead, so the overtake did not read. Fix: they start level with the truck bed and run 15 units against the truck's 6.5, and the camera leads the truck by 1.2.
2. **Shot 2:** the sun sat half under the horizon, which looked like sunset in a day shot. It rides with the camera, and this shot tilts down. Fix: the sun is keyed higher in camera space for shot 2.

### Pass 4 (00:36:52 to 00:37:19; 10 stills)
Confirmed fixed: the overtake reads (the emus are ahead of the cab by f215 and out of frame by f262), and the sun is high.
1. **Shot 5:** the sky was a murky grey-pink halfway through the day-to-evening fade. Fix: a hard cut of the look on the shot boundary (475).

### Pass 5 (00:37:19 to 00:37:42; 4 stills)
Confirmed: a clean cut to gold evening.
1. **Shot 5:** the sun sat below the horizon. Fix: raised it (camera-space y 9 to 19). This was verified in the full render frames (final-frames.jpg, f495), not in a separate check pass.

**Totals:** 13 faults found, 12 fixed, 1 accepted (the floating gun stock). I also checked the captions in frames pulled from the mp4 (mp4-captions.jpg). They sit at 75 percent height, over bodies and legs, never over a face.

## What in the skill was unclear, wrong or missing (file and line)
1. **SKILL.md line 39:** it points to `tests/outputs/eiffel/scene.py` as "one made with the kit". A fresh install without tests/outputs (as in this test) does not have it, so the only worked example is `scenes/eddystone.py`, which was written before the kit. Fix: ship a kit example under `scenes/`.
2. **SKILL.md line 46:** the render estimate (RTX 5070: 1 s a frame, about 7 minutes) was more than 2x optimistic for this scene: 2.38 s a frame and 22.8 minutes on the same card. The cause is the object count (869 here against 189 in the example). Fix: give the estimate per object count, or tell the user to time one full-size frame first.
3. **kit/toybox.py lines 395 and 402:** `sky_and_lights()` puts the sky card at a fixed (0, 22, 0) and the fill light at a fixed (5, -9, 5), which only works for one set near the origin. A story with several locations (this one has 4 sets, up to x=180) gets no sky and no fill away from the origin. Workaround in scene.py: parent the card and the fill to the camera, and use a camera-parented sun ball. That also makes a tilted-down camera drop the sun below the horizon (pass 3, fault 2). Fix: add an option to the kit.
4. **kit/toybox.py:** there is no helper for an animal that walks or runs. The animal recipe (prop-recipes.md, table row "Animal") is a static cube body. I had to write `emu()`, `run()` (a leg-swing and bob cycle) and `peck()` myself. This was the largest piece of new code.
5. **scripts/check_story.py line 10:** `WPS = 3.0` estimated 17.7 s. The real ElevenLabs voice at speed 1.08 ran 22.7 s, giving a 23.9 s Short. Fix: about 2.4 words a second is closer.
6. **scripts/voice.py line 6:** it says "about 280 characters for a 20 s Short". This 53-word story used 299. That is fine, but it is over the 250 the user was told.
7. **scripts/assemble.py line 54:** `tempfile.mkdtemp()` writes about 574 full-size JPEGs to the system temp folder (the system drive, which was nearly full on the test PC). Workaround: TMP and TEMP set to a folder inside the work folder for that command. Fix: put the temp folder next to `--out`, or add a `--tmp` option.
8. **SKILL.md line 3:** the description promises "and sound", but no step makes sound effects. `--sfx` is optional (line 48) and nothing says where the sound files come from. This Short has voice only.
9. **SKILL.md steps 4 and 5:** the cast comes after the shot list, but you cannot write the shot list's "what you see" without deciding the cast. In practice the two steps are done together.

**My own error (not the skill's):** I started a second DONE.txt wait loop by mistake and stopped it at once. The first loop then exited with code 1 only because its final `cat ERROR.txt` found no such file. The render itself finished cleanly with DONE.txt.

## What is still weak
- **Captions sit over empty dirt.** In shot 2 the lower half of the frame is plain dirt, which holds the captions but is dead space.
- **The wheat reads as yellow spikes** in the near foreground rather than wheat.
- **No muzzle flash or firing beat.** Shot 1 says "machine guns", but the guns never visibly fire (no beams or smoke, by the rules), so the "war" is implied rather than shown.
- **The truck's wheels don't turn,** and its gun stock floats a little.
- **Shot 4 only shows hat tops.** The soldiers in the back of the departing truck are not readable, and "two tries" has no visual of its own.
- **No sound effects or music.**
- **It runs 23.9 s,** above the "20 second" promise in the description, though inside the 15 to 30 s limit.

## Files in this folder
- story.json (with sources and fact_check)
- shots.json
- cast.json
- scene.py
- words.json
- check-pass1.jpg to check-pass5.jpg (the check-pass contact sheets)
- final-frames.jpg (8 frames from the full render)
- mp4-captions.jpg (frames pulled from the finished mp4)
- short.mp4
- RUN.md

## Verdict
The skill took a topic to a finished, fact-checked 24-second toy Short in 36.5 minutes, but it needed a hand-written animal and run cycle, a camera-parented sky workaround for multiple sets, and a render that took 3x the stated estimate.
