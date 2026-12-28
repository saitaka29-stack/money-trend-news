"""飛行機の座席：漫画の描き文字・吹き出し・字幕・音。言葉だけ日英で切り替える（overlay.py から読み込まれる）"""
JA = any("ぁ" <= c <= "ん" for c in json.load(open(f"{W}/lines.json"))[0])
P = json.load(open(f"{W}/phrases.json")); SFXF = f"{W}/../{'Reggae' if JA else 'Bangers'}.ttf"; C = 1650; BLK = "#1A1420"
# ---------- 字幕：句の時刻に合わせる ----------
if JA: _c = [(0, 0, 1, ["飛行機は、"]), (0, 1, 1.5, ["[席の数より多く]"]), (0, 1.5, 2, ["[予約]を取る", "ことがあります"]), (1, 0, 1, ["たとえば"]), (1, 1, 2, ["[100席]に、"]), (1, 2, 3, ["[103人]"]), (1, 3, 4, ["間違いでは", "ありません"]),
    (2, 0, 1, ["予約しても"]), (2, 1, 2, ["[当日来ない人]が", "いるからです"]), (3, 0, 1, ["飛び立った[空席]は"]), (3, 1, 3, ["もう二度と、", "[売ることはできません]"]),
    (4, 0, 1, ["だから"]), (4, 1, 2, ["[来ない人数]を", "予測して"]), (4, 2, 3, ["[少し多め]に", "受け付ける"]), (5, 0, 1, ["予測が外れたら"]), (5, 1, 2, ["[協力金]を用意して"]), (5, 2, 3, ["[便を変えてくれる人]を", "探します"]),
    (6, 0, 1, ["空席を減らすカギは"]), (6, 1, 2, ["[予測]です。"])]
else: _c = [(0, 0, .52, ["Airlines sometimes"]), (0, .52, 1, ["sell [more tickets]", "than seats"]), (1, 0, 1, ["Say,"]), (1, 1, 1.5, ["[103 tickets]"]), (1, 1.5, 2, ["for [100 seats]"]), (1, 2, 3, ["[On purpose.]"]),
    (2, 0, .55, ["Because some people"]), (2, .55, 1, ["[never show up]"]), (3, 0, .52, ["And once a plane", "takes off,"]), (3, .52, 1, ["an [empty seat]", "is worth [nothing]"]),
    (4, 0, .52, ["So airlines [predict]", "the no-shows"]), (4, .52, 1, ["and sell", "[a few extra]"]), (5, 0, 1, ["[Guess wrong?]"]), (5, 1, 1.5, ["They offer [rewards]"]), (5, 1.5, 2, ["to people who", "[switch flights]"]),
    (6, 0, 1, ["That's how", "[planes stay full]"]), (6, 1, 2, ["By [predicting]", "who won't show up."])]
def _t(i, q):
    j = int(q); p = P[i]
    return p[-1][1] + .12 if j >= len(p) else p[j][0] + (p[j][1] - p[j][0]) * (q - j)
CAP = [(i, _t(i, a) / D[i], _t(i, b) / D[i], 1700 if i == 1 or S[i] + _t(i, a) > EV["g4"] - .2 and i == 4 else C, l) for i, a, b, l in _c]

# ---------- 漫画の部品 ----------
_g = {}
def sf(n): return _g.setdefault(n, ImageFont.truetype(SFXF, n))
_tag = tag
def tag(im, xy, s, size, k, *a):
    if k > .15: _tag(im, xy, s, size, k, *a)
