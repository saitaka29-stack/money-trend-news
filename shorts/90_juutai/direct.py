"""渋滞：漫画の描き文字・字幕・音（overlay.py から読み込まれる）"""
exec(open(f"{V}/../common/comic_talk.py").read(), globals())
CAP = caps([(0, 0, 1, ["[高速道路]は、"]), (0, 1, 2, ["なぜ[渋滞]する?"]), (1, 0, 1, ["[事故も工事も]", "ないのに、"]), (1, 1, 2, ["[止まる]ことが", "あります"]), (2, 0, 1, ["犯人は、"]), (2, 1, 2, ["気づかないほど", "[ゆるい上り坂]"]),
    (3, 0, 1, ["1台が[少し遅く]", "なると、"]), (3, 1, 2, ["後ろの車は[次々と]", "[ブレーキ]を踏みます"]), (4, 0, 1, ["それが[波のように]", "伝わり、"]), (4, 1, 2, ["ついに[止まる車]が", "出るのです"]), (5, 0, 1, ["防ぐコツは", "[車間距離]"]), (5, 1, 2, ["[すき間]が、"]), (5, 2, 3, ["[遅れを吸収]します"]),
    (6, 0, 1, ["[仕事の予定]も同じ"]), (6, 1, 2, ["[余白]がある人ほど、"]), (6, 2, 3, ["[止まりません]"])], [])
def title(im, t): k = 1 + .025 * math.sin(t * 7); text(im, (540, 160), "高速道路は", 130, k); text(im, (540, 316), "[なぜ渋滞する!?]", 138, k)
def draw(im, t):
    t = fidx(t) / T["fps"]; c, e = EV["cut"], EV; q = lambda a, d=.2: pop(t, a, d); w = 1 + .06 * math.sin(t * 22)
    if t < c[1] or t >= e["loop"]: title(im, t)
    elif t < c[2]:
        if t < e["stop"]: tag(im, (270, 250), "事故", 84, q(c[1] + .05), "#5B6075"); tag(im, (820, 250), "工事", 84, q(c[1] + .15), "#FF7A1A")
        else: shout(im, (540, 905), "なぜか止まる!!", 128, q(e["stop"]) * w, 4)
    elif t < c[3]:
        if t < e["hill"]: shout(im, (540, 230), "犯人は…", 165, q(c[2] + .05) * w, -4, "#8338EC")
        else: shout(im, (540, 230), "ゆる〜い上り坂!", 130, q(e["hill"]) * w, 4)
    elif t < c[4]:
        if t < e["brk"]: shout(im, (540, 230), "ちょっと遅く…", 140, q(e["slow"]) * w, -4, "#2F6BFF")
        else:
            shout(im, (540, 865), "次々ブレーキ!!", 124, q(e["brk"]) * w, 4)
            for i in range(3):
                p, a = at(f"k{i}", t), e["brk"] + .25 + .5 * (2 - i)
                if p: shout(im, (p[0], p[1] - 40), "キッ!", 92, q(a) * w, -8 + 8 * i, "#FFB400")
    elif t < c[5]:
        if t < e["halt"]: shout(im, (540, 220), "ブレーキの波!!", 140, q(e["wave"]) * w, 4)
        else: shout(im, (540, 965), "止まった!!", 160, q(e["halt"]) * w, -4, "#2F6BFF")
        note(im, "※22台が円を走る実験でも、自然に渋滞が起きた")
    elif t < c[6]:
        if t < e["tip"]: tag(im, (540, 240), "どうすれば防げる?", 88, q(c[5] + .02), "#5B6075")
        elif t < e["absb"]: shout(im, (540, 240), "車間距離!!", 170, q(e["tip"]) * w, 4, "#12A865")
        elif t < e["rest"]: shout(im, (540, 240), "ふわっ!", 180, q(e["absb"]) * w, -5, "#FFB400")
        else: shout(im, (540, 240), "後ろはスイスイ!", 132, q(e["rest"]) * w, 4, "#12A865")
        p = at("g", t)
        if p and t > e["tip"]: tag(im, (p[0], p[1] - 95), "すき間", 66, q(e["tip"] + .1), "#12A865")
    else:
        for n, s in [("h0", "今日の予定"), ("h1", "今日の予定")] + list(zip(("a0", "a1", "a2", "a3", "a4", "a5", "b0", "b1", "b2"), ("会議", "資料", "電話", "会議", "商談", "返信", "会議", "資料", "商談"))):
            p = at(n, t); cut_ = 960 + 55 * (1 - 2 * (p[0] if p else 0) / 1080)
            if p and (n[0] == "b" or n == "h1" or t < e["free"] - .1 or p[1] < cut_ - 50): text(im, p, s, 50, 1, WH, 7)
        if t < e["free"]: shout(im, (540, 215), "予定ぎっしり!", 145, q(c[6] + .05) * w, -4, "#6B5BD6")
        else:
            tag(im, (190, 90), "ぎっしり", 62, 1, "#6B5BD6")
            if t < e["go"]: shout(im, (540, 905), "余白がある!", 140, q(e["free"]) * w, 4, "#12A865")
            else: shout(im, (540, 905), "止まらない!!", 145, q(e["go"]) * w, 4)

