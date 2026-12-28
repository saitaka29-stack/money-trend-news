"""漫画版の仕上げ：コマ画像＋声＋自作の効果音とBGMをMP4にする。 使い方: python3 sound.py 動画フォルダ 作業フォルダ 出力.mp4
効果音の時刻は動画フォルダの cues.py（CUE と MUSIC）に書く。時刻は a(文番号, 割合, ずらす秒)"""
import json, subprocess, sys, wave
import numpy as np
V, W, OUT = sys.argv[1:4]; EN = W.rstrip("/").endswith("en")
T = json.load(open(f"{W}/timeline.json")); S, D, END = T["start"], T["dur"], T["end"]
R = 48000; N = round(END * R); rng = np.random.default_rng(1); sfx = np.zeros(N)
def a(i, f=0, o=0): return S[i] + D[i] * f + o
def add(buf, t, x, g=1., wrap=False):
    i = int(max(0, t) * R)
    if wrap: np.add.at(buf, (i + np.arange(len(x))) % N, x * g); return
    x = x[:max(0, N - i)]; buf[i:i + len(x)] += x * g
def env(n, dec): return np.exp(-np.arange(n) / R / dec) * np.minimum(1, np.arange(n) / 60)
def tone(f, d, dec, h=((1, 1),)): n = int(d * R); t = np.arange(n) / R; return sum(b * np.sin(2 * np.pi * f * k * t) for k, b in h) * env(n, dec)
def noise(d, dec, k=1):
    x = rng.standard_normal(int(d * R)); x = np.convolve(x, np.ones(k) / k, "same") if k > 1 else np.diff(x, prepend=0); return x * env(len(x), dec)
BELL, MAR = ((1, 1), (2.76, .5), (5.4, .25)), ((1, 1), (4, .25), (10, .06))
def whoosh(t, g=.6, d=.3): n = int(d * R); add(sfx, t, np.convolve(rng.standard_normal(n), np.ones(20) / 20, "same") * np.sin(np.pi * np.arange(n) / n) ** 2 * 2, g)
def slam(t, g=.7): add(sfx, t, tone(78, .5, .12, ((1, 1), (2, .5))) + .7 * noise(.5, .05, 5), g)      # コマが「ドン」
def pop(t, f=480, g=.3): n = int(.11 * R); q = np.geomspace(f, f * 2.1, n); add(sfx, t, np.sin(2 * np.pi * np.cumsum(q) / R) * np.sin(np.pi * np.arange(n) / n), g)
def ding(t, g=.16): add(sfx, t, tone(1319, .3, .07, BELL), g); add(sfx, t + .08, tone(1760, .4, .1, BELL), g)
def tada(t, g=.13): [add(sfx, t + k * .07, tone(f, .9, .25, BELL), g) for k, f in enumerate((1047, 1319, 1568, 2093))]
def shock(t, g=.2): [add(sfx, t, tone(f, .9, .22, ((1, 1), (2, .5), (3, .4))), g) for f in (147, 208, 294)]   # 「ガーン」
def roll(t, d=1., g=.16): [add(sfx, t + k * .055, noise(.09, .025, 4), g * (.6 + .4 * (k % 2))) for k in range(int(d / .055))]
def run(t, d=1., g=.3): [add(sfx, t + k * .12, tone(120 + 30 * (k % 2), .1, .03) + .4 * noise(.1, .012, 4), g) for k in range(int(d / .12))]
def page(t, g=.5): n = int(.28 * R); add(sfx, t, np.diff(rng.standard_normal(n), prepend=0) * np.sin(np.pi * np.arange(n) / n) ** 3 * .4, g); whoosh(t, .4)
G = dict(globals()); exec(open(f"{V}/cues.py").read(), G)
for c in G["CUE"]: G[c[0]](*c[1:])
def music(chords, pat, root):   # 16小節で動画と同じ長さ＝ループしても切れない
    b_ = np.zeros(N); bar = END / 16; e = bar / 8; mid = lambda m: 440 * 2 ** ((m + root - 69) / 12)
    for b in range(16):
        c = chords[b % 4]; t0 = b * bar
        for k, p in enumerate(pat):
            if p is not None: add(b_, t0 + k * e, tone(mid(c[p] + 12), .5, .11, MAR), .16, True)
            add(b_, t0 + k * e, noise(.05, .012), .025 if k % 2 else .012, True)
        for k in (0, 3, 6): add(b_, t0 + k * e, tone(mid(c[0] - 24), .4, .16, ((1, 1), (2, .5), (3, .2))), .3, True)
        for k in (2, 6): add(b_, t0 + k * e, noise(.1, .025, 3), .1, True)
    return b_
voice = np.zeros(N); bgm = music(*G["MUSIC"])
for i, s in enumerate(S):
    w = wave.open(f"{W}/t{i}.wav"); x = np.frombuffer(w.readframes(w.getnframes()), np.int16) / 32768
    x = np.interp(np.arange(int(len(x) * R / w.getframerate())) / R, np.arange(len(x)) / w.getframerate(), x); add(voice, s, x * .13 / np.sqrt(np.mean(x[np.abs(x) > .01] ** 2)))
k = np.ones(int(.15 * R)) / int(.15 * R); duck = 1 - .5 * np.clip(np.convolve(np.abs(voice), k, "same") * 25, 0, 1)
m = np.tanh((voice * 1.15 + sfx * .42 * (.5 + .5 * duck) + bgm * .4 * duck) * 1.1)
with wave.open(f"{W}/mix.wav", "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(R); w.writeframes((m * 32000).astype(np.int16).tobytes())
sys.exit(subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", "24", "-i", f"{W}/f/%04d.jpg", "-i", f"{W}/mix.wav", "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-tune", "animation",
    "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv",
    "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "48000", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-t", str(END), OUT]).returncode)
