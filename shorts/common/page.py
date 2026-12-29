"""漫画ページの合成：コマごとの3D画像に、集中線・網点・コマ枠・描き文字・字幕を足し、音を混ぜてMP4にする。
使い方: python3 page.py 動画フォルダ 作業フォルダ 出力.mp4 [--en]   確認用: 最後に --still 秒,秒   音だけ: --sound
フォントは 作業フォルダ/../fonts と 作業フォルダ/MPLUSRounded1c-Black.ttf"""
import json, math, os, subprocess, sys, wave
from functools import lru_cache
import numpy as np
from PIL import Image, ImageDraw, ImageFont
V, W, OUT = sys.argv[1:4]; EN = "--en" in sys.argv; sys.path.insert(0, V)
from board import board
T = json.load(open(f"{W}/timeline.json")); S, D, END, FPS = T["start"], T["dur"], T["end"], T["fps"]
PAGES, C = board(T, "en" if EN else "ja"); ANC = json.load(open(f"{W}/anchors.json"))
X, Y = 1080, 1920; INK, PAPER, YE, RE, BL, PK, GR = "#17121C", "#FFFDF6", "#FFE03A", "#F0322E", "#2F7BFF", "#FF3D7F", "#1FBF5B"
tx = lambda ja, en: en if EN else ja
DELA, BANG, ROUND = f"{W}/../fonts/DelaGothicOne-Regular.ttf", f"{W}/../fonts/Bangers-Regular.ttf", f"{W}/MPLUSRounded1c-Black.ttf"
@lru_cache(None)
def font(p, n): return ImageFont.truetype(p, n)
cl = lambda x: max(0., min(1., x))
def pop(t, a, d=.18): x = (t - a) / d; return 0 if x < 0 else 1 if x >= 1 else 1 + 2.7 * (x - 1) ** 3 + 1.7 * (x - 1) ** 2
def stampk(t, a, d=.13): return 0 if t < a else 1 + 1.3 * (1 - cl((t - a) / d)) ** 2     # 大きい所から叩きつける
def anchor(k, t):
    q = ANC[k]; f = min(max(int(t * FPS + 1e-6), min(map(int, q))), max(map(int, q))); return q[str(f)]
def shake(t, a, amp=26, dec=7): x = t - a; return (amp * math.exp(-x * dec) * math.sin(x * 70), amp * math.exp(-x * dec) * math.cos(x * 57)) if 0 <= x < .6 else (0, 0)

# ---------- 背景 ----------
def focus(c, bg, seed, w=X, h=Y, n=110, r0=.36, col=INK):
    im = Image.new("RGB", (w, h), bg); d = ImageDraw.Draw(im); g = np.random.default_rng(seed); R = math.hypot(w, h)
    for i in range(n):
        a = 2 * math.pi * (i + g.uniform(-.4, .4)) / n; r = math.hypot(w, h) * r0 * g.uniform(.8, 1.35); b = g.uniform(.004, .016)
        d.polygon([(c[0] + r * math.cos(a), c[1] + r * math.sin(a)), (c[0] + R * math.cos(a - b), c[1] + R * math.sin(a - b)), (c[0] + R * math.cos(a + b), c[1] + R * math.sin(a + b))], fill=col)
    return im
def tone(c0, c1, w=X, h=Y, p=26, up=False):
    y, x = np.mgrid[0:h, 0:w]; g = y / h if not up else 1 - y / h
    v = .5 + .25 * (np.cos((x + y) * 2 * np.pi / p / 1.414) + np.cos((x - y) * 2 * np.pi / p / 1.414)); m = np.clip((g * 1.15 - .1 - v) * 9 + .5, 0, 1)[..., None]
    a, b = (np.array([int(c[i:i + 2], 16) for i in (1, 3, 5)]) for c in (c0, c1)); return Image.fromarray((a * (1 - m) + b * m).astype(np.uint8))
