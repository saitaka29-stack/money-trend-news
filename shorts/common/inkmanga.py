"""2D漫画エンジン（skia）。白黒＋差し色の漫画を、GPUもBlenderも使わずに動かす。
部品：ペン線・スクリーントーン・集中線・描き文字・ふきだし・人物（表情と関節つき）・小物。
動画ごとの内容は各フォルダの scene.py。書き出しは inkrender.py"""
import functools, math, os
import numpy as np, skia
W, H = 1080, 1920
WH, BK, GY = 0xFFFFFFFF, 0xFF15121A, 0xFFB9B6C0
YE, RE, OR, TE = 0xFFFFD21F, 0xFFFF3B3B, 0xFFFF8A1F, 0xFF18B8A6
FD = os.environ.get("INKFONT", "font")
pi, sin, cos = math.pi, math.sin, math.cos
# ---------- 動き ----------
cl = lambda x, a=0., b=1.: max(a, min(b, x))
mix = lambda a, b, k: a + (b - a) * k
def ease(t, a=0., d=.4): x = cl((t - a) / d); return x * x * (3 - 2 * x)
def out(t, a=0., d=.4): return 1 - (1 - cl((t - a) / d)) ** 3
def pop(t, a=0., d=.22):
    x = (t - a) / d
    return 0. if x < 0 else 1. if x >= 1 else 1 + 2.7 * (x - 1) ** 3 + 1.7 * (x - 1) ** 2
def slam(t, a=0., d=.13): return 0. if t < a else 1 + 1.6 * (1 - cl((t - a) / d)) ** 2
def shake(t, a=0., amp=22, d=.35):
    if not a <= t < a + d: return 0, 0
    k = amp * (1 - (t - a) / d); n = int(t * 24); return k * sin(n * 2.9), k * cos(n * 3.7)
def rnd(*k): return np.random.default_rng([int(abs(x) * 97) + 1 for x in k])
# ---------- 絵の具とペン ----------
def P(col=BK, w=0., a=1.):
    p = skia.Paint(AntiAlias=True, Color=col)
    if w: p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(w); p.setStrokeJoin(skia.Paint.kRound_Join); p.setStrokeCap(skia.Paint.kRound_Cap)
    if a < 1: p.setAlphaf(a)
    return p
def poly(pts, close=True):
    p = skia.Path(); p.moveTo(*pts[0]); [p.lineTo(*q) for q in pts[1:]]
    if close: p.close()
    return p
def svg(s):
    """SVGのパス（大文字の M L C Q A Z だけ）"""
    import re
    p = skia.Path()
    for o, a in re.findall(r"([MLCQAZ])([^MLCQAZ]*)", s):
        v = [float(q) for q in re.findall(r"-?\d+\.?\d*(?:e-?\d+)?", a)]; n = dict(M=2, L=2, C=6, Q=4, A=7, Z=1)[o]
        if o == "Z": p.close()
        for q in range(0, len(v) - n + 1, n):
            z = v[q:q + n]
            if o == "A": p.arcTo(z[0], z[1], z[2], skia.Path.ArcSize.kLarge_ArcSize if z[3] else skia.Path.ArcSize.kSmall_ArcSize, skia.PathDirection.kCW if z[4] else skia.PathDirection.kCCW, z[5], z[6])
            else: dict(M=p.moveTo, L=p.lineTo, C=p.cubicTo, Q=p.quadTo)[o](*z)
    return p
def blob(pts):
    """点をなめらかにつなぐ閉じた線"""
    n = len(pts); p = skia.Path(); m = lambda a, b: ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2); p.moveTo(*m(pts[-1], pts[0]))
    for i in range(n): p.quadTo(*pts[i], *m(pts[i], pts[(i + 1) % n]))
    p.close(); return p
def oval(x, y, rx, ry=None): p = skia.Path(); ry = ry or rx; p.addOval(skia.Rect(x - rx, y - ry, x + rx, y + ry)); return p
def box(x, y, w, h, r=0): p = skia.Path(); p.addRoundRect(skia.Rect(x, y, x + w, y + h), r, r); return p
@functools.lru_cache(None)
def dots(col, step, k):
    """スクリーントーン（45度に並ぶ点）"""
    n = step * 2; s = skia.Surface(n * 2, n * 2); c = s.getCanvas(); c.clear(0); c.scale(2, 2); r = step * k
    for x in (0, n): [c.drawCircle(x, y, r, P(col)) for y in (0, n)]
    c.drawCircle(step, step, r, P(col)); return s.makeImageSnapshot().makeShader(skia.TileMode.kRepeat, skia.TileMode.kRepeat, skia.SamplingOptions(skia.FilterMode.kLinear), skia.Matrix.Scale(.5, .5))
def tone(col=BK, step=7, k=.42): p = skia.Paint(AntiAlias=True); p.setShader(dots(col, step, k)); return p
def ink(c, path, fill=WH, w=7, sh=None, line=BK):
    """塗り＋主線。sh=(dx,dy) で、ずらした形の外側にトーンの影"""
    if fill is not None: c.drawPath(path, P(fill))
    if sh:
        c.save(); c.clipPath(path, skia.ClipOp.kIntersect, True); q = skia.Path(path); q.offset(*sh); c.clipPath(q, skia.ClipOp.kDifference, True); c.drawPaint(tone(BK, 6, .5)); c.restore()
    if w: c.drawPath(path, P(line, w))
def line(c, pts, w=7, col=BK): c.drawPath(poly(pts, False), P(col, w))
class at:
    """with at(c, x, y, 倍率, 角度): の中だけ座標を動かす"""
    def __init__(s, c, x=0, y=0, k=1, r=0, ky=None): s.c, s.a = c, (x, y, k, r, ky)
    def __enter__(s): x, y, k, r, ky = s.a; s.c.save(); s.c.translate(x, y); s.c.rotate(r); s.c.scale(k or 1e-4, (ky if ky is not None else abs(k)) or 1e-4)
    def __exit__(s, *a): s.c.restore()
