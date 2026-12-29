"""長持ちすると罰金の電球：描き文字・吹き出し・字幕・音（overlay.py から読み込まれる）"""
exec(open(f"{V}/../common/comic_talk.py").read(), globals())
CAP = caps([(0, 0, 1, ["この[電球]、"]), (0, 1, 2, ["[長持ち]しすぎて", "[罰金]です"]), (1, 0, 1, ["今から[約100年前]"]), (1, 1, 2, ["世界の", "[大手電球会社]が"]), (1, 2, 3, ["[こっそり]", "手を組みました"]), (2, 0, 1, ["決めたのは、"]), (2, 1, 1.42, ["電球の[寿命]を"]), (2, 1.42, 2, ["およそ[1000時間]に", "そろえること"]),
    (3, 0, 1, ["製品を[テスト]して"]), (3, 1, 2, ["[長く光りすぎたら]"]), (3, 2, 3, ["作った会社から", "[罰金]を取ったんです"]), (4, 0, 1, ["会社側の[言い分]は"]), (4, 1, 3, ["寿命が短いほうが", "[明るくできる]"]), (5, 0, 2, ["でも、ライバル同士が", "[競争をやめたら]"]), (5, 2, 3, ["お客さんは", "[もっといい物]を選べない"]), (6, 0, 1, ["[競争]は、"]), (6, 1, 2, ["お客さんを", "[守っている]"])],
   [(0, 0, 1, ["This light bulb got", "its maker [fined]"]), (0, 1, 2, ["for [lasting too long]"]), (1, 0, 1, ["About [100 years ago],"]), (1, 1, 1.55, ["the world's biggest", "[bulb companies]"]), (1, 1.55, 2, ["made a [quiet deal]"]), (2, 0, .45, ["Every bulb", "should last"]), (2, .45, 1, ["about [1,000 hours]"]),
    (3, 0, 1, ["They [tested] the bulbs"]), (3, 1, 2, ["If one lasted", "[too long,]"]), (3, 2, 3, ["its maker", "[paid a fine]"]), (4, 0, 1, ["Their [excuse?]"]), (4, 1, 2, ["Shorter-lived bulbs", "can be [brighter]"]), (5, 0, 1, ["But when rivals", "[stop competing,]"]), (5, 1, 2, ["customers can't choose", "[anything better]"]), (6, 0, .4, ["[Competition]"]), (6, .4, 1, ["[protects] the customer"])])
def title(im, t): k = 1 + .025 * math.sin(t * 7); text(im, (540, 165), L("長持ちする電球を", "IT LASTED TOO LONG."), L(112, 94), k); text(im, (540, 330), L("[作ったら罰金!?]", "[SO THEY GOT FINED?!]"), L(134, 88), k)
def draw(im, t):
    t = fidx(t) / T["fps"]; c = EV["cut"]; q = lambda a, d=.2: pop(t, a, d); w = 1 + .06 * math.sin(t * 22)
    if t < c[1] or t >= EV["drop"]:
        title(im, t)
        if EV["fine"] <= t < c[1]: stamp(im, (720, 1270), L("罰金!!", "FINED!!"), L(210, 190), slam(t, EV["fine"]))
    elif t < c[2]:
        tag(im, (540, 130), L("約100年前のヨーロッパ", "EUROPE, 100 YEARS AGO"), L(76, 66), q(c[1] + .05), "#5B3FA8")
        if t > EV["hand"]: shout(im, (540, 330), L("密約成立!!", "DEAL!!"), L(165, 230), q(EV["hand"]) * w, 6, "#FFE03A", "#2B1F52")
        else:
            a = at("x3", t); s0 = tm_(1, .9, 1.0)
            if t > s0: bubble(im, (540, 330), L("ここだけの話…", "Just between us..."), 66, q(s0), (a[0], a[1] - 20))
    elif t < c[3]:
        if t < EV["slam"]: tag(im, (540, 150), L("電球の寿命", "BULB LIFESPAN"), 96, q(c[2] + .05), "#FF7A00")
        else: shout(im, (540, 260), L("ガシャン!!", "SLAM!!"), L(190, 240), q(EV["slam"], .12) * w, 8)
        if t > EV["slam"] + .75: bubble(im, (540, 1370), L("ち、縮んだ…", "We got shorter..."), 60, q(EV["slam"] + .75), (540, 1200))
    elif t < c[4]:
        if t < EV["pay"] - .08:
            e = min(1, (t - c[3]) / max(.1, EV["long"] - c[3])); h = int(200 + 800 * e) if t < EV["long"] else int(1000 + min(1, (t - EV["long"]) / .8) * 800); tag(im, (540, 150), L(f"{h}時間", f"{h:,} HOURS"), 120, 1, "#1FA855" if h <= 1000 else "#E0263C")
            if t > EV["long"]: a = at("m", t); shout(im, (L(250, 230), 430), L("ビーッ!!", "BEEP!!"), L(130, 140), q(EV["long"]) * w, 10); bubble(im, (790, 520), L("まだ光れるよ?", "I can keep going!"), L(58, 50), q(EV["long"] + .3), (a[0] + 60, a[1] + 60))
        else: stamp(im, (540, 270), L("罰金!!", "FINE!!"), 260, slam(t, EV["pay"]), -7); a = at("bs", t); bubble(im, (330, 520), L("とほほ…", "Ouch..."), 60, q(EV["pay"] + .45), (a[0], a[1] - 10)) if t > EV["pay"] + .45 else None
        note(im, L("※罰金の対象は時期により変わりました", "*The fine rules changed over time"))
    elif t < c[5]:
        a = at("bs", t)
        if t < EV["bri"]: shout(im, (540, 230), L("言い分は?", "EXCUSE?"), L(180, 220), q(c[4] + .05) * w, 5, "#FF7A00")
        else: shout(im, (740, 210), L("ピカーッ!!", "BRIGHT!!"), L(130, 160), q(EV["bri"]) * w, 7, "#FF9A00"); bubble(im, (340, 480), L("明るいでしょ?", "See? Brighter!"), 62, q(EV["bri"] + .3), (a[0], a[1] - 10))
        note(im, L("※明るさと寿命の両立が難しいのは事実です", "*The brightness trade-off is real"))
    elif t < c[6]:
        b = at("s", t)
        if t > EV["same"]:
            text(im, (540, 170), L("[どれも同じ]…", "[ALL THE SAME]"), L(150, 128), q(EV["same"]))
        if t < EV["noc"] - .05: tag(im, (b[0], b[1] - 40), L("寿命 1000時間", "1,000 HOURS EACH"), L(56, 46), q(c[5] + .1), "#6B7890")
        elif t > EV["noc"] + .2: tag(im, (540, 1010), L("もっと長持ちする電球", "THE LONGER-LASTING ONE"), L(60, 52), q(EV["noc"] + .2), "#E0263C")
    else:
        if t < EV["pro"]: shout(im, (540, 250), L("競争", "COMPETITION"), L(280, 165), q(c[6] + .05) * w, 5, "#3A86FF")
        else: shout(im, (540, 250), L("お客の味方!!", "ON YOUR SIDE!!"), L(150, 140), q(EV["pro"]) * w, 5, "#1FBF5B")
