"""ルノアール：漫画の描き文字・吹き出し・字幕・音（overlay.py から読み込まれる）"""
exec(open(f"{V}/../common/comic_talk.py").read(), globals())
CAP = caps([(0, 0, .6, ["[コーヒーが高め]の"]), (0, .6, 1, ["喫茶店、[ルノアール]"]), (0, 1, 2, ["なぜ[潰れない]の?"]), (1, 0, .52, ["実は、お客さんが", "[買っている]のは、"]), (1, .52, 1, ["[コーヒーだけ]じゃ", "ありません"]),
    (2, 0, 1, ["[広い席]で、"]), (2, 1, 2, ["[ゆっくり]過ごせる"]), (2, 2, 3, ["[場所]を", "買っているんです"]), (3, 0, 1, ["飲み終わるころには、"]), (3, 1, 2, ["[温かいお茶]まで", "出てくる"]),
    (4, 0, 1, ["[早く帰って]、の合図?"]), (4, 1, 2, ["[いいえ]"]), (4, 2, 2.5, ["もっと[ゆっくりどうぞ]、"]), (4, 2.5, 3, ["という気持ちだそうです"]), (5, 0, 1, ["[居心地]で選ばれるから、"]), (5, 1, 2, ["[安さだけ]で", "比べられにくい"]),
    (6, 0, 1, ["[値段]で勝てないなら、"]), (6, 1, 2, ["[売る物]を変えればいい。"])], [])
def title(im, t): k = 1 + .025 * math.sin(t * 7); text(im, (540, 170), "ルノアール", 140, k); text(im, (540, 325), "[なぜ潰れない!?]", 128, k)
def draw(im, t):
    t = fidx(t) / T["fps"]; c, e = EV["cut"], EV; q = lambda a, d=.2: pop(t, a, d); w = 1 + .06 * math.sin(t * 22)
    if t < c[1] or t >= e["loop"]:
        title(im, t)
        if e["tagt"] < t < e["q0"]: shout(im, (250, 1330), "ズシン!", 130, q(e["tagt"]) * w, 9)
    elif t < c[2]:
        if t < e["op"]: text(im, (540, 230), "買っているのは…?", 104, q(c[1] + .05))
        else: shout(im, (540, 230), "パカッ!!", 200, q(e["op"]) * w, 7)
        if t > e["op"] + .5: p = at("b", t); bubble(im, (260, p[1] - 150), "部屋!?", 62, q(e["op"] + .5), p, True)
    elif t < c[3]:
        if t < e["big"]: shout(im, (540, 240), "ぎゅうぎゅう…", 150, q(c[2] + .05) * w, 5, "#7C8BD0")
        else: tag(im, (540, 90), "せまい席", 60, 1, "#6B7890"); shout(im, (740, 1010), "ゆった〜り", 118, q(e["big"] + .12) * w, -5, "#1FBF5B")
    elif t < c[4]:
        if t < e["tea"]: p = at("c", t); bubble(im, (330, p[1] - 90), "空っぽ…", 62, q(c[3] + .1), (p[0], p[1] + 20))
        elif t > e["tea"] + .3: shout(im, (400, 260), "お茶どうぞ!", 140, q(e["tea"] + .3) * w, 6, "#1FBF5B")
    elif t < c[5]:
        if t < e["no"] - .05: shout(im, (540, 250), "帰れの合図!?", 160, q(e["ask"]) * w, 6)
        elif t < e["slow"]: shout(im, (540, 250), "ちがいます!", 180, q(e["no"]) * w, 5, "#3A86FF")
        else: p = at("w", t); bubble(im, (620, 430), "ごゆっくりどうぞ", 78, q(e["slow"] + .05), (p[0], p[1] + 10)) if True else None
    elif t < c[6]:
        if t < e["far"]: shout(im, (540, 250), "安さの戦い!!", 165, q(c[5] + .1) * w, 6)
        elif t > e["far"] + .5: tag(im, (540, 200), "居心地で勝負", 84, q(e["far"] + .5), "#1FBF5B")
    else:
        if t < e["flp"]: text(im, (540, 215), "値段で[勝てない…]", 112, q(c[6] + .1))
        else: shout(im, (540, 220), "売る物を変える!!", 116, q(e["flp"] + .25) * w, 5)

# ---------- 音 ----------
MUSIC = ([(60, 64, 67, 71), (57, 60, 64, 67), (62, 65, 69, 72), (55, 59, 62, 65)], [0, None, 2, 1, 3, None, 2, 1], 0)
def sound():
    c, e = EV["cut"], EV; s_whoosh(0, .5, .3); s_boom(e["drop"], .8); s_glint(e["drop"] + .05, .06); s_whoosh(e["tagt"] - .25, .4, .25); s_boom(e["tagt"], .8); s_boing(e["tagt"] + .05, 240, .2); s_pop(e["q0"], 560); s_whoosh(e["q0"], .3, .3)
    for k in range(5): s_tick(c[1] + .15 + k * .24, .2)
    s_pop(e["op"], 700, .4); s_boom(e["op"], .5); s_whoosh(e["op"], .5, .5); s_tada(e["op"] + .3, .13); s_sad(c[2] + .05, .16); s_thud(e["big"], .5); s_glint(e["big"] + .15, .09); s_boing(e["big"] + .2, 300, .15)
    s_pop(c[3] + .1, 330); s_whoosh(e["tea"] - .1, .4, .45); s_thud(e["tea"] + .35, .3); s_ok(e["tea"] + .35); s_boom(e["ask"], .8); s_ng(e["ask"] + .2, .16); s_ok(e["no"], .2); s_glint(e["slow"], .08); s_tada(e["slow"] + .1, .08)
    t = c[5]
    while t < e["far"]: s_thud(t, .28); s_pop(t + .1, 480 + 200 * math.sin(t * 9), .16); t += .24
    s_whoosh(e["far"], .5, .7); s_glint(e["far"] + .5, .1); s_sad(c[6] + .1, .13); s_whoosh(e["flp"] - .05, .6, .45); s_boom(e["flp"] + .3, .7); s_tada(e["flp"] + .35, .16); s_whoosh(e["loop"] - .05, .6, .35)
def gate(tt): e, c = EV, EV["cut"]; return gates(tt, (0, e["tagt"] + .2, 0), (e["op"] - .3, e["op"], 0), (c[2], e["big"], .4), (c[4], e["no"], .1), (e["flp"] - .25, e["flp"] + .2, 0))
