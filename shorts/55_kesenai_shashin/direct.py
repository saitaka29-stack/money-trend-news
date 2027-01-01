"""消そうとした写真：漫画の描き文字・吹き出し・字幕・音（overlay.py から読み込まれる）"""
exec(open(f"{V}/../common/comic_talk.py").read(), globals())
if JA: _c = [(0, 0, 1, ["この写真が", "ダウンロードされたのは"]), (0, 1, 2, ["[たった6回]でした"]), (1, 0, 1, ["写っていたのは"]), (1, 1, 2, ["海辺に立つ"]), (1, 2, 3, ["[大スターの家]"]), (2, 0, 1, ["本人は"]), (2, 1, 2, ["「[消して！]」と"]), (2, 2, 3, ["[大きな裁判]を", "起こします"]),
    (3, 0, 1, ["すると", "[ニュース]になり"]), (3, 1, 2, ["[1か月]で"]), (3, 2, 3, ["[42万人]がサイトへ"]), (4, 0, 1, ["しかも"]), (4, 1, 2, ["最初の[6回]のうち"]), (4, 2, 3, ["[2回]は"]), (4, 3, 4, ["[本人の弁護士]でした"]), (5, 0, 1, ["裁判にも[負けて]"]), (5, 1, 3, ["[相手の弁護士代]まで", "払うことに"]),
    (6, 0, 1, ["[消したい]ものほど"]), (6, 1, 2, ["騒ぐと[広まる]"]), (6, 2, 4, ["これが、", "[炎上の仕組み]です。"])]
else: _c = [(0, 0, .52, ["This photo had been"]), (0, .52, 1, ["downloaded just", "[six times]"]), (1, 0, .6, ["It showed", "[a superstar's house]"]), (1, .6, 1, ["by the sea"]), (2, 0, 1, ["\"[Delete it!]\""]), (2, 1, 1.4, ["said the star,"]), (2, 1.4, 2, ["and filed", "[a huge lawsuit]"]),
    (3, 0, 1, ["It made [the news]"]), (3, 1, 1.3, ["In [one month,]"]), (3, 1.3, 2, ["[420,000 people]", "visited the site"]), (4, 0, 1, ["And those first", "[six downloads?]"]), (4, 1, 1.45, ["[Two] were"]), (4, 1.45, 2, ["the star's", "[own lawyers]"]), (5, 0, .36, ["The star [lost,]"]), (5, .36, 1, ["and had to pay the", "[other side's legal fees]"]),
    (6, 0, 1, ["The harder you", "[try to hide it,]"]), (6, 1, 2, ["the faster", "[it spreads]"]), (6, 2, 3, ["That's how things", "[go viral.]"])]
CAP = [(i, _t(i, a) / D[i], _t(i, b) / D[i], C, l) for i, a, b, l in _c]
def title(im, t):
    k = 1 + .025 * math.sin(t * 7)
    if JA: text(im, (540, 170), "消そうとした写真、", 110, k); text(im, (540, 325), "[42万人が見た!?]", 130, k)
    else: text(im, (540, 170), "TRIED TO DELETE IT.", 94, k); text(im, (540, 320), "[420,000 SAW IT!]", 112, k)
