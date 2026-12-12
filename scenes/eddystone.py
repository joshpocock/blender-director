# Example scene: "The man who wished for the storm" (Eddystone lighthouse, 1703). The exact script behind the 20 s example Short.
# Self-contained (it does not need toybox). Run inside Blender; it builds a scene called "Short" from nothing.
import bpy, bmesh, math, random, time
from mathutils import Vector
T0 = time.time()
random.seed(7)
R = math.radians
prefs = bpy.context.preferences.edit
OLD_INTERP = prefs.keyframe_new_interpolation_type

# ---------- shot frames (24 fps), from the voice timings ----------
S1, S2, S3, S4, S5, S6, S7, END = 1, 107, 160, 270, 343, 372, 431, 480

# ---------- clean rebuild ----------
old = bpy.data.scenes.get("Short")
if old:
    for o in list(old.objects):
        bpy.data.objects.remove(o, do_unlink=True)
    bpy.data.scenes.remove(old)
for coll in (bpy.data.meshes, bpy.data.materials, bpy.data.lights, bpy.data.cameras, bpy.data.worlds, bpy.data.actions):
    for d in list(coll):
        if d.users == 0:
            coll.remove(d)
sc = bpy.data.scenes.new("Short")
try:
    bpy.context.window.scene = sc
except Exception:
    bpy.context.window_manager.windows[0].scene = sc
col = sc.collection

def lin(h):
    h = h.lstrip('#'); c = [int(h[i:i+2], 16) / 255 for i in (0, 2, 4)]
    return tuple((x / 12.92) if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c) + (1,)

MATS = {}
def mat(name, hexc, rough=0.75, emit=0.0, emit_hex=None):
    if name in MATS: return MATS[name]
    m = bpy.data.materials.new("S_" + name); m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = lin(hexc); b.inputs["Roughness"].default_value = rough
    b.inputs["Emission Color"].default_value = lin(emit_hex or hexc); b.inputs["Emission Strength"].default_value = emit
    MATS[name] = m; return m
def bsdf(name): return MATS[name].node_tree.nodes["Principled BSDF"]
def emat(name, hexc, strength=1.0):
    m = bpy.data.materials.new("S_" + name); m.use_nodes = True
    nt = m.node_tree; nt.nodes.clear()
    e = nt.nodes.new("ShaderNodeEmission"); o = nt.nodes.new("ShaderNodeOutputMaterial")
    e.inputs["Color"].default_value = lin(hexc); e.inputs["Strength"].default_value = strength
    nt.links.new(e.outputs[0], o.inputs[0]); MATS[name] = m; return m

def obj(name, bm, m, loc=(0, 0, 0), smooth=True, sharp=40, bevel=0.0, parent=None, scale=None, rot=None):
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    if smooth:
        me.polygons.foreach_set("use_smooth", [True] * len(me.polygons))
        if sharp: me.set_sharp_from_angle(angle=R(sharp))
    o = bpy.data.objects.new(name, me); col.objects.link(o)
    o.location = loc
    if scale: o.scale = scale
    if rot: o.rotation_euler = rot
    if m: me.materials.append(MATS[m] if isinstance(m, str) else m)
    if bevel:
        b = o.modifiers.new("Bevel", 'BEVEL'); b.width = bevel; b.segments = 4
    if parent: o.parent = parent
    return o
def cone(name, r1, r2, d, m, loc=(0, 0, 0), seg=48, **kw):
    bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, cap_tris=False, segments=seg, radius1=r1, radius2=r2, depth=d)
    bmesh.ops.translate(bm, verts=bm.verts, vec=(0, 0, d / 2))   # origin at the base
    return obj(name, bm, m, loc, **kw)
def sphere(name, r, m, loc=(0, 0, 0), **kw):
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=32, v_segments=16, radius=r)
    return obj(name, bm, m, loc, **kw)
def ico(name, r, m, loc=(0, 0, 0), sub=2, **kw):
    bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=sub, radius=r)
    return obj(name, bm, m, loc, **kw)
def cube(name, size, m, loc=(0, 0, 0), **kw):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=size)
    return obj(name, bm, m, loc, smooth=False, **kw)
def empty(name, loc=(0, 0, 0), parent=None):
    o = bpy.data.objects.new(name, None); col.objects.link(o); o.location = loc
    o.empty_display_size = 0.2
    if parent: o.parent = parent
    return o
