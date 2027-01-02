"""ホテル：描き文字・吹き出し・字幕・音（overlay.py から読み込まれる）"""
exec(open(f"{V}/../common/comic_talk.py").read(), globals())
CAP = caps([(0, 0, 2, ["[ホテル]は、なぜ", "こんなに[高い]のか?"]), (1, 0, 2, ["実は、[部屋が空いて]", "いても、"]), (1, 2, 3, ["[「満室です」]と", "断ることがあります"]), (2, 0, 1, ["足りないのは、", "[部屋ではなく]"]), (2, 1, 2, ["[掃除や接客]を", "する[人]です"]),
    (3, 0, 1, ["[掃除が終わらない]", "部屋は、"]), (3, 1, 2, ["お客さんに", "[売れません]"]), (4, 0, 1, ["そこへ[旅行客]が増え、"]), (4, 1, 2, ["売れる部屋の", "[取り合い]になります"]), (5, 0, 2, ["だからホテルは、[無理に", "満室にせず]、"]), (5, 2, 3, ["1部屋の[値段を上げて]", "利益を守ります"]),
    (6, 0, 1, ["[大事なのは]、"]), (6, 1, 2, ["[売った数]より、"]), (6, 2, 3, ["[残った利益]です"])], [])
def title(im, t):
    k = 1 + .025 * math.sin(t * 7); text(im, (540, 160), "ホテルは", 150, k); text(im, (540, 326), "[なぜ高い!?]", 166, k)
def draw(im, t):
    t = fidx(t) / T["fps"]; c, e = EV["cut"], EV; q = lambda a, d=.2: pop(t, a, d); w = 1 + .06 * math.sin(t * 22)
    if t < c[1] or t >= e["loop"]: title(im, t); text(im, (540, 1838), "※大手ホテルの平均は1泊1万8003円(2026年4〜6月)", 36)
    elif t < c[2]:
        if t > e["empty"]: bubble(im, (540, 200), "ぼく、空いてるよ!", 92, q(e["empty"]), at("b", t), True)
        if t > e["full"] + .3: shout(im, (700, 985), "満室です!!", 130, q(e["full"] + .3) * w, 4)
    elif t < c[3]:
        if t < e["man"] - .1: tag(im, (540, 215), "部屋はある!", 112, q(c[2] + .05), "#2F7FD8")
        else: shout(im, (540, 215), "人が足りない!!", 142, q(e["man"] - .05) * w, 4)
    elif t < c[4]:
        if t < e["stop"]: tag(im, (540, 215), "掃除がまだの部屋", 96, q(c[3] + .05), "#4B5488")
        else: shout(im, (540, 215), "売れない!!", 180, q(e["stop"]) * w, -4, "#5B6BD8")
    elif t < c[5]:
        if t < e["tug"]: shout(im, (540, 215), "ドドドドッ", 160, q(c[4] + .1) * w, 4, "#FF7A00")
        else: shout(im, (540, 215), "部屋の取り合い!!", 124, q(e["tug"]) * w, 4)
    elif t < c[6]:
        if t < e["up"]: tag(im, (540, 215), "無理に満室にしない", 92, q(e["easy"] - .1), "#D9861F")
        else: shout(im, (540, 215), "値上げ!!", 190, q(e["up"]) * w, 4)
        note(im, "※値段はイメージです")
    else:
        if t < e["left"]: tag(im, (540, 215), "どっちが大事?", 104, q(c[6] + .05), "#3A6FD8")
        else: shout(im, (540, 215), "利益の勝ち!!", 156, q(e["left"]) * w, 4)
        tag(im, at("l", t), "売った数", 56, q(e["num"]), "#3A6FD8"); tag(im, at("r", t), "残った利益", 56, q(e["left"]), "#D8324A")
MUSIC = ([(60, 64, 67, 71), (57, 60, 64, 67), (62, 65, 69, 72), (55, 59, 62, 65)], [0, 2, 1, None, 3, 2, None, 1], 0)
def sound():
    c, e = EV["cut"], EV; s_boom(0, .7); s_boom(e["why"], .6); s_boing(e["why"] + .1, 300, .22)
    s_pop(c[1] + .05, 320); s_boing(e["empty"], 420, .25); s_whoosh(e["full"] - .15, .5, .3); s_ng(e["full"] + .3, .3); s_boom(e["full"] + .28, .5)
    [s_pop(c[2] + .05 * k, 340 + 50 * k, .2) for k in range(6)]; s_ng(e["non"], .22); s_whoosh(e["man"] - .15, .6, .3); [s_whoosh(e["man"] + .3 + .3 * k, .22, .22) for k in range(5)]
    s_sad(c[3] + .05, .16); s_boom(e["stop"], 1.0); s_ng(e["stop"] + .12, .2)
    [s_thud(c[4] + .1 + .12 * k, .22 + .02 * k) for k in range(8)]; s_boom(e["tug"], .8); [s_boing(e["tug"] + .35 + .4 * k, 240 + 30 * k, .14) for k in range(3)]
    s_pop(c[5] + .1, 400); s_tick(e["easy"], .2); s_boom(e["up"], .7); s_coin(e["up"] + .05); s_pop(e["up"] + .55, 560, .3); s_boom(e["up"] + .55, .5); [s_coin(e["gain"] + .11 * k, .08) for k in range(9)]
    s_pop(c[6] + .05, 400); s_thud(e["num"], .5); s_whoosh(e["left"] - .2, .5, .22); s_boom(e["left"], .9); s_coin(e["left"] + .1, .2); s_tada(e["left"] + .3, .14); s_whoosh(e["loop"] - .05, .5, .35)
def gate(tt): e = EV; return gates(tt, (e["full"] + .05, e["full"] + .3, 0), (e["man"] - .25, e["man"] - .05, 0), (e["stop"] - .2, e["stop"] + .5, .1), (e["tug"] - .15, e["tug"], 0), (e["up"] - .25, e["up"], 0), (e["left"] - .25, e["left"], 0))
