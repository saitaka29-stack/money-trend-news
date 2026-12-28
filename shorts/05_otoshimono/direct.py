# 落とし物：字幕・ラベル・効果音（日本語・英語共通。言語は 作業フォルダ/marks.json の lang）
JA = json.load(open(f"{W}/marks.json"))["lang"] == "ja"; C = 1560
if JA: CAP = [(0, 0, .54, C, ["東京で警察に届いた", "[落とし物の現金]"]), (0, .54, 1.05, C, ["一年で、およそ", "[45億円]"]),
    (1, 0, 1.08, 1690, ["このお金、", "[どこへ行く?]"]),
    (2, 0, .42, C, ["一番多いのは", "[持ち主]"]), (2, .42, 1.06, C, ["およそ32億円が", "[ちゃんと帰りました]"]),
    (3, 0, .44, C, ["3か月たっても", "持ち主が出なければ"]), (3, .44, .69, C, ["[拾った人のもの]"]), (3, .69, 1.06, C, ["これが、およそ", "[6億円]"]),
    (4, 0, .42, C, ["それでも", "受け取られなかった"]), (4, .42, 1.07, C, ["およそ7億円は", "[東京都へ]"]),
    (5, 0, .62, C, ["届けた人にも", "[もらえるチャンス]"]), (5, .62, 1.07, C, ["これが、", "[インセンティブ]"]),
    (6, 0, .42, C, ["[正直が、損にならない]", "仕組み"]), (6, .42, 1.1, C, ["だから今日も、お財布は", "[おうちに帰っています]"])]
else: CAP = [(0, 0, .44, C, ["In Tokyo, people", "turned in"]), (0, .44, .84, C, ["[tens of millions]", "[of dollars] in lost cash"]), (0, .84, 1.05, C, ["[In ONE year]"]),
    (1, 0, 1.1, 1690, ["So where does", "[all that money] go?"]),
    (2, 0, .4, C, ["Most of it", "[goes home]"]), (2, .4, 1.07, C, ["About [70%] went back", "to its owners"]),
    (3, 0, .38, C, ["No owner after", "[three months?]"]), (3, .38, .64, C, ["The [finder]", "can keep it"]), (3, .64, 1.06, C, ["That was about", "[13%]"]),
    (4, 0, .37, C, ["And if nobody", "claims it"]), (4, .37, .67, C, ["it goes to", "[the city]"]), (4, .67, 1.08, C, ["About [15%]"]),
    (5, 0, .64, C, ["Turning it in", "can still [pay off]"]), (5, .64, 1.08, C, ["That's called", "an [INCENTIVE]"]),
    (6, 0, .41, C, ["Make [honesty]", "worth it"]), (6, .41, 1.1, C, ["Tonight, another wallet", "is [on its way home]"])]
L = dict(home=("持ち主へ", "約32億円"), finder=("拾った人へ", "約6億円"), city=("東京都へ", "約7億円"), chance="チャンス!", src="※2025年 警視庁の集計（内訳は同年に処理された分）") if JA else \
    dict(home=("OWNERS", "about 70%"), finder=("FINDERS", "about 13%"), city=("THE CITY", "about 15%"), chance="A CHANCE!", src="*Tokyo police, 2025 (share of cash processed)")
MUSIC = ([(60, 64, 67, 72), (57, 60, 64, 69), (62, 65, 69, 74), (55, 59, 62, 67)], [0, 2, None, 1, 3, None, 2, None], 3)
def draw(im, t):
    if t < S[1] - .3:
        k = 1 + .03 * math.sin(t * 6)
        if JA: text(im, (540, 215), "東京の落とし物", 128, k); text(im, (540, 385), "[現金だけで45億円!?]", 102, k)
        else: text(im, (540, 215), "Tokyo's LOST CASH", 104, k); text(im, (540, 380), "[Where does it go?]", 110, k)
    if S[1] + D[1] * .1 < t < EV["own"]: text(im, (540, 135), "[どこへ行く!?]" if JA else "[Where to?]", 150, pop(t, S[1] + D[1] * .1) * (1 + .03 * math.sin(t * 7)))
    for k, a, b, bg in (("home", S[2] + D[2] * (.5 if JA else .42), S[3] - .3, "#E8467C"), ("finder", S[3] + D[3] * (.69 if JA else .65), S[4] - .3, "#D98A00"), ("city", S[4] + D[4] * (.45 if JA else .67), S[5] - .3, "#1E9C93")):
        if a < t < b: tag(im, (540, 240), L[k][0], 62, pop(t, a), bg); text(im, (540, 400), "[" + L[k][1] + "]", 150, pop(t, a + .12) * (1 + .02 * math.sin(t * 7)))
    if EV["own"] < t < S[5] - .3: text(im, (540, 90), L["src"], 34, stroke=5)
    c, f = EV["cal"], EV["fin"]
    if c < t < c + (f - c) * .97 - .1:
        n = 1 + (t >= c + (f - c) * .33) + (t >= c + (f - c) * .62); text(im, (540, 300), f"[{n}か月]" if JA else f"[{n} {'MONTH' if n == 1 else 'MONTHS'}]", 130, pop(t, c + (f - c) * (0, .33, .62)[n - 1], .15))
    if EV["chance"] + .1 < t < S[6] - .3: text(im, (540, 270), "[" + L["chance"] + "]", 150, pop(t, EV["chance"] + .1) * (1 + .03 * math.sin(t * 8)))
