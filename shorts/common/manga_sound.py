"""漫画ショートの音：ナレーション＋自作の効果音＋BGM → 作業フォルダ/mix.wav
使い方: python3 manga_sound.py 動画フォルダ 作業フォルダ   （効果音の時刻は 動画フォルダ/sound.py の sound() と MUSIC）"""
import json, os, sys, wave
import numpy as np
V, W = sys.argv[1:3]
T = json.load(open(f"{W}/timeline.json")); S, D, END = T["start"], T["dur"], T["end"]; PH = json.load(open(f"{W}/phrases.json"))
at = lambda i, j=0: S[i] + PH[i][j][0]
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "overlay.py")).read()
exec(src[src.index("# ---------- 音"):src.index("G = {k")])          # 楽器は overlay.py と共用
def s_don(t, g=.8): add(sfx, t, tone(58, .8, .2, ((1, 1), (2, .5), (3, .2))) + .6 * noise(.8, .05, 10), g)
def s_slide(t, f0, f1, d=.45, g=.2):
    n = int(d * R); q = np.geomspace(f0, f1, n); add(sfx, t, np.sin(2 * np.pi * np.cumsum(q) / R) * np.sin(np.pi * np.arange(n) / n) ** .6, g)
def s_page(t, g=.5): s_whoosh(t - .04, g, .28); s_tick(t + .12, .12)
def s_gaan(t, g=.3): [add(sfx, t, tone(f, 1.2, .35, ((1, 1), (2, .5), (3, .3))), g / 2) for f in (98, 104, 147)]
def s_laugh(t, n=8, g=.16):                                          # 大ぜいの笑い声ふう
    for v in range(7):
        f = 170 + 55 * v
        for k in range(n): add(sfx, t + k * .17 + rng.random() * .05, tone(f * (1.12 - .03 * k) * (1 + .02 * rng.random()), .13, .06, ((1, .6), (2, 1), (3, .7), (5, .4), (7, .2))) + .25 * noise(.13, .04, 4), g * .35)
def s_crack(t, g=.5): add(sfx, t, noise(.2, .02), g); add(sfx, t + .03, tone(2600, .3, .05, BELL), g * .3)
def s_shut(t, g=.4): [add(sfx, t + k * .05, noise(.08, .02, 3), g) for k in range(10)]; s_don(t + .52, .6)
def s_clang(t, g=.3): add(sfx, t, tone(310, 1., .25, ((1, 1), (2.7, .8), (4.1, .6), (6.3, .4))) + .6 * noise(1., .05), g)
def s_press(t, n=4, d=.35): [(s_thud(t + k * d, .55), s_tick(t + k * d + .12, .2)) for k in range(n)]
def s_run(t, t2): [s_tick(x, .22) or s_thud(x, .22) for x in np.arange(t, t2, .24)]
# ---- 耳に残るビート（キック・クラップ・ハイハット・うねる低音＋動画ごとのフレーズ） ----
def whistle(f, d, trill=0, wob=14):                                   # おもちゃの笛
    n = int(d * R); u = np.arange(n) / R; q = f * (1 + .006 * np.sin(2 * np.pi * wob * u) + trill * np.sign(np.sin(2 * np.pi * 22 * u)))
    e = np.minimum(1, u / .012) * np.minimum(1, (d - u) / .03); return (np.sin(2 * np.pi * np.cumsum(q) / R) + .18 * np.sin(4 * np.pi * np.cumsum(q) / R) + .05 * rng.standard_normal(n)) * e
def pluck(f, d, br=.5):                                               # 弦（Karplus-Strong）
    n = int(d * R); p = max(2, int(R / f)); b = rng.uniform(-1, 1, p); o = np.zeros(n + p); o[:p] = b
    for i in range(p, n + p, p): a = o[i - p:i]; m = .996 * (br * a + (1 - br) * np.roll(a, 1)); o[i:i + p] = m[:max(0, min(p, n + p - i))]
    o = o[:n]; return o * np.minimum(1, (n - np.arange(n)) / 900)
def kick(): n = int(.32 * R); u = np.arange(n) / R; return np.tanh(2.2 * np.sin(2 * np.pi * np.cumsum(46 + 130 * np.exp(-u / .03)) / R) * np.exp(-u / .13))
def clap(): return sum(np.pad(noise(.16, .035, 2), (int(k * R), 1440 - int(k * R))) for k in (0, .012, .024))
def beat_bgm(roots, riff, inst, root=48, g=.5, bars=16, drop=()):      # riff: [(拍, 半音, 長さ)] を2小節でくり返す。drop の小節は太鼓を抜く
    o = np.zeros(N); bar = END / bars; b4 = bar / 4; hz = lambda m: 440 * 2 ** ((m - 69) / 12); K, C = kick(), clap()
    for b in range(bars):
        t0, r = b * bar, root + roots[b % len(roots)]
        for k in (0, .75, 1.5, 2.5, 3.25): add(o, t0 + k * b4, np.tanh(1.8 * tone(hz(r - 12), .42, .18, ((1, 1), (2, .45), (3, .2)))), .24, True)
        for k in range(8): add(o, t0 + k * b4 / 2, noise(.04, .010 if k % 2 else .006), .07 if k % 2 else .035, True)
        if b in drop: continue
        for k in (0, 1.5, 2.5): add(o, t0 + k * b4, K, .5, True)
        for k in (1, 3): add(o, t0 + k * b4, C, .13, True)
        for h in (3, 7, 10): add(o, t0 + .5 * b4, tone(hz(r + 12 + h), .3, .09, ((1, 1), (2, .3))), .05, True); add(o, t0 + 2.5 * b4, tone(hz(r + 12 + h), .3, .09, ((1, 1), (2, .3))), .05, True)
    for b in range(0, bars, 2):
        for k, m, d in riff: add(o, b * bar + k * b4, inst(hz(root + 24 + m), d * b4), g, True)
    return o
exec(open(f"{V}/sound.py").read()); sound(); voice = np.zeros(N); bgm = MUSIC() if callable(MUSIC) else music(*MUSIC)
for i, s in enumerate(S):
    w = wave.open(f"{W}/t{i}.wav"); x = np.frombuffer(w.readframes(w.getnframes()), np.int16) / 32768
    x = np.interp(np.arange(int(len(x) * R / w.getframerate())) / R, np.arange(len(x)) / w.getframerate(), x); add(voice, s, x * .13 / np.sqrt(np.mean(x[np.abs(x) > .01] ** 2)))
k = np.ones(int(.15 * R)) / int(.15 * R); duck = 1 - .55 * np.clip(np.convolve(np.abs(voice), k, "same") * 25, 0, 1)
m = np.tanh((voice * 1.15 + sfx * .42 * (.55 + .45 * duck) + bgm * .4 * duck) * 1.1)
with wave.open(f"{W}/mix.wav", "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(R); w.writeframes((m * 32000).astype(np.int16).tobytes())
