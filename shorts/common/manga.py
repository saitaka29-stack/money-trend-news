"""EXR（色・奥行き・向き・素材番号）を、輪郭線と網点のある漫画の絵にする。
使い方: python3 manga.py 作業フォルダ   （W/f/*.exr → W/m/*.png。できている分は飛ばす。4枚ずつ並列）"""
import os, sys
os.environ["OMP_NUM_THREADS"] = "1"
import numpy as np, OpenEXR
from multiprocessing import Pool
from PIL import Image
from scipy.ndimage import gaussian_filter, maximum_filter, minimum_filter, zoom
X, Y = 1080, 1920
srgb = lambda c: np.where(c <= .0031308, c * 12.92, 1.055 * np.clip(c, 1e-6, None) ** (1 / 2.4) - .055)
ss = lambda x, a, b: (lambda v: v * v * (3 - 2 * v))(np.clip((x - a) / (b - a), 0, 1))
def load(p):
    ch = {k.split(".", 1)[1]: v.pixels.astype(np.float32) for q in OpenEXR.File(p, separate_channels=True).parts for k, v in q.channels.items()}
    v = lambda n, c: np.dstack([ch[f"{n}.{q}"] for q in c])
    return v("Combined", "RGB"), v("Diffuse Color", "RGB"), v("Normal", "XYZ"), ch["Depth.Z"], ch["Material Index.X"]
def up(a): return zoom(a, (Y / a.shape[0], X / a.shape[1]), order=1)
def manga(p):
    rgb, alb, nor, dep, idx = load(p); dep = np.clip(dep, .1, 500)
    lum = lambda c: c @ np.array([.3, .59, .11], np.float32)
    sh = gaussian_filter(lum(rgb) / np.maximum(lum(alb), .04), .9)
    # 輪郭線：奥行きの折れ目・面の向きの変わり目・素材の変わり目
    iz = 1 / dep; lap = np.zeros_like(iz)
    for ax in (0, 1): lap = np.maximum(lap, np.abs(np.roll(iz, 1, ax) + np.roll(iz, -1, ax) - 2 * iz) / iz)
    nd = np.zeros_like(iz); md = np.zeros_like(iz)
    for ax in (0, 1):
        nd = np.maximum(nd, 1 - (nor * np.roll(nor, 1, ax)).sum(2)); md = np.maximum(md, np.abs(idx - np.roll(idx, 1, ax)))
    cheek = maximum_filter((idx < .5) & (dep < 200), 3)
    far = np.clip(16 / dep, .25, 1)                      # 遠くの細かい物は線を細く
    line = np.maximum.reduce([ss(lap, .03, .09), ss(nd, .35, .8) * ~cheek * .9, ss(md, .4, 1) * ~cheek]) * far
    line[[0, -1]] = 0; line[:, [0, -1]] = 0
    thick = maximum_filter(line, 2); L = ss(gaussian_filter(up(thick), 1.1), .3, .62)[..., None]
    # 平らに塗った色 ＋ 影は網点
    base = np.clip(srgb(np.clip(up3(alb), 0, 1)), 0, 1); s = up(sh)
    yy, xx = np.mgrid[0:Y, 0:X].astype(np.float32); u, v = (xx + yy) / 13.5, (xx - yy) / 13.5
    dot = (np.cos(np.pi * u) * np.cos(np.pi * v)) ** 2    # 0〜1の山。影が濃いほど大きい点になる
    amt = ss(-s, -.95, -.35) * .62; tone = ss(dot, 1 - amt - .1, 1 - amt + .1) * (amt > .02)
    deep = ss(-s, -.42, -.3); shade = base * np.array([.62, .55, .74], np.float32)
    c = base * (1 - tone[..., None]) + shade * tone[..., None]; c = c * (1 - deep[..., None] * .75) + shade * .92 * deep[..., None] * .75
    c = c + (1 - c) * (ss(s, 1.25, 1.7) * .35)[..., None]
    c = c * (1 - L) + np.array([.07, .05, .1], np.float32) * L
    return Image.fromarray((np.clip(c, 0, 1) * 255).astype(np.uint8))
def up3(a): return np.dstack([up(a[..., i]) for i in range(3)])
def job(a):
    try: manga(a[0]).save(a[1] + ".tmp", "PNG", compress_level=1); os.replace(a[1] + ".tmp", a[1])
    except Exception as e: return f"{a[0]}: {e!r}"
if __name__ == "__main__":
    W = sys.argv[1]; os.makedirs(f"{W}/m", exist_ok=True)
    J = [(f"{W}/f/{n}", f"{W}/m/{n[:4]}.png") for n in sorted(os.listdir(f"{W}/f")) if n.endswith(".exr")]
    J = [j for j in J if not os.path.exists(j[1]) or os.path.getmtime(j[1]) < os.path.getmtime(j[0])]
    with Pool(4) as p: bad = [r for r in p.imap_unordered(job, J) if r]
    print(len(J), "枚", *bad[:3], sep="\n"); sys.exit(bool(bad))
