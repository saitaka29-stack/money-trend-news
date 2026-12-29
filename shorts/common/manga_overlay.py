"""漫画の絵に、コマ割り・集中線・描き文字・字幕・音を重ねてMP4にする（日英対応）。内容は各フォルダの direct.py に書く。
使い方: python3 manga_overlay.py 動画フォルダ 作業フォルダ ja|en 出力.mp4   /   静止画: 最後に --still 秒,秒,...   /   音だけ: --audio
フォントは W/../fonts/ に MPLUSRounded1c-Black, ReggaeOne-Regular, Bangers-Regular を置く。"""
import json, math, os, subprocess, sys, wave
from functools import lru_cache
from multiprocessing import Pool
import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageEnhance, ImageFont
V, W, LANG, OUT = sys.argv[1:5]
T = json.load(open(f"{W}/timeline.json")); S, END = T["start"], T["end"]; D = json.load(open(f"{W}/{LANG}/dur.json")); DM = T["dur"]
EV, ANC = json.load(open(f"{W}/events.json")), json.load(open(f"{W}/anchors.json"))
FPS, X, Y = 24, 1080, 1920
WH, YE, RE, DK, BL = "#FFFFFF", "#FFE03A", "#F5203A", "#14101A", "#2F6BFF"
L = lambda ja, en: ja if LANG == "ja" else en
FN = dict(cap="MPLUSRounded1c-Black.ttf", sfx=L("ReggaeOne-Regular.ttf", "Bangers-Regular.ttf"))
@lru_cache(None)
def font(n, k="cap"): return ImageFont.truetype(f"{W}/../fonts/{FN[k]}", max(8, int(n)))
cl = lambda x: max(0., min(1., x))
def pop(t, a, d=.18):
    x = (t - a) / d; return 0 if x < 0 else 1 if x >= 1 else 1 + 2.7 * (x - 1) ** 3 + 1.7 * (x - 1) ** 2
def fidx(t): return max(0, min(int(t * T["fps"] + 1e-6), T["frames"] - 1))
def anchor(k, t): return ANC[k][fidx(t)]
def page(t):
    n = fidx(t)
    if "--still" in sys.argv:      # 下見では、描き終えた一番近いコマで代用する
        while n and not os.path.exists(f"{W}/m/{n:04d}.png"): n -= 1
    return Image.open(f"{W}/m/{n:04d}.png").convert("RGB")

# ---------- 絵 ----------
def split(s, a, b):
    out, cur, c = [], "", a
    for ch in s + "]":
        if ch in "[]":
            if cur: out.append((cur, c))
            cur, c = "", b if ch == "[" else a
        else: cur += ch
    return out
def big(im, xy, s, size, k=1, col=WH, hi=YE, face="cap", rot=0, w=1000):
    """黒ぶち＋白ぶちの大きな文字。[ ]の中は強調色"""
    if k <= 0: return
    ps = split(s, col, hi); f = font(size, face); tw = sum(f.getlength(p) for p, _ in ps)
    if tw > w: size *= w / tw; f = font(size, face); tw = sum(f.getlength(p) for p, _ in ps)
    st = int(size * .11); m = int(size * .5); L_ = Image.new("RGBA", (int(tw + 2 * m), int(size * 2)), (0, 0, 0, 0)); d = ImageDraw.Draw(L_)
    for extra, fill in ((st * 2, WH if col != WH else DK), (st, DK), (0, None)):
        x = m
        for p, c in ps: d.text((x, size), p, font=f, fill=fill or c, stroke_width=extra, stroke_fill=fill, anchor="lm"); x += f.getlength(p)
    stamp(im, L_, xy, k, rot)
def stamp(im, L_, xy, k=1, rot=0):
    if k != 1: L_ = L_.resize((max(1, int(L_.width * k)), max(1, int(L_.height * k))), Image.BICUBIC)
    if rot: L_ = L_.rotate(rot, expand=True, resample=Image.BICUBIC)
    b = L_.getbbox()
    if b: L_ = L_.crop(b); h = L_.width / 2 + 34; xy = (max(h, min(X - h, xy[0])) if h < X / 2 else X / 2, xy[1])     # 画面からはみ出さない
    im.paste(L_, (int(xy[0] - L_.width / 2), int(xy[1] - L_.height / 2)), L_)
