"""漫画の紙面を組み立てる：背景（集中線・網点）＋3Dのコマ＋描き文字＋字幕＋音。
使い方: python3 manga_overlay.py 動画フォルダ 作業フォルダ 出力.mp4   /  静止画: --still 秒,秒  /  音だけ: --audio
動画ごとの内容は direct.py（CAP, draw, sound）、コマ割りは pages.py。"""
import json, math, os, random, subprocess, sys, wave
import numpy as np
from multiprocessing import Pool
from PIL import Image, ImageDraw, ImageFont
V, W, OUT = sys.argv[1:4]; sys.path.insert(0, V)
import pages as _pg
from pages import make
BG1, BG2, BGP = getattr(_pg, 'THEME', ('#FFDF2B', '#FFB800', '#FFF7D6'))     # 背景の主役の色・網点の色・紙の色（pages.py の THEME で変える）
T = json.load(open(f"{W}/timeline.json")); S, D, END, LANG = T["start"], T["dur"], T["end"], T["lang"]
pages, K = make(T); FPS, X, Y = 24, 1080, 1920
WH, YE, RE, DK = "#FFFFFF", "#FFE03A", "#FF3355", "#14101A"
FT = {"cap": "MPLUSRounded1c-Black.ttf", "sfx": "Dela.ttf" if LANG == "ja" else "Bangers.ttf"}
_f = {}
def font(n, k="cap"): return _f.setdefault((n, k), ImageFont.truetype(f"{W}/{FT[k]}", n))
def pop(t, a, d=.18):
    x = (t - a) / d
    return 0 if x < 0 else 1 if x >= 1 else 1 + 2.7 * (x - 1) ** 3 + 1.7 * (x - 1) ** 2
def fidx(t): return min(int(t * T["fps"] + 1e-6), T["frames"] - 1)

# ---------- 背景 ----------
def rays(d, w, h, c, col, n, r0, seed, wd=.012, sq=1.25):
    q = random.Random(seed); R = math.hypot(w, h)
    for i in range(n):
        a = 2 * math.pi * (i + q.random()) / n; b = wd * (.4 + 1.3 * q.random()); r = r0 * (.85 + .5 * q.random())
        d.polygon([(c[0] + math.cos(a) * r, c[1] + math.sin(a) * r * sq), (c[0] + math.cos(a - b) * R, c[1] + math.sin(a - b) * R), (c[0] + math.cos(a + b) * R, c[1] + math.sin(a + b) * R)], fill=col)
def dots(d, w, h, col, f, cell=26):
    for j in range(int(h / cell * 2) + 2):
        r = f(j * cell / 2 / h) * cell * .62
        if r > .8:
            for i in range(int(w / cell) + 2): x = i * cell + (j % 2) * cell / 2; y = j * cell / 2; d.ellipse((x - r, y - r, x + r, y + r), fill=col)
def background(kind, w, h, t, a):
    s = 2; im = Image.new("RGB", (w, h), {"focusY": BG1, "gaan": "#3A3550", "black": "#14101A", "sun": BGP, "sunB": BGP}.get(kind, "#FFFFFF")); d = ImageDraw.Draw(im); seed = int(t * 12)
    if kind in ("focus", "focusY", "focusR"):
        if kind == "focusY": dots(d, w, h, BG2, lambda y: max(0, y - .45) * 1.3)
        else: dots(d, w, h, "#D5D2E0", lambda y: max(0, y - .3) * .9)
        c = (w / 2, h * .46); rays(d, w, h, c, DK, 110 if kind != "focusR" else 170, min(w, h) * (.66 if kind != "focusR" else .5), seed, .011 if kind != "focusR" else .014, 1.3 if h > w * 1.3 else 1)
    if kind == "tone": dots(d, w, h, "#BDB9CC", lambda y: .15 + .75 * y)
    if kind == "speed":
        q = random.Random(seed)
        for _ in range(70): y = q.random() * h; l = w * (.3 + q.random()); x = q.random() * w * 1.2 - l / 2; e = 1 + 5 * q.random(); d.polygon([(x, y), (x + l / 2, y - e), (x + l, y), (x + l / 2, y + e)], fill=DK if q.random() < .6 else "#A9A5B8")
    if kind == "gaan":
        q = random.Random(4)
        for i in range(60): x = (i + q.random()) * w / 60; l = h * (.25 + .5 * q.random()); d.polygon([(x - 5, 0), (x + 5, 0), (x, l)], fill="#0E0B16")
        dots(d, w, h, "#6D6788", lambda y: max(0, y - .35) * 1.1)
    if kind in ("sun", "sunB"):
        c = (w / 2, h * .42); R = math.hypot(w, h); o = t * .25
        for i in range(18): b = o + i * math.pi / 9; d.polygon([c, (c[0] + math.cos(b) * R, c[1] + math.sin(b) * R), (c[0] + math.cos(b + math.pi / 18) * R, c[1] + math.sin(b + math.pi / 18) * R)], fill=BG1)
        dots(d, w, h, BG2, lambda y: max(0, y - .62) * 1.5)
    if kind == "black": dots(d, w, h, "#3A3550", lambda y: max(0, abs(y - .5) - .22) * 1.3)
    return im
