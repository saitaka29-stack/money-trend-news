ACC = "#FF9CC2"; HOT = "#FF4F93"
Q = lambda n, e=0: SHOTS[n]["t"][e]
C0, M1, M3, M4, M6 = Q("letter"), Q("book"), Q("that"), Q("give"), Q("worry")
CAPS = J([[("バレンタインの[お返し]", 10), ("実は、[1通の不満]から\n始まったと言われています", 24)], ["[1970年代]、少女雑誌に", "こんな投稿がのりました"], [""], [("それを読んだ、福岡の\n[お菓子屋の社長]", 18), ("", 5)], [("[3月14日]に", 9), "マシュマロで[お返しする日]を\n考えました"], ["そこへ、[飴の業界]も動いて", "[ホワイトデー]は全国へ"], ["不満は、[新しい市場]の入口", "だから今年も、みんな\n[お返し]に悩みます"]],
    [["Japan has a [second]\nValentine's Day", "They say it started\nwith [one complaint]"], ["In the [1970s], a reader", "wrote to a girls' [magazine]"], [""], [("The president of a\n[candy shop] read it...", 38), ("", 10)], ["He came up with a day for\nmen to give [marshmallows]", ("on [March 14th]", 16)], ["The [candy industry] joined in", "and [White Day] spread\nacross Japan"], ["A complaint can be the start\nof a [new market]", "So every March,\n[the panic] begins"]])
def CY(t): return 1610 if S[1] <= t < S[2] else 1500
TOP = [(0, 0), (X, 0), (X, 980), (0, 880)]; BOT = [(0, 900), (X, 1000), (X, Y), (0, Y)]
def page(im, t):
    if t < C0: panel(im, t, "boy", FULL, "acc" if t < 1 else "focus", -1)
    elif t < S[1]: panel(im, t, "letter", FULL, "focus", C0)
    elif t < S[2]: panel(im, t, "write", TOP, "tone", S[1], "left"); panel(im, t, "book", BOT, "acc", M1, "right")
    elif t < S[3]: panel(im, t, "shout", FULL, "focus", S[2])
    elif t < M3: panel(im, t, "read", FULL, "tone", S[3])
    elif t < S[4]: panel(im, t, "that", FULL, "focusdark", M3)
    elif t < M4: panel(im, t, "cal", FULL, "toneup", S[4])
    elif t < S[5]: panel(im, t, "give", FULL, "acc", M4)
    elif t < S[6]: panel(im, t, "army", FULL, "focusacc", S[5])
    elif t < M6: panel(im, t, "door", FULL, "focus", S[6])
    else: panel(im, t, "worry", FULL, "gloom", M6)
def draw(im, t):
    if t < 1: bubble(im, t, (540, 330), J("チョコもらった!", "Chocolate!!"), 92, -.3, 1)
    word(im, t, (540, 330), J("お返しは!?", "YOU OWE\nHER ONE!!"), J(210, 230), 1.0, C0, fg=HOT, kind="big", rot=-5, shake=4); word(im, t, (900, 1230), J("ガーン", "GASP!"), J(170, 190), 1.15, C0, rot=-12, shake=4)
    word(im, t, (540, 330), J("1通の不満", "ONE\nCOMPLAINT"), J(210, 240), C0 + .35, S[1], fg=ACC, kind="big", rot=-4, shake=2); word(im, t, (850, 640), J("プンプン", "GRRR!"), 110, C0 + .7, S[1], rot=-10, mode="pop", shake=3)
    word(im, t, (200, 140), J("1970年代", "1970s"), J(110, 170), S[1] + .2, S[2], fg=ACC, kind="big", rot=-5); word(im, t, (890, 250), J("カキカキ", "SCRIBBLE"), 100, S[1] + .3, S[2], rot=10, mode="pop", shake=4); word(im, t, (880, 1090), J("ドン!", "TA-DA!"), 120, M1 + .4, S[2], rot=8)
    if S[2] <= t < S[3]:
        if JA: word(im, t, (540, 330), "不公平!!", 260, S[2] + D[2] * .55, S[3], fg=HOT, kind="big", rot=-5, shake=7); bubble(im, t, (540, 1480), "お返しがないのは…", 82, S[2] + .05, S[3])
        else: word(im, t, (540, 330), "NOT FAIR!!", 320, S[2] + D[2] * .66, S[3], fg=HOT, kind="big", rot=-5, shake=7); bubble(im, t, (540, 1480), "Boys never give\nanything back!", 78, S[2] + .05, S[3])
    word(im, t, (850, 420), J("ペラ…", "FLIP..."), 120, S[3] + .4, M3, rot=-8, mode="pop")
    word(im, t, (540, 360), J("これだ!!", "THAT'S IT!!"), J(280, 320), M3 + .1, S[4], fg=ACC, kind="big", rot=-6, shake=6)
    word(im, t, (540, 210), J("お返しの日!", "GIVE-BACK DAY!"), J(150, 210), S[4] + .4, M4, fg=HOT, kind="big", rot=-3); word(im, t, (540, 330), J("はいっ", "HERE!"), J(190, 230), M4 + .3, S[5], rot=-8, mode="pop")
    word(im, t, (540, J(310, 235)), J("全国へ!!", "ALL OVER\nJAPAN!!"), J(250, 190), Q("army") + D[5] * .5, S[6], fg=HOT, kind="big", rot=-5, shake=3)
    word(im, t, (540, 250), J("不満＝入口", "COMPLAINT =\nOPPORTUNITY"), J(180, 180), S[6] + .6, M6, fg=ACC, kind="big", rot=-3); word(im, t, (890, 640), J("ギィ…", "CREAK"), 120, S[6] + .4, M6, rot=8, mode="pop")
    word(im, t, (540, 250), J("何にしよう…!?", "WHAT DO I\nGET HER?!"), J(150, 210), M6 + .15, 99, fg=HOT, kind="big", rot=-4, shake=5); word(im, t, (J(140, 190), J(450, 520)), J("ざわ…", "PANIC!"), J(130, 130), M6 + .5, 99, rot=-10, mode="pop", shake=4); word(im, t, (J(940, 900), J(470, 560)), J("ざわ…", "HELP!"), J(130, 130), M6 + .8, 99, rot=10, mode="pop", shake=4)
    if C0 <= t < S[1] or S[5] <= t < S[6]: note(im, J("※福岡の石村萬盛堂の説。飴の業界団体が広めた説もあります", "One origin story: Ishimura Manseido, Fukuoka.\nOthers credit the candy industry."))
