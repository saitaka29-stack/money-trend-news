"""BGMと効果音を合成し、ナレーションと混ぜる（すべて自作音）。 使い方: python3 audio.py 作業フォルダ"""
import json, sys, wave
import numpy as np
W = sys.argv[1]; T = json.load(open(f"{W}/timeline.json")); S, D, END = T["start"], T["dur"], T["end"]
R = 48000; N = int(END * R); rng = np.random.default_rng(1)
sfx, bgm, voice = np.zeros(N), np.zeros(N), np.zeros(N)

def add(buf, t, x, g=1., wrap=False):
    i = int(t * R)
    if wrap:
        np.add.at(buf, (i + np.arange(len(x))) % N, x * g); return
    x = x[:max(0, N - i)]; buf[i:i + len(x)] += x * g
def env(n, dec): return np.exp(-np.arange(n) / R / dec) * np.minimum(1, np.arange(n) / 60)
def tone(f, d, dec, h=((1, 1),)):
    n = int(d * R); t = np.arange(n) / R
    return sum(a * np.sin(2 * np.pi * f * k * t) for k, a in h) * env(n, dec)
def noise(d, dec, k=1):
    x = rng.standard_normal(int(d * R)); x = np.convolve(x, np.ones(k) / k, "same") if k > 1 else np.diff(x, prepend=0)
    return x * env(len(x), dec)
def sweep(a, b, d):
    n = int(d * R); f = np.geomspace(a, b, n); return np.sin(2 * np.pi * np.cumsum(f) / R) * np.sin(np.pi * np.arange(n) / n)
def whoosh(d=.45):
    n = int(d * R); return np.convolve(rng.standard_normal(n), np.ones(24) / 24, "same") * np.sin(np.pi * np.arange(n) / n) ** 2 * 2
COIN = ((1, 1), (2.76, .5), (5.4, .25))
def coin(t, i, g=.16): add(sfx, t, tone(1500 * 2 ** (i / 30), .25, .05, COIN) + .3 * noise(.25, .008), g)
def pop(t, f=420, g=.28): add(sfx, t, sweep(f, f * 2.1, .11), g)

# 効果音（時刻は scene.py の動きに合わせる）
pop(.95, 380); add(sfx, 0, whoosh(.7), .3)
apps = [S[1] - .05, S[3] + .95, S[3] + 2.75]; turns = [S[1] + 1.35, S[3] + 1.75, S[3] + 3.75]
for a, tu, c in zip(apps, turns, (15, 3, 4)):
    for j in range(0, 20): coin(a + j * .035 + .12, j, .1)
    add(sfx, tu, tone(196, .5, .14, ((1, 1), (1.5, .6), (2, .4))), .3)
    add(sfx, tu + .75, whoosh(.4), .4); pop(tu + 1.0, 300, .2)
for t in (S[2] - .35, S[4] - .35): add(sfx, t, whoosh(.6), .55)
for k, f in enumerate((330, 262)): add(sfx, S[2] + .1 + k * .16, tone(f, .4, .12, ((1, 1), (2, .3))), .22)   # しょんぼり
for a in (S[4] + .1, S[4] + 1.2, S[4] + 1.5, S[5] + 1.9, S[5] + 3.6, S[5] + 3.9): pop(a, 400)
for j in range(38): coin(S[4] + 2.75 + j * .025 + .4, j * .8, .07)
for k, f in enumerate((1047, 1319, 1568, 2093)): add(sfx, S[4] + 4.2 + k * .07, tone(f, .9, .25, COIN), .13)  # 達成音
add(sfx, S[5] - .05, tone(98, .5, .16, ((1, 1), (2, .4))) + .5 * noise(.5, .05, 6), .5)
add(sfx, S[6] + .2, whoosh(.7), .5)

# BGM：16小節で動画の長さちょうど。終わりと頭がつながる
bar = END / 16; e = bar / 8
MAR = ((1, 1), (4, .25), (10, .06)); mid = lambda m: 440 * 2 ** ((m - 69) / 12)
CH = [(60, 64, 67, 72), (57, 60, 64, 69), (65, 69, 72, 77), (55, 59, 62, 67)]
PAT = [0, 2, 1, 3, 2, 1, 3, 2]
for b in range(16):
    c = CH[b % 4]; t0 = b * bar
    for k, p in enumerate(PAT):
        if (b * 8 + k) % 7 != 5: add(bgm, t0 + k * e, tone(mid(c[p] + 12), .5, .11, MAR), .16, True)
        add(bgm, t0 + k * e, noise(.05, .012), .025 if k % 2 else .012, True)
    for k in (0, 3, 6): add(bgm, t0 + k * e, tone(mid(c[0] - 24), .4, .16, ((1, 1), (2, .5), (3, .2))), .3, True)
    for k in (2, 6): add(bgm, t0 + k * e, noise(.1, .025, 3), .1, True)

for i, s in enumerate(S):
    w = wave.open(f"{W}/t{i}.wav"); x = np.frombuffer(w.readframes(w.getnframes()), np.int16) / 32768
    n = int(len(x) * R / w.getframerate()); x = np.interp(np.arange(n) / R, np.arange(len(x)) / w.getframerate(), x)
    x *= .13 / np.sqrt(np.mean(x[np.abs(x) > .01] ** 2)); add(voice, s, x)
k = np.ones(int(.15 * R)) / int(.15 * R)
duck = 1 - .5 * np.clip(np.convolve(np.abs(voice), k, "same") * 25, 0, 1)      # 声の間はBGMを下げる
mix = np.tanh((voice * 1.15 + sfx * .5 + bgm * .42 * duck) * 1.1)
with wave.open(f"{W}/mix.wav", "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(R); w.writeframes((mix * 32000).astype(np.int16).tobytes())
