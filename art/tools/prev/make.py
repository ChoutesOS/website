import subprocess, io
from PIL import Image, ImageDraw, ImageFont, ImageFilter
S = "/tmp/b/assets/logo/choutes-icon.svg"
ICONS = ["/home/claude/v5/icons/choutes-store.svg", "/home/claude/v5/icons/choutes-drivers.svg",
         "/home/claude/v5/icons/choutes-cleaner.svg", "/home/claude/v5/icons/choutes-settings.svg"]
def svg(path, h):
    png = subprocess.run(["rsvg-convert", "-h", str(h), path], capture_output=True, check=True).stdout
    return Image.open(io.BytesIO(png)).convert("RGBA")
import zipfile
z = zipfile.ZipFile("/mnt/user-data/uploads/Choutes Project-Wallpapers-.zip")
def wall(kind):
    return Image.open(io.BytesIO(z.read(f"Choutes Project-Wallpapers-FullHD/FullHD-1920x1080/Choutes Project-Wallpaper-07-kontur-{kind}.jpg"))).convert("RGBA")
font = "/usr/share/fonts/opentype/inter/Inter-Medium.otf"
def desktop(kind, light):
    W, H = 1920, 1080
    im = wall(kind)
    ph, m = 46, 8
    box = (m, H - ph - m, W - m, H - m)
    blur = im.crop(box).filter(ImageFilter.GaussianBlur(18))
    im.paste(blur, box[:2])
    ov = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    fill = (22, 18, 34, 205)   # the panel is dark in both themes
    d.rounded_rectangle(box, 10, fill=fill, outline=(255, 255, 255, 40))
    im = Image.alpha_composite(im, ov)
    y = box[1] + (ph - 30) // 2
    im.alpha_composite(svg(S, 30), (box[0] + 10, y))
    x = box[0] + 56
    for p in ICONS:
        im.alpha_composite(svg(p, 32), (x, box[1] + 7)); x += 46
    d = ImageDraw.Draw(im)
    col = (240, 236, 250)
    f1 = ImageFont.truetype(font, 15); f2 = ImageFont.truetype(font, 12)
    d.text((W - m - 70, box[1] + 6), "10:24", font=f1, fill=col, anchor="ma")
    d.text((W - m - 70, box[1] + 26), "13/11/2026", font=f2, fill=col, anchor="ma")
    return im.convert("RGB")
out = "/home/claude/v5/pkgs/packages/choutes-plasma-theme/"
for kind, light, pre in [("gelap", False, "dark"), ("cerah", True, "light")]:
    im = desktop(kind, light)
    im.save(out + f"{pre}-fullscreenpreview.jpg", quality=90)
    im.resize((800, 450), Image.LANCZOS).save(out + f"{pre}-preview.png")
# SDDM preview: the logo-free background with the lockup.
bg = Image.open("/home/claude/v5/bg/dark.jpg").convert("RGBA").resize((1280, 720), Image.LANCZOS)
lk = svg("/tmp/b/assets/logo/choutes-project-lockup-white.svg", 40)
bg.alpha_composite(lk, (24, 24))
d = ImageDraw.Draw(bg)
d.text((640, 250), "10:24", font=ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-Light.otf", 96), fill=(245, 242, 255), anchor="mm")
d.text((640, 320), "Friday, 13 November", font=ImageFont.truetype(font, 20), fill=(220, 212, 245), anchor="mm")
card = Image.new("RGBA", bg.size, (0, 0, 0, 0)); c = ImageDraw.Draw(card)
c.rounded_rectangle((520, 380, 760, 560), 18, fill=(255, 255, 255, 28), outline=(255, 255, 255, 50))
c.ellipse((610, 398, 670, 458), fill=(150, 96, 248, 255))
c.rounded_rectangle((548, 500, 732, 536), 10, fill=(0, 0, 0, 70), outline=(255, 255, 255, 60))
bg = Image.alpha_composite(bg, card); d = ImageDraw.Draw(bg)
d.text((640, 428), "U", font=ImageFont.truetype(font, 26), fill="white", anchor="mm")
d.text((640, 478), "User", font=ImageFont.truetype(font, 16), fill="white", anchor="mm")
d.text((562, 518), "Password", font=ImageFont.truetype(font, 13), fill=(200, 195, 220), anchor="lm")
bg.convert("RGB").save(out + "sddm-preview.png")