def K(o, path, f, val=None, idx=-1):
    if val is not None:
        if idx >= 0:
            getattr(o, path)[idx] = val
        else:
            setattr(o, path, val)
    o.keyframe_insert(path, frame=f, index=idx)
def KI(inp, f, val):
    inp.default_value = val; inp.keyframe_insert("default_value", frame=f)
def interp(kind): prefs.keyframe_new_interpolation_type = kind

# ---------- materials ----------
for n, a in {"sea": ("#2C8FB5", 0.35), "rock": ("#565B66", 0.9), "white": ("#F4EFE6", 0.7), "red": ("#C8402F", 0.7),
             "gold": ("#E0B43A", 0.55), "dark": ("#1B1B1F", 0.6), "navy": ("#1D2A44", 0.7), "eye": ("#FFFFFF", 0.3),
             "cloud": ("#FFFFFF", 0.9), "storm": ("#3A4352", 0.9), "wood": ("#8A5A3B", 0.8), "p1": ("#9AA5B1", 0.8),
             "p2": ("#C7B8A3", 0.8), "p3": ("#7D8FA3", 0.8)}.items():
    mat(n, *a)
mat("foam", "#F2F7FA", 0.8, 0.35)
mat("lamp", "#FFD98A", 0.4, 0.2, "#FFA928")
emat("sky", "#8FD0EE"); emat("sun", "#FFD86B", 2.0); emat("bolt", "#FFFFFF", 6.0); emat("rain", "#C9DCEB", 0.9)
beam = bpy.data.materials.new("S_beam"); beam.use_nodes = True; nt = beam.node_tree; nt.nodes.clear()
be = nt.nodes.new("ShaderNodeEmission"); bt = nt.nodes.new("ShaderNodeBsdfTransparent"); bmix = nt.nodes.new("ShaderNodeMixShader")
bo = nt.nodes.new("ShaderNodeOutputMaterial"); be.inputs["Color"].default_value = lin("#FFE08A"); be.inputs["Strength"].default_value = 1.4
nt.links.new(bt.outputs[0], bmix.inputs[1]); nt.links.new(be.outputs[0], bmix.inputs[2]); nt.links.new(bmix.outputs[0], bo.inputs[0])
bmix.inputs[0].default_value = 0.0
try: beam.surface_render_method = 'BLENDED'
except Exception: pass
MATS["beam"] = beam

# ---------- world, sky, lights ----------
w = bpy.data.worlds.new("S_World"); w.use_nodes = True; sc.world = w
WBG = w.node_tree.nodes["Background"]
sky = obj("Sky", (lambda bm: (bmesh.ops.create_grid(bm, x_segments=1, y_segments=1, size=60), bm)[1])(bmesh.new()), "sky",
          loc=(0, 22, 0), rot=(R(90), 0, 0), smooth=False)
SKY = MATS["sky"].node_tree.nodes["Emission"].inputs["Color"]
sun_d = bpy.data.lights.new("S_Sun", 'SUN'); sun = bpy.data.objects.new("SunLight", sun_d); col.objects.link(sun)
sun_d.angle = R(12)
fill_d = bpy.data.lights.new("S_Fill", 'AREA'); fill = bpy.data.objects.new("Fill", fill_d); col.objects.link(fill)
fill_d.size = 10; fill.location = (5, -9, 5); fill.rotation_euler = (R(62), 0, R(30))
flash_d = bpy.data.lights.new("S_Flash", 'SUN'); flash = bpy.data.objects.new("Flash", flash_d); col.objects.link(flash)
flash.rotation_euler = (R(50), 0, R(40)); flash_d.color = (0.8, 0.88, 1.0); flash_d.energy = 0

# ---------- sea ----------
bm = bmesh.new(); bmesh.ops.create_grid(bm, x_segments=220, y_segments=220, size=28)
sea = obj("Sea", bm, "sea", loc=(0, 6, 0), sharp=0)
wv = []
for nm, ux, width, speed in (("WaveX", True, 2.6, 0.06), ("WaveY", False, 1.7, 0.045)):
    m = sea.modifiers.new(nm, 'WAVE'); m.use_x = ux; m.use_y = not ux; m.use_cyclic = True
    m.width = width; m.narrowness = 1.6; m.speed = speed; m.time_offset = -400; m.height = 0.05
    wv.append(m)

