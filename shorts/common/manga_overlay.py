"""漫画風ショートの仕上げ：背景・集中線・コマの切り替え・描き文字・字幕・音を足してMP4にする。
使い方: python3 manga_overlay.py 動画フォルダ 作業フォルダ ja|en 出力.mp4   /  静止画: 最後に --still 秒,秒  /  音だけ: 最後に --audio
動画ごとの内容は各フォルダの direct.py（BG, CAP, draw, sound, SONG を定義。tr("日本語","English") で言語を切り替える）"""
import json, math, random, subprocess, sys, wave
import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFont
V, W, LANG, OUT = sys.argv[1:5]; JA = LANG == "ja"
T = json.load(open(f"{W}/timeline.json")); S, D, DL, END = T["start"], T["dur"], T["dur_" + LANG], T["end"]
EV, ANC = json.load(open(f"{W}/events.json")), json.load(open(f"{W}/anchors.json")); CUT = EV["cut"]
FPS, X, Y = 24, 1080, 1920
WH, YE, RE, GR, DK, BL, OR, PK = "#FFFFFF", "#FFE03A", "#FF3B3B", "#1FBF5B", "#1A1420", "#2F7BFF", "#FF8A1F", "#FF4F9A"
tr = lambda ja, en: ja if JA else en
_f = {}
def font(n, k="body"):
    p = "MPLUSRounded1c-Black.ttf" if k == "body" else "Dela.ttf" if JA else "Bangers.ttf"; return _f.setdefault((p, n), ImageFont.truetype(f"{W}/{p}", n))
def pop(t, a, d=.18):
    x = (t - a) / d; return 0 if x < 0 else 1 if x >= 1 else 1 + 2.7 * (x - 1) ** 3 + 1.7 * (x - 1) ** 2
def ease(t, a, d): x = max(0, min(1, (t - a) / d)); return x * x * (3 - 2 * x)
def fidx(t): return max(0, min(int(t * T["fps"] + 1e-6), T["frames"] - 1))
def anchor(k, t): return ANC[k][fidx(t)]
def shot(t): return max(0, sum(t >= a - 1e-6 for a in CUT) - 1)
hexc = lambda h: tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))

# ---------- 絵の部品 ----------
def bgpaint(t, n):
    """BG[n] = (色1, 色2, 種類)  burst=放射 / dots=網点 / gloom=どんより"""
    a, b, kind = BG[n]; im = Image.new("RGB", (X, Y), a); d = ImageDraw.Draw(im); q = int(t * 12)
    if kind == "burst":
        for i in range(18):
            u = i * math.pi / 9 + t * .22; d.polygon([(540, 860)] + [(540 + math.cos(u + k) * 1600, 860 + math.sin(u + k) * 1600) for k in (0, math.pi / 18)], fill=b)
    elif kind == "dots":
        for j in range(34):
            r = 25 * (1 - j / 34) ** 1.1
            for i in range(-1, 24):
                x, y = i * 48 + (j % 2) * 24, j * 42; d.ellipse((x - r, y - r, x + r, y + r), fill=b)
    else:
        rg = random.Random(3)
        for i in range(60): x = i * 18 + rg.randint(-4, 4); h = 420 + rg.random() * 560; w = rg.choice((2, 3, 5)); d.polygon([(x - w, 0), (x + w, 0), (x, h + 18 * math.sin(q + i))], fill=b)
    return im
def scene(t, n=None):
    f = Image.open(f"{W}/f/{fidx(t):04d}.png"); im = bgpaint(t, shot(t) if n is None else n)
    if f.size != (X, Y): f = f.resize((X, Y), Image.LANCZOS)
    im.paste(f, (0, 0), f); return im
def focus(im, t, xy, r=(430, 560), k=1., col=DK, seed=0):
    """集中線"""
    rg = random.Random(int(t * 12) * 7 + seed); d = ImageDraw.Draw(im); n = int(80 * k)
    for i in range(n):
        u = 2 * math.pi * (i + rg.random() * .8) / n; j = 1 + rg.random() * .55; w = (.008 + rg.random() * .017) * (.6 + .4 * k)
        d.polygon([(xy[0] + math.cos(u) * r[0] * j, xy[1] + math.sin(u) * r[1] * j)] + [(xy[0] + math.cos(u + q) * 2300, xy[1] + math.sin(u + q) * 2300) for q in (-w, w)], fill=col)
