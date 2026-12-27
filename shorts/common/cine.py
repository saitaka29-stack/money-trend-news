"""縦書き明朝の字幕・計測線・きらめき・和風の音楽（04・05の direct.py から使う）"""
import math, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
W = sys.argv[2]; WH, GO, DK = (255, 253, 246), (255, 214, 92), (28, 14, 22)
_f, _c = {}, {}
def font(n, b=True): return _f.setdefault((n, b), ImageFont.truetype(f"{W}/ShipporiMincho-{'ExtraBold' if b else 'Bold'}.ttf", n))
def parts(s):
    out, cur, g = [], "", False
    for ch in s + "]":
        if ch in "[]":
            if cur: out.append((cur, g))
            cur, g = "", ch == "["
        else: cur += ch
    return out
def _glow(mask, col, r, k):
    a = np.asarray(mask.filter(ImageFilter.GaussianBlur(r)), np.float32) * k; im = Image.new("RGBA", mask.size, col + (0,)); im.putalpha(Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))); return im
def _layer(size, draw):
    """draw(ImageDraw, 色を使うか) → 影つきの文字レイヤー"""
    m = Image.new("L", size, 0); draw(ImageDraw.Draw(m), False); im = _glow(m, DK, 26, 1.5); im.alpha_composite(_glow(m, DK, 7, 1.9))
    t = Image.new("RGBA", size, (255, 255, 255, 0)); draw(ImageDraw.Draw(t), True); im.alpha_composite(t); return im
def vlayer(cols, size):
    k = ("v", tuple(cols), size)
    if k not in _c:
        f = font(size); step = int(size * 1.34); h = max(int(sum(f.getlength(p, direction="ttb") for p, _ in parts(c))) for c in cols) + 160; w = step * len(cols) + 160
        def draw(d, col):
            for j, c in enumerate(cols):
                y = 80; x = w - 80 - step * (j + .5)
                for p, g in parts(c): d.text((x, y), p, font=f, direction="ttb", anchor="mt", fill=(GO if g else WH) if col else 255); y += f.getlength(p, direction="ttb")
        _c[k] = _layer((w, h), draw)
    return _c[k]
def hlayer(s, size, bold=True):
    k = ("h", s, size, bold)
    if k not in _c:
        f = font(size, bold); w = int(sum(f.getlength(p) for p, _ in parts(s))) + 160
        def draw(d, col):
            x = 80
            for p, g in parts(s): d.text((x, 80 + size * .6), p, font=f, anchor="lm", fill=(GO if g else WH) if col else 255); x += f.getlength(p)
        _c[k] = _layer((w, int(size * 1.2) + 160), draw)
    return _c[k]
def sm(x): x = max(0., min(1., x)); return x * x * (3 - 2 * x)
def paste(im, L, x, y, a=1., sweep=None):
    if a <= 0: return
    if a < 1 or sweep is not None:
        al = np.asarray(L.getchannel("A"), np.float32) * a
        if sweep is not None: al = al * np.clip((sweep * (L.height + 200) - np.arange(L.height)) / 200, 0, 1)[:, None]
        L = L.copy(); L.putalpha(Image.fromarray(al.astype(np.uint8)))
    im.paste(L, (int(x), int(y)), L)
def vtext(im, t, a, b, cols, x=1000, y=170, size=108, first=False):
    """右上(x,y)から縦書き。筆でなぞるように上から現れる"""
    if not a <= t < b: return
    L = vlayer(cols, size); paste(im, L, x - L.width + 80, y - 80, sm((b - t) / .14), None if first else min(1.2, (t - a) / .30))
def label(im, t, a, b, s, xy, size=52, bold=True):
    if a <= t < b: L = hlayer(s, size, bold); paste(im, L, max(-60, min(1140 - L.width, xy[0] - L.width / 2)), xy[1] - L.height / 2, sm((t - a) / .2) * sm((b - t) / .15))
def note(im, t, a, b, s, y=1500): label(im, t, a, b, s, (540, y), 34, False)
def dim(im, t, a, b, p, q, s, col=GO, side=-1):
    """計測線：p(下)からq(上)へ伸びる"""
    if not a <= t < b: return
    e = sm((t - a) / .45); q2 = (p[0] + (q[0] - p[0]) * e, p[1] + (q[1] - p[1]) * e); d = ImageDraw.Draw(im)
    for w, c in ((13, DK), (6, col)):
        d.line([tuple(p), q2], fill=c, width=w)
        for z in (p, q2): d.line([(z[0] - 22, z[1]), (z[0] + 22, z[1])], fill=c, width=w)
    L = hlayer(s, 60)
    if side == 0: paste(im, L, q[0] - L.width / 2, q[1] - 50 - L.height / 2, sm((t - a - .25) / .2) * sm((b - t) / .15)); return
    paste(im, L, (p[0] + q[0]) / 2 + (30 - 80 if side > 0 else -L.width + 80 - 30), (p[1] + q[1]) / 2 - L.height / 2, sm((t - a - .25) / .2) * sm((b - t) / .15))
