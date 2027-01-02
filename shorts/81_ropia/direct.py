"""ロピア：漫画の描き文字・吹き出し・字幕・音（overlay.py から読み込まれる）"""
exec(open(f"{V}/../common/comic_talk.py").read(), globals())
CAP = caps([(0, 0, 1, ["スーパーの[ロピア]は、", "なぜ[安い]?"]), (0, 1, 2, ["ヒントは、"]), (0, 2, 3, ["売り場にいる", "[小さな社長]です"]), (1, 0, 1, ["[ロピアの始まり]は、"]), (1, 1, 2, ["町の[お肉屋さん]"]), (2, 0, 2, ["今も、牛を", "[一頭まるごと]買って、"]), (2, 2, 3, ["[安く]しているそうです"]),
    (3, 0, 1, ["さらに、"]), (3, 1, 2, ["[仕入れ]も[値段]も、"]), (3, 2, 3, ["売り場の[チーフ]が", "決めます"]), (4, 0, 1, ["「今日はこれが[安い!]」"]), (4, 1, 2, ["と思ったら、", "[すぐ動ける]"]), (5, 0, 1, ["ただし、"]), (5, 1, 2, ["[売れ残ったら]、"]), (5, 2, 3, ["その[責任]も", "背負います"]),
    (6, 0, 1, ["[強いお店]は、"]), (6, 1, 2, ["[現場]に、"]), (6, 2, 3, ["[決める力]を", "渡しているのです"])], [])
def title(im, t): k = 1 + .025 * math.sin(t * 7); text(im, (540, 160), "ロピアは", 130, k); text(im, (540, 316), "[なぜ安い!?]", 166, k)
def draw(im, t):
    t = fidx(t) / T["fps"]; c, e = EV["cut"], EV; q = lambda a, d=.2: pop(t, a, d); w = 1 + .06 * math.sin(t * 22)
    if t < c[1] or t >= e["loop"]:
        if e["open"] < t < e["pop"] - .05: shout(im, (540, 230), "パカッ!!", 185, q(e["open"]) * w, 6, "#FF7A00")
        elif e["pop"] - .05 <= t < c[1]: shout(im, (540, 230), "小さな社長!?", 158, q(e["pop"] - .05) * w, 4)
        else: title(im, t)
    elif t < c[2]:
        if t < e["but"]: tag(im, (540, 215), "ロピアの始まり", 88, q(c[1] + .05), "#8A4B2A")
        else: shout(im, (540, 225), "お肉屋さん!", 160, q(e["but"]) * w, 4, "#D8324A")
    elif t < c[3]:
        if t < e["cow"]: tag(im, (540, 215), "今も、お肉が得意", 84, q(c[2] + .05), "#3A86FF")
        elif t < e["cheap"]: shout(im, (540, 170), "ドーーン!!", 165, q(e["cow"]) * w, -5, "#FF7A00")
        else: shout(im, (540, 235), "だから安い!!", 158, q(e["cheap"]) * w, 5)
    elif t < c[4]:
        if t < e["buyp"]: tag(im, (540, 215), "さらに、売り場では…", 78, q(c[3] + .05), "#3A86FF")
        elif t < e["chi"]: a, b = (q(e["buyp"]), q(e["buyp"] + .35)); tag(im, (300, 235), "仕入れ", 96, a, "#E0483C"); tag(im, (780, 235), "値段", 96, b, "#FF9A00")
        else:
            shout(im, (540, 215), "チーフが決める!", 132, q(e["chi"]) * w, 4)
            for n, s, k, b in (("a", "肉", 0, "#E0483C"), ("b", "魚", 1, "#3A86FF"), ("c", "野菜", 2, "#35A65A")): p = at(n, t); tag(im, (p[0], p[1] - 125), s, 58, q(e["chi"] + .08 * k), b)
        note(im, "※店や売り場によって違う場合があります")
    elif t < c[5]:
        if t < e["run"]: shout(im, (540, 215), "ピーン!!", 185, q(e["find"]) * w, 6, "#FFB400")
        else: tag(im, (190, 100), "見つけた!", 56, 1, "#E0483C"); shout(im, (600, 1000), "すぐ動く!!", 135, q(e["run"]) * w, 4)
    elif t < c[6]:
        if t < e["left"]: tag(im, (540, 215), "ただし…", 100, q(c[5] + .05), "#4B5488")
        elif t < e["resp"]: shout(im, (540, 235), "ドサドサッ!", 155, q(e["left"]) * w, -5, "#7CCB5A", "#1A3A1A")
        else: shout(im, (540, 190), "ズシーーン!!", 155, q(e["resp"] + .12) * w, 4, "#C9D4FF", "#2B3266")
    else:
        if t < e["hand"]:
            tag(im, (540, 215), "強いお店の共通点", 86, q(c[6] + .05), "#D8324A")
            if t > e["gen"]: p = at("b", t); tag(im, (p[0], p[1] - 130), "決める力", 54, q(e["gen"]), "#FF9A00")
        else: shout(im, (540, 215), "決める力を渡す!", 134, q(e["hand"]) * w, 4)

