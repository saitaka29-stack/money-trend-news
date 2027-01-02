"""パチンコ屋：漫画の描き文字・字幕・音（overlay.py から読み込まれる）"""
exec(open(f"{V}/../common/comic_talk.py").read(), globals())
CAP = caps([(0, 0, 1, ["[パチンコ屋]は、"]), (0, 1, 2, ["なぜ[潰れない]?"]), (1, 0, 1, ["[ガラガラ]なのに、"]), (1, 1, 2, ["[ずっとある]気が", "しますよね"]), (2, 0, 1, ["でも実は、"]), (2, 1, 2, ["[どんどん潰れて]います"]),
    (3, 0, 1, ["[30年前]、"]), (3, 1, 2, ["全国に[約1万8千軒]"]), (3, 2, 3, ["[今]は、"]), (3, 3, 4, ["[約6千5百軒]です"]), (4, 0, 1, ["つまり、"]), (4, 1, 2, ["3軒のうち[約2軒]が", "消えた計算"]), (5, 0, 1, ["[消えた店]は", "目に入らないので、"]), (5, 1, 2, ["[残った店だけ]を", "見てしまうのです"]),
    (6, 0, 1, ["[成功した人だけ]を", "見ても、"]), (6, 1, 2, ["[本当の確率]は", "分かりません"])], [])
def title(im, t): k = 1 + .025 * math.sin(t * 7); text(im, (540, 160), "パチンコ屋は", 130, k); text(im, (540, 316), "[なぜ潰れない!?]", 138, k)
def draw(im, t):
    t = fidx(t) / T["fps"]; c, e = EV["cut"], EV; q = lambda a, d=.2: pop(t, a, d); w = 1 + .06 * math.sin(t * 22)
    if t < c[1] or t >= e["loop"]:
        title(im, t); p = at("p", t)
        if .5 < t < c[1]: bubble(im, (p[0] + 300, p[1] + 70), "客、1人…", 54, q(.5), (p[0] + 95, p[1] + 110))
    elif t < c[2]:
        if t < e["ever"]: shout(im, (540, 215), "ガラガラ…", 165, q(c[1] + .05) * w, -4, "#2F6BFF")
        else: shout(im, (540, 905), "ずっとある!!", 145, q(e["ever"]) * w, 4)
    elif t < c[3]:
        if t < e["but"]: shout(im, (540, 215), "でも実は…", 160, q(c[2] + .05) * w, -4, "#8338EC")
        else: shout(im, (540, 215), "どんどん閉店!!", 138, q(e["but"]) * w, 4)
    elif t < c[4]:
        if t < e["now"]: tag(im, (540, 130), "約30年前", 66, q(c[3] + .05), "#3A6BE0"); shout(im, (540, 290), "約1万8千軒", 168, q(e["ago"] + .2) * w, 0, "#2F6BFF")
        else: tag(im, (540, 130), "今", 66, q(e["now"]), "#D8324A"); shout(im, (540, 290), "約6千5百軒!!", 155, q(e["left"]) * w, 0)
        note(im, "※1995年 18,244軒→2025年末 6,464軒（警察庁）")
    elif t < c[5]:
        if t < e["gone"]: tag(im, (540, 215), "3軒あったら…", 88, q(c[4] + .1), "#3A6BE0")
        else: shout(im, (540, 215), "2軒が消えた!!", 148, q(e["gone"]) * w, 4)
        note(im, "※差し引きの計算。新しくできた店もあります")
    elif t < c[6]:
        if t < e["see"]: shout(im, (540, 215), "見えてないよ〜", 135, q(c[5] + .1) * w, -4, "#6B5BD6")
        else: tag(im, (215, 90), "消えた店", 62, 1, "#6B5BD6"); shout(im, (540, 865), "残った店だけ!", 138, q(e["see"]) * w, 4)
    else:
        if t < e["real"]: shout(im, (540, 215), "大成功!!", 175, q(c[6] + .05) * w, 4)
        else: shout(im, (540, 185), "後ろに大勢いた!", 128, q(e["real"]) * w, -3, "#2F6BFF"); tag(im, (540, 345), "生存者バイアス", 78, q(e["real"] + .5), "#D8324A")

_d0 = draw
def draw(im, t):
    for i in range(4):
        p = at(f"g{i}", t)
        if p: ImageDraw.Draw(im).text(p, "閉店", font=font(50), fill="#4B5488", anchor="mm")
    _d0(im, t)

# ---------- 音 ----------
MUSIC = ([(60, 64, 67, 72), (57, 60, 64, 69), (53, 57, 60, 65), (55, 59, 62, 67)], [0, 1, 2, 3, 2, None, 1, 2], 1)
def s_ball(t, n=8, g=.08): [add(sfx, t + k * .055 + .02 * rng.random(), tone(2600 + 900 * rng.random(), .09, .018, BELL), g) for k in range(n)]
def s_poof(t, g=.35): add(sfx, t, noise(.35, .08, 10), g); s_pop(t, 300, .2)
def sound():
    c, e = EV["cut"], EV; s_boom(0, .6); [s_ball(.1 + .55 * k, 8) for k in range(4)]; s_boing(.5, 300, .2)
    s_whoosh(c[1], .5, .6); s_sad(c[1] + .15, .16); s_thud(e["ever"] - .05, .6); s_tada(e["ever"], .12); s_ball(e["ever"] + .1, 14)
    s_pop(c[2] + .05, 300); s_boom(e["but"] - .05, .8); [s_poof(e["but"] - .15 + .24 * k) for k in range(6)]
    [s_pop(e["ago"] + .05 * k, 330 + 25 * k, .2) for k in range(18)]; s_boom(e["ago"] + .2, .5); [s_poof(e["now"] + .15 + .1 * k, .25) for k in range(12)]; s_boom(e["left"], .9)
    [s_pop(c[4] + .1 + .12 * k, 380 + 60 * k, .26) for k in range(3)]; [s_poof(e["gone"] + .05 + .3 * k, .45) for k in (0, 1)]; s_sad(e["gone"] + .5, .18)
    s_whoosh(c[5], .5, .6); [s_boing(c[5] + .15 + .4 * k, 520 + 60 * k, .12) for k in range(3)]; s_thud(e["see"] - .05, .6); s_ok(e["see"] + .05); s_ball(e["see"] + .15, 10)
    s_tada(e["win"], .18); [s_coin(e["win"] + .2 + .25 * k, .15) for k in range(4)]; s_whoosh(e["real"] - .2, .6, .6); s_boom(e["real"] + .1, .9); s_sad(e["real"] + .3, .12); s_pop(e["real"] + .5, 500); s_whoosh(e["loop"] - .05, .5, .35)
def gate(tt): e = EV; return gates(tt, (e["ever"] - .15, e["ever"], 0), (e["but"] - .2, e["but"], 0), (e["left"] - .15, e["left"] + .1, 0), (e["real"] - .15, e["real"] + .15, 0))
