# 新幹線の清掃：字幕・ラベル・効果音（common/overlay.py から読み込まれる）
C = 1640
CAP = [(0, 0, .3, C, ["[東京駅]の新幹線"]), (0, .3, 1.06, C, ["車内の掃除は", "[たった7分]なんです"]),
    (1, 0, 1.1, C, ["折り返しの時間は", "[およそ12分]"]),
    (2, 0, .28, C, ["[降りる]のに2分"]), (2, .28, .62, C, ["[乗る]のに3分"]), (2, .62, 1.07, C, ["残りが、[掃除の時間]"]),
    (3, 0, .27, C, ["[ごみ]を集めて"]), (3, .27, .55, C, ["[座席]を回して"]), (3, .55, .81, C, ["[テーブル]をふいて"]), (3, .81, 1.08, C, ["[床]もきれいに"]),
    (4, 0, .36, C, ["速さのひみつは"]), (4, .36, 1.08, C, ["[やることと順番]が", "決まっているから"]),
    (5, 0, .39, C, ["[迷う時間]がないから"]), (5, .39, 1.09, C, ["短くても", "[きれいに仕上がる]"]),
    (6, 0, .43, C, ["速さは", "[段取り]で決まる"]), (6, .45, 1.12, C, ["だから今日も", "[時間どおりに出発]"])]
MUSIC = ([(57, 60, 64, 69), (53, 57, 60, 65), (60, 64, 67, 72), (55, 59, 62, 67)], [0, 1, 2, 3, 2, 1, 2, 3], 2)
def timer(im, y, sec, k=1, bg="#1A1420"):
    d = ImageDraw.Draw(im); w, h = 330 * k, 100 * k
    d.rounded_rectangle((540 - w, y - h, 540 + w, y + h), 44, fill=bg, outline=WH, width=8)
    d.text((540 - w + 45, y), "残り", font=font(max(8, int(66 * k))), fill=WH, anchor="lm"); d.text((540 + w - 45, y), f"{int(sec) // 60}:{int(sec) % 60:02d}", font=font(max(8, int(150 * k))), fill=YE if sec > 60 else "#7CFF9B", anchor="rm")
def bar(im, t):
    """折り返し12分の内訳"""
    x0, x1, y = 70, 1010, 330; u = (x1 - x0) / 12; d = ImageDraw.Draw(im); a, b = S[2], D[2]
    text(im, (540, y - 130), "折り返し 約12分※", 72); d.rounded_rectangle((x0 - 10, y - 62, x1 + 10, y + 62), 30, fill=DK, outline=WH, width=6)
    for s, n, l, c, st in ((0, 2, "降2分", "#3A86FF", a), (9, 3, "乗3分", "#8E6BE8", a + b * .28), (2, 7, "掃除 7分", "#FF3D7F", a + b * .62)):
        k = max(0, min(1, (t - st) / .3))
        if k > 0:
            d.rounded_rectangle((x0 + s * u + 3, y - 50, x0 + (s + n * k) * u - 3 + 6 * (1 - k), y + 50), 20, fill=c)
            if k == 1: d.text((x0 + (s + n / 2) * u, y), l, font=font(48 if n < 5 else 66), fill=WH, anchor="mm")
    text(im, (540, y + 105), "※東京駅の東北・上越新幹線などの例", 36)
JOB = (("ごみ", "#3A86FF"), ("座席", "#8E6BE8"), ("テーブル", "#E0762B"), ("床", "#1FBF5B"))
def draw(im, t):
    if t < S[1] - .15:
        k = 1 + .03 * math.sin(t * 6); text(im, (540, 170), "この車内の掃除", 104, k); text(im, (540, 325), "[たった7分!?]", 150, k)
    if S[1] + .3 < t < S[3] - .3: bar(im, t)
    A_ = EV["act"]
    if S[3] - .1 < t < S[4] - .1:
        timer(im, 210, 420 - 420 * max(0, min(1, (t - A_[0]) / (S[4] - .25 - A_[0]))))
        i = sum(t >= a for a in A_[1:]); tag(im, (540, 400), f"{i + 1}. {JOB[i][0]}", 70, pop(t, max(A_[i], S[3])), JOB[i][1])
    for i in range(4):
        s = S[4] + D[4] * .32 + i * .3
        if s <= t < S[5] - .15: x, y = anchor(f"n{i}", t); tag(im, (x, y - 60 - 95 * (i % 2)), f"{i + 1}.{JOB[i][0]}", 46, pop(t, s), JOB[i][1])
    if S[5] + .3 < t < S[6] - .1: tag(im, (540, 250), "ピカピカ！", 96, pop(t, S[5] + .3), GR)
    if S[6] + .1 < t < EV["home"] - .05: tag(im, (540, 250), "ビジネス用語：標準化", 62, pop(t, S[6] + .1), "#FF3D7F")
def sound():
    s_thud(.25, .4); s_whoosh(S[0] + D[0] * .3, .35, .8); s_pop(S[0] + D[0] * .7, 520, .3); s_whoosh(S[1] - .15, .5, .8)
    s_pop(S[1] + .3, 420, .3); a, b = S[2], D[2]
    for k, u in enumerate((0, .28, .62)): s_pop(a + b * u, 400 + k * 90, .35)
    t = S[3] - .1
    while t < S[4] - .3: s_tick(t, .16); t += .2
    A_ = EV["act"]; [s_pop(A_[0] + .15 + k * .13, 420 + 35 * k, .24) for k in range(9)]
    for k in range(6): s_whoosh(A_[1] + .05 + k * .09, .22, .35)
    for k in range(4): s_whoosh(A_[2] + .1 + k * .24, .2, .2); s_whoosh(A_[3] + k * .2, .28, .18)
    s_ok(S[4] - .3, .16)
    for i in range(4): s_pop(S[4] + D[4] * .32 + i * .3, 400 + i * 80, .35)
    s_whoosh(S[5] - .1, .4, .7); s_tada(S[5] + .3, .14); s_whoosh(EV["home"], .4, .7)
    add(sfx, EV["go"] - .15, tone(330, .9, .5, ((1, 1), (1.25, .8), (1.5, .6))), .1); s_whoosh(EV["go"], .7, 1.4); s_whoosh(EV["go"] + 1.0, .6, 1.2)
