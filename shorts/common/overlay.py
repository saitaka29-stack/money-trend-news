"""3D画像に字幕を載せ、音を混ぜてMP4にする。動画ごとの内容は各フォルダの direct.py に書く。
使い方: python3 overlay.py 動画フォルダ 作業フォルダ 出力.mp4   /   確認用の静止画: 最後に --still 秒,秒,..."""
import json, math, subprocess, sys, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont
V, W, OUT = sys.argv[1:4]
sys.path.insert(0, V)
T = json.load(open(f"{W}/timeline.json")); S, D, END = T["start"], T["dur"], T["end"]
EV, ANC = json.load(open(f"{W}/events.json")), json.load(open(f"{W}/anchors.json"))
FPS, X, Y = 24, 1080, 1920
WH, YE, RE, GR, DK = "#FFFFFF", "#FFE03A", "#FF4D4D", "#1FBF5B", "#1A1420"
_f = {}
def font(n): return _f.setdefault(n, ImageFont.truetype(f"{W}/MPLUSRounded1c-Black.ttf", n))
def pop(t, a, d=.22):
    x = (t - a) / d
    return 0 if x < 0 else 1 if x >= 1 else 1 + 2.2 * (x - 1) ** 3 + 1.2 * (x - 1) ** 2
def fidx(t): return min(int(t * T["fps"] + 1e-6), T["frames"] - 1)
def anchor(k, t): return ANC[k][fidx(t)]
def text(im, xy, line, size, k=1, col=WH, stroke=None):
    size = max(8, int(size * k)); f = font(size); st = int(size * .16) if stroke is None else stroke
    parts, cur, c = [], "", col
    for ch in line + "]":
        if ch in "[]":
            if cur: parts.append((cur, c))
            cur = ""; c = YE if ch == "[" else col
        else: cur += ch
    d = ImageDraw.Draw(im); x0 = xy[0] - sum(f.getlength(p) for p, _ in parts) / 2
    for off in (7, 0, None):
        x = x0
        for p, c in parts:
            if off is None: d.text((x, xy[1]), p, font=f, fill=c, anchor="lm")
            else: d.text((x, xy[1] + off), p, font=f, fill=DK, stroke_width=st, stroke_fill=DK, anchor="lm")
            x += f.getlength(p)
