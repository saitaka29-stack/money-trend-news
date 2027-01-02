# 無音のアルバム：字幕・ラベル・効果音。音の「ある／ない」の落差が主役
P = json.load(open(f"{W}/phrases.json")); C = 1610
def cap(i, a, b, lines, y=C):                            # i文目の a〜b 番目の句のあいだ出す字幕
    e = P[i][b + 1][0] if b + 1 < len(P[i]) else D[i] + .25
    return (i, P[i][a][0] / D[i], e / D[i], y, lines)
def at(i, j): return S[i] + P[i][j][0]
CAP = [cap(0, 0, 1, ["この曲、音が", "[1秒も鳴りません]"]), cap(0, 2, 3, ["なのに", "[約200万円]稼ぎました"]),
    cap(1, 0, 1, ["2014年", "アメリカのバンドが"]), cap(1, 2, 2, ["[無音のアルバム]を", "配信"]),
    cap(2, 0, 1, ["ファンへの", "[お願いは1つ]"]), cap(2, 2, 3, ["「寝ている間に", "[ずっと再生してね]」"]),
    cap(3, 0, 1, ["実は", "[30秒]流れると"]), cap(3, 2, 3, ["1回の再生として", "[お金が入る]仕組み"]),
    cap(4, 0, 1, ["だから曲の長さは", "どれも[30秒ちょっと]"], 1670), cap(4, 2, 3, ["一晩中", "[回り続けました]"], 1670),
    cap(5, 0, 0, ["約7週間で", "[配信ストップ]"]), cap(5, 1, 2, ["そのお金で", "[無料ライブ]！"]),
    cap(6, 0, 1, ["見ていたのは", "曲ではなく[ルール]"]), cap(6, 2, 3, ["お金は[仕組みを]", "[読んだ人]に集まる"])]
MUSIC = ([(60, 64, 67, 72), (57, 60, 64, 69), (65, 69, 72, 77), (55, 59, 62, 67)], [0, 2, 1, 3, 0, 2, 1, 3], 4)
ST_, LV = EV["stop"], EV["live"]
GAIN = [(0, 0), (S[3] - .3, 0), (S[3] + .3, .55), (S[4], .8), (EV["ban"] - .02, .85), (EV["ban"], 0), (END, 0)]   # 前半は本当にBGMなし
def draw(im, t):
    if t < ST_: k = 1 + .05 * math.sin(t * 14); text(im, (540, 215), "この演奏", 120, k); text(im, (540, 370), "[よく聞いて!]", 130, k)
    elif t < S[0] + P[0][2][0]:
        text(im, (540, 215), "音、", 110, pop(t, ST_)); text(im, (540, 380), "[0秒]", 210, pop(t, ST_, .15))
    elif t < S[1] - .1: k = pop(t, at(0, 2)) * (1 + .03 * math.sin(t * 9)); text(im, (540, 215), "なのに", 110, k); text(im, (540, 380), "[200万円!?]", 170, k)
    if EV["cut1"] < t < S[3] - .1:
        x, y = anchor("head", t); u = (t - EV["cut1"]) % 2.4
        for j in range(3):
            if u > j * .45: text(im, (x - 190 - j * 75, y - 110 - j * 80 - 10 * math.sin(t * 3 + j)), "Z", 64 + j * 22, pop(t - u, t - 2 * u + j * .45) if 0 else 1)
    dg = EV["ding"]
    if S[3] - .1 <= t < EV["wide"]:
        x, y = anchor("ptop", t); v = min(30, int(30 * (t - S[3] + .1) / (dg[0] - S[3] + .1)))
        if t < dg[0] + .35: text(im, (540, 250), f"[{v}秒]", 190, 1 if v < 30 else 1 + .15 * max(0, 1 - (t - dg[0]) / .3))
        else: k = pop(t, dg[0] + .35); text(im, (540, 215), "30秒で", 110, k); text(im, (540, 370), "[チャリン!]", 150, k)
    if S[4] + .9 < t < S[5] - .15:
        q = min(1, (t - S[4] - .9) / (S[5] - S[4] - 1.6)); text(im, (540, 215), "※約", 50, stroke=8) if 0 else None
        text(im, (540, 260), f"[約{int(200 * q)}万円]", 160, 1 + .02 * math.sin(t * 20) * (q < 1)); text(im, (540, 385), "※当時の為替での目安", 38, stroke=6)
    if EV["ban"] < t < LV - .05: text(im, (540, 270), "[配信ストップ!]", 125, pop(t, EV["ban"], .15))
    if at(6, 0) + .1 < t < at(6, 2): k = pop(t, at(6, 0) + .1); tag(im, (540, 250), "30秒で1再生、というルール", 56, k, RE)