_bg = {}
def page(t):
    im = Image.new("RGB", (X, Y), WH); f = fidx(t)
    for i, p in enumerate(pages(f / T["fps"])):
        x0, y0, x1, y1 = map(round, p["box"]); w, h = x1 - x0, y1 - y0; a = p["at"]; full = p["poly"][0] == (0, 0) and w == X
        q = background(p["bg"], w, h, t, a); r = Image.open(f"{W}/f/{f:04d}_{i}.png")
        if r.size != (w, h): r = r.resize((w, h), Image.LANCZOS)
        q.paste(r, (0, 0), r); e = min(1, pop(t, a, .2)) if a > -1 else 1; dx = round((1 - e) * X * (-1 if i % 2 else 1)) if p["slam"] == "side" else 0; dy = round((1 - e) * 260) if p["slam"] == "pop" else 0
        if full: im.paste(q, (x0, y0)); continue
        m = Image.new("L", (X * 2, Y * 2), 0); pts = [((x + dx) * 2, (y + dy) * 2) for x, y in p["poly"]]; ImageDraw.Draw(m).polygon(pts, fill=255); m = m.resize((X, Y), Image.BILINEAR)
        L = Image.new("RGB", (X, Y), WH); L.paste(q, (x0 + dx, y0 + dy)); im.paste(L, (0, 0), m)
        b = ImageDraw.Draw(im); pts = [(x / 2, y / 2) for x, y in pts]; b.line(pts + pts[:2], fill=DK, width=9, joint="curve")
    return im

# ---------- 文字 ----------
def text(im, xy, line, size, k=1, col=WH, stroke=None, f="cap"):
    size = max(8, int(size * k)); fo = font(size, f); st = int(size * .17) if stroke is None else stroke; parts, cur, c = [], "", col
    for ch in line + "]":
        if ch in "[]":
            if cur: parts.append((cur, c))
            cur = ""; c = YE if ch == "[" else col
        else: cur += ch
    d = ImageDraw.Draw(im); x0 = xy[0] - sum(fo.getlength(p) for p, _ in parts) / 2
    for off in (7, 0, None):
        x = x0
        for p, c in parts:
            if off is None: d.text((x, xy[1]), p, font=fo, fill=c, anchor="lm")
            else: d.text((x, xy[1] + off), p, font=fo, fill=DK, stroke_width=st, stroke_fill=DK, anchor="lm")
            x += fo.getlength(p)
def sfx_text(im, xy, s, size, t, a, b, col=RE, rot=-8, shake=5, arc=0, edge=WH, grow=0):
    """描き文字：1字ずつ大きさと傾きを変え、白フチ＋黒フチで描く"""
    if not a <= t < b: return
    k = (1.9 - .9 * min(1, (t - a) / .1)) * (1 + grow * (t - a)); q = random.Random(s); j = random.Random(int(t * 12)); n = len(s); size = int(size * k)
    ws = []; fs = []
    for i, ch in enumerate(s): z = int(size * (1 + .16 * (q.random() - .5) + arc * i / max(1, n - 1))); fs.append(z); ws.append(font(z, "sfx").getlength(ch) * .96)
    x = -sum(ws) / 2; r = math.radians(rot)
    L = []
    for ch, z, w in zip(s, fs, ws):
        c = x + w / 2; x += w; L.append((ch, z, xy[0] + c * math.cos(r) + (j.random() - .5) * shake * 2, xy[1] + c * math.sin(r) + (j.random() - .5) * shake * 2 + size * .08 * (q.random() - .5), -rot + 9 * (q.random() - .5)))
    for lay in (0, 1, 2):
        for ch, z, cx, cy, g in L:
            if ch == " ": continue
            st = (int(z * .15), int(z * .075), 0)[lay]; B = int(z * 1.9); g_ = Image.new("L", (B, B), 0)
            ImageDraw.Draw(g_).text((B / 2, B / 2), ch, font=font(z, "sfx"), fill=255, stroke_width=st, anchor="mm"); g_ = g_.rotate(g, Image.BICUBIC)
            im.paste((DK, edge, col)[lay], (int(cx - B / 2), int(cy - B / 2)), g_)
