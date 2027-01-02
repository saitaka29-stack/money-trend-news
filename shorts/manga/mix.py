"""漫画ショートの仕上げ：W/f/ の絵に、声・効果音・BGMを合わせてMP4にする。効果音の時刻は各フォルダの sound.py に書く。
使い方: python3 mix.py 動画フォルダ 作業フォルダ 出力.mp4"""
import json, subprocess, sys, wave
import numpy as np
V, W, OUT = sys.argv[1:4]
T = json.load(open(f"{W}/timeline.json")); S, END, PH = T["start"], T["end"], json.load(open(f"{W}/phrases.json"))
ph = lambda i, j=0, f=0: S[i] + PH[i][j][0] + (PH[i][j][1] - PH[i][j][0]) * f
R = 48000; N = int(END * R); rng = np.random.default_rng(3); sfx = np.zeros(N); bgm = np.zeros(N); gate = np.ones(N)
def add(b, t, x, g=1.):
    i = int(t * R)
    if i < 0 or i >= N: return
    x = x[:N - i]; b[i:i + len(x)] += x * g
def env(n, dec, at=.002): t = np.arange(n) / R; return np.exp(-t / dec) * np.minimum(1, t / at)
def tone(f, d, dec, h=((1, 1),), at=.002): n = int(d * R); t = np.arange(n) / R; return sum(a * np.sin(2 * np.pi * f * k * t) * np.exp(-t * k / dec * .25) for k, a in h) * env(n, dec, at)
def low(x, k): return np.convolve(x, np.ones(k) / k, "same")
def nz(d, dec, k=1): x = rng.standard_normal(int(d * R)); return (low(x, k) * k ** .5 if k > 1 else np.diff(x, prepend=0)) * env(len(x), dec)
PIANO = ((1, 1), (2, .5), (3, .25), (4, .12), (5, .06))
mid = lambda m: 440 * 2 ** ((m - 69) / 12)
def boom(t, g=.8): n = int(1.2 * R); q = np.geomspace(130, 38, n); add(sfx, t, np.sin(2 * np.pi * np.cumsum(q) / R) * env(n, .3), g); add(sfx, t, nz(.3, .05, 5), g * .5)
def stampS(t, g=.8): boom(t, g); add(sfx, t, nz(.12, .015, 2), g * .5)
def whoosh(t, g=.3, d=.35): n = int(d * R); add(sfx, t, low(rng.standard_normal(n), 14) * 3 * np.sin(np.pi * np.arange(n) / n) ** 2, g)
def slide(t, g=.35): whoosh(t - .08, g, .25); add(sfx, t + .14, nz(.12, .03, 8), g)
def pop(t, f=420, g=.22): n = int(.1 * R); q = np.geomspace(f, f * 2, n); add(sfx, t, np.sin(2 * np.pi * np.cumsum(q) / R) * np.sin(np.pi * np.arange(n) / n), g)
def tick(t, g=.15, f=1800): add(sfx, t, tone(f, .06, .012), g); add(sfx, t, nz(.03, .006), g * .5)
def clank(t, g=.4): add(sfx, t, sum(tone(f, .5, .09) for f in (310, 523, 791, 1210)) / 2 + nz(.5, .03, 3), g)
def cheep(t, g=.16): n = int(.09 * R); k = np.arange(n) / n; [add(sfx, t + j * .13, np.sin(2 * np.pi * np.cumsum(3100 + 1500 * np.sin(np.pi * k)) / R) * np.sin(np.pi * k), g) for j in (0, 1)]
def heart(t, g=.6): [add(sfx, t + d, tone(52, .3, .09, ((1, 1), (2, .5)), .006), g * k) for d, k in ((0, 1), (.2, .7))]
def bell(t, m=60, g=.25): add(sfx, t, tone(mid(m), 2.2, .7, ((1, 1), (2.76, .4), (5.4, .15))), g)
def strings(t, m, d, g=.12):   # バイオリン風
    n = int(d * R); x = np.arange(n) / R; f = mid(m) * (1 + .005 * np.sin(2 * np.pi * 5.5 * x)); p = 2 * np.pi * np.cumsum(f) / R
    add(sfx, t, sum(np.sin(p * k) / k ** 1.3 for k in range(1, 9)) * np.minimum(1, x / .07) * np.minimum(1, (d - x) / .1), g)
