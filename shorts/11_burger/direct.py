"""3分の1バーガー：漫画の描き文字・吹き出し・字幕・音（overlay.py から読み込まれる）"""
exec(open(f"{V}/../common/comic_talk.py").read(), globals())
if JA: _c = [(0, 0, 1, ["肉は[大きくて]、"]), (0, 1, 2, ["値段も[負けていない]。"]), (0, 2, 3, ["なのに、"]), (0, 3, 4, ["[負けたバーガー]が", "あります。"]), (1, 0, 1, ["[1980年代]のアメリカで、"]), (1, 1, 2, ["ライバルの", "[4分の1ポンド]に、"]), (1, 2, 3, ["[3分の1ポンド]で", "挑みました。"]),
    (2, 0, 1, ["[味のテスト]でも、"]), (2, 1, 2, ["評判は[上々]。"]), (3, 0, 1, ["ところが、"]), (3, 1, 2, ["思ったほど", "[人気が出ない]。"]), (4, 0, 1, ["[3より4]が大きいから、"]), (4, 1, 2, ["3分の1は[小さい]と", "思った人が、"]), (4, 2, 3, ["多かったと", "言われています。"]),
    (5, 0, 1, ["本当は[大きい]のに、"]), (5, 1, 2, ["[損]だと", "思われていたんです。"]), (6, 0, 1, ["どんなに[良い商品]も、"]), (6, 1, 2, ["[伝わらなければ]、"]), (6, 2, 3, ["[選ばれません]。"])]
else: _c = [(0, 0, .42, ["A [bigger] burger,"]), (0, .42, 1, ["at a price", "[just as good.]"]), (0, 1, 2, ["And it [still lost.]"]), (1, 0, .28, ["In the [1980s,]"]), (1, .28, .45, ["a US chain", "took on"]), (1, .45, .7, ["a famous", "[quarter pound] burger,"]), (1, .7, 1, ["with a", "[third of a pound.]"]),
    (2, 0, 1, ["In taste tests,", "people [loved it.]"]), (3, 0, 1, ["But it just", "[didn't take off.]"]), (4, 0, .22, ["The story goes,"]), (4, .22, 1, ["many people thought", "[a third] was [smaller]", "than a fourth."]), (4, 1, 2, ["Because [three]", "is less than [four.]"]),
    (5, 0, 1, ["It was actually", "[bigger.]"]), (5, 1, 2, ["But customers thought", "they were [getting less.]"]), (6, 0, .52, ["If people", "[don't get it,]"]), (6, .52, 1, ["they [won't buy it.]"])]
CAP = [(i, _t(i, a) / D[i], _t(i, b) / D[i], C, l) for i, a, b, l in _c]
def title(im, t):
    k = 1 + .025 * math.sin(t * 7)
    if JA: text(im, (540, 175), "デカいバーガーが", 116, k); text(im, (540, 330), "[なぜ負けた!?]", 150, k)
    else: text(im, (540, 175), "THE BIGGER BURGER", 98, k); text(im, (540, 320), "[LOST?!]", 180, k)