def rays(c, a, b, w=X, h=Y, n=18):
    im = Image.new("RGB", (w, h), a); d = ImageDraw.Draw(im)
    for i in range(n): u = 2 * math.pi * i / n; v = u + math.pi / n; d.polygon([c, (c[0] + 3000 * math.cos(u), c[1] + 3000 * math.sin(u)), (c[0] + 3000 * math.cos(v), c[1] + 3000 * math.sin(v))], fill=b)
    return im

def mono(im, k=1., ink=(38, 30, 34), pap=(250, 240, 214)):
    """白黒漫画（少し茶色い紙）にする。k=0で元の色"""
    if k <= 0: return im
    a = np.asarray(im, np.float32); g = (a @ np.array([.3, .59, .11], np.float32) / 255)[..., None]; b = np.array(ink, np.float32) * (1 - g) + np.array(pap, np.float32) * g
    return Image.fromarray((a * (1 - k) + b * k).astype(np.uint8))
_gr = []
def retro(im, t, shift=3):
    """昭和の印刷物風：色あせ、赤い版のズレ、紙のざらつき"""
    if not _gr:
        g = np.random.default_rng(7); n = g.standard_normal((Y, X)).astype(np.float32); n = (n + np.roll(n, 1, 0) + np.roll(n, 1, 1)) * .010
        yy, xx = np.mgrid[0:Y, 0:X].astype(np.float32); v = 1 - .10 * np.clip(((xx / X - .5) ** 2 + (yy / Y - .5) ** 2) * 2 - .35, 0, 1); _gr.append(((1 + n) * v)[..., None])
    a = np.asarray(im, np.float32).copy(); a[:, shift:, 0] = a[:, :-shift, 0]
    a = (a * np.array([.955, .925, .83], np.float32) + np.array([14, 10, 14], np.float32)) * np.roll(_gr[0], int(t * 8) % 3 * 211, 0)
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))

