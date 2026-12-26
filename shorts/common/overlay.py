"""3D画像に字幕を載せ、音を混ぜてMP4にする。動画ごとの内容は各フォルダの direct.py に書く。
使い方: python3 overlay.py 動画フォルダ 作業フォルダ 出力.mp4   /   確認用の静止画: 最後に --still 秒,秒,..."""
import json, math, subprocess, sys, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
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
def env(n, dec): return np.exp(-np.arange(n) / R / dec) * np.minimum(1, np.arange(n) / 60) * np.minimum(1, (n - np.arange(n)) / 720)     # 終わりのプツッを防ぐ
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

# ---------- しっとり系（direct.py に EMO = True と書くと使われる） ----------
def bloom(im, g=.75):
    """明るい所をにじませ、四隅を少し暗くする"""
    a = np.asarray(im, np.float32) / 255; s = np.asarray(im.resize((270, 480), Image.BOX), np.float32) / 255
    hi = np.clip(s.max(2, keepdims=True) - .72, 0, 1) / .28 * s; acc = 0
    for r, k in ((4, .5), (12, .35), (30, .3)): acc = acc + k * np.asarray(Image.fromarray((np.clip(hi, 0, 1) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r)), np.float32) / 255
    b = np.asarray(Image.fromarray((np.clip(acc, 0, 1) * 255).astype(np.uint8)).resize((X, Y), Image.BICUBIC), np.float32) / 255
    if "vig" not in _f: yy, xx = np.mgrid[0:Y, 0:X]; _f["vig"] = (1 - .22 * np.clip(((xx / X - .5) ** 2 * 1.6 + (yy / Y - .5) ** 2 * 1.5) * 1.7, 0, 1) ** 1.3)[..., None].astype(np.float32)
    return Image.fromarray((np.clip((1 - (1 - a) * (1 - g * b)) * _f["vig"], 0, 1) * 255).astype(np.uint8))
def soft(im, xy, line, size, k=1, dy=0, st=None):
    """影のついた白い字を、ふわっと出す。k=濃さ0〜1、[ ]の中は淡い金色"""
    if k <= 0: return
    f = font(size); parts, cur, c = [], "", "#FFFFFF"
    for ch in line + "]":
        if ch in "[]":
            if cur: parts.append((cur, c))
            cur = ""; c = "#FFE08A" if ch == "[" else "#FFFFFF"
        else: cur += ch
    w = sum(f.getlength(p) for p, _ in parts); h = int(size * 2.2); L = Image.new("RGBA", (int(w) + 120, h), (20, 14, 40, 0)); sh = L.copy(); d, e = ImageDraw.Draw(L), ImageDraw.Draw(sh); x = 60
    for p, c in parts: e.text((x, h / 2 + 3), p, font=f, fill=(20, 14, 40, 255), stroke_width=int(size * .13), stroke_fill=(20, 14, 40, 255), anchor="lm"); d.text((x, h / 2), p, font=f, fill=c, stroke_width=int(size * .05) if st is None else st, stroke_fill=(38, 26, 66, 255), anchor="lm"); x += f.getlength(p)
    sh = sh.filter(ImageFilter.GaussianBlur(size * .1)); sh.alpha_composite(L)
    if k < 1: sh.putalpha(sh.getchannel("A").point(lambda v: int(v * k)))
    im.paste(sh, (int(xy[0] - sh.width / 2), int(xy[1] - h / 2 + dy)), sh)
def fade(t, a, b, d=.28): return max(0, min(1, (t - a) / d, (b - t) / (d * .7)))
def piano(m, d, v=1):
    f = 440 * 2 ** ((m - 69) / 12); n = int((d + 1.2) * R); t = np.arange(n) / R; x = np.zeros(n)
    for k in range(1, 9):
        q = f * k * math.sqrt(1 + .0004 * k * k)
        if q < 9000: x += np.sin(2 * np.pi * q * t + k) * np.exp(-t * (.9 + .55 * k) * (f / 330) ** .5) / k ** (2.1 - .7 * v)
    return x * v * np.minimum(1, t / .006) * np.clip((d + 1.2 - t) / 1.0, 0, 1)
def pad(m, d, v=.05):
    n = int(d * R); t = np.arange(n) / R; f = 440 * 2 ** ((m - 69) / 12)
    return v * sum(np.sin(2 * np.pi * f * (1 + e) * t + e * 900) for e in (-.0025, 0, .003)) * np.sin(np.pi * np.arange(n) / n) ** .7
