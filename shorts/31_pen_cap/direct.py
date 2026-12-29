"""ペンのキャップの穴：描き文字・吹き出し・字幕・音（日英共通）"""
exec(open(f"{V}/../common/comic_talk.py").read(), globals())
if JA: _c = [(0, 0, 1, ["ペンのキャップの先に"]), (0, 1, 2, ["なぜ、[穴]があるの", "でしょう?"]), (1, 0, 1, ["インクのため?"]), (1, 1, 2, ["実は、[もっと大事な]", "[役目]があります"]), (2, 0, 1, ["それは"]), (2, 1, 2, ["子どもがまちがえて", "[飲みこんだ時]の"]), (2, 2, 3, ["[空気の通り道]です"]),
    (3, 0, 1, ["イギリスでは昔"]), (3, 1, 2, ["キャップを詰まらせる", "[事故]が続きました"]), (4, 0, 1, ["そこで"]), (4, 1, 2, ["[空気が通るキャップ]", "にする"]), (4, 2, 3, ["[国際ルール]が", "作られました"]), (5, 0, 1, ["「気をつけて」と", "言うだけでは"]), (5, 1, 2, ["事故は[ゼロにならない]", "からです"]),
    (6, 0, 1, ["[失敗しても大丈夫]な", "形にする"]), (6, 1, 2, ["それが"]), (6, 2, 3, ["本当に[やさしい設計]です"])]
else: _c = [(0, 0, 1, ["Why is there a [hole]", "in your pen cap?"]), (1, 0, 1, ["For the ink?"]), (1, 1, 2, ["There's a much", "[bigger reason]"]), (2, 0, 1, ["If a child [swallows]", "the cap by mistake,"]), (2, 1, 2, ["[air] can still", "[get through]"]), (3, 0, 1, ["Years ago in Britain,"]), (3, 1, 2, ["[choking accidents]", "kept happening"]),
    (4, 0, 1, ["So an [international]", "[standard] was made"]), (4, 1, 2, ["Let the [air] through"]), (5, 0, 1, ["Because just saying", "[\"be careful\"]"]), (5, 1, 2, ["never brings", "accidents to [zero]"]), (6, 0, 1, ["Make it [safe],"]), (6, 1, 2, ["even when people", "[make mistakes]"]), (6, 2, 3, ["That's truly", "[kind design]"])]
CAP = [(i, _t(i, a) / D[i], _t(i, b) / D[i], 1680, l) for i, a, b, l in _c]
def title(im, t):
    k = 1 + .025 * math.sin(t * 7)
    if JA: text(im, (540, 160), "ペンのキャップの穴", 104, k); text(im, (540, 310), "[何のため!?]", 160, k)
    else: text(im, (540, 160), "WHAT'S THIS HOLE", 104, k); text(im, (540, 310), "[ACTUALLY FOR?!]", 112, k)
def draw(im, t):
    t = fidx(t) / T["fps"]; c = EV["cut"]; e = EV; q = lambda a, d=.2: pop(t, a, d); w = 1 + .06 * math.sin(t * 22)
    if t < c[1] or t > e["drop"]:
        title(im, t)
        if t > e["drop"]: return
        h = at("h", t); shout(im, (h[0] - 265, h[1] - 10), "?", 230, q(.25) * w, 8, "#FFE03A", "#FFFFFF")
        if t > .9: bubble(im, (800, 480), L("のぞくな〜!", "Hey! Rude!"), 62, q(.9), (h[0] + 150, h[1] - 60), True)
    elif t < c[2]:
        if t < e["no"]: k = at("ink", t); bubble(im, (400, 470), L("ボクのため!?", "For ME?!"), 84, q(c[1] + .08), (k[0], k[1] - 20))
        else:
            shout(im, (540, 230), L("もっと大事!", "WAY BIGGER!"), L(165, 170), q(e["no"]) * w, 6); k = at("ink", t); bubble(im, (210, 610), L("ガーン…", "Aw..."), 62, q(e["no"] + .45), (max(150, k[0]), k[1]))
        text(im, (540, 1850), L("※インクのため、というメーカーの説明もあります", "*Makers also say it helps the pen tip"), 40)
    elif t < c[3]:
        if t < e["go"]: text(im, (540, 150), L("もしもの時は…", "JUST IN CASE..."), 104, q(c[2] + .08)); tag(im, (540, 1090), L("キャップの断面", "INSIDE THE CAP"), 56, q(c[2] + .3), "#2F6BFF")
        else:
            shout(im, (540, 215), L("スーッ!", "WHOOSH!"), 220, q(e["go"]) * w, 7, "#2F9BFF"); tag(im, (540, 1290), L("空気の道!", "AIR GETS IN!"), 72, q(e["go"] + .4), "#1FBF5B")
        text(im, (540, 1850), L("※しくみのイメージ図です。飲みこんだらすぐ救急へ", "*Illustration only. If it happens, call for help"), 40)
    elif t < c[4]:
        text(im, (540, 190), L("[穴のない]キャップ", "CAPS WITH [NO HOLE]"), L(108, 90), q(c[3] + .08))
        if t > e["sad"]:
            x, y = at("np", t); k = q(e["sad"]); size = max(8, int(L(170, 100) * k)); ImageDraw.Draw(im).text((x, y - 20), L("事故", "ACCIDENTS"), font=font(size), fill=BLK, anchor="mm")
        text(im, (540, 1850), L("※1970〜80年代の事故の報告より", "*Based on reports from the 1970s-80s"), 40)
    elif t < c[5]:
        x, y = at("p", t)
        if t < e["sta"]: text(im, (540, 170), L("空気が通る形に!", "LET AIR IN!"), 108, q(c[4] + .08))
        else: shout(im, (540, 190), L("国際ルール!!", "NEW STANDARD!"), L(145, 145), q(e["sta"]) * w, 5, "#1FBF5B")
        for k, p in enumerate(e["pt"]):
            if p < t < p + .45: shout(im, (x + (260 if k % 2 else -260), y - 40), L("ポン!", "POP!"), 150, q(p, .12), -10 if k % 2 else 10)
        text(im, (540, 1850), L("※ISO 11540。大きさなど別の方法で防ぐキャップもあります", "*ISO 11540. Some caps are made too big to swallow"), 36)
    elif t < c[6]:
        if t < e["slip"]: bubble(im, (440, 420), L("気をつけてー!", "BE CAREFUL!!"), 92, q(c[5] + .1) * w, (at("mom", t)[0] + 20, at("mom", t)[1] - 30), True)
        else: shout(im, (540, 330), L("ステーン!!", "WHOOPS!!"), L(185, 220), q(e["slip"] + .05) * w, 9)
    else:
        if t < e["safe"]: text(im, (540, 230), L("失敗しても…", "MISTAKES HAPPEN..."), L(120, 88), q(c[6] + .05))
        elif t < e["kind"]: shout(im, (540, 270), L("ぽふっ!", "POOF!"), 240, q(e["safe"]) * w, 7, "#FF5FA2")
        else: shout(im, (540, 270), L("やさしい設計!", "KIND DESIGN!"), L(138, 180), q(e["kind"]) * w, 5, "#1FBF5B")
        if t > e["safe"] + .3: bubble(im, (330, 660), L("セーフ!", "Safe!"), 78, q(e["safe"] + .3), (at("kid", t)[0] - 60, at("kid", t)[1] + 20), True)