def paste_rot(im, lay, xy, rot):
    if rot: lay = lay.rotate(rot, Image.BICUBIC, expand=True)
    im.paste(lay, (int(xy[0] - lay.width / 2), int(xy[1] - lay.height / 2)), lay)
def sfxw(im, t, a, dur, xy, s, size=170, col=YE, rot=8, shake=5, fit=930):
    """描き文字（ドン！と出て少し震える）"""
    if not a <= t < a + dur: return
    k = 1.9 - .9 * min(1, (t - a) / .1) if t - a < .1 else 1 + .03 * math.sin(t * 40); f0 = font(int(size), "sfx"); lines = s.split("\n")
    wd = max(f0.getlength(l) for l in lines); size *= min(1, fit / (wd + size * .5)); size = max(8, int(size * k)); f = font(size, "sfx"); wd = max(f.getlength(l) for l in lines)
    m = int(size * .4); hh = int(size * 1.12); lay = Image.new("RGBA", (int(wd) + 2 * m, hh * len(lines) + 2 * m)); d = ImageDraw.Draw(lay)
    for st, c in ((.2, DK), (.12, WH), (.045, DK), (0, col)):
        for i, l in enumerate(lines): d.text((lay.width / 2, m + hh * (i + .5)), l, font=f, fill=c, stroke_width=int(size * st), stroke_fill=c, anchor="mm")
    rg = random.Random(int(t * 12)); g = shake * math.exp(-(t - a) * 3); paste_rot(im, lay, (xy[0] + rg.uniform(-g, g) * 3, xy[1] + rg.uniform(-g, g) * 3), rot)
def rich(s, col, hi):
    parts, cur, c = [], "", col
    for ch in s + "]":
        if ch in "[]":
            if cur: parts.append((cur, c))
            cur = ""; c = hi if ch == "[" else col
        else: cur += ch
    return parts
def caption(im, lines, y, k=1):
    """ナレーションの箱"""
    size = 76 if JA else 72; plain = [l.replace("[", "").replace("]", "") for l in lines]; w = max(font(size).getlength(l) for l in plain)
    size = int(size * min(1, 900 / w)); size = max(8, int(size * k)); f = font(size); w = max(f.getlength(l) for l in plain) / 2 + 38 * k; h = size * 1.24; H = h * len(lines) / 2 + 20 * k; d = ImageDraw.Draw(im)
    d.rectangle((540 - w + 10, y - H + 12, 540 + w + 10, y + H + 12), fill=DK); d.rectangle((540 - w, y - H, 540 + w, y + H), fill=WH, outline=DK, width=7)
    for j, l in enumerate(lines):
        x = 540 - f.getlength(plain[j]) / 2
        for p, c in rich(l, DK, "#E8202A"): d.text((x, y + (j - (len(lines) - 1) / 2) * h), p, font=f, fill=c, anchor="lm"); x += f.getlength(p)
def title(im, t, l1, l2, a=-1, y=(205, 370), col=YE):
    for s, yy, sz, c in ((l1, y[0], 104, WH), (l2, y[1], 158, col)): sfxw(im, t, a, 99, (540, yy), s, sz, c, 3, 0, 990)
def tag(im, t, a, b, xy, s, size=60, bg=RE, fg=WH, rot=0):
    """見出しの札"""
    if not a <= t < b: return
    f = font(max(8, int(size * pop(t, a)))); size = f.size; w, h = f.getlength(s) / 2 + size * .45, size * .78; lay = Image.new("RGBA", (int(2 * w) + 30, int(2 * h) + 30)); d = ImageDraw.Draw(lay); c = (lay.width / 2, lay.height / 2)
    d.rounded_rectangle((c[0] - w + 5, c[1] - h + 9, c[0] + w + 5, c[1] + h + 9), h * .35, fill=DK); d.rounded_rectangle((c[0] - w, c[1] - h, c[0] + w, c[1] + h), h * .35, fill=bg, outline=DK, width=6); d.text(c, s, font=f, fill=fg, anchor="mm")
    x = max(lay.width / 2 + 24, min(X - lay.width / 2 - 24, xy[0])); paste_rot(im, lay, (x, xy[1]), rot)
