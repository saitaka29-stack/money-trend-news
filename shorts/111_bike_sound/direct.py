# バイクのドドド：字幕・ラベル・効果音（common/overlay.py から読み込まれる）
C, U = 1640, 300
CAP = [(0, 0, .42, C, ["[ドドド]という", "この音"]), (0, .42, 1.06, C, ["[自分だけのもの]に", "できる?"]),
    (1, 0, .55, C, ["アメリカの", "有名な[バイク会社]が"]), (1, .55, 1.06, C, ["[本当に申請]した"]),
    (2, 0, .36, C, ["[エンジンの音]を"]), (2, .36, 1.05, C, ["[商標]として", "登録しようとした"]),
    (3, 0, .5, U, ["すると…", "[ライバル9社]が"]),
    (4, 0, .66, C, ["[似たエンジン]なら", "[似た音]が出る"]), (4, .66, 1.07, C, ["という理由"]),
    (5, 0, .42, C, ["争いは[約6年]"]), (5, .42, 1.05, C, ["会社は申請を", "[取り下げ]"]),
    (6, 0, .55, C, ["でも、[音だけ]で", "思い出してもらえる"]), (6, .55, 1.1, C, ["それこそ、", "[最強のブランド]です"])]
MUSIC = ([(57, 60, 64, 69), (55, 59, 62, 67), (53, 57, 60, 65), (55, 59, 62, 67)], [0, None, 1, 0, None, 2, 3, None], 0)
SILENCE = [(0, .7), (EV["wait"] - .25, EV["wait"] + .8), (S[5] + D[5] - .1, EV["hear"])]
def draw(im, t):
    if t < S[1] - .3:
        u = t % .36; k = 1 + .09 * math.exp(-u * 14); text(im, (540, 230), "[ドドドド…]", 170, k); text(im, (540, 430), "この音、誰のもの?", 104)
    if S[1] + .15 < t < S[2] - .2: text(im, (540, 250), "[1994年]", 170, pop(t, S[1] + .15))
    if EV["shut"] < t < S[3] - .3: x, y = anchor("safe", t); tag(im, (x, y - 90), "ひとりじめ!", 66, pop(t, EV["shut"]), "#FF3D7F")
    if EV["wait"] < t < S[4] - .25: text(im, (540, 330), "[待った!!]", 220, pop(t, EV["wait"], .16))
    if S[4] + .3 < t < S[5] - .2:
        for n, c in (("wl", "#FF3D7F"), ("wr", "#2F7BF6")): x, y = anchor(n, t); tag(im, (x, y - 40), "ドドド", 62, pop(t, S[4] + .3), c)
    if EV["ret"] + .3 < t < S[6] - .25: x, y = anchor("paper", t); tag(im, (x, y - 40), "取り下げ", 58, pop(t, EV["ret"] + .3), RE)
    if EV["hear"] < t < EV["back"] - .1:
        u = t % .36; text(im, (540, 330), "[ドドドド…]", 150, (1 + .09 * math.exp(-u * 14)) * pop(t, EV["hear"]))
    if EV["hear"] + .5 < t < EV["back"] - .1: text(im, (540, 520), "あ、あのバイク!", 92, pop(t, EV["hear"] + .5))
    if S[5] < t < S[6] - .25: text(im, (540, 100), "※申請から取り下げまでの目安", 36, stroke=5)
def groove(b_):
    d = dodo()
    beat(b_, lambda b, k: (d, .3) if k in (3, 7) else None, kicks=(0, 2, 4, 6), claps=(2, 6))
def sound():
    def idle(a, b, g):
        t = math.ceil(a / .36) * .36
        while t < b: s_dodo(t, g); t += .36
    s_dodo(0, 1.); s_dodo(.36, 1.); idle(.7, S[1] - .3, .32)
    s_whoosh(S[1] - .3, .5); s_whoosh(S[1], .4, 1.2); s_pop(EV["send"] - .5, 500); s_whoosh(EV["send"], .4, .5); s_thud(EV["send"] + .55, .5)
    for i, a in enumerate(EV["ins"]): s_pop(a - .2, 380 + i * 70, .35); s_dodo(a + .5, .45)
    s_thud(EV["shut"] + .05, 1.); s_kacha(EV["shut"] + .12, .6)
    for i, a in enumerate(EV["come"]): s_pop(a, 300 + i * 45, .24); s_dodo(a + .1, .2)
    s_boom(EV["wait"], 1.); s_ng(EV["wait"], .5); s_whoosh(S[4] - .25, .4); idle(S[4], S[5] - .2, .3)
    for a in EV["yr"]: s_tick(a, .4); s_pop(a, 700, .16)
    s_whoosh(EV["ret"], .5, .7); s_ng(EV["ret"] + .7, .3)
    idle(EV["hear"], END - .05, .32); s_dodo(math.ceil(EV["hear"] / .36) * .36, .6)
    for i in range(3): s_pop(EV["hear"] + .25 + i * .18, 480 + 90 * i, .32)
    s_boom(EV["back"], .7); s_whoosh(EV["back"], .5, .8); s_tada(EV["back"] + .35)