# ---------- 文字 ----------
@functools.lru_cache(None)
def face(f): return skia.Typeface.MakeFromFile(f"{FD}/{f}.ttf")
@functools.lru_cache(None)
def font(f, n): q = skia.Font(face(f), n); q.setEdging(skia.Font.Edging.kAntiAlias); q.setSubpixel(True); return q
def width(s, n, f="M"): return font(f, n).measureText(s)
def text(c, s, x, y, n, col=WH, st=None, sc=BK, f="D", align=.5, st2=0, sc2=WH):
    """太いふち文字。st=ふち、st2=さらに外のふち。yは文字の中心"""
    q = font(f, n); x -= q.measureText(s) * align; y += n * .36
    if st2: c.drawString(s, x, y, q, P(sc2, (st or 0) + st2))
    if st: c.drawString(s, x, y, q, P(sc, st))
    c.drawString(s, x, y, q, P(col))
def sfx(c, s, x, y, n, t, a=0., rot=-8, col=WH, edge=BK, out_=WH, gap=.9, jit=5, hold=None):
    """描き文字：1文字ずつ大きさと高さを変え、たたきつけて震わせる"""
    if t < a or (hold and t > a + hold): return
    k = slam(t, a); r = rnd(n, len(s)); q = int(t * 12); fo = font("R", n); xs = []; X = 0
    for ch in s: xs.append(X); X += fo.measureText(ch) * gap
    with at(c, x, y, k, rot):
        for pas in range(3):
            for i, ch in enumerate(s):
                z = 1 + .16 * sin(i * 2.3 + n); j = rnd(i, q, n).uniform(-jit, jit, 2)
                with at(c, xs[i] - X / 2 + fo.measureText(ch) * gap / 2 + j[0], (-1) ** i * n * .06 + j[1], z, (-1) ** i * 4):
                    w = fo.measureText(ch)
                    if pas < 2: c.drawString(ch, -w / 2, n * .36, fo, P([out_, edge][pas], n * [.34, .19][pas]))
                    else: c.drawString(ch, -w / 2, n * .36, fo, P(col))
def vtext(c, s, x, y, n, col=BK, f="M", gap=1.06):
    """縦書き（｜で改行、右から左）。yは上端"""
    for j, l in enumerate(s.split("|")):
        for i, ch in enumerate(l):
            w = width(ch, n, f); cx, cy = x - j * n * 1.25, y + (i + .5) * n * gap
            if ch in "ー…—": 
                with at(c, cx, cy, 1, 90): c.drawString(ch, -w / 2, n * .36, font(f, n), P(col))
            else: c.drawString(ch, cx - w / 2, cy + n * .36, font(f, n), P(col))
def burst(x, y, rx, ry, n=18, d=.24, seed=1):
    r = rnd(seed, n); pts = []
    for i in range(n * 2):
        a = pi * i / n + r.uniform(-.05, .05); k = (1 + r.uniform(0, d)) if i % 2 == 0 else 1 - d * .55; pts.append((x + rx * k * cos(a), y + ry * k * sin(a)))
    return poly(pts)
def say(c, s, x, y, n, t, a=0., tail=None, kind="round", col=WH, fg=BK):
    """縦書きのふきだし。kind=round/shout"""
    if t < a: return
    L = s.split("|"); w = len(L) * n * 1.25; h = max(map(len, L)) * n * 1.06; k = pop(t, a, .18)
    with at(c, x, y, k):
        rx, ry = w / 2 + n * .75, h / 2 + n * .8; b = burst(0, 0, rx * 1.12, ry * 1.1, 17, .26, n) if kind == "shout" else oval(0, 0, rx * 1.08, ry * 1.04)
        if tail:
            dx, dy = tail[0] - x, tail[1] - y; L_ = math.hypot(dx, dy); px, py = -dy / L_ * n * .55, dx / L_ * n * .55; b = skia.Op(b, poly([(px, py), (dx, dy), (-px, -py)]), skia.PathOp.kUnion_PathOp)
        ink(c, b, col, 8); vtext(c, s, (len(L) - 1) * n * 1.25 / 2, -h / 2, n, fg)
# ---------- 背景 ----------
R0 = skia.Rect(0, 0, W, H)
def _img(a): return skia.Image.fromarray(np.ascontiguousarray(a), skia.ColorType.kRGBA_8888_ColorType)
@functools.lru_cache(40)
def halftone(kind, step, rgb, lo, hi):
    """濃さが変わる網点。kind=up/down/center/edge/diag"""
    y, x = np.mgrid[0:H:1, 0:W:1].astype(np.float32); v = dict(up=1 - y / H, down=y / H, center=1 - np.hypot(x - 540, y - 800) / 1100, edge=np.hypot(x - 540, y - 800) / 1100, diag=(x / W + y / H) / 2)[kind]
    v = np.clip(lo + (hi - lo) * v, 0, 1); u, w = (x + y) * pi / step, (x - y) * pi / step; th = (np.cos(u) * np.cos(w) + 1) / 2
    a = np.clip((th - (1 - v)) * step * .55 + .5, 0, 1) * (v > .02); o = np.zeros((H, W, 4), np.uint8); o[..., :3] = np.array(rgb)[None, None] * a[..., None]; o[..., 3] = a * 255
    return _img(o)
def ht(c, kind="up", step=18, col=BK, lo=0., hi=.8): c.drawImage(halftone(kind, step, ((col >> 16) & 255, (col >> 8) & 255, col & 255), lo, hi), 0, 0)
def focus(c, t, x=540, y=800, r=430, col=BK, n=150, fps=12, ry=1.25, wid=.011):
    """集中線（毎コマ描き直して震わせる）"""
    g = rnd(int(t * fps) % 7, n); p = skia.Path(); R = 2300
    for i in range(n):
        a = 2 * pi * (i + g.uniform(-.4, .4)) / n; s = r * g.uniform(.85, 1.5); q = g.uniform(.15, 1) * wid
        p.moveTo(x + s * cos(a), y + s * ry * sin(a)); p.lineTo(x + R * cos(a - q), y + R * sin(a - q)); p.lineTo(x + R * cos(a + q), y + R * sin(a + q)); p.close()
    c.drawPath(p, P(col))
