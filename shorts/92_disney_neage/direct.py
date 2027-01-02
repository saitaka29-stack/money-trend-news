"""遊園地の値上げ：漫画の描き文字・字幕・音（overlay.py から読み込まれる）"""
exec(open(f"{V}/../common/comic_talk.py").read(), globals())
CAP = caps([(0, 0, 1, ["[ディズニー]は、"]), (0, 1, 2, ["なぜ[値上げ]する?"]), (1, 0, 1, ["大人の[1日券]は、"]), (1, 1, 2, ["高い日で", "[1万2400円]"]), (2, 0, 1, ["お客さんは、"]), (2, 1, 2, ["7年前より[約500万人]", "減りました"]),
    (3, 0, 1, ["ところが、"]), (3, 1, 2, ["[売上は過去最高]です"]), (4, 0, 1, ["理由は、"]), (4, 1, 2, ["[1人が使うお金]が", "増えたから"]), (4, 2, 3, ["[1人あたり]、"]), (4, 3, 4, ["[約1万8千円]です"]), (5, 0, 1, ["[売上]は、"]), (5, 1, 2, ["[人数]かける、"]), (5, 2, 3, ["[1人が使う金額]で", "決まります"]),
    (6, 0, 1, ["[人数を増やす]だけが、"]), (6, 1, 2, ["[成長]ではありません"])], [])
def title(im, t): k = 1 + .025 * math.sin(t * 7); text(im, (540, 160), "ディズニーは", 130, k); text(im, (540, 316), "[なぜ値上げする!?]", 126, k)
def draw(im, t):
    t = fidx(t) / T["fps"]; c, e = EV["cut"], EV; q = lambda a, d=.2: pop(t, a, d); w = 1 + .06 * math.sin(t * 22)
    if t < c[1] or t >= e["loop"]: title(im, t)
    elif t < c[2]:
        if t < e["price"]: tag(im, (540, 215), "大人の1日券は…", 88, q(c[1] + .05), "#3A6BE0")
        else: shout(im, (540, 215), "1万円こえ!!", 160, q(e["price"]) * w, 4)
        note(im, "※2026年10月から。日によって値段が変わります")
    elif t < c[3]:
        if t < e["drop"]: tag(im, (540, 130), "2018年度", 66, q(c[2] + .05), "#3A6BE0"); shout(im, (540, 285), "3256万人", 168, q(c[2] + .15) * w, 0, "#2F6BFF")
        else: tag(im, (540, 130), "2025年度", 66, q(e["drop"]), "#D8324A"); shout(im, (540, 285), "2753万人…", 158, q(e["drop"] + .1) * w, 0, "#6B5BD6")
    elif t < c[4]:
        if t < e["rise"]: shout(im, (540, 215), "なのに…", 165, q(c[3] + .05) * w, -4, "#8338EC")
        else: shout(im, (540, 180), "売上 過去最高!!", 130, q(e["rise"]) * w, 3); tag(im, (540, 345), "7045億円", 84, q(e["rise"] + .35), "#E88A1A")
        note(im, "※2025年度。営業のもうけは前の年より減っています")
    elif t < c[5]:
        if t < e["more"]: tag(im, (540, 215), "その理由は…", 92, q(c[4] + .05), "#5B6075")
        elif t < e["avg"]: shout(im, (540, 215), "あれもこれも!", 148, q(e["more"] + .1) * w, 4, "#FF7A00")
        else: tag(im, (540, 130), "1人あたりの平均", 66, q(e["avg"]), "#D8324A"); shout(im, (540, 290), "約1万8千円!!", 150, q(e["man"]) * w, 0)
        note(im, "※2025年度の1人あたり売上高 1万8403円")
    elif t < c[6]:
        g = ease_(t, e["per"] + .35, .7); p = at("b", t)
        if t < e["per"]: shout(im, (540, 230), "売上=人数×金額", 118, q(e["kake"] - .5) * w, 0, "#2F6BFF")
        else: shout(im, (540, 230), "客単価アップ!!", 140, q(e["per"]) * w, 4)
        if p and t > c[5] + .3: tag(im, (p[0], p[1] - 70), "売上", 74, 1, "#12A865")
        if t > e["kake"]: tag(im, (600, 1480), "人数", 60, q(e["kake"]), "#3A6BE0")
        if t > e["per"]: tag(im, (150, p[1] - 70), "金額", 60, q(e["per"]), "#E88A1A")
    else:
        if t < e["grow"]: shout(im, (540, 215), "人数だけ?", 160, q(c[6] + .05) * w, -4, "#6B5BD6")
        else: tag(im, (200, 90), "人数だけ", 62, 1, "#6B5BD6"); shout(im, (540, 905), "1人の満足も!", 140, q(e["grow"]) * w, 4)

# ---------- 音 ----------
MUSIC = ([(60, 64, 67, 72), (65, 69, 72, 77), (62, 65, 69, 74), (55, 59, 62, 67)], [0, 2, 3, 2, 1, 2, 3, None], 2)
def s_reg(t, g=.2): s_tick(t, .3); add(sfx, t + .03, tone(2093, .7, .2, BELL), g); add(sfx, t + .1, tone(2637, .7, .22, BELL), g)
def sound():
    c, e = EV["cut"], EV; s_boom(0, .6); [s_pop(.1 + .22 * k, 420 + 60 * (k % 3), .18) for k in range(4)]; s_whoosh(e["jump"] - .1, .4, .4); s_boom(e["jump"] + .15, .9); s_reg(e["jump"] + .25)
    s_whoosh(c[1], .4, .3); s_riser(e["price"] - .5, .5, .3); s_boom(e["price"], .9); s_reg(e["price"] + .1); [s_whoosh(e["price"] + .15 + .2 * k, .2, .3) for k in range(3)]
    [s_pop(c[2] + .05 + .07 * k, 360 + 30 * k, .2) for k in range(9)]; s_sad(e["drop"] + .1, .24); [s_whoosh(e["drop"] + .15 * k, .2, .5) for k in range(6)]
    s_pop(c[3] + .05, 300); s_riser(e["rise"] - .35, .4, .35); s_boom(e["rise"], .9); s_tada(e["rise"] + .1, .16); [s_coin(e["rise"] + .35 + .22 * k, .14) for k in range(4)]
    s_pop(c[4] + .05, 380); [(s_pop(e["more"] + .28 * k, 420 + 60 * k, .28), s_coin(e["more"] + .05 + .28 * k, .1)) for k in range(5)]; [s_coin(e["avg"] + .2 + .06 * k, .08) for k in range(10)]; s_boom(e["man"], .8); s_reg(e["man"] + .05)
    s_thud(c[5] + .1, .5); [s_pop(e["kake"] - .5 + .07 * k, 460 + 40 * k, .2) for k in range(5)]; s_ok(e["kake"]); s_riser(e["per"] + .2, .85, .35); s_boom(e["per"] + 1.0, .7); s_ok(e["per"] + 1.05)
    s_ng(c[6] + .05, .22); s_thud(e["grow"] - .05, .7); s_tada(e["grow"], .18); [s_coin(e["grow"] + .25 + .22 * k, .13) for k in range(4)]; s_whoosh(e["loop"] - .05, .5, .35)
def gate(tt): e = EV; return gates(tt, (e["jump"] - .15, e["jump"] + .12, 0), (e["price"] - .15, e["price"] + .05, 0), (e["rise"] - .18, e["rise"], 0), (e["man"] - .15, e["man"], 0), (e["grow"] - .18, e["grow"], 0))