def bubble(im, t, a, b, xy, s, tail, size=62, spike=False):
    """吹き出し"""
    if not a <= t < b: return
    k = pop(t, a); f = font(max(8, int(size * k))); L = s.split("\n"); w = max(f.getlength(l) for l in L) / 2 * 1.28 + 46 * k; h = f.size * 1.2 * len(L) / 2 * 1.35 + 34 * k; x, y = max(w + 30, min(X - w - 30, xy[0])), xy[1]; d = ImageDraw.Draw(im)
    pts = [(x + math.cos(u) * w * r, y + math.sin(u) * h * r) for i in range(48) for u, r in [(i * math.pi / 24, (1.22 if i % 2 else .98) if spike else 1)]]
    u = math.atan2(tail[1] - y, tail[0] - x); T_ = [(x + math.cos(u + q) * w * .8, y + math.sin(u + q) * h * .8) for q in (-.28, .28)] + [(x + (tail[0] - x) * .8, y + (tail[1] - y) * .8)]
    d.polygon(T_, fill=WH, outline=DK, width=7); d.polygon(pts, fill=WH, outline=DK, width=7); d.polygon([(p[0] + (x - p[0]) * .1, p[1] + (y - p[1]) * .1) for p in T_], fill=WH)
    for i, l in enumerate(L): d.text((x, y + (i - (len(L) - 1) / 2) * f.size * 1.2), l, font=f, fill=DK, anchor="mm")
def stamp(im, t, a, b, xy, s, col=RE, size=190, rot=14):
    """判子（ドンと押される）"""
    if not a <= t < b: return
    k = 2.2 - 1.2 * min(1, (t - a) / .12); f = font(int(size * k), "sfx"); w, h = f.getlength(s) / 2 + 40 * k, f.size * .72; lay = Image.new("RGBA", (int(2 * w) + 60, int(2 * h) + 60)); d = ImageDraw.Draw(lay); c = (lay.width / 2, lay.height / 2)
    d.rounded_rectangle((c[0] - w, c[1] - h, c[0] + w, c[1] + h), 26, fill=WH, outline=DK, width=int(30 * k)); d.rounded_rectangle((c[0] - w + 8, c[1] - h + 8, c[0] + w - 8, c[1] + h - 8), 20, outline=col, width=int(16 * k)); d.text(c, s, font=f, fill=col, anchor="mm"); paste_rot(im, lay, xy, rot)
def inset(im, t, a, b, src, crop, box, gray=False, skew=26):
    """小さなコマ（前の場面をはめこむ）。crop=(中心x,中心y,幅)"""
    if not a <= t < b: return
    x0, y0, x1, y1 = box; k = ease(t, a, .16); w, h = x1 - x0, y1 - y0; cw = crop[2]; ch = cw * h / w
    p = scene(src).crop((int(crop[0] - cw / 2), int(crop[1] - ch / 2), int(crop[0] + cw / 2), int(crop[1] + ch / 2))).resize((w, h), Image.LANCZOS)
    if gray: p = Image.blend(p.convert("L").convert("RGB"), Image.new("RGB", p.size, "#8890B0"), .25)
    dy = int((1 - k) * -700); y0 += dy; y1 += dy; q = [(x0 + skew, y0), (x1, y0), (x1 - skew, y1), (x0, y1)]; m = Image.new("L", (X, Y)); ImageDraw.Draw(m).polygon(q, fill=255); full = Image.new("RGB", (X, Y)); full.paste(p, (x0, y0)); im.paste(full, (0, 0), m)
    d = ImageDraw.Draw(im); d.line(q + q[:2], fill=WH, width=26, joint="curve"); d.line(q + q[:2], fill=DK, width=10, joint="curve")

# ---------- 音（すべて自作・ステレオ） ----------
R = 48000; N = int(END * R); rng = np.random.default_rng(1); sfx = np.zeros((N, 2)); mus = np.zeros((N, 2)); gate = np.ones(N)
def add(buf, t, x, g=1., pan=0., wrap=False):
    i = int(t * R); x = x[:, None] * np.array([math.cos((pan + 1) * math.pi / 4), math.sin((pan + 1) * math.pi / 4)]) * 1.414 * g
    if wrap: np.add.at(buf, (i + np.arange(len(x))) % N, x); return
    if i < 0: x = x[-i:]; i = 0
    x = x[:max(0, N - i)]; buf[i:i + len(x)] += x
