"""漫画の仕上げ：コマ割り・効果線・描き文字・ふきだし・ナレーション枠・効果音・BGM。
使い方: python3 manga.py 動画フォルダ 作業フォルダ 言語 出力.mp4   /  確認: 出力の代わりに --still 秒,秒,..."""
import functools, json, math, os, subprocess, sys, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont
V, W, LANG, OUT = sys.argv[1:5]; JA = LANG == "ja"
T = json.load(open(f"{W}/timeline.json")); S, D, END = T["start"], T["dur"], T["end"]; SHOTS = json.load(open(f"{W}/shots.json"))
FPS, X, Y = 24, 1080, 1920
WH, DK, PAPER = "#FFFFFF", "#17131C", "#FFFFFF"
J = lambda a, b: a if JA else b
FN = dict(cap="MPLUSRounded1c-Black.ttf", sfx=J("ReggaeOne-Regular.ttf", "Bangers-Regular.ttf"), big=J("DelaGothicOne-Regular.ttf", "Bangers-Regular.ttf"))
font = functools.lru_cache(None)(lambda k, n: ImageFont.truetype(f"{W}/{FN[k]}", n))
cl = lambda x: max(0., min(1., x))
def ease(t, a, d): x = cl((t - a) / d); return x * x * (3 - 2 * x)
def pop(t, a, d=.2):
    x = (t - a) / d
    return 0 if x < 0 else 1 if x >= 1 else 1 + 2.7 * (x - 1) ** 3 + 1.7 * (x - 1) ** 2
def slam(t, a, d=.16):
    """大きい状態から叩きつける"""
    return 0 if t < a else 1 + 1.3 * (1 - cl((t - a) / d)) ** 2

