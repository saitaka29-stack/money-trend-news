# 漫画の2D部品（direct.py の先頭で exec して使う）：コマ割り・背景の線・吹き出し・描き文字・ナレーション枠
import os, random
import cv2
RED, YEL, INK, PAPER = (240, 48, 60), (255, 210, 30), (12, 10, 14), (255, 255, 255)
FN = dict(g="MPLUS1p-Black", d="DelaGothicOne-Regular", r="ReggaeOne-Regular")
_ff = {}
def F(n, k="g"): return _ff.setdefault((n, k), ImageFont.truetype(f"{W}/{FN[k]}.ttf", n))
def hard(t, a, d=.16):
    """行きすぎて戻る、勢いのある出方"""
    x = min(1, max(0, (t - a) / d)); return 1 + 2.7 * (x - 1) ** 3 + 1.7 * (x - 1) ** 2
def shake(t, a, amp=26, d=.35):
    x = (t - a) / d
    return (0, 0) if not 0 <= x < 1 else (amp * (1 - x) * math.sin(t * 95), amp * (1 - x) * math.cos(t * 77))

# ---------- コマの背景 ----------
_bg = {}
def pattern(kind, w, h, v, c=(.5, .5)):
    k = (kind, w, h, v, c)
    if k in _bg: return _bg[k]
    rn = random.Random(v * 7 + 1); im = Image.new("RGB", (w * 2, h * 2), PAPER); d = ImageDraw.Draw(im); cx, cy, R_ = w * 2 * c[0], h * 2 * c[1], w + h
    base, _, opt = kind.partition(":")
    if base in ("focus", "flash"):      # 集中線 / ベタフラッシュ
        fg, bk = (INK, PAPER) if base == "focus" else (PAPER, INK)
        if opt == "y": bk = YEL
        if opt == "r": bk = RED
        d.rectangle((0, 0, w * 2, h * 2), fill=bk)
        if base == "focus":
            for i in range(150):
                a = (i + rn.random()) * 2 * math.pi / 150; q = rn.uniform(.006, .017); r0 = rn.uniform(.62, 1.0) * min(w, h) * 1.02
                d.polygon([(cx + r0 * math.cos(a), cy + r0 * math.sin(a))] + [(cx + R_ * 2 * math.cos(a + s * q), cy + R_ * 2 * math.sin(a + s * q)) for s in (-1, 1)], fill=fg)
        else:
            n = 90; d.polygon([(cx + math.cos(i * math.pi / n) * r, cy + math.sin(i * math.pi / n) * r) for i in range(2 * n) for r in [min(w, h) * (rn.uniform(1.0, 1.35) if i % 2 else rn.uniform(.72, .82))]], fill=fg)
    elif base == "speed":
        for i in range(int(h / 7)):
            y = rn.uniform(0, h * 2); x = rn.uniform(-w, w * 2); l = rn.uniform(.4, 1.6) * w; b = rn.uniform(2, 9); d.polygon([(x, y - b), (x + l, y), (x, y + b)], fill=INK)
    elif base == "gloom":               # 縦線（ガーン）
        for i in range(int(w / 9)):
            x = i * 18 + rn.uniform(-5, 5); l = h * 2 * rn.uniform(.25, .62); d.polygon([(x - 3.5, 0), (x + 3.5, 0), (x, l)], fill=INK)
    elif base in ("tone", "tonetop", "gray"):
        y, x = np.mgrid[0:h * 2, 0:w * 2].astype(np.float32); p = 2 * math.pi / 24 / math.sqrt(2); q = (np.cos((x + y) * p) + np.cos((x - y) * p)) / 4 + .5
        g = y / (h * 2); g = np.full_like(g, .22) if base == "gray" else (g - .35) * .75 if base == "tone" else (.6 - g) * .75
        a = np.repeat(np.where(q > 1 - g, 0, 1)[..., None], 3, 2); fgc = np.array(dict(y=YEL, r=RED).get(opt, INK)); im = Image.fromarray((a * 255 + (1 - a) * fgc).astype(np.uint8))
    elif base == "ink": d.rectangle((0, 0, w * 2, h * 2), fill=INK)
    elif base == "yel": d.rectangle((0, 0, w * 2, h * 2), fill=YEL)
    elif base == "red": d.rectangle((0, 0, w * 2, h * 2), fill=RED)
    elif base == "rays":
        d.rectangle((0, 0, w * 2, h * 2), fill=PAPER); n = 14; o = v * math.pi / n / 3
        for i in range(n): d.polygon([(cx, cy)] + [(cx + R_ * 2 * math.cos(o + (i + s) * 2 * math.pi / n), cy + R_ * 2 * math.sin(o + (i + s) * 2 * math.pi / n)) for s in (0, .5)], fill=YEL if opt != "r" else RED)
    _bg[k] = im.resize((w, h), Image.BOX); return _bg[k]

