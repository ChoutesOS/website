import io, subprocess, sys
from PIL import Image
SVG = "/tmp/b/assets/logo/choutes-icon.svg"
W = int(sys.argv[1]) if len(sys.argv) > 1 else 32
png = subprocess.run(["rsvg-convert", "-w", str(W * 8), SVG], capture_output=True, check=True).stdout
big = Image.open(io.BytesIO(png)).convert("RGBA")
H = round(big.height / big.width * W)
H += H % 2
im = big.resize((W, H), Image.LANCZOS)
px = im.load()
def on(p): return p[3] >= 110
def rgb(p):
    a = p[3] / 255
    # pixels at the edge: mixed with a dark terminal background, so the edge is not grey
    return tuple(int(c * a + 18 * (1 - a)) if a < 1 else c for c in p[:3])
out = []
for y in range(0, H, 2):
    line = ""
    for x in range(W):
        t, b = px[x, y], px[x, y + 1]
        if on(t) and on(b):
            line += "\x1b[38;2;%d;%d;%dm\x1b[48;2;%d;%d;%dm▀" % (*rgb(t), *rgb(b))
        elif on(t):
            line += "\x1b[49m\x1b[38;2;%d;%d;%dm▀" % rgb(t)
        elif on(b):
            line += "\x1b[49m\x1b[38;2;%d;%d;%dm▄" % rgb(b)
        else:
            line += "\x1b[0m "
    out.append(line.rstrip(" ") + "\x1b[0m")
# strip trailing spaces only after reset
open("logo.ansi", "w").write("\n".join(out) + "\n")
print(W, H // 2)