def swell(t, d=1., g=.25): n = int(d * R); add(sfx, t - d, low(rng.standard_normal(n), 10) * 3 * (np.arange(n) / n) ** 3, g)
def mute(a, b): gate[int(a * R):int(b * R)] = 0
def dark(chords, bpm=76, g=.2):   # 暗いピアノと低音。最後は主和音で終わる
    e = 60 / bpm / 2; t = 0; k = 0
    while t < END - .9:
        c = chords[(k // 8) % len(chords)]
        if k % 8 == 0: add(bgm, t, tone(mid(c[0] - 24), 4, 1.4, PIANO, .02), g * 1.5); [add(bgm, t, tone(mid(m), e * 8.2, 9, ((1, 1), (2, .2)), .5) * np.linspace(1, .5, int(e * 8.2 * R)), g * .16) for m in c]
        add(bgm, t, tone(mid(c[[0, 1, 2, 1, 3, 2, 1, 2][k % 8]] + 12), 1.5, .4, PIANO), g * (1 if k % 4 == 0 else .7)); t += e; k += 1
    [add(bgm, END - .85, tone(mid(m), .85, .5, PIANO), g * .8) for m in (chords[0][0] - 12, *chords[0][:3])]
def groove(chords, bpm=116, g=.2, lead=None, kick=1):   # 明るい曲：ベース・裏拍の和音・軽い太鼓。lead=メロディの音
    e = 60 / bpm / 2; t = 0; k = 0
    while t < END - .9:
        c = chords[(k // 8) % len(chords)]
        if k % 2 == 0: add(bgm, t, tone(mid(c[0] - 12 + (7 if k % 8 == 6 else 0)), e * 1.8, .22, ((1, 1), (2, .4), (3, .15))), g * 1.1)
        else: [add(bgm, t, tone(mid(m), .3, .08, PIANO), g * .4) for m in c]
        if kick and k % 4 == 0: n = int(.16 * R); add(bgm, t, np.sin(2 * np.pi * np.cumsum(np.geomspace(150, 48, n)) / R) * env(n, .05), g * 1.6)
        if kick and k % 4 == 2: add(bgm, t, nz(.12, .03), g * .35)
        if kick: add(bgm, t, nz(.03, .007), g * .18)
        if lead and lead[k % len(lead)]: add(bgm, t, tone(mid(lead[k % len(lead)]), .7, .16, PIANO), g * .75)
        t += e; k += 1
    [add(bgm, END - .85, tone(mid(m), .85, .5, PIANO), g * .8) for m in (chords[0][0] - 12, *chords[0][:3])]
def cheer(t, d, g=.3): n = int(d * R); x = np.arange(n) / R; add(sfx, t, low(rng.standard_normal(n), 9) * 2.4 * np.minimum(1, x / .15) * np.minimum(1, (d - x) / .3) * (.8 + .2 * np.sin(2 * np.pi * 5 * x)), g)
def rainS(a, b, g=.1): n = int((b - a) * R); x = np.arange(n) / R; add(sfx, a, low(rng.standard_normal(n), 3) * 1.6 * np.minimum(1, x / .1) * np.minimum(1, (b - a - x) / .2), g)
def coinS(t, g=.2, f=2100): add(sfx, t, tone(f, .45, .09, ((1, 1), (2.7, .5))), g); add(sfx, t + .06, tone(f * 1.33, .5, .1, ((1, 1), (2.7, .5))), g)
def ding(t, g=.25): [add(sfx, t + i * .07, tone(mid(m), .7, .2, ((1, 1), (3, .2))), g) for i, m in enumerate((76, 80, 83, 88))]
def dtmf(t, k, d=.16, g=.2):   # 電話のボタンの音
    lo, hi = {"2": (697, 1336), "5": (770, 1336), "8": (852, 1336), "0": (941, 1336)}[k]; n = int(d * R); x = np.arange(n) / R
    add(sfx, t, (np.sin(2 * np.pi * lo * x) + np.sin(2 * np.pi * hi * x)) * np.minimum(1, np.minimum(x, d - x) / .008), g)
def band(a, b, lo=420, hi=2600, g=1.6):   # 曲のa〜b秒を、電話ごしのこもった音にする
    i, j = int(a * R), min(N, int(b * R)); f = np.fft.rfft(bgm[i:j]); q = np.fft.rfftfreq(j - i, 1 / R); bgm[i:j] = np.fft.irfft(f * ((q > lo) & (q < hi)), j - i) * g
def level(a, b, g): bgm[int(a * R):int(b * R)] *= g
def house(chords, bpm=124, g=.2, lead=()):   # ダンス曲：四つ打ち・裏拍の低音・手拍子・耳に残る旋律
    e = 60 / bpm / 2; t = 0; k = 0; kick = np.zeros(N); duck = np.ones(N)
    LD = ((1, 1), (2, .45), (3, .4), (5, .18), (7, .08))
    while t < END - .9:
        c = chords[(k // 8) % len(chords)]
        if k % 2 == 0:
            n = int(.2 * R); add(kick, t, np.sin(2 * np.pi * np.cumsum(np.geomspace(190, 46, n)) / R) * env(n, .07), g * 2.4); add(kick, t, nz(.02, .004), g * .5)
            i = int(t * R); m = min(N - i, int(.2 * R)); duck[i:i + m] = np.minimum(duck[i:i + m], .35 + .65 * np.arange(m) / (.2 * R))
        else: add(bgm, t, tone(mid(c[0] - 12), e * 1.1, .2, ((1, 1), (2, .5), (3, .3), (4, .15))), g * 1.5); [add(bgm, t, tone(mid(m), .3, .09, LD), g * .3) for m in c[1:]]; add(kick, t, nz(.07, .025), g * .32)
        if k % 4 == 2: [add(kick, t + d, nz(.13, .03, 2), g * .6) for d in (0, .012)]
        add(kick, t + e / 2, nz(.03, .007), g * .14)
        m = lead[k % len(lead)] if lead else 0
        if m: [add(bgm, t + d, tone(mid(m) * q, .5, .15, LD), g * v) for d, q, v in ((0, 1, .5), (0, 1.006, .35), (e * 1.5, 1, .14))]
        t += e; k += 1
    bgm[:] = bgm * duck + kick
    [add(bgm, END - .85, tone(mid(m), .85, .5, LD), g * .6) for m in (chords[0][0] - 12, *chords[0])]
exec(compile(open(f"{V}/sound.py").read(), f"{V}/sound.py", "exec"))
voice = np.zeros(N)
for i, s in enumerate(S):
    w = wave.open(f"{W}/t{i}.wav"); x = np.frombuffer(w.readframes(w.getnframes()), np.int16) / 32768; r = w.getframerate()
    x = np.interp(np.arange(int(len(x) * R / r)) / R, np.arange(len(x)) / r, x); add(voice, s, x * .14 / np.sqrt(np.mean(x[np.abs(x) > .01] ** 2)))
sm = lambda x, d: low(x, int(d * R)); v = np.clip(sm(np.abs(voice), .15) * 25, 0, 1)     # 声の間は、ほかの音を下げる
fade = np.minimum(1, (END - np.arange(N) / R) / .25)
mix = np.tanh((voice * 1.2 + sfx * .5 * (1 - .5 * v) + bgm * .55 * (1 - .45 * v) * sm(gate, .04)) * 1.1) * fade
with wave.open(f"{W}/mix.wav", "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(R); w.writeframes((mix * 32000).astype(np.int16).tobytes())
sys.exit(subprocess.call(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(T["fps"]), "-i", f"{W}/f/%04d.png", "-i", f"{W}/mix.wav", "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
    "-vf", "scale=out_color_matrix=bt709", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "48000", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-t", str(END), OUT]))
