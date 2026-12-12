# Scene: "The man who sold the Eiffel Tower" (Victor Lustig, 1925). Built with kit/toybox.py.
# Load toybox first, then exec this file. Rebuilds the whole scene from nothing every run.
import bpy, math, random, time
from mathutils import Vector
T0 = time.time()
random.seed(11)

# ---------- shot frames (24 fps), from timeline.py + words.json ----------
S1, S2, S3, S4, S5, S6, END = 1, 120, 158, 268, 343, 389, 447

sc = new_scene("Short", portrait=True, scale=50)
sc.frame_start, sc.frame_end = 1, END

PALETTE.update({"bronze": ("#9C6A3F", 0.55), "buyer": ("#7DB3E8", 0.6), "cream": ("#F1E4C8", 0.8),
                "police": ("#2B4C8C", 0.6), "coin": ("#F2C230", 0.35), "path": ("#E3CFA0", 0.9),
                "leaf": ("#4FA64A", 0.85)})
for n in PALETTE:
    mat(n)
mat("lamp_blue", "#4FA3FF", 0.4, glow=0.0)
mat("signtext", "#FFFFFF", 0.5)

L = sky_and_lights()
TIMES["later"] = ("#C9B6EA", 1.1, 3.4, (1, 0.88, 0.75), (55, 140), 650, "#5FA3C4", 0.035)

def pop_to(o, f, overshoot=1.14):
    """pop_in that keeps the object's own scale (kit pop_in always ends at 1, 1, 1)."""
    b = tuple(o.scale)
    key(o, "scale", 1, (0, 0, 0)); key(o, "scale", f, (0, 0, 0))
    key(o, "scale", f + 4, tuple(v * overshoot for v in b)); key(o, "scale", f + 7, b)

def aim(start, end, target, frac, lens):
    """Tilt so the target sits frac of the way down the 9:16 frame."""
    half = math.atan(18 / lens)
    def t(c):
        dy = target[1] - c[1]; dz = target[2] - c[2]
        return 90 + math.degrees(math.atan2(dz, dy)) + math.degrees(math.atan((frac - 0.5) * 2 * math.tan(half)))
    return (t(start) + t(end)) / 2

# ---------- ground ----------
plane("Ground", 80, "grass", loc=(0, 10, 0))
plane("Path", 1, "path", loc=(0, -4, 0.005), scale=(2.6, 9, 1))
plane("Plaza", 1, "path", loc=(0, 3, 0.006), scale=(4.2, 4.2, 1))

# ---------- Eiffel Tower ----------
TX, TY = 0.0, 3.0
TW = holder("Tower", (TX, TY, 0))
tparts = []
base_c, top_c, deck1 = 1.35, 0.72, 2.1
for i, (sx, sy) in enumerate(((-1, -1), (1, -1), (1, 1), (-1, 1))):
    a = Vector((sx * base_c, sy * base_c, 0)); b = Vector((sx * top_c, sy * top_c, deck1))
    d = b - a
    leg = box(f"Leg_{i}", 1.0, "bronze", loc=tuple((a + b) / 2), parent=TW, bevel=0.03, scale=(0.36, 0.36, d.length * 1.04))
    leg.rotation_mode = 'QUATERNION'
    leg.rotation_quaternion = d.to_track_quat('Z', 'Y')
    tparts.append(leg)
tparts.append(box("Deck1", 1.0, "bronze", loc=(0, 0, deck1 + 0.1), parent=TW, bevel=0.03, scale=(2.2, 2.2, 0.24)))
mid = cone("Mid", 1.05, 0.45, 2.3, "bronze", loc=(0, 0, deck1 + 0.22), seg=4, parent=TW, bevel=0.03, smooth=False)
mid.rotation_euler = (0, 0, R(45)); tparts.append(mid)
deck2 = deck1 + 0.22 + 2.3
tparts.append(box("Deck2", 1.0, "bronze", loc=(0, 0, deck2 + 0.08), parent=TW, bevel=0.02, scale=(1.05, 1.05, 0.18)))
spire = cone("Spire", 0.45, 0.07, 2.5, "bronze", loc=(0, 0, deck2 + 0.17), seg=4, parent=TW, bevel=0.02, smooth=False)
spire.rotation_euler = (0, 0, R(45)); tparts.append(spire)
tparts.append(cone("Mast", 0.04, 0.04, 0.5, "bronze", loc=(0, 0, deck2 + 2.6), seg=12, parent=TW))
tparts.append(ball("TopBall", 0.12, "hero", loc=(0, 0, deck2 + 3.15), parent=TW))
TOWER_TOP = deck2 + 3.27