RT = [EV["rub"] + (EV["fire"] - .1 - EV["rub"]) * i / 5 for i in range(5)]
def draw(im, t):
    t = fidx(t) / T["fps"]; c = EV["cut"]; e = EV; q = lambda a, d=.2: pop(t, a, d); w = 1 + .06 * math.sin(t * 22)
    if t < c[1]:
        if t < e["six"]:
            title(im, t); shout(im, (760, 620), L("消えろ!!", "DELETE!!"), 165, q(e["land"]) * w, 10)
            if t > e["land"] + .3: shout(im, (250, 1420), L("ゴシゴシ!", "RUB RUB!"), 110, q(e["land"] + .3) * w, -6, "#2F6BFF")
        else: shout(im, (540, 250), L("たった6回", "ONLY 6"), L(210, 260), q(e["six"] + .05), 0, "#FFE03A", "#FFFFFF"); text(im, (540, 450), L("ダウンロード数", "DOWNLOADS"), 72, q(e["six"] + .2)); shout(im, (830, 720), L("ぽつーん…", "SO ALONE..."), 84, q(e["six"] + .4), -6, "#C9D4FF", "#2B3266")
    elif t < c[2]:
        if t > e["shot"]:
            h = at("hc", t); f = t - e["shot"]
            if f < .3: im.paste(Image.blend(im, Image.new("RGB", im.size, "white"), max(0, .85 - f * 2.8)))
            shout(im, (360, 360), L("パシャッ!", "SNAP!"), 190, q(e["shot"]) * w if t < e["house"] + .1 else 0, 8, "#2F6BFF")
        if t > e["house"] + .1: s = at("hb", t); text(im, (540, 230), L("[大スター]の家!", "[A STAR'S] HOUSE!"), 104, q(e["house"] + .1))
    elif t < c[3]:
        if t < e["erase"]: bubble(im, (540, 330), L("うちが写ってる!?", "Is that MY house?!"), 78, q(c[2] + .05), (540, 560))
        elif t < e["hit"] - .5: shout(im, (540, 290), L("消して!!", "DELETE IT!!"), L(235, 200), q(e["erase"]) * w, 7)
        else: shout(im, (540, 165), L("消して!!", "DELETE IT!!"), L(170, 150), w, 7); shout(im, (540, 1110), L("裁判だ!!", "LAWSUIT!!"), L(200, 190), q(e["hit"]) * w, -6, "#FFE03A", "#FFFFFF")
    elif t < c[4]:
        if t < e["rush"]: shout(im, (540, 270), L("ニュースに!!", "ON THE NEWS!!"), L(170, 160), q(c[3] + .35) * w, 6)
        else:
            u = ease_(t, e["rush"], e["fill"] + .7 - e["rush"]); n = int(6 + 419994 * u ** 2); s = f"{n // 10000}万人" if JA and n >= 10000 else f"{n:,}" + L("人", "")
            text(im, (540, 190), L("1か月で", "IN 1 MONTH"), 86); text(im, (540, 350), f"[{s}]", 200, 1 + .08 * (math.sin(t * 24) if u < 1 else 1.5 * (1 - q(e["fill"] + .7, .25))))
            if u > .5: shout(im, (540, 1400), L("ドドドドド!", "STAMPEDE!"), 150, q(e["fill"]) * w, -5)
    elif t < c[5]:
        if t < e["two"]: text(im, (540, 250), L("最初の[6回]…", "FIRST [6]..."), 140, q(c[4] + .1))
        elif t < e["law"]: text(im, (540, 250), L("[2回]は…?", "[TWO] OF THEM..."), L(160, 110), q(e["two"])); [shout(im, (at(k, t)[0], at(k, t)[1] - 90), "!?", 130, q(e["two"] + .05) * w, 6) for k in ("a", "b")]
        else: shout(im, (540, 270), L("身内かい!!", "OWN LAWYERS!!"), L(190, 170), q(e["law"]) * w, 6); [tag(im, (at(k, t)[0], 1445), L("弁護士", "LAWYER"), 64, q(e["law"] + .15), "#FF7A00") for k in ("l0", "l1")]
    elif t < c[6]:
        if t < e["lose"]: pass
        elif t < e["pay"] - .1: shout(im, (540, 270), L("負け!!", "LOST!!"), 270, q(e["lose"]) * w, 7, "#6C7BFF")
        else: shout(im, (540, 250), L("お金まで!!", "AND PAID!!"), L(200, 200), q(e["pay"]) * w, 6); bubble(im, (770, 520), L("どうも〜", "Thanks!"), 60, q(e["pay"] + .5), (at("cm", t)[0], at("cm", t)[1] - 20))
    elif t < e["drop"] - .2:
        if t < e["fire"]:
            n = sum(t > a for a in RT); a = max([c[6]] + [x for x in RT if x < t]); m = ("1", "×2", "×4", "×12", "×28", "×60")[n]
            shout(im, (540, 230), L("消すほど増える!", "IT MULTIPLIES!"), L(128, 150), q(RT[0]) * w, 4, "#2F6BFF"); n and shout(im, (250, 430), m, 170, q(a) * w, 8)
        else: shout(im, (540, 290), L("炎上!!", "VIRAL!!"), 310, q(e["fire"]) * w, 6)
    else: title(im, t)
MUSIC = ([(60, 64, 67, 71), (57, 60, 64, 67), (62, 65, 69, 72), (55, 59, 62, 65)], [0, None, 2, 3, 1, 2, None, 3], 1)
def sound():
    c = EV["cut"]; e = EV; s_boom(e["land"] - .03, .8); s_boing(e["land"] + .05, 260, .3); [s_whoosh(e["land"] + .3 + k * .24, .32, .2) for k in range(int((e["six"] - e["land"] - .3) / .24))]; s_thud(e["six"], .5); s_sad(e["six"] + .25)
    s_jet(c[1] - .1, e["shot"] - c[1] + .2, .3); [s_tick(c[1] + k * .08, .25) for k in range(int((c[2] - c[1]) / .08))]; s_tick(e["shot"], .9); s_glint(e["shot"] + .03, .15); s_ok(e["house"] + .1)
    s_sad(c[2] + .05, .15); s_boom(e["erase"], .6); s_ng(e["erase"] + .1, .2); s_whoosh(e["hit"] - .5, .5, .3); s_thud(e["hit"], 1.0); s_boom(e["hit"], .6)
    s_whoosh(c[3] - .05, .6, .5); s_tada(c[3] + .4, .12); s_riser(e["rush"], e["fill"] + .6 - e["rush"], .22); [s_pop(e["rush"] + k * .06, 300 + 14 * k, .14) for k in range(int((c[4] - e["rush"]) / .06))]; s_boom(e["fill"] + .7, .9) if e["fill"] + .7 < c[4] else None
    [s_boing(c[4] + .05 + .12 * k, 300 + 40 * k, .2) for k in range(6)]; s_ok(e["two"]); s_ok(e["two"] + .2); s_boom(e["law"], .9); s_ng(e["law"] + .15, .3)
    s_thud(e["lose"], 1.0); s_boom(e["lose"], .7); s_sad(e["lose"] + .15); [s_coin(e["pay"] + k * .2, .12) for k in range(int((c[6] - e["pay"]) / .2))]
    [(s_whoosh(a - .12, .5, .25), s_pop(a, 320 + 70 * k, .45)) for k, a in enumerate(RT)]; s_boom(e["fire"], 1.0); s_jet(e["fire"], 1.3, .35); s_whoosh(e["drop"] - .25, .6, .4)
def gate(tt):
    """BGMを止めて言葉を立たせる場所"""
    e = EV; g = np.ones_like(tt)
    for a, b, v in ((0, S[0] + .5, .0), (e["six"] - .05, e["cut"][1], .15), (e["erase"] - .3, e["erase"] + .2, .0), (e["two"], e["law"] + .1, .0), (e["fire"] - .12, e["fire"] + .1, .0)): g = np.where((tt >= a) & (tt < b), v, g)
    k = int(.02 * R); return np.convolve(g, np.ones(k) / k, "same")
