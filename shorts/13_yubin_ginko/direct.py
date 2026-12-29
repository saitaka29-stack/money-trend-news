"""郵便で送った銀行：描き文字・吹き出し・字幕・音（overlay.py から読み込まれる）"""
exec(open(f"{V}/../common/comic_talk.py").read(), globals())
if JA: _c = [(0, 0, 1, ["この[銀行の壁]、"]), (0, 1, 3, ["レンガを[郵便で送って]", "作りました"]), (1, 0, 2, ["[1916年]、アメリカの"]), (1, 2, 3, ["[山に囲まれた町]"]), (2, 0, 1, ["レンガを運ぶ", "業者の料金は"]), (2, 1, 2, ["とても[高かった]んです"]),
    (3, 0, 2, ["ところが", "調べてみると"]), (3, 2, 3, ["[郵便の小包]なら"]), (3, 3, 4, ["[半額以下]"]), (4, 0, 2, ["そこで[およそ8万個]の", "レンガを"]), (4, 2, 3, ["[小包]にして", "送りました"]),
    (5, 0, 1, ["郵便局は[大混乱]"]), (5, 1, 3, ["あわてて[ルール]を", "変えたそうです"]), (6, 0, 1, ["[値段のルール]は"]), (6, 1, 2, ["[使う人]が試して"]), (6, 2, 4, ["初めて[穴]が見えます"])]
else: _c = [(0, 0, .5, ["The [bricks]", "for this bank"]), (0, .5, 1, ["came [in the mail]"]), (1, 0, .4, ["[1916.]"]), (1, .4, 1, ["A remote little town", "in [Utah]"]), (2, 0, .55, ["Hauling bricks there", "by freight"]), (2, .55, 1, ["cost [a fortune]"]),
    (3, 0, 1, ["But sending them", "[as parcels?]"]), (3, 1, 2, ["Less than", "[half the price]"]), (4, 0, .55, ["So about", "[80,000 bricks]"]), (4, .55, 1, ["were boxed up", "and [mailed]"]),
    (5, 0, 1, ["The post office was", "[buried in bricks]"]), (5, 1, 2, ["and rushed to", "[change the rules]"]), (6, 0, 1, ["You never see the", "[hole in your pricing]"]), (6, 1, 2, ["until a [customer]", "finds it"])]
CAP = [(i, _t(i, a) / D[i], _t(i, b) / D[i], C, l) for i, a, b, l in _c]
def title(im, t):
    k = 1 + .025 * math.sin(t * 7)
    if JA: text(im, (540, 140), "銀行を1つ、まるごと", 96, k); text(im, (540, 290), "[郵便で送る!?]", 144, k)
    else: text(im, (540, 140), "HE MAILED", 130, k); text(im, (540, 290), "[AN ENTIRE BANK?!]", 108, k)
def draw(im, t):
    t = fidx(t) / T["fps"]; c = EV["cut"]; q = lambda a, d=.2: pop(t, a, d); w = 1 + .06 * math.sin(t * 22)
    if t < c[1]:
        title(im, t)
        if t > EV["asm"]:
            if t < EV["asm"] + 1.1: shout(im, (180, 840), L("ズボッ!!", "STUFF!!"), L(108, 120), q(EV["asm"]) * w, 10)
            else: bubble(im, (850, 690), L("入りません!", "It won't fit!"), 50, q(EV["asm"] + 1.1), (at("po", t)[0] - 20, at("po", t)[1] - 20), True)
    elif t < c[2]:
        if t < EV["w1"]: tag(im, (540, 200), L("1916年 アメリカ・ユタ州", "UTAH, 1916"), L(66, 100), q(c[1] + .1), "#3A6FD8")
        if c[1] + 1.4 < t < EV["w1"]: bubble(im, (540, 640), L("銀行を建てるぞ!", "Let's build a bank!"), 72, q(c[1] + 1.4), at("me", t))
        elif t > EV["w1"] + .15: shout(im, (540, 1110), L("レンガの銀行!!", "A BRICK BANK!!"), L(120, 140), q(EV["w1"] + .15) * w, -4, "#FF3D7F")
    elif t < c[3]:
        if t < EV["g2"]: bubble(im, (600, 600), L("運ぶよ!", "I'll haul 'em!"), 76, q(c[2] + .25), at("fr", t)) if t > c[2] + .25 else None
        else: shout(im, (540, 300), L("高いっ!!", "SO PRICEY!!"), L(250, 195), q(EV["g2"]) * w, 6); tag(im, (at("me", t)[0], at("me", t)[1] + 600), L("お金が…", "MY MONEY..."), 54, q(EV["g2"] + .35), "#6B7890")
    elif t < c[4]:
        a, b = at("b1", t), at("b2", t)
        if t < EV["r3"]: text(im, (540, 200), L("[運ぶ料金]くらべ", "[SHIPPING COST]"), L(118, 118))
        else: shout(im, (560, 270), L("半額以下!!", "UNDER HALF!!"), L(200, 178), q(EV["r3"]) * w, 5, "#1FBF5B")
        tag(im, (a[0], a[1] + 175), L("運送業者", "FREIGHT"), 56, q(c[3] + .2), "#6B7890"); tag(im, (b[0], b[1] + 175), L("郵便小包", "MAIL"), 56, q(c[3] + .4), "#1FBF5B")
        text(im, (540, 1838), L("※100ポンドあたり 2.50ドルと1.05ドル（諸説あり）", "*$2.50 vs $1.05 per 100 lb (accounts vary)"), 36)
    elif t < c[5]:
        u = ease_(t, c[4] + .25, max(.5, EV["n4"] + .8 - c[4])); n = int(80000 * u) // 100 * 100
        text(im, (540, 170), L("レンガ[小包]、出発!", "[BRICKS] BY MAIL"), L(100, 104)); shout(im, (540, 370), (f"{n:,}" + L("個", "")) if u < 1 else L("約8万個!!", "80,000!!"), L(190, 230), (1 if u < 1 else w), 4)
    elif t < c[6]:
        if t < EV["b5"]: shout(im, (540, 260), L("もうムリ〜!!", "NO MORE!!"), L(180, 210), q(c[5] + .35) * w, -5)
        elif t > EV["b5"] + .2: shout(im, (540, 260), L("ルール変更!!", "RULE CHANGE!!"), L(155, 168), q(EV["b5"] + .2) * w, 5)
        if at("sg", t) and t > EV["b5"] + .12: _text(im, at("sg", t), L("新ルール!", "NEW RULE!"), L(100, 82), 1, "#E8322E", 0)
    elif t < EV["brk"]:
        if t < EV["h6"]: text(im, (540, 230), L("レンガを[積んで]いくと…", "[BRICK BY BRICK...]"), L(86, 100), q(c[6] + .1))
        else: shout(im, (540, 240), L("本当に建った!!", "IT WORKED!!"), L(150, 190), q(EV["h6"]) * w, 5)
    else: title(im, t)

