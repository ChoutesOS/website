"""Animated Choutes Project mascot (the stick figure of the boot splash), as sprite sheets:
wave (hello), celebrate (a happy jump), walk (busy). Each frame is drawn as SVG in the style
of the mascot and rendered with rsvg-convert."""
import math, subprocess, io, sys
from pathlib import Path
from PIL import Image

OUT = Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
FW, FH = 220, 340           # viewBox of a frame
SCALE = 1.0                 # 220 x 340 pixels per frame
GROUND = 322
ARM = 46; THIGH = 44; SHIN = 44; TORSO = 84; NECK_TO_HEAD = 42; HEAD_R = 40

DEFS = """<defs>
<radialGradient id="h" cx="38%" cy="32%" r="70%"><stop offset="0" stop-color="#EDE4FF"/><stop offset="0.55" stop-color="#C6AEFF"/><stop offset="1" stop-color="#9C7BF5"/></radialGradient>
<linearGradient id="b" gradientUnits="userSpaceOnUse" x1="0" y1="60" x2="0" y2="290"><stop offset="0" stop-color="#9B6BFA"/><stop offset="1" stop-color="#6A2DEB"/></linearGradient>
<radialGradient id="s" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#000" stop-opacity=".28"/><stop offset="1" stop-color="#000" stop-opacity="0"/></radialGradient>
</defs>"""

def vec(a, l):
    r = math.radians(a)
    return (math.sin(r) * l, math.cos(r) * l)

def frame_svg(p):
    """p: pose. hip (x, y), lean (torso angle from straight up, + to the right), head tilt,
    arms and legs: (upper, lower) angles from straight down (+ to the right)."""
    hx, hy = p["hip"]
    lean = math.radians(p.get("lean", 0))
    neck = (hx + math.sin(lean) * TORSO, hy - math.cos(lean) * TORSO)
    shoulder = (hx + math.sin(lean) * (TORSO - 20), hy - math.cos(lean) * (TORSO - 20))
    tilt = math.radians(p.get("tilt", 0) + p.get("lean", 0))
    head = (neck[0] + math.sin(tilt) * NECK_TO_HEAD, neck[1] - math.cos(tilt) * NECK_TO_HEAD)

    def limb(start, a1, a2, l1, l2):
        d1 = vec(a1, l1); j = (start[0] + d1[0], start[1] + d1[1])
        d2 = vec(a1 + a2, l2); e = (j[0] + d2[0], j[1] + d2[1])
        return f"M{start[0]:.1f} {start[1]:.1f} L{j[0]:.1f} {j[1]:.1f} L{e[0]:.1f} {e[1]:.1f}"

    paths = [
        limb((hx, hy), *p["lleg"], THIGH, SHIN),
        limb((hx, hy), *p["rleg"], THIGH, SHIN),
        f"M{hx:.1f} {hy:.1f} L{neck[0]:.1f} {neck[1]:.1f}",
        limb(shoulder, *p["larm"], ARM, ARM),
        limb(shoulder, *p["rarm"], ARM, ARM),
    ]
    lift = max(0.0, GROUND - 8 - (hy + THIGH + SHIN))     # height above the ground
    sh = max(0.45, 1 - lift / 120)
    hl = (head[0] - 13, head[1] - 16)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {FW} {FH}" width="{FW}" height="{FH}">{DEFS}'
            f'<ellipse cx="{hx:.1f}" cy="{GROUND + 4}" rx="{46 * sh:.1f}" ry="{8 * sh:.1f}" fill="url(#s)" opacity="{sh:.2f}"/>'
            '<g fill="none" stroke="url(#b)" stroke-width="15" stroke-linecap="round" stroke-linejoin="round">'
            + "".join(f'<path d="{d}"/>' for d in paths) +
            f'</g><circle cx="{head[0]:.1f}" cy="{head[1]:.1f}" r="{HEAD_R}" fill="url(#h)"/>'
            f'<ellipse cx="{hl[0]:.1f}" cy="{hl[1]:.1f}" rx="12" ry="7" fill="#FFFFFF" opacity=".55" '
            f'transform="rotate(-25 {hl[0]:.1f} {hl[1]:.1f})"/></svg>')

def mix(a, b, t):
    if isinstance(a, tuple):
        return tuple(mix(x, y, t) for x, y in zip(a, b))
    return a + (b - a) * t

def ease(t):
    return 0.5 - 0.5 * math.cos(math.pi * t)

