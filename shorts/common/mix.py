"""漫画版の仕上げ：声・BGM・効果音を混ぜ、f/*.jpg とまとめてMP4にする。 使い方: python3 mix.py 作業フォルダ 出力.mp4"""
import json, subprocess, sys, wave
import numpy as np
W, OUT = sys.argv[1:3]
T = json.load(open(f"{W}/timeline.json")); S, D, END = T["start"], T["dur"], T["end"]; Q = json.load(open(f"{W}/sfx.json"))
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

def s_coin(t, g=.15): add(sfx, t, tone(988, .1, .06, BELL), g); add(sfx, t + .09, tone(1319, .6, .18, BELL), g)
for n, t, *a in Q["sfx"]: globals()["s_" + n](max(0, t), **(dict(zip({"pop": ("f", "g")}.get(n, ("g",)), a))))
voice = np.zeros(N); c, p, r = Q["music"]; bgm = music(c, p, r)
for i, s in enumerate(S):
    w = wave.open(f"{W}/t{i}.wav"); x = np.frombuffer(w.readframes(w.getnframes()), np.int16) / 32768
    x = np.interp(np.arange(int(len(x) * R / w.getframerate())) / R, np.arange(len(x)) / w.getframerate(), x)
    if np.abs(x).max() > .01: add(voice, s, x * .13 / np.sqrt(np.mean(x[np.abs(x) > .01] ** 2)))   # 無音なら声なしの下見版
k = np.ones(int(.15 * R)) / int(.15 * R); duck = 1 - .5 * np.clip(np.convolve(np.abs(voice), k, "same") * 25, 0, 1)
mixd = np.tanh((voice * 1.15 + sfx * .5 + bgm * .42 * duck) * 1.1)
with wave.open(f"{W}/mix.wav", "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(R); w.writeframes((mixd * 32000).astype(np.int16).tobytes())
sys.exit(subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-r", "24", "-i", f"{W}/f/%04d.jpg", "-i", f"{W}/mix.wav", "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
    "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv",
    "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "48000", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-t", str(END), OUT]).returncode)
