# 遠回りするトラック：字幕・ラベル・効果音（common/overlay.py から読み込まれる）
C = 1600
CAP = [(0, .44, 1.08, C, ["なのにこのトラック", "[右へ]曲がります"]),
    (1, 0, 1.1, C, ["アメリカの大手配送会社", "[UPS]の話"]),
    (2, 0, .4, C, ["[右側通行]の", "アメリカでは"]), (2, .4, 1.08, C, ["左に曲がるとき", "[対向車を待つ]"]),
    (3, 0, .5, C, ["待っている間も", "[燃料]は減り"]), (3, .5, 1.08, C, ["[事故の危険]も増える"]),
    (4, 0, .58, C, ["だから、[左折]を", "なるべく減らす道順を"]), (4, .58, 1.08, C, ["[選んでいる]んです"]),
    (5, 0, .56, C, ["少し[遠回り]でも", "[止まらない]ほうが"]), (5, .56, 1.08, C, ["ムダが少ない", "ことがある"]),
    (6, 0, .46, C, ["近道より", "[止まらない道]"]), (6, .46, .7, C, ["だから今日も"]), (6, .7, 1.12, C, ["トラックは", "[右へ曲がります]"])]
MUSIC = ([(60, 64, 67, 72), (57, 60, 64, 69), (65, 69, 72, 77), (55, 59, 62, 67)], [0, 2, None, 3, 1, None, 2, 3], 7)
def gauge(im, x, y, name, v, bg, k=1):
    d = ImageDraw.Draw(im); w, h = 500, 66; x0 = x - 170
    tag(im, (x - 340, y), name, 46, k, bg)
    d.rounded_rectangle((x0 - 8, y - h / 2 - 8, x0 + w + 8, y + h / 2 + 8), 34, fill=DK); d.rounded_rectangle((x0, y - h / 2, x0 + w, y + h / 2), 28, fill="#5A5468")
    d.rounded_rectangle((x0, y - h / 2, x0 + max(60, w * v), y + h / 2), 28, fill=GR if v > .6 else "#FFB020" if v > .35 else RE)
    text(im, (x + 410, y), "燃料", 46)
def fuel(t): return .92 - .62 * max(0, min(1, (t - S[2] - 1) / (S[6] - S[2] - 1)))
def draw(im, t):
    if t < EV["turn"] + .15:
        k = 1 + .03 * math.sin(t * 6); text(im, (540, 230), "目的地は", 110, k); text(im, (540, 390), "[すぐ左!]", 160, k)
        x, y = anchor("pin", t); tag(im, (x + 40, y - 40), "目的地", 50, 1, RE)
    elif t < S[1] - .1: text(im, (540, 310), "[え、そっち!?]", 145, pop(t, EV["turn"] + .15))
    if S[2] + D[2] * .4 < t < S[3] - .1:
        x, y = anchor("blue", t); tag(im, (x + 90, y - 50), "左に曲がりたい…", 48, pop(t, S[2] + D[2] * .4), "#2F6BFF"); x, y = anchor("onc", t); tag(im, (x - 30, y - 110), "対向車", 50, pop(t, S[2] + D[2] * .68), RE)
    if S[3] <= t < S[4] - .2: gauge(im, 540, 270, "左折待ち", fuel(t), "#2F6BFF", pop(t, S[3]))
    if EV["near"] < t < S[4] - .25: text(im, (540, 430), "[ヒヤッ!]", 120, pop(t, EV["near"]))
    for i, c in enumerate(EV["corner"]):
        if c - .1 < t < S[6] + .2: x, y = anchor(f"c{i}", t); tag(im, (x, y - 25), f"右折{i + 1}", 42, pop(t, c - .1), GR)
    if S[5] <= t < S[6] + .3:
        gauge(im, 540, 200, "左折待ち", fuel(t), "#2F6BFF", pop(t, S[5])); gauge(im, 540, 320, "右折だけ", .92 - .2 * max(0, min(1, (t - EV["lap0"]) / (EV["lap1"] - EV["lap0"]))), "#FF8A1F", pop(t, S[5]))
    if EV["lap1"] + .05 < t < S[6] + .1: text(im, (540, 470), "[先に到着!]", 110, pop(t, EV["lap1"] + .05))
    if S[3] <= t < S[4] - .2 or S[5] <= t < S[6] + .3: text(im, (540, 90), "※燃料の減り方はイメージです", 34, stroke=5)
def sound():
    s_pop(.25, 600, .3); s_pop(EV["turn"] - .7, 480, .3); s_whoosh(EV["turn"] - .3, .5, .7); s_pop(EV["turn"] + .15, 650, .35); s_whoosh(EV["out"], .45, .9)
    s_whoosh(S[2] - .35, .4, .7)
    for c in EV["cross"]:
        if S[2] - .3 < c < S[4] - .5: s_whoosh(c + .1, .28, .5)
    k = S[2] + 1
    while k < S[4] - .4: s_tick(k, .12); k += .25                    # ウインカー
    for i in range(5): s_pop(S[2] + D[2] * .3 + i * .1, 380 + i * 50, .16)
    s_ng(EV["near"], .45); s_whoosh(S[4] - .3, .45, .8)
    for i, c in enumerate(EV["corner"]): s_ok(c, .15); s_whoosh(c - .15, .25, .4)
    s_tada(EV["lap1"] + .05); s_whoosh(S[6] + .1, .4, .8); s_whoosh(EV["home"], .4, .9); s_pop(S[6] + D[6] * .85, 560, .25)