SFXDUCK, VOL = .62, 1.35     # 声を優先する
MUSIC = ([(60, 64, 67, 72), (65, 69, 72, 77), (67, 71, 74, 79), (60, 64, 67, 72)], [0, None, 2, 1, 3, None, 2, 1], 2)
def s_step(t, g=.12): add(sfx, t, tone(210, .09, .025) + .4 * noise(.09, .01, 3), g)
def sound():
    c, e = EV["cut"], EV
    s_whoosh(.0, .22, .4); s_boom(e["asm"], .38); s_boing(e["asm"] + .7, 240, .16); s_pop(e["asm"] + 1.1, 500, .3)
    for k in range(6): s_step(e["asm"] + .8 + k * .11, .06)
    s_whoosh(c[1] - .06, .35, .35); s_pop(c[1] + .12, 380, .25); s_pop(c[1] + 1.4, 520, .3); s_boing(c[1] + 1.45, 330, .15); s_thud(e["w1"], .5); s_tada(e["w1"] + .15, .11)
    s_whoosh(c[2] - .06, .35, .35); s_pop(c[2] + .25, 440, .3); s_boom(e["g2"], .8); [s_coin(e["g2"] + .1 + k * .13, .13) for k in range(4)]; s_sad(e["g2"] + .5, .12)
    s_whoosh(c[3] - .06, .35, .35); s_riser(c[3] + .3, .5, .28); s_thud(c[3] + .8, .5); s_pop(e["b3"] + .1, 620, .3); s_boom(e["r3"], .85); s_ok(e["r3"] + .12); s_tada(e["r3"] + .3, .12)
    k = c[4]
    while k < c[5] - .1: s_step(k, .08); s_step(k + .1, .05); k += .196
    s_riser(c[4] + .25, max(.3, e["n4"] + .55 - c[4]), .22); s_boom(e["n4"] + .8, .6); s_glint(e["n4"] + .9, .08)
    for i in range(26): s_step(c[5] + .1 + i * (e["b5"] + .4 - c[5]) / 26, .12 + .05 * (i % 3))
    s_ring(c[5] + .3, .7, .05); s_boom(e["b5"] + .2, .9); s_ng(e["b5"] + .3, .12)
    n = 9
    for i in range(n): s_thud(e["bld"] + (i + 1.6) / (n * .5 + 1) * .5 * (e["h6"] - e["bld"]), .28)
    s_boom(e["h6"], .8); s_tada(e["h6"] + .1, .16); s_glint(e["h6"] + .3, .07); s_whoosh(e["brk"], .6, .36)
def gate(tt):
    e, c = EV, EV["cut"]; g = np.ones_like(tt)
    for a, b, v in ((0, e["asm"] + .25, 0), (e["g2"] - .25, e["g2"], 0), (e["r3"] - .3, e["r3"], 0), (e["b5"] - .1, e["b5"] + .2, 0), (e["h6"] - .3, e["h6"], 0)): g = np.where((tt >= a) & (tt < b), v, g)
    k = int(.02 * R); return np.convolve(g, np.ones(k) / k, "same")
