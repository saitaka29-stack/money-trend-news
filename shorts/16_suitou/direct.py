"""燃えた車と水筒：描き文字・吹き出し・字幕・音（overlay.py から読み込まれる）"""
exec(open(f"{V}/../common/comic_talk.py").read(), globals())
CAP = caps([(0, 0, 1, ["[火事で燃えた車]"]), (0, 1, 2, ["なのに"]), (0, 2, 3, ["中の[水筒]には"]), (0, 3, 4, ["[氷]が残っていました"]), (1, 0, 1, ["2023年"]), (1, 1, 2, ["アメリカで", "[本当にあった話]"]), (2, 0, 1, ["持ち主が動画をのせると"]), (2, 1, 2, ["再生は[数千万回]"]),
    (3, 0, 1, ["すると"]), (3, 1, 2, ["水筒の会社の[社長]が"]), (3, 2, 3, ["[動画で返事]をします"]), (4, 0, 1, ["[水筒]を送ります"]), (4, 1, 2, ["それと"]), (4, 2, 3, ["[新しい車も]"]), (4, 3, 4, ["プレゼント", "させてください"]),
    (5, 0, 1, ["この返事がまた話題に"]), (5, 1, 2, ["水筒の[強さ]が"]), (5, 2, 3, ["[世界中]に", "広まりました"]), (6, 0, 1, ["[最高の広告]は"]), (6, 1, 2, ["お客さんへの"]), (6, 2, 3, ["[すばやい返事]です。"])],
   [(0, 0, 1, ["This car [burned down]"]), (0, 1, 2, ["But the cup inside", "still had [ice] in it"]), (1, 0, 1, ["This [really happened]", "in America"]), (1, 1, 2, ["in 2023"]), (2, 0, 1, ["The owner", "posted a video"]), (2, 1, 2, ["It got [tens of millions]", "of views"]),
    (3, 0, .38, ["Then the [president]"]), (3, .38, 1, ["of the cup company", "[replied]"]), (3, 1, 2, ["with his [own video]"]), (4, 0, 1, ["We'll send you", "some [cups]"]), (4, 1, 2, ["And we'd love to", "[replace your car]"]), (5, 0, 1, ["That reply", "[went viral] too"]), (5, 1, 2, ["and everyone saw", "how [tough] the cup was"]), (6, 0, .45, ["The [best ad] is"]), (6, .45, 1, ["a [fast, kind] reply."])])
def title(im, t):
    k = 1 + .025 * math.sin(t * 7); text(im, (540, 170), L("車は全焼。でも水筒の", "CAR: DESTROYED."), L(96, 100), k); text(im, (540, 320), L("[氷は無事!?]", "[ICE: STILL HERE?!]"), L(180, 100), k)
def draw(im, t):
    t = fidx(t) / T["fps"]; c = EV["cut"]; q = lambda a, d=.2: pop(t, a, d); w = 1 + .06 * math.sin(t * 22)
    if t < EV["icein"] or t >= EV["drop"]:
        if t < 5: shout(im, (250, 560), L("ゴォォッ!!", "FWOOSH!!"), 130, w, 10, "#FF7A1A")
        title(im, t)
    elif t < c[1]:
        if t > EV["ding"]: shout(im, (540, 270), L("カランッ♪", "CLINK CLINK!"), L(176, 170), q(EV["ding"]) * w, 7, "#2A9DF4")
        else: tag(im, (540, 230), L("中をのぞくと…", "LOOK INSIDE..."), 80, q(EV["icein"]), "#3A86FF")
    elif t < c[2]:
        tag(im, (540, 170), L("2023年 アメリカ", "USA, 2023"), 88, q(c[1] + .08), "#3A86FF")
        if t > EV["real"]: shout(im, (540, 390), L("実話です!!", "TRUE STORY!!"), L(190, 170), q(EV["real"]) * w, 5)
        elif at("own", t): bubble(im, (640, 470), L("うそでしょ!?", "NO WAY!?"), 70, q(c[1] + .15), (at("own", t)[0], at("own", t)[1] - 10), True)
    elif t < c[3]:
        u = max(0, min(1, (t - EV["c0"]) / (EV["c1"] - EV["c0"]))); n = int(10 ** (2 + 5.4 * u))
        if u < 1: text(im, (540, 190), f"[{n:,}]", 150)
        else: shout(im, (540, 230), L("数千万回!!", "TENS OF MILLIONS!!"), L(200, 135), q(EV["c1"]) * w, 5)
        tag(im, (540, 385), L("再生回数", "VIEWS"), 58, q(c[2] + .08), "#FF3B3B"); note(im, L("※報道では約7500万〜8000万回", "*Reports range from about 75M to 80M+"))
    elif t < c[4]:
        if t < EV["popo"]: shout(im, (540, 270), L("ピコンッ!", "DING!"), 190, q(c[3] + .1) * w, 8, "#8338EC")
        else: shout(im, (540, 230), L("社長から返信!!", "THE BOSS REPLIED!!"), L(142, 135), q(EV["popo"]) * w, 5)
    elif t < c[5]:
        if at("prs", t): bubble(im, (540, max(130, at("prs", t)[1] - 190)), L("水筒を送ります!", "Free cups for you!"), 66, q(c[4] + .1), (at("prs", t)[0] + 20, at("prs", t)[1] - 5))
        if t > EV["gift"]: shout(im, (600, 1080), L("車も!?", "AND A CAR?!"), L(190, 160), q(EV["gift"]) * w, 7)
        elif t > EV["b4"] + .2: shout(im, (600, 1130), L("さらに…!?", "AND...?!"), 140, q(EV["b4"] + .2), 5, "#8338EC")
        note(im, L("※動画での申し出。セリフは要約です", "*Offered in his video. Lines are paraphrased"))
    elif t < c[6]:
        shout(im, (540, 190), L("また大バズり!!", "VIRAL AGAIN!!"), L(145, 175), q(c[5] + .1) * w, 5)
        if t > EV["hit"] and at("cup", t): shout(im, (270, 1130), L("カーン!!", "CLANG!!"), 140, q(EV["hit"]) * w, 12, "#FFE03A")
    else:
        if t < EV["h6"]: shout(im, (540, 270), L("ダダダッ!!", "ZOOM!!"), L(190, 210), q(c[6] + .05) * w, 8)
        else: text(im, (540, 175), L("最高の広告は", "THE BEST AD?"), L(110, 116), q(EV["h6"])); shout(im, (540, 350), L("すばやい返事!!", "A FAST REPLY!!"), L(145, 160), q(EV["h6"] + .12) * w, 4)
