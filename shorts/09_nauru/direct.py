ACC = "#FFD21F"; HOT = "#E8352B"
Q = lambda n, e=0: SHOTS[n]["t"][e]
C0, M1, A3, A4, M6, SLIP = Q("rich"), Q("heap"), Q("wealth"), S[3] + D[3] * J(.45, .52), Q("grow"), END - .75; TR = M1 + max(.6, S[2] - M1) * .62
CAPS = J([["[鳥のフン]で、\n大金持ちになった島があります"], ["南の島、[ナウル]", "フンが、長い年月をかけて", "[肥料の原料]になった、\nと言われています"], ["掘って売ると、[大もうけ]", "国の貯金は、1人あたり\n[100万豪ドル]超え"], ["でも、[掘れば、減る]", "やがて、ほとんど\n[掘り尽くします]"], ["頼みの貯金も、[ずさんな投資]で\n消えていきました"], ["残ったのは、\n[穴だらけの大地]"], ["宝は、[使えば無くなる]", "だから、あるうちに\n[次の稼ぎ方]を育てるんです"]],
    [["One island got rich\non [bird poop]"], ["Meet [Nauru],\nin the Pacific", "Over ages, the droppings\nare said to have turned", "into [phosphate],\nused to make fertilizer"], ["They dug it up, sold it,\nand [got rich]", "The national fund topped\n[A$1 million per person]"], ["But every scoop\nleft [less behind]", "Soon, it was\n[almost all gone]"], ["And the savings?", "Lost to\n[bad investments]"], ["What was left was\nland [full of holes]"], ["Treasure [runs out]\nwhen you spend it", "So while you still have it,\nbuild your [next income]"]])
def CY(t): return 1640 if M1 <= t < S[2] or A3 <= t < S[3] else 1500
TOP = [(0, 0), (X, 0), (X, 880), (0, 980)]; BOT = [(0, 1000), (X, 900), (X, Y), (0, Y)]; T2 = [(0, 0), (X, 0), (X, 900), (0, 800)]; B2 = [(0, 820), (X, 920), (X, Y), (0, Y)]
def page(im, t):
    if t < C0: panel(im, t, "plop", FULL, "sky", -1)
    elif t < S[1]: panel(im, t, "rich", FULL, "focusacc", C0)
    elif t < S[2]: cut(im, t, "intro", TOP, "sky", S[1], M1, 440); panel(im, t, "heap", BOT, "tone" if t < TR else "acc", M1, "right")
    elif t < S[3]: cut(im, t, "dig", T2, "focus", S[2], A3, 520); panel(im, t, "wealth", B2, "focusacc", A3, "up")
    elif t < S[4]: panel(im, t, "shrink", FULL, "focus" if t < A4 else "gloom", S[3])
    elif t < S[5]: panel(im, t, "pig", FULL, "gloom", S[4])
    elif t < S[6]: panel(im, t, "bare", FULL, "gloom", S[5])
    elif t < M6: panel(im, t, "last", FULL, "toneup", S[6])
    else: panel(im, t, "grow", FULL, "focusacc", M6)
def draw(im, t):
    word(im, t, (540, 210), J("鳥のフンで…", "BIRD POOP..."), J(160, 220), -.2, C0, fg=WH, kind="big", rot=-4); word(im, t, (800, 640), J("ポトッ", "PLOP!"), J(190, 230), .6, C0, rot=-10, shake=6)
    word(im, t, (540, 260), J("大金持ち!!", "SUPER RICH!!"), J(220, 240), C0 + .02, S[1], fg=ACC, kind="big", rot=-4, shake=4); word(im, t, (800, 560), J("ジャラジャラ", "KA-CHING!"), J(110, 140), C0 + .4, S[1], rot=8, shake=5)
    word(im, t, (400, 290 if t < M1 else 150), J("ナウル", "NAURU"), J(200, 250), S[1] + .2, S[2], fg=ACC, kind="big", rot=-4)
    word(im, t, (540, 1050), J("長〜い年月…", "AGES LATER..."), J(120, 150), M1 + .25, TR, rot=-4, mode="pop"); word(im, t, (540, 1010), J("肥料に変身!!", "FERTILIZER!!"), J(130, 170), TR + .05, S[2], fg=WH, kind="big", rot=-3, shake=2)
    word(im, t, (300, 300 if t < A3 else 130), J("ザクッ!\nザクッ!", "DIG!\nDIG!"), J(140, 170) if t < A3 else 110, S[2] + .1, S[3], rot=-8, shake=5)
    word(im, t, (540, 1000), J("1人100万豪ドル超!!", "A$1,000,000+ EACH!!"), J(96, 140), A3 + .15, S[3], fg=ACC, kind="big", rot=-3, shake=2)
    word(im, t, (540, 280), J("掘れば減る!", "SHRINKING!"), J(180, 250), S[3] + .1, A4, fg=WH, kind="big", rot=-4, shake=3); word(im, t, (850, 560), J("ガリッ", "CRUNCH"), 140, S[3] + .5, S[4], rot=10, shake=6); word(im, t, (540, 280), J("スッカラカン", "ALL GONE"), J(170, 280), A4 + .15, S[4], fg=ACC, kind="big", rot=-4)
    word(im, t, (540, 270), J("投資、失敗…", "BAD BETS..."), J(180, 250), S[4] + .3, S[5], fg=WH, kind="big", rot=-4); word(im, t, (210, 560), J("パタ\nパタ", "FLAP\nFLAP"), 110, S[4] + .5, S[5], rot=-10, mode="pop"); word(im, t, (890, 720), J("ピシッ!", "CRACK!"), 130, S[4] + .8, S[5], rot=8, shake=5)
    word(im, t, (300, 330), J("ヒュ〜…", "whoosh..."), 150, S[5] + .2, S[6], rot=-8, mode="pop")
    word(im, t, (540, 290), J("最後の1枚…", "LAST COIN..."), J(170, 220), S[6] + .15, M6, fg=WH, kind="big", rot=-4)
    word(im, t, (540, 250), J("次を育てる!!", "GROW THE NEXT!"), J(170, 200), M6 + .15, SLIP, fg=HOT, kind="big", rot=-4, shake=2); word(im, t, (300, 560), J("ポトッ", "PLOP!"), J(190, 230), SLIP + .38, 99, rot=-10, shake=6)
    if A3 <= t < S[3]: note(im, J("", "")) if 0 else None
    if S[4] <= t < S[5]: note(im, J("※貯金は1990年代初めがピーク（IMFの報告書）", "Fund peaked in the early 1990s (IMF report)"))