def timeline(keys, frames):
    """keys: [(time 0..1, pose)], looping to the first key at time 1."""
    out = []
    keys = keys + [(1.0, keys[0][1])]
    for f in range(frames):
        t = f / frames
        for (t0, p0), (t1, p1) in zip(keys, keys[1:]):
            if t0 <= t <= t1:
                u = ease((t - t0) / (t1 - t0) if t1 > t0 else 0)
                out.append({k: mix(p0[k], p1[k], u) for k in p0})
                break
    return out

STAND_HIP = (110.0, 230.0)
base = {"hip": STAND_HIP, "lean": 0.0, "tilt": 0.0,
        "lleg": (-16.0, 0.0), "rleg": (16.0, 0.0), "larm": (-30.0, -6.0), "rarm": (30.0, 6.0)}

def pose(**kw):
    p = dict(base); p.update(kw); return p

# Wave: the right arm up, the hand waves; a light sway of the body and head.
wave = timeline([
    (0.00, pose(rarm=(122.0, 40.0), larm=(-24.0, -8.0), lean=-2.0, tilt=-4.0)),
    (0.25, pose(rarm=(128.0, 4.0), larm=(-26.0, -6.0), lean=-3.0, tilt=-7.0)),
    (0.50, pose(rarm=(122.0, 40.0), larm=(-24.0, -8.0), lean=-2.0, tilt=-4.0)),
    (0.75, pose(rarm=(128.0, 4.0), larm=(-26.0, -6.0), lean=-3.0, tilt=-7.0)),
], 24)

# Celebrate: crouch, jump with both arms up, land.
crouch = pose(hip=(110.0, 252.0), lleg=(-52.0, 34.0), rleg=(52.0, -34.0), larm=(-48.0, -40.0), rarm=(48.0, 40.0))
air = pose(hip=(110.0, 196.0), lleg=(-12.0, 16.0), rleg=(12.0, -16.0), larm=(-128.0, -10.0), rarm=(128.0, 10.0), tilt=0.0)
apex = pose(hip=(110.0, 186.0), lleg=(-20.0, 34.0), rleg=(20.0, -34.0), larm=(-138.0, -6.0), rarm=(138.0, 6.0), tilt=0.0)
land = pose(hip=(110.0, 244.0), lleg=(-40.0, 26.0), rleg=(40.0, -26.0), larm=(-80.0, -24.0), rarm=(80.0, 24.0))
celebrate = timeline([(0.00, base), (0.16, crouch), (0.34, air), (0.46, apex), (0.60, air), (0.74, land), (0.86, base)], 26)

# Walk on the spot (busy): legs and arms swing, the body bobs.
walk = timeline([
    (0.00, pose(hip=(110.0, 232.0), lleg=(-24.0, 6.0), rleg=(24.0, 22.0), larm=(28.0, 20.0), rarm=(-28.0, 30.0), lean=4.0)),
    (0.25, pose(hip=(110.0, 226.0), lleg=(2.0, 30.0), rleg=(-2.0, 2.0), larm=(4.0, 10.0), rarm=(-4.0, 12.0), lean=4.0)),
    (0.50, pose(hip=(110.0, 232.0), lleg=(24.0, 22.0), rleg=(-24.0, 6.0), larm=(-28.0, 30.0), rarm=(28.0, 20.0), lean=4.0)),
    (0.75, pose(hip=(110.0, 226.0), lleg=(-2.0, 2.0), rleg=(2.0, 30.0), larm=(-4.0, 12.0), rarm=(4.0, 10.0), lean=4.0)),
], 16)

def render(name, frames):
    w, h = int(FW * SCALE), int(FH * SCALE)
    sheet = Image.new("RGBA", (w * len(frames), h), (0, 0, 0, 0))
    for i, p in enumerate(frames):
        png = subprocess.run(["rsvg-convert", "-w", str(w), "-h", str(h)], input=frame_svg(p).encode(),
                             capture_output=True, check=True).stdout
        sheet.alpha_composite(Image.open(io.BytesIO(png)).convert("RGBA"), (i * w, 0))
    sheet.save(OUT / f"{name}.png", optimize=True)
    (OUT / f"{name}.svg").write_text(frame_svg(frames[0]))
    print(name, len(frames), "frames", sheet.size)

render("wave", wave)
render("celebrate", celebrate)
render("walk", walk)
