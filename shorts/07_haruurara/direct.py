ACC = "#FF9CC4"; HOT = "#E8327F"
Q = lambda n, e=0: SHOTS[n]["t"][e]
C0, M1, A3, A4, A5, A6, M6, SLIP = Q("zero"), Q("debt"), Q("cheer"), Q("charm"), Q("crowd"), Q("lap"), Q("love"), END - .75
CAPS = J([["[113回]走って", "[1回も勝てなかった]\n馬がいます"], ["名前は、[ハルウララ]", "走っていたのは、赤字に苦しむ\n[高知競馬]"], ["ところが、\n[負け続ける姿]が話題に", "[応援する人]が急増!"], ["[「当たらない」]馬券は", "なんと、[交通安全]の\nお守りに"], ["そして、[106回目]のレース", "[1万3000人]が\n押し寄せました"], ["結果は…", "11頭中、[10着]", "なのに、負けた馬が\n[ウイニングラン!]"], ["弱みは、[物語]になると\n[強み]に変わる", "勝てなくても、\n[愛される道]はあるんです"]],
    [["This horse raced\n[113 times]", "and [never won once]"], ["Her name was\n[Haru Urara]", "Her racetrack in Japan\nwas [drowning in debt]"], ["But as the losses\n[piled up]...", "People started\n[cheering for her]"], ["In Japanese, “never winning”\nsounds like [“never getting hit”]", "So her tickets became\n[traffic safety charms]"], ["For race [106]", "[13,000 fans]\npacked the track"], ["She finished [10th]\nout of 11", "And still took\na [victory lap!]"], ["A weakness, told as a story,\nbecomes [a strength]", "You don't have to win\n[to be loved]"]])
def CY(t): return 1640 if M1 <= t < S[2] else 1500
TOP = [(0, 0), (X, 0), (X, 880), (0, 980)]; BOT = [(0, 1000), (X, 900), (X, Y), (0, Y)]; T2 = [(0, 0), (X, 0), (X, 900), (0, 800)]; B2 = [(0, 820), (X, 920), (X, Y), (0, Y)]
def page(im, t):
    if t < C0: panel(im, t, "trip", FULL, "speed", -1)
    elif t < S[1]: panel(im, t, "zero", FULL, "gloom", C0)
    elif t < S[2]: cut(im, t, "name", TOP, "acc", S[1], M1, 560); panel(im, t, "debt", BOT, "gloom", M1, "right")
    elif t < S[3]: cut(im, t, "lose", T2, "speed", S[2], A3, 600); panel(im, t, "cheer", B2, "toneup", A3, "up")
    elif t < A4: panel(im, t, "ticket", FULL, "tone", S[3])
    elif t < S[4]: panel(im, t, "charm", FULL, "focusacc", A4)
    elif t < A5: panel(im, t, "race", FULL, "focus", S[4])
    elif t < S[5]: panel(im, t, "crowd", FULL, "acc", A5)
    elif t < A6: panel(im, t, "tenth", FULL, "speed", S[5])
    elif t < S[6]: panel(im, t, "lap", FULL, "focusacc", A6)
    elif t < M6: panel(im, t, "weak", FULL, "gloom" if t < S[6] + D[6] * .24 else "focusacc", S[6])
    else: panel(im, t, "love", FULL, "acc", M6)
