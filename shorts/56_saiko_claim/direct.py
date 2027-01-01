"""世界最古のクレーム：漫画の描き文字・吹き出し・字幕・音（overlay.py から読み込まれる）"""
exec(open(f"{V}/../common/comic_talk.py").read(), globals())
if JA: _c = [(0, 0, 1, ["「[金を返せ！]」"]), (0, 1, 2, ["この[怒りの手紙]"]), (0, 2, 3, ["およそ[3800年前]の", "ものです"]), (1, 0, 1, ["書いたのは"]), (1, 1, 3, ["[銅]を買った", "[お客さん]"]), (2, 0, 1, ["[お金]を渡したのに"]), (2, 1, 2, ["出てきたのは"]), (2, 2, 3, ["[質の悪い銅]"]),
    (3, 0, 1, ["しかも"]), (3, 1, 2, ["[お使いの人]まで"]), (3, 2, 3, ["[失礼]に扱われました"]), (4, 0, 1, ["[怒った客]は"]), (4, 1, 2, ["[粘土の板]に"]), (4, 2, 3, ["[文句]をびっしり"]), (5, 0, 1, ["その板が[今も残り]"]), (5, 1, 2, ["[世界最古のクレーム]", "として"]), (5, 2, 3, ["[ギネス認定]"]),
    (6, 0, 1, ["[商品]は消えても"]), (6, 1, 2, ["[悪い評判]は残る"]), (6, 2, 4, ["だから、[信用]は"]), (6, 4, 5, ["[一番の財産]です。"])]
else: _c = [(0, 0, 1, ["\"[Give me my", "money back!]\""]), (0, 1, 1.45, ["This [angry letter]"]), (0, 1.45, 2, ["is about", "[3,800 years old]"]), (1, 0, .5, ["It was written by", "[a customer]"]), (1, .5, 1, ["who [bought copper]"]), (2, 0, 1, ["He [paid up]"]), (2, 1, 1.6, ["But the copper", "he was shown"]), (2, 1.6, 2, ["was [bad]"]),
    (3, 0, .5, ["Even his [messenger]"]), (3, .5, 1, ["was treated", "[with contempt]"]), (4, 0, .5, ["So he [carved]", "his whole complaint"]), (4, .5, 1, ["into a [clay tablet]"]), (5, 0, 1, ["It [survived]"]), (5, 1, 1.35, ["[Guinness] calls it"]), (5, 1.35, 2, ["the [oldest] written", "customer complaint"]),
    (6, 0, 1, ["[Products] disappear"]), (6, 1, 2, ["A [bad reputation]", "doesn't"]), (6, 2, 3, ["So [protect", "your trust.]"])]
if not JA: _c = [(i, a, b, [x + "]" if x.count("[") > x.count("]") else "[" + x if x.count("]") > x.count("[") else x for x in l]) for i, a, b, l in _c]     # 2行にまたがる色つき
CAP = [(i, _t(i, a) / D[i], _t(i, b) / D[i], C, l) for i, a, b, l in _c]
def title(im, t):
    k = 1 + .025 * math.sin(t * 7)
    if JA: text(im, (540, 170), "世界最古のクレームが", 100, k); text(im, (540, 325), "[ガチギレすぎた]", 138, k)
    else: text(im, (540, 170), "THE WORLD'S OLDEST", 92, k); text(im, (540, 320), "[ANGRY REVIEW]", 128, k)
