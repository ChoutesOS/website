"""Light boot splash of Choutes Project from the dark one: dark lettering, purple sparkles and
glow, a light lavender background, and dark messages."""
import re, shutil, sys
from pathlib import Path
from PIL import Image
src, dst = Path(sys.argv[1]), Path(sys.argv[2])
shutil.rmtree(dst, ignore_errors=True); dst.mkdir(parents=True)
INK = (30, 27, 42)
def recolor(img, fn):
    img = img.convert("RGBA"); px = img.load()
    for y in range(img.height):
        for x in range(img.width):
            r, g, b, a = px[x, y]
            if a: px[x, y] = fn(r, g, b, a)
    return img
def lum(r, g, b): return 0.299 * r + 0.587 * g + 0.114 * b
for f in sorted(src.iterdir()):
    n = f.name
    if n.endswith(".png"):
        im = Image.open(f)
        if n.startswith("text-"):
            im = recolor(im, lambda r, g, b, a: (*INK, a))
        elif n.startswith("star-"):
            im = recolor(im, lambda r, g, b, a: (124, 70, 243, a))
        elif n.startswith("halo-"):
            im = recolor(im, lambda r, g, b, a: (155, 107, 250, int(a * 0.85)))
        elif n.startswith("dot-head-"):
            im = recolor(im, lambda r, g, b, a: (124, 70, 243, a) if lum(r, g, b) > 170 else (r, g, b, a))
        elif n.startswith("tittle-"):
            im = recolor(im, lambda r, g, b, a: (140, 92, 245, a))
        elif n.startswith("dot-dim-"):
            im = recolor(im, lambda r, g, b, a: (r, g, b, min(255, int(a * 0.8))))
        im.save(dst / n, optimize=True)
    elif n == "choutes.script":
        s = f.read_text()
        s = s.replace("Window.SetBackgroundTopColor(0.043, 0.039, 0.075);", "Window.SetBackgroundTopColor(0.957, 0.945, 0.980);")
        s = s.replace("Window.SetBackgroundBottomColor(0.043, 0.039, 0.075);", "Window.SetBackgroundBottomColor(0.925, 0.906, 0.965);")
        s = s.replace("pw_img = Image.Text(pw_text, 1, 1, 1);", "pw_img = Image.Text(pw_text, 0.118, 0.106, 0.165);")
        s = s.replace('image = Image.Text(text, 0.86, 0.87, 0.92, 1, "Sans 14");', 'image = Image.Text(text, 0.235, 0.216, 0.318, 1, "Sans 14");')
        assert s.count("0.957, 0.945, 0.980") == 1 and "0.235, 0.216, 0.318" in s and "0.118, 0.106, 0.165" in s
        s = s.replace("// Choutes Project - Plymouth boot splash (Choutes Project)", "// Choutes Project - Plymouth boot splash, light")
        (dst / "choutes-light.script").write_text(s)
    elif n == "choutes.plymouth":
        s = re.sub(r"themes/choutes(?=[/\n])", "themes/choutes-light", f.read_text()).replace("/choutes.script", "/choutes-light.script")
        s = s.replace("Description=Boot splash of Choutes Project", "Description=Light boot splash of Choutes Project")
        (dst / "choutes-light.plymouth").write_text(s)
print(len(list(dst.iterdir())), "files")
