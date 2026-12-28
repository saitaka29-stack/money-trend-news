# コイン：字幕・ラベル・効果音（日本語・英語共通。言語は 作業フォルダ/marks.json の lang）
LANG = json.load(open(f"{W}/marks.json"))["lang"]; JA = LANG == "ja"; C = 1500
if JA: CAP = [(0, .36, 1.06, C, ["実は、[泥棒対策]", "だったんです"]),
    (1, 0, 1.08, C, ["昔のコインは", "[本物の金や銀]"]),
    (2, 0, .6, 1650, ["だから、ふちを", "少し[削って]"]), (2, .6, 1.07, 1650, ["[粉を集める人]が", "いました"]),
    (3, 0, .39, C, ["削ったコインは"]), (3, .39, 1.07, C, ["[そのままの値段]で", "使ってしまう"]),
    (4, 0, .57, C, ["そこで、ふちに", "[ギザギザ]を"]), (4, .57, 1.07, C, ["削れば、", "[すぐにバレます]"]),
    (5, 0, .45, C, ["「やめて」と", "言うより"]), (5, .45, 1.08, C, ["[すぐバレる仕組み]", "にする"]),
    (6, 0, .46, C, ["ルールより、", "[仕組みが強い]"]), (6, .46, 1.1, C, ["だから今日も、", "コインは[ギザギザ]です"])]
else: CAP = [(0, .62, 1.06, C, ["Blame the", "[THIEVES]"]),
    (1, 0, .36, C, ["Centuries ago"]), (1, .36, 1.08, C, ["coins were", "[real gold & silver]"]),
    (2, 0, .62, 1650, ["So people [shaved]", "a little off the edge"]), (2, .62, 1.07, 1650, ["and [kept the dust]"]),
    (3, 0, .55, C, ["Then they spent", "the [smaller] coin"]), (3, .55, 1.09, C, ["at [FULL value]"]),
    (4, 0, .21, C, ["The fix?"]), (4, .21, .47, C, ["[RIDGES.]"]), (4, .47, 1.07, C, ["Shave the edge...", "[everyone can see it]"]),
    (5, 0, .55, C, ["Don't just tell people", "not to cheat"]), (5, .55, 1.08, C, ["Make cheating", "[OBVIOUS]"]),
    (6, 0, .5, C, ["[Good systems]", "beat strict rules"]), (6, .5, 1.1, C, ["And your coins still", "[wear their ridges]"])]
L = dict(real="本物の金", dust="金の粉", full="金貨1枚分!", was="もとの大きさ", bust="バレた!", no="「やめて」", note="※昔のヨーロッパの金貨・銀貨の話です") if JA else \
    dict(real="REAL GOLD", dust="GOLD DUST", full="FULL VALUE!", was="ORIGINAL SIZE", bust="BUSTED!", no="PLEASE DON'T", note="*Precious-metal coins in Europe, centuries ago")
MUSIC = ([(57, 60, 64, 69), (62, 65, 69, 74), (64, 68, 71, 76), (57, 60, 64, 69)], [0, None, 1, None, 2, 1, None, 3], 0)   # 短調＝泥棒の足音
def ring(im, xy, r, k, col=RE):
    d = ImageDraw.Draw(im); r = r * k
    if r > 12:
        for w, c in ((22, DK), (13, col)): d.ellipse((xy[0] - r - w / 2, xy[1] - r - w / 2, xy[0] + r + w / 2, xy[1] + r + w / 2), outline=c, width=w)
def draw(im, t):
    if t < S[1] - .35:
        k = 1 + .03 * math.sin(t * 6)
        if JA: text(im, (540, 230), "コインのギザギザ", 118, k); text(im, (540, 400), "[なんのため!?]", 142, k)
        else: text(im, (540, 230), "Why do coins", 128, k); text(im, (540, 395), "[have RIDGES?]", 128, k)
    if S[1] + .1 < t < S[3] - .3: text(im, (540, 100), L["note"], 36, stroke=5)
    x, y = anchor("top", t)
    if S[1] + D[1] * .36 < t < S[2] - .2: tag(im, (x, y - 80), L["real"], 58, pop(t, S[1] + D[1] * .36), "#E08A00")
    x, y = anchor("pile", t); a = S[2] + D[2] * .62
    if a < t < S[3] - .3: tag(im, (x, y + 140), L["dust"], 52, pop(t, a), "#E08A00")
    x, y = anchor("shop", t); a = EV["pay"]
    if a < t < S[4] - .3: tag(im, (x, y - 62), L["was"], 38, pop(t, a), "#5B6472")
    a = S[3] + D[3] * .6
    if a < t < S[4] - .3: tag(im, (540, 500), L["full"], 72, pop(t, a), RE)
    x, y = anchor("cut", t); a = EV["bust"]
    if a < t < S[5] - .15: ring(im, (x - 38, y + 24), 120, pop(t, a)); text(im, (540, 330), "[" + L["bust"] + "]", 190 if JA else 170, pop(t, a, .15) * (1 + .03 * math.sin(t * 30)))
    if EV["nope"] + .15 < t < EV["win"] - .1: x, y = anchor("sign", t); tag(im, (x, y - 70), L["no"], 46, pop(t, EV["nope"] + .15), "#5B6472")