def star(im, xy, k, seed=0):
    """十字のきらめき"""
    if k <= .02: return
    r = int(150 * k) + 2; g = np.mgrid[-r:r + 1, -r:r + 1].astype(np.float32); Y, X = abs(g[0]) / r, abs(g[1]) / r
    v = np.clip(np.exp(-X * 6 - Y * 60) + np.exp(-Y * 6 - X * 60) + 1.2 * np.exp(-(X ** 2 + Y ** 2) * 26), 0, 1) * np.clip(1.0 - np.maximum(X, Y), 0, 1)
    L = Image.new("RGBA", (2 * r + 1,) * 2, (255, 240, 190, 0)); L.putalpha(Image.fromarray((v * 255).astype(np.uint8))); im.paste(L, (int(xy[0] - r), int(xy[1] - r)), L)
_v = None
def grade(im):
    """周辺をわずかに暗く、上を少し沈めて文字を読みやすく"""
    global _v
    if _v is None:
        y, x = np.mgrid[0:1920, 0:1080].astype(np.float32); d = np.hypot((x - 540) / 900, (y - 960) / 1350); _v = Image.fromarray((np.clip((d - .55) * .55, 0, .34) * 255 + np.clip(1 - y / 700, 0, 1) * 26).astype(np.uint8))
    im.paste((24, 12, 26), (0, 0), _v)

# ---------- 音楽 ----------
R = 48000; rng = np.random.default_rng(3)
def koto(fq, d=2.4, bright=.5):
    """弦をはじく音（カープラス・ストロング法）"""
    n = max(2, int(R / fq)); m = int(d * R / n) + 1; b = rng.uniform(-1, 1, n); b = np.convolve(np.r_[b, b], np.ones(3) / 3, "same")[:n]; out = []
    for _ in range(m): out.append(b); b = .996 * (bright * b + (1 - bright) * np.roll(b, 1))
    x = np.concatenate(out)[:int(d * R)]; return x * np.minimum(1, np.arange(len(x)) / 40) * np.linspace(1, 0, len(x)) ** .5
def taiko(d=1.1, f=62): t = np.arange(int(d * R)) / R; return np.sin(2 * np.pi * (f * t + 9 * (1 - np.exp(-t * 22)) / 4)) * np.exp(-t * 5.5) + .12 * rng.standard_normal(len(t)) * np.exp(-t * 60)
def bgm_wa(END, prog=((50, 57, 62), (46, 53, 62), (48, 55, 64), (45, 57, 62)), bars=12):
    """動画と同じ長さで、つなぎ目なく回る和風の曲"""
    N = int(END * R); out = np.zeros(N); bar = END / bars; mid = lambda m: 440 * 2 ** ((m - 69) / 12)
    def add(t, x, g): np.add.at(out, (int(t * R) + np.arange(len(x))) % N, x * g)
    SCALE = [62, 64, 67, 69, 72, 74, 76, 79, 81]; pat = [0, 3, 5, 4, 3, 1, 2, 3]
    for b in range(bars):
        c = prog[b % 4]; t0 = b * bar; n = int(bar * 1.5 * R); tt = np.arange(n) / R; e = np.sin(np.pi * np.arange(n) / n) ** 1.2
        for m in c: add(t0 - bar * .25, sum(np.sin(2 * np.pi * mid(m) * k * (1 + q) * tt) / k ** 1.7 for k in (1, 2, 3) for q in (-.0016, .0016)) * e, .030)
        for k, p in enumerate(pat):
            if (b % 2 and k in (1, 4)) or (b % 4 == 3 and k > 5): continue
            m = SCALE[(p + (b % 4) * 2 - (b % 3)) % 9]; add(t0 + k * bar / 8, koto(mid(m)), .20 if k in (0, 4) else .13)
        add(t0, koto(mid(c[0] - 12), 3, .5), .26); add(t0, taiko(), .30); add(t0 + bar * .625, taiko(.7, 74), .15)
    x = rng.standard_normal(N); fq = np.fft.rfftfreq(N, 1 / R); sp = np.fft.rfft(x); sp *= 1 / (1 + (fq / 420) ** 1.6); x = np.fft.irfft(sp, N); x /= abs(x).max()
    return out + x * .30 * (.55 + .45 * np.sin(2 * np.pi * np.arange(N) / N * 5)) ** 2
def boom(g=1.):
    a = taiko(1.8, 44); b = taiko(1.0, 88); a[:len(b)] += .5 * b
    return a * g
def splash(d=1.8): n = int(d * R); x = np.convolve(rng.standard_normal(n), np.ones(5) / 5, "same"); return x * np.exp(-np.arange(n) / R * 2.6) * np.minimum(1, np.arange(n) / 900)
def shine(up=True): f = [1175, 1319, 1568, 1760, 2093, 2349]; f = f if up else f[::-1]; x = np.zeros(int(1.8 * R)); [x.__setitem__(slice(int(i * .055 * R), int(i * .055 * R) + int(1.2 * R)), x[int(i * .055 * R):int(i * .055 * R) + int(1.2 * R)] + koto(q, 1.2, .6)) for i, q in enumerate(f)]; return x