# ---------- rock ----------
rock = ico("Rock", 1.0, "rock", loc=(0, 0, -0.15), smooth=False, scale=(1.75, 1.45, 0.62))
for i, (x, y, r, sz) in enumerate(((1.5, 0.3, 0.6, 0.5), (-1.55, 0.5, 0.55, 0.45), (0.9, -1.2, 0.5, 0.4), (-0.3, 1.3, 0.7, 0.5),
                                   (-1.5, -0.9, 0.42, 0.4), (1.7, -0.7, 0.35, 0.35))):
    ico(f"Rock_{i}", r, "rock", loc=(x, y, -0.05), smooth=False, scale=(1, 1, sz + 0.4), rot=(0, 0, i * 1.1), sub=1)
for i in range(14):
    a = i / 14 * math.tau + random.uniform(-0.15, 0.15); rr = random.uniform(1.75, 2.05)
    sphere(f"Foam_{i}", random.uniform(0.1, 0.2), "foam", loc=(math.cos(a) * rr, math.sin(a) * rr * 0.85, 0.02))
TOP = 0.45   # flat top of the rock

# ---------- lighthouse ----------
LH = empty("LH", (0, 0, TOP))
parts = []
segs, h, rb, rt = 5, 0.62, 0.60, 0.40
for i in range(segs):
    a = rb + (rt - rb) * i / segs; b = rb + (rt - rb) * (i + 1) / segs
    parts.append(cone(f"Tower_{i+1}", a, b, h, "red" if i % 2 == 0 else "white", loc=(0, 0, i * h), bevel=0.03, parent=LH))
th = segs * h
parts.append(cone("Gallery", 0.58, 0.58, 0.1, "dark", loc=(0, 0, th), bevel=0.02, parent=LH))
lantern = cone("Lantern", 0.30, 0.30, 0.5, "lamp", loc=(0, 0, th + 0.1), bevel=0.03, parent=LH); parts.append(lantern)
parts.append(cone("Roof", 0.42, 0.03, 0.42, "red", loc=(0, 0, th + 0.6), bevel=0.02, parent=LH))
parts.append(sphere("RoofBall", 0.06, "gold", loc=(0, 0, th + 1.05), parent=LH))
cone("Door", 0.15, 0.15, 0.38, "dark", loc=(0, -0.55, 0.0), seg=24, bevel=0.02, parent=parts[0])
for z in (1, 3):
    cone(f"Window_{z}", 0.07, 0.07, 0.16, "dark", loc=(0, -(rb + (rt - rb) * (z + 0.5) / segs) + 0.03, (z + 0.4) * h - z * h), seg=16, bevel=0.01, parent=parts[z])
lamp_d = bpy.data.lights.new("S_Lamp", 'POINT'); lamp = bpy.data.objects.new("LampLight", lamp_d); col.objects.link(lamp)
lamp.parent = LH; lamp.location = (0, -0.75, th + 0.4); lamp_d.color = (1, 0.78, 0.35); lamp_d.shadow_soft_size = 0.5; lamp_d.energy = 0
pivot = empty("BeamPivot", (0, 0, th + 0.35), parent=LH)
for i in (0, 1):
    bcone = cone(f"Beam_{i}", 0.10, 0.75, 5.5, "beam", seg=24, smooth=True, sharp=0, parent=pivot)
    bcone.rotation_euler = (0, R(90), R(180 * i))
    for p in bcone.data.polygons: pass
# eyes in the lantern (shot 5)
leyes = empty("LanternEyes", (0, -0.29, th + 0.38), parent=LH)
lpup = []
for sx in (-0.09, 0.09):
    e = sphere("LEye", 0.075, "eye", loc=(sx, 0, 0), parent=leyes)
    lpup.append(sphere("LPupil", 0.045, "dark", loc=(sx, -0.05, 0.0), parent=leyes))
leyes.scale = (0, 0, 0)

