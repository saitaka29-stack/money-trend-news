# 鉄板のジュー音：字幕・ラベル・効果音。ジューの大きさを、鉄板の近さに合わせて変える
P = json.load(open(f"{W}/phrases.json")); C = 1640
def cap(i, a, b, lines, y=C):
    e = P[i][b + 1][0] if b + 1 < len(P[i]) else D[i] + .25
    return (i, P[i][a][0] / D[i], e / D[i], y, lines)
def at(i, j): return S[i] + P[i][j][0]
CAP = [cap(0, 0, 0, ["[この音]が鳴ると"]), cap(0, 1, 2, ["なぜか", "[注文が増える]！"]),
    cap(1, 0, 1, ["主役は、熱い鉄板の", "[肉料理]"]), cap(1, 2, 2, ["その名も", "[ファヒータ]"]),
    cap(2, 0, 1, ["1980年代", "[アメリカのホテル]で"]), cap(2, 2, 2, ["[大人気]に"]),
    cap(3, 0, 0, ["1皿が", "[客席を通る]と"]), cap(3, 1, 2, ["音と煙で", "[みんなが振り向く]"]),
    cap(4, 0, 1, ["すると", "「[あれをください]」"]), cap(4, 2, 3, ["[注文が続いた]", "と言われています"]),
    cap(5, 0, 1, ["料理人は、最初の", "[1皿が出る]と"]), cap(5, 2, 2, ["[次の鉄板]を", "温め始めたそう"]),
    cap(6, 0, 1, ["一番効く広告は", "チラシではなく"]), cap(6, 2, 2, ["[目の前を通る]", "[1皿]です"])]
SDUCK = .35
MUSIC = ([(60, 64, 67, 72), (65, 69, 72, 77), (67, 71, 74, 79), (60, 64, 67, 72)], [0, None, 1, 2, None, 3, 2, 1], 0)
GAIN = [(0, 0), (S[0] - .1, 0), (S[0] + .4, .8), (END - 1.2, .8), (END - .5, 0), (END, 0)]
def draw(im, t):
    if t < S[1] - .15:
        k = 1 + .035 * math.sin(t * 16); dx = 5 * math.sin(t * 47); text(im, (540 + dx, 200), "[ジュワーッ!]", 165, k)
        if t > S[0] + .05: text(im, (540, 355), "これ、広告です", 100, pop(t, S[0] + .05))
    elif t < at(1, 2): text(im, (540, 230), "[何の料理?]", 130, pop(t, S[1] - .15))
    elif t < EV["cut"]: text(im, (540, 230), "[ファヒータ]", 150, pop(t, at(1, 2)))
    if EV["cut"] + .3 < t < EV["go"]: tag(im, (540, 250), "1980年代・ホテルのお店", 62, pop(t, EV["cut"] + .3), RE)
    if EV["go"] < t < EV["arr"]: q = (t - EV["go"]) / (EV["arr"] - EV["go"]); text(im, (540 + 4 * math.sin(t * 47), 230), "[ジュー…]", 70 + 90 * q)
    if EV["kit"] + .2 < t < EV["fire"][0] - .95: text(im, (540, 230), "そのころ厨房では", 100, pop(t, EV["kit"] + .2))
    o = [x for x in EV["order"] if x <= t]
    if o and t < EV["kit"]: text(im, (540, 230), f"[注文 {len(o)}皿!]", 140, 1 + .18 * max(0, 1 - (t - o[-1]) / .18))
    if EV["fire"][0] - .9 < t < EV["back"]: k = pop(t, EV["fire"][0] - .9); text(im, (540, 230), "[もう準備!]", 140, k)
    if EV["hit"] < t < END - .55: text(im, (540, 230), "[これが広告!]", 145, pop(t, EV["hit"]))
def bp(x, lo, hi):                                       # 周波数で音をしぼる
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / R); return np.fft.irfft(X / (1 + (lo / np.maximum(f, 1)) ** 4) / (1 + (f / hi) ** 4), len(x))
def coin(t, g=.1): add(sfx, t, tone(1976, .1, .05), g); add(sfx, t + .07, tone(2637, .4, .12, ((1, 1), (2.01, .3))), g)
def bell(t, g=.3): add(sfx, t, tone(2093, .9, .28, ((1, 1), (2.4, .4), (4.1, .2))), g)
def sizzle(keys):
    """ジュー：細かくゆれる高い音＋パチパチ。keys=[(秒, 大きさ)]"""
    n = N; t = np.arange(n) / R; a = bp(rng.standard_normal(n), 1700, 6000); a /= a.std()
    w = bp(rng.standard_normal(n), 3, 28); w /= w.std(); low = bp(rng.standard_normal(n), 500, 1800); low /= low.std()
    x = a * np.clip(1 + .38 * w, .25, 2.2) * .17 + low * np.clip(1 + .5 * np.roll(w, 999), .2, 2) * .05
    for _ in range(int(END * 60)):                       # 油がはねる音（音程を感じない短いパチッ）
        m = int(rng.uniform(.001, .006) * R); i = int(rng.uniform(0, n - m)); q = int(rng.integers(3, 9))
        x[i:i + m] += np.convolve(rng.standard_normal(m), np.ones(q) / q, "same") * np.exp(-np.arange(m) / m * 5) * rng.exponential(.5)
    return x * np.interp(t, *zip(*keys))
def sound():
    g = EV["go"]; ar = EV["arr"]; f0 = EV["fire"]; bk = EV["back"]
    keys_ = [(0, 1.25), (S[0] - .2, 1.25), (S[0] + .1, .45), (EV["cut"] - .05, .42), (EV["cut"] + .1, .12), (g, .16), (ar, .75), (ar + .6, .35), (EV["kit"] - .05, .3), (EV["kit"] + .05, .05)]
    for k, a in enumerate(f0): keys_ += [(a, .1 + k * .07), (a + .04, .5 + k * .07), (a + .2, .17 + k * .07)]
    keys_ += [(bk - .05, .45), (bk + .1, .3), (EV["hit"] - .05, .32), (EV["hit"] + .1, .8), (S[6] + D[6], .5), (END - .35, 1.15), (END, 1.25)]
    sfx[:] += sizzle(keys_)
    s_thud(.0, .7); s_pop(S[0] + .05, 420, .3); s_pop(at(0, 1), 560, .3); s_whoosh(S[1] - .2, .35, .7); s_tada(at(1, 2), .14)
    s_whoosh(EV["cut"] - .2, .5); [s_pop(g + (ar - g) * k / 4 + .2, 380 + 70 * k, .3) for k in range(4)]
    for k, o in enumerate(EV["order"]): bell(o, .2); s_pop(o, 400 + 55 * k, .3)
    s_whoosh(EV["kit"] - .15, .5)
    for k, a in enumerate(f0): s_whoosh(a - .05, .5, .3); s_pop(a, 300 + 60 * k, .25)
    s_whoosh(bk - .2, .5); [s_tick(bk + .15 + .06 * k, .25) for k in range(7)]
    s_thud(EV["hit"] + .4, .7); s_whoosh(EV["hit"], .7, .9); s_tada(EV["hit"] + .05, .15)
