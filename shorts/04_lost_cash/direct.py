ACC = "#FFD21F"; RED = "#E8352B"
Q = lambda n, e=0: SHOTS[n]["t"][e]
C0, M1, M2, A4, B4, M6, SLIP = Q("pile"), Q("tear"), Q("koban"), Q("get"), Q("city"), Q("hug"), END - .75
CAPS = J([["東京で、[落とし物]として\n届けられた現金", "1年で、およそ[45億円]"], ["このお札も、[そのひとつ]", "道で、ひとりぼっち…"], ["拾われて、[交番]へ", "ここで[持ち主]を待ちます"], ["およそ[7割]は、持ち主のもとへ"], ["[3か月]たっても現れないと", "[拾った人]のものになることも", "受け取られなければ[東京都]へ"], ["持ち主が見つかれば", "拾った人は、[お礼]をもらえます"], ["正直が、ちゃんと\n[報われる仕組み]", "だから今日も、お金は\n[持ち主へ]帰ります"]],
    [["In one year,\npeople in [Tokyo] turned in", "about [$28 million]\nin lost cash"], ["This little bill\nis part of it", "Dropped, and [all alone]"], ["Someone picks it up", "and takes it to [the police]"], ["About [70%] went back\nto its owners"], ["No owner in [3 months]?", "The [finder] can often keep it", "Unclaimed? [The city] gets it"], ["If the owner is found", "the finder can claim\na [reward]"], ["Honesty works better\nwhen the system [rewards] it", "[Welcome home,]\nlittle bill"]])
def CY(t): return 1600 if S[1] <= t < S[3] else 1500
TOP = [(0, 0), (X, 0), (X, 880), (0, 980)]; BOT = [(0, 1000), (X, 900), (X, Y), (0, Y)]; T2 = [(0, 0), (X, 0), (X, 900), (0, 800)]; B2 = [(0, 820), (X, 920), (X, Y), (0, Y)]
def page(im, t):
    if t < C0: panel(im, t, "fall", FULL, "fall" if t < 1 else "focus", -1)
    elif t < S[1]: panel(im, t, "pile", FULL, "focus", C0)
    elif t < S[2]: panel(im, t, "walk", TOP, "sky", S[1], "left"); panel(im, t, "tear", BOT, "gloom", M1, "right")
    elif t < S[3]: panel(im, t, "pick", T2, "sky", S[2], "right"); panel(im, t, "koban", B2, "toneup", M2, "slam")
    elif t < S[4]: panel(im, t, "seven", FULL, "toneup", S[3])
    elif t < S[5]: panel(im, t, "wait", [(0, 0), (X, 0), (X, 590), (0, 640)], "tone", S[4], "left"); panel(im, t, "get", [(0, 662), (540, 635), (500, Y), (0, Y)], "focus", A4, "up"); panel(im, t, "city", [(562, 633), (X, 610), (X, Y), (522, Y)], "gloom", B4, "right")
    elif t < S[6]: panel(im, t, "gift", FULL, "toneup", S[5])
    elif t < M6: panel(im, t, "trio", FULL, "focusacc", S[6])
    else: panel(im, t, "hug", FULL, "acc", M6)