# ---------- ページとコマ ----------
_im = {}
def cell(name, t, fix=None):
    f = fidx(t) if fix is None else fix; p = f"{W}/s/{name}/{f:04d}.png"
    while not os.path.exists(p) and f > 0: f -= 1; p = f"{W}/s/{name}/{f:04d}.png"      # 下見で間引いたときは手前のコマを使う
    if not os.path.exists(p): p = f"{W}/s/{name}/" + sorted(os.listdir(f"{W}/s/{name}"))[0]     # コマが描き始めより少し早く出るとき
    if p not in _im:
        if len(_im) > 12: _im.clear()
        _im[p] = Image.open(p).convert("RGBA")
    return _im[p]
def P(name, pts, bgk="white", at=0, frm=None, c=(.5, .5), hit=None, fix=None):
    """コマ。pts=四隅, at=出る時刻, frm=出る方向(l r u d z), hit=揺れる時刻, fix=この番号の絵で止める"""
    return dict(n=name, p=pts, b=bgk, at=at, f=frm, c=c, h=hit, fix=fix)
def R4(x0, y0, x1, y1): return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
def bbox(p): return min(x for x, _ in p), min(y for _, y in p), max(x for x, _ in p), max(y for _, y in p)
def page(im, t, panels):
    for q in panels:
        if t < q["at"]: continue
        k = hard(t, q["at"]) if q["f"] else 1; x0, y0, x1, y1 = [int(v) for v in bbox(q["p"])]; w, h = x1 - x0, y1 - y0
        dx, dy = dict(l=(-1300, 0), r=(1300, 0), u=(0, -2000), d=(0, 2000)).get(q["f"], (0, 0)); dx *= 1 - k; dy *= 1 - k; z = max(.05, k) if q["f"] == "z" else 1
        s = shake(t, q["h"]) if q["h"] else (0, 0)
        b = pattern(q["b"], w, h, int(t * 8) % 3 if q["b"].split(":")[0] in ("focus", "speed", "flash", "rays") else 0, q["c"]).copy()
        if q["n"]:
            g = cell(q["n"], t, q["fix"])
            if g.size != (w, h): g = g.resize((w, h), Image.LANCZOS)
            b.paste(g, (int(s[0]), int(s[1])), g)
        m = Image.new("L", (w * 2, h * 2), 0); ImageDraw.Draw(m).polygon([((x - x0) * 2, (y - y0) * 2) for x, y in q["p"]], fill=255); m = m.resize((w, h), Image.BOX)
        pt = [((x - (x0 + x1) / 2) * z + (x0 + x1) / 2 + dx + s[0] * .4, (y - (y0 + y1) / 2) * z + (y0 + y1) / 2 + dy + s[1] * .4) for x, y in q["p"]]
        if z != 1: b, m = [a.resize((max(1, int(w * z)), max(1, int(h * z)))) for a in (b, m)]
        ox, oy = int(min(x for x, _ in pt)), int(min(y for _, y in pt)); poly(im, pt, None, PAPER, 34); im.paste(b, (ox, oy), m); poly(im, pt, None, INK, 11)

def poly(im, pts, fill, edge=INK, wd=8):
    """なめらかな多角形（縁つき）"""
    a = np.asarray(im).copy(); q = np.round(np.array(pts) * 16).astype(np.int32)
    if fill is not None: cv2.fillPoly(a, [q], fill, cv2.LINE_AA, 4)
    if wd: cv2.polylines(a, [q], True, edge, int(wd), cv2.LINE_AA, 4)
    im.paste(Image.fromarray(a))
def rich(im, xy, s, size, font="g", col=INK, hi=RED, st=0, stc=PAPER):
    """[ ]の中を強調色にした1行"""
    f = F(size, font); parts, cur, c = [], "", col
    for ch in s + "]":
        if ch in "[]":
            if cur: parts.append((cur, c))
            cur = ""; c = hi if ch == "[" else col
        else: cur += ch
    d = ImageDraw.Draw(im); x = xy[0] - sum(f.getlength(p) for p, _ in parts) / 2
    for p, c in parts: d.text((x, xy[1]), p, font=f, fill=c, anchor="lm", stroke_width=st, stroke_fill=stc); x += f.getlength(p)
def plain(s): return s.replace("[", "").replace("]", "")
def cap(im, t, a, b, lines, y=1500, size=72):
    """ナレーション枠（字幕）"""
    if not a <= t < b: return
    k = .85 + .15 * hard(t, a, .14); z = int(size * k); w = max(F(z).getlength(plain(l)) for l in lines) / 2 + 42; h = len(lines) * z * .66 + 26
    poly(im, [(540 - w + 10, y - h + 12), (540 + w + 10, y - h + 12), (540 + w + 10, y + h + 12), (540 - w + 10, y + h + 12)], INK, INK, 4)
    poly(im, [(540 - w, y - h), (540 + w, y - h), (540 + w, y + h), (540 - w, y + h)], PAPER, INK, 9)
    for i, l in enumerate(lines): rich(im, (540, y + (i - (len(lines) - 1) / 2) * z * 1.28 - 2), l, z)
