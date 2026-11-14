#!/usr/bin/env python3
"""Builds installer slide artwork (2000x1000 JPG) from real screenshots of Choutes Project.

The background is the screenshot itself, blurred and darkened; the screenshot (or the window
cropped from it) sits on the right as a card with rounded corners and a soft shadow. The left
side stays dark for the text of the slide.
usage: shotslides.py SHOTS_DIR OUT_DIR"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance

SHOTS = Path(sys.argv[1])
OUT = Path(sys.argv[2])
W, H = 2000, 1000
BOX = (770, 110, 1950, 890)  # where the card may go (right side)


def load(name):
    return Image.open(SHOTS / name).convert("RGB")


def background(img):
    bg = img.copy()
    s = max(W / bg.width, H / bg.height)
    bg = bg.resize((round(bg.width * s), round(bg.height * s)), Image.LANCZOS)
    left, top = (bg.width - W) // 2, (bg.height - H) // 2
    bg = bg.crop((left, top, left + W, top + H))
    bg = bg.filter(ImageFilter.GaussianBlur(28))
    bg = ImageEnhance.Brightness(bg).enhance(0.42)
    # A darker left side for the text.
    shade = Image.new("L", (W, 1))
    for x in range(W):
        t = max(0.0, 1 - x / (W * 0.6))
        shade.putpixel((x, 0), int(150 * t))
    shade = shade.resize((W, H))
    black = Image.new("RGB", (W, H), (7, 5, 12))
    return Image.composite(black, bg, shade)


def rounded(img, r):
    mask = Image.new("L", img.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, img.width - 1, img.height - 1), r, fill=255)
    return mask


def card(canvas, img, box=BOX, radius=18):
    bw, bh = box[2] - box[0], box[3] - box[1]
    s = min(bw / img.width, bh / img.height)
    w, h = round(img.width * s), round(img.height * s)
    img = img.resize((w, h), Image.LANCZOS)
    x = box[2] - w if w < bw else box[0]
    x = box[0] + (bw - w) // 2 if w < bw else x
    y = box[1] + (bh - h) // 2
    # Shadow.
    sh = Image.new("L", (W, H), 0)
    ImageDraw.Draw(sh).rounded_rectangle((x + 4, y + 18, x + w + 4, y + h + 18), radius, fill=170)
    sh = sh.filter(ImageFilter.GaussianBlur(26))
    canvas.paste(Image.new("RGB", (W, H), (0, 0, 0)), (0, 0), sh)
    mask = rounded(img, radius)
    canvas.paste(img, (x, y), mask)
    ImageDraw.Draw(canvas).rounded_rectangle((x, y, x + w - 1, y + h - 1), radius,
                                             outline=(255, 255, 255, 40), width=2)
    return canvas


def single(name, crop, out):
    src = load(name)
    shot = src.crop(crop) if crop else src
    c = background(src)
    c = card(c, shot)
    c.save(OUT / out, quality=88, optimize=True, progressive=True)
    print(out)


def themes(out):
    dark, light = load("desktop-dark.png"), load("desktop-light.png")
    light = light.resize(dark.size)
    # Diagonal split: dark on the left, light on the right.
    mask = Image.new("L", dark.size, 0)
    w, h = dark.size
    ImageDraw.Draw(mask).polygon([(w * 0.58, 0), (w, 0), (w, h), (w * 0.42, h)], fill=255)
    both = Image.composite(light, dark, mask)
    ImageDraw.Draw(both).line([(w * 0.58, 0), (w * 0.42, h)], fill=(255, 255, 255), width=3)
    c = background(dark)
    c = card(c, both)
    c.save(OUT / out, quality=88, optimize=True, progressive=True)
    print(out)


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    single("welcome.png", (409, 95, 1510, 843), "slide-01-welcome.jpg")
    single("desktop-dark.png", None, "slide-02-desktop.jpg")
    themes("slide-03-themes.jpg")
    single("browser.png", (218, 54, 1685, 877), "slide-04-browser.jpg")
    single("files.png", (579, 138, 1340, 795), "slide-05-files.jpg")
    single("office.png", (385, 122, 1532, 807), "slide-06-office.jpg")
    single("software.png", (359, 65, 1560, 873), "slide-07-store.jpg")
    single("fastfetch.png", (441, 147, 1478, 797), "slide-12-system.jpg")
    single("drivers.png", (469, 96, 1450, 844), "slide-13-drivers.jpg")
    single("settings.png", (494, 129, 1425, 807), "slide-14-settings.jpg")
