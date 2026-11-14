from PIL import Image, ImageDraw, ImageFont
import sys
A = "/tmp/b3w/assets"
tier_size = [96,128,160,192,224,256,288,320,384,448]
tw = [101,134,168,202,235,269,302,336,403,470]; th = [45,60,76,91,106,121,136,151,181,211]
def font(size, bold=False):
    return ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf" % ("-Bold" if bold else ""), size)
def mock(sw, sh, light, out):
    d = "plymouth-light" if light else "plymouth"
    bg = (244, 241, 250) if light else (11, 10, 19)
    im = Image.new("RGBA", (sw, sh), bg + (255,))
    short = min(sw, sh); target = short * 0.2
    tier = min(range(10), key=lambda k: abs(tier_size[k] - target))
    icon = Image.open(f"{A}/{d}/icon-{tier}.png").convert("RGBA")
    cx, cy = sw / 2, sh / 2
    im.alpha_composite(icon, (int(cx - icon.width / 2), int(cy - icon.height / 2)))
    text = Image.open(f"{A}/{d}/text-{tier}.png").convert("RGBA")
    text_y = int(cy + icon.height / 2 + icon.height * 0.14)
    im.alpha_composite(text, (int(cx - tw[tier] / 2), text_y))
    u = max(short / 1080, 0.7)
    col = (lambda t: tuple(int(x * 255) for x in t))
    T = col((0.118, 0.106, 0.165)) if light else col((0.96, 0.95, 0.98))
    N = col((0.32, 0.30, 0.42)) if light else col((0.74, 0.72, 0.82))
    L = col((0.38, 0.36, 0.48)) if light else col((0.64, 0.62, 0.72))
    dr = ImageDraw.Draw(im)
    ui_y = int(text_y + th[tier] + short * 0.045)
    ft = font(int(20 * u * 1.33), True); fn = font(int(13 * u * 1.33)); fs = font(int(11 * u * 1.33))
    t = "Updating Choutes Project"; w = dr.textlength(t, font=ft); dr.text((cx - w / 2, ui_y), t, font=ft, fill=T)
    tb = dr.textbbox((0, 0), t, font=ft); note_y = ui_y + (tb[3] - tb[1]) + int(6 * u) + 6
    t2 = "Do not turn off your computer. It restarts by itself when the update is done."
    w = dr.textlength(t2, font=fn); dr.text((cx - w / 2, note_y), t2, font=fn, fill=N)
    nb = dr.textbbox((0, 0), t2, font=fn)
    bw, bh = int(short * 0.30), max(int(5 * u), 4)
    bx, by = int(cx - bw / 2), note_y + (nb[3] - nb[1]) + int(18 * u) + 4
    track = Image.open(f"{A}/{d}/bar-track.png").convert("RGBA").resize((bw, bh))
    fill = Image.open(f"{A}/{d}/bar-fill.png").convert("RGBA").resize((int(bw * 0.42), bh))
    im.alpha_composite(track, (bx, by)); im.alpha_composite(fill, (bx, by))
    dr.text((bx + bw + int(12 * u), by - 6), "42%", font=fs, fill=N)
    lines = ["(212/487) upgrading mesa", "(213/487) upgrading lib32-mesa", "(214/487) upgrading plasma-workspace"]
    ly = by + bh + int(20 * u)
    for i, l in enumerate(lines):
        w = dr.textlength(l, font=fs); a = 0.45 + 0.55 * (i + 1) / 3
        c = tuple(int(bg[k] + (L[k] - bg[k]) * a) for k in range(3))
        dr.text((cx - w / 2, ly + i * int(20 * u)), l, font=fs, fill=c)
    im.convert("RGB").save(out)
S = "/tmp/claude-0/-home-claude/849c2748-1050-5344-b494-7bef77c17ec6/scratchpad/chk/"
mock(1920, 1080, False, S + "up-dark.png"); mock(1920, 1080, True, S + "up-light.png"); mock(1366, 768, False, S + "up-768.png")
