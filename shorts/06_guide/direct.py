# レストランの星とタイヤ会社：背景・字幕・描き文字・音
BG = [("#FFE27A", "#FFD23F", "burst"), ("#BDE8FF", "#9BD8FA", "dots"), ("#B9B3D9", "#8F88BD", "gloom"), ("#FFC9A8", "#FFB184", "burst"), ("#A8E4FF", "#D9F4FF", "burst"), ("#FFF0B8", "#FFDF7A", "dots"), ("#8FD3FF", "#B5E3FF", "burst"), ("#FFE27A", "#FFD23F", "burst")]
CAP = [[["[レストランの星]"], (.31, ["実は、つけているのは", "[タイヤの会社]です"])], [["1900年ごろ", "[フランス]を走る車は"], (.56, ["[三千台]も", "ありませんでした"])], [["車が走らないと", "[タイヤは減らない]"], (.6, ["つまり、[売れません]"])], [["そこで、[修理屋]や[宿]、", "[食事の場所]を載せた本を"], (.63, ["[無料]で配りました"])],
    [["[旅に出る人]が増えれば"], (.47, ["いつか、[タイヤ]も", "必要になる"])], [["これが、[コンテンツ", "マーケティング]"], (.56, ["[売る前に、役に立つ]"])], [["タイヤを売りたいから"], (.45, ["[旅を楽しく]", "したんです"])]] if JA else [
    [["Those famous", "[restaurant stars?]"], (.54, ["They come from", "a [tire company]"])], [["Around 1900,", "[France] had"], (.5, ["fewer than", "[3,000 cars]"])], [["No driving meant", "[no worn tires]"], (.5, ["And no worn tires", "meant [no sales]"])], [["So they gave away", "a [free guide]"], (.4, ["to [repair shops, hotels],", "and [places to eat]"])],
    [["More [road trips]"], (.4, ["would mean", "[more tires], someday"])], [["That's", "[content marketing]"], (.5, ["[Help first],", "sell later"])], [["To sell tires,"], (.43, ["they made", "[travel better]"])]]
CAP[5][0] = ["これが、[コンテンツ]", "[マーケティング]"] if JA else CAP[5][0]
FLASH = [EV["lift"]]; SHAKE = [(EV["lift"], 34), (EV["thud"], 34), (EV["give"], 20), (EV["hero"], 22), (EV["star"], 12)]
def draw(im, t):
    n = shot(t)
    if n == 0:
        if EV["lift"] <= t < EV["lift"] + .55: focus(im, t, (540, 900), (420, 500), 1.1)
        sfxw(im, t, EV["lift"], .6, (540, 600), tr("パカッ！", "WHAT?!"), 160, WH, -8)
        title(im, t, tr("レストランの星", "RESTAURANT STARS"), tr("タイヤ会社!?", "BY A TIRE MAKER?!")) if t >= .0 else None
        for i in range(2): sfxw(im, t, EV["star"] + .1 + i * .5, .45, ((230, 850)[i], (620, 660)[i]), tr("キラーン", "BLING"), 104, YE, (-12, 12)[i])
    if n == 1:
        tag(im, t, CUT[1] + .15, EV["alone"], (540, 250), tr("1900年ごろ フランス", "FRANCE, AROUND 1900"), 74, BL, WH, -3)
        sfxw(im, t, EV["pas"] - .1, .95, (540, 440), tr("ブロロロ…", "VROOM..."), 170, WH, -6, 12)
        sfxw(im, t, EV["alone"], 9, (540, 360), tr("3000台\nもない", "UNDER\n3,000 CARS"), 170, YE, 4); sfxw(im, t, EV["alone"] + .45, 9, (540, 640), tr("シーン…", "...SILENCE..."), 100, WH, -3, 0)
    if n == 2:
        if t < EV["thud"]: tag(im, t, CUT[2] + .2, 99, (540, 235), tr("走らない＝減らない", "NO DRIVING = NO WEAR"), 70, WH, DK, -3); bubble(im, t, CUT[2] + .75, EV["thud"], (700, 700), tr("ヒマだ…", "So bored..."), (560, 960), 70)
        else: stamp(im, t, EV["thud"], 99, (540, 330), tr("売れない", "NO SALES"), RE, 185, 9)
    if n == 3:
        for i, (a, s) in enumerate(zip(EV["icon"], (tr("修理屋", "REPAIR"), tr("宿", "HOTEL"), tr("食事", "FOOD")))): x, y = anchor(f"i{i}", min(t, EV["give"])); tag(im, t, a, EV["give"], (x, y - 145), s, 56, (BL, GR, RE)[i])
        if t < EV["give"]: tag(im, t, CUT[3] + .2, 99, (540, 235), tr("そうだ、本を作ろう！", "LET'S MAKE A GUIDE!"), 76, YE, DK, -3)
        else:
            if t < EV["give"] + .5: focus(im, t, (540, 1000), (520, 600), 1, WH)
            sfxw(im, t, EV["give"], 9, (540, 330), tr("全部、無料！", "ALL FREE!"), 210, YE, -5)
    if n == 4:
        if t < EV["wear"]: sfxw(im, t, S[4], 9, (540, 340), tr("ブロロロ！", "VROOOM!"), 220, YE, -6, 12)
        else: sfxw(im, t, EV["wear"], 9, (540, 340), tr("すり減る〜！", "WEARING OUT!"), 180, WH, 5, 10)
        rg = random.Random(int(t * 12)); d = ImageDraw.Draw(im)
        for i in range(9): y = rg.randint(520, 1300); x = rg.randint(-200, 900); d.line((x, y, x + rg.randint(160, 420), y), fill=WH, width=rg.choice((5, 8)))
    if n == 5:
        tag(im, t, CUT[5] + .15, 99, (540, 220), tr("コンテンツマーケティング", "CONTENT MARKETING"), 72, YE, DK, -2)
        tag(im, t, EV["left"], 99, (290, 1235), tr("①役に立つ", "1. HELP"), 64, "#2E8B7A"); tag(im, t, EV["right"], 99, (790, 1235), tr("②売る", "2. SELL"), 64, RE)
        sfxw(im, t, EV["left"], 99, (290, 450), tr("先！", "FIRST!"), 150, "#7FE3FF", -8); sfxw(im, t, EV["right"], 99, (790, 450), tr("あと！", "LATER!"), 150, YE, 8)
    if n == 6:
        if t >= EV["hero"]: sfxw(im, t, EV["hero"], 9, (540, 310), tr("いい旅を！", "BON VOYAGE!"), 215, YE, -4)
        else: tag(im, t, CUT[6] + .1, 99, (540, 310), tr("タイヤを売りたいから…", "TO SELL TIRES..."), 70, WH, DK, -3)
    if n == 7: title(im, t, tr("レストランの星", "RESTAURANT STARS"), tr("タイヤ会社!?", "BY A TIRE MAKER?!"))