def onoma(im, xy, s, size, t, a, d=.7, rot=8, col=YE):
    """描き文字：大きく出て、少し震えて消える"""
    if a <= t < a + d: big(im, (xy[0] + 5 * math.sin(t * 70), xy[1] + 4 * math.cos(t * 83)), s, size, 1 + .9 * (1 - cl((t - a) / .1)), col, col, "sfx", rot)
def box_text(im, xy, lines, size=70, k=1, bg=WH, fg=DK, hi=RE, w=930, bw=7):
    """漫画のナレーション枠"""
    if k <= 0: return
    f = font(size); mx = max(f.getlength(l.replace("[", "").replace("]", "")) for l in lines)
    if mx > w: size *= w / mx; f = font(size); mx = w
    size *= k; f = font(size); mx *= k; h = size * 1.26; H = h * len(lines) + size * .55; ww = mx / 2 + size * .5; x, y = xy; d = ImageDraw.Draw(im)
    x = max(ww + 36, min(X - 36 - ww, x)); d.rectangle((x - ww + 10, y - H / 2 + 12, x + ww + 10, y + H / 2 + 12), fill=DK); d.rectangle((x - ww, y - H / 2, x + ww, y + H / 2), fill=bg, outline=DK, width=bw)
    for j, l in enumerate(lines):
        ps = split(l, fg, hi); q = x - sum(f.getlength(p) for p, _ in ps) / 2; yy = y + (j - (len(lines) - 1) / 2) * h
        for p, c in ps: d.text((q, yy), p, font=f, fill=c, anchor="lm"); q += f.getlength(p)
def bubble(im, xy, lines, tip, size=58, k=1, spiky=False):
    """ふきだし。tip=しっぽの先"""
    if k <= 0: return
    f = font(size * k); w = max(f.getlength(l) for l in lines) / 2 + size * 1.0 * k; h = size * k * (.72 * len(lines) + .75); x, y = xy; d = ImageDraw.Draw(im); n = 44 if spiky else 72
    pts = [(x + w * r * math.cos(2 * math.pi * i / n), y + h * r * math.sin(2 * math.pi * i / n)) for i in range(n) for r in ((1.3 if i % 2 else 1.0) if spiky else 1.08,)]
    a = math.atan2(tip[1] - y, tip[0] - x); base = [(x + w * .8 * math.cos(a + q), y + h * .8 * math.sin(a + q)) for q in (-.22, .22)]; tip = (x + (tip[0] - x) * k, y + (tip[1] - y) * k)
    d.line(pts + pts[:2], fill=DK, width=16, joint="curve"); d.line([base[0], tip, base[1]], fill=DK, width=16, joint="curve"); d.polygon(pts, fill=WH); d.polygon([base[0], tip, base[1]], fill=WH)
    for j, l in enumerate(lines): d.text((x, y + (j - (len(lines) - 1) / 2) * size * 1.25 * k), l, font=f, fill=DK, anchor="mm")
def mono(im, keep=True):
    """白黒の漫画に。赤だけ残す"""
    a = np.asarray(im).astype(np.float32); g = a @ np.array([.35, .5, .15], np.float32); g = np.clip((g - 40) * 1.35, 0, 255)[..., None].repeat(3, 2)
    if keep: r = np.clip((a[..., 0] - np.maximum(a[..., 1], a[..., 2] ) - 95) / 40, 0, 1)[..., None]; g = g * (1 - r) + np.array([245, 32, 58], np.float32) * r
    return Image.fromarray(g.astype(np.uint8))