def hall(x, wet=.35, sec=2.2):
    """広い部屋の響き。終わりの響きは頭に回してループさせる"""
    n = int(sec * R); ir = np.convolve(rng.standard_normal(n), np.ones(5) / 5, "same") * np.exp(-np.arange(n) / R / (sec / 5)); ir /= np.sqrt(np.sum(ir ** 2))
    return x + wet * np.fft.irfft(np.fft.rfft(x) * np.fft.rfft(ir, len(x)), len(x))
def notes(seq, beat, g=.2):
    """seq = [(拍, 音の高さ, 長さ(拍), 強さ), ...]"""
    b_ = np.zeros(N)
    for b, m, d, v in seq: add(b_, (b * beat) % END, piano(m, d * beat, v), g, True)
    return b_
def swell(t, d, g, k=60):
    """波や風の音"""
    n = int(d * R); add(sfx, t, np.convolve(rng.standard_normal(n), np.ones(k) / k, "same") * np.sin(np.pi * np.arange(n) / n) ** 1.5 * k ** .5 / 4, g)

G = {k: v for k, v in globals().items() if not k.startswith("__")}
src = open(f"{V}/direct.py").read(); exec(compile(src, f"{V}/direct.py", "exec"), G)     # CAP, draw, sound, MUSIC

def frame(n):
    t = n / FPS; im = Image.open(f"{W}/f/{fidx(t):04d}.png").convert("RGB").resize((X, Y), Image.LANCZOS)
    if G.get("EMO"):
        im = bloom(im, G.get("BLOOM", .75)); G["draw"](im, t)
        for i, a, b, y, lines in G["CAP"]:
            s, e = S[i] + D[i] * a, S[i] + D[i] * b
            if s <= t < e: q = fade(t, s, e); [soft(im, (540, y + (j - (len(lines) - 1) / 2) * 92), l, 68, q, 10 * (1 - min(1, (t - s) / .3))) for j, l in enumerate(lines)]
        return im
    G["draw"](im, t)
    for i, a, b, y, lines in G["CAP"]:
        s, e = S[i] + D[i] * a, S[i] + D[i] * b
        if s <= t < e:
            for j, l in enumerate(lines): text(im, (540, y + (j - (len(lines) - 1) / 2) * 104), l, 84, .8 + .2 * pop(t, s, .15))
    return im

if "--still" in sys.argv:
    for v in sys.argv[-1].split(","): frame(round(float(v) * FPS)).save(f"{W}/still_{float(v):05.2f}.jpg", quality=88)
    sys.exit()
G["sound"](); voice = np.zeros(N); bgm = G["bgm"]() if "bgm" in G else music(*G["MUSIC"])
for i, s in enumerate(S):
    w = wave.open(f"{W}/t{i}.wav"); x = np.frombuffer(w.readframes(w.getnframes()), np.int16) / 32768
    x = np.interp(np.arange(int(len(x) * R / w.getframerate())) / R, np.arange(len(x)) / w.getframerate(), x)
    add(voice, s, x * .13 / np.sqrt(np.mean(x[np.abs(x) > .01] ** 2)))
q = int(.25 * R); sfx[-q:] *= np.linspace(1, 0, q)
k = np.ones(int(.15 * R)) / int(.15 * R); duck = 1 - .5 * np.clip(np.convolve(np.abs(voice), k, "same") * 25, 0, 1)
mixd = np.tanh((voice * 1.15 + sfx * .5 + bgm * .42 * duck) * 1.1)
with wave.open(f"{W}/mix.wav", "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(R); w.writeframes((mixd * 32000).astype(np.int16).tobytes())
if "--audio" in sys.argv: sys.exit()     # 音だけ確認する（mix.wav）
p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{X}x{Y}", "-r", str(FPS), "-i", "-", "-i", f"{W}/mix.wav",
    "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
    "-vf", "unsharp=5:5:0.5,scale=out_color_matrix=bt709", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "48000", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-t", str(END), OUT], stdin=subprocess.PIPE)
def raw(n): return frame(n).tobytes()
from multiprocessing import get_context
with get_context("fork").Pool(4) as pool:
    for b in pool.imap(raw, range(round(END * FPS)), 4): p.stdin.write(b)
p.stdin.close(); sys.exit(p.wait())