def tag(im, xy, s, size, k, bg, fg=WH):
    size = max(8, int(size * k)); f = font(size); w = f.getlength(s) / 2 + size * .45; h = size * .78; x, y = xy
    x = max(w + 20, min(X - w - 20, x)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((x - w, y - h + 8, x + w, y + h + 8), h * .5, fill=DK)
    d.rounded_rectangle((x - w, y - h, x + w, y + h), h * .5, fill=bg, outline=WH, width=5); d.text((x, y), s, font=f, fill=fg, anchor="mm")

# ---------- 音（すべて自作） ----------
R = 48000; N = int(END * R); rng = np.random.default_rng(1); sfx = np.zeros(N)
def add(buf, t, x, g=1., wrap=False):
    i = int(t * R)
    if wrap: np.add.at(buf, (i + np.arange(len(x))) % N, x * g); return
    x = x[:max(0, N - i)]; buf[i:i + len(x)] += x * g
def env(n, dec): return np.exp(-np.arange(n) / R / dec) * np.minimum(1, np.arange(n) / 60)
def tone(f, d, dec, h=((1, 1),)):
    n = int(d * R); t = np.arange(n) / R; return sum(a * np.sin(2 * np.pi * f * k * t) for k, a in h) * env(n, dec)
def noise(d, dec, k=1):
    x = rng.standard_normal(int(d * R)); x = np.convolve(x, np.ones(k) / k, "same") if k > 1 else np.diff(x, prepend=0); return x * env(len(x), dec)
BELL, MAR = ((1, 1), (2.76, .5), (5.4, .25)), ((1, 1), (4, .25), (10, .06))
def s_whoosh(t, g=.5, d=.5):
    n = int(d * R); add(sfx, t, np.convolve(rng.standard_normal(n), np.ones(24) / 24, "same") * np.sin(np.pi * np.arange(n) / n) ** 2 * 2, g)
def s_pop(t, f=420, g=.28):
    n = int(.11 * R); q = np.geomspace(f, f * 2.1, n); add(sfx, t, np.sin(2 * np.pi * np.cumsum(q) / R) * np.sin(np.pi * np.arange(n) / n), g)
def s_ok(t, g=.16): add(sfx, t, tone(1319, .3, .07, BELL), g); add(sfx, t + .08, tone(1760, .4, .1, BELL), g)
def s_ng(t, g=.3): [add(sfx, t + k * .15, tone(175, .16, .1, ((1, 1), (2, .6), (3, .5), (5, .3))), g) for k in (0, 1)]
def s_thud(t, g=.6): add(sfx, t, tone(82, .5, .13, ((1, 1), (2, .4))) + .5 * noise(.5, .04, 6), g)
def s_tada(t, g=.14): [add(sfx, t + k * .07, tone(f, .9, .25, BELL), g) for k, f in enumerate((1047, 1319, 1568, 2093))]
def s_tick(t, g=.1): add(sfx, t, noise(.05, .008), g)

def music(chords, pat, root):
    b_ = np.zeros(N); bar = END / 16; e = bar / 8; mid = lambda m: 440 * 2 ** ((m + root - 69) / 12)   # 16小節で動画と同じ長さ
    for b in range(16):
        c = chords[b % 4]; t0 = b * bar
        for k, p in enumerate(pat):
            if p is not None: add(b_, t0 + k * e, tone(mid(c[p] + 12), .5, .11, MAR), .16, True)
            add(b_, t0 + k * e, noise(.05, .012), .025 if k % 2 else .012, True)
        for k in (0, 3, 6): add(b_, t0 + k * e, tone(mid(c[0] - 24), .4, .16, ((1, 1), (2, .5), (3, .2))), .3, True)
        for k in (2, 6): add(b_, t0 + k * e, noise(.1, .025, 3), .1, True)
    return b_

# ---------- 怖い回の音 ----------
def s_heart(t, g=.5):
    for u, k in ((0, 1), (.24, .7)): add(sfx, t + u, tone(58, .35, .08, ((1, 1), (2, .8), (3, .45), (4, .2))), g * k)
def s_creak(t, d=1., g=.12):
    n = int(d * R); x = np.arange(n) / n; f = 190 + 130 * np.sin(np.pi * x) + 25 * np.sin(2 * np.pi * 3 * x)
    ph = np.cumsum(f) / R; add(sfx, t, (2 * (ph % 1) - 1) * (.5 + .5 * np.sign(np.sin(2 * np.pi * 23 * x * d))) * np.sin(np.pi * x) ** .6, g)
def s_sting(t, g=.12):
    n = int(1.3 * R); q = np.arange(n) / R; x = sum(np.sin(2 * np.pi * f * q + 3 * np.sin(2 * np.pi * 6 * q)) for f in (311, 330, 466, 494, 698)); add(sfx, t, x * np.exp(-q / .4) * np.minimum(1, q * 80), g)
def s_ooh(t, f=520, d=1.1, g=.12):
    n = int(d * R); x = np.arange(n) / n; q = f * 2 ** (.45 * np.sin(np.pi * x)) * (1 + .018 * np.sin(2 * np.pi * 6 * x * d)); add(sfx, t, np.sin(2 * np.pi * np.cumsum(q) / R) * np.sin(np.pi * x), g)
def s_buzz(t, d=.5, g=.1):
    n = int(d * R); q = np.arange(n) / R; add(sfx, t, np.sign(np.sin(2 * np.pi * 100 * q)) * (rng.random(n // 1600 + 1) > .45).repeat(1600)[:n] * .6, g)
def s_coin(t, g=.12): add(sfx, t, tone(1976, .12, .05, BELL), g); add(sfx, t + .05, tone(2637, .4, .1, BELL), g)
def s_bite(t, g=.4): add(sfx, t, noise(.14, .03, 4), g); add(sfx, t, tone(120, .16, .05, ((1, 1), (2, .5))), g)

def music_dark(chords, pat, root, beats=1):
    """短調のオルゴール＋低い持続音＋心音"""
    b_ = np.zeros(N); bar = END / 16; e = bar / 8; mid = lambda m: 440 * 2 ** ((m + root - 69) / 12)
    for b in range(16):
        c = chords[b % 4]; t0 = b * bar; n = int(bar * 1.25 * R); q = np.arange(n) / R; ev = np.sin(np.pi * np.arange(n) / n)
        for m in (c[0] - 12, c[2] - 12): add(b_, t0, sum(np.sin(2 * np.pi * mid(m) * k * dt * q) / k for k in (1, 2, 3) for dt in (1, 1.006)) * ev, .045, True)
        for k, p in enumerate(pat):
            if p is not None:
                add(b_, t0 + k * e, tone(mid(c[p] + 24), .9, .28, ((1, 1), (3, .2), (6.3, .12))), .11, True)
                add(b_, t0 + k * e + .012, tone(mid(c[p] + 24) * 1.007, .9, .22), .05, True)
        for k in range(beats * 2):
            for u, g in ((0, .4), (.2, .26)): add(b_, t0 + k * bar / beats / 2 + u, tone(55, .3, .08, ((1, 1), (2, .8), (3, .4))), g, True)
    return b_

G = {k: v for k, v in globals().items() if not k.startswith("__")}
src = open(f"{V}/direct.py").read(); exec(compile(src, f"{V}/direct.py", "exec"), G)     # CAP, draw, sound, MUSIC

def frame(n):
    t = n / FPS; im = Image.open(f"{W}/f/{fidx(t):04d}.png").convert("RGB").resize((X, Y), Image.LANCZOS)
    G["draw"](im, t)
    for n_, (i, a, b, y, lines) in enumerate(G["CAP"]):
        s, e = S[i] + D[i] * a, S[i] + D[i] * b
        if n_ + 1 < len(G["CAP"]): q = G["CAP"][n_ + 1]; e = min(e, S[q[0]] + D[q[0]] * q[1])     # 次の字幕と重ねない
        if s <= t < e:
            for j, l in enumerate(lines): text(im, (540, y + (j - (len(lines) - 1) / 2) * 104), l, 84, .8 + .2 * pop(t, s, .15))
    return im

if "--still" in sys.argv:
    for v in sys.argv[-1].split(","): frame(round(float(v) * FPS)).save(f"{W}/still_{float(v):05.2f}.jpg", quality=88)
    sys.exit()
G["sound"](); voice = np.zeros(N); bgm = G[G.get("BGM", "music")](*G["MUSIC"])     # direct.py で BGM = "music_dark" とすると怖い曲
for i, s in enumerate(S):
    w = wave.open(f"{W}/t{i}.wav"); x = np.frombuffer(w.readframes(w.getnframes()), np.int16) / 32768
    x = np.interp(np.arange(int(len(x) * R / w.getframerate())) / R, np.arange(len(x)) / w.getframerate(), x)
    add(voice, s, x * .13 / np.sqrt(np.mean(x[np.abs(x) > .01] ** 2)))
k = np.ones(int(.15 * R)) / int(.15 * R); duck = 1 - .5 * np.clip(np.convolve(np.abs(voice), k, "same") * 25, 0, 1)
mixd = np.tanh((voice * 1.15 + sfx * .5 + bgm * .42 * duck) * 1.1)
with wave.open(f"{W}/mix.wav", "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(R); w.writeframes((mixd * 32000).astype(np.int16).tobytes())
p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{X}x{Y}", "-r", str(FPS), "-i", "-", "-i", f"{W}/mix.wav",
    "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
    "-vf", "unsharp=5:5:0.5,scale=out_color_matrix=bt709", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "48000", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-t", str(END), OUT], stdin=subprocess.PIPE)
for n in range(round(END * FPS)): p.stdin.write(frame(n).tobytes())
p.stdin.close(); sys.exit(p.wait())