def env(n, dec, at=60): return np.exp(-np.arange(n) / R / dec) * np.minimum(1, np.arange(n) / at) * np.minimum(1, (n - np.arange(n)) / 200)
def tone(f, d, dec, h=((1, 1),)): n = int(d * R); t = np.arange(n) / R; return sum(a * np.sin(2 * np.pi * f * k * t) for k, a in h if f * k < 20000) * env(n, dec)
def sweep(f0, f1, d, dec=9, h=((1, 1),), curve=1.): n = int(d * R); f = f0 * (f1 / f0) ** (np.linspace(0, 1, n) ** curve); p = 2 * np.pi * np.cumsum(f) / R; return sum(a * np.sin(p * k) for k, a in h) * env(n, dec)
def noise(d, dec, k=1, at=60): x = rng.standard_normal(int(d * R)); x = np.convolve(x, np.ones(k) / k, "same") * k ** .5 if k > 1 else np.diff(x, prepend=0) * .7; return x * env(len(x), dec, at)
BELL, MAR, SAW = ((1, 1), (2.76, .5), (5.4, .25)), ((1, 1), (4, .25), (10, .06)), tuple((k, 1 / k) for k in range(1, 12))
def s_puchi(t, g=.8, f=1., pan=0.):
    """プチッ：硬いはじけ音＋短い空気の音"""
    add(sfx, t, sweep(620 * f, 1750 * f, .035, .02), g, pan); add(sfx, t, noise(.02, .0035), g * .8, pan); add(sfx, t + .012, sweep(300 * f, 160 * f, .07, .025), g * .55, pan)
def s_beep(t, g=.32, f=2093): n = int(.13 * R); x = np.sin(2 * np.pi * f * np.arange(n) / R) + .22 * np.sin(6 * np.pi * f * np.arange(n) / R); add(sfx, t, x * np.minimum(1, np.minimum(np.arange(n), n - np.arange(n)) / 150), g)
def s_engine(t, d=1.2, g=.4, f0=38, f1=72, pan=0.):
    n = int(d * R); f = np.interp(np.linspace(0, 1, n), [0, .35, 1], [f0, f1, f1 * .85]); p = np.cumsum(f) / R; x = sum(np.sin(2 * np.pi * p * k) / k ** .8 for k in range(1, 9)) * (.65 + .35 * np.sin(2 * np.pi * p * .5)) + .35 * np.convolve(rng.standard_normal(n), np.ones(18) / 18, "same") * (np.sin(2 * np.pi * p) > 0)
    add(sfx, t, x * .4 * np.sin(np.pi * np.linspace(0, 1, n)) ** .5, g, pan)
def s_horn(t, g=.25): [add(sfx, t + a, np.tanh(2 * tone(311, d, 1, SAW) + 2 * tone(392, d, 1, SAW)) * .5, g) for a, d in ((0, .1), (.15, .2))]
def s_whoosh(t, g=.6, d=.35, pan=0.): n = int(d * R); u = np.linspace(0, 1, n); x = rng.standard_normal(n); a, b = (np.convolve(x, np.ones(k) / k, "same") * k ** .5 for k in (40, 7)); add(sfx, t - d * .4, (a * (1 - u) + b * u) * np.sin(np.pi * u) ** 2, g * .5, pan)
def s_pop(t, f=420, g=.35, pan=0.): add(sfx, t, sweep(f, f * 2.1, .1, .06), g, pan)
def s_boing(t, g=.7):
    n = int(.85 * R); u = np.arange(n) / R; f = 150 * (1 + .9 * np.exp(-u * 4) * np.abs(np.sin(2 * np.pi * 7.5 * u))) * (1 + .35 * u); p = 2 * np.pi * np.cumsum(f) / R; add(sfx, t, (np.sin(p) + .5 * np.sin(2 * p) + .3 * np.sin(3 * p)) * np.exp(-u * 4), g)
def s_boom(t, g=.9): add(sfx, t, sweep(150, 42, .55, .2, curve=.4), g); add(sfx, t, noise(.25, .05, 5), g * .5)
def s_stamp(t, g=.8): add(sfx, t, sweep(190, 60, .25, .09, curve=.5), g); add(sfx, t, noise(.12, .02, 3), g * .7)
def s_fail(t, g=.28):
    for i, (f, d) in enumerate(((311, .2), (294, .2), (277, .62))):
        n = int(d * R); u = np.arange(n) / R; p = 2 * np.pi * np.cumsum(f * (1 + .025 * np.sin(2 * np.pi * 6 * u) * (i == 2)) * (1 - .06 * u * (i == 2))) / R; add(sfx, t + i * .21, sum(np.sin(p * k) / k ** 1.3 for k in range(1, 8)) * np.minimum(1, u / .02) * np.minimum(1, (d - u) / .05), g)