def bubble(im, c, rx, ry, lines, size, k, tail=None, spiky=False):
    if k <= 0: return
    d = ImageDraw.Draw(im); rx, ry = rx * k, ry * k; n = 26
    P = [(c[0] + math.cos(2 * math.pi * i / (n * 2)) * rx * (1.18 if i % 2 and spiky else 1), c[1] + math.sin(2 * math.pi * i / (n * 2)) * ry * (1.22 if i % 2 and spiky else 1)) for i in range(n * 2)]
    a = math.atan2(tail[1] - c[1], tail[0] - c[0]) if tail else 0
    tl = [(c[0] + math.cos(a - .22) * rx * .9, c[1] + math.sin(a - .22) * ry * .9), tail, (c[0] + math.cos(a + .22) * rx * .9, c[1] + math.sin(a + .22) * ry * .9)] if tail else None
    d.line(P + P[:2], fill=DK, width=16, joint="curve")
    if tl: d.line(tl, fill=DK, width=16, joint="curve")
    d.polygon(P, fill=WH)
    if tl: d.polygon(tl, fill=WH)
    f = font(max(8, int(size * k)))
    for j, l in enumerate(lines): d.text((c[0], c[1] + (j - (len(lines) - 1) / 2) * size * 1.2 * k), l, font=f, fill=DK, anchor="mm")
def star(im, c, r, col=WH, k=1.):                                       # きらめき
    if r * k < 2: return
    P = [(c[0] + math.cos(math.pi * i / 4) * r * k * (1 if i % 2 == 0 else .2) * (.72 if i % 4 == 0 else 1), c[1] + math.sin(math.pi * i / 4) * r * k * (1 if i % 2 == 0 else .2)) for i in range(8)]
    d = ImageDraw.Draw(im); d.line(P + P[:2], fill=DK, width=12, joint="curve"); d.polygon(P, fill=col)
def heart(im, c, r, col=RE):
    P = [(c[0] + r * 16 * math.sin(a) ** 3 / 16, c[1] - r * (13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a)) / 16) for a in [2 * math.pi * i / 40 for i in range(40)]]
    d = ImageDraw.Draw(im); d.line(P + P[:2], fill=DK, width=12, joint="curve"); d.polygon(P, fill=col); d.ellipse((c[0] - r * .55, c[1] - r * .5, c[0] - r * .28, c[1] - r * .22), fill=WH)
def note(im, s, y=1726): text(im, (540, y), s, min(34, int(34 * 1000 / font(34).getlength(s))), 1, WH, 6)

# ---------- 音（すべて自作・ステレオ） ----------
R = 48000; N = int(END * R); rng = np.random.default_rng(1); BUS = {k: np.zeros((N, 2)) for k in ("sfx", "bgm", "voice")}
def add(bus, t, x, g=1., pan=0., wrap=False):
    i = int(t * R); p = (pan + 1) * math.pi / 4; st = np.stack([x * math.cos(p), x * math.sin(p)], 1) * g * 1.414 if x.ndim == 1 else x * g; b = BUS[bus]
    if i < 0: st = st[-i:]; i = 0
    if wrap: np.add.at(b, (i + np.arange(len(st))) % N, st); return
    st = st[:max(0, N - i)]; b[i:i + len(st)] += st
def env(n, dec, at=60): return np.exp(-np.arange(n) / R / dec) * np.minimum(1, np.arange(n) / at)
def tone(f, d, dec, h=((1, 1),)):
    n = int(d * R); t = np.arange(n) / R; return sum(a * np.sin(2 * np.pi * f * k * t) for k, a in h) * env(n, dec)
def noise(d, dec=9, k=1):
    x = rng.standard_normal(int(d * R)); x = np.convolve(x, np.ones(k) / k, "same") * math.sqrt(k) * .8 if k > 1 else np.diff(x, prepend=0) * .7; return x * env(len(x), dec)
