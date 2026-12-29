"""アップル3人目の創業者：漫画の描き文字・吹き出し・字幕・音（overlay.py から読み込まれる）"""
exec(open(f"{V}/../common/comic_talk.py").read(), globals())
if JA: _c = [(0, 0, 1, ["会社の[1割]を、"]), (0, 1, 2, ["[24万円]で", "手放した人がいます"]), (0, 2, 3, ["今なら、"]), (0, 3, 4, ["およそ[80兆円]"]), (1, 0, 1, ["1976年、"]), (1, 1, 3, ["アップルは、たった", "[3人]で始まりました"]),
    (2, 0, 2, ["3人目の", "[ウェインさん]の取り分は"]), (2, 2, 3, ["[1割]"]), (3, 0, 1, ["ところが、"]), (3, 1, 2, ["わずか[12日]で、"]), (3, 2, 3, ["[抜けてしまいます]"]), (4, 0, 1, ["会社の[借金]を、"]), (4, 1, 2, ["[自分の財産]で返す", "約束だったからです"]),
    (5, 0, 2, ["若い2人は、", "ほぼ[無一文]"]), (5, 2, 4, ["失う物があったのは", "[彼だけ]でした"]), (6, 0, 1, ["もうけの前に、"]), (6, 1, 2, ["[最悪いくら失うか]", "を見る"]), (6, 2, 4, ["それが、", "[契約の読み方]です"])]
else: _c = [(0, 0, .5, ["This man sold", "[10% of Apple]"]), (0, .5, 1, ["for [$800]"]), (0, 1, 1.45, ["Today, that's"]), (0, 1.45, 2, ["about", "[$500 billion]"]), (1, 0, 1, ["In [1976],"]), (1, 1, 2, ["Apple started with", "just [three people]"]),
    (2, 0, 1, ["The third partner,", "[Ron Wayne],"]), (2, 1, 2, ["got [ten percent]"]), (3, 0, 1, ["But after", "only [twelve days],"]), (3, 1, 2, ["he [walked away]"]), (4, 0, 1, ["Because", "if Apple [failed],"]), (4, 1, 2, ["the partners had to pay", "[its debts themselves]"]),
    (5, 0, 1, ["The other two", "were [nearly broke]"]), (5, 1, 2, ["He was the one with", "[something to lose]"]), (6, 0, 1, ["Before you ask", "what you could [win],"]), (6, 1, 2, ["ask what", "you could [lose]"])]
CAP = [(i, _t(i, a) / D[i], _t(i, b) / D[i], C, l) for i, a, b, l in _c]
def title(im, t):
    k = 1 + .025 * math.sin(t * 7)
    if JA: text(im, (540, 175), "アップルの1割を", 108, k); text(im, (540, 325), "[24万円で売った男]", 116, k)
    else: text(im, (540, 175), "HE SOLD", 120, k); text(im, (540, 320), "[10% OF APPLE]", 128, k)
def draw(im, t):
    t = fidx(t) / T["fps"]; c = EV["cut"]; q = lambda a, d=.2: pop(t, a, d); w = 1 + .06 * math.sin(t * 22)
    if t < c[1]:
        if t < EV["big"]: title(im, t); p = at("co", t); tag(im, (p[0], p[1] - 95), L("24万円", "$800"), 92, 1, "#FF7A00"); g = at("pa", t); tag(im, (g[0], g[1] - 50), L("会社の1割", "10% SHARE"), L(62, 54), q(.35), "#3A6FD8")
        elif t < EV["max"]: shout(im, (540, 270), L("今なら…", "TODAY..."), 220, q(EV["big"]), 5, "#FFE03A")
        else: shout(im, (540, 270), L("80兆円!!", "$500 BILLION!!"), L(225, 185), q(EV["max"]) * w, 6)
        text(im, (540, 1838), L("※時価総額の1割を単純計算（2026年12月）", "*10% of market value, Dec 2026. Simple math."), 38)
    elif t < c[2]:
        text(im, (540, 230), "[1976]" + L("年", ""), 230, q(c[1] + .05))
        if t > EV["jn"][2] + .45: p = at("top", t); shout(im, (540, 560), L("はじめるぞー!", "LET'S GO!"), L(130, 170), q(EV["jn"][2] + .45) * w, 5)
    elif t < c[3]:
        a, b = at("a", t), at("b", t); text(im, a, "45%", 92, q(c[2] + .1)); text(im, b, "45%", 92, q(c[2] + .25))
        if t < EV["ten"]: text(im, (540, 230), L("[会社の持ち分]", "[WHO OWNS IT?]"), L(116, 110), q(c[2] + .05))
        else: shout(im, (540, 250), L("1割ゲット!", "10%!!"), L(200, 270), q(EV["ten"]) * w, 6)
    elif t < c[4]:
        p = at("cal", t); u = max(0, min(1, (t - c[3] - .1) / (EV["run"] - c[3] - .45))); n = max(1, math.ceil(12 * u))
        d = ImageDraw.Draw(im); d.text(p, str(n), font=sf(300), fill="#FF3B3B" if n == 12 else BLK, anchor="mm")
        if n < 12: tag(im, (p[0], p[1] - 330 if t < EV["run"] else 60), L("日目", "DAY"), 62, 1, "#FF4D4D")
        if t < EV["run"]: s = at("w", t); bubble(im, (320, 560), L("どうしよう…", "Uh oh..."), 66, q(c[3] + .3), (s[0], s[1] - 10)) if t > c[3] + .3 else None
        elif t > EV["run"] + .1: shout(im, (255, 1440), L("ダダダッ!!", "RUN!!"), L(115, 190), q(EV["run"] + .1) * w, 8)
    elif t < c[5]:
        p = at("db", t); shout(im, (540, 270), L("借金ドーン!!", "DEBT!!"), L(158, 300), q(c[4] + .25) * w, 5, "#C79BFF")
        a, b = at("ho", t), at("pg", t); tag(im, (a[0], a[1] + 45), L("家", "HOME"), 58, q(c[4] + .5), "#FF7A00"); tag(im, (b[0], b[1] + 45), L("貯金", "SAVINGS"), L(58, 50), q(c[4] + .65), "#FF3D7F")
        if t > EV["grb"]: bubble(im, (540, 560), L("よこせ〜!", "Give me that!"), 80, q(EV["grb"]), None, True)
    elif t < c[6]:
        if t < EV["only"]:
            a, b = at("jo", t), at("oz", t); bubble(im, (300, 520), L("お金ないっす", "I'm broke!"), 64, q(c[5] + .15), (a[0], a[1] - 10)) if t > c[5] + .15 else None; bubble(im, (800, 330), L("ぼくも!", "Me too!"), 72, q(c[5] + .6), (b[0], b[1] - 30)) if t > c[5] + .6 else None
        else:
            text(im, (540, 90), L("取られる物 [ゼロ]", "[NOTHING] TO TAKE"), L(90, 84)); shout(im, (540, 905), L("オレだけ!?", "ONLY ME?!"), L(170, 180), q(EV["only"] + .15) * w, 5) if t > EV["only"] + .15 else None
    elif t < EV["back"]:
        a, b = at("co", t), at("db", t)
        if t < EV["loss"]: shout(im, (540, 270), L("もうけ…?", "WIN...?"), L(210, 250), q(c[6] + .08), 5, "#FFE03A")
        elif t < EV["key"]: shout(im, (540, 270), L("最悪いくら!?", "WORST CASE?!"), L(155, 180), q(EV["loss"]) * w, 6)
        else: shout(im, (540, 270), L("先に見る!!", "CHECK FIRST!!"), L(200, 180), q(EV["key"]) * w, 6, "#1FBF5B")
        tag(im, (a[0], a[1] - 60), L("もうけ", "WIN"), 60, q(c[6] + .15), "#FF7A00"); tag(im, (b[0], b[1] - 330), L("損", "LOSS"), 66, q(EV["loss"] + .15), "#7A3FC0") if t > EV["loss"] + .15 else None
    else: title(im, t); p = at("co", t); tag(im, (p[0], p[1] - 95), L("24万円", "$800"), 92, 1, "#FF7A00")

