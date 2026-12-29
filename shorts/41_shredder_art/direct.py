"""落札直後に切り刻まれた絵：描き文字・吹き出し・字幕・音（overlay.py から読み込まれる）"""
exec(open(f"{V}/../common/comic_talk.py").read(), globals())
CAP = caps([(0, 0, 1, ["[1億5千万円]で", "売れた絵が"]), (0, 1, 2, ["その瞬間"]), (0, 2, 3, ["[細切れ]になりました"]), (1, 0, 1, ["[2018年]"]), (1, 1, 2, ["ロンドンの", "[オークション]で"]), (1, 2, 3, ["[本当に起きた]事件です"]), (2, 0, 1, ["犯人は"]), (2, 1, 2, ["絵を描いた画家"]), (2, 2, 3, ["[バンクシー本人]"]), (2, 3, 4, ["[額縁]に"]), (2, 4, 5, ["[機械]を隠していました"]),
    (3, 0, 1, ["ところが機械は"]), (3, 1, 2, ["[半分切ったところ]で"]), (3, 2, 3, ["[止まります]"]), (4, 0, 1, ["落札した人は"]), (4, 1, 2, ["その絵を"]), (4, 2, 3, ["[そのまま]", "買い取りました"]), (5, 0, 1, ["そして[3年後]"]), (5, 1, 2, ["[破れた絵]は"]), (5, 2, 3, ["およそ[29億円]で", "売れたのです"]), (6, 0, 1, ["人は"]), (6, 1, 2, ["[物]だけでなく"]), (6, 2, 3, ["[物語]にも"]), (6, 3, 4, ["[お金を払います。]"])],
   [(0, 0, 1, ["This painting sold for", "[1.4 million dollars]"]), (0, 1, 2, ["then", "[shredded itself]"]), (1, 0, 1, ["It [really happened]"]), (1, 1, 2, ["at a London auction", "in [2018]"]), (2, 0, 1, ["The artist"]), (2, 1, 2, ["[Banksy], did it himself"]), (2, 2, 3, ["He hid a [shredder]", "inside the frame"]),
    (3, 0, 1, ["But [halfway through]"]), (3, 1, 2, ["the machine [stopped]"]), (4, 0, 1, ["The buyer looked", "at the mess"]), (4, 1, 2, ["and [kept it] anyway"]), (5, 0, 1, ["[Three years later]"]), (5, 1, 1.5, ["the [torn painting]"]), (5, 1.5, 2, ["sold for", "[25 million dollars]"]), (6, 0, 1, ["People don't just", "pay for [things]"]), (6, 1, 2, ["they pay for", "[the story.]"])])
def title(im, t): k = 1 + .025 * math.sin(t * 7); text(im, (540, 150), L("1.5億円の絵が", "$1.4M PAINTING"), L(132, 112), k); text(im, (540, 310), L("[いきなり細切れ!?]", "[SHREDS ITSELF?!]"), L(116, 108), k)
def draw(im, t):
    t = fidx(t) / T["fps"]; c = EV["cut"]; q = lambda a, d=.2: pop(t, a, d); w = 1 + .06 * math.sin(t * 22); rate = L("※当時のレートでの目安", "*Approximate, including fees")
    if t < c[1] or t >= EV["drop"]:
        title(im, t)
        if EV["bam"] < t < EV["shr"]: g = at("g", t); shout(im, (g[0] + 60, g[1] - 190), L("カンッ!!", "SOLD!!"), L(150, 170), q(EV["bam"], .12) * w, 9)
        if EV["cuts"] - .1 < t < c[1]: shout(im, (540, 1420), L("ビリビリビリ!!", "SHRRRED!!"), L(120, 150), q(EV["cuts"] - .1) * w, 8)
        note(im, rate)
    elif t < c[2]: tag(im, (540, 130), L("ロンドン・2018年", "LONDON, 2018"), 88, q(c[1] + .05), "#3A6FD8"); shout(im, (540, 320), L("実話です!", "TRUE STORY!"), L(150, 160), q(c[1] + .7) * w, 5)
    elif t < c[3]:
        if t < EV["who"]: shout(im, (540, 260), L("犯人は…!?", "WHO DID IT?!"), L(180, 180), q(c[2] + .05), -4, "#FFE03A", "#2B1F4F")
        elif t < EV["mec"] - .1: shout(im, (540, 240), L("描いた本人!!", "THE ARTIST!!"), L(160, 185), q(EV["who"]) * w, 5); bubble(im, (540, 520), L("フフフ…", "Heh heh..."), 80, q(EV["who"] + .35), (at("hh", t)[0], at("hh", t)[1]))
        else:
            shout(im, (540, 230), L("額縁に刃!!", "HIDDEN BLADES!!"), L(180, 145), q(EV["mec"]) * w, 5, "#FF7A00"); m = at("m", t); shout(im, (300, m[1] + 230), L("ギュイーン", "WHIRRR"), 110, q(EV["mec"] + .5) * w, 7, "#FFE03A", "#2B1F4F")
    elif t < c[4]:
        if t < EV["stp"] + .2: shout(im, (540, 230), L("ガガガガガ!!", "RRRRRIP!!"), L(170, 200), q(c[3] + .05) * w, 5, "#FF7A00")
        else: shout(im, (540, 240), L("…止まった!?", "...IT JAMMED?!"), L(170, 150), q(EV["stp"] + .25), -3, "#3A6FD8")
    elif t < c[5]:
        m = at("m", t)
        if t < EV["dec"]: bubble(im, (600, 330), L("どうしよう…", "Hmm..."), L(84, 100), q(c[4] + .1), (m[0], m[1] - 10))
        else: shout(im, (540, 240), L("このまま買う!!", "I'LL KEEP IT!!"), L(142, 165), q(EV["dec"]) * w, 5)
    elif t < c[6]:
        if t < EV["upp"]: tag(im, (540, 150), L("3年後…", "3 YEARS LATER..."), L(130, 100), q(c[5] + .08), "#1A1420", YE)
        else:
            k = ease_(t, EV["upp"], .7); shout(im, (540, 210), L(f"{1.5 + 27.5 * k:.0f}億円!!" if k > .02 else "1.5億円", f"${1.4 + 24 * k:.0f}M!!"), L(220, 270), q(EV["upp"]) * w, 4); tag(im, (540, 420), L("約18倍!", "ABOUT 18X!"), 84, q(EV["upp"] + .7), "#E0263C")
        note(im, rate)
    else:
        if t < EV["sto"]: shout(im, (540, 250), L("物だけじゃない!", "NOT JUST THINGS!"), L(130, 145), q(c[6] + .1), 4, "#FF7A00")
        else: b = at("b", t); shout(im, (540, 230), L("物語=価値!!", "STORY = VALUE!!"), L(176, 160), q(EV["sto"]) * w, 5)
