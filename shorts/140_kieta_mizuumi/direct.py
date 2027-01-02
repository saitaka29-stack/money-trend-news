"""消えた湖：描き文字・吹き出し・字幕・音（overlay.py から読み込まれる）"""
exec(open(f"{V}/../common/comic_talk.py").read(), globals())
CAP = caps([(0, 0, 1, ["[この湖]、"]), (0, 1, 2, ["たった[数時間]で", "消えました"]), (1, 0, 2, ["[1980年]、", "アメリカの湖で、"]), (1, 2, 3, ["[石油を探す穴]を", "掘っていました"]), (2, 0, 1, ["ところが[真下]には、"]), (2, 1, 2, ["塩を掘る[鉱山]が", "あったんです"]),
    (3, 0, 1, ["穴が鉱山の", "[天井を抜き]、"]), (3, 1, 2, ["[湖の水]が、"]), (3, 2, 3, ["[船ごと]", "吸い込まれました"]), (4, 0, 1, ["中の人は[全員]", "逃げて[無事]"]), (4, 1, 3, ["でも、会社側が", "払ったお金は、"]), (4, 3, 4, ["[3200万ドル]"]),
    (5, 0, 1, ["掘る[場所のミス]か、"]), (5, 1, 2, ["[地図の間違い]か"]), (5, 2, 3, ["[原因]は今も", "[不明]です"]), (6, 0, 1, ["[仕事を始める前]に、"]), (6, 1, 2, ["全員が[同じ地図]を", "見ているか、"]), (6, 2, 3, ["[確かめましょう]"])], [])
def title(im, t): k = 1 + .025 * math.sin(t * 7); text(im, (540, 150), "この湖、", 140, k); text(im, (540, 318), "[数時間で消えた]", 132, k)
def draw(im, t):
    t = fidx(t) / T["fps"]; c, e = EV["cut"], EV; q = lambda a, d=.2: pop(t, a, d); w = 1 + .06 * math.sin(t * 22)
    if t < c[1] or t >= e["loop"]:
        title(im, t)
        if e["gone"] < t < c[1]: shout(im, (540, 560), "カラッポ!!", 180, q(e["gone"]) * w, 5)
        else: shout(im, (250, 1290), "ゴゴゴゴ", 120, w, 14, "#2C6FD8")
    elif t < c[2]:
        if t < e["oil"]: tag(im, (540, 215), "1980年 アメリカ", 104, q(c[1] + .05), "#3A6FD8")
        else: shout(im, (540, 215), "ガガガガ!!", 170, q(e["oil"]) * w, 4)
    elif t < c[3]:
        if t < e["under"]: shout(im, (540, 215), "ガガガガ!!", 170, w, 4)
        else: tag(im, (540, 130), "上は湖", 84, 1, "#2C86DC")
        if t > e["salt"]: tag(im, (540, 1060), "下は塩の鉱山!?", 92, q(e["salt"]), "#D8324A")
    elif t < e["ship"] - .12:
        if t < e["hit"]: tag(im, (540, 215), "ミシ…ミシ…", 110, 1, "#4B5488")
        elif t < e["water"] - .1: shout(im, (540, 215), "ズドーン!!", 190, q(e["hit"]) * w, -4)
        else: shout(im, (540, 215), "ドバアァッ!!", 165, q(e["water"] - .1) * w, 4, "#2C86DC")
    elif t < c[4]: shout(im, (540, 200), "船まで!?", 190, q(e["ship"] - .1) * w, 4)
    elif t < c[5]:
        if t < e["but"]: shout(im, (540, 215), "全員無事!!", 185, q(c[4] + .1) * w, 4, "#1FAF55")
        else: shout(im, (540, 150), "全員無事!!", 140, 1, 4, "#1FAF55")
        if e["pay"] < t < e["yen"]: shout(im, (540, 960), "えっ、いくら…?", 110, q(e["pay"]), -4, "#5B6BD8")
        if t > e["yen"]: note(im, "※鉱山の会社への和解金です")
    elif t < c[6]:
        if t < e["mapq"]: tag(im, (540, 215), "場所のミス?", 110, q(c[5] + .05), "#D9861F")
        elif t < e["unk"]: tag(im, (540, 215), "地図の間違い?", 110, q(e["mapq"]), "#D9861F")
        else: shout(im, (540, 215), "原因は不明…", 150, q(e["unk"]) * w, -4, "#5B6BD8")
    elif t < e["chk"]: tag(im, (540, 215), "始める前に…", 104, q(c[6] + .05), "#2F9E5B")
    else: shout(im, (540, 215), "同じ地図、見てる?", 118, q(e["chk"]) * w, 4)