# ---------- keeper ----------
KS = 0.30
KX, KY = -1.0, -0.78
keeper = cube("Keeper", 2 * KS, "gold", loc=(KX, KY, TOP + KS), bevel=0.07)
eyes = []; pups = []
for sx in (-0.12, 0.12):
    eyes.append(sphere("Eye", 0.085, "eye", loc=(sx, -KS, 0.07), parent=keeper))
    pups.append(sphere("Pupil", 0.042, "dark", loc=(sx + 0.01, -KS - 0.065, 0.085), parent=keeper))
for sx in (-0.13, 0.13):
    cube("Foot", 0.12, "dark", loc=(sx, -0.05, -KS - 0.02), bevel=0.02, parent=keeper, scale=(1, 1.4, 0.6))
def make_hat(name, parent=None, loc=(0, 0, 0)):
    root = empty(name, loc, parent)
    cone(name + "_Brim", 0.36, 0.36, 0.05, "navy", bevel=0.02, parent=root)
    cone(name + "_Crown", 0.21, 0.19, 0.2, "navy", loc=(0, 0, 0.04), bevel=0.03, parent=root)
    cone(name + "_Band", 0.215, 0.212, 0.05, "gold", loc=(0, 0, 0.06), parent=root)
    return root
hat = make_hat("Hat", keeper, (0, 0, KS))
hat.rotation_euler = (R(-6), R(5), 0)
hat2 = make_hat("HatFloat", None, (-0.7, -4.4, -60))

# ---------- boat with three doubters ----------
boat = empty("Boat", (-0.85, -5.0, 0.05))
cube("Hull", 1.0, "wood", bevel=0.12, parent=boat, scale=(1.5, 0.55, 0.3), loc=(0, 0, 0.08))
cone("Mast", 0.03, 0.03, 1.3, "wood", loc=(0.1, 0.05, 0.2), seg=12, parent=boat)
sail = cone("Sail", 0.5, 0.0, 0.95, "white", loc=(0.1, 0.07, 0.5), seg=3, parent=boat, smooth=False, scale=(1, 0.08, 1), rot=(0, 0, R(30)))
people = []
for i, (px, m) in enumerate(((-0.5, "p1"), (-0.12, "p2"), (0.48, "p3"))):
    p = cube(f"Person_{i}", 0.3, m, loc=(px, -0.02, 0.38), bevel=0.04, parent=boat)
    for sx in (-0.07, 0.07):
        sphere("PEye", 0.05, "eye", loc=(sx, -0.15, 0.03), parent=p)
        sphere("PPupil", 0.025, "dark", loc=(sx, -0.19, 0.03), parent=p)
    people.append(p)

# ---------- clouds, sun ----------
def cloud(name, loc, m, s=1.0):
    root = empty(name, loc)
    for i, (x, z, r) in enumerate(((-0.7, 0, 0.5), (0, 0.15, 0.7), (0.75, 0, 0.55), (0.3, -0.1, 0.5), (-0.3, -0.12, 0.45))):
        sphere(f"{name}_{i}", r * s, m, loc=(x * s, 0, z * s), parent=root, scale=(1, 0.6, 0.8))
    return root
day_clouds = [cloud("Cloud_A", (-2.3, 12, 7.6), "cloud", 1.3), cloud("Cloud_B", (2.6, 14, 5.6), "cloud", 1.1), cloud("Cloud_C", (0.6, 15, 9.2), "cloud", 1.0)]
storm_clouds = [cloud(f"Storm_{i}", (x, y, z), "storm", s) for i, (x, y, z, s) in enumerate(
    ((-2.2, 9, 7.4, 2.0), (1.8, 8, 7.9, 2.2), (0, 10, 6.6, 2.4), (-3.2, 7, 6.2, 1.8), (3.3, 9, 6.0, 1.9)))]
sundisc = sphere("SunDisc", 1.0, "sun", loc=(-2.4, 20, 8.3))

# ---------- storm kit ----------
rollers = []
for i, (y, s) in enumerate(((-3.2, 1.0), (-5.5, 1.25), (2.5, 1.5), (-1.9, 0.8))):
    r = sphere(f"Roller_{i}", 1.0, "sea", loc=(-30, y, -3), scale=(2.6 * s, 1.0 * s, 1.0 * s))
    for j in range(7):
        sphere(f"RFoam_{i}_{j}", 0.16, "foam", loc=(-0.75 + j * 0.25, 0, 0.93 - abs(j - 3) * 0.05), parent=r, scale=(0.5, 1, 1))
    rollers.append(r)
