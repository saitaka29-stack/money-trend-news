# ノリのいい自作ビートと、漫画用の効果音。sound.py の先頭で exec して使う（mix.py の add / tone / nz などを利用）
def saw(f, d, n=9): t = np.arange(int(d * R)) / R; return sum(np.sin(2 * np.pi * f * k * t) / k for k in range(1, n))
def cow(f, d=.28):   # カウベル（フォンク風のメロディ）
    t = np.arange(int(d * R)) / R; x = sum(np.sign(np.sin(2 * np.pi * f * k * t)) * g for k, g in ((1, .5), (1.48, .35))); return low(np.tanh(x * 1.5), 5) * env(len(t), .1)
def pluck(f, d=.4): return tone(f, d, .11, ((1, 1), (2, .45), (3, .3), (4, .1)))
def mbox(f, d=.9): return tone(f, d, .28, ((1, 1), (3, .25), (5.4, .2)))
def kick(): n = int(.32 * R); q = 46 + 150 * np.exp(-np.arange(n) / R / .025); return np.tanh(np.sin(2 * np.pi * np.cumsum(q) / R) * 2.2) * env(n, .13)
def clap(): x = np.zeros(int(.25 * R)); [x.__setitem__(slice(int(o * R), None), x[int(o * R):] + nz(.25, g, 3)[:len(x) - int(o * R)]) for o, g in ((0, .012), (.012, .012), (.026, .07))]; return x
def sub808(f, d): n = int(d * R); q = f * (1 + .5 * np.exp(-np.arange(n) / R / .02)); return np.tanh(np.sin(2 * np.pi * np.cumsum(q) / R) * 2.6) * env(n, d * .7) * np.minimum(1, (d - np.arange(n) / R) / .03)
def beat(bpm, bass, lead, voice_, kicks=(0, 6, 10), claps=(4, 12), g=1., drop=0., lg=.2, swing=0.):
    """16分音符16個で1小節。bass=[小節ごとの根音], lead=[小節ごとの16音（Noneは休み）]。dropまではメロディとハットだけ"""
    e = 60 / bpm / 4; k, c = kick(), clap(); stop = END - .95; b = 0
    while b * 16 * e < stop:
        for i in range(16):
            t = (b * 16 + i + (swing if i % 2 else 0)) * e
            if t >= stop: break
            on = t >= drop - .01; m = lead[b % len(lead)][i]
            if m is not None: add(bgm, t, voice_(mid(m)), lg * g)
            if i % 2 == 0 or (b % 2 and i > 12): add(bgm, t, nz(.05, .011), .07 * g * (1.4 if i % 4 == 2 else .8))
            if on and i in kicks: add(bgm, t, k, .5 * g); add(bgm, t, sub808(mid(bass[b % len(bass)]), e * 4.5), .26 * g)
            if on and i in claps: add(bgm, t, c, .2 * g)
        b += 1
    add(bgm, stop + .05, k, .55 * g); add(bgm, stop + .05, sub808(mid(bass[0]), .85), .32 * g); [add(bgm, stop + .05, voice_(mid(m)), lg * g) for m in (bass[0] + 24, bass[0] + 36)]
def rise(t, d=.5, g=.3): n = int(d * R); q = np.geomspace(220, 1500, n); add(sfx, t - d, (np.sin(2 * np.pi * np.cumsum(q) / R) * .3 + low(rng.standard_normal(n), 6)) * (np.arange(n) / n) ** 2.5, g)
def drop(t, g=.9): boom(t, g); add(sfx, t, nz(.9, .25, 2), g * .28)
def ching(t, g=.3): tick(t, g, 2600); [add(sfx, t + .07 + i * .035, tone(f, .8, .22, ((1, 1), (2.76, .4), (4.1, .2))), g * .7) for i, f in enumerate((1976, 2637, 3322))]
def scratch(t, g=.35): n = int(.28 * R); q = 900 + 700 * np.sin(np.linspace(0, 9, n)); add(sfx, t, (np.sin(2 * np.pi * np.cumsum(q) / R) * .5 + low(rng.standard_normal(n), 4)) * np.sin(np.pi * np.arange(n) / n) ** .5, g)
def boing(t, f=180, g=.35): n = int(.45 * R); x = np.arange(n) / R; q = f * (1 + .5 * np.exp(-x * 5) * np.sin(2 * np.pi * 11 * x)) * (1 + x); add(sfx, t, np.sin(2 * np.pi * np.cumsum(q) / R) * env(n, .16), g)
def wah(t, ns=(58, 57, 56, 55), g=.16, e=.2):   # がっかりのラッパ
    for i, m in enumerate(ns): d = e * (3 if i == len(ns) - 1 else 1); x = low(saw(mid(m), d), 14); u = np.arange(len(x)) / R; add(sfx, t + i * e, x * np.minimum(1, u / .02) * np.minimum(1, (d - u) / .05) * (1 + .25 * np.sin(2 * np.pi * 6 * u)), g)
def ghostS(t, d=1.1, f=620, g=.16): n = int(d * R); x = np.arange(n) / R; q = f * (1 + .35 * np.sin(np.pi * x / d)) * (1 + .03 * np.sin(2 * np.pi * 6 * x)); add(sfx, t, np.sin(2 * np.pi * np.cumsum(q) / R) * np.sin(np.pi * x / d), g)
def shimmer(t, g=.12, n=9): [add(sfx, t + i * .055, tone(1800 * 2 ** (rng.integers(0, 12) / 12), .5, .14, BELLS), g) for i in range(n)]
BELLS = ((1, 1), (2.76, .4), (5.4, .15))
def quiet(t, d=.3): mute(max(0, t - d), t)   # オチの直前だけ曲を止める