# ---------- Paris backdrop ----------
for i, x in enumerate((-7.5, -5.2, -3.0, 3.0, 5.3, 7.6)):
    h = 1.6 + (i % 3) * 0.5
    box(f"House_{i}", 1.0, "cream", loc=(x, 10.5, h / 2), bevel=0.04, scale=(1.9, 1.6, h))
    r = cone(f"Roof_{i}", 1.35, 0.0, 0.9, "red", loc=(x, 10.5, h), seg=4, smooth=False, scale=(1, 0.85, 1))
    r.rotation_euler = (0, 0, R(45))
    for k, wx in enumerate((-0.45, 0.45)):
        box(f"Win_{i}_{k}", 1.0, "navy", loc=(x + wx, 9.69, h * 0.6), scale=(0.32, 0.02, 0.38))
for i, (x, y, s) in enumerate(((-3.6, 5.0, 1.0), (3.9, 5.5, 1.1), (-5.6, 3.0, 0.9), (5.8, 2.8, 1.0), (-4.6, 7.5, 1.2), (4.7, 7.8, 1.0))):
    cone(f"Trunk_{i}", 0.08 * s, 0.08 * s, 0.6 * s, "wood", loc=(x, y, 0), seg=12)
    cone(f"TreeA_{i}", 0.6 * s, 0.0, 1.2 * s, "leaf", loc=(x, y, 0.45 * s))
    cone(f"TreeB_{i}", 0.45 * s, 0.0, 0.9 * s, "leaf", loc=(x, y, 1.1 * s))
clouds = [cloud("Cloud_A", (-3.4, 16, 10.5), s=1.4), cloud("Cloud_B", (3.6, 17, 8.6), s=1.2), cloud("Cloud_C", (0.8, 18, 12.4), s=1.0)]

# ---------- text helper (sign words) ----------
def word(name, text, m, loc, size=0.3, parent=None):
    cu = bpy.data.curves.new(name, 'FONT')
    cu.body = text; cu.align_x = 'CENTER'; cu.align_y = 'CENTER'; cu.size = size; cu.extrude = 0.015
    o = bpy.data.objects.new(name, cu); bpy.context.scene.collection.objects.link(o)
    o.data.materials.append(mat(m)); o.location = loc; o.rotation_euler = (R(90), 0, 0)
    if parent: o.parent = parent
    return o

# ---------- SOLD sign ----------
SIGN = holder("Sign", (0.0, -0.1, 0))
cone("SignPost", 0.04, 0.04, 1.0, "wood", seg=12, parent=SIGN)
box("SignBoard", 1.0, "red", loc=(0, 0, 1.15), bevel=0.03, parent=SIGN, scale=(0.95, 0.06, 0.45))
word("SignText", "SOLD", "signtext", (0, -0.04, 1.15), size=0.3, parent=SIGN)

# ---------- police house ----------
PX, PY = 3.0, 1.2
POL = holder("Police", (PX, PY, 0))
box("PolWalls", 1.0, "police", loc=(0, 0, 0.75), bevel=0.04, parent=POL, scale=(1.7, 1.4, 1.5))
pr = cone("PolRoof", 1.25, 0.0, 0.7, "police", loc=(0, 0, 1.5), seg=4, smooth=False, parent=POL, scale=(1, 0.85, 1))
pr.rotation_euler = (0, 0, R(45))
box("PolDoor", 1.0, "dark", loc=(0, -0.71, 0.42), parent=POL, scale=(0.45, 0.04, 0.8))
box("PolBoard", 1.0, "white", loc=(0, -0.72, 1.15), parent=POL, scale=(1.3, 0.04, 0.3))
word("PolText", "POLICE", "police", (0, -0.75, 1.15), size=0.2, parent=POL)
plamp = ball("PolLamp", 0.15, "lamp_blue", loc=(0, 0, 2.25), parent=POL)
lamp_d = bpy.data.lights.new("T_PolLight", 'POINT'); lamp_l = bpy.data.objects.new("PolLight", lamp_d)
bpy.context.scene.collection.objects.link(lamp_l); lamp_l.parent = POL; lamp_l.location = (0, -0.4, 2.25)
lamp_d.color = (0.3, 0.6, 1.0); lamp_d.energy = 0
hide_until(POL, S4, S5)

