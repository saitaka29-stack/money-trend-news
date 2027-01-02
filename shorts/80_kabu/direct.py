"""株：漫画の描き文字・吹き出し・字幕・音（overlay.py から読み込まれる）"""
exec(open(f"{V}/../common/comic_talk.py").read(), globals())
CAP = caps([(0, 0, 2, ["[株]は、", "なぜ[下がる]?"]), (0, 2, 3, ["[過去最高の成績]でも、"]), (0, 3, 4, ["[売られる]ことが", "あります"]), (1, 0, 1, ["[株の値段]は、"]), (1, 1, 2, ["[買いたい人]が多いと", "[上がり]、"]), (1, 2, 3, ["[売りたい人]が多いと", "[下がります]"]),
    (2, 0, 1, ["たとえば、"]), (2, 1, 2, ["テストで[90点]を取った、"]), (2, 2, 3, ["[会社くん]"]), (3, 0, 1, ["[すごい!]"]), (3, 1, 3, ["でも、[みんな]は、"]), (3, 3, 4, ["[95点]を", "[期待]していました"]),
    (4, 0, 1, ["期待して[先に買っていた]", "人が、"]), (4, 1, 2, ["[がっかり]して", "[売り始めます]"]), (5, 0, 1, ["だから、"]), (5, 1, 2, ["[いい成績]なのに、"]), (5, 2, 3, ["株は[下がる]"]), (6, 0, 1, ["[値段を動かす]のは、"]), (6, 1, 2, ["[成績だけ]ではなく、"]), (6, 2, 3, ["[期待との差]です"])], [])
def title(im, t): k = 1 + .025 * math.sin(t * 7); text(im, (540, 150), "株は", 124, k); text(im, (540, 302), "[なぜ下がる!?]", 158, k)
def draw(im, t):
    t = fidx(t) / T["fps"]; c, e = EV["cut"], EV; q = lambda a, d=.2: pop(t, a, d); w = 1 + .06 * math.sin(t * 22)
    if t < c[1] or t >= e["loop"]:
        if e["sold"] < t < c[1]: shout(im, (540, 225), "売られた!!", 170, q(e["sold"]) * w, 5, "#2F6BFF")
        else: title(im, t)
    elif t < c[2]:
        if t < e["buy"]: tag(im, (540, 215), "株の値段の決まり方", 80, q(c[1] + .1), "#FF7A00")
        elif t < e["sell"]: shout(im, (540, 235), "グーーン!", 170, q(e["buy"] + .1) * w, 6)
        else: shout(im, (540, 235), "ガクッ…", 175, q(e["sell"] + .15) * w, -6, "#2F6BFF")
    elif t < c[3]:
        if t < e["p90"]: tag(im, (540, 215), "テストでたとえると…", 78, q(c[2] + .05), "#1FBF5B")
        else: shout(im, (540, 215), "90点!!", 180, q(e["p90"]) * w, 5)
        note(im, "※点数は、しくみを伝えるたとえです")
    elif t < c[4]:
        if t < e["but"]: shout(im, (540, 215), "すごい!!", 185, q(e["wow"]) * w, 5)
        elif t < e["e95"] - .1: shout(im, (540, 900), "シーン…", 120, q(e["but"] + .1), -4, "#C9D4FF", "#2B3266")
        elif t >= e["e95"]: tag(im, (250, 110), "会社くんの結果", 54, 1, "#E0483C"); tag(im, (270, 848), "みんなの期待", 62, q(e["e95"]), "#FF9A00")
        if t > e["e95"]: note(im, "※点数は、しくみを伝えるたとえです")
    elif t < c[5]:
        if t < e["gas"]: tag(im, (540, 215), "先に買っていた人", 84, q(c[4] + .1), "#3A86FF")
        elif t < e["throw"]: shout(im, (540, 235), "ガーーン!!", 175, q(e["gas"]) * w, -5, "#8FA4FF", "#1F2A5A")
        else: shout(im, (540, 235), "売り!売り!!", 160, q(e["throw"]) * w, 6, "#2F6BFF")
    elif t < c[6]:
        if t > e["drop"] - .05: shout(im, (640, 250), "ズルッ!!", 190, q(e["drop"] - .05) * w, -10, "#2F6BFF")
        elif t > e["good"]: tag(im, (720, 260), "いい成績なのに…", 66, q(e["good"]), "#E0483C")
    else:
        if t > c[6] + .35: p = at("e", t); shout(im, (p[0], p[1] - 60), "95", 130, q(c[6] + .35), 0, "#1A1420"); tag(im, (p[0], p[1] + 55), "期待", 60, q(c[6] + .35), "#FF9A00")
        if t > e["only"]: p = at("r", t); shout(im, (p[0], p[1] - 60), "90", 130, q(e["only"] + .1), 0, "#E0302E"); tag(im, (p[0], p[1] + 55), "成績", 60, q(e["only"] + .1), "#E0483C")
        if t < e["gap"]: tag(im, (540, 215), "値段を動かすのは…", 84, q(c[6] + .1), "#D8324A")
        else: shout(im, (540, 215), "期待との差!!", 160, q(e["gap"]) * w, 5); p = at("g", t); shout(im, p, "差", 105, q(e["gap"] + .1) * w, 0, "#FFE03A", "#1F3FA0")