def rays(c, x, y, a, b, t, n=14, sp=.25):
    c.drawColor(a); p = skia.Path()
    for i in range(n): th = 2 * pi * i / n + t * sp; q = pi / n / 2; p.moveTo(x, y); p.lineTo(x + 2400 * cos(th - q), y + 2400 * sin(th - q)); p.lineTo(x + 2400 * cos(th + q), y + 2400 * sin(th + q)); p.close()
    c.drawPath(p, P(b))
def speed(c, t, ang=0, col=BK, n=70, v=2600, clear=.0, wmax=13):
    """流れる線。ang=進む向き（度）。clear=中央を空ける幅"""
    g = rnd(n, 5)
    with at(c, 540, 960, 1, ang):
        for i in range(n):
            y = g.uniform(-1150, 1150); l = g.uniform(300, 1300); w = g.uniform(2, wmax); x = (g.uniform(0, 3600) - t * v * g.uniform(.8, 1.3)) % 3600 - 2200
            if abs(y) < clear: continue
            c.drawPath(poly([(x, y), (x + l, y - w / 2), (x + l, y + w / 2)]), P(col))
def gloom(c, x, y, w, h, n=34):
    g = rnd(x, n); [line(c, [(x + w * i / n, y), (x + w * i / n, y + h * g.uniform(.3, 1))], g.uniform(2, 7)) for i in range(n)]
def flash(c, t, a, d=.14, col=WH):
    if a <= t < a + d: c.drawColor((int(255 * (1 - (t - a) / d)) << 24) | (col & 0xFFFFFF))
def stars(c, n=60, seed=3, t=0):
    g = rnd(seed, n); [c.drawCircle(g.uniform(0, W), g.uniform(0, H), g.uniform(1.5, 5) * (1 + .3 * sin(t * 6 + i)), P(WH)) for i in range(n)]
def glint(c, x, y, r, k=1, col=WH, rot=0):
    if k <= 0: return
    with at(c, x, y, k, rot): ink(c, poly([(r * (1 if i % 2 == 0 else .16) * cos(pi * i / 4), r * (1 if i % 2 == 0 else .16) * sin(pi * i / 4)) for i in range(8)]), col, 5)
def cloud(c, x, y, k=1, col=WH, seed=1, w=7):
    p = skia.Path()
    for a, b, r in ((-130, 20, 62), (-60, -30, 82), (30, -50, 92), (110, -10, 74), (160, 30, 50), (20, 30, 70), (-70, 35, 58)): p = skia.Op(p, oval(a, b, r), skia.PathOp.kUnion_PathOp)
    with at(c, x, y, k): ink(c, p, col, w / k, (-14, -18))
def boom(c, x, y, r, t, a=0., col=YE, seed=1):
    """爆発：ギザギザ2重＋煙"""
    if t < a: return
    k = pop(t, a, .2) * (1 + .1 * (t - a)); s = seed + int(t * 12) % 3
    with at(c, x, y, k): ink(c, burst(0, 0, r, r, 15, .42, s), RE if col == YE else col, 10); ink(c, burst(0, 0, r * .68, r * .68, 13, .4, s + 5), col, 0); ink(c, burst(0, 0, r * .36, r * .36, 11, .35, s + 9), WH, 0)
def splash(c, x, y, r, t, a=0., n=13):
    """水しぶき"""
    if t < a: return
    k = out(t, a, .3); d = (t - a); pts = [(x - r * 1.15, y)]
    for i in range(n): u = i / (n - 1) * 2 - 1; h = r * (1.55 * (1 - u * u * .85)) * k * max(.25, 1 - d * .5) * (1.15 if i % 2 == 0 else .5); pts.append((x + u * r * (1 + .15 * k), y - h))
    pts.append((x + r * 1.15, y)); ink(c, poly(pts), WH, 9, (20, -10)); g = rnd(x, n)
    for i in range(16): vx, vy = g.uniform(-1, 1) * r * 1.5, -g.uniform(1.6, 3.4) * r; yy = y + vy * d + 1300 * d * d; yy < y and ink(c, oval(x + vx * d, yy, g.uniform(8, 22)), WH, 6)
def sea(c, t, y, col=WH, amp=16):
    for j, (k, tn) in enumerate(((0, .0), (110, .22), (270, .42), (480, .58))):
        p = skia.Path(); p.moveTo(-40, H + 40)
        for x in range(-40, 1130, 30): p.lineTo(x, y + k + amp * (1 + j * .5) * abs(sin(x / (95 + 35 * j) + t * (1.6 - .2 * j) * (-1) ** j)) * -1)
        p.lineTo(1130, H + 40); p.close(); c.drawPath(p, P(col))
        if tn: c.drawPath(p, tone(BK, 9, tn * .7))
        c.drawPath(p, P(BK, 6))
# ---------- 人物 ----------
def ik(a, b, l, bend):
    dx, dy = b[0] - a[0], b[1] - a[1]; d = min(max(1., math.hypot(dx, dy)), 2 * l * .999); th = math.atan2(dy, dx); b = (a[0] + d * cos(th), a[1] + d * sin(th)); q = math.acos(d / 2 / l) * bend
    return (a[0] + l * cos(th + q), a[1] + l * sin(th + q)), b
