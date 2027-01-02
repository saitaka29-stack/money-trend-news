"""マンション：描き文字・吹き出し・字幕・音（overlay.py から読み込まれる）"""
exec(open(f"{V}/../common/comic_talk.py").read(), globals())
CAP = caps([(0, 0, 2, ["[マンション]は、なぜ", "こんなに[高い]のか?"]), (1, 0, 1, ["[東京23区]の[新築]は、"]), (1, 1, 2, ["平均[1億3613万円]です"]), (2, 0, 2, ["まず、[材料代]と", "[人件費]が上がりました"]), (3, 0, 1, ["[土地]も手に", "入りにくく、"]), (3, 1, 2, ["首都圏で", "[売り出す数]は、"]), (3, 2, 3, ["[過去最少]です"]),
    (4, 0, 1, ["でも、"]), (4, 1, 2, ["もう1つ[カラクリ]が", "あります"]), (5, 0, 1, ["[5000万円]の家が", "[4軒]でも、"]), (5, 1, 2, ["[5億円]が1軒", "まざると、"]), (5, 2, 3, ["平均は[1億4000万円]に", "なるんです"]), (6, 0, 1, ["[平均]を見たら、"]), (6, 1, 2, ["[中身]まで見る"]), (6, 2, 4, ["それが、[数字に]", "[だまされない]コツです"])], [])
def title(im, t):
    k = 1 + .025 * math.sin(t * 7); text(im, (540, 160), "マンションは", 138, k); text(im, (540, 326), "[なぜ高い!?]", 166, k)
def draw(im, t):
    t = fidx(t) / T["fps"]; c, e = EV["cut"], EV; q = lambda a, d=.2: pop(t, a, d); w = 1 + .06 * math.sin(t * 22)
    if t < c[1] or t >= e["loop"]: title(im, t); text(im, (540, 1838), "※東京23区の新築の平均価格(2025年)", 38)
    elif t < c[2]:
        if t < e["avg"]: tag(im, (540, 215), "東京23区の新築", 104, q(c[1] + .05), "#3A6FD8")
        else: shout(im, (540, 215), "平均でこれ!?", 162, q(e["avg"]) * w, 4)
        note(im, "※2025年 不動産経済研究所の調査")
    elif t < c[3]:
        shout(im, (540, 215), "グングン上昇!!" if t > e["wage"] else "ドンドンドン!", 138, q(e["wage"] if t > e["wage"] else e["mat"] - .05) * w, 4)
        tag(im, (880, 1440), "材料代", 62, q(e["mat"]), "#C2602E"); tag(im, (190, 1440), "人件費", 62, q(e["wage"]), "#2F7FD8")
    elif t < c[4]:
        if t < e["sup"] - .1: shout(im, (540, 215), "土地の取り合い!", 126, q(c[3] + .05) * w, 4, "#2FA35A")
        elif t < e["low"]: tag(im, (540, 215), "売り出す数は…", 104, q(e["sup"] - .05), "#3A6FD8")
        else: shout(im, (540, 215), "これだけ!?", 180, q(e["low"]) * w, -4, "#5B6BD8")
        if t > e["sup"]: text(im, (540, 1838), "※2025年は2万1962戸。1973年の調査開始以来で最少", 36)
    elif t < c[5]:
        if t > e["trick"]: shout(im, (540, 215), "カラクリ発動!!", 138, q(e["trick"]) * w, 4, "#FFE03A", "#7A2FD0")
    elif t < c[6]:
        if t < e["gold"]:
            tag(im, (540, 215), "ふつうの家が4軒", 100, q(c[5] + .05), "#2F9E5B")
            for i in range(4): tag(im, (at(f"h{i}", t)[0], at(f"h{i}", t)[1] - 20), "5000万", 46, q(e["four"] + .1 + .22 * i), "#3A6FD8")
        elif t < e["jump"]: shout(im, (540, 215), "5億円!!", 210, q(e["gold"]) * w, 4)
        else: shout(im, (540, 215), "平均が急上昇!!", 138, q(e["jump"]) * w, 4)
        if t > e["four"] + .95: tag(im, (540, at("v", t)[1]), "平均 1億4000万円" if t > e["jump"] else "平均 5000万円" if t < e["gold"] else "平均 ???", 66 if t > e["jump"] else 56, q(e["jump"] if t > e["jump"] else e["four"] + .95), "#D8324A")
        note(im, "※説明のためのたとえです")
    else:
        if t < e["see"]: tag(im, (540, 215), "この平均、本当?", 104, q(c[6] + .05), "#D9861F")
        else: shout(im, (540, 215), "中身を見ろ!!", 160, q(e["see"]) * w, 4)
        tag(im, at("av", t), "平均", 62, q(c[6] + .05), "#D8324A")
MUSIC = ([(57, 60, 64, 69), (62, 65, 69, 74), (55, 59, 62, 67), (60, 64, 67, 72)], [0, None, 2, 3, 1, 2, None, 3], 0)
def sound():
    c, e = EV["cut"], EV; s_whoosh(.02, .5, .3); s_boom(.3, 1.0); s_boing(.45, 240, .22); s_pop(e["why"], 420, .2)
    [s_pop(c[1] + .1 * k, 330 + 50 * k, .24) for k in range(5)]; s_boom(e["avg"], .9); [s_coin(e["avg"] + .2 + .12 * k, .07) for k in range(8)]
    [s_thud(e["mat"] + .14 * k, .32) for k in range(8)]; s_pop(e["wage"], 480, .3)
    [s_boing(c[3] + .1 + .38 * k, 220 + 30 * k, .15) for k in range(3)]; s_pop(e["sup"], 380); [s_whoosh(e["sup"] + .1 + .11 * k, .25, .2) for k in range(8)]; s_sad(e["low"] + .05, .2); s_thud(e["low"], .6)
    s_riser(c[4] + .05, max(.2, e["trick"] - c[4] - .1), .25); s_boom(e["trick"], .8); s_glint(e["trick"] + .1, .1)
    [s_pop(e["four"] + .22 * k, 380 + 60 * k, .28) for k in range(4)]; s_ok(e["four"] + .95, .1); s_whoosh(e["gold"] - .2, .6, .25); s_boom(e["gold"], 1.1); [s_coin(e["gold"] + .25 + .13 * k, .07) for k in range(7)]; s_riser(e["jump"] - .3, .3, .25); s_boom(e["jump"], .6); s_tada(e["jump"] + .1, .1)
    s_pop(c[6] + .05, 400); s_whoosh(e["see"] - .1, .5, .3); s_boom(e["see"], .6); [s_pop(e["see"] + .05 + .06 * k, 420 + 60 * k, .22) for k in range(5)]; s_tada(e["key"] + .1, .13); s_whoosh(e["loop"] - .05, .5, .35)
def gate(tt): e = EV; return gates(tt, (0, .3, 0), (e["avg"] - .25, e["avg"], 0), (e["low"] - .1, e["low"] + .8, .12), (EV["cut"][4], e["trick"], .1), (e["gold"] - .25, e["gold"], 0), (e["jump"] - .15, e["jump"], 0), (e["see"] - .2, e["see"], 0))
