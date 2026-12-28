# お札：字幕・ラベル・効果音・曲
import os
EN = os.path.basename(os.path.normpath(W)) == "en"
exec(open(os.path.join(V, "../common/sounds.py")).read())
C = 1640; at_ = lambda i, k: S[i] + D[i] * k
if EN:
    CAP = [(0, 0, 1.12, C, ["Did you know that", "[money has a lifespan?]"]), (1, 0, .58, C, ["A one dollar bill lasts", "[about 7 years]"]), (1, .6, 1.07, C, ["A hundred?", "[About 24]"]), (2, 0, .5, C, ["Small bills are", "[used more often]"]), (2, .5, 1.08, C, ["so they pass through", "[more hands]"]),
        (3, 0, .35, C, ["Back at the", "[Federal Reserve]"]), (3, .35, .62, C, ["machines [check them]"]), (3, .62, 1.06, C, ["and worn-out bills", "[get shredded]"]), (4, 0, 1.12, C, ["That's old money,", "[every single year]"]), (5, 0, .42, C, ["[Fresh bills]", "take their place"]), (5, .42, 1.07, C, ["so everyone can", "[trust their cash]"]),
        (6, 0, .4, C, ["[Trust] needs", "[maintenance]"]), (6, .42, 1.12, C, ["And that's why your money", "[keeps on traveling]"])]
    TT, TQ, TS = "IT'S STILL MONEY...", "[Why shred it?!]", (92, 128); L = dict(lg="$100", sm="$1", lgv="about 24 years", smv="about 7 years", yr=lambda y: f"YEAR {int(y)}", ok="OK", ng="WORN OUT", top="THOUSANDS OF", big="TONS", note="* U.S. cash, rough estimate", key="TRUST", sub="= regular maintenance", n1="* Federal Reserve estimates, 2025")
    fmt, SZ, KZ = (lambda q: "TONS"), 185, 200
else:
    CAP = [(0, 0, 1.12, C, ["お札にも[寿命]があるって", "知っていましたか？"]), (1, 0, .53, C, ["1万円札は、だいたい", "[4〜5年]"]), (1, .55, 1.07, C, ["千円札は", "[1〜2年]ほど"]), (2, 0, .4, C, ["千円札が短いのは"]), (2, .4, 1.08, C, ["おつりで、何度も", "[人の手を渡る]から"]),
        (3, 0, .45, C, ["日本銀行に戻ると", "[検査]され"]), (3, .45, 1.06, C, ["傷んだお札は", "[細かく裁断]されます"]), (4, 0, 1.12, C, ["その数、たった[1年]で"]), (5, 0, .5, C, ["[きれいなお札]に", "入れ替えるから"]), (5, .5, 1.08, C, ["みんなが[安心]して", "使えるんです"]),
        (6, 0, .42, C, ["[信用]は", "[手入れ]で守られる"]), (6, .43, 1.14, C, ["だから今日も、お札は", "[旅をしています]"])]
    TT, TQ, TS = "本物のお金なのに", "[なぜ粉々に!?]", (112, 142); L = dict(lg="1万円札", sm="千円札", lgv="4〜5年", smv="1〜2年", yr=lambda y: f"{int(y)}年", ok="合格", ng="傷みあり", top="およそ", big="42億枚", note="※2025年度（新しいお札への切り替え期）", key="信用", sub="＝ こまめな手入れ", n1="※日本銀行による目安")
    fmt, SZ, KZ = (lambda q: f"{int(42 * q)}億枚"), 180, 230
def draw(im, t):
    e = EV
    if t < S[1] - .15: k = 1 + .025 * math.sin(t * 2 * math.pi); text(im, (540, 200), TT, TS[0], k); text(im, (540, 365), TQ, TS[1], k)
    if hold(t, S[1], S[2] - .14):
        y = e["ymax"] * max(0, min(1, (t - e["y0"]) / (e["y1"] - e["y0"]))); text(im, (540, 175), f"[{L['yr'](y)}]", 120); text(im, (540, 1497), L["n1"], 36, 1, WH, 6)
        for n, bg_ in (("lg", "#E89B00"), ("sm", "#2F80ED")): x, z = anchor(n, t); tag(im, (300, z), L[n], 56, 1, bg_); (t >= e[n]) and tag(im, (770, z), L[n + "v"], 56, pop(t, e[n]), "#FF3D7F")
    if hold(t, e["red"] - .72, e["red"] - .1): tag(im, (430, 480), L["ok"], 72, pop(t, e["red"] - .72), GR)
    if hold(t, e["red"], e["cut"] + .4): tag(im, (430, 480), L["ng"], 72, pop(t, e["red"]), RE)
    if hold(t, e["r0"], S[5] - .14): bignum(im, t, e["r0"], e["r1"], L["top"], fmt, L["big"], SZ, L["note"])
    if hold(t, S[6] + .1, e["back"] - .1): k = pop(t, S[6] + .1, .25); text(im, (540, 290), f"[{L['key']}]", KZ, k); text(im, (540, 450), L["sub"], 70, k)
