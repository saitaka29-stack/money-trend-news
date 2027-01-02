"""クロムハーツ：描き文字・吹き出し・字幕・音（overlay.py から読み込まれる）"""
exec(open(f"{V}/../common/comic_talk.py").read(), globals())
CAP = caps([(0, 0, 2, ["[クロムハーツ]は、", "なぜ[高い]?"]), (0, 2, 4, ["[銀の値段]だけでは、", "ありません"]), (1, 0, 2, ["多くのブランドは、", "[ネット]で売り、"]), (1, 2, 3, ["[広告]もたくさん", "出します"]), (2, 0, 1, ["でも[この会社]は、"]), (2, 1, 2, ["[ネット通販]に頼らず、"]), (2, 2, 2.55, ["[大きな広告]も", "めったに出さない"]), (2, 2.55, 3, ["と言われています"]),
    (3, 0, 1, ["[アクセサリー]を", "作るのは、"]), (3, 1, 2, ["主にハリウッドの", "[自社工場]"]), (4, 0, 1, ["[経営者]の1人は、"]), (4, 1, 2, ["作る物を[自分たちで]", "[管理]したい、"]), (4, 2, 3, ["と話しています"]), (5, 0, 1, ["[簡単に出回らない]から、"]), (5, 1, 3, ["[欲しい気持ち]が、", "冷めにくい"]), (6, 0, 1, ["[ブランドの価値]を", "守るのは、"]), (6, 1, 2, ["[断る力]です"])],
   [(0, 0, 1, ["Why is [Chrome Hearts]", "so [expensive?]"]), (0, 1, 2, ["It's not just", "[the silver]"]), (1, 0, 1, ["Most brands", "[sell online,]"]), (1, 1, 2, ["and run", "[lots of ads]"]), (2, 0, .5, ["But this one"]), (2, .5, 1, ["is known for skipping", "[online sales,]"]), (2, 1, 2, ["and it rarely runs", "[big ads]"]),
    (3, 0, .5, ["Its jewelry is", "mostly made in"]), (3, .5, 1, ["its own", "[Hollywood factory]"]), (4, 0, .5, ["One of the [owners]"]), (4, .5, 1, ["says they want to", "[control what they make]"]), (5, 0, 1, ["It's [hard to get,]"]), (5, 1, 2, ["so people", "[keep wanting it]"]), (6, 0, 1, ["Sometimes,"]), (6, 1, 1.55, ["a brand's [real power]"]), (6, 1.55, 2, ["is [saying NO]"])])
def title(im, t):
    k = 1 + .025 * math.sin(t * 7)
    if JA: text(im, (540, 155), "クロムハーツは", 122, k); text(im, (540, 316), "[なぜ高い!?]", 166, k)
    else: text(im, (540, 160), "CHROME HEARTS", 116, k); text(im, (540, 310), "[WHY SO EXPENSIVE?]", 92, k)
