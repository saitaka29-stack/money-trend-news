"""薬局：漫画の描き文字・吹き出し・字幕・音（overlay.py から読み込まれる）"""
exec(open(f"{V}/../common/comic_talk.py").read(), globals())
_c = [(0, 0, 1, ["[薬局]は、"]), (0, 1, 2, ["なぜ[時間がかかる]のか"]), (1, 0, 1, ["薬を[袋に入れる]だけ、"]), (1, 1, 2, ["[ではありません]"]), (2, 0, 1, ["[量]は正しいか、"]), (2, 1, 2, ["[飲み合わせ]は大丈夫か、"]), (2, 2, 3, ["[一つずつ]確かめます"]),
    (3, 0, 1, ["[おかしい]と思ったら、"]), (3, 1, 2, ["[医者]に確認します"]), (4, 0, 1, ["ある調査では、"]), (4, 1, 2, ["確認したうちの", "[8割以上]で、"]), (4, 2, 3, ["[処方]が変わりました"]),
    (5, 0, 1, ["[待ち時間]は、"]), (5, 1, 2, ["[まちがいを止める]", "時間です"]), (6, 0, 1, ["大事な仕事ほど、"]), (6, 1, 2, ["[別の人の目]が", "必要です。"])]
CAP = [(i, _t(i, a) / D[i], _t(i, b) / D[i], C, l) for i, a, b, l in _c]
def title(im, t): k = 1 + .025 * math.sin(t * 7); text(im, (540, 140), "[薬局]の待ち時間", 112, k); text(im, (540, 290), "[なぜ長い!?]", 150, k)
def draw(im, t):
    t = fidx(t) / T["fps"]; e = EV; c = e["cut"]; q = lambda a, d=.2: pop(t, a, d); w = 1 + .06 * math.sin(t * 22)
    if t < c[1]:
        title(im, t)
        if t > e["hit"] + .15: a = at("pt", t); bubble(im, (210, 590), "まだ…?", 62, q(e["hit"] + .15), (a[0] - 20, a[1] - 10))
        if t > e["hit"] + .9: shout(im, (790, 1390), "グルグル", 110, q(e["hit"] + .9) * w, -6, "#FFE03A")
    elif t < c[2]:
        if t < e["no"]:
            text(im, (540, 200), "入れるだけでしょ?", 108, q(c[1] + .05))
            if t > e["inn"]: a = at("bag", t); shout(im, (a[0], a[1] - 130), "ポン!", 150, q(e["inn"]) * w, 7, "#FFE03A")
        else: shout(im, (540, 300), "ちがう!!", 260, q(e["no"]) * w, 6)
    elif t < c[3]:
        n = (t > e["q2"]) + (t > e["q3"]); s = ("① 量は正しい?", "② 飲み合わせは?", "③ 一つずつ確認")[n]; a = (c[2] + .05, e["q2"], e["q3"])[n]; tag(im, (540, 190), s, 88, q(a), ("#3A6FD8", "#E8502E", "#1FA35B")[n])
        for i, k in enumerate(e["k"]):
            if k < t < k + .6: shout(im, (250, 420), "よし!", 130, q(k) * w, -7, "#1FBF5B")
    elif t < c[4]:
        if t < e["tel"]:
            if t > e["odd"]: shout(im, (540, 290), "あれ!?", 260, q(e["odd"]) * w, 6)
        else:
            tag(im, (190, 80), "薬剤師", 60, q(e["tel"]), "#1FA35B"); tag(im, (170, 1050), "医者", 60, q(e["tel"] + .1), "#3A6FD8"); bubble(im, (760, 150), "この量で合ってます?", 50, q(e["tel"] + .1), (at("ph", t)[0] + 60, at("ph", t)[1] + 40))
            a = at("dr", t)
            if t > e["tel"] + .65: bubble(im, (300, 1210), "直します!", 62, q(e["tel"] + .65), (a[0] - 90, a[1] + 110))
    elif t < c[5]:
        if t < e["eight"]: text(im, (540, 190), "医者に[確認]した", 112); text(im, (540, 330), "処方箋のうち…", 100)
        else: shout(im, (540, 270), "8割以上!!", 200, q(e["eight"]) * w, 5); tag(im, (540, 520), "処方が変わった", 80, q(e["eight"] + .3), "#FF7A00")
        text(im, (540, 1790), "※薬の内容についての確認で83.8%（2023年度、", 38); text(im, (540, 1845), "日本薬剤師会の調査）。確認自体は処方箋の約2%", 38)
    elif t < c[6]:
        if t < e["block"]:
            a = at("bad", t); tag(im, (max(260, a[0]), a[1] - 90), "まちがい", 64, q(c[5] + .05), "#5A4B8C"); text(im, (540, 230), "もし気づかなかったら…", 90)
        else: shout(im, (540, 290), "ストップ!!", 195, q(e["block"]) * w, 6); tag(im, (540, 540), "待ち時間 = 安全の時間", 72, q(e["block"] + .5), "#FF7A00")
    elif t < e["brk"]:
        if t < e["two"]: text(im, (540, 230), "1人だと見落とすかも", 98, q(c[6] + .05))
        else: shout(im, (540, 250), "ダブルチェック!!", 120, q(e["two"]) * w, 4)
    else: title(im, t)

