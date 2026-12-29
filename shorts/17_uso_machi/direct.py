"""地図にだけある町：描き文字・吹き出し・字幕・音（overlay.py から読み込まれる）"""
exec(open(f"{V}/../common/comic_talk.py").read(), globals())
CAP = caps([(0, 0, 1, ["この町"]), (0, 1, 2, ["[地図には]あるのに"]), (0, 2, 3, ["行っても", "[何もありません]"]), (1, 0, 1, ["約100年前"]), (1, 1, 2, ["アメリカの地図会社が"]), (1, 2, 3, ["わざと描いた", "[ウソの町]です"]), (2, 0, 1, ["ねらいは"]), (2, 1, 2, ["地図を[丸写し]する人を"]), (2, 2, 3, ["[見つけること]"]),
    (3, 0, 1, ["やがて"]), (3, 1, 2, ["ライバルの地図に"]), (3, 2, 3, ["[同じ町]がのりました"]), (4, 0, 1, ["ところが相手は"]), (4, 1, 2, ["その町は[本当にある]"]), (4, 2, 3, ["と言い返します"]), (5, 0, 1, ["なんと"]), (5, 1, 2, ["地図を見た誰かが"]), (5, 2, 3, ["その名前の[建物]を", "作っていた"]), (5, 3, 4, ["と言われています"]), (6, 0, 1, ["[大事な作品]には"]), (6, 1, 2, ["[自分だけの印]を", "残しておく。"])],
   [(0, 0, 1, ["This town is", "[on the map]"]), (0, 1, 2, ["But go there, and", "there's [nothing]"]), (1, 0, .4, ["About 100 years ago"]), (1, .4, 1, ["an American map", "company [made it up]"]), (1, 1, 2, ["[On purpose]"]), (2, 0, 1, ["It was a [trap]"]), (2, 1, 2, ["to catch anyone", "[copying] their map"]),
    (3, 0, 1, ["Then one day"]), (3, 1, 2, ["the [same town] showed", "up on a rival's map"]), (4, 0, 1, ["[Gotcha!]", "But the rival said"]), (4, 1, 2, ["that town is [real]"]), (5, 0, 1, ["The story goes"]), (5, 1, 2, ["someone saw the map"]), (5, 2, 3, ["and put up a [building]", "with that name"]), (6, 0, .45, ["So leave your own", "[secret mark]"]), (6, .45, 1, ["on the [work you love.]"])])
def title(im, t):
    k = 1 + .025 * math.sin(t * 7); text(im, (540, 170), L("地図にあるこの町", "THIS TOWN"), L(108, 130), k); text(im, (540, 325), L("[存在しない!?]", "[DOESN'T EXIST?!]"), L(142, 112), k)
def draw(im, t):
    t = fidx(t) / T["fps"]; c = EV["cut"]; q = lambda a, d=.2: pop(t, a, d); w = 1 + .06 * math.sin(t * 22)
    if t < EV["go"] or t >= EV["drop"]:
        title(im, t)
        if at("pin", t): tag(im, (at("pin", t)[0] + 210, at("pin", t)[1] + 95), "AGLOE", 64, 1, "#FF3B3B")
    elif t < c[1]:
        if t > EV["nai"]: shout(im, (540, 280), L("町が、ない!!", "NO TOWN!!"), L(170, 210), q(EV["nai"]) * w, 6)
        else: shout(im, (540, 290), L("ヒュ〜〜…", "WHOOO..."), 170, q(EV["go"]), -6, "#8FB6D9")
    elif t < c[2]:
        if t < EV["put"]: tag(im, (540, 170), L("約100年前", "ABOUT 100 YEARS AGO"), L(92, 72), q(c[1] + .08), "#3A86FF")
        else: shout(im, (540, 230), L("ウソの町!!", "FAKE TOWN!!"), L(190, 190), q(EV["put"]) * w, 6, "#8338EC")
        if c[1] + .7 < t < EV["put"] - .2: bubble(im, (560, 460), L("ふっふっふ…", "Heh heh..."), 66, q(c[1] + .7), (at("mk", t)[0], at("mk", t)[1] + 10))
        note(im, L("※最初に載った年は資料で異なります", "*Sources differ on the exact year"))
    elif t < c[3]:
        if t < EV["trap"]: shout(im, (540, 280), L("コソコソ…", "SNEAK SNEAK..."), L(180, 150), q(c[2] + .08), -6, "#C9D4FF", "#2B3266")
        else: shout(im, (540, 230), L("ワナでした!!", "IT'S A TRAP!!"), L(168, 175), q(EV["trap"]) * w, 6)
    elif t < c[4]:
        if t < EV["same"]:
            for n, s, col in (("a", L("本物の地図", "THE ORIGINAL"), "#3A86FF"), ("b", L("ライバルの地図", "THE RIVAL'S MAP"), "#8338EC")):
                if at(n, t): tag(im, (540, at(n, t)[1] - 10), s, 56, q(c[3] + .25), col)
        else: shout(im, (540, 190), L("同じ町だ!!", "SAME TOWN!!"), L(190, 190), q(EV["same"]) * w, 5)
    elif t < c[5]:
        if t < EV["say"]: shout(im, (540, 270), L("見つけたぞ!!", "GOTCHA!!"), L(165, 230), q(c[4] + .05) * w, 6)
        elif t > EV["no"]: shout(im, (540, 170), L("ええっ!?", "WHAT?!"), 190, q(EV["no"]) * w, 7, "#3A86FF")
        if t > EV["say"] + .15 and at("rv", t): bubble(im, (540, 1085), L("その町、本当にありますよ?", "That town is real."), L(56, 66), q(EV["say"] + .15), (at("rv", t)[0], at("rv", t)[1] + 5))
    elif t < c[6]:
        if t < EV["lk"]: shout(im, (540, 270), L("まさか…!?", "NO WAY...?!"), L(180, 185), q(c[5] + .05) * w, 5)
        elif t > EV["up"]: shout(im, (540, 240), L("ホントに建った!!", "NOW IT'S REAL!!"), L(122, 155), q(EV["up"]) * w, 5)
        elif at("trv", t): bubble(im, (560, 560), L("地図ではここが町…", "The map says it's here..."), 58, q(EV["lk"] + .1), (at("trv", t)[0] + 40, at("trv", t)[1]))
        note(im, L("※どんな建物だったかは諸説あります", "*Accounts differ on what was built"))
    else:
        text(im, (540, 175), L("大事な作品には", "PROTECT YOUR WORK"), L(108, 84), q(c[6] + .08))
        if t > EV["mark"]: shout(im, (540, 350), L("自分だけの印!!", "LEAVE YOUR MARK!!"), L(145, 145), q(EV["mark"]) * w, 4)
