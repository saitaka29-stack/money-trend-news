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
# --- 音を主役にするための部品 ---
def grid(t): e = END / 128; return round(t / e) * e          # BGMの8分音符にそろえる（効果音が音楽の一部に聞こえる）
def s_coin(t, g=.16, f=2093): [add(sfx, t + k * .055, tone(f * q, .35, .07, BELL), g) for k, q in enumerate((1, 1.335))]
def s_paper(t, g=.4, d=.16):                                 # お札のバサッ
    n = int(d * R); x = np.diff(rng.standard_normal(n), prepend=0); add(sfx, t, x * (.4 + .6 * np.sin(np.arange(n) / R * 2 * np.pi * 38) ** 2) * np.sin(np.pi * np.arange(n) / n), g)
def glide(fs, d, h=((1, 1), (2, .35), (3, .15))):
    n = int(d * R); q = np.interp(np.arange(n) / n, np.linspace(0, 1, len(fs)), fs); ph = 2 * np.pi * np.cumsum(q) / R
    return sum(a * np.sin(ph * k) for k, a in h) * np.sin(np.pi * np.arange(n) / n) ** .5
def s_chirp(t, f=700, g=.13, d=.13): add(sfx, t, glide((f, f * 1.7, f * 1.35), d), g)     # 「ぴょ」
def s_sad(t, f=620, g=.13): add(sfx, t, glide((f, f * .92, f * .55), .38), g)              # 「しょぼん」
def s_up(t, d=.5, a=300, b=1500, g=.12): add(sfx, t, glide((a, b), d), g)
def s_down(t, d=.6, a=1300, b=180, g=.14): add(sfx, t, glide((a, b), d), g)
def s_beep(t, f=1568, g=.14, d=.09): add(sfx, t, glide((f, f), d, ((1, 1), (3, .2))), g)
def s_reg(t, g=.2): s_tick(t, g); s_tick(t + .07, g); add(sfx, t + .12, tone(2349, .7, .2, BELL), g * .8)   # レジの「チーン」
def s_crowd(t, d=1.2, g=.10, up=True):                       # 「わぁー」：声の高さがばらばらの人の合唱
    for k in range(9):
        f = rng.uniform(260, 620); n = int(d * R); tt = np.arange(n) / R; ph = 2 * np.pi * np.cumsum(f * (np.linspace(.9, 1.25, n) if up else np.linspace(1.1, .7, n)) * (1 + .02 * np.sin(2 * np.pi * 6 * tt + k))) / R
        add(sfx, t + rng.uniform(0, .12), sum(np.sin(ph * h) * a for h, a in ((1, .6), (2, 1), (3, .7), (4, .25))) * np.sin(np.pi * np.arange(n) / n), g / 3)
def s_pull(t, d=.35, g=.35):                                 # 無音の直前の吸い込み
    n = int(d * R); add(sfx, t - d, np.convolve(rng.standard_normal(n), np.ones(12) / 12, "same") * (np.arange(n) / n) ** 3 * 2, g)
def s_boing(t, g=.2): n = int(.35 * R); q = 210 + 130 * np.sin(np.arange(n) / R * 2 * np.pi * 9) * np.exp(-np.arange(n) / R / .15); add(sfx, t, np.sin(2 * np.pi * np.cumsum(q) / R) * env(n, .12), g)

def music(chords, pat, root, beat=False):
    b_ = np.zeros(N); bar = END / 16; e = bar / 8; mid = lambda m: 440 * 2 ** ((m + root - 69) / 12)   # 16小節で動画と同じ長さ
    for b in range(16):
        c = chords[b % 4]; t0 = b * bar
        for k, p in enumerate(pat):
            if p is not None: add(b_, t0 + k * e, tone(mid(c[p] + 12), .5, .11, MAR), .16, True)
            add(b_, t0 + k * e, noise(.05, .012), .025 if k % 2 else .012, True)
        for k in (0, 3, 6): add(b_, t0 + k * e, tone(mid(c[0] - 24), .4, .16, ((1, 1), (2, .5), (3, .2))), .3, True)
        for k in (2, 6): add(b_, t0 + k * e, noise(.1, .025, 3), .1, True)
        if beat:                                             # 4つ打ちのキック（スマホでも聞こえる高さから落とす）
            for k in (0, 2, 4, 6): n = int(.16 * R); add(b_, t0 + k * e, np.sin(2 * np.pi * np.cumsum(np.geomspace(260, 60, n)) / R) * env(n, .06), .5, True)
    return b_

G = {k: v for k, v in globals().items() if not k.startswith("__")}
src = open(f"{V}/direct.py").read(); exec(compile(src, f"{V}/direct.py", "exec"), G)     # CAP, draw, sound, MUSIC

def frame(n):
    t = n / FPS; im = Image.open(f"{W}/f/{fidx(t):04d}.png").convert("RGB").resize((X, Y), Image.LANCZOS)
    G["draw"](im, t)
    for i, a, b, y, lines in G["CAP"]:
        s, e = S[i] + D[i] * a, S[i] + D[i] * b
        if s <= t < e:
            for j, l in enumerate(lines): text(im, (540, y + (j - (len(lines) - 1) / 2) * 104), l, 84, .8 + .2 * pop(t, s, .15))
    return im

if "--still" in sys.argv:
    for v in sys.argv[-1].split(","): frame(round(float(v) * FPS)).save(f"{W}/still_{float(v):05.2f}.jpg", quality=88)
    sys.exit()
G["sound"](); voice = np.zeros(N); bgm = music(*G["MUSIC"])
for i, s in enumerate(S):
    w = wave.open(f"{W}/t{i}.wav"); x = np.frombuffer(w.readframes(w.getnframes()), np.int16) / 32768
    x = np.interp(np.arange(int(len(x) * R / w.getframerate())) / R, np.arange(len(x)) / w.getframerate(), x)
    add(voice, s, x * .13 / np.sqrt(np.mean(x[np.abs(x) > .01] ** 2)) if np.abs(x).max() > .02 else x * 0)
k = np.ones(int(.15 * R)) / int(.15 * R); duck = 1 - .5 * np.clip(np.convolve(np.abs(voice), k, "same") * 25, 0, 1)
gate = np.ones(N)                                            # MUTE = [(開始, 終了, 残す音量)]：謎が解ける直前にBGMを止める
for a, b, v in G.get("MUTE", []): gate[int(a * R):int(b * R)] = v
gate = np.convolve(np.pad(gate, 480, "edge"), np.ones(961) / 961, "valid")[:N]; bgm = bgm * gate
mixd = np.tanh((voice * 1.15 + sfx * .5 * (.5 + .5 * duck) + bgm * .42 * duck) * 1.1)
with wave.open(f"{W}/mix.wav", "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(R); w.writeframes((mixd * 32000).astype(np.int16).tobytes())
p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{X}x{Y}", "-r", str(FPS), "-i", "-", "-i", f"{W}/mix.wav",
    "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
    "-vf", "unsharp=5:5:0.5,scale=out_color_matrix=bt709", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "48000", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-t", str(END), OUT], stdin=subprocess.PIPE)
for n in range(round(END * FPS)): p.stdin.write(frame(n).tobytes())
p.stdin.close(); sys.exit(p.wait())