# ---------- 音 ----------
MUSIC = ([(60, 64, 67, 72), (57, 60, 64, 69), (53, 57, 60, 65), (55, 59, 62, 67)], [0, 2, 3, None, 1, 3, None, 2], 0)
def s_wind(t, d, g=.4): n = int(d * R); z = np.convolve(rng.standard_normal(n), np.ones(12) / 12, "same") * 1.6; add(sfx, t, z * (.6 + .4 * np.sin(2 * np.pi * 2.2 * np.arange(n) / R)) * np.minimum(1, np.minimum(np.arange(n), n - np.arange(n)) / 5000), g)
def sound():
    c = EV["cut"]; e = EV; s_boom(0, .55); s_boing(.25, 420, .35); s_boing(.9, 300, .3); s_whoosh(1.4, .3, .5)
    s_whoosh(c[1] - .1, .4, .3); s_ok(c[1] + .08); s_boom(e["no"], .9); s_ng(e["no"] + .1, .25); s_sad(e["no"] + .5, .18)
    s_whoosh(c[2] - .1, .4, .3); s_pop(c[2] + .3); s_wind(e["go"], c[3] - e["go"], .42); s_glint(e["go"] + .05, .14); s_ok(e["go"] + .4, .13)
    s_thud(c[3], .5); s_boom(e["sad"], .6); s_sad(e["sad"] + .3, .2); s_whoosh(c[4] - .1, .4, .3)
    for p in e["pt"]:
        if p < c[5] - .1: s_thud(p, .55); s_pop(p + .02, 520, .4); s_whoosh(p + .2, .16, .3)
    s_tada(e["sta"], .13); s_pop(c[5] + .1, 500, .3)
    for k in range(int((e["slip"] - c[5] - .1) / .24)): s_tick(c[5] + .1 + k * .24, .35)
    s_boing(e["slip"], 620, .5); s_whoosh(e["slip"], .5, .5); s_boom(e["slip"] + .55, .8); a = c[6]; n = int(max(.3, e["safe"] - a) * R); z = np.geomspace(1300, 380, n); add(sfx, a, np.sin(2 * np.pi * np.cumsum(z) / R) * .5, .2)
    s_boing(e["safe"], 190, .55); s_thud(e["safe"], .4); s_tada(e["safe"] + .25, .14); s_glint(e["kind"], .14); s_ok(e["kind"] + .1); s_whoosh(e["drop"] - .15, .6, .4)
def gate(tt):
    e = EV; g = np.ones_like(tt)
    for a, b, v in ((0, S[0] + .5, 0), (e["no"] - .2, e["no"], 0), (e["cut"][3], e["cut"][4], .3), (e["slip"] - .05, e["cut"][6], 0), (e["cut"][6], e["safe"], .0)): g = np.where((tt >= a) & (tt < b), v, g)
    k = int(.02 * R); return np.convolve(g, np.ones(k) / k, "same")
