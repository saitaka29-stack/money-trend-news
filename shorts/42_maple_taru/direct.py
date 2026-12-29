"""消えたメープルシロップ：描き文字・吹き出し・字幕・音（overlay.py から読み込まれる）"""
exec(open(f"{V}/../common/comic_talk.py").read(), globals())
CAP = caps([(0, 0, 1, ["倉庫の[タル]に", "登ったら"]), (0, 1, 2, ["[なぜか軽い]"]), (0, 2, 4, ["[中身]が", "消えていました"]), (1, 0, 1, ["盗まれたのは"]), (1, 1, 2, ["なんと"]), (1, 2, 3, ["[メープルシロップ]です"]), (2, 0, 1, ["カナダの倉庫から"]), (2, 1, 2, ["およそ[3千トン]"]), (2, 2, 3, ["[15億円分]が", "消えました"]), (3, 0, 1, ["泥棒は[中身]を抜き"]), (3, 1, 2, ["代わりに[水]を入れて"]), (3, 2, 3, ["タルを", "[戻していた]のです"]),
    (4, 0, 1, ["[見た目は同じ]なので"]), (4, 1, 2, ["[何か月]も"]), (4, 2, 3, ["[だれも]気づきません"]), (5, 0, 1, ["見つけたのは"]), (5, 1, 2, ["[年に一度]の"]), (5, 2, 3, ["[在庫チェック]でした"]), (6, 0, 1, ["[帳簿の数字]が", "正しくても"]), (6, 1, 2, ["最後は必ず"]), (6, 2, 3, ["[中身]を見てください。"])],
   [(0, 0, .5, ["He climbed a stack", "of [barrels]"]), (0, .5, 1, ["and one was", "[way too light]"]), (0, 1, 2, ["It was [empty]"]), (1, 0, .5, ["Someone had stolen"]), (1, .5, 1, ["the [maple syrup]"]), (2, 0, .55, ["About [3,000 tons]", "vanished"]), (2, .55, 2, ["from a warehouse", "in [Canada]"]), (2, 2, 3, ["worth", "[18 million dollars]"]), (3, 0, 1, ["The thieves", "[drained] the barrels"]), (3, 1, 2, ["filled them", "with [water]"]), (3, 2, 3, ["and [put them back]"]),
    (4, 0, 1, ["They looked", "[exactly the same]"]), (4, 1, 2, ["so for [months]"]), (4, 2, 3, ["[nobody noticed]"]), (5, 0, 1, ["What caught them?"]), (5, 1, 2, ["A [once a year]", "inventory check"]), (6, 0, .5, ["The numbers can", "look [perfect]"]), (6, .5, 1, ["Always check", "[what's inside.]"])])
def title(im, t): k = 1 + .025 * math.sin(t * 7); text(im, (540, 160), L("15億円の中身が", "$18M OF THIS"), L(132, 140), k); text(im, (540, 325), L("[消えた倉庫!?]", "[VANISHED?!]"), L(142, 160), k)
def draw(im, t):
    t = fidx(t) / T["fps"]; c = EV["cut"]; q = lambda a, d=.2: pop(t, a, d); w = 1 + .06 * math.sin(t * 22); rate = L("※当時のレートでの目安", "*C$18.7M, per Canadian reports")
    if t < c[1] or t >= EV["drop"]:
        if t < EV["emp"] - .1 or t >= EV["drop"]:
            title(im, t)
            if EV["gra"] < t < c[1]: shout(im, (215, 620), L("グラッ!!", "WOBBLE!"), L(120, 112), q(EV["gra"]) * w, 12)
        else: shout(im, (540, 130), L("軽すぎる!?", "TOO LIGHT?!"), L(130, 140), q(EV["emp"]) * w, 5); shout(im, (540, 1430), L("空っぽ!!", "EMPTY!!"), 150, q(EV["emp"] + .15) * w, -5, "#FFE03A", "#2B1F4F")
        note(im, rate)
    elif t < c[2]:
        if t < EV["nan"]: b = at("c", t); bubble(im, (540, 480), L("アレがない…!", "Where is it?!"), L(90, 96), q(c[1] + .1), (b[0], b[1] - 10)); tag(im, (540, 150), L("盗まれたのは…?", "WHAT WAS STOLEN?"), L(100, 84), q(c[1] + .02), "#1A1420", YE)
        else: shout(im, (540, 230), L("シロップ!?", "MAPLE SYRUP!!"), L(200, 165), q(EV["nan"]) * w, 5, "#D9661A")
    elif t < c[3]:
        k = ease_(t, EV["ton"], max(.6, c[3] - EV["ton"] - .9)); tag(im, (540, 130), L("カナダの倉庫", "CANADA"), 90, q(c[2] + .05), "#E0263C")
        if t > EV["ton"]: shout(im, (540, 330), L(f"-{int(3000 * k + .5):,}トン", f"-{int(3000 * k + .5):,} TONS"), L(170, 170), q(EV["ton"]) * w, 4)
        if t > EV["yen"]: tag(im, (540, 520), L("約15億円分!", "ABOUT $18 MILLION!"), L(100, 86), q(EV["yen"]) * w, "#FFFFFF", "#E0263C")
        note(im, rate)
    elif t < c[4]:
        if t < EV["bac"] - .1:
            shout(im, (540, 210), L("チュルルル〜", "SLUUURP!"), L(150, 190), q(c[3] + .1) * w, 5, "#D9822B")
            if t > EV["wat"]: shout(im, (300, 1080), L("ジャバッ!!", "SPLASH!!"), L(140, 150), q(EV["wat"] + .05) * w, 7, "#2E8BE8")
        else: b = at("t", t); shout(im, (540, 210), L("しれっ…", "ACT NATURAL..."), L(190, 145), q(EV["bac"]), -4, "#FFE03A", "#2B1F4F"); bubble(im, (b[0], 560), L("ボク、水です…", "I'm just water..."), L(74, 74), q(EV["bac"] + .35), (b[0], b[1] + 10))
    elif t < c[5]:
        if t < EV["mon"]: tag(im, (540, 150), L("見分けがつかない!", "SPOT THE FAKE!"), L(100, 100), q(c[4] + .05), "#1A1420", YE)
        else: shout(im, (540, 210), L("何か月も…", "FOR MONTHS..."), L(170, 160), q(EV["mon"]), -3, "#3A6FD8")
        g = at("g", t); a = at("w", t); bubble(im, (g[0], 640), L("異常なし♪", "All good!"), 74, q(c[4] + .3), (min(1040, max(40, g[0])), g[1]))
        if t > EV["nob"]: shout(im, (a[0], a[1] - 60), L("ドキドキ", "GULP"), 90, q(EV["nob"]) * w, 6)
    elif t < c[6]:
        if t < EV["chk"]: tag(im, (540, 150), L("年に一度の点検", "ONCE-A-YEAR CHECK"), L(104, 84), q(EV["yr"] - .1), "#1F9D5B"); b = at("t", t); shout(im, (b[0] - 60, 620), L("コンコン", "KNOCK KNOCK"), L(110, 96), q(c[5] + .45) * w, 8, "#FF7A00")
        else: shout(im, (540, 250), L("見つけた!!", "BUSTED!!"), L(200, 220), q(EV["chk"]) * w, 5)
    else:
        if t < EV["look"]:
            l = at("l", t); shout(im, (540, 230), L("数字はカンペキ!", "LOOKS PERFECT!"), L(136, 160), q(c[6] + .1), 4, "#1FBF5B"); shout(im, (l[0], l[1]), "OK!", 150, q(c[6] + .3), 10, "#E0263C")
        else: shout(im, (540, 230), L("中身は水!!", "IT'S WATER!!"), L(190, 185), q(EV["look"]) * w, 5, "#2E8BE8")