def s_flap(t, g=.2, f=0): add(sfx, t, noise(.09, .022, 2) * (1 + .8 * np.sin(2 * np.pi * (55 + f) * np.arange(int(.09 * R)) / R)), g)   # お札「バサッ」
def s_coin(t, g=.12, f=2600): add(sfx, t, tone(f, .5, .12, ((1, 1), (1.48, .6), (2.4, .35))), g)
def s_boom(t, g=.8):
    n = int(.7 * R); add(sfx, t, np.sin(2 * np.pi * np.cumsum(np.geomspace(130, 42, n)) / R) * env(n, .2), g)
def s_slide(t, d, g=.4):                                     # 滑り台「シューッ」
    n = int(d * R); x = np.diff(rng.standard_normal(n + 1)); x = np.convolve(x, np.ones(5) / 5, "same") * 2; add(sfx, t, x * np.sin(np.pi * np.arange(n) / n) ** .7, g)
def MUTE(): return [(S[1] - .32, S[1] + .1), (EV["fin"] - .4, EV["fin"] + .05), (EV["chance"] - .3, EV["chance"] + .05)]
def sound():
    s_boom(0, .8); r2 = np.random.default_rng(3)
    for k in range(34): s_flap(k * .026 + r2.uniform(0, .02), .55 * math.exp(-k / 16), r2.uniform(0, 60))         # 冒頭の雪崩
    for a in EV["heap"]:
        b = a + EV["open"] + .6
        if b > .9: s_flap(b, .1, r2.uniform(0, 60)); r2.random() < .4 and s_coin(b, .035, r2.uniform(2300, 3400))
        elif b > 0 and r2.random() < .4: s_coin(b, .07, r2.uniform(2300, 3400))
    s_pop(1.15, 420, .35); s_whoosh(S[1] - .3, .5); s_pop(S[1] + D[1] * .1, 520, .35); s_whoosh(S[1] + D[1] * .45, .35, .9)
    o = EV["own"]; s_slide(o, 1.25, .5); s_whoosh(o + .55, .3); h = o + 1.3; s_tada(h, .13); [s_pop(h + .1 + k * .18, 500 + 70 * k, .2) for k in range(4)]
    for j, (a, b, dt) in enumerate(EV["flow"]):
        t = a + EV["arrive"][j]; k = 0
        while t < b + .3: (s_flap(t, .09, k % 5 * 9) if j == 0 and k % 3 else s_coin(t, .05 if j == 0 else .1, (2300, 2700, 3000)[j] + 170 * (k % 4))); t += dt * (2 if j == 0 else 1); k += 1
    s_whoosh(S[3] - .25, .4); c, f = EV["cal"], EV["fin"]
    for i, k in enumerate((0, .33, .62)): s_flap(c + (f - c) * k, .5, 20); s_tick(c + (f - c) * k + .05, .2); s_pop(c + (f - c) * k, 360 + 90 * i, .3)
    s_whoosh(f - .1, .4, .3); s_tada(f + .35, .13); s_whoosh(S[4] - .25, .4); s_slide(EV["city"] - .6, 1.0, .3); s_ok(EV["city"] + .4, .14)
    s_whoosh(S[5] - .28, .5); s_whoosh(EV["hand"], .4, .5); s_pop(EV["hand"] + .5, 480, .3); a = EV["chance"]; s_boom(a, .8); s_tada(a, .16); [s_coin(a + .45 + k * .11, .09, 2300 + 200 * k) for k in range(6)]
    s_whoosh(S[6] - .28, .5); g = EV["home"]
    for k in range(5): s_pop(S[6] + .1 + k * (g - S[6]) / 5, 330 + 30 * (k % 2), .16)
    s_ok(g + .7, .16); s_tada(g + .75, .1); s_whoosh(EV["loop"] - .3, .4)
    k = EV["loop"] + .15
    while k < END + EV["open"]: s_thud(k, .22); k += 1 / 6                                    # 扉がガタガタ
    s_whoosh(END - .5, .5, .5)
