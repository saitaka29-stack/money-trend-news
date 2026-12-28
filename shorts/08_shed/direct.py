ACC = "#FF8A72"; HOT = "#E8352B"; GOLD = "#FFD21F"
Q = lambda n, e=0: SHOTS[n]["t"][e]
C0, M1, A3, A5, M6, SLIP = Q("real"), Q("disg"), Q("climb"), Q("top"), Q("look"), END - .75; FA = S[6] + D[6] * .22
CAPS = J([["ロンドンで[1位]の\nレストラン", "実は、ただの[物置]でした"], ["ある男が、自分の住む\n[庭の物置]を", "レストランとして\n[口コミサイト]に登録"], ["料理の写真は、なんと\n[シェービングクリーム]"], ["友だちに[ウソの口コミ]を\n書いてもらうと", "順位が、[ぐんぐん]上がります"], ["予約の電話が、[鳴り止まない]", "約1万8000店の、[頂点]に!"], ["まだ、[一皿も]\n出していないのに"], ["評判は、[中身がなくても]\n作れてしまう", "だから、星の数より\n[中身]を見るんです"]],
    [["London's [#1 restaurant]", "was actually\na [garden shed]"], ["A man listed\n[the shed he lived in]", "as a [restaurant]\non a review site"], ["The food photos?\n[Shaving cream]"], ["His friends wrote\n[fake reviews]", "and the ranking [shot up]"], ["The phone would not\n[stop ringing]", "Then it beat about [18,000]\nrestaurants and hit [#1!]"], ["It had never served\n[a single plate]"], ["A reputation can be\n[built on nothing]", "So don't just count the stars\n[Look at what's behind them]"]])
def CY(t): return 1640 if M1 <= t < S[2] or A3 <= t < S[4] else 1500
TOP = [(0, 0), (X, 0), (X, 880), (0, 980)]; BOT = [(0, 1000), (X, 900), (X, Y), (0, Y)]; T2 = [(0, 0), (X, 0), (X, 900), (0, 800)]; B2 = [(0, 820), (X, 920), (X, Y), (0, Y)]
def page(im, t):
    if t < C0: panel(im, t, "drop", FULL, "focus", -1)
    elif t < S[1]: panel(im, t, "real", FULL, "sky", C0)
    elif t < S[2]: cut(im, t, "list", TOP, "tone", S[1], M1, 520); panel(im, t, "disg", BOT, "acc", M1, "right")
    elif t < S[3]: panel(im, t, "foam", FULL, "focusacc", S[2])
    elif t < S[4]: cut(im, t, "pals", T2, "acc", S[3], A3, 470); panel(im, t, "climb", B2, "focus", A3, "up")
    elif t < A5: panel(im, t, "ring", FULL, "focus", S[4])
    elif t < S[5]: panel(im, t, "top", FULL, "focusacc", A5)
    elif t < S[6]: panel(im, t, "empty", FULL, "gloom", S[5])
    elif t < M6: panel(im, t, "front", FULL, "toneup" if t < FA else "gloom", S[6])
    else: panel(im, t, "look", FULL, "toneup", M6)
