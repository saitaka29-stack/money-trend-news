"""笑ったら課金される劇場：描き文字・吹き出し・字幕・音（overlay.py から読み込まれる）"""
exec(open(f"{V}/../common/comic_talk.py").read(), globals())
CAP = caps([(0, 0, 1, ["この劇場"]), (0, 1, 2, ["入場は[無料]"]), (0, 2, 3, ["でも"]), (0, 3, 4, ["笑ったら[課金]されます"]), (1, 0, 1, ["2014年に話題になった"]), (1, 1, 2, ["スペインの劇場の", "[実話]です"]), (2, 0, 1, ["座席の画面が", "[顔を見張り]"]), (2, 1, 2, ["[1回]笑うと"]), (2, 2, 3, ["およそ[40円]"]),
    (3, 0, 1, ["じゃあ、笑いすぎたら"]), (3, 1, 2, ["[破産]する？"]), (4, 0, 1, ["大丈夫"]), (4, 1, 2, ["[80回分]で", "料金は止まり"]), (4, 2, 3, ["あとは[笑い放題]です"]), (5, 0, 1, ["つまらなければ", "[ゼロ円]だから"]), (5, 1, 2, ["初めての人も", "[入りやすい]"]), (6, 0, 1, ["[満足した分]だけもらう"]), (6, 1, 2, ["これが"]), (6, 2, 3, ["[成果報酬]です。"])],
   [(0, 0, 1, ["This theater is", "[free] to enter"]), (0, 1, 2, ["But if you [laugh]"]), (0, 2, 3, ["you [pay]"]), (1, 0, 1, ["It's a [true story]", "from Spain"]), (1, 1, 2, ["back in 2014"]), (2, 0, 1, ["A screen on the seat", "[watches your face]"]), (2, 1, 2, ["Each laugh costs", "about [40 cents]"]),
    (3, 0, 1, ["So if you can't", "stop laughing"]), (3, 1, 2, ["do you [go broke?]"]), (4, 0, 1, ["Nope"]), (4, 1, 2, ["After [80 laughs]", "the meter stops"]), (4, 2, 3, ["The rest is [free]"]), (5, 0, 1, ["And if it isn't funny"]), (5, 1, 2, ["you pay [nothing]"]), (5, 2, 3, ["So it's [easy to try]"]), (6, 0, 1, ["[Only pay] for", "what you enjoy"]), (6, 1, 2, ["That's called", "[pay for results.]"])])
def title(im, t): k = 1 + .025 * math.sin(t * 7); text(im, (540, 165), L("笑ったら…", "IF YOU LAUGH..."), L(130, 116), k); text(im, (540, 335), L("[即、課金!?]", "[YOU PAY?!]"), L(172, 190), k)
def yen(n): return f"{n * 40:,}円" if JA else f"${n * .4:,.2f}"
def draw(im, t):
    t = fidx(t) / T["fps"]; c = EV["cut"]; q = lambda a, d=.2: pop(t, a, d); w = 1 + .06 * math.sin(t * 22)
    if t < EV["lol"] or t >= EV["drop"]: title(im, t); shout(im, (190, 560), L("プルプル", "HNNNGG"), L(100, 110), 1 + .05 * math.sin(t * 40), 14, "#3A86FF")
    elif t < c[1]:
        shout(im, (540, 250), L("ブハッ!!", "HA HA HA!!"), L(270, 230), q(EV["lol"]) * w, 7)
        if t > EV["pay"]: b = at("tb", t); tag(im, (b[0] - 60, b[1] - 95), L("チャリン! +約40円", "KA-CHING! +40¢"), 62, q(EV["pay"]), "#FF7A00")
    elif t < c[2]:
        tag(im, (540, 170), L("2014年・スペイン", "SPAIN, 2014"), 92, q(c[1] + .05), "#8338EC"); b = at("cm", t)
        if (t * 1.6) % 1 > .5: shout(im, (270, 620), L("ドッ!!", "HA HA!"), L(150, 130), 1, 10, "#FFE03A")
    elif t < c[3]:
        b = at("tb", t)
        if t < EV["la"]: shout(im, (540, 270), L("ジィーーッ", "STARE..."), L(190, 220), q(c[2] + .1), -5, "#C9D4FF", "#2B3266")
        elif t < EV["yen"]: shout(im, (540, 290), L("プッ!!", "PFFT!!"), 290, q(EV["la"]) * w, 7)
        else: shout(im, (540, 290), L("約40円!!", "40 CENTS!!"), L(230, 210), q(EV["yen"]) * w, 5, "#FFE03A", "#FF3B3B")
        note(im, L("※1回0.30ユーロ。当時のレートでの目安", "*€0.30 per laugh, at the 2014 rate"))
    elif t < c[4]:
        n = int(3 + (t - c[3]) * 24)
        if t < EV["br"]: tag(im, (540, 240), yen(n), 150, w, "#1A1420", YE); shout(im, (200, 520), L("ギャハハ", "HA HA HA"), 110, w, 14); shout(im, (880, 560), L("ヒィ〜!", "HEE HEE!"), 110, w, -12)
        else: shout(im, (540, 250), L("破産!?", "BROKE?!"), L(260, 270), q(EV["br"]) * w, 6, "#3A86FF")
    elif t < c[5]:
        if t < EV["capt"] - .2: shout(im, (540, 270), L("大丈夫!", "NOPE!"), L(210, 280), q(c[4] + .05) * w, 5, "#1FBF5B")
        elif t < EV["free"]: tag(im, (540, 160), L("上限は約3,200円!", "CAPPED AT ABOUT $32!"), L(88, 76), q(EV["capt"]), "#1A1420", YE)
        else: shout(im, (540, 170), L("笑い放題!!", "LAUGH FREE!!"), L(170, 185), q(EV["free"]) * w, 5, "#1FBF5B")
        note(im, L("※上限24ユーロ。当時のレートでの目安", "*Maximum €24, at the 2014 rate"))
    elif t < c[6]:
        g = t > EV["go"]
        if not g: bubble(im, (540, 270), L("……スンッ", "...meh."), 90, q(c[5] + .1), (at("me", t)[0], at("me", t)[1] + 10))
        if t > EV["zero"]: tag(im, (830, 560 if not g else 640), L("0円", "$0"), 120, q(EV["zero"]) * w, "#1FBF5B")
        if t > EV["go"] + .15: shout(im, (330, 1050), L("入ってみよ!", "LET'S TRY IT!"), L(105, 115), q(EV["go"] + .15), 4)
    else:
        a, b = at("a", t), at("b", t); tag(im, (a[0], a[1] - 70), L("満足", "FUN"), 66, q(c[6] + .1), "#FF3D7F"); tag(im, (b[0], b[1] - 70), L("お金", "PAY"), 66, q(c[6] + .2), "#FF7A00")
        if t > EV["res"]: shout(im, (540, 215), L("成果報酬!!", "PAY FOR RESULTS!!"), L(185, 138), q(EV["res"]) * w, 4)