def limb(c, a, m, b, w, col, ol=7, tn=False):
    p = skia.Path(); p.moveTo(*a); p.quadTo(m[0], m[1], *b) if False else (p.lineTo(*m), p.lineTo(*b)); c.drawPath(p, P(BK, w + ol * 2)); c.drawPath(p, P(col, w))
    if tn: q = tone(BK, 6, .5); q.setStyle(skia.Paint.kStroke_Style); q.setStrokeWidth(w); q.setStrokeJoin(skia.Paint.kRound_Join); c.drawPath(p, q)
def hand(c, x, y, k=1, kind="fist", r=0):
    with at(c, x, y, k, r):
        if kind == "point": ink(c, box(6, -78, 22, 74, 11), WH, 6); ink(c, box(-40, -34, 20, 36, 10), WH, 6)
        if kind == "open": [ink(c, box(-9 + 22 * sin(a), -62 + abs(a) * 14, 19, 52, 9), WH, 6) for a in (-1.1, -.4, .35, 1.)]
        if kind == "thumb": ink(c, box(-32, -62, 25, 62, 12), WH, 6)
        ink(c, oval(0, 0, 32, 29), WH, 6)
        if kind in ("fist", "point", "thumb"): [line(c, [(u, 2), (u + 1, 18)], 4) for u in (-10, 2, 13)]
def eyes(c, e, lx, t=0, ic=BK):
    for s in (-1, 1):
        x = s * 42 + lx
        if e == "shock": ink(c, oval(x, -2, 36, 42), WH, 7); c.drawCircle(x + 2 * sin(t * 40), 0, 7, P(BK))
        elif e == "pop":
            k = 1 + .08 * sin(t * 50); ink(c, box(x - 20, -26, 40, 20, 8), WH, 6); ink(c, oval(x + s * 16, -50, 46 * k, 54 * k), WH, 8); c.drawCircle(x + s * 16, -50, 9, P(BK))
        elif e == "happy": p = skia.Path(); p.moveTo(x - 27, 10); p.quadTo(x, -34, x + 27, 10); c.drawPath(p, P(BK, 10))
        elif e == "closed": p = skia.Path(); p.moveTo(x - 25, -4); p.quadTo(x, 18, x + 25, -4); c.drawPath(p, P(BK, 9))
        elif e == "x": line(c, [(x - 20, -18), (x + 20, 12)], 10); line(c, [(x + 20, -18), (x - 20, 12)], 10)
        elif e == "smirk":
            p = skia.Path(); p.moveTo(x - 29, -2 if s > 0 else -12); p.lineTo(x + 29, -12 if s > 0 else -2); p.lineTo(x + 20, 14); p.lineTo(x - 20, 14); p.close(); ink(c, p, WH, 5); c.drawCircle(x + lx * .35, 3, 9, P(BK)); line(c, [(x - 32, 2 if s < 0 else 2), (x + 32, -12 if s > 0 else 2)] if s > 0 else [(x - 32, -12), (x + 32, 2)], 12)
        elif e == "star": glint(c, x, -2, 40, 1, YE, 20 + t * 60)
        else:
            k = .12 if (t % 2.7) < .1 else 1; c.drawPath(oval(x, 0, 22, 33 * k), P(ic)); k == 1 and (c.drawCircle(x - 7 + lx * .1, -12, 9, P(WH)), c.drawCircle(x + 8, 12, 4, P(WH))); p = skia.Path(); p.moveTo(x - 31, -18); p.quadTo(x, -50, x + 31, -20); c.drawPath(p, P(BK, 10))
def brows(c, b, lx):
    if b is None: return
    for s in (-1, 1): x = s * 44 + lx; line(c, [(x - s * 28, -56 + b * 15), (x + s * 26, -60 - b * 13)], 12)
def mouth(c, m, lx, t=0, talk=False):
    x, y = lx * 1.1, 56
    if talk and m in ("open", "smile"): o = .35 + .65 * abs(sin(t * 15)) * (.6 + .4 * sin(t * 7.3)); m = "open"
    else: o = 1
    if m == "open": p = skia.Path(); p.moveTo(x - 38, y - 12); p.quadTo(x, y - 2, x + 38, y - 12); p.quadTo(x + 30, y + 44 * o, x, y + 46 * o); p.quadTo(x - 30, y + 44 * o, x - 38, y - 12); ink(c, p, BK, 7); c.save(); c.clipPath(p); c.drawPath(oval(x, y + 48 * o, 26, 22), P(RE)); c.restore()
    elif m == "smile": p = skia.Path(); p.moveTo(x - 32, y - 2); p.quadTo(x, y + 26, x + 32, y - 2); c.drawPath(p, P(BK, 8))
    elif m == "grin": p = skia.Path(); p.moveTo(x - 46, y - 8); p.quadTo(x, y + 4, x + 50, y - 20); p.quadTo(x + 34, y + 34, x - 4, y + 32); p.quadTo(x - 38, y + 26, x - 46, y - 8); ink(c, p, WH, 7); c.save(); c.clipPath(p); [line(c, [(x + u, y - 30), (x + u, y + 40)], 4) for u in (-24, -4, 16, 34)]; line(c, [(x - 50, y + 12), (x + 50, y + 2)], 4); c.restore()
    elif m == "shock": j = 3 * sin(t * 45); ink(c, blob([(x - 30, y - 12), (x + 30 + j, y - 12), (x + 38, y + 24), (x + 26 - j, y + 58), (x - 26, y + 58), (x - 38, y + 24)]), BK, 7); c.drawPath(oval(x, y + 42, 20, 12), P(RE))
    elif m == "wavy": p = skia.Path(); p.moveTo(x - 36, y + 8); [p.quadTo(x - 27 + i * 18, y + (-8 if i % 2 == 0 else 24), x - 18 + i * 18, y + 8) for i in range(4)]; c.drawPath(p, P(BK, 7))
    elif m == "o": ink(c, oval(x, y + 10, 15, 19), BK, 6)
    else: line(c, [(x - 22, y + 6), (x + 22, y + 6)], 8)