def s_coin(t, g=.22, pan=0.): add(sfx, t, tone(1976, .09, .06, BELL), g, pan); add(sfx, t + .06, tone(2637, .45, .13, BELL), g, pan)
def s_star(t, g=.2): [add(sfx, t + k * .045, tone(f, .8, .22, BELL), g * (1 - k * .06), -.6 + k * .24) for k, f in enumerate((1568, 1976, 2349, 3136, 3951, 4699))]
def s_tada(t, g=.3): [add(sfx, t + a, tone(f, d, .4, SAW), g * .32, p) for a, d in ((0, .13), (.14, .9)) for f, p in ((523, -.4), (659, .4), (784, 0), (1047, .2))]
def s_step(t, g=.2, f=1): add(sfx, t, noise(.05, .012, 4), g); add(sfx, t, sweep(260 * f, 130 * f, .05, .02), g)
def s_riser(t0, t1, g=.3): n = int((t1 - t0) * R); u = np.linspace(0, 1, n); x = np.sin(2 * np.pi * np.cumsum(220 * 4 ** u) / R) * .5 + rng.standard_normal(n) * .22; add(sfx, t0, x * u ** 2 * np.minimum(1, (1 - u) * 40), g)
def s_fall(t0, t1, g=.3): add(sfx, t0, sweep(1900, 480, t1 - t0, 9), g)
def s_paper(t, g=.4, pan=0.): add(sfx, t, noise(.09, .03, 2, 900), g, pan)
def quiet(a, b):
    """音楽を一瞬止める（オチの前のため）"""
    i, j = int(a * R), int(b * R); gate[i:j] = 0
def music(root, bars, mood, lead):
    """bars小節でちょうど1周。mood(t)->0(さびしい)..1(普通)..2(盛り上がり)。lead(t,周波数,強さ)=題材の音でメロディを鳴らす"""
    bar = END / bars; e = bar / 8; hz = lambda m: 440 * 2 ** ((m + root - 69) / 12); CH = [(0, 4, 7), (-3, 0, 4), (5, 9, 12), (7, 11, 14)]; MN = [(-3, 0, 4), (-7, -3, 0), (-3, 0, 4), (-5, -1, 2)]
    ML = [[7, None, 12, None, 9, 7, None, 4], [4, None, 9, None, 7, 4, None, 0], [9, None, 12, 14, None, 12, 9, None], [11, None, 14, None, 11, 14, 16, None]]
    for b in range(bars):
        for k in range(8):
            t = b * bar + k * e + (e * .12 if k % 2 else 0); m = mood(t); c = (MN if m == 0 else CH)[b % 4]
            if k in (0, 3, 6) or (m == 2 and k % 2 == 0): add(mus, t, tone(hz(c[0] - 24), .3, .14, ((1, 1), (2, .45), (3, .2))), .34, 0, True)
            if m and k % 4 == 0: add(mus, t, sweep(130, 46, .2, .08, curve=.4), .55, 0, True)
            if m and k % 4 == 2: add(mus, t, noise(.12, .035, 2), .14 if m == 1 else .22, .1, True)
            if m: add(mus, t, noise(.04, .008), .035 if k % 2 else .02, .4, True)
            if m == 2 and k % 2: add(mus, t, noise(.03, .006), .03, -.4, True)
            if k in (1, 3, 5, 7) and m or k in (0, 4) and not m:
                for j, q in enumerate(c): add(mus, t, tone(hz(q), .22 if m else .7, .09 if m else .3, MAR), .1, (j - 1) * .5, True)
            q = ML[b % 4][k]
            if m and q is not None: lead(t, hz(q + (12 if m == 2 else 0)), .6 if m == 1 else 1.)

G = globals(); src = open(f"{V}/direct.py").read(); exec(compile(src, f"{V}/direct.py", "exec"), G)
# 字幕：CAP[文番号] = [[行, 行], ...]。長さに比例して時間を割り振る（(割合, [行]) と書けば開始を指定できる）
CT = []
for i, ch in enumerate(CAP):
    L = [sum(len(l.replace("[", "").replace("]", "")) for l in (c[1] if isinstance(c, tuple) else c)) + 1 for c in ch]; a = 0; st = []
    for c, l in zip(ch, L): st.append(c[0] if isinstance(c, tuple) else a / sum(L)); a += l
    nxt = S[i + 1] if i < 6 else END - .4
    for j, c in enumerate(ch): CT.append((S[i] + DL[i] * st[j], S[i] + DL[i] * st[j + 1] if j + 1 < len(ch) else min(nxt - .02, S[i] + DL[i] + .35), c[1] if isinstance(c, tuple) else c))
