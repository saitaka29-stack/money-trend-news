ACC = "#FFA46B"; RED = "#E8352B"
Q = lambda n, e=0: SHOTS[n]["t"][e]
M2, M3, M6 = Q("fac"), Q("last"), Q("sun"); C0 = round((S[0] + D[0] * J(.5, .45)) * 4) / 4
CAPS = J([["この[1セント玉]", ("作るのに、およそ[4セント]\nかかっていました", 18)], ["つまり、作れば作るほど[赤字]"], ["[材料]の銅や亜鉛", ("[工場の費用]が、上がったから", 16)], [("[2025年11月]、アメリカはついに", 24), "ふだん使う分の\n[製造をストップ]", ("[232年]の歴史でした", 15)], ["やめることで、年に", ("およそ[5600万ドル]の\n節約になるそうです", 24)], ["でも、お金としては[今も使えます]"], ["続けるほど損なら\n[やめるのも大事な決断]", "おつかれさま、1セント玉"]],
    [["This penny cost", "almost [four cents] to make"], ["The more they made,\nthe [more they lost]"], [("[Metal] and", 9), "[factory costs] kept going up"], [("In [November 2025]", 24), ("after [232 years]", 26), "the US [stopped] making them\nfor everyday use"], ["The Mint says that saves", "about [$56 million] a year"], ["But you can [still spend]\nthe ones you have"], ["If making more only loses more,\n[stopping] is a smart move", "Rest easy, little penny"]])
def CY(t): return 1610 if S[2] <= t < S[3] else 1500
TOP = [(0, 0), (X, 0), (X, 880), (0, 980)]; BOT = [(0, 1000), (X, 900), (X, Y), (0, Y)]
def page(im, t):
    if t < S[1]: panel(im, t, "press", FULL, "speed" if t < .7 else "tone" if t < C0 + .1 else "focus", -1)
    elif t < S[2]: panel(im, t, "loss", FULL, "gloom", S[1])
    elif t < S[3]: panel(im, t, "metal", TOP, "focus", S[2], "left"); panel(im, t, "fac", BOT, "tone", M2, "right")
    elif t < M3: panel(im, t, "stop", FULL, "tone", S[3], None)
    elif t < S[4]: panel(im, t, "last", FULL, "gloom", M3, None)
    elif t < S[5]: panel(im, t, "save", FULL, "toneup", S[4])
    elif t < S[6]: panel(im, t, "use", FULL, "focusacc", S[5])
    elif t < M6: panel(im, t, "lever", FULL, "focus", S[6])
    else: panel(im, t, "sun", FULL, "toneup", M6)
def draw(im, t):
    word(im, t, (230, 1080), J("ガシャン!", "KA-CHUNK!"), J(150, 180), 0, 1.1, rot=10, mode="", shake=6 if t < .8 else 0)
    if t < C0: word(im, t, (540, 230), J("作るほど赤字のお金", "MONEY THAT\nLOSES MONEY"), J(112, 200), 0, C0, kind="big", fg=ACC, mode="")
    word(im, t, (540, 330), J("原価 約4セント!!", "COSTS ~4¢ !!"), J(125, 250), C0 + .1, S[1], fg=ACC, kind="big", rot=-4, shake=4); word(im, t, (890, 640), J("えっ!?", "WHAT?!"), 150, C0 + .4, S[1], rot=10, mode="pop", shake=3)
    word(im, t, (540, 330), J("赤字!!", "LOSS!!"), J(300, 360), S[1] + D[1] * .55, S[2], fg=RED, kind="big", rot=-6, shake=5); word(im, t, (540, J(1345, 1310)), J("1枚で約−2.7セント", "ABOUT -2.7¢ EACH"), J(88, 130), S[1] + .3, S[2], kind="big", fg=WH) 
    word(im, t, (330, 170), J("銅", "COPPER"), J(150, 130), S[2] + .4, S[3], fg=ACC, kind="big"); word(im, t, (780, 170), J("亜鉛", "ZINC"), J(150, 130), S[2] + .65, S[3], fg=WH, kind="big"); word(im, t, (950, 1130), J("値上がり!", "UP! UP!"), J(120, 150), M2 + .3, S[3], fg=RED, rot=-10, shake=4); word(im, t, (190, 1100), J("モクモク", "PUFF"), 90, M2 + .4, S[3], rot=8, mode="pop")
    if S[3] <= t < M3: word(im, t, (540, 300), J("2025年11月", "NOVEMBER\n2025"), J(170, 230), S[3] + .1, M3, fg=WH, kind="big"); word(im, t, (840, 640), J("シーン…", "SILENCE..."), 130, S[3] + 1.2, M3, rot=-6, mode="pop")
    word(im, t, (540, 330), J("232年", "232 YEARS"), J(290, 290), M3 + .25, S[4], fg=ACC, kind="big", mode="pop")
    word(im, t, (540, 330), J("年 約5600万ドル", "$56M A YEAR"), J(130, 250), S[4] + D[4] * .4, S[5], fg=ACC, kind="big", rot=-4); word(im, t, (880, 640), J("節約!", "SAVED!"), 150, S[4] + D[4] * .7, S[5], rot=-8, mode="pop")
    word(im, t, (540, 310), J("まだ使える!!", "STILL MONEY!!"), J(170, 270), S[5] + .4, S[6], fg=RED, kind="big", rot=-5, shake=4)
    word(im, t, (540, 300), J("やめる決断", "KNOW WHEN\nTO STOP"), J(190, 230), S[6] + .75, M6, fg=ACC, kind="big", rot=-4, shake=2); word(im, t, (850, 640), J("ガチャン!", "CLUNK!"), 130, S[6] + .7, M6, rot=10, shake=3)
    bubble(im, t, (540, 320), J("ありがとう!", "Bye-bye!"), 120, M6 + .3, 99, tail=(560, 900))
    if C0 <= t < S[2]: note(im, J("※2024年度は1枚あたり約3.69セント（米造幣局）", "3.69 cents each in fiscal 2024 (US Mint)"))
    if S[3] <= t < S[4]: note(im, J("※コレクター向けは別です", "Collector versions excluded"))
