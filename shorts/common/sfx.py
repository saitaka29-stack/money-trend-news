"""07〜09で使う音の部品。direct.py の先頭で exec して使う（overlay.py の tone/noise/add などが前提）。
quiet=[(開始,終了),...] を書くと、その間だけ曲が消える（オチの直前の「間」）。beat=[関数,...] は曲に混ぜる身近な音。"""
quiet = []
def swoop(f0, f1, d, dec=9, h=((1, 1), (2, .3))):
    n = int(d * R); q = np.geomspace(f0, f1, n); p = 2 * np.pi * np.cumsum(q) / R
    return sum(a * np.sin(k * p) for k, a in h) * np.minimum(1, np.arange(n) / 200) * np.minimum(1, (n - np.arange(n)) / 1200) * np.exp(-np.arange(n) / R / dec)
def clink(f=2300): return tone(f, .7, .16, ((1, 1), (1.52, .6), (2.31, .45), (3.9, .2))) + .35 * tone(f * .52, .7, .05) + .25 * noise(.7, .004)
def s_clink(t, g=.3, n=2):
    for k in range(n): add(sfx, t + (0, .075, .19)[k], clink((2300, 2750, 2050)[k]), g * (1, .7, .5)[k])
def crunch(k=0):
    x = np.zeros(int(.2 * R))
    for j in range(7): i = int((.004 + j * .014 + .006 * rng.random()) * R); y = noise(.05, .006, 3) * (1.3 - j * .13); x[i:i + len(y)] += y[:len(x) - i] * 1.6
    return x + .8 * tone(310 + 40 * k, .2, .022, ((1, 1), (2.3, .5)))
def s_crunch(t, g=.5, k=0): add(sfx, t, crunch(k), g)
def brass(m, d):
    f = 440 * 2 ** ((m - 69) / 12); n = int(d * R); t = np.arange(n) / R; return sum(np.sin(2 * np.pi * f * k * t + .03 * np.sin(34 * t) * k) / k ** 1.15 for k in range(1, 9)) * np.minimum(1, t / .025) * np.minimum(1, (d - t) / .06) * (.65 + .35 * np.exp(-t * 6))
def s_fanfare(t, g=.1):
    for a, ms, d in ((0, (67,), .12), (.14, (67,), .12), (.28, (67, 72), .13), (.43, (72, 76, 79, 84), .75)):
        for m in ms: add(sfx, t + a, brass(m, d), g / len(ms) ** .5)
def s_bell(t, d=.7, g=.12):
    n = int(d * R); x = np.arange(n) / R; e = (.55 + .45 * np.sign(np.sin(2 * np.pi * 21 * x))) * np.minimum(1, x / .01) * np.minimum(1, (d - x) / .05); add(sfx, t, sum(np.sin(2 * np.pi * f * x) * a for f, a in ((1180, 1), (1480, .8), (2950, .35))) * e, g)
def s_gulp(t, g=.5): [add(sfx, t + k * .19, swoop(330 - 30 * k, 150, .12), g) for k in range(3)]
def s_wave(t, d=2., g=.3):
    n = int(d * R); x = np.convolve(rng.standard_normal(n), np.ones(9) / 9, "same"); add(sfx, t, x * np.sin(np.pi * np.arange(n) / n) ** 2, g)
def s_drip(t, g=.3, f=900): add(sfx, t, swoop(f, f * 1.9, .07), g)
def s_boing(t, g=.4): add(sfx, t, swoop(180, 420, .1), g); add(sfx, t + .1, swoop(420, 240, .22, .1), g)
def mood(b):
    m = np.ones(N)
    for a, z in quiet: i, j = int(a * R), int(z * R); m[i:j] = 0
    k = int(.05 * R); return b * np.convolve(m, np.ones(k) / k, "same")
def groove(b, hits, bars=16):
    """hits = [(小節の中の位置0-8, 音, 大きさ), ...] を全小節にくり返す"""
    bar = END / bars
    for q in range(bars):
        for e, x, g in hits: add(b, q * bar + e * bar / 8, x, g, True)
    return b
def shown(t, a, b): return a <= t < b