def draw(im, t):
    t = fidx(t) / T["fps"]; c = EV["cut"]; q = lambda a, d=.2: pop(t, a, d); w = 1 + .06 * math.sin(t * 22)
    if t < c[1]:
        title(im, t)
        if EV["hit"] < t < EV["hit"] + 1.0: shout(im, (560, 620), L("ドーン!!", "BAM!!"), L(150, 180), q(EV["hit"]) * w, 8)
        if t > EV["ko"] + .38: shout(im, (300, 640), L("バタッ…", "K.O.!"), L(150, 200), q(EV["ko"] + .38) * w, 10, "#5AA9FF")
    elif t < c[2]:
        up = t < EV["b1"]
        if up: tag(im, (540, 170), L("1980年代 アメリカ", "1980s, USA"), 84, q(c[1] + .05), "#2C6FC9")
        if up and t > c[1] + .7: tag(im, (540, 1470), L("4分の1ポンド（約113g）", "1/4 LB (113 g)"), 66, q(c[1] + .7), "#3A6FD8")
        if t > EV["b1"] + .25: shout(im, (260, 1130), L("挑戦!!", "FIGHT!"), 150, q(EV["b1"] + .3) * w, 10); tag(im, (540, 1500), L("3分の1ポンド（約150g）", "1/3 LB (150 g)"), 66, q(EV["b1"] + .4), "#E8303A")
    elif t < c[3]:
        if t < EV["yum"]: shout(im, (540, 270), L("モグモグ…", "MUNCH..."), L(170, 190), q(c[2] + .1) * w, -4, "#FFE03A")
        else: shout(im, (540, 270), L("うまい!!", "YUM!!"), 250, q(EV["yum"]) * w, 6)
    elif t < c[4]:
        if t > EV["lone"]: shout(im, (540, 250), L("シーン…", "SILENCE..."), L(220, 180), q(EV["lone"], .4), 3, "#8FA3D9"); bubble(im, (800, 480), L("あれ…?", "Hello...?"), 64, q(EV["lone"] + .5), (at("b", t)[0] + 90, at("b", t)[1] + 90))
    elif t < c[5]:
        if t > EV["big4"]: a = at("n4", t); shout(im, (540, 165) if t < EV["b4"] else (300, 150), L("4のほうが大!?", "4 IS BIGGER?!"), L(135, 140) if t < EV["b4"] else 84, q(EV["big4"]) * w, 4)
        else: bubble(im, (540, 420), L("えーっと…", "Hmm..."), 70, q(c[4] + .15), at("p", t))
        if t > EV["b4"] + .25 and at("p", t): bubble(im, (690, 1075), L("1/3は小さいね", "1/3? So small!"), 58, q(EV["shr"]), (at("p", t)[0] + 60, at("p", t)[1] + 20)) if t > EV["shr"] else None
        text(im, (540, 1862), L("※諸説あり。当時の経営者の回顧録などより", "*As told in the former owner's memoir"), 40)
    elif t < c[6]:
        a, b = at("p4", t), at("p3", t); up = t < EV["b5"]
        if t > EV["cutt"]: tag(im, (a[0], a[1] + (40 if up else 5)), "1/4", 74, q(EV["cutt"]), "#3A6FD8"); tag(im, (b[0], b[1] + (40 if up else 5)), "1/3", 74, q(EV["cutt"]), "#E8303A"); 
        if up and t > EV["cutt"] + .3: shout(im, (540, 230), L("1/3が大きい!!", "1/3 IS BIGGER!!"), L(155, 145), q(EV["cutt"] + .3) * w, 4)
        if t > EV["b5"] + .25 and at("p", t): bubble(im, (330, 1120), L("なんか損…?", "Is this a rip-off?"), L(60, 48), q(EV["b5"] + .25), (at("p", t)[0], at("p", t)[1] - 5)); shout(im, (830, 1130), L("ガーン!", "OUCH!"), 130, q(EV["b5"] + .5) * w, -8, "#5AA9FF")
    elif t < EV["brk"]:
        if t < EV["h6"]: text(im, (540, 270), L("良さは[伝わってる?]", "DO THEY [GET IT?]"), L(108, 108), q(c[6] + .05))
        else: shout(im, (540, 250), L("伝わる=売れる!", "CLEAR = SOLD!"), L(145, 165), q(EV["h6"]) * w, 4)
    else: title(im, t)

MUSIC = ([(60, 63, 67, 70), (65, 68, 72, 75), (60, 63, 67, 70), (55, 59, 62, 65)], [0, 2, None, 1, 3, None, 2, None], 1)
def s_bell(t, g=.13): [add(sfx, t + .13 * k, tone(1480, 1.0, .3, BELL), g) for k in (0, 1)]
def s_munch(t, g=.22): add(sfx, t, noise(.09, .025, 2), g); add(sfx, t + .1, noise(.08, .02, 4), g * .8)
def sound():
    c, e = EV["cut"], EV
    s_bell(0, .12); s_riser(.05, e["hit"] - .07, .25); s_boom(e["hit"], .95); s_boing(e["hit"] + .1, 180, .2); s_riser(e["ko"] - .1, .4, .2); s_boom(e["ko"] + .38, .8); s_bell(e["ko"] + .6, .1); s_sad(e["ko"] + .9, .14)
    s_tada(c[1] + .08, .14); s_pop(c[1] + .7, 480, .3); s_whoosh(e["b1"], .45, .35); s_thud(e["b1"] + .3, .7); s_pop(e["b1"] + .4, 380, .3)
    k = c[2] + .1
    while k < e["yum"] - .15: s_munch(k); k += .26
    s_tada(e["yum"], .2); s_glint(e["yum"] + .1, .07); s_boom(e["yum"], .4)
    s_whoosh(e["lone"], .3, 1.2); s_sad(e["lone"] + .25, .2); s_pop(e["lone"] + .5, 300, .2)
    s_pop(c[4] + .15, 420, .25); s_riser(e["big4"] - .3, .28, .25); s_boing(e["big4"], 160, .4); s_thud(e["big4"] + .1, .5); s_whoosh(e["b4"], .4, .3); s_boing(e["shr"], 620, .22); s_pop(e["shr"] + .1, 700, .25)
    s_whoosh(e["cutt"] - .12, .5, .2); s_ok(e["cutt"], .16); s_tada(e["cutt"] + .3, .16); s_thud(e["b5"], .45); s_boom(e["b5"] + .5, .55); s_sad(e["b5"] + .7, .16)
    s_pop(c[6] + .05, 440, .25); s_boing(e["h6"] - .3, 420, .2); s_boom(e["h6"], .6); s_tada(e["h6"] + .05, .2); [s_coin(e["h6"] + .25 + .18 * k, .12) for k in range(3)]; s_whoosh(e["brk"], .6, .3)
def gate(tt):
    e, c = EV, EV["cut"]; g = np.ones_like(tt)
    for a, b, v in ((0, e["hit"] + .1, 0), (e["ko"], e["ko"] + .8, 0), (e["lone"], c[4], 0), (e["b5"], c[6], .3), (e["h6"] - .25, e["h6"], 0)): g = np.where((tt >= a) & (tt < b), v, g)
    k = int(.02 * R); return np.convolve(g, np.ones(k) / k, "same")