MUSIC = ([(64, 67, 71, 76), (60, 64, 67, 72), (67, 71, 74, 79), (62, 66, 69, 74)], [0, None, 2, 1, None, 3, 2, 1], 0)
def s_ice(t, g=.2): [add(sfx, t + k, tone(f, .5, .12, BELL), g) for k, f in ((0, 2637), (.09, 3136), (.2, 2349), (.29, 2960))]
def s_fire(t, d, g=.3):
    n = int(d * R); z = np.convolve(rng.standard_normal(n), np.ones(60) / 60, "same") * 3; z *= .7 + .3 * np.interp(np.arange(n), np.arange(0, n + 2000, 2000), rng.random(len(np.arange(0, n + 2000, 2000)))); z *= np.minimum(1, (n - np.arange(n)) / 3000); add(sfx, t, z, g)
def sound():
    c, e = EV["cut"], EV; s_boom(0, .9); s_fire(0, e["icein"], .22); s_whoosh(e["icein"] - .05, .35, .3); s_pop(e["icein"], 420, .25); s_ice(e["ding"], .26); s_ice(e["ding"] + .5, .13)
    s_pop(c[1] + .08, 400, .3); s_ng(c[1] + .15, .15); s_boom(e["real"], .7); s_tada(e["real"] + .05, .13); s_whoosh(c[2] - .05, .3, .3); n = 24; [s_pop(e["c0"] + (e["c1"] - e["c0"]) * (k / n) ** .7, 360 + 26 * k, .13) for k in range(n)]; s_boom(e["c1"], .8); s_tada(e["c1"] + .05, .16)
    s_ok(c[3] + .1, .3); s_riser(e["popo"] - .3, .3, .3); s_boom(e["popo"], .8); s_tada(e["popo"] + .05, .14); s_pop(c[4] + .1, 520, .3); s_whoosh(e["b4"] - .05, .3, .3); s_whoosh(e["gift"] - .3, .5, .3); s_boom(e["gift"], 1); s_glint(e["gift"] + .15)
    s_boom(c[5] + .1, .5); [s_pop(c[5] + .2 + k * .12, 420 + 60 * k, .16) for k in range(6)]; s_whoosh(e["b5"] - .05, .3, .3); k = 0
    while e["hit"] + k * .616 < c[6] - .1: add(sfx, e["hit"] + k * .616, tone(1480, .7, .16, BELL), .22); s_thud(e["hit"] + k * .616, .4); k += 1
    s_whoosh(c[6], .5, .6); k = 0
    while c[6] + k * .11 < e["h6"]: s_pop(c[6] + k * .11, 260 + 40 * (k % 2), .14); k += 1
    s_boom(e["h6"] + .12, .8); s_tada(e["h6"] + .2, .16); s_glint(e["h6"] + .5, .09); s_whoosh(e["drop"] - .05, .5, .35)
def gate(tt): e, c = EV, EV["cut"]; return gates(tt, (0, e["ding"] + .3, 0), (e["c1"] - .1, e["c1"], 0), (c[3], e["popo"], .2), (e["b4"], e["gift"], .15), (e["h6"] - .2, e["h6"] + .12, 0))