FACE = svg("M-104,-30 C-104,-120 104,-120 104,-30 C106,40 78,86 40,108 Q0,126 -40,108 C-78,86 -106,40 -104,-30 Z")
HAIR = dict(
    short=svg("M-116,-6 C-132,-110 -70,-158 4,-150 C84,-160 134,-96 116,-4 L98,-44 L86,-70 L54,-52 L40,-84 L4,-54 L-18,-86 L-46,-52 L-72,-72 L-96,-36 Z"),
    spiky=svg("M-118,0 L-142,-52 L-112,-66 L-130,-122 L-82,-112 L-72,-166 L-24,-128 L12,-182 L38,-130 L92,-158 L92,-108 L140,-106 L116,-58 L140,-34 L112,0 L98,-52 L62,-46 L48,-82 L10,-48 L-18,-84 L-48,-44 L-74,-70 L-98,-34 Z"),
    part=svg("M-114,4 C-132,-96 -84,-156 -6,-152 C88,-160 128,-86 114,4 L100,-30 C86,-62 30,-74 -36,-92 C-54,-66 -84,-56 -100,-26 Z"),
    bob=svg("M-118,74 C-150,-60 -104,-158 0,-156 C104,-158 150,-60 118,74 Q96,88 84,60 L96,-34 L60,-74 L20,-50 L-14,-82 L-58,-46 L-94,-40 L-84,60 Q-96,88 -118,74 Z"))
def person(c, x, y, k=1, rot=0, t=0, e="normal", m="smile", b=0., look=0., hair="short", hc=BK, top="suit", tc=BK, tie=RE, legs=BK, hat=None, lh=(-120, 250), rh=(120, 250), lk="fist", rk="fist", lr=0, rr=0, lf=(-40, 470), rf=(40, 470), bend=(1, -1), leg=True, stache=False, glass=None, sweat=0, blush=False, talk=False, gl=False, face_tone=False, lean=0, arms=True, wrap=None):
    """人物。x,y=頭の中心。lh/rh=手、lf/rf=足の位置（体の中の座標）。e=目 m=口 b=眉(＋怒/−困) look=向き"""
    lx = look * 30
    with at(c, x, y, k, rot):
        br = 4 * sin(t * 3.2)
        if leg:
            for s, f in ((-1, lf), (1, rf)):
                kn, ft = ik((s * 34, 292), f, 98, -s * .8 if look == 0 else (-1 if look > 0 else 1)); limb(c, (s * 34, 292), kn, ft, 40, legs)
                d = 1 if look > 0 else -1 if look < 0 else s
                with at(c, ft[0], ft[1]): ink(c, svg(f"M{-24*d},-16 L{18*d},-16 Q{58*d},-6 {58*d},20 L{-26*d},20 Z"), BK, 6)
        body = svg("M-44,96 C-88,104 -98,126 -98,160 L-84,312 Q0,330 84,312 L98,160 C98,126 88,104 44,96 Z"); ink(c, body, tc, 8, (-24, 0) if tc != BK else None)
        if top in ("suit", "coat", "guard"):
            g = WH if tc == BK else BK
            if top != "guard": ink(c, poly([(-34, 96), (34, 96), (0, 206)]), WH, 6); ink(c, poly([(-12, 104), (12, 104), (7, 126), (17, 178), (0, 200), (-17, 178), (-7, 126)]), tie, 5)
            for s in (-1, 1): ink(c, poly([(s * 34, 94), (s * 64, 104), (s * 52, 156), (0, 212)]), tc, 5, line=g)
            line(c, [(0, 212), (0, 316)], 5, g)
            if top == "guard": ink(c, poly([(-26, 96), (26, 96), (0, 138)]), WH, 5); ink(c, poly([(-9, 104), (9, 104), (13, 176), (0, 192), (-13, 176)]), BK, 4); ink(c, poly([(-66 + 20 * sin(pi * i / 5) * (1 if i % 2 else .5), 180 - 20 * cos(pi * i / 5) * (1 if i % 2 else .5)) for i in range(10)]), YE, 4); ink(c, box(-92, 272, 184, 26, 5), BK, 4, line=g); ink(c, box(-18, 268, 36, 34, 5), YE, 5)
        if top == "apron": ink(c, svg("M-46,130 L46,130 L58,214 L70,318 Q0,330 -70,318 L-58,214 Z"), tie, 6); line(c, [(-46, 130), (-40, 96)], 7); line(c, [(46, 130), (40, 96)], 7); ink(c, box(-32, 220, 64, 46, 8), tie, 5)
        if top == "tee": p = skia.Path(); p.moveTo(-34, 98); p.quadTo(0, 138, 34, 98); c.drawPath(p, P(BK if tc != BK else WH, 6))
        if arms:
            for s, h, kd, r, bd in ((-1, lh, lk, lr, bend[0]), (1, rh, rk, rr, bend[1])):
                a = (s * 82, 136); el, hd = ik(a, h, 104, bd); limb(c, a, el, hd, 38, tc); line(c, [(hd[0] - 4, hd[1]), hd], 50, BK); hand(c, hd[0], hd[1], 1.05, kd, r)
        with at(c, lean, br, 1, 0):
            if hair == "bob": ink(c, HAIR["bob"], hc, 8)
            for s in (-1, 1): ink(c, oval(s * 106 + lx * .2, 4, 21, 28), WH, 7)
            ink(c, FACE, WH, 9, (-22, -6))
            if face_tone: c.save(); c.clipPath(FACE); c.drawRect(skia.Rect(-130, -130, 130, 20), tone(BK, 6, .46)); gloom(c, -104, -90, 208, 120, 22); c.restore()
            if blush: [line(c, [(s * 70 + lx * .6 + u, 44), (s * 70 + lx * .6 + u - 10, 62)], 5, RE) for s in (-1, 1) for u in (-14, 2, 18)]
            e != "pop" and eyes(c, e, lx, t); e != "pop" and brows(c, b, lx)
            if glass: 
                for s in (-1, 1): ink(c, box(s * 44 + lx - 40, -26, 80, 46, 14), BK if glass == "dark" else None, 7); glass == "dark" and line(c, [(s * 44 + lx - 20, -12), (s * 44 + lx - 4, -18)], 6, WH)
                line(c, [(lx - 8, -12), (lx + 8, -12)], 7)
            p = skia.Path(); p.moveTo(lx * 1.35 + 2, 16); p.lineTo(lx * 1.35 + (9 if look >= 0 else -9), 32); p.lineTo(lx * 1.35 - 3, 33); c.drawPath(p, P(BK, 6))
            mouth(c, m, lx, t, talk)
            if stache: 
                with at(c, lx * 1.25, 42): ink(c, svg("M0,-6 C-20,-18 -44,-6 -64,-16 C-58,16 -20,18 0,6 C20,18 58,16 64,-16 C44,-6 20,-18 0,-6 Z"), BK, 4)
            if hair == "bald":
                for s in (-1, 1): ink(c, blob([(s * 104, -50), (s * 126, -34), (s * 124, 6), (s * 100, -4)]), hc, 7)
                line(c, [(-40, -86), (-12, -94)], 6, GY)
            elif hair and hair != "bob": ink(c, HAIR[hair], hc, 8)
            elif hair == "bob": ink(c, svg("M-106,-20 C-120,-110 -60,-140 0,-140 C60,-140 120,-110 106,-20 L60,-74 L20,-50 L-14,-82 L-58,-46 Z"), hc, 8)
            if hair in ("short", "spiky", "bob", "part") and hc == BK: q = skia.Path(); q.moveTo(-64, -112); q.quadTo(-10, -138, 46, -118); c.drawPath(q, P(WH, 9))
            if hat: hat(c, t)
            if e == "pop": eyes(c, e, lx, t)
            for i in range(sweat): u = (t * 1.5 + i * .37) % 1; d = (-1) ** i; drop(c, d * (122 + 46 * u), -60 - 40 * u + 90 * u * u, .8, d * -35)