def losses(t): return min(105, int(60 + 46 * cl((t - S[2]) / (S[3] - S[2] - .5))))
def draw(im, t):
    word(im, t, (540, 270), J("113戦0勝", "0 WINS"), J(210, 330), -.2, C0, fg=ACC, kind="big", rot=-4, shake=3)
    word(im, t, (790, 640), J("ズコーッ!!", "SPLAT!!"), J(170, 220), .85, C0, rot=-12, shake=6)
    word(im, t, (540, 300), J("0勝!?", "113 LOSSES"), J(330, 230), C0, S[1], fg=ACC, kind="big", rot=-4, shake=3)
    word(im, t, (820, 640), J("トホホ…", "SIGH..."), 120, C0 + .6, S[1], rot=8, mode="pop")
    word(im, t, (540, 300 if t < M1 else 165), J("ハルウララ", "HARU URARA"), J(160, 200), S[1] + .25, S[2], fg=WH, kind="big", rot=-3); word(im, t, (880, 700 if t < M1 else 560), J("パカッ\nパカッ", "CLIP\nCLOP"), 90, S[1] + .5, S[2], rot=10, mode="pop")
    if S[2] <= t < S[3]: word(im, t, (540, 300 if t < A3 else 160), J(f"{losses(t)}連敗", f"{losses(t)} LOSSES"), J(170, 190), S[2] + .1, S[3], fg=ACC, kind="big", rot=-3)
    word(im, t, (830, 620 if t < A3 else 730), J("また負け…", "AGAIN..."), J(90, 110), S[2] + .7, S[3], rot=8, mode="pop")
    word(im, t, (540, 1010), J("がんばれー!!", "GO, GIRL!!"), J(140, 170), A3 + .2, S[3], fg=ACC, rot=-4, shake=5)
    word(im, t, (540, 330), J("当たらない", "NEVER WINS =\nNEVER GETS HIT"), J(180, 165), S[3] + .3, A4, fg=WH, kind="big", rot=-4)
    word(im, t, (400, 230), J("お守り化!!", "LUCKY CHARM!"), J(170, 190), A4 + .1, S[4], fg=WH, kind="big", rot=-4)
    word(im, t, (780, 480), J("キキーッ!!", "SCREECH!!"), J(140, 160), A4 + .45, A4 + 1.0, rot=8, shake=5); word(im, t, (780, 480), J("セーフ!!", "SAFE!!"), J(170, 220), A4 + 1.0, S[4], fg=ACC, rot=8, shake=2)
    word(im, t, (540, 300), J("106回目", "RACE 106"), J(230, 280), S[4] + .1, A5, fg=ACC, kind="big", rot=-4, shake=2); word(im, t, (850, 620), J("ドキ\nドキ", "BA-\nDUMP"), 120, S[4] + .6, A5, rot=8, mode="pop")
    word(im, t, (540, 230), J("1万3000人!!", "13,000 FANS!!"), J(180, 220), A5 + .1, S[5], fg=HOT, kind="big", rot=-3, shake=4); word(im, t, (210, 480), J("ワァァァ", "ROAR"), J(130, 170), A5 + .35, S[5], rot=-10, shake=6)
    word(im, t, (540, 300), J("10着!", "10th!"), J(330, 420), S[5] + D[5] * J(.36, .28), A6, fg=ACC, kind="big", rot=-5, shake=3)
    word(im, t, (540, 230), J("負けたのに\nウイニングラン!!", "LOST... AND TOOK A\nVICTORY LAP!!"), J(125, 150), A6 + .1, S[6], fg=HOT, kind="big", rot=-3, shake=3)
    k = S[6] + D[6] * .24; word(im, t, (540, 300), J("弱み", "WEAKNESS"), J(260, 250), S[6] + .15, k, fg=WH, kind="big", rot=-4); word(im, t, (540, 300), J("強み!!", "STRENGTH!!"), J(290, 250), k + .1, M6, fg=HOT, kind="big", rot=-4, shake=3)
    word(im, t, (540, 300), J("大好き!!", "WE LOVE YOU!"), J(230, 200), M6 + .1, SLIP, fg=HOT, kind="big", rot=-4, shake=2); word(im, t, (790, 640), J("ズコーッ!!", "SPLAT!!"), J(170, 220), SLIP + .3, 99, rot=-12, shake=6)
    if A5 <= t < S[5]: note(im, J("※2004年3月22日、高知競馬場", "March 22, 2004, Kochi Racecourse"))
def SHAKE(): return [(.02, .2, 10), (.85, .35, 24), (C0, .25, 14), (M1 + .55, .2, 10), (M1 + .9, .2, 10), (M1 + 1.25, .2, 14), (A4 + .75, .3, 20), (A5, .6, 14), (S[5] + D[5] * .36, .3, 16), (A6, .4, 18), (SLIP + .3, .35, 24)]
def FLASH(): return [(C0, WH), (A4, WH), (A5, WH), (A6, WH), (M6, WH)]
def MUTE(): return [(.85, C0), (S[4] - .25, S[4]), (A5 - .3, A5), (A6 - .55, A6), (S[6] - .1, S[6] + .1), (SLIP, END)]
def hoof(t, g=.35): add(sfx, t, tone(620, .09, .018, ((1, 1), (1.6, .6), (2.7, .3))) + sweep(210, 90, .09, .025), g)
def gallop(a, b, g=.35, beat=.5):
    t = a
    while t < b: [hoof(t + d * beat, g * k) for d, k in ((0, 1), (.25, .7), (.5, .9))]; t += beat
