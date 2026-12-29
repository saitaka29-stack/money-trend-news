"""車を溶かしたビル：描き文字・吹き出し・光線・字幕・音（日英共通）"""
exec(open(f"{V}/../common/comic_talk.py").read(), globals())
if JA: _c = [(0, 0, 1, ["ロンドンで"]), (0, 1, 2, ["止めていた[高級車]が"]), (0, 2, 3, ["[溶けました]"]), (1, 0, 1, ["犯人は"]), (1, 1, 2, ["向かいに建つ"]), (1, 2, 3, ["[37階のビル]です"]),
    (2, 0, 1, ["[カーブしたガラスの壁]が"]), (2, 1, 2, ["太陽の光を"]), (2, 2, 3, ["[一か所に集めて]", "いたのです"]), (3, 0, 2, ["道ばたで測った温度は"]), (3, 2, 3, ["なんと、[91度]"]),
    (4, 0, 1, ["実は"]), (4, 1, 2, ["光をふせぐ[ひさし]が"]), (4, 2, 3, ["設計の途中で", "[外されていました]"]), (5, 0, 1, ["建築家は"]), (5, 1, 2, ["[こうなると知っていた]"]), (5, 2, 4, ["でも、[ここまで熱い]とは"]), (5, 4, 5, ["思わなかったそうです"]),
    (6, 0, .45, ["気づいた問題は"]), (6, .45, 1, ["[小さいうちに直す]"]), (6, 1, 2, ["それが"]), (6, 2, 3, ["[一番安い直し方]です"])]
else: _c = [(0, 0, 1, ["In London,"]), (0, 1, 2, ["a parked car", "[started to melt]"]), (1, 0, 1, ["The culprit?"]), (1, 1, 1.5, ["The [37-story]", "[building]"]), (1, 1.5, 2, ["across the street"]),
    (2, 0, 1, ["Its [curved glass wall]"]), (2, 1, 2, ["was focusing sunlight", "onto [one spot]"]), (3, 0, 1, ["Down on the street,"]), (3, 1, 2, ["it hit", "[196°F]"]), (4, 0, 1, ["The original design", "had [sunshades]"]), (4, 1, 2, ["But they were", "[removed]"]),
    (5, 0, .4, ["The architect said"]), (5, .4, 1, ["he [knew it]", "[would happen]"]), (5, 1, 2, ["Just not", "[how hot] it would get"]), (6, 0, 1, ["Found a problem?"]), (6, 1, 2, ["[Fix it while it's small]"]), (6, 2, 3, ["That's when it's", "[cheapest]"])]
CAP = [(i, _t(i, a) / D[i], _t(i, b) / D[i], 1740 if i in (1, 2, 6) or i == 5 and S[5] + _t(5, a) > EV["but"] - .2 else C, l) for i, a, b, l in _c]

def beam(im, polys, a=.5, col=(255, 246, 140)):
    """光の帯（半透明）"""
    l = Image.new("L", im.size, 0); d = ImageDraw.Draw(l)
    for p in polys: d.polygon([tuple(map(int, q)) for q in p], fill=int(255 * a))
    im.paste(Image.new("RGB", im.size, col), (0, 0), l)
def ray(p, q, w0, w1, k=1):
    x, y = p[0] + (q[0] - p[0]) * k, p[1] + (q[1] - p[1]) * k; w1 = w0 + (w1 - w0) * k; a = math.atan2(y - p[1], x - p[0]) + math.pi / 2; c, s = math.cos(a), math.sin(a)
    return [(p[0] + c * w0, p[1] + s * w0), (p[0] - c * w0, p[1] - s * w0), (x - c * w1, y - s * w1), (x + c * w1, y + s * w1)]
def title(im, t):
    k = 1 + .025 * math.sin(t * 7)
    if JA: text(im, (540, 165), "止めていた高級車が", 100, k); text(im, (540, 325), "[溶けた!?]", 190, k)
    else: text(im, (540, 165), "WHY DID THIS CAR", 104, k); text(im, (540, 325), "[MELT?!]", 200, k)
