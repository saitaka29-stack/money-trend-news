# 05以降の共通の効果音と曲。direct.py の中で exec して使う（overlay.py の add, tone, noise などが前提）
PEN5 = [523, 587, 659, 784, 880, 1047, 1175, 1319, 1568, 1760, 2093]
def hold(t, a, b): return a <= t < b
def s_coin(t, f=1568, g=.26): add(sfx, t, tone(f * 1.5, .05, .03, BELL), g * .7); add(sfx, t + .055, tone(f * 2, .5, .13, ((1, 1), (2.01, .35), (3.9, .15))), g)
def s_scratch(t, g=.5): n = int(.32 * R); u = np.arange(n) / n; add(sfx, t, (np.sin(2 * np.pi * np.cumsum(1500 * (1 - u) ** 2 * (1 + .5 * np.sin(u * 40)) + 90) / R) * .5 + np.convolve(rng.standard_normal(n), np.ones(9) / 9, "same")) * (1 - u), g)
def s_boing(t, g=.3, f=210): n = int(.4 * R); u = np.arange(n) / R; add(sfx, t, np.sin(2 * np.pi * np.cumsum(f + 130 * np.exp(-u * 9) * np.sin(2 * np.pi * 14 * u)) / R) * np.exp(-u * 8), g)
def s_riser(t0, t1, g=.25): n = int((t1 - t0) * R); u = np.arange(n) / n; add(sfx, t0, (np.sin(2 * np.pi * np.cumsum(180 * 5 ** u) / R) * .35 + np.diff(rng.standard_normal(n), prepend=0) * .22) * u ** 2, g)
def s_reg(t, g=.22): add(sfx, t, noise(.07, .02), g); add(sfx, t + .09, tone(2349, 1.1, .3, BELL), g); add(sfx, t + .09, tone(2960, 1.1, .28, BELL), g * .7)
def s_boom(t, g=.9): n = int(.8 * R); u = np.arange(n) / R; add(sfx, t, np.sin(2 * np.pi * np.cumsum(48 + 110 * np.exp(-u * 22)) / R) * np.exp(-u * 5.5), g); add(sfx, t, noise(.5, .12, 3), g * .25)
def s_drip(t, f=700, g=.35): n = int(.16 * R); u = np.arange(n) / n; add(sfx, t, np.sin(2 * np.pi * np.cumsum(f * (.75 + 1.5 * u ** 2)) / R) * np.exp(-u * 4.5) * np.minimum(1, u * 30), g)
def s_splash(t, g=.8):      # ぽちゃん！
    s_drip(t, 330, g); s_drip(t + .09, 620, g * .7); s_drip(t + .2, 880, g * .35); n = int(.5 * R); add(sfx, t, np.convolve(rng.standard_normal(n), np.ones(7) / 7, "same") * np.exp(-np.arange(n) / R * 11), g * .5)
def s_bub(t, k=5, g=.14): [s_drip(t + i * .07 + rng.uniform(0, .03), rng.uniform(500, 1100), g) for i in range(k)]
def soft(d, k): return np.convolve(rng.standard_normal(int(d * R)), np.ones(k) / k, "same") * math.sqrt(k)
def bed(a, b, k, g, fade=.12):      # 水中・雨・電車などの「場所の音」
    x = soft(b - a, k); n = len(x); f = int(fade * R); e = np.ones(n); e[:f] = np.linspace(0, 1, f); e[-f:] = np.linspace(1, 0, f); add(sfx, a, x * e, g)
def roll(a, b, g=.1, n=26):      # 数字が増える音
    for k in range(n): u = k / n; add(sfx, a + (b - a) * u, tone(PEN5[int(u * 10.9)] * 2, .25, .06, BELL), g * (1 + u))
def cuts(ts, g=.42): [s_whoosh(t - .25, g, .4) for t in ts]
def groove(CH, MEL, ARP, kick, clap, bass, start, stops, quiet, lead=((1, 1), (3, .18), (5.4, .08)), swing=0., bars=16):
    """start までと quiet の区間は主旋律だけ。stops の区間は無音（答えの直前のため）"""
    bar = END / bars; q = bar / 8; mid = lambda m: 440 * 2 ** ((m - 69) / 12); off = start % bar; box_, beat = np.zeros(N), np.zeros(N)
    for b in range(bars):
        c = CH[b % len(CH)]
        for k in range(8):
            t = (off + b * bar + (k + (swing if k % 2 else 0)) * q) % END
            if MEL[k] is not None: add(box_, t, tone(mid(c[MEL[k]] + 24), .9, .22, lead), .13, True)
            if ARP[k] is not None: add(beat, t, tone(mid(c[ARP[k]] + 12), .4, .1, MAR), .17, True)
            add(beat, t, noise(.05, .012), .05 if k % 2 else .03, True)
            if k in bass: add(beat, t, tone(mid(c[0] - 24), .42, .17, ((1, 1), (2, .5), (3, .25))), .34, True)
            if k in kick: n = int(.22 * R); u = np.arange(n) / R; add(beat, t, np.sin(2 * np.pi * np.cumsum(50 + 100 * np.exp(-u * 35)) / R) * np.exp(-u * 16), .5, True)
            if k in clap: add(beat, t, noise(.16, .045, 2), .2, True)
            if k in (1, 4): [add(beat, t, tone(mid(m), .3, .09, ((1, 1), (2, .3))), .05, True) for m in c]
    ts = np.arange(N) / R; g = np.ones(N); sl = np.zeros(N); g[:int(start * R)] = 0; sl[:int(start * R)] = 1
    for a, b in quiet: g[int(a * R):int(b * R)] = 0; sl[int(a * R):int(b * R)] = 1
    for a, b in stops: g[int(a * R):int(b * R)] = 0; sl[int(a * R):int(b * R)] = 0
    s_ = lambda x: np.convolve(np.pad(x, 480, "wrap"), np.ones(480) / 480, "same")[480:-480]
    return beat * s_(g) * 1.15 + box_ * (.9 * s_(sl) + .45 * s_(g))
def bignum(im, t, a, b, top, fmt, last, size, note):
    """数字が増えて、b で決まる"""
    q = min(1, (t - a) / (b - a)); k = 1 + .16 * max(0, 1 - abs(t - b - .06) / .12)
    text(im, (540, 235), top, 78); text(im, (540, 390), f"[{last if q >= 1 else fmt(q)}]", size, k); text(im, (540, 1497), note, 36, 1, WH, 6)