def frame(n):
    t = n / FPS; k = shot(t); im = scene(t); G["draw"](im, t); c = CUT[k]
    if k and k < len(CUT) - 1 and t - c < .21:      # コマがななめに滑りこむ
        old = scene(c - .09, k - 1); u = ease(t, c - .02, .2); e = -300 + u * (X + 700); s = 170 * (1 if k % 2 else -1); m = Image.new("L", (X, Y)); ImageDraw.Draw(m).polygon([(-900, 0), (e + s, 0), (e - s, Y), (-900, Y)], fill=255)
        if k % 2 == 0: m = m.transpose(Image.FLIP_LEFT_RIGHT)
        old.paste(im, (0, 0), m); im = old; q = [(e + s, -20), (e - s, Y + 20)]
        if k % 2 == 0: q = [(X - x, y) for x, y in q]
        d = ImageDraw.Draw(im); d.line(q, fill=DK, width=52); d.line(q, fill=WH, width=30)
    for a, b, l in CT:
        if a <= t < b: caption(im, l, CAPY(k) if "CAPY" in G else 1490, .85 + .15 * pop(t, a, .1))
    for a in FLASH:
        if 0 <= t - a < .05: im = ImageChops.invert(im.convert("L")).convert("RGB")
    for a, g in SHAKE:
        if 0 <= t - a < .4: v = g * math.exp(-(t - a) * 9); rg = random.Random(n); im = ImageChops.offset(im, int(rg.uniform(-v, v)), int(rg.uniform(-v, v)))
    d = ImageDraw.Draw(im); d.rectangle((0, 0, X - 1, Y - 1), outline=WH, width=20); d.rectangle((18, 18, X - 19, Y - 19), outline=DK, width=8); return im
if "--still" in sys.argv:
    for v in sys.argv[-1].split(","): frame(round(float(v) * FPS)).save(f"{W}/still_{LANG}_{float(v):05.2f}.jpg", quality=88)
    sys.exit()
def smooth(x, d): n = int(d * R); c = np.cumsum(np.concatenate([[0], np.pad(x, (n // 2, n - n // 2), "edge")])); return (c[n:] - c[:-n])[:N] / n
G["sound"](); music(*SONG); voice = np.zeros((N, 2))
for i, s in enumerate(S):
    w = wave.open(f"{W}/{LANG}_{i}.wav"); x = np.frombuffer(w.readframes(w.getnframes()), np.int16) / 32768; r = w.getframerate()
    x = np.interp(np.arange(int(len(x) * R / r)) / R, np.arange(len(x)) / r, x); add(voice, s, x * .14 / np.sqrt(np.mean(x[np.abs(x) > .01] ** 2)))
act = np.clip(smooth(np.abs(voice[:, 0]), .15) * 25, 0, 1)
fx = np.tanh(sfx * .55) / .55 * .5 * (1 - .6 * act)[:, None]; bgm = mus * .37 * (1 - .62 * act)[:, None] * smooth(gate, .02)[:, None]; vo = voice * 1.2
on = act > .5; db = lambda x: 20 * np.log10(np.sqrt(np.mean(x[on] ** 2)) + 1e-9); print("声と曲の差 %.1f dB / 声と効果音の差 %.1f dB" % (db(vo) - db(bgm), db(vo) - db(fx)))      # 目安：曲 15以上、効果音 8以上
m = (vo + fx + bgm) * .8; pk = np.abs(m); m = np.where(pk > .8, np.sign(m) * (.8 + .19 * np.tanh((pk - .8) / .19)), m)      # 声をひずませず、飛び出た所だけ丸める
with wave.open(f"{W}/mix_{LANG}.wav", "wb") as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(R); w.writeframes((m * 32000).astype(np.int16).tobytes())
if "--audio" in sys.argv: sys.exit()
p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{X}x{Y}", "-r", str(FPS), "-i", "-", "-i", f"{W}/mix_{LANG}.wav", "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-maxrate", "9M", "-bufsize", "18M", "-pix_fmt", "yuv420p",
    "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-vf", "scale=out_color_matrix=bt709", "-af", "loudnorm=I=-14:TP=-2:LRA=11", "-ar", "48000", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-t", str(END), OUT], stdin=subprocess.PIPE)
for n in range(round(END * FPS)): p.stdin.write(frame(n).tobytes())
p.stdin.close(); sys.exit(p.wait())