def s_shred(a, b, g=.2): n = int((b - a) * R); u = np.arange(n) / R; x = np.convolve(rng.standard_normal(n), np.ones(3) / 3, "same") * (.55 + .45 * np.sign(np.sin(2 * np.pi * 34 * u))) + .35 * np.sign(np.sin(2 * np.pi * 92 * u)); f = np.minimum(1, np.minimum(u, (b - a) - u) * 14); add(sfx, a, x * f, g)
def s_flap(t, g=.3): add(sfx, t, noise(.07, .018, 2), g); add(sfx, t + .05, noise(.06, .015), g * .6)      # 紙の音
def sound():
    e = EV; s_shred(0, S[1] - .2, .1); s_ng(.05, .3); [s_tick(k * .27, .3) for k in range(int(S[1] / .27))]; s_boing(.45, .25); s_pop(.45, 760, .4); s_riser(.6, S[1] - .02, .5); s_boom(S[1], .7)
    y = np.linspace(e["y0"], e["y1"], 1 + e["ymax"] * (1 if EN else 4)); [s_tick(v, .28) for v in y]; s_pop(e["lg"], 560, .4); s_pop(e["sm"], 700, .4); [(s_boing(d, .35, 150), s_thud(d + .25, .35)) for d in e["die"]]
    cuts(S[2:6])
    for k, h in enumerate(e["hop"]): s_flap(h, .4); s_coin(h + .3, PEN5[k + 1], .2)
    bed(S[3] - .1, S[4] - .1, 40, .03); [s_tick(S[3] + k * .31, .15) for k in range(int((S[4] - S[3]) / .31))]; s_ok(e["red"] - .7, .32); s_ng(e["red"], .42); s_whoosh(e["cut"] - .5, .4, .5); s_shred(e["cut"], e["cut"] + .75, .3); s_pop(e["cut"] + .1, 300, .4)
    for k in range(18): s_flap(S[4] + (e["r1"] - S[4]) * k / 18, .13)
    s_riser(max(S[4], e["r0"] - .1), e["r1"], .35); s_boom(e["r1"], 1.1); s_tada(e["r1"] + .05, .2)
    s_whoosh(e["new"] - .1, .4, .5); s_boom(e["new"] + .1, .6); s_tada(e["new"] + .12, .24); s_flap(e["new"] + .15, .4)
    for k in range(int((e["back"] - S[6]) / .3)): add(sfx, S[6] + .05 + k * .3, noise(.14, .06, 4), .22); add(sfx, S[6] + .15 + k * .3, tone(PEN5[(k * 2) % 6 + 4] * 2, .4, .1, BELL), .1)
    s_ok(S[6] + .1, .25); s_whoosh(e["back"] - .3, .45, .5); t = e["back"]
    while t < END - 1: s_pop(t + .1, 330 + 60 * (int(t * 3) % 3), .13); t += .349
    s_whoosh(END - .95, .5, .5); s_ng(END - .45, .25); s_riser(END - .5, END - .02, .3)
def bgm():      # 四つ打ち。機械の音とテンポを合わせる
    return groove([(57, 60, 64, 69), (53, 57, 60, 65), (60, 64, 67, 72), (55, 59, 62, 67)], [0, None, 3, None, 2, 3, None, 1], [3, 2, 0, 2, 3, None, 2, 0], (0, 2, 4, 6), (2, 6), (0, 1, 3, 4, 6), S[1],
        [(EV["r1"] - .16, EV["r1"]), (EV["new"] - .15, EV["new"] + .1)], [(END - .5, END)])