MUSIC = ([(57, 60, 64, 69), (62, 65, 69, 74), (60, 64, 67, 72), (64, 68, 71, 76)], [0, None, 1, 2, None, 3, 2, None], 0)
def s_wind(t, d, g=.3): n = int(d * R); z = np.convolve(rng.standard_normal(n), np.ones(70) / 70, "same") * 3; add(sfx, t, z * np.sin(np.pi * np.arange(n) / n) + .08 * np.sin(2 * np.pi * np.cumsum(620 + 160 * np.sin(np.arange(n) / R * 4)) / R) * np.sin(np.pi * np.arange(n) / n), g)
def sound():
    c, e = EV["cut"], EV; s_boom(0, .9); [s_boing(.45 + k * .52, 420, .14) for k in range(int((e["go"] - .6) / .52))]; s_wind(e["go"], min(1.6, c[1] - e["go"]), .6); s_boom(e["nai"], .7); s_sad(e["nai"] + .2, .2)
    s_pop(c[1] + .08, 400, .3); k = 0
    while c[1] + .4 + k * .17 < e["put"] - .35: add(sfx, c[1] + .4 + k * .17, noise(.09, .04, 3), .12); k += 1
    s_whoosh(e["put"] - .35, .4, .35); s_boom(e["put"], .8); s_glint(e["put"] + .1); [s_tick(c[2] + .1 + k * .2, .22) for k in range(int((e["trap"] - c[2] - .1) / .2))]; s_ring(e["trap"] + .05, .6, .07); s_boom(e["trap"], .9)
    s_whoosh(c[3], .35, .3); s_whoosh(c[3] + .1, .3, .3); s_riser(e["same"] - .4, .4, .3); s_boom(e["same"], 1); s_ng(e["same"] + .15, .2); s_boom(c[4] + .05, .5); s_whoosh(e["say"] - .05, .3, .3); s_pop(e["say"] + .15, 520, .3); s_boing(e["no"], 300, .3); s_boom(e["no"], .5)
    s_boom(c[5] + .05, .5); s_pop(e["lk"] + .1, 460, .25); s_whoosh(e["up"] - .3, .5, .3); s_boom(e["up"], 1.1); s_tada(e["up"] + .12, .17); s_whoosh(e["mark"] - .25, .4, .25); s_thud(e["mark"], .9); s_boom(e["mark"], .5); s_glint(e["mark"] + .15, .14); s_whoosh(e["drop"] - .05, .5, .35)
def gate(tt): e, c = EV, EV["cut"]; return gates(tt, (0, .5, 0), (e["go"], c[1], .1), (e["same"] - .4, e["same"] + .1, 0), (e["say"], e["no"], .3), (c[5], e["up"], .25), (e["mark"] - .25, e["mark"], 0))
