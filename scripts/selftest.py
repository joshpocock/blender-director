"""End-to-end test without the connector: builds a small scene with the toybox kit in headless Blender,
renders 3 small frames and checks they are not blank.

    python scripts/selftest.py [--blender <path>] [--out selftest_out]
"""
import argparse, os, subprocess, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from doctor import find_blender  # noqa: E402

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

SCENE = """
exec(compile(open(r"{kit}", encoding="utf-8").read(), "toybox.py", "exec"), globals())
new_scene("Selftest", portrait=True, scale=25)
L = sky_and_lights()
time_of_day(L, 1, "day")
s, mods = sea()
rock("Island", 1.0, loc=(0, 0, -0.15), scale=(1.6, 1.3, 0.6))
root, pieces, top = striped_tower("Tower", loc=(0.3, 0, 0.45))
for i, p in enumerate(pieces):
    pop_in(p, 4 + i * 3)
hero = character("Hero", loc=(-0.9, -0.7, 0.45))
hop(hero, 20, tilt=-12, turn=40)
blink(hero, 10)
cam = camera()
shot(cam, 1, 36, (0, -12.0, 2.6), (0, -10.8, 2.5))
bpy.context.scene.frame_end = 36
print("SECONDS", check_frames([1, 18, 36], r"{out}", scale=25))
"""


def main(argv=None):
    ap = argparse.ArgumentParser(description="Headless Blender selftest for the toybox kit.")
    ap.add_argument("--blender")
    ap.add_argument("--out", default="selftest_out")
    a = ap.parse_args(argv)
    b = find_blender(a.blender)
    if not b:
        print("Blender not found. Run scripts/doctor.py.")
        return 2
    out = os.path.abspath(a.out)
    os.makedirs(out, exist_ok=True)
    code = SCENE.format(kit=os.path.join(HERE, "kit", "toybox.py"), out=out)
    r = subprocess.run([b, "-b", "--factory-startup", "--python-expr", code], capture_output=True, text=True, timeout=600)
    pngs = sorted(f for f in os.listdir(out) if f.startswith("check_") and f.endswith(".png"))
    if r.returncode != 0 or len(pngs) < 3:
        print(r.stdout[-2000:], r.stderr[-2000:])
        print("FAIL")
        return 1
    try:
        from PIL import Image, ImageStat
        for f in pngs:
            sd = ImageStat.Stat(Image.open(os.path.join(out, f)).convert("L")).stddev[0]
            if sd < 5:
                print(f"FAIL: {f} looks blank")
                return 1
    except ImportError:
        pass
    print("PASS", [l for l in r.stdout.splitlines() if l.startswith("SECONDS")], out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
