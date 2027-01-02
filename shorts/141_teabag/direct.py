"""ティーバッグ：描き文字・吹き出し・字幕・音（overlay.py から読み込まれる）"""
exec(open(f"{V}/../common/comic_talk.py").read(), globals())
CAP = caps([(0, 0, 1, ["[ティーバッグ]は、"]), (0, 1, 1.5, ["お客さんの[勘違い]から"]), (0, 1.5, 2, ["[広まった]と", "言われています"]), (1, 0, 2, ["[1908年ごろ]、", "アメリカのお茶商人が、"]), (1, 2, 3, ["[見本]を小さな", "[シルクの袋]で送りました"]), (2, 0, 1, ["中の[葉っぱ]を出して、"]), (2, 1, 2, ["使ってもらう", "[つもり]でした"]),
    (3, 0, 1, ["ところがお客さんは、"]), (3, 1, 2, ["[袋ごと]お湯に", "入れたんです"]), (4, 0, 1, ["そこで商人は、"]), (4, 1, 1.45, ["[お湯が通りやすい]"]), (4, 1.45, 2, ["[ガーゼの袋]に", "変えたそうです"]), (5, 0, 2, ["実は、[似た道具]は", "もっと前からあり、"]), (5, 2, 3, ["この話には", "[諸説あります]"]),
    (6, 0, 1, ["お客さんの", "[予想外の使い方]は、"]), (6, 1, 2, ["[間違い]ではなく、"]), (6, 2, 3, ["[次の商品のヒント]です"])], [])
def title(im, t): k = 1 + .025 * math.sin(t * 7); text(im, (540, 150), "ティーバッグは", 124, k); text(im, (540, 310), "[勘違いから!?]", 148, k)
def draw(im, t):
    t = fidx(t) / T["fps"]; c, e = EV["cut"], EV; q = lambda a, d=.2: pop(t, a, d); w = 1 + .06 * math.sin(t * 22)
    if t < c[1] or t >= e["loop"]:
        title(im, t)
        if e["don"] < t < e["miss"] + .5: shout(im, (270, 620), "ドボン!!", 150, q(e["don"]) * w, 10, "#2C86DC")
        elif e["miss"] + .5 <= t < c[1]: bubble(im, (330, 560), "使い方、違うよ!", 58, q(e["miss"] + .5), (480, 850))
    elif t < c[2]:
        if t < e["send"]: tag(im, (540, 215), "1908年ごろ", 112, q(c[1] + .05), "#3A6FD8")
        else: shout(im, (540, 215), "見本をどうぞ!", 145, q(e["send"]) * w, 4, "#1F9BE0")
    elif t < c[3]: tag(im, (540, 215), "商人の考えた使い方", 88, q(c[2] + .05), "#2F9E5B")
    elif t < c[4]:
        if t < e["bag"] - .1: tag(im, (540, 215), "お客さんは…", 104, q(c[3] + .05), "#D9861F")
        else: shout(im, (300, 130), "ポイッ", 130, q(e["bag"] - .1), 6)
        if t > e["dunk"]: shout(im, (270, 930), "ドボン!!", 160, q(e["dunk"]) * w, 8, "#2C86DC")
    elif t < c[5]:
        if t < e["chg"]: tag(im, (540, 215), "シルクは目が細かい", 90, q(c[4] + .05), "#D77FA0"); bubble(im, (660, 420), "お湯が通りにくい…", 56, q(c[4] + .35), (420, 700))
        else: shout(im, (540, 215), "ガーゼに変身!!", 142, q(e["chg"]) * w, 4)
    elif t < c[6]:
        if t < e["old"] - .1: tag(im, (540, 215), "でも、実は…", 110, q(c[5]), "#6A4FB0")
        else: shout(im, (540, 215), "前からあった!?", 142, q(e["old"] - .1) * w, -4, "#8A5BE0")
        note(im, "※発明者や年代には諸説あります")
    elif t < e["not"]: tag(im, (540, 215), "予想外の使い方", 100, q(c[6] + .05), "#D9861F")
    elif t < e["hint"]: shout(im, (540, 215), "間違いじゃない!", 130, q(e["not"]) * w, -4, "#5B6BD8")
    else: shout(im, (540, 215), "ヒントだ!!", 190, q(e["hint"]) * w, 4)
MUSIC = ([(60, 64, 67, 72), (57, 60, 64, 69), (53, 57, 60, 65), (55, 59, 62, 67)], [0, 2, 1, 3, None, 2, 3, 1], 0)
def plop(t, g=.5): s_pop(t, 190, g); n = int(.5 * R); add(sfx, t + .03, np.convolve(rng.standard_normal(n), np.ones(7) / 7, "same") * env(n, .14) * 2, g * .7); [s_pop(t + .18 + .07 * k, 600 + 130 * k, .13) for k in range(4)]
def sound():
    c, e = EV["cut"], EV; s_whoosh(0, .6, .5); plop(e["don"], .6); s_boom(e["don"], .6); s_boing(e["miss"], 300, .22); s_pop(e["miss"] + .5, 500)
    [s_pop(c[1] + .35 + .12 * k, 400 + 70 * k, .25) for k in range(3)]; [(s_whoosh(e["send"] + .3 * k, .4, .4), s_pop(e["send"] + .3 * k, 440 + 50 * k, .2)) for k in range(5)]
    s_pop(c[2] + .05, 450); [s_tick(c[2] + .65 + .11 * k, .16) for k in range(16)]; s_ok(e["use"], .2)
    s_boing(c[3] + .1, 260, .2); s_whoosh(e["bag"] - .15, .6, .4); plop(e["dunk"], .6); s_boom(e["dunk"], .8)
    [s_pop(c[4] + .2 + .2 * k, 700 - 30 * (k % 3), .12) for k in range(int((e["chg"] - c[4] - .3) / .2))]; s_riser(e["chg"] - .6, .6, .25); s_boom(e["chg"], .7); s_tada(e["chg"] + .05, .2); s_glint(e["chg"] + .2, .09)
    s_sad(c[5] + .02, .1); s_thud(e["old"] - .05, .5); s_boing(e["old"] + .05, 220, .22); s_thud(e["var"], .6)
    s_pop(c[6] + .05, 480); s_pop(e["not"], 380, .35); s_riser(e["hint"] - .45, .45, .25); s_boom(e["hint"], .6); s_glint(e["hint"], .12); s_tada(e["hint"] + .08, .2); s_whoosh(e["loop"] - .1, .5, .4)
def gate(tt): e = EV; return gates(tt, (e["don"] - .15, e["don"] + .15, .1), (e["dunk"] - .3, e["dunk"] + .2, 0), (EV["cut"][5], e["old"] + .1, .15), (e["chg"] - .2, e["chg"], 0), (e["hint"] - .2, e["hint"], 0))