def drop(c, x, y, k=1, r=0):
    with at(c, x, y, k, r): ink(c, svg("M0,-34 C8,-10 22,0 22,16 A22,22 0 0 1 -22,16 C-22,0 -8,-10 0,-34 Z"), 0xFFBFE9FF, 6)
def cap(col=BK, badge=YE, brim=BK):
    def f(c, t): ink(c, svg("M-120,-62 C-150,-140 -90,-172 0,-178 C90,-172 150,-140 120,-62 Q0,-92 -120,-62 Z"), col, 8); ink(c, svg("M-112,-62 Q0,-98 112,-62 Q104,-36 88,-34 Q0,-62 -88,-34 Q-104,-36 -112,-62 Z"), brim, 7, line=WH if brim == BK else BK); badge and ink(c, oval(0, -124, 24), badge, 6)
    return f
def visor(col):
    def f(c, t): ink(c, svg("M-112,-60 C-120,-150 -60,-164 0,-166 C60,-164 120,-150 112,-60 Q0,-90 -112,-60 Z"), col, 8, (-20, 0)); ink(c, svg("M-108,-62 Q0,-96 108,-62 Q150,-44 126,-30 Q0,-66 -126,-30 Q-150,-44 -108,-62 Z"), col, 7)
    return f
def crowd(c, t, y, n=7, k=.62, seed=2, e="happy", m="open", up=True, rows=1):
    """手前に並ぶ人たち"""
    g = rnd(seed, n)
    for r in range(rows):
        for i in range(n):
            x = (i + .5 + .5 * (r % 2)) * W / n + g.uniform(-20, 20); j = abs(sin(t * 7 + i * 1.7 + r)) * 34; h = list(HAIR)[int(g.integers(0, 4))]
            person(c, x, y + r * 150 - j, k, 0, t + i, e, m, hair=h, hc=[BK, WH, GY][int(g.integers(0, 3))], top="tee", tc=[WH, BK, YE, RE][int(g.integers(0, 4))], leg=False, lh=(-130, -40 if up else 260), rh=(130, -60 if up else 260), lk="open" if up else "fist", rk="open" if up else "fist")
# ---------- 小物 ----------
def taco(c, x, y, k=1, r=0, face_=None, t=0):
    with at(c, x, y, k, r):
        ink(c, svg("M-96,10 C-88,-92 88,-102 100,-4 L96,30 L-92,34 Z"), OR, 8); ink(c, blob([(-90 + i * 18, (-58 if i % 2 == 0 else -28) - 40 * sin(pi * i / 10)) for i in range(11)] + [(90, 30), (-90, 30)]), 0xFF5FCB4B, 7)
        for u in (-50, 4, 54): ink(c, oval(u, -62 - 14 * cos(u / 50), 17), RE, 6)
        p = svg("M-108,52 C-100,-64 100,-64 108,52 Q0,76 -108,52 Z"); ink(c, p, YE, 9, (-18, -8)); [c.drawCircle(a, b, 4, P(BK)) for a, b in ((-64, 22), (-30, -6), (62, 14), (30, -12))]
        if face_: 
            with at(c, 0, 2, .6): eyes(c, face_, 0, t); mouth(c, "open", 0, t)
def burger(c, x, y, k=1, r=0, t=0, face_=None):
    with at(c, x, y, k, r):
        ink(c, box(-112, 50, 224, 54, 24), YE, 9, (0, -16)); ink(c, box(-122, 20, 244, 42, 20), 0xFF6B3A1E, 8); ink(c, poly([(-118, 8), (118, 8), (84, 36), (46, 12), (10, 40), (-32, 12), (-70, 34)]), 0xFFFFE773, 7)
        ink(c, blob([(-126 + i * 21, 14 if i % 2 == 0 else -4) for i in range(13)] + [(124, -14), (-124, -14)]), 0xFF5FCB4B, 7); ink(c, svg("M-116,-4 C-124,-120 124,-120 116,-4 Q0,10 -116,-4 Z"), OR, 9, (-20, -8))
        for a, b in ((-56, -56), (-14, -72), (34, -62), (68, -40), (-82, -28)): ink(c, oval(a, b, 9, 6), WH, 4)
        if face_: 
            with at(c, 0, -26, .5): eyes(c, face_, 0, t)
