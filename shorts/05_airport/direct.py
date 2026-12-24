# 空港の荷物：字幕・ラベル・効果音（common/overlay.py から読み込まれる）
C = 1640
CAP = [(0, .31, .6, C, ["[苦情だらけ]の空港が"]), (0, .6, 1.07, C, ["受け取り場所を", "[遠くしました]"]),
    (1, 0, 1.1, C, ["アメリカの空港で", "あったと[言われている]話"]),
    (2, 0, .5, C, ["それまでは", "歩いて[1分]"]), (2, .5, 1.05, C, ["荷物を待つのが", "[7分]"]),
    (3, 0, .5, C, ["そこで", "[歩く道のり]を"]), (3, .5, 1.1, C, ["およそ[6倍]に", "したんです"]),
    (4, 0, .57, C, ["すると、着くころには", "[荷物が出てきて]"]), (4, .57, 1.05, C, ["[苦情]は、ほとんど", "なくなりました"]),
    (5, 0, .4, C, ["人は、[歩く時間]より"]), (5, .4, .72, C, ["何もせず[待つ時間]を"]), (5, .72, 1.05, C, ["[長く感じる]んです"]),
    (6, 0, .42, C, ["待ち時間は", "[感じ方]で変わる"]), (6, .42, 1.0, C, ["だからこの空港は", "荷物を[遠くした]んです"])]
MUSIC = ([(65, 69, 72, 77), (60, 64, 67, 72), (62, 65, 69, 74), (58, 62, 65, 70)], [0, None, 1, 2, 3, 2, None, 1], 0)
def draw(im, t):
    if t < S[0] + D[0] * .31:
        k = 1 + .03 * math.sin(t * 6); text(im, (540, 1520), "苦情だらけの空港", 108, k); text(im, (540, 1690), "[荷物を遠くした!?]", 112, k)
    if t < EV["slide"]:
        for x, y, s, a in ((230, 640, "遅い!", 0), (800, 590, "まだ?", .15)): tag(im, (x, y + 8 * math.sin(t * 14 + x)), s, 56, 1 if a == 0 else pop(t, a), RE)
    if EV["slide"] + .35 < t < S[1]: text(im, (540, 860), "[ズズズッ…]", 120, pop(t, EV["slide"] + .35))
    if S[2] <= t < S[3] - .05:                                       # 1分と7分の帯
        d = ImageDraw.Draw(im); d.rounded_rectangle((70, 180, 1010, 300), 34, fill=DK)
        for i in range(8):
            a = EV["w0"] if i == 0 else EV["w1"] + (i - 1) * (S[3] - .25 - EV["w1"]) / 7
            if t > a: k = min(1, pop(t, a, .12)); x = 86 + i * 114; d.rounded_rectangle((x, 240 - 44 * k, x + 108, 240 + 44 * k), 20, fill=GR if i == 0 else RE)
        if t > EV["w0"]: tag(im, (140, 380), "歩く1分", 48, pop(t, EV["w0"]), GR)
        if t > EV["w1"]: tag(im, (650, 380), "待つ7分", 60, pop(t, EV["w1"]), RE)
    if EV["ext"] + .5 < t < S[4] + .7: x, y = anchor("mid", t); tag(im, (x + 190, y), "約6倍", 84, pop(t, EV["ext"] + .5), GR)
    if EV["grab"] - .1 < t < S[5] - .1:
        v = 1 - .94 * max(0, min(1, (t - EV["grab"]) / .8)); d = ImageDraw.Draw(im); tag(im, (150, 250), "苦情", 64, pop(t, EV["grab"] - .1), RE)
        d.rounded_rectangle((262, 202, 1008, 298), 40, fill=DK); d.rounded_rectangle((272, 212, 272 + max(56, 726 * v), 288), 34, fill=RE)
        if t > EV["grab"] + .7: text(im, (660, 250), "[ほとんどゼロ!]", 76, pop(t, EV["grab"] + .7))
    if EV["cmp"][0] + .1 < t < EV["cmp"][1]:
        text(im, (540, 230), "同じ時間でも…", 100, pop(t, EV["cmp"][0] + .1)); x, y = anchor("w", t); tag(im, (x, y + 20), "歩く", 62, pop(t, S[5] + .3), GR); x, y = anchor("n", t); tag(im, (x, y + 20), "待つだけ", 62, pop(t, S[5] + D[5] * .33), RE)
def sound():
    for a in (.02, .2): s_pop(a, 300, .3)
    s_ng(.15, .3); s_whoosh(EV["slide"], .7, 1.3); s_thud(EV["slide"] + 1.2, .5); s_whoosh(EV["back"], .5, .8); s_thud(EV["back"] + .7, .35)
    k = EV["w0"]
    while k < EV["w1"]: s_tick(k, .16); k += .16
    s_ok(EV["w0"], .15)
    for i in range(7): s_tick(EV["w1"] + i * (S[3] - .25 - EV["w1"]) / 7, .25); s_pop(EV["w1"] + i * (S[3] - .25 - EV["w1"]) / 7, 260 + i * 25, .2)
    s_whoosh(EV["ext"], .7, 1.3); s_thud(EV["ext"] + 1.2, .5); s_pop(EV["ext"] + .5, 520, .3); k = EV["g0"]
    while k < EV["g1"]: s_tick(k, .13); k += .16
    for i in range(4): s_pop(EV["bag"] + i * .13, 420 + i * 70, .32)
    s_tada(EV["grab"] + .7); s_whoosh(EV["cmp"][0] - .1, .45, .4); k = S[5] + .3
    while k < EV["cmp"][1] - .1: s_tick(k, .18); k += .5
    s_ng(S[5] + D[5] * .72, .22); s_whoosh(EV["cmp"][1] - .1, .45, .4)
    for i in range(4): s_pop(S[6] + 1.5 + i * .2, 420 + i * 60, .2)
    s_whoosh(EV["rw"], .6, .8)
