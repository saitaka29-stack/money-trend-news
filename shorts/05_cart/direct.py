# ショッピングカート：字幕・ラベル・効果音（common/overlay.py から読み込まれる）。作業フォルダの名前が en なら英語版
EN = W.rstrip("/").endswith("en"); C = 1560
CAP = [(0, 0, .45, C, ["Shoppers [hated]"]), (0, .45, 1.06, C, ["the very first", "[shopping carts]"]),
    (1, 0, .58, C, ["In [1937], a grocer", "rolled them out"]), (1, .58, 1.06, C, ["almost [nobody]", "used them"]),
    (2, 0, .55, C, ["Some men reportedly", "felt that carts"]), (2, .55, 1.07, C, ["made them", "[look weak]"]),
    (3, 0, .58, C, ["So he [hired people]", "to pose as shoppers"]), (3, .58, 1.07, C, ["and [push the carts]", "around"]),
    (4, 0, .58, C, ["Real shoppers saw", "them [having fun]"]), (4, .58, 1.07, C, ["and started", "[to copy]"]),
    (5, 0, .55, C, ["Carts carry [far more]", "than a basket"]), (5, .55, 1.07, C, ["and they spread", "[worldwide]"]),
    (6, 0, .33, C, ["People don't", "follow instructions"]), (6, .33, .66, C, ["They follow", "[other people]"]), (6, .66, 1.08, C, ["Every trend", "[starts with one]"])] if EN else [
    (0, 0, .5, C, ["[ショッピングカート]は"]), (0, .5, 1.06, C, ["最初、お客さんに", "[嫌われていました]"]),
    (1, 0, .62, C, ["[1937年]、アメリカの", "店主が置いても"]), (1, .62, 1.06, C, ["ほとんど", "[誰も使いません]"]),
    (2, 0, .55, C, ["[弱く見られる]のが", "イヤだ"]), (2, .55, 1.07, C, ["という男性も", "いたそうです"]),
    (3, 0, .55, C, ["そこで店主は", "[お客のふり]をして"]), (3, .55, 1.07, C, ["カートを押す人を", "[雇いました]"]),
    (4, 0, .56, C, ["[楽しそうに使う姿]を", "見て"]), (4, .56, 1.07, C, ["お客さんも", "[まねし始めます]"]),
    (5, 0, .56, C, ["カゴより、ずっと", "[たくさん運べる]"]), (5, .56, 1.07, C, ["カートは[世界中]に", "広まりました"]),
    (6, 0, .54, C, ["人は、[使っている人]", "を見て動く"]), (6, .55, 1.08, C, ["流行は、[最初の一人]", "から始まります"])]
MUSIC = ([(60, 64, 67, 72), (65, 69, 72, 77), (62, 65, 69, 74), (55, 59, 62, 67)], [0, None, 1, 2, None, 3, 2, 1], 0)
def note(im, s): ImageDraw.Draw(im).text((540, 1770), s, font=font(34), fill=WH, stroke_width=6, stroke_fill=DK, anchor="mm")
def lab(im, n, s, t, a, b, c, dy=0, z=54):
    if a <= t < b: x, y = anchor(n, t); tag(im, (x, y + dy), s, z, pop(t, a), c)
def draw(im, t):
    if t < S[1] - .2:
        k = 1 + .03 * math.sin(t * 6)
        text(im, (540, 230), "EVERYONE" if EN else "このカート", 130, k); text(im, (540, 385), "[HATED THIS]" if EN else "[嫌われ者だった]", 130 if EN else 124, k)
    if S[1] + .4 < t < S[2] - .3: tag(im, (540, 300), "Oklahoma, 1937" if EN else "1937年 アメリカ", 70, pop(t, S[1] + .4), "#A8642A")
    lab(im, "man", "NOT FOR ME!" if EN else "いらない！", t, S[2] + D[2] * .3, S[3] - .2, RE, -50, 60)
    for i, n in enumerate(("h0", "h1")): lab(im, n, "HIRED" if EN else "雇われた人", t, EV["pay"][i] + .4, EV["go"], "#7A3FF2", -40, 50)
    lab(im, "bask", "BASKET" if EN else "カゴ", t, S[5] + .5, S[6] - .3, "#A8642A", -30); lab(im, "big", "CART" if EN else "カート", t, S[5] + .7, EV["earth"] - .1, RE, -130)
    if S[1] + .4 < t < S[2] - .3: note(im, "*Dramatized. Early carts looked different." if EN else "※イメージです。当時のカートは形が違います")
def coin_(t, k=0): add(sfx, t, tone(1300 + k * 200, .35, .08, BELL), .18)
def steps(a, b, g=.13):
    t = a
    while t < b: s_tick(t, g); t += math.pi / 11
def sound():
    s_pop(.12, 500, .3); s_whoosh(EV["flee"], .7, .8); steps(EV["flee"], 1.6, .2); s_ng(1.5, .22)
    for k in range(3): s_whoosh(S[1] + .1 + k * .15, .35, .5)
    s_ok(S[1] + D[1] * .3); steps(S[1] + 1, S[2] - .2); s_ng(S[1] + D[1] * .7, .24)
    s_thud(S[2] + .4, .6); s_pop(S[2] + D[2] * .18, 500); s_ng(S[2] + D[2] * .32, .32)
    for k, u in enumerate(EV["pay"]): coin_(u - .1, k); s_ok(u + .4, .14)
    s_whoosh(EV["go"], .5, .7); steps(EV["go"], S[5] - .2, .1)
    for k, u in enumerate(EV["join"]): s_pop(u, 400 + k * 80, .32); s_ok(u + .12, .08)
    for k, u in enumerate(EV["load"]): s_pop(u + .25, 330 + k * 30, .24)
    s_whoosh(EV["earth"] - .1, .5, .5); s_thud(EV["earth"] + .4, .7); s_tada(EV["earth"] + .5)
    s_whoosh(S[6] - .2, .4, .8); steps(S[6] + .3, EV["ring"] + .9, .1); s_whoosh(EV["ring"], .4, .8); s_tada(EV["ring"] + 1.1, .13)
    for k in range(4): s_pop(EV["ring"] + 1.05 + k * .42, 460 + k * 50, .22)