def sweep(f0, f1, d): q = np.geomspace(f0, f1, int(d * R)); return np.sin(2 * np.pi * np.cumsum(q) / R)
BELL = ((1, 1), (2.76, .5), (5.4, .25))
def drum(f=95, d=.5, dec=.14, n=.5):                                      # 太鼓：音程が落ちる胴鳴り＋皮の当たる音
    m = int(d * R); t = np.arange(m) / R; x = np.sin(2 * np.pi * (f * t + f * .9 * .035 * (1 - np.exp(-t / .035)))) * env(m, dec, 20); y = noise(.05, .012, 4); x[:len(y)] += n * y; return np.tanh(1.6 * x)
def pluck(f, d=.5, br=.5, _c={}):                                       # 三味線ふう（カープラス・ストロング）
    k = (round(f, 2), d, br)
    if k not in _c:
        p = max(2, int(R / f)); b = rng.uniform(-1, 1, p); out = np.zeros(int(d * R)); m = 0
        while m < len(out): e = min(p, len(out) - m); out[m:m + e] = b[:e]; b = .5 * (b + np.roll(b, 1)) * .988; m += p
        out = np.diff(out, prepend=0) * br + out * (1 - br); out *= env(len(out), .18, 8); y = noise(.012, .004); out[:len(y)] += .3 * y; _c[k] = out
    return _c[k]
def whoosh(t, d=.4, g=.5, up=True, pan=(0, 0)):
    n = int(d * R); x = rng.standard_normal(n); lo = np.convolve(x, np.ones(40) / 40, "same") * 5; hi = np.convolve(x, np.ones(6) / 6, "same") * 1.6; k = np.linspace(0, 1, n) if up else np.linspace(1, 0, n)
    y = (lo * (1 - k) + hi * k) * np.sin(np.pi * np.linspace(0, 1, n) ** (1.8 if up else .6)) ** 2; p = (np.linspace(*pan, n) + 1) * np.pi / 4; add("sfx", t, np.stack([y * np.cos(p), y * np.sin(p)], 1) * 1.4, g * .5)
def slam(t, g=.8, f=88, pan=0): add("sfx", t, drum(f, .7, .2, .9), g, pan); add("sfx", t, noise(.22, .05, 3), g * .35, pan)      # コマが「ドン!」
def popp(t, f=420, g=.3, pan=0): x = sweep(f, f * 2.1, .1); add("sfx", t, x * np.sin(np.pi * np.linspace(0, 1, len(x))), g, pan)
def bell(t, f=1319, g=.2, pan=0, dec=.35): add("sfx", t, tone(f, 1.4, dec, BELL), g, pan)
def cash(t, g=1.):                                                      # レジ：カシャ → チーン
    add("sfx", t, noise(.05, .012), .3 * g, -.2); add("sfx", t + .07, noise(.07, .02, 2), .35 * g, .2)
    for f, a in ((2093, .3), (2637, .2), (3136, .16)): add("sfx", t + .13, tone(f, 1.8, .5, ((1, 1), (2.01, .3), (3.9, .15))), a * g, .1)
    for i in range(9): add("sfx", t + .22 + i * .055 + rng.random() * .03, tone(2600 + 1800 * rng.random(), .25, .05, ((1, 1), (1.6, .5))), .09 * g, rng.uniform(-.8, .8))
def run_steps(a, b, dt, g=.3, f=140, pan=(0, 0)):
    n = int((b - a) / dt)
    for i in range(n): u = i / max(1, n - 1); add("sfx", a + i * dt, drum(f * (1 + .12 * (i % 2)), .16, .035, 1.1), g, pan[0] + (pan[1] - pan[0]) * u + .15 * (-1) ** i)
def stampede(a, b, g=.3):
    t = a
    while t < b: add("sfx", t, drum(rng.uniform(60, 120), .22, .05, .9), g * rng.uniform(.5, 1) * min(1, .4 + (t - a) * 2), rng.uniform(-.9, .9)); t += rng.uniform(.018, .05)