def SHAKE(): return [(.6, .3, 18), (C0, .4, 16), (TR, .2, 10)] + [(S[2] + .25 + .5 * k, .15, 9) for k in range(int((A3 - S[2]) * 2))] + [(A3, .3, 14)] + [(S[3] + .5 * k, .18, 12) for k in range(int((S[4] - S[3]) * 2))] + [(S[4] + .8, .25, 16), (M6 + .15, .3, 14), (SLIP + .38, .3, 18)]
def FLASH(): return [(C0, WH), (TR, WH), (S[4], WH), (M6, WH)]
def MUTE(): return [(C0 - .25, C0), (A4 - .05, A4 + .4), (S[5], S[6]), (M6 - .3, M6), (SLIP, END)]
def shower(a, b, g=.09): 
    r = np.random.default_rng(5); t = a
    while t < b: add(sfx, t, tone(r.uniform(2200, 4200), .12, .035, BELL), g); t += r.uniform(.03, .07)
def bird(t, g=.14): [add(sfx, t + d, sweep(1500, 2300, .09, .06), g) for d in (0, .13)]
def bite(t, g=.6): add(sfx, t, nz(.2, 250, 5000) * env(int(.2 * R), .035) + sweep(170, 60, .2, .06), g)
def flap(a, b, g=.2):
    t = a
    while t < b: add(sfx, t, hump(nz(.07, 700, 4000)), g); t += .11
def sound():
    bird(0, .1); F.fall(.05, .55, .16); F.drop(.6, 1.2); F.boing(.62, .3); F.coin(C0, .35); F.dodon(C0, .9); shower(C0 + .05, S[1] - .1, .11); F.fan(C0 + .1, .16)
    bird(S[1] + .2); bird(S[1] + .9, .1); d = max(.6, S[2] - M1); [F.drop(M1 + .06 + i * d * .5 / 15 + .14, .35) for i in range(15)]; F.whoosh(TR - .15); F.don(TR, .6); F.spark(TR + .05, .22); [F.pop(TR + .25 + .12 * k, .25, 500 + 120 * k) for k in range(3)]
    for k in range(int((A3 - S[2]) * 2)): bite(S[2] + .25 + .5 * k, .6); F.coin(S[2] + .33 + .5 * k, .2)
    F.dodon(A3 + .05); shower(A3, S[3], .12); F.fan(A3 + .3, .14)
    for k in range(int((S[4] - S[3]) * 2)): bite(S[3] + .5 * k, .8 - .05 * k)
    F.stop(A4, .35); F.sad(A4 + .5, .2); F.clang(S[4] + .8, .45); flap(S[4] + .2, S[5] - .2, .28); [F.coin(S[4] + .15 + .16 * k, .13) for k in range(10)]; F.sad(S[4] + 1.5, .18)
    F.wind(S[5] + .05, S[6] - S[5] + .2, .4); bird(S[5] + .7, .06); F.coin(S[6] + .1, .25); F.heart(S[6] + .5, .7); F.heart(S[6] + 1.1, .7)
    F.dodon(M6 + .1); F.spark(M6 + .2, .22); [F.coin(M6 + .5 + .125 * k, .15) for k in range(6)]; bird(SLIP - .3, .16); F.fall(SLIP, .36, .16); F.drop(SLIP + .38, 1.2); F.boing(SLIP + .4, .3)
def bgm(b):
    C = [(60, 64, 67, 72), (65, 69, 72, 77), (55, 59, 62, 67), (60, 64, 67, 72)]; m_ = [(57, 60, 64, 69), (53, 57, 60, 65), (52, 56, 59, 64), (57, 60, 64, 69)]; ISL = "x..x..x.x..x..x."
    U = [72, 0, 0, 76, 0, 0, 79, 0, 0, 81, 0, 79, 0, 76, 0, 0, 77, 0, 0, 81, 0, 0, 79, 0, 0, 76, 0, 74, 0, 72, 0, 0]
    groove(b, C0, S[1], C, kick="x...x...x...x...", hat=ISL, inst="mar", pad=.04, lead=U); groove(b, S[1], M1, C, kick="x.......x.......", snare="", hat=ISL, inst="mar", lead=U); groove(b, M1, S[2], C, hat=ISL, inst="box")
    groove(b, S[2], A3, m_, inst="sq", hat=ISL); groove(b, A3, S[3], C, inst="mar", hat="xxx.xxx.xxx.xxx.", pad=.05, lead=U, g=1.1); groove(b, S[3], S[4], m_, kick="x...x...x...x...", snare="", hat="", inst="sq", arp="0.0.1.1.2.2.1.1.")
    groove(b, S[4], S[5], m_, kick="", snare="", hat="", inst="box", pad=.06); groove(b, S[6], M6, m_, kick="x.......x.......", snare="", hat="", inst="box", pad=.03); groove(b, M6, SLIP, C, hat="xxx.xxx.xxx.xxx.", inst="mar", pad=.05, lead=U)