def station(c, x, y, k=1, r=0, t=0, fire=0., face_=None):
    """宇宙ステーション。fire=炎の長さ（進む向きは下）"""
    with at(c, x, y, k, r):
        if fire:
            g = rnd(int(t * 14) % 9, 4)
            for col, z in ((RE, 1), (OR, .76), (YE, .52), (WH, .26)):
                pts = [(-190 * z, 60)]; n = 9
                for i in range(n): u = i / (n - 1) * 2 - 1; pts.append((u * 190 * z, -fire * z * (1.1 - .55 * u * u) * (g.uniform(.85, 1.25) if i % 2 else .45)))
                pts += [(190 * z, 60), (110 * z, 150 * z), (0, 180 * z), (-110 * z, 150 * z)]; ink(c, blob(pts) if z < 1 else poly(pts), col, 9 if z == 1 else 0)
        for s in (-1, 1):
            line(c, [(s * 60, 0), (s * 270, 0)], 15)
            for a in (100, 196): ink(c, box(a if s > 0 else -a - 84, -96, 84, 192, 4), BK, 7); [line(c, [(s * a, v), (s * (a + 84), v)], 4, WH) for v in (-58, -20, 20, 58)]; line(c, [(s * (a + 42), -92), (s * (a + 42), 92)], 4, WH)
        ink(c, box(-46, -150, 92, 74, 20), GY, 9, (-20, 0)); ink(c, box(-66, -84, 132, 170, 26), WH, 10, (-30, 0)); ink(c, poly([(-42, 86), (42, 86), (62, 134), (-62, 134)]), GY, 9); line(c, [(0, -150), (0, -206)], 8); ink(c, oval(0, -214, 15), RE, 7)
        line(c, [(-66, -46), (66, -46)], 6); line(c, [(-66, 54), (66, 54)], 6)
        if face_:
            with at(c, 0, 0, .66): eyes(c, face_, 0, t)
            with at(c, 0, -6, .55): mouth(c, "shock" if face_ in ("shock", "pop") else "open" if face_ == "happy" else "wavy", 0, t)
def target(c, x, y, k=1, flat=.42, r=0, s_="ここ"):
    """海に浮かぶ的"""
    with at(c, x, y, k, r, k * flat):
        ink(c, box(-250, -250, 500, 500, 30), WH, 14); 
        for q, col in ((215, RE), (165, WH), (115, RE), (64, YE)): ink(c, oval(0, 0, q), col, 10)
def shop(c, x, y, k=1, col=RE, sign="タコス", t=0, big=None, icon=None, dark=False):
    with at(c, x, y, k):
        ink(c, box(-230, -240, 460, 420), WH if not dark else BK, 10, (-50, 0) if not dark else None); ink(c, box(-190, -40, 210, 150, 8), 0xFFDDF3FF, 8); line(c, [(-160, 70), (-90, -20)], 7, WH); line(c, [(-120, 80), (-40, -20)], 7, WH); ink(c, box(60, -50, 120, 230, 6), GY, 8, (-20, 0)); c.drawCircle(84, 76, 8, P(BK))
        for i in range(8): ink(c, svg(f"M{-256+i*64},-130 L{-240+i*60},-190 L{-180+i*60},-190 L{-192+i*64},-130 A32,30 0 0 1 {-256+i*64},-130 Z"), [col, WH][i % 2], 7)
        ink(c, box(-200, -330, 400, 120, 18), col, 10); n = min(84, int(360 / max(1, len(sign)))); text(c, sign, 0, -270, n, WH, 16)
        if icon: icon(c)
def phone(c, x, y, k=1, r=0, scr=WH, draw=None):
    with at(c, x, y, k, r):
        ink(c, box(-130, -240, 260, 480, 38), BK, 8); ink(c, box(-112, -212, 224, 424, 20), scr, 5); ink(c, box(-36, -230, 72, 14, 7), GY, 0)
        if draw: c.save(); c.clipPath(box(-112, -212, 224, 424, 20)); draw(c); c.restore()
def shield(c, x, y, k=1, s_="保険", r=0, col=YE):
    with at(c, x, y, k, r): a = svg("M0,-210 Q90,-160 180,-160 C190,40 120,170 0,240 C-120,170 -190,40 -180,-160 Q-90,-160 0,-210 Z"); ink(c, a, WH, 14); 
    with at(c, x, y, k * .84, r): ink(c, a, col, 9, (-36, -10)); text(c, s_, 0, 10, 140 if len(s_) < 3 else 90, WH, 30)
def ticket(c, x, y, k=1, r=0, s_="当たり", col=YE):
    with at(c, x, y, k, r):
        p = skia.Op(box(-170, -84, 340, 168, 14), oval(-170, 0, 26), skia.PathOp.kDifference_PathOp); p = skia.Op(p, oval(170, 0, 26), skia.PathOp.kDifference_PathOp); ink(c, p, col, 9); q = P(BK, 4); c.drawPath(box(-128, -64, 256, 128, 8), q); text(c, s_, 0, 2, 78, RE, 14, WH)
def envelope(c, x, y, k=1, r=0, op=0., seal=True, tk=0.):
    """op=ふたの開き 0〜1、tk=当たり券の出具合"""
    with at(c, x, y, k, r):
        if op > .5: ink(c, poly([(-230, -130), (230, -130), (0, -130 - 190 * op)]), GY, 9)
        ink(c, box(-230, -130, 460, 290, 10), 0xFFE9E5DC, 9)
        if tk: 
            c.save(); c.clipRect(skia.Rect(-400, -900, 400, 40)); ticket(c, 0, -40 - 260 * tk, 1.05, 4 * tk); c.restore()
        ink(c, poly([(-230, -130), (0, 50), (230, -130), (230, 160), (-230, 160)]), WH, 9, (-30, 0))
        if op <= .5: ink(c, poly([(-230, -130), (230, -130), (0, 70 - 300 * op)]), 0xFFE9E5DC, 9)
        if seal: sticker(c, 0, 60, .62)