MUSIC = ([(57, 60, 64, 69), (62, 65, 69, 74), (64, 68, 71, 76), (57, 60, 64, 69)], [0, None, 1, 2, None, 3, 2, 1], 0)     # あやしいワルツ風
def s_rip(t, d, g=.35):
    n = int(d * R); q = np.arange(n) / R; add(sfx, t, rng.standard_normal(n) * (.35 + .65 * (np.sin(2 * np.pi * 31 * q) > 0)) * np.minimum(1, np.minimum(q * 40, (d - q) * 40)), g * .5); add(sfx, t, np.sign(np.sin(2 * np.pi * 92 * q)) * .25 * np.minimum(1, np.minimum(q * 20, (d - q) * 20)), g * .5)
def s_whir(t, d, g=.2): n = int(d * R); q = np.arange(n) / n; add(sfx, t, np.sin(2 * np.pi * np.cumsum(180 + 520 * q ** .7) / R) * .5 * np.sin(np.pi * q) ** .4 + .15 * rng.standard_normal(n) * np.sin(np.pi * q), g)
def sound():
    c, e = EV["cut"], EV; s_thud(e["bam"], 1.2); s_boom(e["bam"], .9); add(sfx, e["bam"], tone(880, .3, .05, MAR), .6); s_rip(e["bam"] + .2, .35, .25); s_rip(e["shr"], .7, .3); s_boom(e["cuts"], .7); s_rip(e["cuts"], min(1.1, c[1] - e["cuts"] - .1), .45)
    s_whoosh(c[1] - .05, .35, .35); [s_pop(c[1] + .25 + k * .35, 480 + 90 * k, .28) for k in range(3)]; s_thud(c[1] + .7, .6); s_sad(c[2] + .05, .14); s_boom(e["who"], 1); s_boing(e["who"] + .35, 200, .2); s_whoosh(e["mec"] - .15, .4, .35); s_thud(e["mec"], .8); s_whir(e["mec"] + .1, max(.5, c[3] - e["mec"] - .1), .3)
    s_rip(c[3], e["stp"] + .25 - c[3], .5); s_thud(e["stp"] + .25, 1.1); s_boing(e["stp"] + .3, 170, .35); s_tick(e["stp"] + .8, .3)
    s_pop(c[4] + .1, 420, .25); [s_tick(c[4] + .3 + k * .28, .2) for k in range(max(0, int((e["dec"] - c[4] - .4) / .28)))]; s_boom(e["dec"], .9); s_ok(e["dec"] + .1, .2); s_tada(e["dec"] + .15, .12)
    s_glint(c[5] + .1, .1); s_riser(e["upp"] - .5, .5, .35); s_boom(e["upp"], 1); s_tada(e["upp"] + .1, .18); [s_coin(e["upp"] + .15 + k * .17, .13) for k in range(8) if e["upp"] + .15 + k * .17 < c[6] - .1]
    s_pop(c[6] + .1, 400, .25); s_whoosh(e["sto"] - .2, .35, .25); s_boom(e["sto"], .9); s_glint(e["sto"] + .1, .12); [s_coin(e["sto"] + .3 + k * .25, .12) for k in range(5) if e["sto"] + .3 + k * .25 < e["drop"] - .1]; s_whoosh(e["drop"] - .05, .5, .3)
def gate(tt): e, c = EV, EV["cut"]; return gates(tt, (0, .8, 0), (c[2], e["who"], .15), (e["stp"] + .2, c[4], 0), (c[4], e["dec"], .2), (e["upp"] - .15, e["upp"], 0), (e["sto"] - .12, e["sto"], 0))
