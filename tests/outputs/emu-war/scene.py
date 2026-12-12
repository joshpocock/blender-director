# The Great Emu War (1932) - one scene script. Rebuild the whole scene from this file after every change.
KIT = r"<your install>/blender-director/kit/toybox.py"  # set this to where you installed the skill
exec(compile(open(KIT, encoding="utf-8").read(), "toybox.py", "exec"), globals())
from mathutils import Matrix

random.seed(1932)
sc = new_scene("Short")
sc.frame_start, sc.frame_end = 1, 574          # last frame in shots.json

PALETTE.update({
    "olive": ("#7E8B4A", 0.6), "hatc": ("#7A5C3A", 0.7), "hatband": ("#3E2F22", 0.7), "redband": ("#C8402F", 0.6),
    "dirt": ("#C9703F", 0.95), "road": ("#E6BE92", 0.95), "wheat": ("#F2C14E", 0.6),
    "emu": ("#7A5A44", 0.6), "emu2": ("#5E4434", 0.7), "neck": ("#7FA6D6", 0.55), "beak": ("#3B3330", 0.5),
    "truck": ("#5B7A3C", 0.6), "gun": ("#2B2E33", 0.45), "leaf": ("#5FA35A", 0.85), "trunk": ("#E4DACB", 0.8),
    "leg": ("#4A4D57", 0.6), "medal": ("#F2C14E", 0.3), "tent": ("#8C9A5B", 0.8),
})

# ------------------------------------------------------------ helpers built from the kit's primitives
def slouch(name, parent, loc, s=1.0, band="hatband"):
    """Australian slouch hat: wide flat brim, rounded crown, band, one side pinned up."""
    root = holder(name, loc, parent)
    cone(name + "_Brim", 0.44 * s, 0.44 * s, 0.035 * s, "hatc", bevel=0.01, parent=root)
    cone(name + "_Crown", 0.24 * s, 0.17 * s, 0.2 * s, "hatc", loc=(0, 0, 0.03 * s), bevel=0.04, parent=root)
    cone(name + "_Band", 0.245 * s, 0.23 * s, 0.05 * s, band, loc=(0, 0, 0.04 * s), parent=root)
    box(name + "_Pin", 1.0, "hatc", loc=(-0.33 * s, 0, 0.12 * s), scale=(0.12 * s, 0.5 * s, 0.03 * s),
        rot=(0, R(-70), 0), bevel=0.01, parent=root)
    return root


def soldier(name, loc, size=0.38, turn=0, band="hatband", parent=None):
    c = character(name, "olive", size=size, loc=loc, hat=False)
    if parent:
        c["body"].parent = parent
    c["hat"] = slouch(name + "_Hat", c["body"], (0, 0, size), s=size / 0.30, band=band)
    pose(c, 1, turn=turn)
    return c


def emu(name, loc, turn=0, s=1.0, parent=None):
    """Toy emu facing -Y: squashed ball body, long blue neck, ball head, big eyes, long thin legs."""
    root = holder(name, loc, parent)
    root.rotation_euler = (0, 0, R(turn))
    root.scale = (s, s, s)
    ball(name + "_Body", 0.36, "emu", loc=(0, 0.05, 0.82), scale=(1.0, 1.25, 0.85), parent=root)
    cone(name + "_Tail", 0.13, 0.0, 0.22, "emu2", loc=(0, 0.47, 0.86), rot=(R(-70), 0, 0), parent=root)
    piv = holder(name + "_NeckPivot", (0, -0.26, 0.95), root)
    piv.rotation_euler = (R(8), 0, 0)
    cone(name + "_Neck", 0.075, 0.06, 0.55, "neck", parent=piv)
    ball(name + "_Head", 0.13, "emu2", loc=(0, 0, 0.6), parent=piv)
    cone(name + "_Beak", 0.055, 0.0, 0.16, "beak", loc=(0, -0.1, 0.57), rot=(R(90), 0, 0), parent=piv)
    eyes, pupils = [], []
    for sx in (-0.07, 0.07):
        eyes.append(ball(name + "_Eye", 0.055, "eye", loc=(sx, -0.095, 0.65), parent=piv))
        pupils.append(ball(name + "_Pupil", 0.03, "dark", loc=(sx * 1.08, -0.14, 0.66), parent=piv))
    legs = []
    for sx in (-0.12, 0.12):
        lg = cone(name + "_Leg", 0.035, 0.03, 0.6, "leg", loc=(sx, 0.02, 0.62), rot=(R(180), 0, 0), seg=16, parent=root)
        box(name + "_Foot", 1.0, "leg", loc=(0, 0.05, 0.6), scale=(0.1, 0.18, 0.04), parent=lg)
        legs.append(lg)
    return {"root": root, "pivot": piv, "legs": legs, "eyes": eyes, "pupils": pupils, "home": tuple(loc)}