def rank(t): k = cl((t - A3) / (S[4] - A3 - .15)); return int(round(math.exp(math.log(18000) * (1 - k) + math.log(2) * k)))
def draw(im, t):
    word(im, t, (540, 270), J("ロンドン1位", "#1 IN LONDON"), J(180, 230), -.2, C0, fg=GOLD, kind="big", rot=-4, shake=3); word(im, t, (880, 930), J("ドーン!!", "BAM!!"), J(110, 150), .5, C0, rot=-10, shake=6)
    word(im, t, (540, 300), J("ただの物置!!", "JUST A SHED!!"), J(170, 230), C0 + .02, S[1], fg=ACC, kind="big", rot=-4, shake=3)
    word(im, t, (840, 330 if t < M1 else 150), J("カタ\nカタ", "TAP\nTAP"), 120, S[1] + .2, S[2], rot=8, mode="pop"); word(im, t, (240, 330 if t < M1 else 150), J("ニヤリ", "HEH..."), 120, S[1] + 1.0, S[2], rot=-10, mode="pop")
    word(im, t, (890, 1330), J("変身!!", "TA-DA!!"), J(100, 120), M1 + .35, S[2], fg=GOLD, rot=8, shake=3)
    word(im, t, (540, 280), J("プシューッ!!", "PSSSSHT!!"), J(170, 230), S[2] + .1, S[3], rot=-5, shake=7)
    word(im, t, (540, 270 if t < A3 else 110), J("ウソの口コミ", "FAKE REVIEWS"), J(160 if t < A3 else 110, 220 if t < A3 else 140), S[3] + .2, S[4], fg=WH, kind="big", rot=-3)
    if A3 <= t < S[4]: word(im, t, (540, 1010), J(f"{rank(t):,}位", f"#{rank(t):,}"), J(190, 230), A3 + .05, S[4], fg=GOLD, kind="big", rot=-3, shake=2)
    word(im, t, (540, 230), J("リリリリ!!", "RIIIING!!"), J(200, 260), S[4], A5, fg=ACC, rot=-5, shake=10); word(im, t, (190, 1330), J("ジリリ", "RING!"), 110, S[4] + .6, A5, rot=12, shake=8); word(im, t, (890, 1300), J("ジリリ", "RING!"), 110, S[4] + .9, A5, rot=-10, shake=8)
    word(im, t, (540, 260), J("1位!!", "NUMBER 1!!"), J(360, 270), A5 + .28, S[5], fg=GOLD, kind="big", rot=-4, shake=4)
    word(im, t, (540, 330), J("料理 0皿", "0 PLATES"), J(220, 290), S[5] + .15, S[6], fg=WH, kind="big", rot=-3); word(im, t, (820, 560), J("シーン…", "..."), J(120, 220), S[5] + .6, S[6], rot=6, mode="pop")
    word(im, t, (540, 290), J("バターン!!", "CRASH!!"), J(210, 290), FA + .4, M6, fg=ACC, rot=-5, shake=5)
    word(im, t, (540, 290), J("中身を見ろ!!", "LOOK INSIDE!"), J(170, 220), M6 + .15, SLIP, fg=HOT, kind="big", rot=-4, shake=2); word(im, t, (540, 290), J("1位!?", "#1 AGAIN!?"), J(300, 250), SLIP + .3, 99, fg=GOLD, kind="big", rot=-4, shake=4)
    if A5 <= t < S[5]: note(im, J("※2017年11月、大手口コミサイトのロンドン順位", "Nov 2017, London ranking on a major review site"))