def sound():
    for i in range(4): s_step(.02 + i * .07, .4, 2)
    add(sfx, EV["lift"], tone(1568, 1.1, .3, BELL), .3); s_boom(EV["lift"], .8); s_whoosh(EV["lift"] + .1, .8); s_horn(EV["lift"] + .28, .22); s_star(EV["star"], .24); s_star(EV["star"] + .55, .16); s_pop(EV["turn"], 380)
    for c in CUT[1:]: s_whoosh(c, .7)
    s_engine(EV["pas"] - .35, 1.7, .5, 34, 62); s_horn(EV["pas"] + .35, .16); quiet(EV["alone"] + .4, CUT[2]); s_stamp(EV["alone"], .6)
    n = int(1.0 * R); add(sfx, EV["alone"] + .45, np.convolve(rng.standard_normal(n), np.ones(50) / 50, "same") * 7 * np.sin(np.pi * np.linspace(0, 1, n)) ** 2 * .25, .5)
    s_pop(CUT[2] + .75, 280); s_stamp(EV["thud"], 1.1); s_fail(EV["thud"] + .12)
    for i, a in enumerate(EV["icon"]): s_pop(a, 420 * (1, 1.26, 1.5)[i], .5, (i - 1) * .5); s_coin(a + .05, .08)
    s_riser(EV["give"] - .5, EV["give"] - .03, .2); s_tada(EV["give"], .4); s_boom(EV["give"], .5)
    for i in range(12): s_paper(EV["give"] + .08 + i * .075, .5, (i % 5 - 2) * .4)
    s_engine(CUT[4], 1.6, .5, 40, 88, -.3); s_engine(CUT[4] + .7, 2.1, .4, 52, 100, .3); s_horn(CUT[4] + .35, .2); add(sfx, EV["wear"], sweep(900, 700, .5, .3, SAW), .14); s_boing(EV["wear"] + .1, .25)
    s_star(EV["left"], .2); s_stamp(EV["left"], .5); s_coin(EV["right"], .3, .4); s_coin(EV["right"] + .15, .24, .4); s_stamp(EV["right"], .5)
    s_engine(CUT[6] + .1, 2, .35, 40, 80); s_tada(EV["hero"], .45); s_star(EV["hero"] + .1, .24); s_horn(EV["hero"] + .6, .16); s_boom(EV["hero"], .5)
def lead(t, f, g):
    """鐘と車の警笛をまぜた、フランスの街角ふうの音"""
    add(mus, t, tone(f, .3, .12, ((1, 1), (2, .6), (3, .45), (4, .2), (5, .15))) * (1 + .15 * np.sin(2 * np.pi * 6 * np.arange(int(.3 * R)) / R)), .2 * g, .25, True); add(mus, t, tone(f * 2, .25, .06, BELL), .07 * g, -.3, True)
SONG = (57, 14, lambda t: 1 if t < CUT[2] else 0 if t < EV["icon"][0] else 1 if t < EV["give"] else 2, lead)