MUSIC = ([(57, 60, 64, 69), (53, 57, 60, 65), (55, 59, 62, 67), (52, 56, 59, 64)], [0, None, 2, 3, None, 2, 1, None], 0)
def roar(t, d, g=.5):
    """水の轟音"""
    n = int(d * R); z = np.convolve(rng.standard_normal(n), np.ones(60) / 60, "same") * 3.2; a = np.arange(n) / R; add(sfx, t, z * (.8 + .2 * np.sin(2 * np.pi * 3.1 * a)) * np.minimum(1, a / .08) * np.minimum(1, (d - a) / .2), g)
def drill(t, d, g=.16):
    n = int(d * R); a = np.arange(n) / R; add(sfx, t, (np.sign(np.sin(2 * np.pi * 62 * a)) * .5 + .5 * rng.standard_normal(n) * .5) * (np.sin(2 * np.pi * 15 * a) > -.3) * np.minimum(1, a / .03) * np.minimum(1, (d - a) / .06), g)
def sound():
    c, e = EV["cut"], EV; s_boom(0, .6); roar(0, e["gone"], .6); s_boom(e["gone"], .9); s_sad(e["gone"] + .25, .13)
    s_pop(c[1] + .05, 420); drill(e["oil"], c[2] - e["oil"]); drill(c[2], e["under"] - c[2]); s_boom(e["oil"], .5); s_whoosh(e["under"], .6, .4); s_thud(e["under"] + .3, .5); drill(e["salt"] - .1, c[3] - e["salt"] + .1, .1); s_boing(e["salt"] + .05, 300, .25); s_pop(e["salt"], 500)
    s_riser(c[3], max(.2, e["hit"] - c[3]), .35); s_boom(e["hit"], 1.1); [s_thud(e["hit"] + .25 + .13 * k, .3) for k in range(3)]; roar(e["water"] - .25, c[4] - e["water"] + .25, .75); s_boom(e["ship"] - .1, .8); s_whoosh(e["ship"] + .3, .5, .7)
    s_tada(c[4] + .1, .2); s_boom(c[4] + .1, .5); s_whoosh(e["but"] - .1, .5, .35); [s_coin(e["pay"] + .22 * k, .09) for k in range(5)]; s_boom(e["yen"] + .1, 1.0); s_coin(e["yen"] + .2, .2)
    s_pop(c[5] + .05, 380); s_pop(e["mapq"], 480); s_ng(e["unk"], .2); s_boing(e["unk"] + .1, 180, .25); s_pop(c[6] + .05, 520); s_pop(e["allp"], 620); s_glint(e["allp"] + .05, .1); s_ok(e["chk"], .2); s_boom(e["chk"], .6); s_tada(e["chk"] + .1, .14); s_whoosh(e["loop"] - .1, .5, .4)
def gate(tt): e = EV; return gates(tt, (e["gone"] - .08, e["gone"] + .5, .1), (e["hit"] - .25, e["hit"] + .1, 0), (e["water"] - .25, EV["cut"][4], .35), (e["yen"] - .2, e["yen"] + .1, 0), (e["unk"] - .1, e["unk"] + .6, .2), (e["chk"] - .15, e["chk"], 0))