def draw(im, t):
    t = fidx(t) / T["fps"]; c = EV["cut"]; e = EV; q = lambda a, d=.2: pop(t, a, d); w = 1 + .06 * math.sin(t * 22)
    if t < c[1]:
        title(im, t)
        if t > e["land"] and t < e["old"] - .15: shout(im, (560, 1420), L("金返せ!!", "REFUND!!"), L(210, 210), q(e["land"]) * w, 7)
        if e["land"] + .4 < t < e["old"] - .15: bubble(im, (230, 760), L("ひぃっ!", "Eek!"), 60, q(e["land"] + .4), (at("ea", t)[0], at("ea", t)[1] - 10), True)
        if t > e["old"]: shout(im, (540, 530), L("約3800年前", "3,800 YEARS AGO"), L(150, 140), q(e["old"]) * w, -5, "#FFE03A", "#FFFFFF")
    elif t < c[2]:
        text(im, (540, 185), L("[銅]をください!", "[COPPER], PLEASE!"), L(124, 104), q(c[1] + .1))
        if t > e["show"]: shout(im, (540, 420), L("チャリーン!", "CHA-CHING!"), 140, q(e["show"]) * w, 6, "#FFE03A", "#FFFFFF"); bubble(im, (790, 640), L("まいど!", "Thank you!"), 62, q(e["show"] + .3), (at("ea", t)[0], at("ea", t)[1]))
    elif t < c[3]:
        if t < e["bad"] - .1: shout(im, (540, 330), L("ピカピカ…のはず", "SHINY... RIGHT?"), L(124, 140), q(c[2] + .1) * w, 5, "#FFE03A", "#FFFFFF")
        else: text(im, (540, 130), L("[期待]", "[EXPECTED]"), 110); text(im, (190, 1120), L("[現実]", "[REALITY]"), L(110, 70), q(e["bad"] + .1)); shout(im, (620, 1110), L("ボロッ!!", "CRUMBLE!!"), L(170, 130), q(e["bad"] + .1) * w, 7, "#8E9BFF")
    elif t < c[4]:
        text(im, (540, 1840), L("※手紙に書かれた、客側の言い分です", "*According to the customer's letter"), 38)
        if t < e["kick"] - .5: bubble(im, (720, 560), L("銅を受け取りに…", "I'm here for the copper"), L(58, 50), q(c[3] + .1), (at("ms", t)[0], at("ms", t)[1] - 10))
        else:
            bubble(im, (400, 480), L("イヤなら帰れ!", "Don't like it? GO!"), L(84, 70), q(e["kick"] - .5) * (1 + .03 * math.sin(t * 26)), (at("ea", t)[0], at("ea", t)[1] - 10), True)
            if t > e["kick"]: shout(im, (540, 230), L("ポーーン!", "YEEEET!"), 190, q(e["kick"]) * w, 8, "#2F6BFF")
    elif t < c[5]:
        if t > e["carve"]:
            shout(im, (540, 200), L("カカカカカッ!!", "TAK TAK TAK!!"), L(150, 170), q(e["carve"]) * (1 + .05 * math.sin(t * 38)), 4)
            p = at("tip", t); u = ((t - e["carve"]) * e["hz"]) % 1
            if u < .35 and p:
                d = ImageDraw.Draw(im); [d.line((p[0] + math.cos(a) * 24, p[1] + math.sin(a) * 24, p[0] + math.cos(a) * 74, p[1] + math.sin(a) * 74), fill=BLK, width=9) for a in (i * .9 for i in range(7))]
        else: bubble(im, (400, 420), L("もう許さん!", "That's IT!"), 84, q(c[4] + .05), (at("na", t)[0], at("na", t)[1] - 10), True)
    elif t < e["mus"]:
        u = ease_(t, c[5], e["mus"] - c[5] - .1); n = int(3800 * u); shout(im, (540, 330), f"{n}" + L("年後…", " YEARS..."), L(150, 170), 1, 0, "#FFE03A", "#FFFFFF")
    elif t < c[6]:
        if t < e["gin"]: text(im, (540, 190), L("博物館でも[まだ怒り中]", "STILL [ANGRY] TODAY"), L(92, 90), q(e["mus"] + .1))
        else: shout(im, (540, 200), L("世界最古!!", "WORLD'S OLDEST!!"), L(200, 150), q(e["gin"]) * w, 5, "#FFE03A", "#FFFFFF"); text(im, (540, 385), L("客が書いたクレーム", "written customer complaint"), L(76, 62), q(e["gin"] + .2))
        text(im, (540, 1840), L("※紀元前1750年ごろ 出典：ギネス世界記録", "*c. 1750 BC / Guinness World Records"), 38)
    elif t < e["trust"]:
        if t < e["stay"] - .05: t > e["gone"] and shout(im, (330, 560), L("ドロン!", "POOF!"), 170, q(e["gone"]) * w, 8, "#6C7BFF")
        else: shout(im, (540, 270), L("まだいる!!", "STILL HERE!!"), L(200, 180), q(e["stay"]) * w, 6)
    elif t < e["drop"] - .2: shout(im, (540, 290), L("信用=財産!!", "TRUST = GOLD!!"), L(165, 170), q(e["trust"] + .1) * w, 5)
    else: title(im, t)
MUSIC = ([(57, 60, 64, 69), (53, 57, 60, 65), (55, 58, 62, 67), (52, 56, 59, 64)], [0, 2, 3, 1, None, 2, 1, 3], 0)
def sound():
    c = EV["cut"]; e = EV; s_boom(e["land"] - .03, .85); s_thud(e["land"], .6); s_ng(e["land"] + .1, .22); s_pop(e["land"] + .4, 620, .25); s_riser(e["old"] - .45, .42, .2); s_boom(e["old"], .7)
    s_whoosh(c[1] - .05, .5, .35); [s_coin(e["show"] + k * .09, .14) for k in range(6)]; s_pop(e["show"] + .3, 420, .2); s_glint(c[2] + .1, .15); s_thud(e["bad"] + .1, .9); [s_tick(e["bad"] + .15 + k * .07, .45) for k in range(6)]; s_sad(e["bad"] + .4)
    s_pop(c[3] + .1, 380, .22); s_ng(e["kick"] - .5, .28); s_boom(e["kick"], .8); s_boing(e["kick"] + .03, 420, .35); s_whoosh(e["kick"] + .05, .6, .7); s_ng(c[4] + .05, .25)
    [(s_tick(e["carve"] + k / e["hz"], .8), s_pop(e["carve"] + k / e["hz"], 760 + 60 * (k % 3), .2)) for k in range(int((c[5] - e["carve"]) * e["hz"]))]
    s_jet(c[5], e["mus"] - c[5] + .1, .45); s_tada(e["mus"] + .05, .12); s_boom(e["gin"], .7); s_tada(e["gin"] + .1, .16); s_pop(e["gone"], 260, .5); s_whoosh(e["gone"], .5, .35); s_boom(e["stay"], .9); s_ng(e["stay"] + .15, .2)
    s_glint(e["trust"] + .15, .16); s_tada(e["trust"] + .2, .18); s_boom(e["trust"] + .1, .4); s_whoosh(e["drop"] - .25, .6, .4)
def gate(tt):
    """BGMを止めて言葉を立たせる場所"""
    e = EV; g = np.ones_like(tt)
    for a, b, v in ((0, S[0] + .9, .0), (e["bad"] - .15, e["bad"] + .5, .0), (e["kick"] - .5, e["kick"], .0), (e["gone"] + .2, e["stay"], .0)): g = np.where((tt >= a) & (tt < b), v, g)
    k = int(.02 * R); return np.convolve(g, np.ones(k) / k, "same")
