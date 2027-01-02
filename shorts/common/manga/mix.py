"""漫画版の音：声・効果音・BGMを混ぜて、映像 v.mp4 と合わせる。 使い方: python3 mix.py 作業フォルダ 出力.mp4 BGM番号(0〜2、怖い話は3〜5)"""
import json, subprocess, sys, wave
import numpy as np
W, OUT, KEY = sys.argv[1], sys.argv[2], int(sys.argv[3])
T = json.load(open(f"{W}/timeline.json")); S, END = T["start"], T["end"]
MUSIC = [([(57, 60, 64, 69), (53, 57, 60, 65), (55, 59, 62, 67), (52, 56, 59, 64)], [0, 2, None, 3, 1, None, 2, 3], 2),
         ([(60, 64, 67, 72), (57, 60, 64, 69), (53, 57, 60, 65), (55, 59, 62, 67)], [0, None, 2, 1, None, 3, 2, None], 3),
         ([(60, 64, 67, 72), (55, 59, 62, 67), (57, 60, 64, 69), (53, 57, 60, 65)], [0, 1, 2, None, 3, None, 2, 1], 5)]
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

# 怖い話用：心音・衝撃・ひび・しずく・大波・鐘・ペン。hush は BGM を1.3秒だけ消す
def low(n, k): return np.convolve(rng.standard_normal(n), np.ones(k) / k, "same") * np.sqrt(k)
def s_heart(t, g=.55): add(sfx, t, tone(56, .3, .07, ((1, 1), (2, .3))), g); add(sfx, t + .2, tone(50, .3, .08, ((1, 1), (2, .3))), g * .75)
def s_boom(t, g=.62):
    n = int(1.4 * R); q = np.geomspace(110, 34, n); add(sfx, t, (np.sin(2 * np.pi * np.cumsum(q) / R) + .3 * low(n, 60)) * env(n, .35), g)
def s_crack(t, g=.4): [add(sfx, t + k, noise(.12, .014) , g) for k in (0, .035, .09)]
def s_drip(t, f=900, g=.3): n = int(.12 * R); add(sfx, t, np.sin(2 * np.pi * np.cumsum(np.geomspace(f, f * 1.9, n)) / R) * env(n, .03), g)
def s_wave(t, g=.34):
    n = int(2.6 * R); u = np.arange(n) / n; add(sfx, t, low(n, 90) * np.sin(np.pi * u ** .6) ** 2, g)
def s_bell(t, g=.3): add(sfx, t, tone(196, 2.4, .8, ((1, 1), (2.4, .5), (3.9, .25), (5.3, .12))), g)
def s_pen(t, g=.16): [add(sfx, t + k * .09, noise(.07, .03, 2), g) for k in range(4)]
def s_clang(t, g=.3): add(sfx, t, tone(310, .9, .2, ((1, 1), (2.7, .7), (4.1, .5), (6.3, .3))) + .4 * noise(.9, .03), g)
def ominous(root=0):   # 低い持続音＋まばらな短調の音。最後は最初につながる
    b_ = np.zeros(N); bar = END / 8; mid = lambda m: 440 * 2 ** ((m + root - 69) / 12); u = np.arange(N) / R
    for m, a in ((33, .10), (40, .05), (45, .035)):
        f = round(mid(m) * END) / END; b_ += a * np.sin(2 * np.pi * f * u) * (1 + .4 * np.sin(2 * np.pi * u * 4 / END))
    for b, c in enumerate([(57, 60, 64), (57, 60, 65), (56, 59, 64), (57, 60, 64), (53, 57, 60), (52, 56, 59), (56, 59, 62), (57, 60, 64)]):
        for k, p in enumerate((0, 1, 2, 1)): add(b_, (b + k / 4) * bar, tone(mid(c[p] + 12), 1.4, .4, ((1, 1), (2, .3), (3, .1))), .15, True)
        add(b_, b * bar, tone(mid(c[0] - 24), 1.8, .5, ((1, 1), (2, .5))), .28, True)
        for k in range(8): add(b_, (b + k / 8) * bar, noise(.04, .008), .02, True)
    return b_
EV = json.load(open(f"{W}/ev.json")); quiet = np.ones(N)
for t, n in EV:
    if n == "hush": quiet[int(t * R):int((t + 1.3) * R)] = 0
    else: globals()["s_" + n](t)
quiet = np.convolve(quiet, np.ones(4000) / 4000, "same")
voice = np.zeros(N); bgm = (ominous(KEY - 3) if KEY >= 3 else music(*MUSIC[KEY])) * quiet
for i, s in enumerate(S):
    w = wave.open(f"{W}/t{i}.wav"); x = np.frombuffer(w.readframes(w.getnframes()), np.int16) / 32768
    x = np.interp(np.arange(int(len(x) * R / w.getframerate())) / R, np.arange(len(x)) / w.getframerate(), x)
    add(voice, s, x * .13 / np.sqrt(np.mean(x[np.abs(x) > .01] ** 2)))
k = np.ones(int(.15 * R)) / int(.15 * R); sfx *= 1 - .45 * np.clip(np.convolve(np.abs(voice), k, 'same') * 25, 0, 1) * (KEY >= 3); duck = 1 - .5 * np.clip(np.convolve(np.abs(voice), k, "same") * 25, 0, 1)
mixd = np.tanh((voice * 1.15 + sfx * .5 + bgm * .42 * duck) * 1.1)
with wave.open(f"{W}/mix.wav", "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(R); w.writeframes((mixd * 32000).astype(np.int16).tobytes())
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{W}/v.mp4", "-i", f"{W}/mix.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11,aresample=192000,alimiter=limit=0.75:level=false,aresample=48000",
    "-ar", "48000", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", OUT], check=True)
