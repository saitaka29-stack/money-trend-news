"""さおだけ屋：漫画の描き文字・吹き出し・字幕・音（overlay.py から読み込まれる）"""
exec(open(f"{V}/../common/comic_talk.py").read(), globals())
CAP = caps([(0, 0, 1, ["[さおだけ屋]って、"]), (0, 1, 2, ["買う人を[見ない]のに"]), (0, 2, 3, ["なんで[潰れない]の?"]), (1, 0, 1, ["理由のひとつは、"]), (1, 1, 2, ["[本業]が別にあるから"]), (1, 2, 3, ["と言われています"]),
    (2, 0, 1, ["たとえば、"]), (2, 1, 2, ["町の[金物屋]さん"]), (3, 0, 1, ["配達の[ついで]に、"]), (3, 1, 2, ["[さおだけ]も", "積んで走ります"]), (4, 0, 1, ["[車も人も]、"]), (4, 1, 2, ["もともとあるから"]), (4, 2, 3, ["[余分なお金]は、"]), (4, 3, 4, ["[ほとんど]", "かかりません"]),
    (5, 0, 1, ["だから、"]), (5, 1, 2, ["たまに[1本]", "売れるだけでも"]), (5, 2, 3, ["[もうけ]が残るんです"]), (6, 0, 1, ["強い商売は、"]), (6, 1, 2, ["[ついで]に稼ぐ"])], [])
def title(im, t): k = 1 + .025 * math.sin(t * 7); text(im, (540, 160), "さおだけ屋は", 130, k); text(im, (540, 316), "[なぜ潰れない!?]", 136, k)
def draw(im, t):
    t = fidx(t) / T["fps"]; c, e = EV["cut"], EV; q = lambda a, d=.2: pop(t, a, d); w = 1 + .06 * math.sin(t * 22)
    if t < c[1] or t >= e["loop"]:
        title(im, t); p = at("p", t)
        if e["nob"] < t < c[1]: bubble(im, (400, 560), "今日も0本…" if t < e["why"] else "バレた!?", 84, q(e["nob"] if t < e["why"] else e["why"]) * w, (p[0] + 40, p[1] + 20), t > e["why"])
    elif t < c[2]:
        if t < e["main"] - .1: tag(im, (540, 215), "実は…", 110, q(c[1] + .05), "#8338EC")
        else: shout(im, (540, 225), "本業があった!", 142, q(e["main"]) * w, 4)
        note(im, "※有名な説のひとつ。お店によって違います")
    elif t < c[3]:
        if t < e["shop"] - .05: tag(im, (540, 215), "たとえば…", 110, q(c[2] + .05), "#3A86FF")
        else: shout(im, (540, 215), "町の金物屋!", 150, q(e["shop"]) * w, -4, "#2FA36B")
    elif t < c[4]:
        if t < e["load"] - .1: tag(im, (540, 215), "なべの配達中", 100, q(c[3] + .05), "#2FA36B")
        else: shout(im, (540, 225), "ついでにのせる!", 118, q(e["load"]) * w, 4, "#FF7A00")
    elif t < c[5]:
        if t < e["cost"] - .05: shout(im, (540, 225), "もうある!!" if t > e["have"] else "車も人も…", 165, q(e["have"] if t > e["have"] else c[4] + .05) * w, -4, "#35A65A")
        elif t < e["zero"] - .05: tag(im, (540, 215), "追加のお金は?", 100, q(e["cost"]), "#E0483C")
        else: shout(im, (540, 225), "ほとんどゼロ!", 142, q(e["zero"]) * w, 5)
        note(im, "※イメージです")
    elif t < c[6]:
        if t < e["sell"] - .1: tag(im, (540, 215), "だから…", 110, q(c[5] + .05), "#FF7A1A")
        elif t < e["gain"] - .05: shout(im, (540, 225), "1本売れた!", 155, q(e["sell"]) * w, -4, "#35A65A")
        else: shout(im, (540, 225), "もうかる!!", 170, q(e["gain"]) * w, 5)
    elif t < e["win"] - .05: tag(im, (540, 215), "強い商売は…", 100, q(c[6] + .05), "#2FA36B")
    else: shout(im, (540, 225), "「ついで」が強い!", 110, q(e["win"]) * w, 4)

# ---------- 音 ----------
MUSIC = ([(57, 60, 64, 69), (62, 65, 69, 74), (55, 59, 62, 67), (60, 64, 67, 72)], [0, None, 2, 1, 3, None, 1, 2], 2)
def call(t, g=.12):
    """竿屋さんの売り声ふうの笛（自作の短い節）"""
    for k, (f, d) in enumerate(((587, .22), (659, .2), (587, .2), (494, .42))): add(sfx, t + .2 * k, tone(f, d + .15, .25, ((1, 1), (2, .25))), g)
def sound():
    c, e = EV["cut"], EV; s_boom(0, .5); call(.12); s_sad(e["nob"], .18); s_pop(e["nob"], 300); s_boom(e["why"], .9); s_boing(e["why"], 420, .22)
    s_whoosh(c[1] - .05, .4, .3); s_riser(c[1] + .1, max(.2, e["main"] - c[1] - .1), .22); s_boom(e["main"] + .05, 1.0); s_tada(e["main"] + .1, .13)
    s_ok(c[2] + .05); s_thud(e["shop"] + .1, .8); [s_pop(e["shop"] + .12 + .09 * k, 380 + 90 * k, .28) for k in range(3)]; add(sfx, e["shop"] + .2, tone(1500, .5, .12, BELL), .2)
    s_jet(c[3] - .05, 2.3, .28); [s_thud(e["load"] + .06 + .07 * k, .35) for k in range(5)]; s_boing(e["load"] + .1, 300, .18)
    s_pop(c[4] + .05, 360); s_pop(e["man"], 480); s_boom(e["have"], .6); s_ok(e["have"] + .05); s_ng(e["cost"], .22); s_boing(e["zero"] - .03, 620, .25); s_ok(e["zero"] + .15, .2)
    s_pop(c[5] + .1, 400); s_whoosh(e["sell"] - .1, .5, .45); s_coin(e["sell"] + .35, .22); s_boom(e["gain"], .6); [s_coin(e["gain"] + .15 * k, .16) for k in range(5)]
    s_whoosh(c[6] - .05, .4, .3); s_thud(c[6] + .05, .4); s_boom(e["win"], .8); s_tada(e["win"] + .05, .16); [s_coin(e["win"] + .2 + .2 * k, .12) for k in range(3)]; s_whoosh(e["loop"] - .05, .5, .35)
def gate(tt): e = EV; return gates(tt, (0, e["why"] - .02, .4), (e["main"] - .12, e["main"] + .05, 0), (e["cost"], e["zero"], .35), (e["win"] - .12, e["win"], 0))