def sticker(c, x, y, k=1, r=0, s_="封"):
    with at(c, x, y, k, r): ink(c, poly([(112 * (1 if i % 2 else .88) * cos(pi * i / 16), 112 * (1 if i % 2 else .88) * sin(pi * i / 16)) for i in range(32)]), RE, 9); c.drawCircle(0, 0, 76, P(WH, 6)); text(c, s_, 0, 2, 92, WH)
def paper(c, x, y, k=1, r=0, head="号外", pic=None):
    with at(c, x, y, k, r):
        ink(c, box(-180, -230, 360, 460, 4), WH, 9, (-20, -12)); c.drawRect(skia.Rect(-160, -210, 160, -110), P(BK)); text(c, head, 0, -160, 74, WH); ink(c, box(-150, -90, 170, 150), GY, 6); pic and pic(c)
        for i in range(6): line(c, [(40, -80 + i * 28), (150, -80 + i * 28)], 6); line(c, [(-150, 88 + i * 22), (150, 88 + i * 22)], 6)
def tv(c, x, y, k=1, r=0, draw=None):
    with at(c, x, y, k, r):
        line(c, [(-20, -170), (-90, -260)], 9); line(c, [(20, -170), (90, -260)], 9); ink(c, box(-230, -175, 460, 350, 36), GY, 11, (-30, -16)); ink(c, box(-195, -142, 330, 284, 30), 0xFFDDF3FF, 9); ink(c, oval(184, -80, 20), WH, 7); ink(c, oval(184, -20, 20), WH, 7)
        if draw: c.save(); c.clipPath(box(-195, -142, 330, 284, 30)); draw(c); c.restore()
def boat(c, x, y, k=1, r=0):
    with at(c, x, y, k, r): ink(c, svg("M-260,0 L270,0 Q230,120 150,130 L-170,130 Q-240,100 -260,0 Z"), WH, 10, (-20, -24)); c.drawPath(svg("M-256,24 L264,24 L254,52 L-250,52 Z"), P(RE))
def bills(c, x, y, k=1, r=0, s_="$", col=0xFF8FDCA0):
    with at(c, x, y, k, r): ink(c, box(-96, -52, 192, 104, 6), col, 7); c.drawPath(box(-80, -38, 160, 76, 4), P(BK, 3)); ink(c, oval(0, 0, 28), WH, 5); text(c, s_, 0, 1, 40, BK)
def coin(c, x, y, r=40, s_="円", sq=1.):
    with at(c, x, y, sq or .05, 0, 1): ink(c, oval(0, 0, r), YE, 7); c.drawCircle(0, 0, r * .74, P(BK, 3)); text(c, s_, 0, 1, int(r * .95), BK)
def rain(c, t, fn, n=26, v=900, seed=4, k=1):
    g = rnd(seed, n)
    for i in range(n): x, y0, s, r = g.uniform(0, W), g.uniform(0, 2300), g.uniform(.6, 1.2), g.uniform(-180, 180); fn(c, x, (y0 + t * v * s) % 2300 - 190, s * k, r + t * 160 * (-1) ** i)
# ---------- 画面の型 ----------
def panel(c, pts, draw, w=12):
    """斜めに切ったコマ"""
    p = poly(pts); c.save(); c.clipPath(p, skia.ClipOp.kIntersect, True); draw(c); c.restore(); c.drawPath(p, P(BK, w))
def caption(c, s, t, a, y=1450):
    """字幕：漫画のナレーション枠。[ ]は強調。/で改行"""
    L = s.split("/"); n = 70; f = font("M", n); wd = lambda l: f.measureText(l.replace("[", "").replace("]", "")); m = max(map(wd, L))
    if m > 900: n = int(n * 900 / m); f = font("M", n); m = max(map(wd, L))
    h = len(L) * n * 1.28; k = .86 + .14 * pop(t, a, .14)
    with at(c, 540, y, k):
        r = skia.Rect(-m / 2 - 38, -h / 2 - 20, m / 2 + 38, h / 2 + 20); q = r.makeOffset(12, 12); c.drawRect(q, P(BK)); c.drawRect(r, P(WH)); c.drawRect(r, P(BK, 8))
        for j, l in enumerate(L):
            x = -wd(l) / 2; yy = -h / 2 + n * 1.28 * (j + .5); hi = False; cur = ""
            for ch in l + "\0":
                if ch in "[]\0":
                    if cur:
                        w = f.measureText(cur)
                        if hi: c.drawRect(skia.Rect(x - 3, yy + n * .12, x + w + 3, yy + n * .52), P(YE))
                        c.drawString(cur, x, yy + n * .36, f, P(RE if hi else BK)); x += w
                    cur = ""; hi = ch == "["
                else: cur += ch
def title(c, L, t, a, y, n, cols=(YE, WH), rot=-4, x=540, gap=1.15, f="D"):
    """たたきつける大文字（1行ずつ）"""
    for j, s in enumerate(L):
        k = slam(t, a + j * .1)
        if k: 
            w = width(s, n, f); z = min(1, 900 / w)
            with at(c, x, y + j * n * gap, k * z, rot): text(c, s, 0, 0, n, cols[j % len(cols)], n * .24, BK, f, .5, n * .12, WH)
def note(c, s, y=1310, col=BK): 
    w = width(s, 32); ink(c, box(540 - w / 2 - 14, y - 26, w + 28, 52, 6), WH, 0); text(c, s, 540, y, 32, col, f="M")