def kick(t, g=.9):
    n = int(.28 * R); q = 48 + 130 * np.exp(-np.arange(n) / R / .03); add(sfx, t, np.sin(2 * np.pi * np.cumsum(q) / R) * env(n, .09), g)
def snare(t, g=.45): add(sfx, t, noise(.18, .05) + .6 * tone(190, .18, .05), g)
def hat(t, g=.12): add(sfx, t, noise(.05, .012), g)
def pluck(f, d, g):                                      # ギター：弦をはじく音（Karplus-Strong）
    n = int(d * R); m = int(R / f); b = rng.uniform(-1, 1, m); y = np.zeros(n)
    for k in range(0, n, m): z = b[:min(m, n - k)]; y[k:k + len(z)] = z; b = .498 * (b + np.roll(b, 1))
    return y * np.minimum(1, (n - np.arange(n)) / 400) * g
def bass(f, d, g): return tone(f, d, .22, ((1, 1), (2, .6), (3, .3), (4, .12))) * g
def key(f, d, g): return tone(f, d, .18, ((1, 1), (2, .35), (4, .3), (7, .06))) * g
def band(a, b, g0=1):
    """自作のファンク演奏。絵の動き（1秒に2.2拍）に合わせる。終わり(END)から数えて拍をそろえる"""
    step = 1 / 2.2 / 4; hz = lambda m: 440 * 2 ** ((m - 69) / 12); n0 = math.ceil((a - END) / step); n1 = math.ceil((b - END) / step)
    for n in range(n0, n1):
        t = END + n * step; 
        if t < 0: continue
        s = n % 16; ch = [(57, 60, 64, 67), (62, 66, 69, 72)][(n // 16) % 2]
        if s in (0, 3, 6, 8, 11): kick(t, .85 * g0)
        if s in (4, 12): snare(t, .5 * g0)
        hat(t, (.16 if s % 2 == 0 else .08) * g0)
        if s in (0, 3, 6, 7, 10, 12, 14): add(sfx, t, bass(hz(ch[0] - 24 + (12 if s in (7, 14) else 0)), .25, .75), g0)
        if s in (2, 5, 8, 10, 13, 15): [add(sfx, t, pluck(hz(m + 12), .16, .2), g0) for m in ch[1:]]
        if s in (0, 6, 12): [add(sfx, t, key(hz(m + 12), .4, .17), g0) for m in ch]
def coin(t, g=.2): add(sfx, t, tone(1976, .12, .05, ((1, 1), (2.02, .3))), g); add(sfx, t + .07, tone(2637, .6, .16, ((1, 1), (2.01, .35), (3.03, .12))), g)
def scratch(t):                                         # レコードを止めたような「キュッ、プツッ」
    n = int(.2 * R); q = np.geomspace(1500, 140, n); add(sfx, t, (np.sin(2 * np.pi * np.cumsum(q) / R) * .5 + .5 * np.convolve(rng.standard_normal(n), np.ones(6) / 6, "same")) * np.hanning(n), .9)
def cheer(a, d, g):
    n = int(d * R); x = np.convolve(rng.standard_normal(n), np.ones(14) / 14, "same"); x = x - np.convolve(x, np.ones(90) / 90, "same")
    add(sfx, a, x * np.minimum(1, np.arange(n) / R / .25) * np.minimum(1, (n - np.arange(n)) / R / .8) * (1 + .3 * np.sin(np.arange(n) / R * 23)), g)
def sound():
    band(0, ST_); sfx[int(ST_ * R):] = 0; scratch(ST_ - .2)
    for k in range(9): coin(at(0, 2) + .1 + k * .13, .13 if k else .24)
    s_whoosh(EV["phone"] - .05, .35, .4); s_thud(EV["phone"] + .32, .5)
    s_whoosh(EV["cut1"] - .15, .25, .4)
    n0 = int(S[3] - .1); dg = EV["ding"]
    for k in range(12): s_tick(S[3] - .1 + (dg[0] - S[3] + .1) * k / 12, .2)
    for i, d in enumerate(dg):
        if d < S[4]: coin(d, .34)
        elif d < S[5] - .2: [coin(d + .07 * k + .35, .085) for k in range(5)]
    s_whoosh(EV["wide"], .4, 1.1)
    scratch(EV["ban"] - .1); s_thud(EV["ban"] + .1, .9); s_ng(EV["ban"] + .12, .32)
    g = len(sfx); keep = sfx.copy(); band(LV, END, .62); cheer(LV, S[6] - LV + 1.2, .9); s_tada(LV + .1, .12)
    for k in range(10): coin(S[6] + D[6] * .5 + .35 + k * .12, .07)
    w = int(.45 * R); sfx[-w:] *= np.linspace(1, 1.6, w)   # 最後は冒頭の演奏へつながるよう持ち上げる
