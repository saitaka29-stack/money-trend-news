"""ビール：描き文字・吹き出し・字幕・音（overlay.py から読み込まれる）"""
exec(open(f"{V}/../common/comic_talk.py").read(), globals())
CAP = caps([(0, 0, 2, ["[ビール]は、", "なぜ[高い]のか?"]), (1, 0, 1, ["理由の[1つ]は、"]), (1, 1, 2, ["[税金]です"]), (2, 0, 2, ["昔は、[麦芽が少ない]", "お酒ほど、"]), (2, 2, 3, ["[税金が安くなる]", "仕組みがありました"]), (3, 0, 1, ["そこで[会社]は、"]), (3, 1, 2, ["麦芽を減らした", "[発泡酒]を売り出します"]),
    (4, 0, 1, ["さらに、"]), (4, 1, 2, ["[エンドウ豆]の成分を", "使ったお酒まで登場"]), (5, 0, 1, ["ところが", "[2026年10月]、"]), (5, 1, 2, ["その税金が", "[ほぼ同じ]に!"]), (6, 0, 1, ["[ルール]が変われば、"]), (6, 1, 2, ["[売れる商品]も", "変わります"])], [])
def title(im, t):
    k = 1 + .025 * math.sin(t * 7); text(im, (540, 160), "ビールは", 150, k); text(im, (540, 326), "[なぜ高い!?]", 166, k)
def draw(im, t):
    t = fidx(t) / T["fps"]; c, e = EV["cut"], EV; q = lambda a, d=.2: pop(t, a, d); w = 1 + .06 * math.sin(t * 22)
    if t < c[1] or t >= e["loop"]: title(im, t); note(im, "※お酒は20歳になってから")
    elif t < c[2]:
        if t < e["tax"]: tag(im, (540, 215), "高い理由は…", 108, q(c[1] + .05), "#4B5488")
        else: shout(im, (540, 215), "ズシーン!!", 185, q(e["tax"]) * w, 4)
    elif t < c[3]:
        if t < e["cheap"]: tag(im, (540, 215), "麦芽の量で…", 108, q(e["less"] - .05), "#D9861F")
        else: shout(im, (540, 215), "税金が変わる!!", 140, q(e["cheap"]) * w, 4)
        [tag(im, (at(f"c{i}", t)[0], 1470), s, 48, q(e["less"] + .2 + .15 * i), "#D9861F") for i, s in enumerate(("麦芽 多い", "少ない", "なし"))]
        text(im, (540, 1838), "※2020年9月までの350mlの酒税：77円・約47円・28円", 36)
    elif t < c[4]:
        if t < e["cutm"]: bubble(im, (420, 250), "麦芽を減らせば…", 84, q(e["co"]))
        elif t < e["born"]: shout(im, (540, 215), "麦、退場〜!!", 160, q(e["cutm"]) * w, -4, "#FF7A00")
        else: shout(im, (540, 215), "発泡酒 誕生!!", 148, q(e["born"]) * w, 4, "#1F9BE0")
    elif t < c[5]:
        if t < e["pop"]: shout(im, (540, 215), "えっ、豆!?", 178, q(c[4] + .1) * w, -4, "#2FA35A")
        else: shout(im, (540, 215), "豆のお酒まで!!", 138, q(e["pop"]) * w, 4, "#2FA35A")
    elif t < c[6]:
        if t < e["same"]: tag(im, (540, 215), "2026年10月", 124, q(c[5] + .2), "#3A6FD8")
        else: shout(im, (540, 215), "税金そろった!!", 140, q(e["same"]) * w, 4); tag(im, (540, 1470), "350mlで 約54円", 66, q(e["same"] + .15), "#D8324A")
        note(im, "※350mlあたりの酒税")
    elif t < e["sell"]: pass
    else: shout(im, (540, 215), "順番が変わる!?", 138, q(e["sell"]) * w, 4)
    if c[6] <= t < e["loop"]: note(im, "※順位はイメージです")
MUSIC = ([(60, 64, 67, 72), (65, 69, 72, 77), (62, 65, 69, 74), (55, 59, 62, 67)], [0, 1, None, 2, 3, None, 2, 1], 0)
def sound():
    c, e = EV["cut"], EV; s_boom(0, .6); s_tick(.12, .25); s_whoosh(.14, .16, .4); s_boing(e["why"], 300, .25)
    s_sad(c[1] + .02, .12); s_boom(e["tax"], 1.1); [s_coin(e["tax"] + .12 + .09 * k, .08) for k in range(6)]
    [s_pop(e["less"] + .1 + .1 * k, 380 + 45 * k, .24) for k in range(4)]; [(s_whoosh(e["cheap"] - .1 + .18 * k, .25, .3), s_coin(e["cheap"] + .3 + .18 * k, .14)) for k in range(3)]
    s_pop(e["co"], 420); s_thud(e["cutm"], .5); [s_whoosh(e["cutm"] + .1 * k, .35, .25) for k in range(4)]; s_boom(e["born"], .6); s_tada(e["born"] + .05, .12)
    s_boing(c[4] + .1, 480, .22); [(s_whoosh(e["pea"] - .1 + .18 * k, .2, .25), s_pop(e["pea"] + .45 + .18 * k, 360 + 70 * k, .3)) for k in range(5)]; s_boom(e["pop"], .6); s_ok(e["pop"] + .1, .14)
    s_pop(c[5] + .2, 360); s_riser(e["oct"], max(.2, e["same"] - e["oct"] - .1), .3); s_boom(e["same"], 1.0); s_coin(e["same"] + .1, .2)
    s_whoosh(e["rule"], .55, .45); s_thud(e["rule"] + .45, .5); s_boom(e["sell"], .7); s_tada(e["sell"] + .25, .14); s_whoosh(e["loop"] - .05, .5, .35)
def gate(tt): e = EV; return gates(tt, (e["tax"] - .25, e["tax"], 0), (e["cutm"] - .15, e["cutm"], 0), (e["pop"] - .15, e["pop"], 0), (e["same"] - .2, e["same"], 0), (e["sell"] - .2, e["sell"], 0))
