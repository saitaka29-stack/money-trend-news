# 残クレ：字幕・ラベル・効果音（common/overlay.py から読み込まれる）
C = 1540; PU = "#6B4BC8"
CAP = [(0, 0, .4, C, ["[560万円の車]に"]), (0, .4, .85, C, ["[月々6万円台]で乗れる"]), (0, .85, 1.08, C, ["なぜでしょう？"]),
    (1, 0, .23, C, ["秘密は…"]), (1, .23, 1.1, C, ["車の値段を", "[2つに分ける]こと"]),
    (2, 0, .54, C, ["毎月払うのは", "[前の半分]"]), (2, .54, 1.07, C, ["残りは、5年後まで", "[後回し]"]),
    (3, 0, .58, C, ["でも、[後回しにした分]", "にも"]), (3, .58, 1.1, C, ["[利息]はかかっている"]),
    (4, 0, .2, C, ["5年後は…"]), (4, .2, .42, C, ["[返す]か"]), (4, .42, .66, C, ["[乗り換える]か"]), (4, .66, 1.09, C, ["[残りを払う]か"]),
    (5, 0, .2, C, ["返すときは"]), (5, .2, .58, C, ["[走った距離]や[傷]で"]), (5, .58, 1.08, C, ["[追加のお金]が", "かかることも"]),
    (6, 0, .38, C, ["見るべきは", "月々ではなく…"]), (6, .38, .6, C, ["払う[総額！]"]), (6, .6, 1.12, C, ["それが、お金で", "[損しないコツ]です"])]
MUSIC = ([(57, 60, 64, 69), (62, 65, 69, 74), (55, 59, 62, 67), (60, 64, 67, 72)], [0, 2, None, 1, 3, None, 2, 1], 3)
NOTE = "※560万円・頭金なし・年5.5%・60回・残す額50%の計算例"
def note(im): text(im, (540, 1840), NOTE, 33, stroke=5)
def draw(im, t):
    if t < S[1] - .1:
        k = 1 + .03 * math.sin(t * 6); text(im, (540, 230), "560万円の車が", 104, k); text(im, (540, 390), "[月6万円台!?]", 150, k); note(im)
    if EV["chop"] + .35 < t < S[2] + .3: 
        for n, s, c in (("front", "半分", "#FF3D7F"), ("rear", "半分", PU)): x, y = anchor(n, t); tag(im, (x, y - 60), s, 64, pop(t, EV["chop"] + .35), c)
    if S[2] + .3 <= t < EV["cover"] - .1:
        y = min(5, 1 + int((t - S[2] - .3) / (EV["cover"] - .4 - S[2]) * 5)); text(im, (540, 330), f"[{y}年目]", 150)
    if EV["cover"] + .4 < t < S[3] - .2: text(im, (540, 330), "[後回し!]", 150, pop(t, EV["cover"] + .4))
    if S[3] + .5 < t < S[4] - .15:
        text(im, (540, 230), "後回し分の利息", 92, pop(t, S[3] + .5)); text(im, (540, 370), "約77万円", 140, pop(t, S[3] + .7), col=RE); note(im)
    if S[4] - .1 < t < S[5] - .15:
        text(im, (540, 270), "5年後、3つの道", 104, pop(t, S[4] - .1))
        for i, (s, c) in enumerate((("返す", "#1FA765"), ("乗り換え", "#2F6FE0"), ("払う", "#F08A00"))):
            if t > EV["door"][i]: x, y = anchor(f"d{i}", t); tag(im, (x, y - 50), s, 58, pop(t, EV["door"][i]), c)
    p = S[5] + D[5] * .207
    if p < t < S[6] - .15:
        x, y = anchor("wheel", t); tag(im, (x, y + 180), "走った距離", 54, pop(t, p), "#2F6FE0")
        if t > p + .45: x, y = anchor("scr", t); tag(im, (x, y - 330), "キズ", 60, pop(t, p + .45), RE)
        if t > EV["bill"] + .1: text(im, (540, 300), "追加でお金!?", 130, pop(t, EV["bill"] + .1), col=RE)
    if S[6] - .1 < t < EV["home"]:
        if t < EV["grow"]: text(im, (540, 300), "月々 約6.6万円", 116, pop(t, S[6] - .1))
        elif t > EV["grow"] + .2: text(im, (540, 170), "総額", 90, pop(t, EV["grow"] + .2)); text(im, (540, 300), "[約678万円]", 150, pop(t, EV["grow"] + .2))
        if t > EV["grow"] + .5: tag(im, (300, 520), "うち利息 約118万円", 50, pop(t, EV["grow"] + .5), RE)
        note(im)
    if t >= EV["home"]: text(im, (540, 230), "月々より", 104); text(im, (540, 390), "[総額を見る!]", 150); note(im)
def sound():
    s_whoosh(0, .3, .6); s_ok(1.7, .14); s_whoosh(EV["chop"] - .5, .5, .5); s_thud(EV["chop"], .8); s_pop(EV["chop"] + .35, 500, .3)
    for k in range(12): s_ok(S[2] + .8 + k * .2, .05)
    for k in range(5): s_pop(S[2] + .6 + k * .42, 640 - k * 60, .25)
    s_whoosh(EV["cover"] - .05, .5); s_thud(EV["cover"] + .35, .45)
    for k in range(9): s_pop(EV["imp"] + .05 + k * .22, 260 + k * 45, .3)
    s_ng(S[3] + .7, .16)
    for k, a in enumerate(EV["door"]): s_thud(a + .05, .3); s_pop(a, 420 + k * 110, .35)
    p = S[5] + D[5] * .207; s_pop(p, 480, .3); [s_whoosh(p + .35 + k * .12, .25, .15) for k in range(3)]; s_ng(EV["bill"] + .1, .3)
    for k in range(9): s_ok(EV["bill"] + .15 + k * .13, .04)
    s_pop(S[6], 400, .3)
    for k in range(16): s_tick(EV["grow"] + .1 + k * .035, .2)
    s_whoosh(EV["grow"], .5, .9); s_thud(EV["grow"] + .62, .6); s_whoosh(EV["home"] - .1, .4); s_tada(EV["home"] + .1, .15)