swallow = sphere("Swallow", 3.2, "sea", loc=(0, -1.6, -40))
splash = [sphere(f"Splash_{i}", random.uniform(0.07, 0.15), "foam", loc=(0, 0, -40)) for i in range(16)]
# rain: one mesh of thin ribbons that falls as one object
verts, faces = [], []
for i in range(2400):
    x = random.uniform(-5.5, 5.5); y = random.uniform(-11.5, 3); z = random.uniform(0, 80); L = random.uniform(0.35, 0.7); wd = 0.012
    n = len(verts); sh = 0.22 * L
    verts += [(x, y, z), (x + wd, y, z), (x + wd + sh, y, z + L), (x + sh, y, z + L)]; faces.append((n, n + 1, n + 2, n + 3))
rme = bpy.data.meshes.new("Rain"); rme.from_pydata(verts, [], faces); rme.materials.append(MATS["rain"])
rain = bpy.data.objects.new("Rain", rme); col.objects.link(rain); rain.location = (500, 0, 0)
# lightning bolt
bolt = empty("Bolt", (2.3, 11, 0))
pts = [(0, 9.5), (-0.5, 8.0), (0.2, 7.2), (-0.6, 5.6), (0.1, 4.9), (-0.4, 3.2), (0.0, 1.5)]
for i in range(len(pts) - 1):
    (x1, z1), (x2, z2) = pts[i], pts[i + 1]; d = math.hypot(x2 - x1, z2 - z1)
    c = cube(f"Bolt_{i}", 1.0, "bolt", loc=((x1 + x2) / 2, 0, (z1 + z2) / 2), parent=bolt, scale=(0.13 - i * 0.012, 0.05, d * 1.05))
    c.rotation_euler = (0, math.atan2(x2 - x1, z2 - z1), 0)
bolt.scale = (0, 0, 0)

# ---------- camera ----------
cam_d = bpy.data.cameras.new("S_Cam"); cam_d.lens = 50
cam = bpy.data.objects.new("Cam", cam_d); col.objects.link(cam); sc.camera = cam
interp('LINEAR')
def CK(f, loc, rx, rz=0):
    cam.location = loc; cam.rotation_euler = (R(rx), 0, R(rz))
    cam.keyframe_insert("location", frame=f); cam.keyframe_insert("rotation_euler", frame=f)
CK(S1, (0, -13.6, 2.75), 88); CK(S2 - 1, (0, -12.2, 2.65), 88)
CK(S2, (-0.7, -9.4, 0.8), 93); CK(S3 - 1, (-0.75, -9.0, 0.8), 93)
CK(S3, (-0.55, -4.7, 0.8), 101); CK(S4 - 1, (-0.6, -4.25, 0.8), 103)
for f in range(S4, S5):
    if (f - S4) % 2 == 0 or f == S5 - 1:
        t = (f - S4) / (S5 - S4)
        CK(f, (random.uniform(-0.07, 0.07), -11.4 + 1.0 * t, 2.45 + random.uniform(-0.06, 0.06)), 88 + random.uniform(-0.3, 0.3), random.uniform(-0.3, 0.3))
for f in range(S5, S6):
    if (f - S5) % 2 == 0 or f == S6 - 1:
        t = (f - S5) / (S6 - S5)
        CK(f, (random.uniform(-0.02, 0.02), -3.5 + 0.5 * t, TOP + th + 0.38 + random.uniform(-0.02, 0.02)), 90)
CK(S6, (0, -13.2, 6.4), 88); CK(S6 + 30, (0, -13.2, 2.35), 88); CK(S7 - 1, (0, -12.6, 2.35), 88)
CK(S7, (-0.7, -7.7, 0.6), 91); CK(END, (-0.7, -7.0, 0.6), 91)

# ---------- time of day ----------
DAY, STORM, DAWN = lin("#8FD0EE"), lin("#0D1622"), lin("#F3B48C")
FLASHSKY = lin("#6E82A8")
def tod(f, skyc, world_s, sun_e, sun_col, sun_rot, fill_e, fill_col, seac, wave_h):
    KI(SKY, f, skyc); KI(WBG.inputs[0], f, skyc); KI(WBG.inputs[1], f, world_s)
    K(sun_d, "energy", f, sun_e); K(sun_d, "color", f, sun_col); K(sun, "rotation_euler", f, sun_rot)
    K(fill_d, "energy", f, fill_e); K(fill_d, "color", f, fill_col)
    KI(bsdf("sea").inputs["Base Color"], f, seac)
    K(wv[0], "height", f, wave_h); K(wv[1], "height", f, wave_h * 0.7)
