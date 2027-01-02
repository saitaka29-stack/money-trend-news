"""SHEIN：漫画の描き文字・吹き出し・字幕・音（overlay.py から読み込まれる）"""
exec(open(f"{V}/../common/comic_talk.py").read(), globals())
CAP = caps([(0, 0, 1, ["[SHEIN]の服は、"]), (0, 1, 2, ["[なぜ安い]のか?"]), (1, 0, 1, ["[秘密の一つ]は、"]), (1, 1, 2, ["最初に"]), (1, 2, 3, ["[たくさん作らない]", "こと"]), (2, 0, 1, ["[新しい服]は、"]), (2, 1, 2, ["まず"]), (2, 2, 3, ["[100着から200着]", "だけ"]),
    (3, 0, 1, ["[売れたら]、"]), (3, 1, 2, ["すぐに", "[追加で作ります]"]), (4, 0, 1, ["売れなければ、"]), (4, 1, 2, ["[そこで終わり]"]), (5, 0, 1, ["だから、"]), (5, 1, 2, ["[売れ残りの山]が、"]), (5, 2, 3, ["[できにくい]んです"]),
    (6, 0, 1, ["[小さく試して]、"]), (6, 1, 2, ["[当たりだけ]増やす"]), (6, 2, 4, ["これが安さの", "[秘密の一つ]です"])], [])
def title(im, t): k = 1 + .025 * math.sin(t * 7); text(im, (540, 160), "SHEINは", 140, k); text(im, (540, 316), "[なぜ安い!?]", 166, k)
def draw(im, t):
    t = fidx(t) / T["fps"]; c, e = EV["cut"], EV; q = lambda a, d=.2: pop(t, a, d); w = 1 + .06 * math.sin(t * 22)
    if t < c[1] or t >= e["loop"]:
        title(im, t)
        if e["why"] < t < c[1]: bubble(im, (700, 560), "これだけ!?", 92, q(e["why"]) * w, (560, 820), True)
        elif e["out"] < t < e["why"]: shout(im, (800, 900), "ポンッ!", 130, q(e["out"]) * w, 8, "#FF7A00")
    elif t < c[2]:
        if t < e["pile"]: tag(im, (540, 215), "安さの秘密", 104, q(c[1] + .05), "#8B5CF6")
        elif t < e["cross"]: shout(im, (540, 215), "ドサドサッ!", 154, q(e["pile"]) * w, -5, "#8B5CF6")
        else: shout(im, (540, 225), "たくさん作らない!", 105, q(e["cross"]) * w, 4)
    elif t < c[3]:
        if t < e["num"]: tag(im, (540, 215), "新しい服のテスト", 90, q(c[2] + .05), "#E0483C")
        else: shout(im, (540, 225), "たったこれだけ!", 118, q(e["num"]) * w, 4)
        note(im, "※1つのデザインあたり。会社の説明による")
    elif t < c[4]:
        if t < e["more"]: shout(im, (540, 225), "売れた!!", 190, q(c[3] + .05) * w, 5, "#FF5A8A")
        else: shout(im, (540, 205), "すぐ追加!!", 154, q(e["more"]) * w, -4)
    elif t < c[5]:
        if t < e["end4"]: tag(im, (540, 215), "売れなければ…", 96, q(c[4] + .05), "#4B5488")
        else: shout(im, (540, 225), "ヒューーン…", 150, q(e["end4"]) * w, -8, "#C9D4FF", "#2B3266")
    elif t < c[6]:
        if t < e["mt"] - .1: tag(im, (540, 215), "だから…", 104, q(c[5] + .05), "#35A65A")
        elif t < e["clear"] - .1: tag(im, (540, 185), "売れ残りの山", 100, q(e["mt"] - .05), "#4B5488")
        else: shout(im, (540, 225), "スッキリ!!", 154, q(e["clear"] - .05) * w, 5, "#35B58C")
    elif t < e["win"]:
        if t < e["hitp"]: tag(im, (540, 215), "小さく試して…", 98, q(c[6] + .05), "#FF9A00")
        else: shout(im, (540, 215), "当たりだけ増やす!", 105, q(e["hitp"]) * w, 4)
    else: shout(im, (540, 215), "小さく試す!", 154, q(e["win"]) * w, 4, "#FF5A8A"); note(im, "※安さの理由はほかにもあります")

# ---------- 音 ----------
MUSIC = ([(57, 60, 64, 67), (65, 69, 72, 76), (60, 64, 67, 71), (55, 59, 62, 65)], [0, None, 2, 3, 1, None, 3, 2], 2)
def sound():
    c, e = EV["cut"], EV; s_boom(0, .6); s_riser(.05, e["out"] - .1, .3); s_pop(e["out"], 620, .5); s_boing(e["out"] + .38, 380, .25); s_thud(e["why"], .6)
    s_whoosh(c[1] - .05, .4, .3); s_pop(c[1] + .05, 380); [s_thud(e["pile"] + .2 + .06 * k, .4) for k in range(9)]; s_ng(e["cross"], .35); s_boom(e["cross"], .9); s_whoosh(e["cross"] + .5, .5, .4); s_pop(e["cross"] + .8, 520, .4)
    s_tada(c[2] + .05, .1); [s_thud(c[2] + .3 + .12 * k, .35) for k in range(3)]; s_boom(e["num"], .7); s_glint(e["num"] + .05, .12)
    [s_coin(c[3] + .05 + .13 * k, .17) for k in range(4)]; s_boom(e["more"], .7); [s_pop(e["more"] + .08 + .08 * k, 360 + 60 * k, .34) for k in range(8)]
    s_sad(c[4] + .1, .18); s_boing(e["end4"], 300, .2); add(sfx, e["end4"] + .1, np.sin(2 * np.pi * np.cumsum(np.geomspace(1100, 180, int(.55 * R))) / R) * np.hanning(int(.55 * R)), .18); s_thud(e["end4"] + .66, .7)
    s_pop(c[5] + .05, 400); [s_thud(e["mt"] + .08 + .03 * k, .3) for k in range(9)]; s_whoosh(e["clear"] - .15, .7, .5); s_glint(e["clear"], .18); s_ok(e["clear"] + .1)
    s_whoosh(c[6] - .05, .4, .3); [s_pop(c[6] + .08 + .1 * k, 380 + 80 * k, .3) for k in range(3)]; s_boom(e["hitp"], .9); s_tada(e["hitp"] + .03, .14); [s_pop(e["hitp"] + .35 + .07 * k, 400 + 70 * k, .3) for k in range(6)]; s_boom(e["win"], .6); s_coin(e["win"] + .1); s_whoosh(e["loop"] - .05, .5, .35)
def gate(tt): e = EV; return gates(tt, (e["out"] - .1, e["out"] + .1, 0), (e["cross"] - .12, e["cross"] + .1, 0), (EV["cut"][4], EV["cut"][5], .35), (e["mt"], e["clear"] - .1, .25), (e["hitp"] - .15, e["hitp"], 0))