# ---------- 音 ----------
MUSIC = ([(57, 60, 64, 69), (55, 59, 62, 67), (53, 57, 60, 65), (55, 59, 62, 67)], [0, 2, 1, 3, None, 2, 1, 3], 2)
def s_horn(t, f=440, d=.28, g=.12): add(sfx, t, sum(tone(h, d, .5, ((1, 1), (2, .6), (3, .4))) for h in (f, f * 1.26)), g)
def s_skid(t, g=.13):
    n = int(.3 * R); k = np.arange(n) / R; add(sfx, t, np.sin(2 * np.pi * np.cumsum(1900 - 900 * k + 60 * np.sin(2 * np.pi * 70 * k)) / R) * np.sin(np.pi * np.arange(n) / n), g)
def sound():
    c, e = EV["cut"], EV; s_boom(0, .6); s_horn(.12); s_horn(.45, 370, .2); s_horn(.95, 494, .35); s_horn(1.6, 415, .25)
    s_whoosh(c[1], .4, .3); [s_ng(e["no"] + .32 * k, .3) for k in (0, 1)]; [s_thud(e["no"] + .05 + .32 * k, .4) for k in (0, 1)]; s_skid(e["stop"] - .05); s_boom(e["stop"] + .15, .7)
    s_pop(c[2] + .05, 300); s_sad(c[2] + .1, .14); s_boom(e["hill"], .8); s_boing(e["hill"] + .05, 300, .28)
    s_jet(c[3], 1.2, .25); s_boing(e["slow"], 200, .25); [(s_skid(e["brk"] + .25 + .5 * k), s_thud(e["brk"] + .33 + .5 * k, .5)) for k in range(3)]
    s_riser(e["wave"] - .1, 1.2, .35); [s_tick(e["wave"] + .1 * k, .12) for k in range(13)]; s_boom(e["halt"], .9); s_horn(e["halt"] + .35, 392, .3)
    s_ok(e["tip"]); s_boing(e["tip"] + .05, 420, .25); s_boing(e["absb"] + .1, 180, .35); s_tada(e["rest"], .12); s_jet(e["rest"], 1.0, .25)
    s_ng(c[6] + .05); [s_thud(c[6] + .15 + .13 * k, .28) for k in range(6)]; s_whoosh(e["free"] - .1, .4, .3); s_ok(e["free"] + .1); s_tada(e["go"], .16); s_boom(e["go"], .6); s_whoosh(e["loop"] - .05, .5, .35)
def gate(tt): e = EV; return gates(tt, (e["stop"] - .15, e["stop"] + .1, 0), (e["hill"] - .2, e["hill"], 0), (e["halt"] - .15, e["halt"] + .3, 0), (e["go"] - .18, e["go"], 0))
