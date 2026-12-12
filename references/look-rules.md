# Look rules: the toy world

The look works because nothing pretends to be real. Every object is a cube, cone, cylinder, ball or flat
card. The example Short has 189 objects and every one is a primitive.

Shapes
- Characters are cubes with two big eyes and two small feet (`character()`). Give the hero one prop
  (a hat) so you can end on it.
- Bevel boxes a little and smooth round things (toybox does both). Faceted round things look like gems.
- Rocks and hills are faceted on purpose (`rock()`).

Colour
- One hero colour (default warm gold), red and white for man-made things, a blue sea, grey rock.
- The sky is a flat glowing card, not a sky simulation. Key its colour for day, storm, dawn, night.
- Bright, saturated, high-contrast. If a frame looks murky, add light before changing colours.

Light
- One sun, one big soft fill, one flash light kept at 0 until lightning. That's all.
- Storm scenes still need a lit sea and a lit hero, or nothing reads on a phone.

Camera
- Vertical 9:16 for the Short. 16:9 works for the same scene with a wider lens (around 40 mm).
- The camera never stops: a slow push in on every shot. Shake only in the storm.
- One shot per line of the story. Cut on the first word of each line.

Motion
- Each character does ONE thing per shot: hop, look, blink, shake its head.
- Things appear by popping in with a small bounce (`pop_in()`), piece by piece.
- The sky tells the story: day, storm, dawn. Let the last shot be quiet.

Captions
- One word at a time, white, heavy black outline, about three quarters down the frame. Never over the hero's face.