def cheer(t, d, g=.3):
    n = int(d * R); q = np.arange(n) / R; e = np.minimum(1, q / .25) * np.minimum(1, q[::-1] / .5); x = nz(d, 500, 1300) + .7 * nz(d, 1300, 3200) * (1 + .35 * np.sin(q * 23)); add(sfx, t, x * e, g)
    for k in range(int(d * 3)): add(sfx, t + .2 + k / 3 + .1 * (k % 2), sweep(1500 + 170 * (k % 4), 2300 + 90 * (k % 3), .22, .12), .05 * g / .3)
def thud(t): F.don(t, .9); F.boing(t + .05, .35); add(sfx, t, nz(.3, 200, 2500) * env(int(.3 * R), .06), .5)
def horn(t, g=.13): [add(sfx, t + d, tone(f, l, l * .6, ((1, 1), (2, .7), (3, .5), (4, .3))), g) for d, f, l in ((0, 523, .14), (.14, 523, .1), (.25, 659, .14), (.375, 784, .5))]
def sound():
    F.don(.02, .8); gallop(.05, .8, .5, .35); thud(.88); F.gaan(C0, .3); F.sad(C0 + .5, .2)
    gallop(S[1], M1, .35); [F.don(M1 + a, .7) for a in (.55, .9, 1.25)]; F.whoosh(M1 - .1)
    gallop(S[2], A3, .35); k = 0
    for n in range(round((S[3] - .6 - S[2]) / .25)): F.pop(S[2] + n * .25, .14, 360 + 22 * n)
    F.sad(S[2] + .7, .16); cheer(A3, S[3] - A3, .3); F.gaan(S[3] + .3, .16)
    F.spark(A4 + .1, .2); add(sfx, A4 + .3, sweep(1900, 1300, .5, .5, SQ) * .5 + nz(.5, 1800, 5000) * .3, .16); F.boing(A4 + .75, .6); F.don(A4 + .75, .5); F.fan(A4 + 1.1, .16)
    t = S[4]; horn(S[4] + .02)
    while t < A5 - .35: F.heart(t, 1.); t += .5
    F.dodon(A5, 1.1); cheer(A5, S[5] - A5, .42); gallop(S[5], A6 - .55, .45, .35); F.don(S[5] + D[5] * .36, 1.); F.sad(S[5] + D[5] * .36 + .2, .16)
    F.dodon(A6); cheer(A6, S[6] - A6, .45); F.fan(A6 + .1, .22); F.spark(A6 + .6, .14); gallop(A6 + .25, S[6], .25)
    k = S[6] + D[6] * .24; F.gaan(S[6] + .15, .18); F.dodon(k, .8); F.spark(k + .15, .2); cheer(M6, SLIP - M6, .3); gallop(SLIP - .05, SLIP + .3, .4, .3); thud(SLIP + .35)
def bgm(b):
    A_ = [(60, 64, 67, 72), (57, 60, 64, 69), (53, 57, 60, 65), (55, 59, 62, 67)]; m_ = [(57, 60, 64, 69), (53, 57, 60, 65), (50, 53, 57, 62), (52, 56, 59, 64)]; GK = "x...x.x.x...x.x."
    groove(b, 0, 1, A_, kick=GK, inst="sq"); groove(b, S[1], M1, A_, kick=GK, inst="mar", pad=.03); groove(b, M1, S[2], m_, kick="x.......x.......", snare="", hat="", arp="0...2...1...3...", pad=.05)
    groove(b, S[2], A3, m_, kick=GK, inst="sq"); groove(b, A3, S[3], A_, kick=GK, inst="mar", pad=.04, hat="xxx.xxx.xxx.xxx."); groove(b, S[3], A4, m_, kick="", snare="", hat="x...x...x...x...", arp="0.1.2.1.0.1.2.1.", inst="box"); groove(b, A4, S[4], A_, kick=GK, inst="mar", pad=.04)
    groove(b, A5, S[5], A_, kick="x.x.x.x.x.x.x.x.", snare="....x.......x.xx", inst="sq", pad=.04); groove(b, S[5], A6, m_, kick=GK, inst="sq")
    L = [79, 0, 0, 76, 0, 0, 79, 0, 84, 0, 0, 0, 83, 0, 79, 0, 81, 0, 0, 77, 0, 0, 81, 0, 79, 0, 0, 0, 0, 0, 0, 0]
    groove(b, A6, S[6], A_, kick=GK, hat="xxx.xxx.xxx.xxx.", pad=.05, lead=L, g=1.15); k = S[6] + D[6] * .24; k = round(k * 4) / 4
    groove(b, S[6], k, m_, kick="", snare="", hat="", inst="box"); groove(b, k, SLIP, A_, kick=GK, hat="xxx.xxx.xxx.xxx.", pad=.05, lead=L)