def peck(e, f, depth=70):
    key(e["pivot"], "rotation_euler", f, (R(8), 0, 0))
    key(e["pivot"], "rotation_euler", f + 5, (R(depth), 0, 0))
    key(e["pivot"], "rotation_euler", f + 9, (R(depth - 10), 0, 0))
    key(e["pivot"], "rotation_euler", f + 15, (R(8), 0, 0))


def run(e, f0, f1, x0, x1, period=10, phase=0.0):
    """Run along +X from x0 to x1: legs swing, body bobs, neck leans forward."""
    hx, hy, hz = e["home"]
    key(e["pivot"], "rotation_euler", f0, (R(28), 0, 0))
    for f in range(f0, f1 + 1, 2):
        t = (f - f0) / max(1, f1 - f0)
        a = math.sin(2 * math.pi * (f - f0) / period + phase)
        key(e["root"], "location", f, (x0 + (x1 - x0) * t, hy, hz + 0.07 * abs(a)))
        key(e["legs"][0], "rotation_euler", f, (R(180 + 38 * a), 0, 0))
        key(e["legs"][1], "rotation_euler", f, (R(180 - 38 * a), 0, 0))


def lewis(name, loc, turn=0, s=1.0, parent=None):
    """Lewis gun on legs, barrel pointing -Y."""
    root = holder(name, loc, parent)
    root.rotation_euler = (0, 0, R(turn))
    root.scale = (s, s, s)
    cone(name + "_Jacket", 0.075, 0.075, 0.6, "gun", loc=(0, -0.05, 0.45), rot=(R(90), 0, 0), parent=root)
    cone(name + "_Muzzle", 0.03, 0.03, 0.18, "gun", loc=(0, -0.64, 0.45), rot=(R(90), 0, 0), parent=root)
    cone(name + "_Pan", 0.16, 0.16, 0.045, "gun", loc=(0, -0.02, 0.52), parent=root)
    box(name + "_Stock", 1.0, "wood", loc=(0, 0.25, 0.42), scale=(0.09, 0.32, 0.12), bevel=0.02, parent=root)
    for sx in (-1, 1):
        cone(name + "_Leg", 0.018, 0.018, 0.47, "gun", loc=(sx * 0.12, -0.42, 0.0), rot=(0, R(-sx * 14), 0), seg=10, parent=root)
    return root


def truck(name, loc, s=1.6):
    """Army truck facing +X. Returns its root; the bed top is at local z 0.675."""
    root = holder(name, loc)
    root.scale = (s, s, s)
    box(name + "_Bed", 1.0, "truck", loc=(-0.35, 0, 0.55), scale=(1.6, 1.1, 0.25), bevel=0.04, parent=root)
    for y in (-0.53, 0.53):
        box(name + "_Side", 1.0, "truck", loc=(-0.35, y, 0.78), scale=(1.6, 0.06, 0.22), parent=root)
    box(name + "_Tail", 1.0, "truck", loc=(-1.13, 0, 0.78), scale=(0.06, 1.1, 0.22), parent=root)
    box(name + "_Cab", 1.0, "truck", loc=(0.85, 0, 0.9), scale=(0.7, 1.0, 0.85), bevel=0.06, parent=root)
    box(name + "_Win", 1.0, "dark", loc=(0.92, -0.505, 1.05), scale=(0.42, 0.02, 0.32), parent=root)
    box(name + "_Win2", 1.0, "dark", loc=(0.92, 0.505, 1.05), scale=(0.42, 0.02, 0.32), parent=root)
    box(name + "_Hood", 1.0, "truck", loc=(1.45, 0, 0.66), scale=(0.55, 0.9, 0.42), bevel=0.05, parent=root)
    for x in (-0.75, 1.3):
        for y, rx in ((-0.5, 90), (0.5, -90)):
            cone(name + "_Wheel", 0.28, 0.28, 0.2, "dark", loc=(x, y, 0.28), rot=(R(rx), 0, 0), bevel=0.03, parent=root)
            cone(name + "_Hub", 0.1, 0.1, 0.22, "white", loc=(x, y, 0.28), rot=(R(rx), 0, 0), parent=root)
    return root


def gum_tree(name, loc, h=1.8):
    x, y, z = loc
    cone(name + "_Trunk", 0.07, 0.045, h, "trunk", loc=loc, seg=12)
    ball(name + "_Leaf1", 0.6, "leaf", loc=(x, y, z + h), scale=(1.2, 1.0, 0.6))
    ball(name + "_Leaf2", 0.45, "leaf", loc=(x + 0.35, y, z + h - 0.35), scale=(1.1, 1.0, 0.55))


