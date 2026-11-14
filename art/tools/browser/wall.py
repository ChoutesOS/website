import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.ndimage import gaussian_filter
from PIL import Image
W, H = 2560, 1440
rng = np.random.default_rng(2611)
yy, xx = np.mgrid[0:H, 0:W] / H
# A mid-tone colour field (readable with white text, calm next to dark and light windows).
def blob(cx, cy, r):
    return np.exp(-(((xx - cx) ** 2 + (yy - cy) ** 2) / r ** 2))
c1 = np.array([0.36, 0.20, 0.78]); c2 = np.array([0.62, 0.36, 0.92]); c3 = np.array([0.20, 0.16, 0.42]); c4 = np.array([0.86, 0.50, 0.86])
img = c3[None, None, :] * np.ones((H, W, 3))
for col, (cx, cy, r, a) in [(c1, (0.4, 0.3, 0.9, 0.9)), (c2, (1.3, 0.75, 0.75, 0.8)), (c4, (1.55, 0.05, 0.45, 0.55)), (c1, (0.2, 1.1, 0.6, 0.6))]:
    w = blob(cx, cy, r)[..., None] * a
    img = img * (1 - w) + col * w
img += (rng.standard_normal((H, W, 1)) * 0.006)
img = np.clip(img, 0, 1)
f = gaussian_filter(rng.standard_normal((180, 320)), 14)
fig = plt.figure(figsize=(W / 100, H / 100), dpi=100)
ax = fig.add_axes([0, 0, 1, 1]); ax.axis("off")
ax.imshow(img, extent=(0, 320, 180, 0), interpolation="bilinear")
ax.contour(np.arange(320), np.arange(180), f, levels=30, colors=["#FFFFFF"], linewidths=0.9, alpha=0.10,
           linestyles="solid", negative_linestyles="solid")
ax.set_xlim(0, 319); ax.set_ylim(179, 0)
fig.savefig("wall.png", dpi=100); plt.close(fig)
Image.open("wall.png").convert("RGB").resize((W, H), Image.LANCZOS).save("newtab-wallpaper.jpg", quality=88)
Image.open("newtab-wallpaper.jpg").resize((960, 540)).save("/tmp/claude-0/-home-claude/849c2748-1050-5344-b494-7bef77c17ec6/scratchpad/chk/bw.png")