# ---------- 音 ----------
MUSIC = ([(60, 64, 67, 69), (65, 69, 72, 76), (62, 65, 69, 72), (55, 59, 62, 65)], [0, 1, 2, None, 3, 2, None, 1], 0)
def sound():
    c, e = EV["cut"], EV; s_boom(0, .6); s_pop(.1, 420); s_coin(1.1, .16); s_boing(e["open"], 300, .3); s_boom(e["open"] + .05, .7); s_whoosh(e["open"] - .1, .5, .35); [s_pop(e["pop"] - .05 + .12 * k, 420 + 110 * k, .4) for k in range(3)]; s_tada(e["pop"] + .4, .12)
    s_whoosh(c[1] - .05, .4, .3); s_pop(c[1] + .1, 360); s_thud(e["but"], .6); s_ok(e["but"] + .05)
    s_pop(c[2] + .05, 400); s_boom(e["cow"] - .02, 1.0); s_boing(e["cow"] + .1, 180, .3); s_pop(e["cow"] + .28, 520); [s_pop(e["cheap"] - .1 + .1 * k, 480 + 80 * k, .32) for k in range(3)]; s_coin(e["cheap"] + .2); s_coin(e["cheap"] + .45, .14)
    s_whoosh(c[3], .4, .28); s_thud(e["buyp"], .5); s_pop(e["buyp"], 440); s_thud(e["buyp"] + .35, .5); s_pop(e["buyp"] + .35, 560); s_boom(e["chi"], .7); s_tada(e["chi"] + .05, .13)
    s_glint(e["find"], .16); s_boing(e["find"], 480, .22); s_jet(e["run"] - .05, 1.3, .4); [s_thud(e["run"] + .21 * k, .28) for k in range(7)]
    s_pop(c[5] + .05, 300); [s_thud(e["left"] - .0 + .09 * k, .5) for k in range(6)]; s_boom(e["resp"] + .14, 1.1); s_sad(e["resp"] + .45, .18)
    s_whoosh(c[6] - .05, .4, .3); s_pop(c[6] + .05, 400); s_glint(e["gen"], .1); s_whoosh(e["hand"] - .1, .45, .4); s_boom(e["hand"] + .15, .7); s_tada(e["hand"] + .2, .16); s_whoosh(e["loop"] - .05, .5, .35)
def gate(tt): e = EV; return gates(tt, (e["open"] - .2, e["open"] + .1, 0), (e["cow"] - .2, e["cow"], 0), (e["find"] - .15, e["find"] + .15, 0), (e["left"] - .1, e["resp"] + 1.0, .15), (e["hand"] - .2, e["hand"] + .05, 0))