def SHAKE(): return [(1.0, .35, 20), (C0 + .35, .3, 14), (S[2], .3, 14), (S[2] + D[2] * J(.55, .66), .45, 24), (M3 + .1, .45, 22), (S[4] + .25, .25, 14), (S[5] + .4, .8, 8), (M6 + .15, .3, 12)]
def FLASH(): return [(1.0, WH), (S[2], WH), (M3, WH), (S[5], WH)]
def MUTE(): return [(.95, 1.5), (S[2] - .25, S[2]), (M3 - .4, S[4])]
def sound():
    F.spark(.05, .2); F.spark(.5, .14); F.gaan(1.0, .34); F.don(1.0, 1.0); F.whoosh(C0 - .15); F.dodon(C0 + .35); t = C0
    while t < S[1]: F.step(t, .4); t += .25
    F.pen(S[1] + .1, M1 - S[1], .4); F.whoosh(M1 - .1); F.don(M1 + .4, .7); F.don(S[2], .7); F.thunder(S[2] + D[2] * J(.55, .66), .8)
    F.page(S[3] + .4); F.page(S[3] + 1.2); F.thunder(M3 + .1, 1.0); F.spark(M3 + .35, .22)
    F.whoosh(S[4]); F.stamp(S[4] + .25, 1.0); F.fan(S[4] + .5, .16); [F.pop(S[4] + .5 * k, .25, 380) for k in range(2, 5)]; F.pop(M4 + .3, .5); F.spark(M4 + .5)
    [F.pop(S[5] + .6 + .1 * k, .4, 400 + 70 * k) for k in range(6)]; F.dodon(S[5] + D[5] * .5); F.fan(S[5] + D[5] * .5 + .2, .18)
    F.stop(S[6] + .3, .15); F.don(S[6] + .6, .7); F.spark(S[6] + .8); F.gaan(M6 + .1, .28); F.don(M6 + .15); [F.boing(M6 + .5 + .3 * k, .22) for k in range(2)]
def bgm(b):
    sh = [(65, 69, 72, 76), (67, 71, 74, 77), (64, 67, 71, 74), (69, 72, 76, 79)]; rk = [(57, 60, 64, 69), (53, 57, 60, 65), (55, 59, 62, 67), (52, 56, 59, 64)]; hp = [(60, 64, 67, 72), (55, 59, 62, 67), (57, 60, 64, 69), (53, 57, 60, 65)]
    groove(b, 0, 1, sh, kick="", snare="", hat="", bass="", arp="0123012301230123", inst="box", pad=.05)
    groove(b, 1.5, S[1], rk, inst="gtr", arp="0.00.0.00.0.0.0.", snare="....x.......x.x."); groove(b, S[1], S[2], rk, kick="x.......x.......", snare="", arp="0...1...2...3...", inst="sq")
    groove(b, S[2], S[3], rk, inst="gtr", arp="0000.000.000.000", kick="x.x.x.x.x.x.x.x."); groove(b, S[3], M3, rk, kick="", snare="", hat="x...x...x...x...", bass="x.......x.......", arp="0.1.2.1.0.1.2.1.", inst="mar")
    groove(b, S[4], S[6], hp, inst="mar", hat="xxx.xxx.xxx.xxx.", pad=.03, lead=[76, 0, 79, 0, 84, 0, 0, 0, 83, 0, 79, 0, 74, 0, 0, 0, 76, 0, 72, 0, 81, 0, 0, 0, 77, 0, 76, 0, 74, 0, 72, 0])
    groove(b, S[6], M6, sh, inst="box", pad=.05, snare="....x.......x..."); groove(b, M6, END, rk, inst="gtr", arp="0.00.0.00.0.0.0.")