def draw(im, t):
    t = fidx(t) / T["fps"]; c = EV["cut"]; e = EV; q = lambda a, d=.2: pop(t, a, d); w = 1 + .06 * math.sin(t * 22)
    if t < c[1] or t > e["drop"]:
        x, y = at("top", t); f = 1 + .08 * math.sin(t * 31); beam(im, [[(x - 90 * f, 0), (x + 90 * f, 0), (x + 330 * f, y + 330), (x - 330 * f, y + 330)]], .28); beam(im, [[(x - 40 * f, 0), (x + 40 * f, 0), (x + 190 * f, y + 300), (x - 190 * f, y + 300)]], .38, (255, 255, 220))
        title(im, t); text(im, (540, 1850), L("※実際に変形したのは車体の一部です", "*In reality, parts of the car warped"), 40)
        if t > e["drop"]: return
        shout(im, (L(220, 240), 660), L("ジュワァ…", "SIZZLE..."), L(98, 130), q(.15) * w, 14, "#FF7A00"); shout(im, (830, 560), L("ドロォ…", "DRIP..."), L(112, 135), q(.7), -10, "#E8303F")
        if t > 1.35: bubble(im, (540, 1470), L("あつっ!!", "HOT! HOT!!"), 84, q(1.35) * w, (540, 1270), True)
    elif t < c[2]:
        x, y = at("f", t)
        if t < e["rev"]:
            d = ImageDraw.Draw(im); 
            for s in (-1, 1): d.polygon([(x + s * 28, y - 6), (x + s * 105, y - 44), (x + s * 98, y + 10), (x + s * 40, y + 22)], fill="#FF3B3B" if math.sin(t * 20) > -.7 else WH)
            shout(im, (540, 230), L("犯人は…", "THE CULPRIT..."), L(170, 130), q(c[1] + .08), -4, "#FFFFFF", "#4B3A88"); shout(im, (880, 480), "?", 230, q(c[1] + .4) * w, 12, "#FFE03A")
        else:
            shout(im, (540, 215), L("ビル!!", "A BUILDING!!"), L(300, 170), q(e["rev"]) * w, 6); bubble(im, (815, 470), L("え、オレ!?", "Wait... ME?!"), 62, q(e["rev"] + .4), (x + 90, y - 30), True)
    elif t < c[3]:
        a1 = ease_(t, c[2] + .55, max(.5, e["hit"] - c[2] - .5)); a2 = ease_(t, e["hit"], .4); s = at("sun", t); b = [at(f"b{i}", t) for i in range(5)]; car = at("car", t); fl = 1 + .1 * math.sin(t * 34)
        if a1 > .02: beam(im, [ray((s[0] + 40, s[1] + 30), p, 12, 30, a1) for p in b], .38)
        if a2 > .02: beam(im, [ray(p, (car[0], car[1] - 20), 38, 16 * fl, a2) for p in b], .55, (255, 214, 60)); beam(im, [ray(p, (car[0], car[1] - 20), 15, 7, a2) for p in b], .8, (255, 255, 235))
        if t < e["hit"]: tag(im, (at("b1", t)[0], at("b1", t)[1] - 145), L("内側にカーブ", "CURVED GLASS"), 58, q(c[2] + .35), "#2F6BFF")
        else:
            shout(im, (L(720, 700), 1430), L("ジュッ!!", "ZAP!!"), 170, q(e["hit"] + .3) * w, 10, "#FF3B3B"); text(im, (L(700, 710), 150), L("巨大な[鏡]みたい!", "A [GIANT MIRROR]"), L(80, 70), q(e["foc"]))
    elif t < c[4]:
        x, y = at("top", t); h = t > e["hot"]
        if h: shout(im, (540, 300), L("91℃!!", "196°F!!"), L(290, 260), q(e["hot"]) * w, 6)
        else: v = ease_(t, c[3] + .3, max(.5, e["hot"] - c[3] + .35)); text(im, (540, 260), L(f"{int(25 + 66 * v)}℃", f"{int(77 + 119 * v)}°F"), 190)
        g = at("egg", t); 
        if t > c[3] + .7: shout(im, (g[0] - 10, g[1] - 165), L("ジュー!", "SIZZLE!"), 105, q(c[3] + .7) * w, 8, "#FF7A00")
        text(im, (540, 1850), L("※当時の報道による計測値・目玉焼きはイメージ", "*As measured by reporters in 2013 (91.3°C)"), 40)
    elif t < c[5]:
        v = at("v", t)
        text(im, (540, 150), L("最初の[設計図]", "THE [ORIGINAL PLAN]"), L(112, 92), q(c[4] + .05))
        if t < e["rem"]: tag(im, (540, v[1] - 175), L("ひさし つき!", "WITH SUNSHADES!"), 66, q(c[4] + .35), "#FF7A00")
        else:
            shout(im, (540, 420), L("スポッ!!", "YOINK!!"), 210, q(e["rem"] + .2) * w, 8)
            if t > e["rem"] + .85: bubble(im, (770, 640), L("まぶしいのに!", "My shade!"), 58, q(e["rem"] + .85), (at("f", t)[0] + 100, at("f", t)[1] - 40), True)
        text(im, (540, 1850), L("※建築家の説明による", "*According to the architect"), 40)
    elif t < c[6]:
        k = _t(5, 1 if JA else .45) + S[5]
        if t < e["but"]:
            text(im, (540, 170), L("ビルの[建築家]", "THE [ARCHITECT]"), L(120, 110), q(c[5] + .08)); bubble(im, (540, 420), L("知ってた。", "I knew it."), 100, q(k), (560, 640))
        else:
            bubble(im, (300, 130), L("ここまで熱いとは…", "Not THIS hot..."), 56, q(e["but"] + .15), (480, 290)); shout(im, (560, 1050), L("ドロドロ!!", "MELTING!!"), 150, q(e["but"] + .35) * w, 8)
    else:
        if t < e["fix"]: text(im, (690, 190), L("気づいた[問題]", "FOUND A [PROBLEM?]"), L(92, 66), q(c[6] + .08))
        elif t < e["cheap"]: shout(im, (690 if JA else 640, 200), L("カポッ!", "FIXED!"), 200, q(e["fix"]) * w, 7, "#1FBF5B"); 
        else: shout(im, (700, 170), L("一番安い!!", "CHEAPEST!!"), L(128, 160), q(e["cheap"]) * w, 5, "#FF7A00")
        if t > e["fix"] + .35: bubble(im, (330, 1010), L("すずしい〜!", "So cool!"), 60, q(e["fix"] + .35), (at("car", t)[0] + 20, at("car", t)[1] - 10))

