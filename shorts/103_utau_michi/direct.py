# 歌う道路：字幕・ラベル・曲（common/overlay.py から読み込まれる）
from song import MEL, CHORDS, BAR, E8
C = 1640
CAP = [(0, 0, .7, C, ["この道路、", "[車で走ると]"]), (0, .7, 1.15, C, ["[歌うんです]"]),
    (1, 0, .47, C, ["スピーカーは", "[どこにもありません]"]), (1, .47, 1.05, C, ["正体は、道にほった", "[みぞ]"]),
    (2, 0, .49, C, ["みぞの間が[せまい]と", "[高い音]"]), (2, .49, 1.06, C, ["[広い]と", "[低い音]が鳴ります"]),
    (3, 0, .36, C, ["思いついたのは"]), (3, .36, 1.07, C, ["北海道の建設会社の", "[社長さん]"]),
    (4, 0, .38, C, ["[すべり止めのみぞ]を", "走ると"]), (4, .38, 1.06, C, ["[音が変わる]ことに", "気づいたんです"]),
    (5, 0, .34, C, ["[うるさいはず]の音が"]), (5, .34, .69, C, ["わざわざ", "[聞きに行きたい]"]), (5, .69, 1.14, C, ["[名物]になりました"]),
    (6, 0, .52, C, ["価値は、[見方を変える]", "と生まれる"]), (6, .52, 1.2, C, ["だから今日も、", "[道路は歌っています]"])]
MUSIC = (None,)

def draw(im, t):
    if t < S[1] - .2 or t > END - .45:
        u = t if t < 20 else t - END; k = 1 + .035 * abs(math.sin(math.pi * u / E8 / 2))
        text(im, (540, 230), "スピーカーなし!?", 104, k); text(im, (540, 395), "[歌う道路]", 190, k)
    if S[1] + .7 < t < S[1] + 1.95:
        k = pop(t, S[1] + .7); d = ImageDraw.Draw(im)
        for x in (118, 962):
            for w, c in ((44, WH), (28, RE)):
                h = 95 * k; d.line((x - h, 960 - h, x + h, 960 + h), c, w); d.line((x - h, 960 + h, x + h, 960 - h), c, w)
    if EV["dig"] + .75 < t < S[2] - .2: x, y = anchor("groove", t); tag(im, (x + 190, y + 130), "みぞ", 70, pop(t, EV["dig"] + .75), "#FF3D7F")
    if EV["cut1"] + .1 < t < EV["cut2"]:
        text(im, (540, 250), "せまい → [高い音]", 88, pop(t, S[2] + .1))
        if t > EV["lo"]: text(im, (540, 860), "広い → [低い音]", 88, pop(t, EV["lo"]))
        text(im, (540, 90), "※しくみを簡単にしたイメージです", 34, stroke=5)
    if S[3] + 1.1 < t < S[4] - .1: tag(im, (540, 300), "北海道", 110, pop(t, S[3] + 1.1), "#1B6FE0")
    if EV["aha"] < t < S[5] - .15: text(im, (540, 290), "[ひらめいた!]", 140, pop(t, EV["aha"]))
    if S[5] + .1 < t < EV["mei"] - .5:
        r = math.sin(t * 60) * 7; text(im, (540 + r, 300 - r), "ガタガタ…", 130, pop(t, S[5] + .1), "#C8CCD8")
    if EV["tag"] <= t < EV["bye"] - .1: text(im, (540, 290), "[名物に!]", 170, pop(t, EV["tag"]) * (1 + .03 * abs(math.sin(math.pi * t / E8 / 2))))

# ---------- 曲（自作・128BPM） ----------
hz = lambda m: 440 * 2 ** ((m - 69) / 12)
def lowpass(x, k): return np.convolve(x, np.ones(k) / k, "same")
def road(f, d, g=1.):
    """タイヤが溝を踏む音：ブザーのような波＋ゴロゴロした雑音"""
    n = int(d * R); t = np.arange(n) / R; ph = 2 * np.pi * np.cumsum(f * (1 + .006 * np.sin(2 * np.pi * 6 * t))) / R
    x = sum(np.sin(k * ph) / k ** 1.05 for k in range(1, 9)); grit = lowpass(rng.standard_normal(n), 5) * (.5 + .5 * np.sin(ph)) * .9
    e = np.minimum(1, np.arange(n) / 250) * np.minimum(1, (n - np.arange(n)) / 1800) * np.exp(-t * 2.2)
    return np.tanh((x + grit) * .9) * e * g
def gate(pts):
    """[(時刻, 音量)] をなめらかにつなぐ"""
    return np.interp(np.arange(N) / R, [p[0] for p in pts], [p[1] for p in pts])