def rays(im, c, t, r=560, n=90, col=DK, seed=0):
    """集中線"""
    rg = np.random.default_rng(int(t * 12) + seed); M = Image.new("L", (X // 1, Y // 1), 0); d = ImageDraw.Draw(M)
    for i in range(n):
        a = 2 * math.pi * (i + rg.random()) / n; q = r * rg.uniform(.62, 1.1); w = rg.uniform(.004, .017); e = 1.6 if abs(math.sin(a)) > .3 else 1
        d.polygon([(c[0] + q * math.cos(a), c[1] + q * e * math.sin(a))] + [(c[0] + 2600 * math.cos(a + s), c[1] + 2600 * math.sin(a + s)) for s in (-w, w)], fill=255)
    im.paste(Image.new("RGB", im.size, col), (0, 0), M)
def zoom(im, k, c=(540, 960), dx=0, dy=0):
    k = max(1, k)
    if k == 1 and not dx and not dy: return im
    w, h = X / k, Y / k; x = max(0, min(X - w, c[0] - w / 2 + dx)); y = max(0, min(Y - h, c[1] - h / 2 + dy)); return im.resize((X, Y), Image.BICUBIC, (x, y, x + w, y + h))
def quake(im, t, a, d=.45, amp=34):
    """衝撃のゆれ"""
    if not a <= t < a + d: return im
    e = 1 - (t - a) / d; return zoom(im, 1.06 + .1 * e, dx=amp * e * math.sin(t * 91), dy=amp * e * math.cos(t * 77))
def flash(im, t, a, d=.12, col=WH):
    return Image.blend(im, Image.new("RGB", im.size, col), .9 * (1 - (t - a) / d)) if a <= t < a + d else im
def inset(im, src, c, z, poly, k=1):
    """別のコマを斜めの枠で差しこむ。src=その時刻の絵、c=見る場所、z=拡大、poly=枠の角"""
    if k <= 0: return
    cx, cy = sum(p[0] for p in poly) / len(poly), sum(p[1] for p in poly) / len(poly); poly = [(cx + (x - cx) * k, cy + (y - cy) * k) for x, y in poly]
    x0, y0, x1, y1 = (int(f(p[i] for p in poly)) for f, i in ((min, 0), (min, 1), (max, 0), (max, 1))); w, h = x1 - x0, y1 - y0
    if w < 4 or h < 4: return
    p = page(src).resize((w, h), Image.BICUBIC, (max(0, c[0] - w / z / 2), max(0, c[1] - h / z / 2), min(X, c[0] + w / z / 2), min(Y, c[1] + h / z / 2)))
    M = Image.new("L", (w, h), 0); ImageDraw.Draw(M).polygon([(a - x0, b - y0) for a, b in poly], fill=255); d = ImageDraw.Draw(im); q = poly + poly[:2]
    d.line(q, fill=WH, width=34, joint="curve"); im.paste(p, (x0, y0), M); d.line(q, fill=DK, width=11, joint="curve")
def wipe(im, t, c, d=.115):
    """ページをめくるような斜めの切りかえ"""
    x = (t - c) / d
    if not -1 < x < 1: return
    a = -900 + (x + 1) * .5 * (X + 1800) ; dr = ImageDraw.Draw(im); w = 1250 * (1 - abs(x)) + 60
    for ex, col in ((26, DK), (0, WH)): dr.polygon([(a - w - ex + 260, -10), (a + w + ex + 260, -10), (a + w + ex - 260, Y + 10), (a - w - ex - 260, Y + 10)], fill=col)

# ---------- 音（すべて自作。左右の広がりつき） ----------
R = 48000; N = int(END * R); rng = np.random.default_rng(1); sfx = np.zeros((N, 2)); hall = np.zeros((N, 2)); HUSH = []
def add(buf, t, x, g=1., pan=0., wrap=False):
    if t < 0: t += END
    i = int(t * R); st = x[:, None] * np.array([math.cos((pan + 1) * math.pi / 4), math.sin((pan + 1) * math.pi / 4)]) * 1.414 * g
    if wrap: np.add.at(buf, (i + np.arange(len(x))) % N, st); return
    st = st[:max(0, N - i)]; buf[i:i + len(st)] += st
def env(n, dec): return np.exp(-np.arange(n) / R / dec) * np.minimum(1, np.arange(n) / 60)
def tone(f, d, dec, h=((1, 1),)):
    n = int(d * R); t = np.arange(n) / R; return sum(a * np.sin(2 * np.pi * f * k * t) for k, a in h) * env(n, dec)
def noise(d, dec, k=1):
    x = rng.standard_normal(int(d * R)); x = np.convolve(x, np.ones(k) / k, "same") if k > 1 else np.diff(x, prepend=0); return x * env(len(x), dec)
def glide(f0, f1, d): return np.sin(2 * np.pi * np.cumsum(np.geomspace(f0, f1, int(d * R))) / R)
BELL, MAR = ((1, 1), (2.76, .5), (5.4, .25)), ((1, 1), (4, .25), (10, .06))
def s_heart(t, g=1.):
    for dt, k in ((0, 1), (.19, .7)): n = int(.32 * R); x = np.sin(2 * np.pi * np.cumsum(np.geomspace(105, 44, n)) / R) * env(n, .09); add(sfx, t + dt, np.tanh(x * 2.6) + .12 * noise(.32, .012, 10), .95 * g * k)
def s_don(t, g=1.):
    n = int(1.1 * R); x = np.tanh(3 * glide(150, 34, 1.1) * env(n, .28)) + .9 * noise(1.1, .05, 5) + .35 * noise(1.1, .02); add(sfx, t, x, .85 * g); add(hall, t, x, .5 * g)
def s_rise(t, d=.8, g=.3):
    n = int(d * R); e = np.linspace(0, 1, n) ** 2.4; add(sfx, t, (np.diff(rng.standard_normal(n), prepend=0) * .7 + .5 * glide(220, 1500, d)) * e, g)
def s_scratch(t, g=.4):
    n = int(.34 * R); p = np.sin(np.linspace(0, 3.2 * np.pi, n)); add(sfx, t, np.sin(2 * np.pi * np.cumsum(500 + 900 * np.abs(p)) / R) * np.abs(p) * .5 + np.convolve(rng.standard_normal(n), np.ones(6) / 6, "same") * np.abs(p), g)
def s_page(t, g=.3):
    n = int(.24 * R); add(sfx, t - .12, np.convolve(rng.standard_normal(n), np.ones(5) / 5, "same") * np.sin(np.pi * np.arange(n) / n) ** 2, g)
def s_whoosh(t, g=.5, d=.5, pan=0):
    n = int(d * R); add(sfx, t, np.convolve(rng.standard_normal(n), np.ones(24) / 24, "same") * np.sin(np.pi * np.arange(n) / n) ** 2 * 2, g, pan)
def s_pop(t, f=420, g=.28, pan=0): n = int(.11 * R); add(sfx, t, glide(f, f * 2.1, .11) * np.sin(np.pi * np.arange(n) / n), g, pan)
def s_coin(t, g=.2, pan=0, k=1): add(sfx, t, tone(1975 * k, .12, .05, BELL), g, pan); add(sfx, t + .07, tone(2637 * k, .55, .14, BELL), g, pan); add(hall, t + .07, tone(2637 * k, .5, .12, BELL), g * .5, pan)
def s_puff(t, g=.5, pan=0): add(sfx, t, noise(.4, .09, 14), g * 1.6, pan); add(sfx, t, glide(700, 180, .16) * env(int(.16 * R), .06), g * .4, pan)
def s_ng(t, g=.3): [add(sfx, t + k * .15, tone(175, .16, .1, ((1, 1), (2, .6), (3, .5), (5, .3))), g) for k in (0, 1)]
def s_tada(t, g=.14): [(add(sfx, t + k * .07, tone(f, .9, .25, BELL), g, k * .3 - .45), add(hall, t + k * .07, tone(f, .9, .25, BELL), g * .6)) for k, f in enumerate((1047, 1319, 1568, 2093))]
def s_tick(t, g=.1, pan=0): add(sfx, t, noise(.05, .008), g, pan)
def s_gaan(t, g=.3): x = sum(tone(f, 1.5, .5, ((1, 1), (2, .5), (3, .35), (4, .2))) for f in (73.4, 77.8, 110, 155.6)); add(sfx, t, x, g * .6); add(hall, t, x, g * .5)
def s_roar(t, d, g=.4):
    n = int(d * R); x = np.convolve(rng.standard_normal(n), np.ones(60) / 60, "same") * 6; e = np.sin(np.pi * np.linspace(0, 1, n) ** .7) ** 1.5
    for p, ph in ((-.8, 1), (.8, 0)): add(sfx, t, x * e * np.linspace(ph, 1 - ph, n), g * .5, p)
def s_wind(t, d, g=.12): n = int(d * R); add(sfx, t, np.convolve(rng.standard_normal(n), np.ones(90) / 90, "same") * 7 * np.sin(np.pi * np.arange(n) / n) * (1 + .5 * np.sin(np.arange(n) / R * 5)), g)
def hush(a, b, v=0.): HUSH.append((a, b, v))     # この間BGMを消す

def music(chords, pat, root, a, b, bars):
    """aからbまで。bars小節"""
    m_ = np.zeros((N, 2)); bar = (b - a) / bars; e = bar / 8; mid = lambda m: 440 * 2 ** ((m + root - 69) / 12)
    for q in range(bars):
        c = chords[q % len(chords)]; t0 = a + q * bar
        for k, p in enumerate(pat):
            if p is not None: add(m_, t0 + k * e, tone(mid(c[p] + 12), .45, .1, MAR), .15, .45 if k % 2 else -.45)
            add(m_, t0 + k * e, noise(.05, .012), .03 if k % 2 else .014, .3)
        for k in (0, 3, 6): add(m_, t0 + k * e, np.tanh(1.6 * tone(mid(c[0] - 24), .4, .16, ((1, 1), (2, .5), (3, .25)))), .3)
        for k in (0, 4): add(m_, t0 + k * e, glide(130, 48, .2) * env(int(.2 * R), .07), .42)
        for k in (2, 6): add(m_, t0 + k * e, noise(.14, .03, 3), .16)
    return m_

exec(compile(open(f"{V}/direct.py").read(), f"{V}/direct.py", "exec"), globals())     # CUTS, CAP, base, draw, sound, BGM

def frame(n):
    t = n / FPS; im = base(page(t), t); draw(im, t)
    for i, a, b, y, lines in CAP:
        s, e = S[i] + D[i] * a, S[i] + D[i] * b if b < 1 else (S[i + 1] - .06 if i < 6 else S[i] + D[i] * b)
        if s <= t < e: box_text(im, (540, y), lines, 74, .82 + .18 * pop(t, s, .12))
    for c in CUTS: wipe(im, t, c)
    d = ImageDraw.Draw(im); d.rectangle((0, 0, X - 1, Y - 1), outline=WH, width=22); d.rectangle((20, 20, X - 21, Y - 21), outline=DK, width=8); return im
def job(n): return frame(n).tobytes()

if __name__ == "__main__":
    if "--still" in sys.argv:
        for v in sys.argv[-1].split(","): frame(round(float(v) * FPS)).save(f"{W}/still_{LANG}_{float(v):05.2f}.jpg", quality=88)
        sys.exit()
    for c in CUTS: s_page(c)
    sound(); voice = np.zeros(N); bgm = music(*BGM)
    for i, s in enumerate(S):
        with wave.open(f"{W}/{LANG}/t{i}.wav") as w: x = np.frombuffer(w.readframes(w.getnframes()), np.int16) / 32768; r = w.getframerate()
        x = np.interp(np.arange(int(len(x) * R / r)) / R, np.arange(len(x)) / r, x); a = int(s * R); x = x[:N - a]; voice[a:a + len(x)] += x * .13 / np.sqrt(np.mean(x[np.abs(x) > .01] ** 2))
    n = int(1.1 * R); ir = rng.standard_normal((n, 2)) * np.exp(-np.arange(n) / R / .28)[:, None] * .02; M_ = 2 ** math.ceil(math.log2(N + n))
    wet = np.fft.irfft(np.fft.rfft(hall, M_, 0) * np.fft.rfft(ir, M_, 0), M_, 0)[:N]
    gate = np.ones(N); tt = np.arange(N) / R
    for a, b, v in HUSH: gate[(tt >= a) & (tt < b)] = v
    k = np.ones(int(.02 * R)) / int(.02 * R); gate = np.convolve(gate, k, "same"); k = np.ones(int(.15 * R)) / int(.15 * R); duck = 1 - .5 * np.clip(np.convolve(np.abs(voice), k, "same") * 25, 0, 1)
    mixd = np.tanh((voice[:, None] * 1.15 * globals().get("VOICE", 1.0) + sfx * .46 * (1 - .35 * (1 - duck))[:, None] + wet * .5 + bgm * (.4 * duck * gate)[:, None]) * 1.1)
    mp = f"{W}/{LANG}/mix.wav"
    with wave.open(mp, "wb") as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(R); w.writeframes((mixd * 32000).astype(np.int16).tobytes())
    if "--audio" in sys.argv: sys.exit()
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{X}x{Y}", "-r", str(FPS), "-i", "-", "-i", mp,
        "-c:v", "libx264", "-preset", "fast", "-crf", "18", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-vf", "scale=out_color_matrix=bt709",
        "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "48000", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-t", str(END), OUT], stdin=subprocess.PIPE)
    with Pool(int(os.environ.get("JOBS", 4))) as q:
        for b in q.imap(job, range(round(END * FPS)), 2): p.stdin.write(b)
    p.stdin.close(); sys.exit(p.wait())
