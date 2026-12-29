"""ハーゲンダッツはなぜ高い：描き文字・字幕・音（overlay.py から読み込まれる）"""
exec(open(f"{V}/../common/comic_talk.py").read(), globals())
CAP = caps([(0, 0, 1, ["[ハーゲンダッツ]は"]), (0, 1, 2, ["[なぜ高い]のでしょうか?"]), (1, 0, 1, ["ヒントは"]), (1, 1, 2, ["アイスの中に", "隠れている"]), (1, 2, 3, ["[空気の泡]です"]), (2, 0, 1, ["実はアイスは"]), (2, 1, 2, ["[空気の泡]を混ぜて"]), (2, 2, 3, ["[ふんわり]させて", "作ります"]),
    (3, 0, 1, ["泡が[多い]と"]), (3, 1, 2, ["[軽い口どけ]に"]), (3, 2, 3, ["[少ない]と"]), (3, 3, 4, ["[ずっしり濃い味]に", "なります"]), (4, 0, 1, ["ハーゲンダッツは"]), (4, 1, 2, ["この[泡が少なめ]だと", "言われています"]), (5, 0, 1, ["[同じ大きさ]の", "カップでも"]), (5, 1, 2, ["中身が[ぎゅっと]", "詰まっているのです"]), (6, 0, 1, ["[値段の差]は"]), (6, 1, 2, ["[見えない中身の差]です。"])], [])
def title(im, t): k = 1 + .025 * math.sin(t * 7); text(im, (540, 160), "ハーゲンダッツ", 134, k); text(im, (540, 335), "[なぜ高い!?]", 172, k)
def draw(im, t):
    t = fidx(t) / T["fps"]; c = EV["cut"]; e = EV; q = lambda a, d=.2: pop(t, a, d); w = 1 + .06 * math.sin(t * 22)
    if t < c[1] or t >= e["drop"]:
        title(im, t)
        if e["hit"] < t < e["drop"]: shout(im, (255, 640), "プシュ〜ッ", 98, q(e["hit"]) * w, 9, "#2C9BE0"); shout(im, (835, 610), "カチッ!", 116, q(e["hit"] + .25) * w, -7)
    elif t < c[2]:
        if t > e["air"]: shout(im, (540, 250), "正体は、空気!!", 134, q(e["air"]) * w, 4)
        else: tag(im, (540, 170), "ヒントは中にいる…", 84, q(c[1] + .05), "#2C7FD0")
    elif t < c[3]:
        if t > e["puf"]: shout(im, (540, 250), "ふっくら〜!!", 158, q(e["puf"]) * w, 5, "#FF7A00")
        else: tag(im, (540, 170), "アイスの作り方", 92, q(c[2] + .05), "#E8527A"); shout(im, (850, 620), "ぐるぐる", 96, q(c[2] + .5) * w, -8, "#FF7A00")
    elif t < c[4]:
        tag(im, (300, 120), "空気 多め", 84, q(c[3] + .02), "#2C9BE0"); shout(im, (890, 330), "ふわっ", 124, q(_t(3, 1.0)) * w, 8, "#2C9BE0")
        if t > e["hev"] + .1: tag(im, (250, 1075), "空気 少なめ", 76, q(e["hev"] + .1), "#B3223F")
        if t > e["don"]: shout(im, (850, 1085), "ズシン!!", 112, q(e["don"]) * w, 7)
    elif t < c[5]:
        if t > e["rej"]: shout(im, (540, 230), "空気、入りすぎ禁止!", 104, q(e["rej"]) * w, 4)
        else: l = at("l", t); bubble(im, (l[0] + 60, 480), "入れて〜!", 76, q(c[4] + .15), (l[0], l[1] + 20))
    elif t < c[6]:
        if t > e["tip"]: shout(im, (540, 230), "重さがちがう!!", 140, q(e["tip"]) * w, 5)
        else: tag(im, (540, 190), "同じ大きさで比べると…", 76, q(c[5] + .05), "#6C5AA8")
        note(im, "※重さの違いを大げさに描いたイメージです")
    else:
        if t > e["opn"]:
            shout(im, (540, 230), "中身の差!!", 180, q(e["opn"]) * w, 5)
            for k, s, col in (("l", "空気たっぷり", "#2C9BE0"), ("r", "中身ぎっしり", "#B3223F")): a = at(k, t); tag(im, (a[0], a[1] - 30), s, 62, q(e["opn"] + .2), col)
            note(im, "※断面はイメージ。価格には原料なども関係します")
        else: tag(im, (540, 190), "見た目は、同じなのに…", 76, q(c[6] + .03), "#1A1420", YE)
MUSIC = ([(60, 64, 67, 72), (65, 69, 72, 77), (62, 65, 69, 74), (67, 71, 74, 79)], [0, 2, 1, 3, 0, 2, 3, None], 2)
def s_psh(t, g=.35): n = int(.9 * R); add(sfx, t, rng.standard_normal(n) * np.exp(-np.arange(n) / R / .28), g * .5)
def sound():
    c, e = EV["cut"], EV; s_whoosh(.05, .5, .35); s_boom(e["hit"], .9); s_psh(e["hit"] + .02); s_thud(e["hit"] + .25, .6); s_ok(e["hit"] + .8)
    s_whoosh(c[1], .35, .3); [s_pop(_t(1, 1.0) + .1 * k, 380 + 50 * k, .2) for k in range(8)]; s_boom(e["air"], .9); s_tada(e["air"] + .08)
    s_whoosh(c[2], .3, .3); [s_tick(c[2] + .2 + .12 * k, .16) for k in range(12)]; [s_pop(_t(2, 1.0) - .3 + .13 * k, 420 + 40 * k, .18) for k in range(8)]; s_boing(e["puf"], 240, .4); s_tada(e["puf"] + .1, .12)
    s_whoosh(c[3], .35, .6); s_glint(_t(3, 1.0), .1); s_whoosh(e["hev"] - .1, .45, .3); s_boom(e["don"], 1); s_thud(e["don"] + .03, 1)
    s_boing(c[4] + .15, 420, .2); s_ng(e["rej"], .35); [s_pop(e["rej"] + .06 * k, 700 - 50 * k, .2) for k in range(6)]; s_thud(e["rej"], .7)
    s_whoosh(c[5], .3, .3); s_boom(e["tip"], .9); s_boing(e["tip"] + .1, 200, .35); s_whoosh(c[6], .3, .3); s_riser(max(c[6], e["opn"] - .6), .55, .35); s_boom(e["opn"], 1); s_tada(e["opn"] + .1, .16); s_whoosh(e["drop"] - .05, .5, .3)
def gate(tt): e, c = EV, EV["cut"]; return gates(tt, (0, e["hit"], 0), (e["air"] - .2, e["air"], 0), (e["don"] - .22, e["don"], 0), (e["tip"] - .15, e["tip"], 0), (e["opn"] - .25, e["opn"], 0))