def tm_(i, ja, en): return S[i] + _t(i, ja if JA else en)
MUSIC = ([(57, 60, 64, 69), (53, 57, 60, 65), (62, 65, 69, 74), (52, 56, 59, 64)], [0, None, 1, 2, None, 3, 1, None], 0)     # 悪だくみ風の短調
def s_buzz(t, d=.9, g=.10):
    n = int(d * R); q = np.arange(n) / R; add(sfx, t, np.sign(np.sin(2 * np.pi * (520 + 160 * np.sign(np.sin(2 * np.pi * 5 * q))) * q)) * np.minimum(1, (n - np.arange(n)) / 3000), g)
def sound():
    c, e = EV["cut"], EV; s_boom(0, .8); s_glint(.05, .1); s_riser(e["fine"] - .33, .3, .3); s_boom(e["fine"], 1); s_thud(e["fine"], 1); s_ng(e["fine"] + .2, .18)
    s_whoosh(c[1], .4, .4); s_thud(c[1] + .1, .5); s_pop(tm_(1, .9, 1.0), 360, .25); s_boom(e["hand"], .7); s_glint(e["hand"] + .1, .08); [s_tick(c[1] + .3 + k * .4, .1) for k in range(4)]
    s_boing(c[2] + .05, 420, .2); s_whoosh(e["slam"] - .2, .4, .22); s_boom(e["slam"], 1); s_thud(e["slam"], 1); s_boing(e["slam"] + .12, 180, .3); s_pop(e["slam"] + .75, 520, .25)
    [s_tick(c[3] + .1 + k * .12, .2) for k in range(int((e["long"] - c[3] - .1) / .12))]; s_buzz(e["long"], min(1.0, e["pay"] - e["long"] - .1)); s_boom(e["pay"], 1); s_thud(e["pay"], 1); [s_coin(e["pay"] + .3 + k * .22, .12) for k in range(3)]
    s_boing(c[4] + .05, 260, .22); s_riser(e["bri"] - .25, .24, .25); s_glint(e["bri"], .13); s_tada(e["bri"] + .05, .1); s_whoosh(c[5], .4, .3); s_sad(e["same"] + .1, .16); s_thud(e["noc"], .8); s_ng(e["noc"] + .25, .15)
    s_boom(c[6] + .05, .6); s_riser(e["pro"] - .22, .2, .3); s_tada(e["pro"], .2); s_boom(e["pro"], .8); s_glint(e["pro"] + .15, .08); s_whoosh(e["drop"] - .05, .5, .3)
def gate(tt): e, c = EV, EV["cut"]; return gates(tt, (e["fine"] - .33, e["fine"] + .2, 0), (e["hand"] - .25, e["hand"], .1), (e["slam"] - .2, e["slam"] + .3, 0), (e["long"], e["pay"], .2), (c[4], e["bri"], .3), (e["noc"], c[6], .3), (e["pro"] - .22, e["pro"], 0))