MUSIC = ([(62, 65, 69, 74), (60, 64, 67, 72), (58, 62, 65, 70), (57, 61, 64, 69)], [0, None, 2, None, 1, 3, None, 2], 0)     # しのび足風
def s_slurp(t, d, g=.3): n = int(d * R); q = np.arange(n) / R; add(sfx, t, np.sin(2 * np.pi * np.cumsum(260 + 240 * q / d + 90 * np.sin(2 * np.pi * 17 * q)) / R) * .6 * np.sin(np.pi * q / d) ** .5, g)
def s_water(t, d, g=.4):
    n = int(d * R); z = np.convolve(rng.standard_normal(n), np.ones(10) / 10, "same") * 1.6; add(sfx, t, z * np.sin(np.pi * np.arange(n) / n) ** .5, g); [s_pop(t + d * k / 9, 500 + 90 * (k * 5 % 7), g * .35) for k in range(9)]
def s_knock(t, g=.6): [add(sfx, t + k * .16, tone(310, .2, .035, ((1, 1), (2.3, .6), (3.9, .3))), g) for k in (0, 1)]
def sound():
    c, e = EV["cut"], EV; s_boing(e["gra"], 230, .45); s_boom(e["gra"], .8); [s_boing(e["gra"] + .45 + k * .42, 260 - 15 * k, .22) for k in range(int((e["emp"] - e["gra"] - .6) / .42))]; s_whoosh(e["emp"] - .2, .4, .3); s_boom(e["emp"], .9); add(sfx, e["emp"] + .1, tone(196, 1.2, .4, BELL), .3)
    s_whoosh(c[1] - .05, .3, .3); s_sad(c[1] + .1, .16); s_boom(e["nan"], 1); s_tada(e["nan"] + .1, .15); d = max(.6, c[3] - e["ton"] - .9); [(s_whoosh(e["ton"] + d * k / 12, .22, .3), s_pop(e["ton"] + d * k / 12, 700 - 35 * k, .14)) for k in range(12)]; s_boom(e["yen"], .9)
    s_slurp(c[3] + .1, max(.5, e["wat"] - c[3] - .15), .35); s_water(e["wat"], max(.5, e["bac"] - e["wat"] - .1), .45); s_whoosh(e["bac"] - .1, .4, .4); s_thud(e["bac"] + .45, .7); s_boing(e["bac"] + .5, 200, .2)
    [add(sfx, c[4] + .15 + k * .3, tone((1319, 1568, 1760, 1568)[k % 4], .2, .09), .14) for k in range(int((e["nob"] - c[4] - .2) / .3))]; [s_thud(e["nob"] + k * .3, .55) for k in range(3) if e["nob"] + k * .3 < c[5] - .1]
    s_whoosh(c[5], .3, .25); s_knock(c[5] + .45); s_knock(c[5] + .95 if e["chk"] - c[5] > 1.4 else e["chk"] - .35, .7); s_boom(e["chk"], 1); s_ok(e["chk"] + .1, .2)
    s_ok(c[6] + .3, .2); s_thud(c[6] + .3, .5); s_whoosh(e["las"] - .1, .35, .25); s_boom(e["look"], 1); s_water(e["look"], .8, .5); s_boing(e["look"] + .2, 420, .25); s_tada(e["look"] + .15, .12); s_whoosh(e["drop"] - .05, .5, .3)
def gate(tt): e, c = EV, EV["cut"]; return gates(tt, (0, .35, 0), (e["emp"] - .15, e["emp"] + .5, 0), (e["nan"] - .15, e["nan"], 0), (e["nob"], c[5], .15), (e["chk"] - .25, e["chk"], 0), (e["look"] - .2, e["look"], 0))
