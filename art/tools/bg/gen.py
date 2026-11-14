import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.ndimage import gaussian_filter
from PIL import Image, ImageFilter
W, H = 3840, 2160
rng = np.random.default_rng(1307)
f = gaussian_filter(rng.standard_normal((270, 480)), 18)
f += 0.4 * gaussian_filter(rng.standard_normal((270, 480)), 7)
f = (f - f.min()) / (f.max() - f.min())
yy, xx = np.mgrid[0:H, 0:W]
d = np.sqrt(((xx - W * 0.5) / W) ** 2 + ((yy - H * 0.45) / H) ** 2)
def make(name, base_in, base_out, glow, line, alpha):
    img = np.zeros((H, W, 3))
    t = np.clip(d / 0.75, 0, 1)[..., None]
    img = np.array(base_in) * (1 - t) + np.array(base_out) * t
    g = np.exp(-(d / 0.33) ** 2)[..., None]
    img = img + np.array(glow) * g
    img = np.clip(img, 0, 1)
    fig = plt.figure(figsize=(W / 100, H / 100), dpi=100)
    ax = fig.add_axes([0, 0, 1, 1]); ax.axis("off")
    ax.imshow(img, extent=(0, 480, 270, 0), interpolation="bilinear")
    ax.contour(np.arange(480), np.arange(270), f, levels=46, colors=[line],
               linewidths=1.1, alpha=alpha, linestyles="solid", negative_linestyles="solid")
    ax.set_xlim(0, 479); ax.set_ylim(269, 0)
    fig.savefig(f"/home/claude/v5/bg/{name}.png", dpi=100); plt.close(fig)
    im = Image.open(f"/home/claude/v5/bg/{name}.png").convert("RGB").resize((W, H), Image.LANCZOS)
    im.save(f"/home/claude/v5/bg/{name}.jpg", quality=92)
    im.filter(ImageFilter.GaussianBlur(48)).save(f"/home/claude/v5/bg/{name}-blur.jpg", quality=90)
make("dark", (0.13, 0.07, 0.30), (0.05, 0.03, 0.11), (0.20, 0.08, 0.32), "#B9A0FF", 0.30)
make("light", (0.97, 0.95, 1.0), (0.88, 0.84, 0.97), (0.0, 0.0, 0.0), "#7A52E0", 0.28)