def shout(im, xy, s, size, k=1, rot=0, col="#FF3B3B", edge="#FFFFFF"):
    """描き文字：白フチ＋黒フチ、斜め"""
    if k <= .02: return
    f = sf(max(8, int(size * k))); st = max(2, int(size * k * .07)); w = int(f.getlength(s)) + st * 8 + 20; h = int(size * k * 1.5) + st * 8
    l = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(l); c = (w // 2, h // 2)
    d.text((c[0] + st, c[1] + st * 1.5), s, font=f, fill=BLK, stroke_width=st * 2, stroke_fill=BLK, anchor="mm"); d.text(c, s, font=f, fill=BLK, stroke_width=st * 2, stroke_fill=BLK, anchor="mm")
    d.text(c, s, font=f, fill=col, stroke_width=st, stroke_fill=edge, anchor="mm"); l = l.rotate(rot, Image.BICUBIC, True)
    x = max(8 - st, min(X - l.width + st - 8, int(xy[0] - l.width / 2))) if l.width < X else (X - l.width) // 2; im.paste(l, (x, int(xy[1] - l.height / 2)), l)
def bubble(im, xy, s, size, k=1, tail=None, spiky=False):
    """吹き出し"""
    if k <= .05: return
    size = max(8, int(size * k)); f = font(size); a = f.getlength(s) / 2 + size * .8; b = size * 1.0; x, y = xy; x = max(a * 1.2 + 6, min(X - a * 1.2 - 6, x)); d = ImageDraw.Draw(im); pts = []
    n = 44 if spiky else 72
    for i in range(n): q = 2 * math.pi * i / n; r = (1.2 if i % 2 else .98) if spiky else 1.05; pts.append((x + math.cos(q) * a * r, y + math.sin(q) * b * r * (1.1 if spiky else 1.05)))
    if tail:
        q = math.atan2(tail[1] - y, tail[0] - x); nx, ny = -math.sin(q), math.cos(q); t3 = [(x + nx * size * .4, y + ny * size * .4), (x - nx * size * .4, y - ny * size * .4), tail]
        d.polygon(t3, fill=WH, outline=BLK, width=7)
    d.polygon(pts, fill=WH, outline=BLK, width=7)
    if tail: d.polygon([t3[0], t3[1], (x + (tail[0] - x) * .7, y + (tail[1] - y) * .7)], fill=WH)
    d.text((x, y), s, font=f, fill=BLK, anchor="mm")
def title(im, t):
    k = 1 + .025 * math.sin(t * 7)
    if JA: text(im, (540, 175), "飛行機はなぜ", 104, k); text(im, (540, 325), "[席より多く予約!?]", 122, k)
    else: text(im, (540, 175), "WHY AIRLINES SELL", 96, k); text(im, (540, 320), "[TOO MANY TICKETS]", 100, k)
def at(n, t): return ANC[fidx(t)].get(n)
L = (lambda a, b: a) if JA else (lambda a, b: b)
def draw(im, t):
    t = fidx(t) / T["fps"]     # 3Dのコマと同じ時刻で描く（場面の切り替わりをそろえる）
    c = EV["cut"]; q = lambda a, d=.2: pop(t, a, d); w = 1 + .06 * math.sin(t * 22)
    if t < c[1]:
        if t > .2: shout(im, (L(890, 850), L(500, 560)), L("ドスン!!", "WHAM!!"), L(112, 150), q(.2) * w, 12)
        if t > 1.0 and at("p5", t): bubble(im, (800, 720 if JA else 720), L("席がない!", "No seat?!"), 58, q(1.0), (at("p5", t)[0] + 20, at("p5", t)[1] + 20), True)
        title(im, t)
    elif t < c[2]:
        n = int(100 * max(0, min(1, (t - EV["fill"]) / .75))); text(im, (400, 170), f"{n}" + L("席", " seats"), 130, 1 + .1 * (1 - q(EV["fill"] + .75)) if t > EV["fill"] + .75 else 1)
        if t > EV["ext"]:
            x, y = at("ex", t); text(im, (400, 305), L("予約[103人]", "[103] tickets"), 104, q(EV["ext"])); shout(im, (915, 385), "+3", 170, q(EV["ext"] + .3) * w, 8)
            bubble(im, (760, 1175), L("乗れる…?", "Uh... us?"), 50, q(EV["ext"] + .75), (at("exb", t)[0] - 10, at("exb", t)[1] - 40))
        text(im, (540, 1838), L("※説明用の例です", "*Example numbers"), 40)
    elif t < c[3]:
        z, k = at("z", t), at("clk", t)
        for i in range(3): u = (t * .7 + i / 3) % 1; shout(im, (z[0] - 40 - 110 * u, z[1] + 40 - 260 * u), L("Z", "Z"), 60 + 70 * u, 1, 14, "#FFFFFF", "#6C4FC0")
        shout(im, (k[0] - 20, k[1] - 70), L("ジリリリ!", "RING RING!"), 88, q(c[2] + .1) * w, -8)
        if t > EV["b2"] + .15 and at("em", t): shout(im, (540, max(1075, at("em", t)[1] - 5)), L("ぽつーん…", "SO ALONE..."), 84, q(EV["b2"] + .15), -4, "#C9D4FF", "#2B3266")
    elif t < c[4]:
        if t < EV["b3"] or not at("em", t): shout(im, (330, 330), L("ゴォォォ!", "WHOOOSH!"), 180, q(c[3] + .1) * w, 12, "#2F6BFF")
        else: shout(im, (560, 1130), L("売上 0円", "WORTH $0"), 190, 1 + .9 * (1 - ease_(t, EV["b3"] + .25, .16)) if t > EV["b3"] + .25 else 0, 9)
    elif t < EV["g4"]:
        if t > EV["glint"] - .1:
            g = at("gl", t); r = 150 * math.sin(math.pi * min(1, max(0, (t - EV["glint"] + .1) / .5))); d = ImageDraw.Draw(im)
            if r > 4: d.polygon([(g[0] + math.cos(math.pi * i / 4) * (r if i % 2 == 0 else r * .16), g[1] + math.sin(math.pi * i / 4) * (r if i % 2 == 0 else r * .16)) for i in range(8)], fill=WH, outline=BLK, width=6)
            shout(im, (770, 640), L("キラーン!", "GLINT!"), 135, q(EV["glint"]), 10, "#FFE03A", "#FFFFFF")
        text(im, (540, 200), L("[予測]メガネ", "[PREDICTION] MODE"), L(130, 100), q(c[4] + .1))
        if t > EV["glint"] + .25: bubble(im, (330, 1290), L("3人来ないな…", "3 won't come..."), 60, q(EV["glint"] + .25), (470, 1010))
    elif t < c[5]:
        g0 = EV["g4"] + .15
        for i in range(3):
            if g0 + i * .1 < t < g0 + i * .1 + .45: shout(im, at(f"g{i}", t), L("来ない", "NO-SHOW"), 66, q(g0 + i * .1), 6, "#6C7BFF")
        n = 103 - sum(t > g0 + i * .1 + .1 for i in range(3)); 
        if t > g0 + 1.0: shout(im, (540, 215), L("ピッタリ100!", "PERFECT 100!"), 138, q(g0 + 1.0) * w, 5, "#1FBF5B")
        else: text(im, (400, 200), f"{n}" + L("人", ""), 140)
        text(im, (540, 1838), L("※説明用の例です", "*Example numbers"), 40)
    elif t < c[6]:
        if t < EV["b5"]: shout(im, (540, 300), L("予測ハズレ!?", "OOPS!"), L(160, 230), q(c[5] + .08) * w, 6)
        elif at("en", t):
            shout(im, (800, 170), L("ハズレ!", "OOPS!"), 120, w, 8)
            if t < EV["ok5"] - .3: tag(im, (at("en", t)[0], at("en", t)[1] - 95), L("協力金", "REWARD"), 64, q(EV["b5"] + .25), "#FF7A00")
            else: bubble(im, (690, 1000), L("次の便でいいよ!", "I'll switch!"), 58, q(EV["ok5"]), (at("cu", t)[0], at("cu", t)[1] - 25), True)
    else:
        if t < EV["n6"]: shout(im, (540, 330), L("満席!!", "FULL!!"), 260, q(c[6] + .1) * w, 6, "#1FBF5B")
        elif t < EV["drop"]: shout(im, (540, 330), L("予測!!", "PREDICT!!"), L(270, 230), q(EV["n6"]) * w, 6)
        else: title(im, t)
def ease_(t, a, d): x = max(0, min(1, (t - a) / d)); return x * x * (3 - 2 * x)

# ---------- 音 ----------
MUSIC = ([(57, 60, 64, 69), (65, 69, 72, 77), (60, 64, 67, 72), (55, 59, 62, 67)], [0, 2, None, 3, 1, None, 3, 2], 2)
def s_boom(t, g=.9):
    n = int(.7 * R); f = np.geomspace(170, 42, n); add(sfx, t, np.sin(2 * np.pi * np.cumsum(f) / R) * env(n, .2) + .7 * noise(.7, .05, 4), g)
def s_boing(t, f=260, g=.3):
    n = int(.4 * R); q = np.arange(n) / R; add(sfx, t, np.sin(2 * np.pi * np.cumsum(f * (1 + .35 * np.sin(2 * np.pi * 13 * q) * np.exp(-q * 6))) / R) * env(n, .13), g)
def s_jet(t, d, g=.55):
    n = int(d * R); z = np.convolve(rng.standard_normal(n), np.ones(40) / 40, "same") * 2.4; add(sfx, t, z * np.sin(np.pi * np.arange(n) / n) ** .8 + .10 * np.sin(2 * np.pi * np.cumsum(np.geomspace(300, 1300, n)) / R) * np.sin(np.pi * np.arange(n) / n), g)
def s_ring(t, d, g=.10):
    n = int(d * R); q = np.arange(n) / R; add(sfx, t, (np.sin(2 * np.pi * 1900 * q) + .6 * np.sin(2 * np.pi * 2530 * q)) * (np.sin(2 * np.pi * 21 * q) > 0) * np.minimum(1, (n - np.arange(n)) / 2000), g)
def s_sad(t, g=.22): [add(sfx, t + k * .24, tone(f, .5, .16, ((1, 1), (2, .5), (3, .35))), g) for k, f in enumerate((392, 370, 349))]
def s_glint(t, g=.13): [add(sfx, t + k * .035, tone(f, .8, .22, BELL), g) for k, f in enumerate((1568, 2093, 2637, 3136, 4186))]
def s_coin(t, g=.2): add(sfx, t, tone(1976, .1, .06), g); add(sfx, t + .07, tone(2637, .5, .16, ((1, 1), (2, .3))), g)
def s_riser(t, d, g=.3): n = int(d * R); q = np.arange(n) / n; add(sfx, t, (np.sin(2 * np.pi * np.cumsum(np.geomspace(200, 1100, n)) / R) * .5 + .5 * rng.standard_normal(n) * .4) * q ** 2, g)
def sound():
    c = EV["cut"]; e = EV; s_boom(e["land"] - .15, .42); s_boing(1.0, 330, .3)
    for k in range(4): s_pop(1.2 + k * .48, 300 + 25 * k, .16)
    s_whoosh(c[1] - .1, .5, .35)
    for k in range(20): s_pop(e["fill"] + k * .04, 420 + 22 * k, .15)
    for k in range(3): s_boing(e["ext"] + k * .1, 300 + 80 * k, .24)
    s_boom(e["ext"] + .3, .6); s_ring(c[2] + .1, e["b2"] - c[2] - .15); s_thud(e["b2"], .6); s_sad(e["b2"] + .2); s_jet(c[3], e["b3"] - c[3] + .1); s_boom(e["b3"] + .4, 1.0); s_ng(e["b3"] + .75, .22)
    s_whoosh(c[4], .5, .3); s_glint(e["glint"]); s_whoosh(e["g4"] - .1, .5, .3); g0 = e["g4"] + .15
    for k in range(3): s_pop(g0 + k * .1, 700 - 120 * k, .3); s_boing(g0 + .5 + k * .13, 320 + 60 * k, .24); s_tick(g0 + .9 + k * .13, .3)
    s_tada(g0 + 1.0, .17); s_ng(c[5] + .08, .4); s_boom(c[5] + .08, .5); s_thud(e["b5"], .5); s_coin(e["b5"] + .2); s_coin(e["b5"] + .38, .15); s_whoosh(e["ok5"] - .3, .4, .35); s_ok(e["ok5"]); s_tada(e["ok5"] + .1, .1)
    s_tada(c[6] + .1, .15); s_riser(e["n6"] - .45, .42); s_boom(e["n6"], .9); s_glint(e["n6"] + .1); s_whoosh(e["drop"] - .15, .7, .45)
def gate(tt):
    """BGMを止めて言葉を立たせる場所"""
    e = EV; g = np.ones_like(tt)
    for a, b, v in ((0, S[0] + .75, .0), (e["b2"] - .05, e["cut"][3], .25), (e["b3"] - .05, e["cut"][4], .0), (e["n6"] - .45, e["n6"], .0)): g = np.where((tt >= a) & (tt < b), v, g)
    k = int(.02 * R); return np.convolve(g, np.ones(k) / k, "same")
