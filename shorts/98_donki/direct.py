"""ドンキ：描き文字・吹き出し・字幕・音（overlay.py から読み込まれる）"""
exec(open(f"{V}/../common/comic_talk.py").read(), globals())
CAP = caps([(0, 0, 2, ["ドンキは、[なぜ]", "[安い]のでしょうか?"]), (1, 0, 1, ["ヒントは、"]), (1, 1, 2, ["倉庫で[泣いている]", "商品です"]), (2, 0, 1, ["[売れ残り]や、"]), (2, 1, 2, ["もう[作らない商品]"]), (2, 2, 3, ["メーカーは", "[困っています]"]),
    (3, 0, 1, ["そこで[ドンキ]が、"]), (3, 1, 2, ["[まとめて安く]", "買い取ります"]), (4, 0, 1, ["[売り場の目安]は、"]), (4, 1, 2, ["[いつもの商品]が6、"]), (4, 2, 3, ["[訳あり品]が4"]),
    (5, 0, 1, ["だから[「何か安い物]", "[がある」]と、"]), (5, 1, 2, ["[また行きたく]", "なるのです"]), (6, 0, 1, ["人の[「困った」]を", "引き受ける店が、"]), (6, 1, 2, ["[安さで勝つ]", "のです"])], [])
def title(im, t):
    k = 1 + .025 * math.sin(t * 7); text(im, (540, 160), "ドンキは", 156, k); text(im, (540, 326), "[なぜ安い!?]", 166, k)
def draw(im, t):
    t = fidx(t) / T["fps"]; c, e = EV["cut"], EV; q = lambda a, d=.2: pop(t, a, d); w = 1 + .06 * math.sin(t * 22)
    if t < c[1] or t >= e["loop"]: title(im, t)
    elif t < c[2]:
        if t < e["cry"]: tag(im, (540, 215), "ここは、倉庫…", 104, q(c[1] + .05), "#4B5488")
        else: shout(im, (540, 215), "うわ〜ん!!", 168, q(e["cry"]) * w, -4, "#1F9BE0"); bubble(im, (540, 470), "だれか買って〜", 62, q(e["cry"] + .35))
    elif t < c[3]:
        if t < e["old"]: tag(im, (540, 215), "売れ残り", 120, q(c[2] + .05), "#D9861F")
        elif t < e["koma"]: tag(im, (540, 215), "もう作らない商品", 104, q(e["old"]), "#7A5FC0")
        else: shout(im, (540, 215), "置き場がない〜!", 128, q(e["koma"]) * w, -4, "#5B6BD8")
    elif t < c[4]:
        if t < e["buy"]: shout(im, (540, 215), "待った!!", 200, q(c[3] + .1) * w, 5)
        else: shout(im, (540, 215), "まとめて買う!!", 140, q(e["buy"]) * w, 4); bubble(im, (800, 480), "助かった〜!", 62, q(e["buy"] + .7))
    elif t < c[5]:
        tag(im, (540, 190), "売り場の目安は…", 96, q(c[4] + .05), "#2F9E5B"); note(im, "※店頭に並べる割合の目安です（2019年の記事より）")
        for n, a, s, col, x in (("a", "six", "6", "#3A6FD8", 120), ("b", "four", "4", "#FF3B3B", 120)):
            if t >= e[a]: shout(im, (x, at(n, t)[1]), s, 230, q(e[a]) * (w if n == "b" else 1), 0, col)
    elif t < c[6]:
        if t < e["again"]: tag(im, (540, 215), "今日は何があるかな?", 92, q(c[5] + .05), "#D9861F")
        else: shout(im, (540, 215), "また来ちゃう!", 140, q(e["again"]) * w, 4)
    elif t < e["win"]: tag(im, (540, 215), "「困った」を引き受ける", 88, q(c[6]), "#2F9E5B")
    else: shout(im, (540, 215), "だから安い!!", 158, q(e["win"]) * w, 4)
MUSIC = ([(60, 64, 67, 72), (57, 60, 64, 69), (65, 69, 72, 77), (67, 71, 74, 79)], [0, 2, 1, 3, 2, None, 3, 1], 0)
def sound():
    c, e = EV["cut"], EV; s_boom(0, .7); [s_pop(.12 + .1 * k, 380 + 50 * k, .2) for k in range(5)]; s_boom(e["why"], .7); [s_boing(e["why"] + .1 + .3 * k, 300 - 40 * k, .2) for k in range(3)]
    s_thud(c[1] + .05, .4); s_sad(e["cry"] + .05, .16); [s_pop(e["cry"] + .3 * k, 900 - 60 * k, .1) for k in range(6)]
    [s_thud(c[2] + .35 + .22 * k, .35) for k in range(4)]; [s_thud(e["old"] + .3 + .22 * k, .35) for k in range(4)]; s_boom(e["koma"], .7); s_boing(e["koma"] + .15, 180, .25)
    s_whoosh(c[3], .6, .35); s_thud(c[3] + .3, .5); s_boom(e["buy"], .7); [(s_whoosh(e["buy"] + .16 * k, .25, .35), s_pop(e["buy"] + .45 + .16 * k, 380 + 70 * k, .28)) for k in range(5)]; [s_coin(e["buy"] + .4 + .15 * k, .1) for k in range(5)]
    [s_pop(c[4] + .25 + .12 * k, 360 + 50 * k, .25) for k in range(6)]; s_ok(e["six"], .12); [s_pop(e["four"] + .12 * k, 620 + 60 * k, .28) for k in range(4)]; s_boom(e["four"], .6); s_glint(e["four"] + .5, .1)
    [s_whoosh(c[5] + .15 * k, .25, .4) for k in range(3)]; s_ok(c[5] + .8, .14); s_boom(e["again"], .6); s_tada(e["again"], .16)
    s_pop(c[6] + .1, 400); s_riser(e["win"] - .8, .75, .22); s_boom(e["win"], .9); s_tada(e["win"] + .05, .2); s_glint(e["win"] + .3, .1); s_whoosh(e["loop"] - .05, .5, .35)
def gate(tt): e = EV; return gates(tt, (e["why"] - .1, e["why"], 0), (e["cut"][1], e["cut"][2], .25), (e["koma"] - .2, e["cut"][3] + .1, .15), (e["buy"] - .15, e["buy"], 0), (e["four"] - .15, e["four"], 0), (e["win"] - .25, e["win"], 0))
