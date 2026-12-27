# 自販機：字幕・ラベル・効果音（common/overlay.py から読み込まれる）。EN=英語版
C = 1610
if EN:
    CAP = [(0, .76, 1.14, C, ["Who [gets paid?]"]), (1, 0, .7, C, ["Japan has nearly", "[two million]"]), (1, .7, 1.1, C, ["just for [drinks]"]),
        (2, 0, 1.12, C, ["Some landowners get", "the machine [for free]"]), (3, 0, .61, C, ["The company", "[refills it]"]), (3, .61, 1.12, C, ["and [fixes it]"]),
        (4, 0, .77, C, ["The owner provides", "[the space]"]), (4, .77, 1.1, C, ["and [the power]"]), (5, 0, 1.08, C, ["In return, some get", "around [20% of sales]"]),
        (6, 0, .26, C, ["With [the right partner]"]), (6, .26, .74, C, ["empty space becomes", "[a business]"]), (6, .74, 1.12, C, ["That's why they're", "[still glowing]"])]
    HOOK, FREE, L = ("Vending machine", "[Who gets paid?]"), "Machine: ¥0", dict(own="Landowner", com="Company", space="Space", power="Power", o2="Owner 20%", c2="Company 80%")
    N1, N2, N3 = "*1.95M drink machines, end of 2025 (preliminary)", "*Full-service contract. Terms vary.", "*Example split of sales. The company also covers stock."
else:
    CAP = [(0, .4, 1.08, C, ["これ、[誰が儲かる]と", "思いますか？"]), (1, 0, .62, C, ["日本には、", "[飲み物の自販機]だけで"]), (1, .62, 1.08, C, ["[約195万台]"]),
        (2, 0, .55, C, ["実は、機械を[タダ]で"]), (2, .55, 1.08, C, ["置いてもらえる", "[契約]があります"]), (3, 0, .6, C, ["[補充]も、[修理]も"]), (3, .6, 1.1, C, ["[会社におまかせ]"]),
        (4, 0, .54, C, ["土地の持ち主が", "出すのは"]), (4, .54, 1.1, C, ["[場所]と[電気代]"]), (5, 0, .32, C, ["そのかわり"]), (5, .32, 1.08, C, ["[売上の2割]ほどを", "受け取る例も"]),
        (6, 0, .54, C, ["空いた場所も、[組む相手]が", "いれば商売になる"]), (6, .54, 1.1, C, ["だから今日も、自販機は", "[道ばたで光っています]"])]
    HOOK, FREE, L = ("道ばたの自販機", "[誰が儲かる!?]"), "機械代 0円", dict(own="土地の持ち主", com="運営会社", space="場所", power="電気代", o2="持ち主 2割", c2="会社 8割")
    N1, N2, N3 = "※2025年末・速報値（飲料総研）", "※フルオペレーション契約の例。条件は契約で異なります", "※売上の分け方の一例。会社側は商品代なども負担します"
MUSIC = ([(65, 69, 72, 77), (64, 67, 71, 76), (62, 65, 69, 74), (60, 64, 67, 72)], [0, None, 1, 2, None, 3, 2, 1], 1)
def lab(im, k, s, t, a, col, dy=0, size=50): x, y = anchor(k, t); tag(im, (x, y + dy), s, size, pop(t, a), col)
def draw(im, t):
    if t < S[0] + D[0] * (.76 if EN else .4): k = 1 + .03 * math.sin(t * 6); text(im, (540, 1560), HOOK[0], 125, k); text(im, (540, 1715), HOOK[1], 135, k)
    if .3 < t < S[1] - .15: lab(im, "own", "?", t, .35, GR, -20, 90); lab(im, "com", "?", t, .8, "#2F6BE6", -20, 90)
    if S[1] <= t < S[2] - .15:
        u = min(1, (t - S[1]) / (D[1] * .75)); n = 195 * (1 - (1 - u) ** 2); text(im, (540, 250), f"[{n * 10000:,.0f}]" if EN else f"[約{n:.0f}万台]", 165); text(im, (540, 90), N1, 36, stroke=5)
    if EV["land"] <= t < S[3] - .15: tag(im, (540, 300), FREE, 96, pop(t, EV["land"]), RE)
    if S[2] <= t < S[4] - .15: text(im, (540, 90), N2, 36, stroke=5)
    if S[3] <= t < S[4] - .15: lab(im, "com4", L["com"], t, S[3], "#2F6BE6", -190, 46)
    if S[4] <= t < S[5] - .15:
        lab(im, "own", L["own"], t, S[4], GR, -30, 46)
        if t > EV["place"]: lab(im, "lot", L["space"], t, EV["place"], "#FF7F11", 50, 60)
        if t > EV["power"]: lab(im, "bolt", L["power"], t, EV["power"], "#FF7F11", 0, 60)
    if S[5] <= t < S[6] - .15:
        text(im, (540, 90), N3, 36, stroke=5)
        if t > EV["split"] + .5: lab(im, "com2", L["c2"], t, EV["split"] + .5, "#2F6BE6", 30, 48)
        if t > EV["split"] + 1.35: lab(im, "own2", L["o2"], t, EV["split"] + 1.35, GR, 30, 48)
def sound():
    s_pop(.35, 420, .35); s_pop(.8, 560, .35); s_pop(1.35, 420, .25); s_pop(1.8, 560, .25)
    s_whoosh(S[1] - .15, .5)
    for k in range(12): s_pop(S[1] + k * .16, 340 + k * 35, .16)
    s_tada(S[1] + D[1] * .75); s_whoosh(EV["drop"], .5, 1.0); s_thud(EV["land"], .9); s_tada(EV["land"] + .15)
    s_whoosh(EV["open"], .4, .4)
    for k in range(8): s_pop(EV["open"] + .5 + k * .1, 400 + k * 40, .18)
    for k in range(5): s_tick(EV["fix"] + k * .2, .22)
    s_thud(S[4] - .05, .3); s_ok(EV["place"], .2); s_ok(EV["power"], .2)
    for k in range(10): s_ok(S[5] + k * .05, .035)
    for k in range(8): s_ok(EV["split"] + .4 + k * .06, .05)
    s_ok(EV["split"] + 1.2, .18); s_ok(EV["split"] + 1.4, .18); s_pop(S[6] + D[6] * .3, 500, .3); s_whoosh(EV["home"], .4, 1.0); s_ok(EV["home"] + .9)