# ---------- 音 ----------
MUSIC = ([(57, 60, 64, 69), (53, 57, 60, 65), (60, 64, 67, 72), (55, 59, 62, 67)], [0, None, 2, 3, None, 1, 3, 2], 0)
def s_sizzle(t, d, g=.16): n = int(d * R); z = np.diff(rng.standard_normal(n + 1)); add(sfx, t, z * (rng.random(n // 400 + 1).repeat(400)[:n] * .7 + .3) * np.minimum(1, np.minimum(np.arange(n), n - np.arange(n)) / 2500), g)
def sound():
    c = EV["cut"]; e = EV; s_boom(0, .6); s_sizzle(.05, c[1] - .1, .13); s_boing(.7, 200, .3); s_boing(1.35, 330, .3)
    s_thud(c[1], .7); s_riser(c[1] + .3, max(.4, e["rev"] - c[1] - .35), .3); s_boom(e["rev"], 1.0); s_boing(e["rev"] + .4, 380, .3)
    s_whoosh(c[2] - .1, .4, .3); s_pop(c[2] + .35); s_glint(c[2] + .55, .1); s_riser(e["hit"] - .5, .5, .25); s_boom(e["hit"] + .05, .8); s_sizzle(e["hit"] + .2, c[3] - e["hit"] - .2, .16); s_ok(e["foc"], .1)
    s_whoosh(c[3] - .1, .4, .3); s_sizzle(c[3] + .5, c[4] - c[3] - .6, .09)
    n = 14; a = c[3] + .3; b = e["hot"]; [s_pop(a + (b - a) * k / n, 300 + 45 * k, .13) for k in range(n)]; s_boom(b, 1.0); s_ring(b + .1, .7, .06)
    s_whoosh(c[4] - .1, .4, .3); s_ok(c[4] + .35, .13); s_whoosh(e["rem"] - .5, .3, .4); s_boing(e["rem"] + .2, 520, .4); s_sad(e["rem"] + .75, .18)
    s_pop(c[5] + .05); s_ok(_t(5, 1 if JA else .45) + S[5], .12); s_boom(e["but"], .9); s_ng(e["but"] + .35, .2); s_sizzle(e["but"] + .1, c[6] - e["but"] - .2, .13)
    s_whoosh(c[6] - .1, .4, .3); s_whoosh(e["fix"] - .25, .5, .3); s_thud(e["fix"], .7); s_tada(e["fix"] + .1, .15); s_coin(e["cheap"], .24); s_coin(e["cheap"] + .16, .2); s_whoosh(e["drop"] - .15, .6, .4)
def gate(tt):
    e = EV; g = np.ones_like(tt)
    for a, b, v in ((0, S[0] + .6, 0), (e["cut"][1], e["rev"], .1), (e["hot"] - .15, e["hot"] + .35, 0), (e["but"] - .3, e["but"], 0), (e["fix"] - .3, e["fix"], 0)): g = np.where((tt >= a) & (tt < b), v, g)
    k = int(.02 * R); return np.convolve(g, np.ones(k) / k, "same")
