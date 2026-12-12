"""Check that what this skill needs is installed. Standard library only.

    python scripts/doctor.py [--blender "C:/Program Files/Blender Foundation/Blender 5.2/blender.exe"]
"""
import argparse, glob, os, shutil, socket, subprocess, sys


def find_blender(given=None):
    if given and os.path.exists(given):
        return given
    if shutil.which("blender"):
        return shutil.which("blender")
    pats = [r"C:\Program Files\Blender Foundation\Blender*\blender.exe",
            "/Applications/Blender.app/Contents/MacOS/Blender", "/usr/bin/blender", "/snap/bin/blender"]
    for p in pats:
        hits = sorted(glob.glob(p))
        if hits:
            return hits[-1]
    return None


def main(argv=None):
    ap = argparse.ArgumentParser(description="Check Python, ffmpeg, Pillow and Blender for Blender Director.")
    ap.add_argument("--blender")
    a = ap.parse_args(argv)
    ok = sys.version_info >= (3, 8)
    print(f"python  {sys.version.split()[0]}  {'ok' if ok else 'need 3.8+'}")
    ff = shutil.which("ffmpeg")
    print(f"ffmpeg  {'ok ' + ff if ff else 'MISSING (needed for the final mp4)'}")
    ok = ok and bool(ff)
    try:
        import PIL
        print(f"pillow  ok {PIL.__version__}")
    except ImportError:
        print("pillow  MISSING (pip install pillow)")
        ok = False
    b = find_blender(a.blender)
    if b:
        try:
            out = subprocess.run([b, "--version"], capture_output=True, text=True, timeout=60).stdout
            v = out.splitlines()[0] if out else "found"
        except Exception as e:
            v = f"found but did not run: {e}"
        print(f"blender {v}  ({b})")
    else:
        print("blender MISSING (free from blender.org; 5.1 or newer for the MCP add-on)")
        ok = False
    bridge = True
    try:
        socket.create_connection(("localhost", 9876), timeout=1).close()
        print("connector bridge  listening on localhost:9876")
    except OSError:
        bridge = False
        print("connector bridge  not listening on localhost:9876 (in Blender: add-on > Start, see references/connector-setup.md)")
    print("elevenlabs key", "set" if os.environ.get("ELEVENLABS_API_KEY") else "not set (optional: record your own voice)")
    if ok and not bridge:
        print("READY FOR HEADLESS ONLY. Start the connector bridge in Blender to build with Claude.")
    else:
        print("ALL GOOD" if ok else "Fix the missing items above.")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