def SHAKE(): return [(0, .3, 16), (.5, .3, 20), (C0 + .1, .35, 20), (S[1] + D[1] * .55, .35, 22), (M2 + .3, .3, 12), (S[5] + .4, .3, 14), (S[6] + .72, .3, 18)]
def FLASH(): return [(.5, WH), (S[1], WH), (S[5], WH)]
def MUTE(): return [(C0 - .15, C0 + .5), (S[3] - .02, S[4])]
def sound():
    F.clang(0, 1.0); F.clang(.5, 1.2); F.pop(.62, .5); F.coin(.7); F.don(C0 + .1, 1.1); F.gaan(C0 + .12, .22)
    [F.coin(S[1] + .13 * k + .15, .1) for k in range(10)]; F.sad(S[1] + .9, .2); F.dodon(S[1] + D[1] * .55 - .1)
    F.pop(S[2] + .4, .5); F.pop(S[2] + .65, .5, 600); F.whoosh(M2 - .1); F.boing(M2 + .3); F.stamp(M2 + .35, .6)
    F.stop(S[3] - .05, .7); F.step(S[3] + .9, .5); F.coin(S[3] + 1.0, .1)
    for k, m in enumerate((76, 74, 72, 67, 69, 64)):
        a = M3 + .25 + k * .5
        if a < S[4] - .2: add(sfx, a, tone(mid(m + 12), 1.5, .5, BELL), .16)
    [F.coin(S[4] + .1 * k, .08) for k in range(14)]; F.fan(S[4] + D[4] * .4 + .1, .18); F.spark(S[4] + D[4] * .7)
    F.whoosh(S[5]); F.dodon(S[5] + .3, 1.0); F.coin(S[5] + .6, .25); F.clang(S[6] + .7, 1.0); F.don(S[6] + .75, .8); F.spark(M6 + .3, .18); F.clang(END - .02, .3)
def bgm(b):
    am = [(57, 60, 64, 69), (57, 60, 64, 69), (53, 57, 60, 65), (52, 56, 59, 64)]; C = [(60, 64, 67, 72), (55, 59, 62, 67), (57, 60, 64, 69), (53, 57, 60, 65)]; ck = "x...x.x.x...x.x."
    groove(b, 1, S[1], am, clank=ck, arp="0...2...1...2...", inst="sq", snare=""); groove(b, S[1], S[3], am, clank=ck, arp="0.1.2.1.0.1.2.1.", inst="sq")
    groove(b, S[4], S[5], C, inst="mar", pad=.03); groove(b, S[5], M6, C, inst="gtr", arp="0.00.0.00.0.0.0.", hat="xxx.xxx.xxx.xxx.")
    groove(b, M6, END, C, kick="x.......x.......", snare="", inst="box", pad=.06, lead=[84, 0, 0, 0, 83, 0, 79, 0, 76, 0, 0, 0, 79, 0, 0, 0])