def draw(im, t):
    word(im, t, (300, 560), J("ポトッ", "PLOP!"), 200, 1.0, C0, rot=12, shake=4)
    word(im, t, (540, 250), J("落とし物の現金", "LOST CASH"), J(118, 200), 0, C0, kind="big", fg=WH, mode="")
    word(im, t, (540, 330), J("45億円!!", "$28M!!"), J(230, 330), C0 + J(.75, .75), S[1], fg=ACC, kind="big", rot=-4, st=.1, shake=4)
    word(im, t, (850, 250), J("ヒュ〜", "whoosh..."), 110, S[1] + .4, S[2], rot=-10, mode="pop"); word(im, t, (890, 1120), J("ぽつん…", "ALONE..."), 120, M1 + .2, S[2], rot=-8, mode="pop")
    word(im, t, (850, 210), J("ひょいっ", "GOTCHA!"), 120, S[2] + .5, S[3], rot=-10, mode="pop"); word(im, t, (200, 1010), J("ガラッ!", "SLIDE!"), 140, M2, S[3], rot=10, shake=3)
    word(im, t, (540, 330), J("約7割", "ABOUT 70%"), J(270, 230), S[3] + .55, S[4], fg=ACC, kind="big", rot=-4, shake=3); word(im, t, (540, 1240), J("帰ってきた!", "WE'RE BACK!"), 120, S[3] + 1.2, S[4], rot=4, mode="pop")
    word(im, t, (900, 300), J("3か月", "3\nMONTHS"), J(130, 150), S[4] + .3, S[5], fg=ACC, kind="big", rot=6); word(im, t, (170, 300), J("シーン…", "..."), J(100, 190), S[4] + .9, S[5], rot=-6, mode="pop")
    word(im, t, (260, 790), J("やった!", "YES!"), 120, A4 + .2, S[5], fg=ACC, rot=-8, shake=3); word(im, t, (820, 730), J("パクッ", "GULP!"), 130, B4 + .85, S[5], rot=8, shake=3); label(im, t, (820, 1330), J("東京都", "THE CITY"), 52, B4 + .2, S[5])
    word(im, t, (540, 300), J("お礼 5〜20%", "REWARD 5-20%"), J(150, 190), S[5] + .75, S[6], fg=ACC, kind="big", rot=-3)
    bubble(im, t, (310, 560), J("ありがとう!", "Thank you!"), 62, S[5] + .3, S[6], tail=(330, 800)) if S[5] <= t < S[6] else None
    word(im, t, (540, 330), J("正直＝得!", "HONESTY\nPAYS!"), J(210, 230), S[6] + .3, M6, fg=RED, kind="big", rot=-5, shake=3)
    bubble(im, t, (540, 330), J("おかえり!", "Welcome home!"), J(120, 96), M6 + .2, SLIP, burst=True)
    word(im, t, (800, 380), J("つるっ", "OOPS!"), 200, SLIP + .05, 99, rot=-12, shake=5)
    if C0 <= t < S[1]: note(im, J("※2025年に警視庁へ届けられた現金", "2025, Tokyo police. Converted at about 161 yen per dollar."))
    if S[3] <= t < S[4]: note(im, J("※2025年に処理された現金の額で計算（警視庁）", "Share of cash processed in 2025, by value"))
    if S[4] <= t < S[6]: note(im, J("※期限内の届け出など、条件があります", "Conditions apply (Japan's Lost Property Act)"))
def SHAKE(): return [(1.0, .3, 16), (C0 + .75, .4, 20), (M2, .25, 12), (S[3] + .55, .3, 16), (S[6] + .3, .3, 14), (M6, .25, 10)]
def FLASH(): return [(C0, WH), (S[3], WH), (M6, WH)]
def MUTE(): return [(0, 1.5), (S[1] - .4, S[1]), (SLIP, END)]
def sound():
    F.fall(0); F.whoosh(.35, .7, .65); F.drop(1.0, 1.3); F.don(1.02, .5); F.don(C0, .7); [F.page(C0 + .05 * k, .25) for k in range(12)]; F.dodon(C0 + .75, 1.2)
    t = S[1]
    while t < S[3] - .3: F.heart(t, .8); t += 1
    F.wind(S[1], 2.2, .35); [F.step(S[1] + .35 * k, .3) for k in range(int((M1 - S[1]) / .35))]; F.sad(M1 + .1)
    F.pop(S[2] + .5, .5); F.rattle(M2 - .38, .9); F.spark(M2 + .4, .12)
    [F.pop(S[3] + .55 + .07 * k, .3, 420 + 60 * k) for k in range(7)]; F.don(S[3] + .55, .8); F.fan(S[3] + 1.1, .16)
    [F.pen(S[4] + .25 * k, .04, .8) for k in range(5)]; F.whoosh(A4 - .1); F.coin(A4 + .2); F.whoosh(B4 - .1); F.pop(B4 + .85, .7, 220); F.boing(B4 + 1.0, .3)
    F.whoosh(S[5] + .6); F.coin(S[5] + 1.0); F.spark(S[5] + 1.1); F.dodon(S[6] + .3); F.fan(M6, .22); F.spark(M6 + .3)
    F.boing(SLIP, .5); F.whoosh(SLIP + .1, .8, .6)
def bgm(b):
    am = [(57, 60, 64, 67), (53, 57, 60, 64), (55, 59, 62, 65), (52, 56, 59, 64)]; C = [(60, 64, 67, 71), (57, 60, 64, 67), (53, 57, 60, 64), (55, 59, 62, 67)]
    groove(b, 1.5, S[1], am, kick="x.....x.x.......", snare="", hat="x.x.x.x.x.x.x.x.", arp="0...2...1...3...")
    groove(b, S[1], S[3], am, kick="", snare="", hat="", bass="x...............", arp="0...1...2...1...", inst="box", pad=.05)
    groove(b, S[3], S[4], C, inst="mar", pad=.03); groove(b, S[4], S[5], am, snare="....x.......x...", hat="x...x...x...x...", arp="0..1..2...1.2...", inst="sq")
    groove(b, S[5], SLIP, C, inst="mar", pad=.04, hat="xxx.xxx.xxx.xxx.", lead=[76, 0, 0, 79, 0, 0, 84, 0, 83, 0, 79, 0, 0, 0, 0, 0, 72, 0, 0, 76, 0, 0, 79, 0, 76, 0, 0, 0, 0, 0, 0, 0])