# ---------- 文字 ----------
@lru_cache(300)
def _let(s, size, col, fp, wob, out):
    f = font(fp, size); st = max(4, size // 11); pad = st * 4 + size // 4; ws = [f.getlength(c) * (1.1 if fp == BANG else .97) + (size * .06 if fp == BANG else 0) for c in s]
    im = Image.new("RGBA", (int(sum(ws)) + pad * 2, int(size * 1.5) + pad * 2)); g = np.random.default_rng(len(s) + size); at = [(g.uniform(-1, 1), g.uniform(.94, 1.12)) for _ in s]
    for k in (0, 1, 2):
        x = pad
        for c, w, (j, z) in zip(s, ws, at):
            ch = Image.new("RGBA", (int(w) + pad * 2, im.height)); d = ImageDraw.Draw(ch); p = (ch.width / 2, im.height / 2)
            if k == 0: d.text((p[0] + st * .8, p[1] + st), c, font=f, fill=out, stroke_width=st * 2, stroke_fill=out, anchor="mm")
            elif k == 1: d.text(p, c, font=f, fill=INK, stroke_width=st, stroke_fill=INK, anchor="mm")
            else: d.text(p, c, font=f, fill=col, anchor="mm")
            if wob: ch = ch.rotate(j * 7 * wob, Image.BICUBIC); ch = ch.resize((int(ch.width * (1 + (z - 1) * wob)), int(ch.height * (1 + (z - 1) * wob))), Image.BICUBIC)
            im.alpha_composite(ch, (max(0, int(x + w / 2 - ch.width / 2)), max(0, int((im.height - ch.height) / 2) + int(j * size * .05 * wob)))) if ch.height <= im.height else im.alpha_composite(ch.crop((0, (ch.height - im.height) // 2, ch.width, (ch.height - im.height) // 2 + im.height)), (max(0, int(x + w / 2 - ch.width / 2)), 0))
            x += w
    return im
def lett(im, xy, s, size, k=1, col=YE, rot=0, wob=1, out="#FFFFFF", fp=None, maxw=1010):
    """描き文字"""
    if k <= .02: return
    fp = fp or (BANG if EN and s.isascii() else DELA); size = int(size * (1.18 if fp == BANG else 1)); a = _let(s, size, col, fp, wob, out)
    k *= min(1, maxw / (a.width * .9)); a = a.resize((max(1, int(a.width * k)), max(1, int(a.height * k))), Image.LANCZOS)
    if rot: a = a.rotate(rot, Image.BICUBIC, expand=True)
    im.paste(a, (int(xy[0] - a.width / 2), int(xy[1] - a.height / 2)), a)
def star(im, c, rx, ry, k, fill, n=16, seed=0, ink=9):
    if k <= .02: return
    g = np.random.default_rng(seed); p = [(c[0] + rx * k * r * math.cos(a), c[1] + ry * k * r * math.sin(a)) for i in range(2 * n) for a, r in [(math.pi * i / n, (1.12 + g.uniform(0, .2)) if i % 2 else .82)]]
    d = ImageDraw.Draw(im); d.polygon(p, fill=fill); d.line(p + p[:2], fill=INK, width=ink, joint="curve")
def balloon(im, c, lines, size, k, tail=None, fp=None, fill="#FFFFFF"):
    """吹き出し"""
    if k <= .05: return
    fp = fp or (BANG if EN else DELA); f = font(fp, max(8, int(size * k))); w = max(f.getlength(l) for l in lines) / 2 + size * .75 * k; h = len(lines) * size * .62 * k + size * .55 * k; d = ImageDraw.Draw(im); c = (min(max(c[0], w + 34), X - w - 34), c[1])
    if tail: q = (tail[0] - c[0], tail[1] - c[1]); m = math.hypot(*q); n = (-q[1] / m * 26 * k, q[0] / m * 26 * k); tri = [(c[0] + n[0], c[1] + n[1]), (c[0] - n[0], c[1] - n[1]), tail]; d.polygon(tri, fill=fill, outline=INK, width=8)
    d.ellipse((c[0] - w, c[1] - h, c[0] + w, c[1] + h), fill=fill, outline=INK, width=8)
    if tail: d.polygon([(c[0] + n[0] * .72, c[1] + n[1] * .72), (c[0] - n[0] * .72, c[1] - n[1] * .72), (c[0] + q[0] * .86, c[1] + q[1] * .86)], fill=fill)
    for i, l in enumerate(lines): d.text((c[0], c[1] + (i - (len(lines) - 1) / 2) * size * 1.12 * k), l, font=f, fill=INK, anchor="mm")
def caption(im, y, lines, k):
    """ナレーション枠：白い箱に黒文字、[ ] の中は赤"""
    size = 78; f = font(ROUND, size)
    while max(f.getlength(l.replace("[", "").replace("]", "")) for l in lines) > 900: size -= 3; f = font(ROUND, size)
    w = max(f.getlength(l.replace("[", "").replace("]", "")) for l in lines) / 2 + 42; h = len(lines) * size * .63 + 26; d = ImageDraw.Draw(im); w *= .92 + .08 * k
    d.rectangle((540 - w + 12, y - h + 12, 540 + w + 12, y + h + 12), fill=INK); d.rectangle((540 - w, y - h, 540 + w, y + h), fill="#FFFFFF", outline=INK, width=8)
    for i, l in enumerate(lines):
        x = 540 - f.getlength(l.replace("[", "").replace("]", "")) / 2; c = INK
        for part in l.replace("[", "\0[").replace("]", "\0]").split("\0"):
            if part[:1] == "[": c = RE; part = part[1:]
            elif part[:1] == "]": c = INK; part = part[1:]
            d.text((x, y + (i - (len(lines) - 1) / 2) * size * 1.22), part, font=f, fill=c, anchor="lm", stroke_width=1, stroke_fill=c); x += f.getlength(part)
def note(im, xy, s, size=30): f = font(ROUND, size); ImageDraw.Draw(im).text(xy, s, font=f, fill="#FFFFFF", stroke_width=6, stroke_fill=INK, anchor="mm")

# ---------- 音（すべて自作・ステレオ） ----------
R = 48000; N = int(END * R); rng = np.random.default_rng(1); sfx = np.zeros((N, 2))
def add(t, x, g=1., pan=0.):
    i = int(max(0, t) * R); x = x[:max(0, N - i)]; sfx[i:i + len(x)] += np.outer(x * g, (min(1, 1 - pan), min(1, 1 + pan)))
def tm(d): return np.arange(int(d * R)) / R
def env(t, dec, att=.0015): return np.exp(-t / dec) * np.minimum(1, t / att)
def lp(x, k): return np.convolve(x, np.ones(k) / k, "same")
def nz(d): return rng.standard_normal(int(d * R))
def tone_(f, d, dec, h=((1, 1),)): t = tm(d); return sum(a * np.sin(2 * np.pi * f * k * t) * np.exp(-t * (k - 1) * 3) for k, a in h) * env(t, dec)
BELL = ((1, 1), (2.76, .5), (5.4, .25))
def s_boom(t, g=.9): x = tm(.7); add(t, np.sin(2 * np.pi * (45 * x + 9 * (1 - np.exp(-x * 22)))) * env(x, .17) + .5 * lp(nz(.7), 5) * env(x, .035), g)
def s_ban(t, g=.55, pan=0): x = tm(.3); add(t, np.sin(2 * np.pi * (85 * x + 5 * (1 - np.exp(-x * 40)))) * env(x, .06) + .8 * (nz(.3) - lp(nz(.3), 3)) * env(x, .02) + .5 * lp(nz(.3), 9) * env(x, .05), g, pan)
def s_gakin(t, g=.42):
    x = tm(1.1); add(t, sum(a * np.sin(2 * np.pi * f * x) * env(x, d) for f, a, d in ((1870, 1, .22), (2793, .8, .3), (4127, .6, .2), (5230, .5, .14), (6890, .35, .1), (930, .7, .06))) * .6 + .8 * nz(1.1) * env(x, .012), g)
def s_whoosh(t, g=.35, d=.3, pan=0): n = int(d * R); u = np.arange(n) / n; add(t, (lp(rng.standard_normal(n), 14) * (1 - u) + lp(rng.standard_normal(n), 5) * u) * np.sin(np.pi * u ** 1.6) ** 2 * 2, g, pan)
def s_pop(t, f=420, g=.35, pan=0): n = int(.1 * R); q = np.geomspace(f, f * 2.2, n); add(t, np.sin(2 * np.pi * np.cumsum(q) / R) * np.sin(np.pi * np.arange(n) / n), g, pan)
def s_bell(t, f=1319, g=.2, dec=.18, pan=0): add(t, tone_(f, dec * 5, dec, BELL), g, pan)
def s_kira(t, g=.12): [s_bell(t + i * .045, f, g, .22, (-.5, .5)[i % 2]) for i, f in enumerate((2093, 2637, 3136, 4186, 5274))]
def s_coin(t, g=.12, pan=0): s_bell(t, 2489 * rng.uniform(.95, 1.05), g, .05, pan); s_bell(t + .05, 3322 * rng.uniform(.95, 1.05), g, .13, pan)
def s_tada(t, g=.17): [add(t + a, tone_(f, d * 4, d, ((1, 1), (2, .6), (3, .45), (4, .2))), g) for a, d, fs in ((0, .06, (523, 659, 784)), (.13, .28, (698, 880, 1047))) for f in fs]
def s_wah(t, g=.22):
    for i, f in enumerate((392, 370, 349, 330)): d = .17 if i < 3 else .6; x = tm(d); add(t + i * .18, sum(np.sin(2 * np.pi * k * (f * x + (2.5 * np.sin(2 * np.pi * 6 * x) / 6 if i == 3 else 0))) / k for k in (1, 2, 3, 4)) * np.minimum(1, x / .01) * np.minimum(1, (d - x) / .04) * (.7 + .3 * np.sin(2 * np.pi * 5 * x)), g * .5)
def s_boing(t, g=.3): x = tm(.5); add(t, np.sin(2 * np.pi * np.cumsum(230 + 130 * np.sin(2 * np.pi * 13 * x) * np.exp(-x * 5) + 160 * x) / R) * env(x, .16), g)
def s_paper(t, g=.25, pan=0): x = tm(.12); add(t, (nz(.12) - lp(nz(.12), 2)) * env(x, .025, .006), g, pan)
def s_slurp(t, d=.55, g=.2): n = int(d * R); u = np.arange(n) / n; add(t, (lp(nz(d), 6)[:n]) * (.55 + .45 * np.sin(2 * np.pi * 31 * u * d)) * np.sin(np.pi * u) * 1.6 + .25 * np.sin(2 * np.pi * np.cumsum(np.geomspace(350, 1300, n)) / R) * np.sin(np.pi * u) * (.5 + .5 * np.sin(2 * np.pi * 31 * u * d)), g)
def s_roll(t, d, g=.16): k = 0; [add(t + i * .045, lp(nz(.09), 3) * env(tm(.09), .02), g * (.35 + .65 * i * .045 / d), (-.2, .2)[i % 2]) for i in range(int(d / .045))]
def s_ding(t, g=.2): s_bell(t, 988, g, .35); s_bell(t + .16, 784, g, .5)

def music(ch, root, cuts):
    """跳ねるベース＋マリンバ＋手拍子。cuts=[(始, 終)] で一瞬だけ無音にする"""
    b = np.zeros((N, 2)); n = 2 * round(END / 1.86 / 2); bar = END / n; e = bar / 8; mid = lambda m: 440 * 2 ** ((m + root - 69) / 12)
    def put(t, x, g, pan=0): idx = (int(t * R) + np.arange(len(x))) % N; np.add.at(b, idx, np.outer(x * g, (min(1, 1 - pan), min(1, 1 + pan))))
    MAR = ((1, 1), (4, .3), (10, .08)); BAS = ((1, 1), (2, .7), (3, .45), (4, .25), (5, .15))
    for i in range(n):
        c, t0 = ch[i % len(ch)], i * bar; sw = lambda k: (k + (.22 if k % 2 else 0)) * e
        for k, o in ((0, 0), (3, 0), (4, 12), (6, 7), (7, 10)): put(t0 + sw(k), tone_(mid(c[0] - 24 + o), .3, .09 if o else .14, BAS), .24)
        for k, p in enumerate((0, None, 2, 1, None, 2, 3, None) if i % 2 == 0 else (None, 3, 2, None, 1, None, 2, 0)):
            if p is not None: put(t0 + sw(k), tone_(mid(c[p] + 12), .4, .09, MAR), .17, (-.35, .35)[k % 2])
        for k in (0, 4, 5) if i % 2 else (0, 4): x = tm(.22); put(t0 + sw(k), np.sin(2 * np.pi * (48 * x + 3.5 * (1 - np.exp(-x * 35)))) * env(x, .07), .5)
        for k in (2, 6): x = tm(.14); put(t0 + k * e, (nz(.14) - lp(nz(.14), 4)) * env(x, .03), .13)
        for k in range(8): put(t0 + sw(k), (lambda q: q - lp(q, 2))(nz(.04)) * env(tm(.04), .008), .05 if k % 2 else .025, .3)
    t = np.arange(N) / R; m = np.ones(N)
    for a, z in cuts: m *= 1 - np.clip((t - a) / .015, 0, 1) * np.clip((z - t) / .015, 0, 1)
    return b * m[:, None]

G = {k: v for k, v in globals().items() if not k.startswith("__")}
exec(compile(open(f"{V}/direct.py").read(), f"{V}/direct.py", "exec"), G)      # BG, CAP, draw, sound, MUSIC, SHAKE

def frame(n):
    t = n / FPS; im = Image.new("RGB", (X, Y), PAPER); pg = next(p for p in reversed(PAGES) if t >= p["start"] - 1e-6); boil = int(t * 8) % 3
    for p in pg["panels"]:
        if t < p["at"] - 1e-6: continue
        x0, y0, x1, y1 = p["box"]; u = cl((t - p["at"]) / .17); o = (1 - u) ** 3; dx, dy = p["dir"][0] * o * 1080, p["dir"][1] * o * 1100
        fs = max(int(p["at"] * FPS), min(int(t * FPS + 1e-6), T["frames"] - 1)); path = f"{W}/f/{p['name']}_{fs:04d}.png"
        while "--still" in sys.argv and not os.path.exists(path) and fs > 0: fs -= 1; path = f"{W}/f/{p['name']}_{fs:04d}.png"
        if not os.path.exists(path): fs -= 1; path = f"{W}/f/{p['name']}_{fs:04d}.png"      # 3Dは12コマ/秒（1つおき）、2Dは24コマ/秒
        if not os.path.exists(path): raise SystemExit(f"コマがない: {path}")
        lay = G["BG"](p["name"], boil, t).resize((X, Y)).crop((0, y0, X, y1)).convert("RGB"); r = Image.open(path).convert("RGBA")
        if r.size != lay.size: r = r.resize(lay.size, Image.LANCZOS)
        lay.paste(r, (0, 0), r); lay = G["LAY"](lay, p["name"], t) if "LAY" in G else lay; m = Image.new("L", lay.size, 0); q = [(a, b - y0) for a, b in p["poly"]]; ImageDraw.Draw(m).polygon(q, fill=255); pos = (int(x0 + dx), int(y0 + dy))
        im.paste(lay, pos, m); d = ImageDraw.Draw(im); q = [(a + dx, b + dy) for a, b in p["poly"]]
        if p is not pg["panels"][0]: d.line(q[:2], fill=PAPER, width=52)      # コマの間の白い溝
        d.line(q + q[:2], fill=INK, width=12, joint="curve")
    G["draw"](im, t, boil)
    sx = sum(shake(t, a, g)[0] for a, g in G["SHAKE"]); sy = sum(shake(t, a, g)[1] for a, g in G["SHAKE"])
    if abs(sx) + abs(sy) > .5: b = Image.new("RGB", (X, Y), PAPER); b.paste(im, (int(sx), int(sy))); im = b
    for a, z, y, lines in G["CAP"]:
        if a <= t < z: caption(im, y, lines, pop(t, a, .14))
    return G["POST"](im, t) if "POST" in G else im
def mix():
    G["sound"](); voice = np.zeros(N)
    for i, s in enumerate(S):
        w = wave.open(f"{W}/t{i}.wav"); x = np.frombuffer(w.readframes(w.getnframes()), np.int16) / 32768
        x = np.interp(np.arange(int(len(x) * R / w.getframerate())) / R, np.arange(len(x)) / w.getframerate(), x); k = int(s * R); x = x[:N - k]; voice[k:k + len(x)] += x * .14 / np.sqrt(np.mean(x[np.abs(x) > .01] ** 2))
    dk = 1 - .55 * np.clip(lp(np.abs(voice), int(.12 * R)) * 25, 0, 1); m = voice[:, None] * G.get("VOICEG", 1.35) + sfx * G.get("SFXG", .62) * (.2 + .8 * dk[:, None]) + (G["BGM"]() if "BGM" in G else music(*G["MUSIC"])) * .55 * dk[:, None]
    with wave.open(f"{W}/mix.wav", "wb") as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(R); w.writeframes((np.tanh(m * 1.05) * 32000).astype("<i2").tobytes())
if __name__ == "__main__":
    if "--still" in sys.argv:
        for v in sys.argv[-1].split(","): frame(round(float(v) * FPS)).save(f"{W}/still_{float(v):05.2f}.jpg", quality=88)
        sys.exit()
    mix()
    if "--sound" in sys.argv: sys.exit()
    from multiprocessing import Pool
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{X}x{Y}", "-r", str(FPS), "-i", "-", "-i", f"{W}/mix.wav", "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p",
        "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-vf", "scale=out_color_matrix=bt709", "-af", "loudnorm=I=-14:TP=-2:LRA=11,aresample=192000,alimiter=limit=0.8:level=false:attack=2:release=40", "-ar", "48000", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-t", str(END), OUT], stdin=subprocess.PIPE)
    with Pool(4) as pool:
        for im in pool.imap(frame, range(round(END * FPS)), 4): p.stdin.write(im.tobytes())
    p.stdin.close(); sys.exit(p.wait())