def wheat(name, n, x0, x1, y0, y1, keep_out=()):
    """One mesh of many small gold cones."""
    bm = bmesh.new()
    k = 0
    while k < n:
        x, y = random.uniform(x0, x1), random.uniform(y0, y1)
        if any(a <= x <= b and c <= y <= d for a, b, c, d in keep_out):
            continue
        h = random.uniform(0.18, 0.32)
        bmesh.ops.create_cone(bm, cap_ends=True, cap_tris=False, segments=6, radius1=0.06, radius2=0.0, depth=h,
                              matrix=Matrix.Translation((x, y, h / 2)))
        k += 1
    return _obj(name, bm, "wheat", smooth=False)


def lens_key(cam, f0, f1, mm):
    key(cam.data, "lens", f0, mm)
    key(cam.data, "lens", f1, mm)


# ------------------------------------------------------------ world
cam = camera(32)
L = sky_and_lights()
L["card"].parent = cam                      # sky card follows the camera across the four sets
L["card"].location = (0, 0, -90)
L["card"].rotation_euler = (0, 0, 0)
L["card"].scale = (3, 3, 1)
L["fill"].parent = cam                      # soft fill rides with the camera too
L["fill"].location = (3, 2, 0)
L["fill"].rotation_euler = (0, 0, 0)
sun_ball = ball("SunBall", 4.0, glow_mat("sunglow", "#FFD46A", 1.2), loc=(-14, 24, -88), parent=cam)
time_of_day(L, 1, "day")
time_of_day(L, 474, "day")
time_of_day(L, 475, "dawn")
sun_ball.location = (-14, 30, -88)
for f, y in ((1, 30), (163, 30), (164, 44), (265, 44), (266, 30), (474, 30)):
    key(sun_ball, "location", f, (-14, y, -88))
key(sun_ball, "location", 475, (-14, 19, -88))

ground = plane("Ground", 150, "dirt", loc=(90, 30, 0))

# Set A (x ~ 0): the wheat field. Shots 1, 5, 6.
wheat("WheatA", 650, -7, 11, -3, 22, keep_out=((-2.6, 1.3, -1.5, 1.4),))
for i, (x, y) in enumerate(((-5, 10), (7, 15), (-9, 19), (3, 26), (11, 22))):
    gum_tree(f"TreeA{i}", (x, y, 0), h=random.uniform(1.6, 2.4))
squad = holder("SquadA")
hide_until(squad, 1, 407)                   # the soldiers are gone from the field from shot 4 on
sold = [soldier("SoldA0", (-1.1, -0.35, 0), turn=35), soldier("SoldA1", (-1.95, 0.3, 0), turn=30),
        soldier("SoldA2", (-0.45, 0.8, 0), turn=40)]
for c in sold:
    c["body"].parent = squad
gun = lewis("GunA", (-0.2, 0.15, 0), turn=135)
herd = []
spots = []
while len(spots) < 34:
    x, y = random.uniform(-4.5, 9.5), random.uniform(3.0, 18)
    if -0.8 < x < 2.4 and y < 3.2:
        continue
    if all((x - a) ** 2 + (y - b) ** 2 > 1.3 for a, b in spots):
        spots.append((x, y))
for i, (x, y) in enumerate(sorted(spots, key=lambda p: p[1])):
    e = emu(f"EmuA{i}", (x, y, 0), turn=random.uniform(-80, -30), s=random.uniform(0.9, 1.05))
    pop_in(e["root"], 112 + int(i * 1.1), overshoot=1.18)
    herd.append(e)

# Set B (x ~ 60): the road chase. Shot 2.
plane("RoadB", 1.0, "road", loc=(60, 0.2, 0.01), scale=(40, 1.3, 1))
wheat("WheatB", 260, 45, 75, 5, 14)
for i, x in enumerate((52, 58.5, 64, 70)):
    gum_tree(f"TreeB{i}", (x, random.uniform(7, 11), 0), h=random.uniform(1.6, 2.2))
trk = truck("Truck", (54, 0, 0))
crew = [soldier(f"Crew{i}", (-0.85 + i * 0.42, 0, 0.675), size=0.2, parent=trk) for i in range(3)]
lewis("GunT", (0.38, 0, 0.675 + 0.42), turn=90, s=0.6, parent=trk)
bpy.context.preferences.edit.keyframe_new_interpolation_type = 'LINEAR'
for f in range(164, 266, 3):
    t = (f - 164) / 101
    key(trk, "location", f, (54 + 6.5 * t, 0, 0.05 * random.random()))
bpy.context.preferences.edit.keyframe_new_interpolation_type = 'BEZIER'
key(trk, "rotation_euler", 406, (0, 0, 0))
runners = []
for i in range(8):
    y = 3.8 + (i % 4) * 0.9
    x0 = 54.5 - i * 0.55
    e = emu(f"EmuB{i}", (x0, y, 0), turn=90)
    run(e, 164, 265, x0, x0 + 15, period=9 + (i % 3), phase=i * 1.3)
    runners.append(e)

