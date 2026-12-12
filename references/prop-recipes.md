# Picking the objects: every noun becomes simple shapes

Before building, list every thing the story mentions or needs on screen (people, places, objects, weather, time of day)
and turn each one into a recipe of primitives. Show the user the cast list with the shot it appears in, and ask if
anything is missing. Keep the count low: the example Short used 189 objects in total, most of them parts of a few props.

## How to choose
1. Read each line of the story and underline the nouns. Each noun is a prop, a character or a setting.
2. Ask: what is the ONE shape a child would draw for it? Use that. A lighthouse is a striped tapered tube with a cone
   on top, not a detailed tower.
3. People become cube characters (`character()`), one colour each. The hero gets one prop (hat, scarf, glasses) so the
   ending can be just that prop.
4. Things that are hard in simple shapes (fire, smoke, water spray, light beams, realistic faces) get shown another
   way: a colour change, a sound, a cut, or leave them out.
5. Write the cast as `cast.json`: `[{"name": "lighthouse", "recipe": "striped_tower + cone roof + ball", "shots": [1, 3, 4]}]`.

## Recipes (toybox calls)
| Thing | Recipe |
|---|---|
| Person, crowd | `character()` cube with eyes and feet; crowds are 3 cubes in different colours (`boat()` crew shows the pattern) |
| Hat, crown, helmet | `bowler()` (cones); crown = cone ring + 5 small cones; helmet = half ball |
| Tower, lighthouse, chimney, rocket | `striped_tower()` + `cone()` roof; rocket = tower + cone nose + 3 boxes as fins |
| House, shop, castle | `box()` walls + `cone(seg=4)` roof; castle = 4 `cone()` towers + box walls with small box teeth |
| Tree, forest | `cone()` or 2 stacked cones on a thin cylinder trunk; forest = 10 to 20 at random sizes |
| Rock, hill, island, mountain | `rock()` squashed with scale; mountain = big `cone(seg=6)` |
| Sea, lake | `sea()` with waves; storm = `time_of_day(..., "storm")` and bigger waves |
| Boat, car, train | `boat()`; car = box body + 4 squashed `cone()` wheels turned on their side; train = boxes in a row |
| Sun, moon, planet | `ball()` with a glow material; moon = pale ball; planet = ball + thin flat cylinder ring |
| Cloud, smoke puff | `cloud()` (5 balls) |
| Rain, snow | `rain()` + `fall()`; snow = the same with short white streaks, slower |
| Lightning | `bolt()` + `strike()` |
| Coin, money | flat gold `cone(r1=r2)`; a pile = 20 at random heights |
| Book, letter, sign | thin `box()`; a sign = box on a thin cylinder |
| Animal | a cube body + smaller cube head + cone ears or nose; pick the one feature that names it (ears, trunk, tail) |
| Clock, timer | flat cylinder + 2 thin boxes as hands; animate the hands |

## Example (Eddystone, 1703)
lighthouse (striped tower, cone roof, lantern, door, windows) shots 1 to 5 · keeper (character + bowler) 1, 3 ·
three doubters (boat crew) 2 · island (rock + small rocks + foam balls) all · sea (waves) all · clouds, sun 1 to 3, 6 ·
storm clouds, rain, lightning, big waves 4 to 5 · the floating hat 6 to 7.