# ---------- 音 ----------
MUSIC = ([(57, 60, 64, 69), (62, 65, 69, 74), (55, 59, 62, 67), (60, 64, 67, 72)], [0, 2, None, 1, 3, None, 2, 1], 0)
def s_clock(t, k, g=.16): add(sfx, t, tone(1900 if k % 2 else 1500, .06, .012, ((1, 1), (2.3, .5))) + .4 * noise(.06, .006), g)
def s_alarm(t, d=.45, g=.1): n = int(d * R); x = np.arange(n) / R; add(sfx, t, np.sin(2 * np.pi * 2100 * x) * (np.sin(2 * np.pi * 16 * x) > 0) * np.minimum(1, (n - np.arange(n)) / 2000), g)
def sound():
    e, c = EV, EV["cut"]
    for k in range(int(c[1] / .14)): s_clock(.03 + k * .14, k)
    s_boom(e["hit"], .65); s_alarm(e["hit"], .4); s_sad(e["hit"] + .9, .12); s_whoosh(c[1] - .05, .4, .3)
    s_whoosh(e["inn"] - .5, .35, .5); s_pop(e["inn"], 480, .4); s_ok(e["inn"] + .05, .08); s_boom(e["no"], .6); s_ng(e["no"] + .05, .2); s_whoosh(c[2] - .05, .4, .3)
    for i, k in enumerate(e["k"]): s_pop(k - .4, 400 + 90 * i, .2); s_ok(k, .15)
    for k in range(5): add(sfx, e["q2"] + .05 + k * .09, noise(.07, .015), .16)
    s_boing(e["odd"], 300, .28); s_boom(e["odd"], .45); s_ring(e["tel"] - .3, .5, .09); s_whoosh(e["tel"], .4, .3); s_pop(e["tel"] + .1, 420, .25); s_pop(e["tel"] + .65, 520, .25)
    for k in range(10): s_pop(c[4] + .05 + k * .05, 380 + 30 * k, .12)
    s_riser(e["eight"] - .5, .48, .3); s_boom(e["eight"], .75); [s_pop(e["eight"] + .05 * k + .1, 500 + 60 * k, .2) for k in range(8)]; s_tada(e["eight"] + .5, .14)
    s_sad(c[5] + .02, .14); [s_thud(c[5] + .1 + k * .28, .3) for k in range(3)]; s_boom(e["block"], .95); s_alarm(e["block"] + .08, .35, .09); s_boing(e["block"] + .05, 480, .22); s_tada(e["block"] + .5, .13)
    s_whoosh(c[6] - .05, .4, .3); s_pop(c[6] + .05, 380, .22); s_whoosh(e["two"] - .15, .5, .35); s_boom(e["two"], .6); s_ok(e["two"] + .3, .17); s_ok(e["two"] + .5, .19); s_glint(e["two"] + .6, .06); s_whoosh(e["brk"] - .05, .6, .32)
def gate(tt):
    e, c = EV, EV["cut"]; g = np.ones_like(tt)
    for a, b, v in ((0, e["hit"] + .3, .1), (e["no"] - .15, e["no"] + .2, 0), (e["odd"], e["tel"], .3), (e["eight"] - .3, e["eight"], 0), (c[5], e["block"], .2)): g = np.where((tt >= a) & (tt < b), v, g)
    k = int(.02 * R); return np.convolve(g, np.ones(k) / k, "same")