day = (DAY, 0.55, 3.2, (1, 0.95, 0.85), (R(48), 0, R(-35)), 250, (0.8, 0.9, 1.0), lin("#2C8FB5"), 0.09)
storm = (STORM, 0.3, 0.5, (0.5, 0.65, 1.0), (R(40), 0, R(30)), 300, (0.45, 0.6, 1.0), lin("#1C5673"), 0.42)
dawn = (DAWN, 1.0, 2.2, (1, 0.7, 0.5), (R(72), 0, R(150)), 700, (1.0, 0.85, 0.8), lin("#5FA3C4"), 0.035)
tod(S1, *day); tod(225, *day); tod(S4 - 4, *storm); tod(S6 - 1, *storm); tod(S6, *dawn); tod(END, *dawn)
# lightning
def strike(f, n=3):
    K(flash_d, "energy", f - 1, 0.0); K(bolt, "scale", f - 1, (0, 0, 0)); KI(SKY, f - 1, STORM)
    for g in range(f, f + n):
        on = (g - f) != 1
        K(flash_d, "energy", g, 4.0 if on else 1.0); K(bolt, "scale", g, (1, 1, 1) if on else (0, 0, 0)); KI(SKY, g, FLASHSKY if on else STORM)
    K(flash_d, "energy", f + n, 0.0); K(bolt, "scale", f + n, (0, 0, 0)); KI(SKY, f + n, STORM)
K(flash_d, "energy", 1, 0.0)
strike(286); strike(318, 4); strike(352)
K(bolt, "location", 300, (2.3, 11, 0)); K(bolt, "location", 301, (-2.6, 11, 0.5)); K(bolt, "location", 340, (-2.6, 11, 0.5)); K(bolt, "location", 341, (0.75, 6, -3.2))
# clouds
for i, c in enumerate(day_clouds):
    x0 = c.location.x
    K(c, "location", S1, (x0, c.location.y, c.location.z)); K(c, "location", S4 - 1, (x0 + 1.2, c.location.y, c.location.z))
    K(c, "location", S4, (40, c.location.y, c.location.z)); K(c, "location", S6 - 1, (40, c.location.y, c.location.z))
    K(c, "location", S6, (x0 - 0.5, c.location.y, c.location.z)); K(c, "location", END, (x0 + 0.1, c.location.y, c.location.z))
for i, c in enumerate(storm_clouds):
    x, y, z = c.location; side = -1 if x < 0 else 1
    K(c, "location", S1, (x + side * 14, y, z + 3)); K(c, "location", 222, (x + side * 14, y, z + 3))
    K(c, "location", S4 - 2, (x, y, z)); K(c, "location", S6 - 1, (x - side * 0.6, y, z)); K(c, "location", S6, (60, y, z))
K(sundisc, "location", S1, (-2.4, 20, 8.3)); K(sundisc, "location", 230, (-2.4, 20, 8.3)); K(sundisc, "location", 231, (-2.4, 20, 60))
K(sundisc, "location", S6 - 1, (-2.4, 20, 60)); K(sundisc, "location", S6, (1.6, 20, 1.0)); K(sundisc, "location", END, (1.6, 20, 1.5))
# rain
K(rain, "location", S4 - 14, (500, 0, 0)); K(rain, "location", S4 - 13, (0, 0, 14)); K(rain, "location", S6 - 1, (0, 0, -62)); K(rain, "location", S6, (500, 0, 0))
# rollers
paths = (((S4, -7.5), (S5 - 1, 5.5)), ((S4, 6.5), (S6 - 1, -6.0)), ((S4, -9), (S6 - 1, 7)), ((S4 + 20, -6.5), (S5 - 1, -0.6)))
for r, ((f1, x1), (f2, x2)) in zip(rollers, paths):
    y = r.location.y
    K(r, "location", f1 - 1, (-30, y, -3))
    n = 6
    for k in range(n + 1):
        t = k / n; K(r, "location", int(f1 + (f2 - f1) * t), (x1 + (x2 - x1) * t, y, -0.75 + 0.35 * math.sin(t * math.tau * 1.5 + y)))
    K(r, "location", f2 + 1, (-30, y, -3))