def cheer(t, d=1.6, g=.25):
    n = int(d * R); e = np.minimum(1, np.arange(n) / R / .12) * np.exp(-np.arange(n) / R / (d * .45)); L = np.zeros((n, 2)); tt = np.arange(n) / R
    for _ in range(22):
        f = rng.uniform(260, 620); ph = 2 * np.pi * np.cumsum(f * (1 + .12 * np.exp(-tt / .3) + .012 * np.sin(2 * np.pi * rng.uniform(4, 7) * tt + rng.random() * 6))) / R
        v = sum(np.sin(ph * h) * math.exp(-((f * h - 850) / 500) ** 2) for h in range(1, 6)) + .3 * sum(np.sin(ph * h) * math.exp(-((f * h - 1300) / 400) ** 2) for h in range(1, 6)); p = rng.uniform(0, math.pi / 2); L += np.stack([v * math.cos(p), v * math.sin(p)], 1)
    L += np.convolve(rng.standard_normal(n), np.ones(8) / 8, "same")[:, None] * 1.2; add("sfx", t, L * e[:, None] / 9, g)
def riser(a, b, g=.2): d = b - a; x = sweep(180, 1500, d) + .6 * sweep(181.5, 1520, d) + .5 * noise(d, 99, 3); add("sfx", a, x * np.linspace(0, 1, len(x)) ** 2.2 if len(x) == int(d * R) else x, g)
def cut(bus, a, b, fade=.03):                                             # 無音を作る
    i, j, f = int(a * R), int(b * R), int(fade * R); BUS[bus][i:i + f] *= np.linspace(1, 0, f)[:, None]; BUS[bus][i + f:j] = 0
G = {k: v for k, v in globals().items() if not k.startswith("__")}
exec(compile(open(f"{V}/direct.py").read(), f"{V}/direct.py", "exec"), G)

def frame(n):
    t = n / FPS; im = page(t); G["draw"](im, t)
    for i, a, b, y, lines in G["CAP"]:
        s, e = S[i] + D[i] * a, S[i] + D[i] * b
        if s <= t < e:
            z = 84 if LANG == "ja" else 88
            for l in lines:                                              # はみ出す行は自動で小さく
                w = font(z).getlength(l.replace("[", "").replace("]", "")); z = min(z, int(z * 960 / w)) if w > 960 else z
            for j, l in enumerate(lines): text(im, (540, y + (j - (len(lines) - 1) / 2) * z * 1.24), l, z, .85 + .15 * pop(t, s, .12))
    fl = [a for a in G.get("FLASH", []) if 0 <= t - a < .05]                 # 衝撃の白とび
    return Image.blend(im, Image.new("RGB", (X, Y), WH), .7) if fl else im
def fbytes(n): return frame(n).tobytes()
def audio():
    G["sound"]()
    for i, s in enumerate(S):
        w = wave.open(f"{W}/t{i}.wav"); x = np.frombuffer(w.readframes(w.getnframes()), np.int16) / 32768; r = w.getframerate()
        x = np.interp(np.arange(int(len(x) * R / r)) / R, np.arange(len(x)) / r, x); add("voice", s, x * .13 / np.sqrt(np.mean(x[np.abs(x) > .01] ** 2)) / 1.0)
    k = np.ones(int(.12 * R)) / int(.12 * R); lv = np.clip(np.convolve(np.abs(BUS["voice"][:, 0]), k, "same") * 22, 0, 1)[:, None]
    m = BUS["voice"] * 1.2 + BUS["sfx"] * .62 * (1 - .45 * lv) + BUS["bgm"] * .5 * (1 - .55 * lv); m = np.tanh(m * 1.05)
    with wave.open(f"{W}/mix.wav", "wb") as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(R); w.writeframes((m * 32000).astype(np.int16).tobytes())
if __name__ == "__main__":
    if "--still" in sys.argv:
        with Pool(4) as p: [im.save(f"{W}/still_{i:02d}.jpg", quality=88) for i, im in enumerate(p.imap(frame, [round(float(v) * FPS) for v in sys.argv[-1].split(",")]))]
        sys.exit()
    audio()
    if "--audio" in sys.argv: sys.exit()
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{X}x{Y}", "-r", str(FPS), "-i", "-", "-i", f"{W}/mix.wav", "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
        "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-vf", "scale=out_color_matrix=bt709", "-af", "loudnorm=I=-14:TP=-2:LRA=11,aresample=48000,alimiter=limit=0.75:level=false", "-ar", "48000", "-c:a", "aac", "-aac_coder", "fast", "-b:a", "256k", "-movflags", "+faststart", "-t", str(END), OUT], stdin=subprocess.PIPE)
    with Pool(4) as q:
        for b in q.imap(fbytes, range(round(END * FPS)), 4): p.stdin.write(b)
    p.stdin.close(); sys.exit(p.wait())