def balloon(im, t, a, b, xy, lines, size=58, kind="round", tail=None, fill=PAPER, col=INK, hi=RED):
    """吹き出し。kind: round spike / tail=しっぽの先"""
    if not a <= t < b: return
    k = max(.1, hard(t, a)); z = max(8, int(size * k)); x, y = xy; w = max(F(z).getlength(plain(l)) for l in lines) / 2 + z * .85; h = len(lines) * z * .68 + z * .62
    if tail:
        ang = math.atan2(tail[1] - y, tail[0] - x); tp = [(x + w * .8 * math.cos(ang + s * .28), y + h * .8 * math.sin(ang + s * .28)) for s in (-1, 1)]; tri = [tp[0], (x + (tail[0] - x) * k, y + (tail[1] - y) * k), tp[1]]; poly(im, tri, fill, INK, 9)
    n = 44 if kind == "spike" else 72; rn = random.Random(len(lines[0]))
    pts = [(x + w * r * math.cos(i * 2 * math.pi / n), y + h * r * math.sin(i * 2 * math.pi / n)) for i in range(n) for r in [((rn.uniform(1.28, 1.5) if i % 2 else 1.04) if kind == "spike" else 1.08)]]
    poly(im, pts, fill, INK, 9)
    if tail and kind != "spike": poly(im, tri, fill, None, 0)
    for i, l in enumerate(lines): rich(im, (x, y + (i - (len(lines) - 1) / 2) * z * 1.28 - 2), l, z, "g", col, hi)
_sf = {}
def sfx_t(im, t, a, b, xy, s, size, ang=-8, fill=INK, edge=PAPER, font="r", wob=0, out=None):
    """描き文字。1文字ずつ大きさをずらし、白フチをつける"""
    if not a <= t < b: return
    key = (s, size, ang, fill, edge, font, out)
    if key not in _sf:
        rn = random.Random(len(s) + size); fs = [F(int(size * rn.uniform(.9, 1.12)), font) for _ in s]; w = int(sum(f.getlength(c) for f, c in zip(fs, s)) + size); h = int(size * 2)
        g = Image.new("RGBA", (w, h), (*edge, 0)); d = ImageDraw.Draw(g); o = out or (INK if fill != INK else None)
        for st, c in ([(int(size * .19), o)] if o else []) + [(int(size * .11), edge), (0, fill)]:
            x = size / 2; r2 = random.Random(5)
            for f, ch in zip(fs, s): d.text((x, h / 2 + r2.uniform(-.06, .06) * size), ch, font=f, fill=c, stroke_width=st, stroke_fill=c, anchor="lm"); x += f.getlength(ch) * .96
        _sf[key] = g.rotate(-ang, expand=True, resample=Image.BICUBIC)
    g = _sf[key]; k = 1 + 1.3 * max(0, 1 - (t - a) / .11) + wob * math.sin(t * 40)
    if k != 1: g = g.resize((int(g.width * k), int(g.height * k)))
    im.paste(g, (int(xy[0] - g.width / 2 + wob * 90 * math.sin(t * 61)), int(xy[1] - g.height / 2 + wob * 90 * math.cos(t * 53))), g)
def plate(im, t, a, b, xy, s, size, fill=PAPER, col=INK, font="d", ang=0):
    """傾けられる札（値札・名札）"""
    if not a <= t < b: return
    k = max(.05, hard(t, a)); z = max(8, int(size * k)); w = F(z, font).getlength(s) / 2 + z * .4; h = z * .72; r = math.radians(ang); c, q = math.cos(r), math.sin(r)
    pt = [(xy[0] + x * c - y * q, xy[1] + x * q + y * c) for x, y in ((-w, -h), (w, -h), (w, h), (-w, h))]
    poly(im, [(x + 9, y + 11) for x, y in pt], INK, INK, 4); poly(im, pt, fill, INK, 9)
    g = Image.new("RGBA", (int(2 * w), int(2 * h)), (*col, 0)); ImageDraw.Draw(g).text((w, h - z * .04), s, font=F(z, font), fill=col, anchor="mm"); g = g.rotate(-ang, expand=True, resample=Image.BICUBIC)
    im.paste(g, (int(xy[0] - g.width / 2), int(xy[1] - g.height / 2)), g)
def note(im, t, a, b, s, y=1640):
    if not a <= t < b: return
    w = F(34).getlength(s) / 2 + 18; poly(im, [(540 - w, y - 27), (540 + w, y - 27), (540 + w, y + 27), (540 - w, y + 27)], PAPER, INK, 4); rich(im, (540, y - 1), s, 34)
PAGES, CAP = [], []
def base(t):
    im = Image.new("RGB", (X, Y), PAPER)
    for a, b, ps in PAGES:
        if a <= t < b: page(im, t, ps)
    return im
def caps(im, t, C, end):
    """C=(文, 始まり割合, 終わり割合, 行)。最初の1枚は0秒から、ループのつなぎでも出す"""
    if t >= end + .1: t, end = 0, 99
    for n, (i, a, b, l) in enumerate(C): cap(im, t, -9 if n == 0 else S[i] + D[i] * a, min(S[i] + D[i] * b, end), l)
def still(ps, a, frm="d"):
    """最初のページを a 秒に滑り込ませる（ループのつなぎ）"""
    return [dict(q, at=a, f=f, h=None, fix=0) for q, f in zip(ps, frm)]
