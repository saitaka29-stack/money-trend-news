# ホットドッグ：字幕・ラベル・効果音（common/overlay.py から読み込まれる）
C = 1620
CAP = [(0, .36, .64, 1560, ["[飲み物つき]で"]), (0, .64, 1.06, 1560, ["なぜ[180円]の", "ままなのか？"]),
    (1, 0, .5, C, ["まわりの値段が", "上がっても"]), (1, .5, 1.08, C, ["これだけは、ほとんど", "[動きません]"]),
    (2, 0, .55, C, ["秘密は", "レジではなく…"]), (2, .55, 1.08, C, ["[会員カード]にあります"]),
    (3, 0, .49, C, ["世界中から入る", "[年会費]は"]), (3, .49, 1.06, C, ["1年で", "[およそ59億ドル]"]),
    (4, 0, .47, C, ["[本業の利益]の"]), (4, .47, 1.08, C, ["[約半分]にあたる金額"]),
    (5, 0, .46, C, ["だから", "[商品は安くして]"]), (5, .46, 1.08, C, ["[また来たい]と", "思ってもらう"]),
    (6, 0, .25, 1030, ["[稼ぐ場所]を決めれば"]), (6, .25, .57, 1030, ["[安くする場所]も決まる"]), (6, .59, 1.12, 1560, ["だから今日も", "[180円]です"])]
MUSIC = ([(57, 60, 64, 67), (62, 65, 69, 72), (55, 59, 62, 65), (60, 64, 67, 71)], [0, None, 2, None, 3, None, 1, 2], 0)   # 落ち着いた進行
def note(im, s): f = font(34); d = ImageDraw.Draw(im); d.text((540, 1806), s, font=f, fill=WH, stroke_width=5, stroke_fill=DK, anchor="mm")
def draw(im, t):
    a, d = S, D
    if t < a[1] - .3:
        k = 1 + .02 * math.sin(t * 5); text(im, (540, 215), "コストコのホットドッグ", 88, k); text(im, (540, 375), "[なぜ180円のまま?]", 112, k)
    if EV["rise"][0] <= t < a[2] - .25:
        for k in ("lb", "rb"): x, y = anchor(k, t); tag(im, (x, y - 45), "値上がり", 38, pop(t, EV["rise"][0]), RE)
        note(im, "※まわりの値段はイメージです")
    if EV["ng"] <= t < EV["dive"]: tag(im, (anchor("reg", t)[0], anchor("reg", t)[1] - 30), "ちがう", 50, pop(t, EV["ng"]), "#5B6478")
    if EV["ok"] + .1 <= t < EV["dive"]: tag(im, (anchor("card", t)[0], anchor("card", t)[1] - 60), "こっち！", 56, pop(t, EV["ok"] + .1), RE)
    if a[3] + d[3] * .49 <= t < a[4] - .3:
        u = min(1, (t - a[3] - d[3] * .49) / .8); text(im, (540, 250), "年会費だけで", 66); text(im, (540, 390), f"[{59 * (1 - (1 - u) ** 3):.0f}億ドル]", 170, 1)
        note(im, "※2026年8月期・世界全体の会費収入")
    if EV["tower"] + 1.1 <= t < a[5] - .25:
        tag(im, (540, anchor("top", t)[1] - 60), "本業の利益（営業利益）", 48, pop(t, EV["tower"] + 1.1), "#A8730B")
        if t >= EV["half"]: tag(im, anchor("mid", t), "年会費と同じ額", 56, pop(t, EV["half"]), "#1D3F8F")
        note(im, "※営業利益と比べたときの目安")
    if EV["fall"][0] <= t < a[6] - .25: tag(im, (540, 330), "商品は安く", 66, pop(t, EV["fall"][0]), "#148A55")
    if a[6] + .15 <= t < EV["home"]:
        tag(im, (540, anchor("vault", t)[1]), "稼ぐ場所", 62, pop(t, a[6] + .15), "#1D3F8F")
        if t >= a[6] + d[6] * .25: tag(im, (540, anchor("shop", t)[1]), "安くする場所", 62, pop(t, a[6] + d[6] * .25), "#148A55")
def sound():
    a, d = S, D
    s_thud(.05, .35); s_whoosh(a[1] - .3, .4, .8); [s_pop(x, 420 + i * 120, .3) for i, x in enumerate(EV["rise"])]; s_thud(EV["stay"], .5)
    s_whoosh(a[2] - .25, .4, .7); s_ng(EV["ng"], .22); s_tada(EV["ok"]); s_whoosh(EV["dive"], .7, .9)
    t = a[3] + .5
    while t < a[4] - .4: s_tick(t, .1); t += .09
    s_ok(a[3] + d[3] * .49 + .8)
    for i in range(10): s_pop(EV["tower"] + i * .1 + .15, 260 + i * 35, .2)
    for i in range(5): s_pop(EV["half"] + i * .07, 520 + i * 60, .2)
    s_ok(EV["half"] + .4); s_whoosh(a[5] - .25, .5, .8); [s_pop(x, 560 - i * 120, .3) for i, x in enumerate(EV["fall"])]
    for i in range(3): s_pop(a[5] + d[5] * .38 + i * .18 + .85, 480 + i * 60, .22)
    s_whoosh(a[6] - .25, .4, .9); s_pop(a[6] + .15, 420, .3); s_pop(a[6] + d[6] * .25, 560, .3); s_whoosh(EV["home"], .5, 1.0); s_ok(a[6] + d[6] * .85, .12)