MUSIC = ([(60, 64, 67, 72), (69, 72, 76, 81), (62, 65, 69, 74), (55, 59, 62, 67)], [0, 1, 2, 3, None, 2, 1, None], 0)
def s_ha(t, n=5, f=330, g=.16):
    """笑い声のような短い音の連なり"""
    for k in range(n): m = int(.09 * R); z = np.geomspace(f * (1.25 - .05 * k), f * (.9 - .04 * k), m); ph = 2 * np.pi * np.cumsum(z) / R; add(sfx, t + k * .125, (np.sin(ph) + .6 * np.sin(2 * ph) + .4 * np.sin(3 * ph)) * np.sin(np.pi * np.arange(m) / m), g)
def sound():
    c, e = EV["cut"], EV; s_boom(0, .9); [s_boing(.3 + k * .3, 500 + 40 * k, .07) for k in range(int((e["lol"] - .4) / .3))]; s_riser(e["lol"] - .5, .48, .3); s_boom(e["lol"], .9); s_ha(e["lol"] + .08, 8); s_coin(e["pay"], .24); s_coin(e["pay"] + .2, .16)
    s_tada(c[1] + .05, .12); [s_ha(c[1] + .7 + k * .85, 4, 260 + 60 * k, .1) for k in range(3)]; s_ring(c[2] + .1, .3, .05); s_pop(c[2] + .75, 300, .2); s_boom(e["la"], .7); s_ha(e["la"] + .05, 5); s_coin(e["yen"], .3); s_coin(e["yen"] + .18, .2); s_boom(e["yen"], .4)
    s_ha(c[3] + .05, 8, 380); k = 0
    while c[3] + k * .12 < e["br"] - .05: s_coin(c[3] + k * .12, .1); k += 1
    s_boom(e["br"], .9); s_sad(e["br"] + .1, .2); s_ok(c[4] + .05, .2); s_whoosh(e["capt"] - .22, .4, .22); s_thud(e["capt"], 1); s_boom(e["capt"], .8); s_ha(e["free"], 9, 360, .13); s_ha(e["free"] + .06, 9, 460, .1); s_tada(e["free"], .1)
    s_wind(c[5], .8, .3); s_pop(e["zero"], 500, .3); s_glint(e["zero"], .06); s_whoosh(e["go"] - .08, .4, .3); [s_pop(e["go"] + .15 + .12 * k, 420 + 90 * k, .22) for k in range(3)]
    [s_pop(c[6] + .1 + (e["res"] - c[6] - .15) * k / 8, 300 + 55 * k, .22) for k in range(8)]; s_boom(e["res"], 1); s_tada(e["res"] + .1, .17); s_whoosh(e["drop"] - .05, .5, .3)
def s_wind(t, d, g=.3): n = int(d * R); z = np.convolve(rng.standard_normal(n), np.ones(70) / 70, "same") * 3; add(sfx, t, z * np.sin(np.pi * np.arange(n) / n), g)
def gate(tt): e, c = EV, EV["cut"]; return gates(tt, (0, .5, 0), (e["lol"] - .5, e["lol"] + .1, 0), (c[2], e["la"], .3), (e["br"], c[4], .1), (e["capt"] - .25, e["capt"] + .1, 0), (c[5], e["go"], .12), (e["res"] - .25, e["res"], 0))