def draw(im, t):
    t = fidx(t) / T["fps"]; c, e = EV["cut"], EV; q = lambda a, d=.2: pop(t, a, d); w = 1 + .06 * math.sin(t * 22)
    if t < c[1] or t >= e["loop"]:
        title(im, t)
        if e["slam"] < t < e["sil"] - .1: shout(im, (540, 480), L("ドーン!!", "BAM!!"), L(120, 150), q(e["slam"]) * w, -6)
    elif t < c[2]:
        if t < e["ads"]: tag(im, (540, 215), L("よくあるブランド", "MOST BRANDS"), 92, q(c[1] + .05), "#3A86FF"); tag(im, (540, 365), L("ネットでポチッ", "SOLD ONLINE"), 74, q(c[1] + .5), "#D8324A")
        else: tag(im, (230, 110), L("ネット販売", "ONLINE"), 60, 1, "#3A86FF"); shout(im, (540, 1040), L("広告、広告!!", "ADS! ADS! ADS!"), L(130, 130), q(e["ads"]) * w, 4)
    elif t < c[3]:
        if t < e["k1"]: tag(im, (540, 215), L("でも、この会社は…", "BUT THIS ONE…"), 88, q(c[2] + .05), "#4B3B78")
        elif t < e["k2"]: shout(im, (540, 225), L("いりません!", "NO THANKS!"), L(165, 180), q(e["k1"]) * w, 5)
        else: shout(im, (540, 225), L("広告も控えめ!", "NOPE!"), L(140, 230), q(e["k2"]) * w, -5)
        note(im, L("※海外メディアの記事による。例外もあります", "*Based on media reports; exceptions exist"))
    elif t < c[4]:
        if t < e["fac"]: tag(im, (540, 215), L("どこで作ってる?", "MADE WHERE?"), 92, q(c[3] + .05), "#8A4B2A")
        else: shout(im, (540, 215), L("自分たちで作る!", "MADE IN-HOUSE!"), L(128, 138), q(e["fac"]) * w, 4)
    elif t < c[5]:
        if t < e["ctrl"]: tag(im, (540, 215), L("経営者の考え", "THE OWNER'S RULE"), 92, q(c[4] + .05), "#1F9E74")
        else: p = at("m", t); bubble(im, (540, 420), L("自分たちで管理!", "We control it!"), L(84, 92), q(e["ctrl"]), (p[0], p[1] + 10))
        note(im, L("※WWD（2019年）の記事より要約", "*Summarized from WWD (2019)"))
    elif t < c[6]:
        if t < e["want"]: tag(im, (540, 215), L("簡単には出回らない", "HARD TO GET"), 86, q(c[5] + .05), "#8E3B52")
        else: shout(im, (540, 215), L("欲しい〜!!", "I WANT IT!!"), L(180, 170), q(e["want"]) * w, 5, "#FF3D7F")
    elif t < e["no"]: tag(im, (540, 215), L("ブランドの価値を守るのは…", "REAL POWER IS…"), L(70, 76), q(c[6] + .05), "#D8324A")
    else: shout(im, (540, 215), L("断る力!!", "SAY NO!"), L(200, 210), q(e["no"]) * w, 4)
# ---------- 音 ----------
MUSIC = ([(57, 60, 64, 69), (53, 57, 60, 65), (55, 59, 62, 67), (52, 56, 59, 64)], [0, 2, None, 1, 3, None, 2, None], 0)
def s_clang(t, g=.16): add(sfx, t, tone(1480, .5, .1, ((1, 1), (1.51, .6), (2.7, .35))), g); s_thud(t, g * 1.6)
def sound():
    c, e = EV["cut"], EV; s_whoosh(0, .5, .28); s_boom(e["slam"], 1.1); s_boing(e["slam"] + .05, 160, .3); s_pop(e["sil"] - .05, 420, .4); s_glint(e["sil"], .14); s_boom(e["sil"], .5)
    s_whoosh(c[1] - .05, .4, .3); s_pop(c[1] + .05, 420); s_coin(c[1] + .5, .15); [s_pop(e["ads"] + .07 * k, 360 + 60 * k, .34) for k in range(7)]; s_boom(e["ads"], .6)
    s_pop(c[2] + .05, 300)
    for a in (e["k1"], e["k2"]): s_boom(a, .8); s_ng(a, .25); s_jet(a + .02, .7, .4)
    [s_clang(c[3] + .385 * k, .12) for k in range(int((c[4] - c[3]) / .385))]; s_boom(e["fac"], .6); s_glint(e["fac"] + .1, .09)
    s_whoosh(c[4] - .05, .4, .3); s_thud(e["ctrl"], .6); s_tada(e["ctrl"] + .03, .13); s_pop(c[5] + .05, 380); s_riser(e["want"] - .45, .4, .3); [s_pop(e["want"] + .13 * k, 440 + 50 * k, .25) for k in range(8)]; s_tada(e["want"], .12)
    s_whoosh(c[6] - .05, .4, .3); s_riser(e["no"] - .5, .45, .35); s_boom(e["no"] + .1, 1.2); s_ng(e["no"] + .12, .25); s_tada(e["no"] + .5, .16); s_whoosh(e["loop"] - .05, .5, .35)
def gate(tt): e = EV; return gates(tt, (0, e["slam"] + .3, 0), (e["k1"] - .15, e["k1"] + .1, 0), (e["k2"] - .15, e["k2"] + .1, 0), (e["no"] - .25, e["no"] + .1, 0))