# Set C (x ~ 120): the commander. Shot 3.
cone("Tent", 1.6, 0.0, 1.5, "tent", loc=(118.2, 4.5, 0), seg=4, smooth=False, rot=(0, 0, R(45)))
gum_tree("TreeC0", (122.8, 6, 0), h=2.2)
wheat("WheatC", 160, 116, 125, 2, 9)
cmdr = soldier("Commander", (119.65, 0, 0), size=0.38, band="redband")
box("Moustache", 1.0, "dark", loc=(0, -0.385, -0.02), scale=(0.2, 0.03, 0.05), bevel=0.01, parent=cmdr["body"])
ball("Medal", 0.04, mat("medal", "#F2C14E", 0.3, glow=0.4), loc=(0.17, -0.39, -0.17), parent=cmdr["body"])
pose(cmdr, 266)
pose(cmdr, 300)
pose(cmdr, 312, tilt=-12, turn=32)
blink(cmdr, 345)
pose(cmdr, 395, tilt=-12, turn=32)
emuC = emu("EmuC", (120.55, 0.45, 0), turn=-45)
blink(emuC, 290)
hx, hy, hz = emuC["home"]
for f, z in ((360, 0), (363, -0.03), (368, 0.35), (373, 0), (377, 0)):
    key(emuC["root"], "location", f, (hx, hy, z))

# Set D (x ~ 180): the road home. Shot 4.
plane("RoadD", 1.0, "road", loc=(180, 30, 0.01), scale=(1.4, 32, 1))
wheat("WheatD", 260, 172, 188, 3, 30, keep_out=((178.4, 181.6, -5, 40),))
for i, (x, y) in enumerate(((176.5, 7), (183.5, 12), (176.8, 20), (183.2, 27))):
    gum_tree(f"TreeD{i}", (x, y, 0), h=2.0)
key(trk, "location", 406, (60.5, 0, 0))
key(trk, "location", 407, (180, 2.5, 0))
key(trk, "rotation_euler", 407, (0, 0, R(90)))
bpy.context.preferences.edit.keyframe_new_interpolation_type = 'LINEAR'
for f in range(410, 475, 4):
    t = (f - 407) / 67
    key(trk, "location", f, (180, 2.5 + 11 * t, 0.04 * random.random()))
bpy.context.preferences.edit.keyframe_new_interpolation_type = 'BEZIER'
watchers = [emu("EmuD0", (178.7, -0.2, 0), turn=160), emu("EmuD1", (181.3, 0.3, 0), turn=-165)]
key(watchers[1]["pivot"], "rotation_euler", 420, (R(8), 0, 0))
key(watchers[1]["pivot"], "rotation_euler", 440, (R(8), 0, R(-25)))

# Shot 5 and 6 back in set A: the herd pecks, the hero emu gets the hat.
for i, e in enumerate(herd):
    for f in range(475 + (i * 5) % 14, 570, 16 + i % 5):
        peck(e, f)
hero = emu("EmuHero", (0.55, 0.25, 0), turn=-20)
hide_until(hero["root"], 475)
hat = slouch("DropHat", hero["pivot"], (0, 0, 40), s=0.62, band="redband")
key(hat, "location", 1, (0, 0, 40))
key(hat, "location", 521, (0, 0, 40))
key(hat, "location", 522, (0, 0, 2.6))
key(hat, "location", 530, (0, 0, 0.72))
key(hat, "location", 533, (0, 0, 0.8))
key(hat, "location", 536, (0, 0, 0.72))
blink(hero, 532)
blink(hero, 556)

# ------------------------------------------------------------ cameras (one shot per line)
lens_key(cam, 1, 163, 32)
lens_key(cam, 164, 265, 28)
shot(cam, 1, 163, (-0.4, -7.6, 2.2), (-0.6, -6.2, 1.8), tilt=84)
shot(cam, 164, 265, (56.2, -8.6, 4.6), (62.2, -8.0, 4.4), tilt=72)
lens_key(cam, 266, 406, 45)
shot(cam, 266, 406, (120.05, -4.3, 1.12), (120.05, -3.85, 1.09), tilt=88)
lens_key(cam, 407, 512, 32)
shot(cam, 407, 474, (180, -6.2, 1.4), (180, -5.4, 1.35), tilt=86)
shot(cam, 475, 512, (0.8, -9.5, 3.0), (0.6, -8.4, 2.7), tilt=80)
lens_key(cam, 513, 574, 45)
shot(cam, 513, 574, (0.25, -3.6, 1.15), (0.3, -2.9, 1.2), tilt=90)

result = {"objects": len(sc.objects), "frame_end": sc.frame_end, "ground_dims": tuple(round(v, 1) for v in ground.dimensions)}