K(swallow, "location", 362, (0, -1.6, -40)); K(swallow, "location", 363, (0, -1.6, 0.2)); K(swallow, "location", S6 - 1, (0, -1.6, 4.2)); K(swallow, "location", S6, (0, -1.6, -40))

interp('BEZIER')
# splash when the big roller hits the rock
for i, s_ in enumerate(splash):
    a = random.uniform(0, math.tau); f0 = 320 + random.randint(0, 4)
    K(s_, "location", f0 - 1, (0, 0, -40)); K(s_, "location", f0, (-1.2 + random.uniform(-0.3, 0.3), -1.2, 0.3))
    K(s_, "location", f0 + 7, (-1.0 + math.cos(a) * 1.3, -1.4 + random.uniform(-0.4, 0.2), 2.2 + random.uniform(0, 1.6)))
    K(s_, "location", f0 + 15, (-1.0 + math.cos(a) * 2.0, -1.5, -0.2)); K(s_, "location", f0 + 16, (0, 0, -40))

# ---------- lighthouse animation ----------
pops = [24, 31, 38, 45, 52, 60, 66, 72, 76]
for p, f in zip(parts, pops):
    K(p, "scale", 1, (0, 0, 0)); K(p, "scale", f, (0, 0, 0)); K(p, "scale", f + 4, (1.14, 1.14, 1.14)); K(p, "scale", f + 7, (1, 1, 1))
L_E = bsdf("lamp").inputs["Emission Strength"]
for f, e, en in ((1, 0.1, 0), (82, 0.1, 0), (87, 1.6, 200), (225, 1.6, 200), (S4, 2.0, 600), (S5 - 1, 2.0, 600), (S5, 1.3, 300), (361, 1.3, 300), (362, 0.3, 60), (363, 1.3, 300), (365, 0.0, 0), (END, 0.0, 0)):
    KI(L_E, f, e); K(lamp_d, "energy", f, en)
BF = bmix.inputs[0]
for f, v in ((1, 0.0), (END, 0.0)):
    KI(BF, f, v)
interp('LINEAR')
K(pivot, "rotation_euler", 84, (0, 0, R(20))); K(pivot, "rotation_euler", S6, (0, 0, R(20 + 360 * 3.5)))
K(LH, "location", S6 - 1, (0, 0, TOP)); K(LH, "location", S6, (0, 0, -60))
interp('BEZIER')
K(LH, "rotation_euler", 300, (0, 0, 0))
for i, f in enumerate(range(306, S6, 6)):
    K(LH, "rotation_euler", f, (0, R((2.2 + i * 0.25) * (1 if i % 2 else -1)), 0))
# lantern eyes: appear with the storm, dart, blink
K(leyes, "scale", S4 - 1, (0, 0, 0)); K(leyes, "scale", S4, (1, 1, 1))
for f, dx in ((S5, 0.0), (S5 + 5, 0.025), (S5 + 9, 0.025), (S5 + 12, -0.025), (S5 + 17, -0.025), (S5 + 20, 0.0)):
    for p, sx in zip(lpup, (-0.09, 0.09)):
        K(p, "location", f, (sx + dx, -0.05, 0.0))
for f, s_ in ((S5 + 9, 1), (S5 + 10, 0.1), (S5 + 11, 1), (S5 + 19, 1), (S5 + 20, 1.35), (S6 - 1, 1.35)):
    K(leyes, "scale", f, (1 if s_ < 1.2 else 1.2, 1, s_))

# ---------- keeper animation ----------
Z0 = TOP + KS
def tilt_lift(deg): return KS * (math.cos(R(deg)) + math.sin(R(deg)) - 1)
def pose(f, rx=0, rz=0, dz=0.0, sz=1.0):
    K(keeper, "rotation_euler", f, (R(rx), 0, R(rz)))
    K(keeper, "location", f, (KX, KY, Z0 + tilt_lift(abs(rx)) + dz))
    K(keeper, "scale", f, (1 / math.sqrt(sz), 1 / math.sqrt(sz), sz))