def SHAKE(): return [(.5, .35, 24), (C0, .25, 14), (M1 + .35, .2, 12), (S[2] + .05, 1.0, 7), (S[4], A5 - S[4], 9), (A5 + .28, .5, 22), (FA + .42, .35, 22), (SLIP + .35, .3, 20)]
def FLASH(): return [(C0, WH), (S[2], WH), (A5, WH), (S[5], DK), (M6, WH)]
def MUTE(): return [(.45, .6), (C0 - .25, C0), (A5 - .3, A5), (S[5], S[6]), (FA - .1, FA + .6), (SLIP, END)]
def ring(t, d=.4, g=.2, f=1300): n = int(d * R); q = np.arange(n) / R; add(sfx, t, (np.sin(2 * np.pi * f * q) + .7 * np.sin(2 * np.pi * f * 1.26 * q)) * (.55 + .45 * np.sign(np.sin(2 * np.pi * 22 * q))) * np.minimum(1, q / .005) * np.minimum(1, q[::-1] / .03), g)
def spray(t, d, g=.4): n = int(d * R); q = np.arange(n) / R; add(sfx, t, nz(d, 2500, 12000) * np.minimum(1, q / .03) * np.minimum(1, q[::-1] / .08) * (1 + .25 * np.sin(q * 70)), g)
def crowd(t, d, g=.3): n = int(d * R); q = np.arange(n) / R; add(sfx, t, nz(d, 500, 2600) * np.minimum(1, q / .2) * np.minimum(1, q[::-1] / .4) * (1 + .3 * np.sin(q * 21)), g)
def sound():
    F.fall(0, .5, .12); F.dodon(.5 - .125, 1.1); F.spark(.6, .2); F.gaan(C0, .28); F.boing(C0 + .1, .4)
    [F.pen(S[1] + .2 + .02 * k, .01, .0) for k in range(1)]; t = S[1] + .15
    while t < M1: F.step(t, .3); t += .125
    F.pop(S[1] + 1., .3, 300); F.whoosh(M1 - .1); F.don(M1 + .35, .6); F.spark(M1 + .4, .22); spray(S[2] + .05, 1.05, .5); F.drop(S[2] + 1.28, .5); F.coin(S[2] + 1.35, .18)
    [F.pop(S[3] + .3 + .12 * j + .35 * c, .22, 500 + 70 * j) for j in range(5) for c in range(3) if S[3] + .3 + .12 * j + .35 * c < A3]
    n = int((S[4] - A3) / .125); [add(sfx, A3 + .125 * k, tone(330 * 2 ** (k / 9), .15, .05, MAR), .17) for k in range(n)]; F.whoosh(A3 - .1)
    t = S[4]; k = 0
    while t < A5 - .35: ring(t, .38, .16 + .02 * min(k, 6), 1300); (k > 0) and ring(t + .13, .3, .1, 1560); (k > 1) and ring(t + .22, .25, .09, 1100); t += .5; k += 1
    F.dodon(A5 + .28 - .125, 1.2); F.fan(A5 + .35, .24); crowd(A5 + .3, S[5] - A5 - .4, .35); F.spark(A5 + .9, .16)
    F.stop(S[5], .35); F.drop(S[5] + .65, .3); n = int((S[6] - S[5] - .3) * R); q = np.arange(n) / R; add(sfx, S[5] + .3, np.sin(2 * np.pi * (210 * q + 3 * np.sin(q * 11))) * .5 * (.6 + .4 * np.sin(q * 5)), .05)
    F.whoosh(FA, .7, .45); F.don(FA + .42, 1.2); F.rattle(FA + .45, .5); F.sad(FA + 1.0, .18)
    F.dodon(M6 + .1, .7); F.spark(M6 + .4, .14); F.fall(SLIP - .1, .45, .1); F.dodon(SLIP + .25, .9)
def bgm(b):
    C = [(60, 64, 67, 71), (57, 60, 64, 67), (50, 57, 60, 65), (55, 59, 62, 65)]; m_ = [(57, 60, 64, 67), (55, 59, 62, 67), (53, 57, 60, 64), (52, 56, 59, 62)]; SW = "x..x..x.x..x..x."
    groove(b, .5, S[1], C, inst="mar", hat=SW); groove(b, S[1], M1, m_, kick="x.....x.x.......", snare="", hat="x...x...x...x...", inst="mar", arp="0..1..2..1..2.3."); groove(b, M1, S[2], C, inst="box", hat=SW, pad=.03)
    groove(b, S[2], S[3], C, inst="sq"); groove(b, S[3], A3, m_, inst="mar", hat=SW); groove(b, A3, S[4], C, kick="x.x.x.x.x.x.x.x.", inst="sq", pad=.03); groove(b, S[4], A5, m_, kick="x.x.x.x.x.x.x.x.", hat="xxxxxxxxxxxxxxxx", inst="sq")
    L = [84, 0, 83, 0, 79, 0, 76, 0, 79, 0, 0, 0, 72, 0, 74, 0, 76, 0, 0, 79, 0, 0, 77, 0, 76, 0, 74, 0, 72, 0, 0, 0]
    groove(b, A5, S[5], C, inst="mar", hat="xxx.xxx.xxx.xxx.", pad=.05, lead=L); groove(b, S[6], M6, m_, kick="x.......x.......", snare="", inst="box", pad=.04); groove(b, M6, SLIP, C, inst="mar", hat=SW, pad=.04, lead=L)