# ---------- 音 ----------
MUSIC = ([(57, 60, 64, 67), (53, 57, 60, 64), (55, 59, 62, 65), (60, 64, 67, 71)], [0, None, 2, 1, 3, None, 2, 1], 0)
def sound():
    c, e = EV["cut"], EV; s_tada(0, .12); s_boom(e["fall"] + .22, 1.0); s_whoosh(e["fall"] - .1, .5, .35); s_boing(e["fall"] + .3, 280, .22); s_sad(e["fall"] + .6, .14); s_boom(e["sold"], .7); s_ng(e["sold"] + .1, .2)
    s_whoosh(c[1] - .05, .4, .3); s_pop(c[1] + .1, 420); s_riser(e["buy"], .55, .4); s_ok(e["buy"] + .55); [s_thud(e["buy"] - .05 + k * .08, .22) for k in range(6)]; [s_thud(e["sell"] - .05 + k * .08, .22) for k in range(6)]; s_boom(e["sell"] + .5, .9); s_boing(e["sell"] + .2, 220, .25)
    s_pop(c[2] + .05, 380); s_tada(e["p90"], .15); s_glint(e["p90"] + .2, .1); s_pop(e["p90"], 600)
    s_boom(e["wow"], .6); s_ok(e["wow"] + .1); s_thud(e["but"], .7); [s_pop(e["e95"] - .1 + .07 * k, 420 + 80 * k, .32) for k in range(3)]; s_boom(e["e95"] + .1, .55)
    s_pop(c[4] + .1, 440); s_boom(e["gas"] - .05, .95); s_ng(e["gas"] + .1, .22); [(s_whoosh(e["throw"] + .09 * k, .3, .25), s_pop(e["throw"] + .09 * k, 340 + 40 * k, .16)) for k in range(8)]
    s_whoosh(c[5], .4, .3); s_pop(e["good"], 520); s_boing(e["drop"] - .1, 380, .3); s_jet(e["drop"] - .1, .95, .5)
    s_thud(c[6] + .4, .5); s_pop(c[6] + .35, 400); s_thud(e["only"] + .2, .5); s_pop(e["only"] + .1, 520); s_boom(e["gap"] - .05, .9); s_tada(e["gap"] + .05, .15); s_whoosh(e["loop"] - .05, .5, .35)
def gate(tt): e = EV; return gates(tt, (e["fall"] - .1, e["fall"] + .5, 0), (e["sell"] - .1, e["sell"] + .1, 0), (e["but"] - .05, e["e95"] - .1, .15), (e["gas"] - .15, e["throw"], .1), (e["drop"] - .2, e["drop"] + .1, 0), (e["gap"] - .25, e["gap"], 0))