def music(_):
    ld, dr, bs, ch = (np.zeros(N) for _ in range(4)); m0, cut1, cut2 = EV["mei"], EV["cut1"], EV["cut2"]
    kick = np.sin(2 * np.pi * np.cumsum(45 + 130 * np.exp(-np.arange(int(.28 * R)) / R / .03)) / R) * env(int(.28 * R), .09)
    def clap():
        c = np.zeros(int(.2 * R))
        for o in (0, .011, .022): i = int(o * R); q = noise(.17, .035, 2); q = q[:len(c) - i]; c[i:i + len(q)] += q * .5
        return c
    for c in range(4):
        for i, m in enumerate(MEL):
            if m is None: continue
            t = (c * 32 + i) * E8; nx = next(k for k in range(1, 5) if MEL[(i + k) % 32] is not None)
            add(ld, t, road(hz(m - 12), E8 * nx * .95), .30, True); add(ld, t, tone(hz(m), .5, .13, MAR), .34, True); add(ld, t, tone(hz(m + 12), .3, .05, BELL), .07, True)
    for b in range(16):
        t0 = b * BAR; c = CHORDS[b % 4]
        for q in range(4): add(dr, t0 + q * 2 * E8, kick, .62, True); add(dr, t0 + (q * 2 + 1) * E8, noise(.07, .018), .07, True)
        for q in (1, 3): add(dr, t0 + q * 2 * E8, clap(), .5, True)
        for q in range(8):
            add(bs, t0 + q * E8, tone(hz(c[0] - 24 + (12 if q % 2 else 0)), .3, .1, ((1, 1), (2, .5), (3, .25), (4, .1))), .3 if q % 2 else .16, True)
        for q in (1, 3, 5, 7): [add(ch, t0 + q * E8, tone(hz(m + 12), .22, .06, ((1, 1), (2, .3), (3, .12))), .075, True) for m in c]
    hush = [(S[5] - .15, 1), (S[5] - .05, 0), (m0 - .06, 0), (m0 - .01, 1)]
    e0 = S[0] + D[0]
    lead = gate([(0, 1), (S[0] - .05, 1), (S[0] + .1, .5), (e0, .5), (e0 + .1, 1.15), (S[1] - .1, 1.15), (S[1] + .1, .42), (cut1 - .05, .42), (cut1, 0), (cut2, 0), (cut2 + .1, .4),
        (S[4] - .1, .4), (S[4] + .1, 0), (EV["aha"], 0), (EV["aha"] + .05, .6), (S[5] - .15, .6), (S[5] - .05, 0), (m0 - .06, 0), (m0 - .01, .8), (S[5] + D[5], .8), (S[5] + D[5] + .1, 1.15), (S[6] - .1, 1.15),
        (S[6] + .1, .5), (S[6] + D[6], .5), (S[6] + D[6] + .1, 1.0), (END, 1)])
    beat = gate([(0, 1), (S[1], 1), (S[1] + .2, .62), (S[5] - .15, .62)] + hush[1:] + [(S[6], 1), (S[6] + .2, .7), (S[6] + D[6], .7), (END - .8, 1), (END, 1)])
    return ld * lead * 1.45 + (dr * .9 + bs + ch) * beat * 1.1

def sound():
    s_whoosh(S[1] - .2, .4, .3); s_thud(S[1] - .02, .35); s_ng(S[1] + .7, .28); s_whoosh(S[1] + 1.25, .5, .5); s_whoosh(EV["dig"] - .1, .5, .7); s_pop(EV["dig"] + .75, 600, .35)
    for k in range(7): add(sfx, S[2] + .1 + k * .2, road(hz(81), .17), .22)           # せまい溝＝高い音
    for k in range(4): add(sfx, EV["lo"] + k * .5, road(hz(45), .44), .42)            # 広い溝＝低い音
    s_whoosh(EV["cut1"] - .1, .5, .35); s_whoosh(EV["cut2"] - .1, .5, .35); s_pop(S[3] + .25, 420); s_pop(S[3] + 1.1, 620, .35)
    # 走る速さで音の高さが変わる
    a, b = S[4] + .1, EV["aha"] - .1; n = int((b - a) * R); u = np.arange(n) / n; f = 150 * 2 ** (1.0 * np.sin(u * np.pi * 2.5) + .6 * u); ph = 2 * np.pi * np.cumsum(f) / R
    add(sfx, a, np.tanh(sum(np.sin(k * ph) / k for k in range(1, 8))) * np.minimum(1, np.minimum(np.arange(n), n - np.arange(n)) / 3000), .17)
    s_tada(EV["aha"], .2)
    # うるさい音 → 静けさ → ドロップ
    a, b = S[5] - .1, EV["mei"] - .45; n = int((b - a) * R); x = lowpass(rng.standard_normal(n), 30) * 4 * (.55 + .45 * np.sign(np.sin(2 * np.pi * 15 * np.arange(n) / R)))
    add(sfx, a, np.tanh(x) * np.minimum(1, np.minimum(np.arange(n), n - np.arange(n)) / 1500), .3)
    n = int(.5 * R); q = np.arange(n) / n; add(sfx, EV["mei"] - .5, np.diff(rng.standard_normal(n + 1)) * q ** 2, .28); s_thud(EV["mei"], .9); s_tada(EV["mei"] + .02, .17)
    s_pop(EV["tag"], 620, .35); s_whoosh(EV["bye"] - .1, .4, .9)