def s_file(a, b, g=.55):
    """ヤスリ：ギザギザをこする「ジョリッ」。絵の往復（1秒2.6回）に合わせる"""
    n = int((b - a) * R); t = np.arange(n) / R + a; v = np.abs(np.cos(2 * np.pi * 2.6 * (t if a < EV["loop"] else t - END)))
    x = np.diff(rng.standard_normal(n + 1)) * .5; x = np.convolve(x, np.ones(3) / 3, "same") * 1.6
    ph = 2 * np.pi * np.cumsum(60 + 150 * v) / R; teeth = np.clip(np.sin(ph), 0, 1) ** 3
    ringing = np.sin(2 * np.pi * 3150 * t) * .25 + np.sin(2 * np.pi * 4870 * t) * .15
    low = np.interp(t - a, [0, .3, .5], [1, 1, .4])                # 出だしだけ強く、あとは声の下に下げる
    add(sfx, a, (x + ringing) * low * teeth * v ** 1.5 * np.minimum(1, np.minimum(np.arange(n), n - np.arange(n)) / 400), g)
def s_clink(t, g=.2, f=2350): add(sfx, t, tone(f, .8, .2, ((1, 1), (1.51, .6), (2.63, .4), (3.9, .2))) + .4 * noise(.8, .004), g)
def s_boom(t, g=.8):
    n = int(.7 * R); add(sfx, t, np.sin(2 * np.pi * np.cumsum(np.geomspace(130, 42, n)) / R) * env(n, .2), g)
def MUTE(): return [(EV["stamp"] - .55, EV["stamp"] + .12), (EV["bust"] - .4, EV["bust"] + .25)]
def sound():
    s_boom(0, .7); s_file(0, S[1] - .45, .6); s_file(EV["loop"] + .55, END, .6)              # 始まりと終わりをつなぐ
    s_whoosh(EV["sw"] - .3, .5); s_clink(EV["sw"] + .28, .16)
    s_clink(S[1] + D[1] * .35 + .3, .16, 2900); s_clink(S[1] + D[1] * .36 + .5, .08, 3500)
    s_file(EV["sh0"], EV["sh1"], .75)
    for k, a in enumerate(EV["steps"]): s_clink(a, .1, 2600 + k * 160); s_pop(a, 500 + k * 60, .18)
    s_whoosh(S[3] - .28, .55); p = EV["pay"]
    for k in (1, 2): s_clink(S[3] - .05 + (p - S[3] - .05) * k / 3, .12, 2200)
    s_clink(p, .24); s_ok(p + .1, .14); s_whoosh(p + .35, .3, .4); s_pop(p + .8, 300, .35)
    s_whoosh(S[4] - .28, .5); a = EV["stamp"]; s_whoosh(a - .28, .45, .3); s_boom(a, 1.2); s_thud(a, .6); s_clink(a + .02, .4, 1900); s_tada(a + .22, .12)
    s_whoosh(EV["shv"] - .45, .35); b = EV["bust"]; s_file(EV["shv"], b - .3, .75); s_boom(b, .9)
    for k in range(4): add(sfx, b + k * .24, tone(980 if k % 2 else 740, .2, .12, ((1, 1), (2, .5), (3, .4))), .17)
    s_pop(EV["nope"], 380, .35); s_file(EV["nope"] + .55, EV["win"] - .1, .4)
    w = EV["win"]; s_thud(w + .1, .4); s_clink(w, .3, 2100); s_tada(w + .1, .14); s_whoosh(EV["run"], .5, .5)
    for k in range(6): s_tick(EV["run"] + k * .07, .16)
    for k in range(3): s_clink(S[6] + .3 + k * .25, .13, 2200 + 400 * k)
    for k in range(5): s_tick(EV["loop"] + .08 + k * .1, .14)                       # 泥棒が忍び足で戻る