def hop(f, rx, rz, hgt=0.4):
    pose(f, rx, rz); pose(f + 3, rx, rz, -0.03, 0.85); pose(f + 8, rx, rz, hgt, 1.12); pose(f + 13, rx, rz, -0.02, 0.88); pose(f + 17, rx, rz)
def blink(f):
    for e in eyes:
        K(e, "scale", f - 1, (1, 1, 1)); K(e, "scale", f + 1, (1, 1, 0.08)); K(e, "scale", f + 3, (1, 1, 1))
    for p in pups:
        K(p, "scale", f - 1, (1, 1, 1)); K(p, "scale", f + 1, (1, 1, 0.05)); K(p, "scale", f + 3, (1, 1, 1))
pose(1); pose(14)
pose(22, -13, 42)                      # looks up at where the tower will be
for f in pops[:5]:                     # little bounce with each piece
    pose(f + 1, -13, 42); pose(f + 4, -13, 42, 0.07, 1.05); pose(f + 7, -13, 42)
hop(84, -13, 42, 0.45)                 # the lamp lights
pose(104, -13, 42); pose(S3 - 2, -13, 42)
pose(S3, 0, 0); pose(S3 + 14, 0, 0)    # shot 3: faces us, proud
pose(S3 + 20, 0, 0, 0, 1.1); pose(S3 + 30, 0, 0, 0, 1.1); pose(S3 + 36, 0, 0)
hop(214, 0, 0, 0.35)                   # "the greatest storm"
pose(240, 0, 0); pose(252, -15, -25)   # notices the sky
pose(S4 - 1, -15, -25)
K(keeper, "location", S4, (KX, KY, -60))
for f in (10, 58, 100, S3 + 8, S3 + 60, 246): blink(f)
K(hat, "rotation_euler", 1, (R(-6), R(5), 0))
for f in (88, 92, 97, 218, 222, 228):
    K(hat, "location", f, (0, 0, KS + (0.12 if f in (92, 222) else 0)))
# boat: bob, doubters shake heads in shot 2, gone after
for f in range(S1, S3, 12):
    k = (f - S1) // 12
    bx, by = ((2.4, 3.0) if f < S2 else (-0.85, -5.0))
    K(boat, "rotation_euler", f, (0, R(4 if k % 2 else -4), 0)); K(boat, "location", f, (bx, by, 0.05 + (0.04 if k % 2 else 0)))
K(boat, "location", S2 - 1, (2.4, 3.0, 0.05)); K(boat, "location", S2, (-0.85, -5.0, 0.05))
K(boat, "location", S3 - 1, (-0.85, -5.0, 0.05)); K(boat, "location", S3, (-0.85, -5.0, -60))
for i, p in enumerate(people):
    K(p, "rotation_euler", S2 + 3 + i * 2, (0, 0, 0))
    for k, f in enumerate(range(S2 + 8 + i * 2, S2 + 44, 5)):
        K(p, "rotation_euler", f, (0, 0, R(24 if k % 2 else -24)))
    K(p, "rotation_euler", S2 + 48, (0, 0, 0))
# floating hat at dawn
K(hat2, "location", S6 - 1, (-0.7, -4.4, -60))
for k, f in enumerate(range(S6, END + 1, 12)):
    K(hat2, "location", f, (-0.7 + k * 0.015, -4.4, 0.03 + (0.03 if k % 2 else 0)))
    K(hat2, "rotation_euler", f, (R(5 if k % 2 else -4), R(-6 if k % 2 else 5), R(20 + k * 3)))

# ---------- render settings ----------
prefs.keyframe_new_interpolation_type = OLD_INTERP
sc.render.engine = 'BLENDER_EEVEE'
sc.render.resolution_x = 1080; sc.render.resolution_y = 1920; sc.render.resolution_percentage = 50
sc.render.fps = 24; sc.frame_start = 1; sc.frame_end = END
sc.view_settings.view_transform = 'Standard'
sc.render.image_settings.file_format = 'PNG'
try:
    sc.eevee.use_raytracing = True
    sc.eevee.taa_render_samples = 32
except Exception as e:
    pass
sc.frame_set(1)
result = {"build_s": round(time.time() - T0, 2), "objects": len(sc.objects), "frames": END}
