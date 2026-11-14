import re, sys
from PIL import Image, ImageDraw
txt = open(sys.argv[1]).read().splitlines()
CW, CH = 9, 18
rows = len(txt); cols = 40
im = Image.new("RGB", (cols * CW, rows * CH), (18, 16, 24)); d = ImageDraw.Draw(im)
for r, line in enumerate(txt):
    fg = (220, 220, 220); bg = None; c = 0
    for tok in re.findall(r"\x1b\[[0-9;]*m|.", line):
        if tok.startswith("\x1b["):
            codes = tok[2:-1].split(";")
            if codes == ["0"]: fg, bg = (220,220,220), None
            elif codes[:2] == ["38", "2"]: fg = tuple(map(int, codes[2:5]))
            elif codes[:2] == ["48", "2"]: bg = tuple(map(int, codes[2:5]))
            elif codes == ["49"]: bg = None
            continue
        x, y = c * CW, r * CH
        if bg: d.rectangle([x, y, x + CW - 1, y + CH - 1], fill=bg)
        if tok == "▀": d.rectangle([x, y, x + CW - 1, y + CH // 2 - 1], fill=fg)
        elif tok == "▄": d.rectangle([x, y + CH // 2, x + CW - 1, y + CH - 1], fill=fg)
        c += 1
im.save(sys.argv[2])