# ---------- 音 ----------
MUSIC = ([(57, 60, 64, 69), (53, 57, 60, 65), (60, 64, 67, 72), (55, 59, 62, 67)], [0, 1, 2, None, 3, 2, 1, None], 0)
def s_growl(t, d=.9, g=.4):
    n = int(d * R); q = np.arange(n) / R; f = 62 + 9 * np.sin(2 * np.pi * 7 * q); p = 2 * np.pi * np.cumsum(f) / R
    add(sfx, t, np.tanh(3 * (np.sin(p) + .6 * np.sin(2.02 * p) + .4 * np.sin(3.1 * p))) * (.7 + .3 * np.sin(2 * np.pi * 23 * q)) * np.sin(np.pi * np.arange(n) / n) ** .5, g)
def sound():
    c, e = EV["cut"], EV
    s_boom(0, .55); s_coin(.05, .2); s_coin(.4, .14); s_pop(.35, 480, .22)
    s_riser(e["big"] - .1, max(.2, e["max"] - e["big"] + .05), .4); s_boom(e["max"], .95); s_tada(e["max"] + .1, .14)
    for k in range(int((c[1] - e["max"]) / .13)): s_coin(e["max"] + .2 + k * .13, .07)
    for k, j in enumerate(e["jn"]): s_thud(j, .5); s_boing(j, 260 + 70 * k, .16)
    s_tada(e["jn"][2] + .45, .13)
    s_pop(c[2] + .1, 380, .28); s_pop(c[2] + .25, 460, .28); s_boing(e["ten"], 380, .26); s_ok(e["ten"] + .1, .2)
    n0, n1 = c[3] + .1, e["run"] - .35
    for k in range(12): s_tick(n0 + (n1 - n0) * k / 12, .3); s_pop(n0 + (n1 - n0) * k / 12, 330 + 30 * k, .1)
    s_ng(n1, .22); s_whoosh(e["run"], .55, .5)
    for k in range(int((c[4] - e["run"]) / .1)): s_thud(e["run"] + .05 + k * .1, .2)
    s_boom(c[4] + .2, .95); s_growl(c[4] + .25, 1.0, .2); s_growl(e["grb"], .9, .2); s_boing(e["grb"] + .05, 180, .2)
    s_pop(c[5] + .15, 420, .28); s_pop(c[5] + .6, 560, .28); s_thud(e["only"], .7); s_growl(e["only"] + .1, .8, .16); s_sad(e["only"] + .5, .13)
    s_coin(c[6] + .1, .2); s_coin(c[6] + .3, .14); s_boom(e["loss"], .7); s_growl(e["loss"] + .05, .6, .12); s_ok(e["key"], .24); s_tada(e["key"] + .1, .15); s_whoosh(e["back"] - .1, .5, .3)
    duck_sfx()
def gate(tt):
    e, c = EV, EV["cut"]; g = np.ones_like(tt)
    for a, b, v in ((0, e["big"], .25), (e["big"], e["max"], 0), (c[3], e["run"], .3), (c[4], c[4] + .35, 0), (e["only"] - .3, e["only"], 0), (e["loss"] - .3, e["loss"], 0)): g = np.where((tt >= a) & (tt < b), v, g)
    k = int(.02 * R); return np.convolve(g, np.ones(k) / k, "same")