# ---------- coins ----------
coins = []
for i in range(18):
    x = 0.0 + random.uniform(-0.22, 0.22); y = -1.15 + random.uniform(-0.12, 0.12)
    c = cone(f"Coin_{i}", 0.13, 0.13, 0.05, "coin", loc=(x, y, 0.05 * (i // 3)), seg=24)
    coins.append(c)

# ---------- characters ----------
SIZE = 0.38
def placed(name, color, x, y, hat, size=SIZE):
    h = holder(name + "_Root", (x, y, 0))
    c = character(name, color, size=size, loc=(0, 0, 0), hat=hat)
    c["body"].parent = h
    c["root"] = h
    return c
con = placed("Con", "hero", -0.75, -0.6, True)
buyer = placed("Buyer", "buyer", 0.6, -0.6, False)
news = [placed(f"New_{i}", m, x, y, False, size=0.3) for i, (m, x, y) in enumerate((("p1", 0.95, -0.35), ("p2", 1.6, -0.1), ("p3", 2.25, 0.15)))]

# ---------- camera ----------
cam = camera(lens=50)
PLAN = [  # (first, last, start, end, target, frac, lens)
    (S1, S2 - 1, (0, -6.1, 0.5), (0, -5.55, 0.5), (0, -0.6, 0.5), 0.62, 28),
    (S2, S3 - 1, (-0.75, -4.6, 0.65), (-0.75, -4.1, 0.65), (-0.75, -0.6, 0.5), 0.55, 50),
    (S3, S4 - 1, (-0.05, -6.6, 0.8), (-0.05, -5.8, 0.8), (-0.05, -0.6, 0.5), 0.60, 40),
    (S4, S5 - 1, (2.1, -6.6, 0.9), (2.1, -5.8, 0.9), (2.0, -0.4, 0.6), 0.58, 40),
    (S5, S6 - 1, (-0.3, -5.6, 0.5), (-0.3, -4.9, 0.5), (-0.3, -0.6, 0.5), 0.62, 28),
    (S6, END, (0.8, -7.0, 0.8), (0.8, -6.4, 0.8), (0.8, -0.4, 0.5), 0.60, 35),
]
for f0, f1, a, b, tgt, frac, lens in PLAN:
    shot(cam, f0, f1, a, b, tilt=aim(a, b, tgt, frac, lens))
    key(cam.data, "lens", f0, lens); key(cam.data, "lens", f1, lens)

# ---------- time of day ----------
time_of_day(L, S1, "day"); time_of_day(L, S5 - 1, "day"); time_of_day(L, S5, "later"); time_of_day(L, END, "later")
for i, c in enumerate(clouds):
    x, y, z = c.location
    key(c, "location", S1, (x, y, z)); key(c, "location", END, (x + 1.0 + 0.3 * i, y, z))

# ---------- shot 1: tower builds, sale ----------
for p, f in zip(tparts, (4, 7, 10, 13, 19, 25, 31, 37, 41, 45)):
    pop_to(p, f)
pop_in(con["body"], 8); pop_in(buyer["body"], 14)
pop_in(SIGN, 52)
hide_until(SIGN, 1, S3)
hop(con, 60, height=0.35)
for i, c in enumerate(coins):
    pop_in(c, 86 + i)
    hide_until(c, 1, S2)
blink(con, 30); blink(buyer, 36)
pose(buyer, 95); pose(buyer, 100, up=0.05, squash=1.05); pose(buyer, 106)

# ---------- shot 2: shifty eyes ----------
look(con, S2, 0, 0); look(con, S2 + 6, -0.05, 0); look(con, S2 + 14, -0.05, 0)
look(con, S2 + 19, 0.05, 0); look(con, S2 + 27, 0.05, 0); look(con, S2 + 31, 0, 0)
blink(con, S2 + 34)

# ---------- shot 3: the pitch ----------
pose(con, S3, turn=35); pose(buyer, S3, turn=-35)
hop(con, 214, turn=35, height=0.3)
pose(con, 238, turn=35); pose(con, 244, tilt=12, turn=35); pose(con, S4 - 2, tilt=12, turn=35)
for f, dx in ((S3, 0), (244, 0.05), (250, -0.05), (256, 0.05), (262, 0)):
    look(buyer, f, dx, 0)
look(buyer, S4, 0, 0)
blink(buyer, 190)

# ---------- shot 4: too embarrassed ----------
br = buyer["root"]
key(br, "location", S1, (0.6, -0.6, 0)); key(br, "location", S4, (0.6, -0.6, 0))
key(br, "location", 300, (1.65, -0.4, 0))
pose(buyer, S4, turn=60); pose(buyer, 300, turn=60)
for f in (270, 281, 292):
    pose(buyer, f + 4, turn=60, up=0.12); pose(buyer, f + 8, turn=60)
BC = bsdf("buyer").inputs["Base Color"]
key_input(BC, S1, lin("#7DB3E8")); key_input(BC, 287, lin("#7DB3E8")); key_input(BC, 295, lin("#E2504A"))
LE = bsdf("lamp_blue").inputs["Emission Strength"]
key_input(LE, S1, 0.3)
for f in range(312, S5, 8):
    on = ((f - 312) // 8) % 2 == 0
    key_input(LE, f, 4.0 if on else 0.3); key(lamp_d, "energy", f, 120 if on else 0)
key(lamp_d, "energy", S1, 0); key(lamp_d, "energy", 311, 0)
pose(buyer, 318, turn=60); pose(buyer, 326, turn=-120, squash=0.8); pose(buyer, S5 - 1, turn=-120, squash=0.8)
key(br, "location", S5 - 1, (1.65, -0.4, 0)); key(br, "location", S5, (1.65, -0.4, -60))

# ---------- shot 5: he comes back ----------
cr = con["root"]
key(cr, "location", S1, (-0.75, -0.6, 0)); key(cr, "location", S5 - 1, (-0.75, -0.6, 0))
key(cr, "location", S5, (-3.0, -0.6, 0)); key(cr, "location", 376, (-0.25, -0.6, 0)); key(cr, "location", END, (-0.25, -0.6, 0))
pose(con, S5 - 1, tilt=12, turn=35); pose(con, S5, turn=45)
for f in (345, 356, 367):
    pose(con, f + 4, turn=45, up=0.25, squash=1.08); pose(con, f + 9, turn=45)
pose(con, 378, turn=0); pose(con, S6 - 1, turn=0)

# ---------- shot 6: tried it again ----------
for i, n in enumerate(news):
    hide_until(n["root"], S6)
    pose(n, 1, turn=-30)
    pop_in(n["body"], S6 + 3 + 5 * i)
pop_in(SIGN, 404)
key(SIGN, "location", 403, (0, 0, -60)); key(SIGN, "location", 404, (0.4, 0.3, 0))
pose(con, S6, turn=20); pose(con, 415, turn=0)
# wink: one eye only
e, p = con["eyes"][1], con["pupils"][1]
for o in (e, p):
    key(o, "scale", 419, (1, 1, 1)); key(o, "scale", 422, (1, 1, 0.08)); key(o, "scale", 428, (1, 1, 0.08)); key(o, "scale", 431, (1, 1, 1))
hat = con["hat"]
key(hat, "location", 1, (0, 0, SIZE)); key(hat, "location", 430, (0, 0, SIZE))
key(hat, "location", 436, (0, 0, SIZE + 0.18)); key(hat, "location", 444, (0, 0, SIZE + 0.18)); key(hat, "location", END, (0, 0, SIZE + 0.18))
for n in news:
    blink(n, 425)

sc.frame_set(1)
result = {"build_s": round(time.time() - T0, 2), "objects": len(sc.objects), "frames": END, "tower_top": round(TOWER_TOP, 2)}