# ---------- 背景（効果線） ----------
@functools.lru_cache(None)
def bg(kind, w, h, v, acc, c=None):
    r = np.random.default_rng(v + 11); im = Image.new("RGB", (w, h), WH); d = ImageDraw.Draw(im); cx, cy = c or (w / 2, h / 2); R_ = math.hypot(w, h)
    if kind in ("focus", "focusdark", "focusacc"):
        a, b = {"focus": (WH, DK), "focusdark": (DK, WH), "focusacc": (acc, WH)}[kind]; d.rectangle((0, 0, w, h), fill=a)
        for th in np.arange(0, 2 * math.pi, .034 if kind != "focusacc" else .3):
            th += r.uniform(-.012, .012); q = r.uniform(.003, .013) if kind != "focusacc" else .075; s = min(w, h) * r.uniform(.44, .62) if kind != "focusacc" else 0
            d.polygon([(cx + s * math.cos(th), cy + s * 1.25 * math.sin(th)), (cx + R_ * math.cos(th - q), cy + R_ * math.sin(th - q)), (cx + R_ * math.cos(th + q), cy + R_ * math.sin(th + q))], fill=b)
    elif kind in ("speed", "fall"):
        for _ in range(70):
            u = r.uniform(0, 1); l = r.uniform(.3, 1); s = r.uniform(-.2, 1); k = r.uniform(1, 6)
            if abs(u - .5) < .16 and r.random() < .75: continue
            p = [(s * w, u * h), ((s + l) * w, u * h - k), ((s + l) * w, u * h + k)] if kind == "speed" else [(u * w, s * h), (u * w - k, (s + l) * h), (u * w + k, (s + l) * h)]
            d.polygon(p, fill=DK)
    elif kind in ("tone", "toneup", "dark", "acc", "sky"):
        if kind == "dark": d.rectangle((0, 0, w, h), fill="#2A2533")
        if kind == "acc": d.rectangle((0, 0, w, h), fill=acc)
        col = {"dark": DK, "acc": WH}.get(kind, "#B9B5C2"); g = 22
        for j in range(-1, h // g * 2 + 3):
            for i in range(-1, w // g + 2):
                x, y = i * g + (j % 2) * g / 2, j * g / 2; k = 1 - y / h if kind in ("toneup", "acc", "sky") else y / h; q = g * .52 * max(0, k * 1.25 - .3)
                if q > .8: d.ellipse((x - q, y - q, x + q, y + q), fill=col)
        if kind == "sky":
            for x, y, s in ((.2, .17, 1), (.75, .1, .8), (.9, .3, .6)):
                for a, b, k in ((-60, 10, 46), (0, -12, 64), (64, 12, 44)): d.ellipse((x * w + (a - k) * s, y * h + (b - k) * s, x * w + (a + k) * s, y * h + (b + k) * s), fill=WH)
    elif kind == "night":
        d.rectangle((0, 0, w, h), fill=DK)
        for _ in range(50): x, y, k = r.uniform(0, w), r.uniform(0, h), r.uniform(1, 3.5); d.ellipse((x - k, y - k, x + k, y + k), fill=WH)
    elif kind == "gloom":
        for _ in range(90): x = r.uniform(0, w); d.line((x, 0, x, h * r.uniform(.15, .6)), fill=DK, width=int(r.integers(1, 5)))
    return im
FULL = [(0, 0), (X, 0), (X, Y), (0, Y)]
@functools.lru_cache(40)
def shot(name, n, w, h):
    while OUT == "--still" and n > 0 and not os.path.exists(f"{W}/f/{name}_{n:04d}.png"): n -= 1
    if not os.path.exists(f"{W}/f/{name}_{n:04d}.png"): n = min(int(q[-8:-4]) for q in os.listdir(f"{W}/f") if q[:-9] == name)
    return Image.open(f"{W}/f/{name}_{n:04d}.png").convert("RGBA").resize((w, h), Image.LANCZOS)
def sframe(name, t):
    a, b = SHOTS[name]["t"]; return max(int(a * 12), min(int(t * 12 + 1e-6), min(T["frames"], math.ceil(b * 12)) - 1))
def panel(im, t, name, poly, kind, t0, enter="slam", c=None, live=True):
    """コマを1つ描く。t0=登場時刻　enter=slam/left/right/up/None"""
    if t < t0: return
    xs, ys = [p[0] for p in poly], [p[1] for p in poly]; x0, y0, x1, y1 = min(xs), min(ys), max(xs), max(ys); w, h = int(x1 - x0), int(y1 - y0); k = 1 - ease(t, t0, .17); dx = dy = 0; z = 1
    if enter == "left": dx = -X * k
    if enter == "right": dx = X * k
    if enter == "up": dy = Y * k
    if enter == "slam": z = 1 + .22 * (1 - cl((t - t0) / .2)) ** 2
    b = bg(kind, w, h, int(t * 8) % 3 if kind[:5] in ("focus", "speed", "fall") else 0, ACC, c).copy()
    s = shot(name, sframe(name, t if live else 0), w, h); b.paste(s, (0, 0), s)
    if z > 1.002: q = b.resize((int(w * z), int(h * z)), Image.BILINEAR); b = q.crop(((q.width - w) // 2, (q.height - h) // 2, (q.width - w) // 2 + w, (q.height - h) // 2 + h))
    o = [(p[0] - x0, p[1] - y0) for p in poly]; full = poly == FULL
    if full: im.paste(b, (int(x0 + dx), int(y0 + dy))); return
    m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).polygon(o, fill=255); im.paste(b, (int(x0 + dx), int(y0 + dy)), m)
    e = [(p[0] + dx, p[1] + dy) for p in poly]; ImageDraw.Draw(im).line(e + e[:2], fill=DK, width=11, joint="curve")
def cut(im, t, name, poly, kind, t0, t1, oy, enter="slam"):
    """t0〜t1 は全画面、t1 から poly のコマに縮む（縦 oy から下を切り出す）。余白を作らない"""
    if t < t1: return panel(im, t, name, FULL, kind, t0, enter)
    h = int(max(p[1] for p in poly)); k = ease(t, t1, .17); o = int(oy * k); s = shot(name, sframe(name, t), X, Y); b = bg(kind, X, Y, int(t * 8) % 3 if kind[:5] in ("focus", "speed", "fall") else 0, ACC, None).copy(); b.paste(s, (0, 0), s); b = b.crop((0, o, X, o + h))
    m = Image.new("L", (X, h), 0); ImageDraw.Draw(m).polygon(poly, fill=255); im.paste(b, (0, 0), m); ImageDraw.Draw(im).line(list(poly) + list(poly[:2]), fill=DK, width=11, joint="curve")
# ---------- 文字 ----------
@functools.lru_cache(300)
def glyph(s, kind, size, fg, st, st2, vert):
    st, st2 = (0, st + .02) if fg == DK else (st, st2); f = font(kind, size); a, b = int(size * st), int(size * (st + st2)); L = list(s) if vert else s.split("\n"); lh = size * (1.0 if vert else 1.08); w = max(f.getlength(l) for l in L)
    im = Image.new("RGBA", (int(w + 2 * b + size * .5), int(lh * len(L) + 2 * b + size * .5))); d = ImageDraw.Draw(im)
    for stw, col in ((b, WH), (a, DK), (0, fg)):
        if stw or col == fg:
            for i, l in enumerate(L): d.text((im.width / 2, im.height / 2 + (i - (len(L) - 1) / 2) * lh), l, font=f, fill=col, stroke_width=stw, stroke_fill=col, anchor="mm")
    return im
def word(im, t, xy, s, size, a, b=99, fg=None, rot=0, mode="slam", kind="sfx", st=.09, st2=.07, vert=False, shake=0):
    """描き文字"""
    if not a <= t < b: return
    k = slam(t, a) if mode == "slam" else pop(t, a) if mode == "pop" else 1
    if k < .05: return
    g = glyph(s, kind, size, fg or DK, st, st2, vert); n = int(t * 12); w = 1.5 * math.sin(n * 2.4) if shake else 0
    g = g.resize((max(1, int(g.width * k)), max(1, int(g.height * k))), Image.BILINEAR).rotate(rot + w, Image.BICUBIC, expand=True)
    if g.width > X - 20 and k <= 1.001: g = g.resize((X - 20, g.height * (X - 20) // g.width), Image.BILINEAR)
    x = xy[0] if g.width > X - 20 else max(g.width / 2 + 10, min(X - g.width / 2 - 10, xy[0]))     # 画面の外に切れないようにする
    im.paste(g, (int(x - g.width / 2 + shake * math.sin(n * 5.1)), int(xy[1] - g.height / 2 + shake * math.cos(n * 3.7))), g)
def bubble(im, t, xy, s, size, a, b=99, burst=False, tail=None, fg=DK, fill=WH, kind="cap"):
    if not a <= t < b: return
    k = max(.05, pop(t, a, .22)); size = int(size * k); f = font(kind, max(8, size)); L = s.split("\n"); w = max(f.getlength(l) for l in L) / 2 * 1.3 + size * .55; h = len(L) * size * .62 * 1.3 + size * .5; x, y = xy; d = ImageDraw.Draw(im)
    n = 46 if burst else 60; r = np.random.default_rng(3 + int(t * 8) % 2); p = []
    for i in range(n): th = 2 * math.pi * i / n; q = (1.05 + (.3 + .12 * r.random() if i % 2 else 0)) if burst else 1; p.append((x + w * q * math.cos(th), y + h * q * math.sin(th)))
    if tail:
        th = math.atan2((tail[1] - y) / h, (tail[0] - x) / w); tr = [(x + w * .93 * math.cos(th + e), y + h * .93 * math.sin(th + e)) for e in (-.2, .2)]
        tp = (x + (tail[0] - x) * k, y + (tail[1] - y) * k); d.polygon([tr[0], tp, tr[1]], fill=fill); d.line([tr[0], tp, tr[1]], fill=DK, width=9, joint="curve")
    d.polygon(p, fill=fill); d.line(p + p[:2], fill=DK, width=9, joint="curve")
    if tail: d.polygon([(x + (q[0] - x) * .97, y + (q[1] - y) * .97) for q in tr] + [((tr[0][0] + tr[1][0]) / 2 * .85 + tp[0] * .15, (tr[0][1] + tr[1][1]) / 2 * .85 + tp[1] * .15)], fill=fill)
    for i, l in enumerate(L): d.text((x, y + (i - (len(L) - 1) / 2) * size * 1.22), l, font=f, fill=fg, anchor="mm")
def label(im, t, xy, s, size, a, b=99, bgc=DK, fg=WH, rot=0):
    if not a <= t < b: return
    k = max(.05, pop(t, a)); f = font("cap", size); w, h = int(f.getlength(s) + size * .9), int(size * 1.5); g = Image.new("RGBA", (w + 12, h + 12)); d = ImageDraw.Draw(g)
    d.rectangle((3, 3, w + 8, h + 8), fill=bgc, outline=DK, width=7); d.text((w / 2 + 6, h / 2 + 4), s, font=f, fill=fg, anchor="mm")
    g = g.resize((max(1, int(g.width * k)), max(1, int(g.height * k)))).rotate(rot, Image.BICUBIC, expand=True); im.paste(g, (int(xy[0] - g.width / 2), int(xy[1] - g.height / 2)), g)
def note(im, s):
    f = font("cap", 30); d = ImageDraw.Draw(im); s, *more = s.split("\n")
    for i, m in enumerate(more): d.text((540, 1756 + 40 * i), m, font=f, fill=DK, stroke_width=7, stroke_fill=WH, anchor="mm")
    d.text((540, 1716), s, font=f, fill=DK, stroke_width=7, stroke_fill=WH, anchor="mm")
def caption(im, s, y, k=1):
    """ナレーション枠。[ ]の中はマーカー"""
    size = 72 if JA else 66; L = s.split("\n"); f = font("cap", size); wid = lambda l: f.getlength(l.replace("[", "").replace("]", ""))
    while max(map(wid, L)) > 930: size -= 2; f = font("cap", size)
    w = max(map(wid, L)) / 2 + 34; lh = size * 1.28; h = lh * len(L) / 2 + 20; d = ImageDraw.Draw(im); y += (1 - k) * 26
    d.rectangle((540 - w + 9, y - h + 9, 540 + w + 9, y + h + 9), fill=DK); d.rectangle((540 - w, y - h, 540 + w, y + h), fill=WH, outline=DK, width=8)
    for i, l in enumerate(L):
        x = 540 - wid(l) / 2; yy = y + (i - (len(L) - 1) / 2) * lh; on = False; cur = ""
        for ch in l + "\0":
            if ch in "[]\0":
                if cur:
                    if on: d.rectangle((x - 5, yy - size * .1, x + f.getlength(cur) + 5, yy + size * .56), fill=ACC)
                    d.text((x, yy), cur, font=f, fill=DK, anchor="lm"); x += f.getlength(cur)
                cur = ""; on = ch == "["
            else: cur += ch

# ---------- 声 ----------
R = 48000; N = int(END * R); rng = np.random.default_rng(1); sfx = np.zeros(N)
def load(i):
    w = wave.open(f"{W}/t{i}.wav"); x = np.frombuffer(w.readframes(w.getnframes()), np.int16) / 32768; x = x * np.clip(np.arange(len(x)) / 200, 0, 1) * np.clip(np.arange(len(x))[::-1] / 200, 0, 1); return np.interp(np.arange(int(len(x) * R / w.getframerate())) / R, np.arange(len(x)) / w.getframerate(), x)
VO = [load(i) for i in range(7)]
def gaps(i):
    x = np.abs(VO[i]); k = int(.02 * R); e = x[:len(x) // k * k].reshape(-1, k).max(1) < .02; out = []; a = None
    for n, q in enumerate(list(e) + [False]):
        if q and a is None: a = n
        if not q and a is not None:
            if out and a * .02 - out[-1][1] < .1: out[-1] = (out[-1][0], n * .02)
            elif n - a >= 5: out.append((a * .02, n * .02))
            a = None
    return out
def timing(CAPS):
    """字幕の切り替わりを文字数で見積もり、近くの息つぎに合わせる"""
    out = []
    for i, ch in enumerate(CAPS):
        ws = [c[1] if isinstance(c, tuple) else sum(1 for q in c if q not in "[]\n 、。") for c in ch]; tx = [c[0] if isinstance(c, tuple) else c for c in ch]; g = gaps(i); cum = np.cumsum([0] + ws) / max(1, sum(ws)) * D[i]; b = [0]
        for q in cum[1:-1]:
            near = [z for z in g if abs((z[0] + z[1]) / 2 - q) < .75 and z[1] > b[-1] + .3]; b.append(min(near, key=lambda z: abs((z[0] + z[1]) / 2 - q))[1] - .04 if near else q)
        nx = S[i + 1] if i < 6 else END; b.append(nx - S[i] - (.0 if i < 6 else .0)); out += [(S[i] + p, S[i] + q, s) for p, q, s in zip(b, b[1:], tx)]
    return out

# ---------- 音の部品（すべて自作） ----------
def add(buf, t, x, g=1.):
    i = int(t * R)
    if i < 0: x = x[-i:]; i = 0
    x = x[:max(0, N - i)]; buf[i:i + len(x)] += x * g
def env(n, dec): return np.exp(-np.arange(n) / R / dec) * np.minimum(1, np.arange(n) / 60)
def tone(f, d, dec, h=((1, 1),)): n = int(d * R); t = np.arange(n) / R; return sum(a * np.sin(2 * np.pi * f * k * t) for k, a in h) * env(n, dec)
def sweep(f0, f1, d, dec, h=((1, 1),)): n = int(d * R); p = 2 * np.pi * np.cumsum(np.geomspace(f0, f1, n)) / R; return sum(a * np.sin(p * k) for k, a in h) * env(n, dec)
def nz(d, lo=0, hi=20000):
    n = int(d * R); F = np.fft.rfft(rng.standard_normal(n)); q = np.fft.rfftfreq(n, 1 / R); F[(q < lo) | (q > hi)] = 0; x = np.fft.irfft(F, n); return x / (np.std(x) + 1e-9) * .3
def hump(x): return x * np.sin(np.pi * np.arange(len(x)) / len(x)) ** 2
BELL, MAR, SQ = ((1, 1), (2.76, .5), (5.4, .25)), ((1, 1), (4, .25), (10, .06)), ((1, 1), (3, .33), (5, .2), (7, .14))
class F:
    """効果音。F.名前(時刻, 音量)"""
    def whoosh(t, g=.6, d=.35): add(sfx, t, hump(nz(d, 400, 5000)), g)
    def don(t, g=1.): add(sfx, t, sweep(150, 48, .7, .2, ((1, 1), (2, .3))) + .8 * nz(.7, 60, 2500) * env(int(.7 * R), .05), g)          # 和太鼓のドン
    def dodon(t, g=1.): F.don(t, g * .8); F.don(t + .125, g)
    def fall(t, d=.95, g=.12): n = int(d * R); q = np.geomspace(1900, 420, n) * (1 + .012 * np.sin(np.arange(n) / R * 50)); add(sfx, t, np.sin(2 * np.pi * np.cumsum(q) / R) * np.minimum(1, np.arange(n) / 2000), g)      # ヒュ〜と落ちる
    def heart(t, g=.9): add(sfx, t, sweep(75, 45, .25, .09), g); add(sfx, t + .2, sweep(65, 40, .3, .1), g * .75)
    def drop(t, g=.6): add(sfx, t, sweep(900, 260, .16, .05), g); add(sfx, t + .015, nz(.08, 200, 1800) * env(int(.08 * R), .02), g)       # ポトッ
    def rattle(t, g=.5): [add(sfx, t + .045 * k, nz(.05, 300 + 90 * (k % 3), 3200) * env(int(.05 * R), .015), g * (.6 + .4 * (k % 2))) for k in range(8)]; add(sfx, t + .38, sweep(210, 90, .3, .06, ((1, 1), (2.7, .5))) + nz(.3, 200, 4000) * env(int(.3 * R), .03), g * 1.5)
    def pop(t, g=.35, f=480): n = int(.1 * R); add(sfx, t, np.sin(2 * np.pi * np.cumsum(np.geomspace(f, f * 2.2, n)) / R) * np.sin(np.pi * np.arange(n) / n), g)
    def spark(t, g=.16): [add(sfx, t + k * .045, tone(f, .7, .2, BELL), g) for k, f in enumerate((1568, 2093, 2637, 3136, 4186))]
    def coin(t, g=.22): add(sfx, t, tone(1976, .12, .05, SQ), g); add(sfx, t + .07, tone(2637, .5, .14, SQ), g)
    def clang(t, g=.6): add(sfx, t, tone(310, .9, .16, ((1, 1), (1.51, .8), (2.37, .7), (3.9, .5), (5.8, .3))) * .5 + nz(.9, 900, 9000) * env(int(.9 * R), .03) + sweep(120, 55, .9, .09), g)
    def stamp(t, g=.8): add(sfx, t, sweep(190, 70, .25, .06) + nz(.25, 300, 6000) * env(int(.25 * R), .02), g)
    def step(t, g=.25): add(sfx, t, sweep(260, 120, .07, .02) + nz(.07, 500, 3000) * env(int(.07 * R), .01), g)
    def wind(t, d=2, g=.3): n = int(d * R); add(sfx, t, hump(nz(d, 300, 1100)) * (1 + .5 * np.sin(np.arange(n) / R * 7)), g)
    def pen(t, d=1., g=.35): n = int(d * R); add(sfx, t, nz(d, 2500, 8000) * np.abs(np.sin(np.arange(n) / R * 26)) ** 2, g)
    def page(t, g=.5): add(sfx, t, hump(nz(.22, 1500, 9000)), g)
    def thunder(t, g=.9): add(sfx, t, nz(1.1, 40, 7000) * env(int(1.1 * R), .16), g); F.don(t, g * .8)
    def gaan(t, g=.3): [add(sfx, t, tone(f, 1.4, .5, ((1, 1), (2, .6), (3, .4), (4, .25))), g) for f in (92.5, 130.8, 185)]
    def stop(t, g=.5): add(sfx, t, sweep(420, 35, .7, .6, SQ), g * .6)
    def sad(t, g=.25): [add(sfx, t + k * .16, sweep(f, f * .94, .22, .14, SQ), g) for k, f in enumerate((392, 370, 349, 311))]
    def fan(t, g=.2): [add(sfx, t + d, sum(tone(f * m, l, l * .5, ((1, 1), (2, .5), (3, .35), (4, .2))) for m in (1, 1.26, 1.5)), g) for d, f, l in ((0, 523, .16), (.125, 523, .16), (.25, 784, .7))]
    def boing(t, g=.4): n = int(.4 * R); q = np.arange(n) / R; add(sfx, t, np.sin(2 * np.pi * np.cumsum(220 + 130 * np.sin(q * 38) * np.exp(-q * 5)) / R) * env(n, .12), g)
    def siren(t, g=.2): add(sfx, t, tone(988, .25, .2, SQ), g); add(sfx, t + .25, tone(784, .35, .2, SQ), g)
mid = lambda m: 440 * 2 ** ((m - 69) / 12)
def groove(buf, a, b, chords, kick="x...x...x...x...", snare="....x.......x...", hat="x.x.x.x.x.x.x.x.", bass="x..x..x...x..x..", arp="0.1.2.3.2.1.2.1.", inst="mar", pad=0, lead=None, g=1., clank=""):
    """120BPMの16分音符で a〜b 秒を鳴らす。chords は1小節(2秒)ごと"""
    e = .125; I = dict(mar=lambda f: tone(f, .5, .13, MAR), box=lambda f: tone(f * 2, 1.2, .35, BELL) * .7, sq=lambda f: tone(f, .2, .1, SQ) * .6, gtr=lambda f: np.tanh(4 * tone(f, .26, .2, ((1, 1), (2, .5), (1.5, .8)))) * .5)[inst]
    for n in range(round((b - a) / e)):
        t = a + n * e; q = n % 16; c = chords[n // 16 % len(chords)]; on = lambda s: len(s) > q and s[q] == "x"
        if on(kick): add(buf, t, sweep(140, 46, .28, .09), .75 * g)
        if on(snare): add(buf, t, nz(.2, 700, 9000) * env(int(.2 * R), .05) + .3 * tone(190, .2, .04), .5 * g)
        if on(hat): add(buf, t, nz(.05, 7000, 18000) * env(int(.05 * R), .012), (.22 if q % 4 else .3) * g)
        if on(clank): add(buf, t, tone(520 if q % 8 else 390, .3, .05, ((1, 1), (1.5, .8), (2.4, .7), (3.8, .5))), .22 * g)
        if on(bass): add(buf, t, tone(mid(c[0] - 24), .3, .16, ((1, 1), (2, .6), (3, .3), (4, .15))), .42 * g)
        if arp and arp[q] != ".": add(buf, t, I(mid(c[int(arp[q]) % len(c)])), .2 * g)
        if pad and q == 0: x = sum(tone(mid(k), 2.1, 9, ((1, 1), (1.004, .8), (2, .25))) for k in c); x *= np.minimum(1, np.arange(len(x)) / R / .25) * np.minimum(1, np.arange(len(x))[::-1] / R / .3); add(buf, t, x, pad * g)
        if lead and lead[n % len(lead)]: add(buf, t, tone(mid(lead[n % len(lead)]), .7, .22, BELL if inst == "box" else MAR), .17 * g)

G = globals(); ACC = "#FFD21F"
exec(compile(open(f"{V}/direct.py").read(), f"{V}/direct.py", "exec"), G)      # ACC, CAPS, page(im,t), draw(im,t), SHAKE, sound(), bgm(buf), MUTE
CAP = timing(CAPS)
def frame(n):
    t = n / FPS; im = bg("acc", X, Y, 0, ACC).copy(); page(im, t)
    draw(im, t)
    for a, d, g in SHAKE():
        if a <= t < a + d:
            k = g * (1 - (t - a) / d); dx, dy = int(k * math.sin(n * 2.9)), int(k * math.cos(n * 4.3)); q = im.resize((int(X * 1.03), int(Y * 1.03)), Image.BILINEAR); ox, oy = int(X * .015), int(Y * .015); im = q.crop((ox + dx, oy + dy, ox + dx + X, oy + dy + Y))
    for a, b, s in CAP:
        if a <= t < b and s: caption(im, s, CY(t), cl((t - a) / .1))
    for a, c in FLASH():
        if a <= t < a + 2 / FPS: im = Image.new("RGB", (X, Y), c) if t < a + 1 / FPS else Image.blend(im, Image.new("RGB", (X, Y), c), .5)
    return im
if __name__ == "__main__":
    if OUT == "--still":
        for v in sys.argv[5].split(","): frame(round(float(v) * FPS)).save(f"{W}/still_{float(v):05.2f}.jpg", quality=88)
        sys.exit()
    sound(); mus = np.zeros(N); bgm(mus); voice = np.zeros(N)
    for a, b in MUTE(): i, j = int(a * R), int(b * R); f = int(.03 * R); mus[i:j] = 0; mus[max(0, i - f):i] *= np.linspace(1, 0, min(i, f))
    for i, s in enumerate(S): x = VO[i]; add(voice, s, x * .13 / np.sqrt(np.mean(x[np.abs(x) > .01] ** 2)))
    k = np.ones(int(.15 * R)) / int(.15 * R); act = np.clip(np.convolve(np.abs(voice), k, "same") * 25, 0, 1)
    mixd = np.tanh((voice * 1.25 + sfx * .42 * (1 - .45 * act) + mus * .34 * (1 - .64 * act)) * 1.1)
    with wave.open(f"{W}/mix.wav", "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(R); w.writeframes((mixd * 32000).astype(np.int16).tobytes())
    if OUT == "--audio": sys.exit()      # 音だけ作る
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{X}x{Y}", "-r", str(FPS), "-i", "-", "-i", f"{W}/mix.wav", "-c:v", "libx264", "-threads", "1", "-preset", "fast", "-crf", "19", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
        "-vf", "scale=out_color_matrix=bt709", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "48000", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-t", str(END), OUT], stdin=subprocess.PIPE)
    for n in range(round(END * FPS)): p.stdin.write(frame(n).tobytes())
    p.stdin.close(); sys.exit(p.wait())
