# 残り1室：漫画の演出・字幕・音（common/manga_overlay.py から読み込まれる）
E_ = EV; C = 1560; BM = E_["boom"]; GV = E_["gavel"]; OP = E_["open"]; ALL = E_["all"]; ST = E_["stop"]
CUTS = [E_["cut"], S[1] - .1, S[2] - .1, S[3] - .1, S[4] - .1, S[5] - .1, S[6] - .1, E_["home"]]
CAP = L([(0, 0, .3, C, ["「[残り1室]」"]), (0, .3, 1.1, C, ["本当に[最後の1室]", "でしょうか"]),
    (1, 0, .5, 1640, ["[残りが少ない]と聞くと"]), (1, .5, 1.1, 1640, ["急に[欲しくなる]"]),
    (2, 0, 1.1, C, ["これが[希少性]", "という心理"]),
    (3, 0, .42, 1660, ["イギリスでは[当局]が動き"]), (3, .42, 1.1, 1660, ["[大手6サイト]が", "改善を約束"]),
    (4, 0, .5, C, ["イギリスの[消費者団体]が", "調べると"]), (4, .5, 1.1, 1690, ["[34室]も残っていた", "例があった"]),
    (5, 0, .55, C, ["「[このサイトでは]", "残り1室」"]), (5, .55, 1.1, C, ["という意味のことも"]),
    (6, 0, .6, C, ["焦ったら、[一度止まって]", "[確かめる]"]), (6, .6, 1.2, C, ["それが", "[一番の節約]"])],
   [(0, 0, .5, C, ["[Only one room left!]"]), (0, .5, 1.1, C, ["Is it really", "[the last one]?"]),
    (1, 0, .52, 1640, ["When something", "[seems scarce]"]), (1, .52, 1.1, 1640, ["we suddenly", "[want it more]"]),
    (2, 0, 1.1, C, ["That's the", "[scarcity effect]"]),
    (3, 0, .38, 1660, ["[UK regulators] stepped in"]), (3, .38, 1.1, 1660, ["[Six major sites]", "promised to fix it"]),
    (4, 0, .5, C, ["Then a UK", "[consumer group] checked"]), (4, .5, 1.1, 1690, ["In one case, [34 more]", "were available"]),
    (5, 0, .45, C, ["Sometimes it only means"]), (5, .45, 1.1, C, ["one left", "[on THIS site]"]),
    (6, 0, .55, C, ["When words rush you,", "[stop and check]"]), (6, .55, 1.25, C, ["The best way", "to [save money]"])])
CAP = [(i, a, b, 1715 if i == 0 else y, l) for i, a, b, y, l in CAP]     # 札に重ならない高さ
BGM = ([(57, 60, 64, 69), (57, 60, 65, 69), (56, 59, 64, 68), (57, 60, 64, 69)], [0, 0, 2, None, 1, 1, 3, 2], 2, E_["cut"], E_["home"], 16)
hooky = lambda t: t < E_["cut"] or t >= E_["home"]
VOICE = L(1.6, 1.0)                               # 日本語の声は効果音に埋もれやすいので大きめに
BEATS = [.05, .45, .78, 1.04]                      # だんだん速くなる心音
def plate(im, t, a, b, s, rot=0):
    """3Dの札の上に文字をのせる"""
    (x0, y0), (x1, y1) = anchor(a, t), anchor(b, t); w = x1 - x0
    if w < 30: return
    size = w * .27; f = font(size); size *= min(1, w * .88 / f.getlength(s)); f = font(size); P = Image.new("RGBA", (int(w), int(w * .5)), (0, 0, 0, 0)); ImageDraw.Draw(P).text((w / 2, w * .25), s, font=f, fill=RE, anchor="mm"); P = P.rotate(rot, resample=Image.BICUBIC); im.paste(P, (int((x0 + x1) / 2 - P.width / 2), int((y0 + y1) / 2 - P.height / 2)), P)
LEFT = L("残り1室", "1 LEFT!")
def signs(im, t):
    q = fidx(t) / T["fps"]
    if hooky(t): plate(im, t, "sl", "sr", LEFT, -math.degrees(.1 * math.sin((q if t < E_["cut"] else q - END) * 4)))
    elif t < S[1] - .1:
        big_t = Image.new("RGBA", (1, 1)); (x0, y0), (x1, y1) = anchor("ul", t), anchor("ur", t); dy = -.08 * math.sin(q * 5) * (x1 - x0) / 1.5; f = font((x1 - x0) * .27 if LANG == "ja" else (x1 - x0) * .23); ImageDraw.Draw(im).text(((x0 + x1) / 2, (y0 + y1) / 2 + dy), LEFT, font=f, fill=RE, anchor="mm")
    elif S[4] - .1 <= t < S[6] - .1: plate(im, t, "hl", "hr", LEFT)
def base(im, t):
    signs(im, t)
    if hooky(t):
        if t < BM or t >= E_["home"]:
            im = ImageEnhance.Brightness(mono(im)).enhance(.68); u = t if t < BM else t - END + 1.4
            b = min([u - x for x in BEATS if u >= x] or [9]) if u < 1.3 else 9; im = zoom(im, 1 + .09 * math.exp(-b * 9), (540, 1000)); return im
        im = quake(im, t, BM, .5, 46); rays(im, (540, 960), t, 600, 100); return flash(im, t, BM)
    w = E_["want"]
    if w <= t < w + .9: im = quake(im, t, w, .3, 20); rays(im, (540, 900), t, 640, 70, RE)
    if GV <= t < GV + .8: im = quake(im, t, GV, .5, 50); im = mono(im) if t < GV + .3 else im; rays(im, (600, 760), t, 600, 80); return flash(im, t, GV)
    if S[4] - .1 <= t < OP: im = mono(im); return zoom(im, 1 + .05 * max(0, t - S[4]), (540, 1000))
    if ALL <= t < ALL + .8: im = quake(im, t, ALL, .5, 44); rays(im, (540, 980), t, 700, 90, RE); return flash(im, t, ALL)
    if ST <= t < ST + .7: im = quake(im, t, ST, .35, 40); im = mono(im); rays(im, (420, 1000), t, 600, 80); return flash(im, t, ST)
    return im
def draw(im, t):
    if hooky(t):
        k = 1 + .02 * math.sin(t * 8)
        if t < E_["cut"] or t >= END - 1.4: big(im, (540, 170), L("「残り1室」", '"1 ROOM LEFT"'), L(165, 150), k); big(im, (540, 350), L("[それ本当!?]", "[REALLY?!]"), L(170, 200), k)
        u = t if t < BM else t - END + 1.4
        if t < BM or t >= END - 1.4:
            for i, a in enumerate(BEATS): onoma(im, ((850, 230, 850, 230)[i], (640, 760, 900, 620)[i]), L("ドクン", "BA-DUM"), 105 + 14 * i, u, a, .3, (-10, 12, -14, 10)[i], WH)
        elif t < E_["cut"]: onoma(im, (230, 1010), L("ニヤリ", "HEH HEH"), 170, t, BM + .03, .9, 12); bubble(im, (770, 600), L(["早くしないと", "なくなるよ?"], ["Hurry up,", "or lose it!"]), (640, 860), 56, pop(t, BM + .12), True)
    elif t < S[1] - .1: big(im, (540, 200), L("[早い者勝ち!?]", "[HURRY!!]"), 165, pop(t, E_["cut"] + .1), hi=RE, rot=-3); onoma(im, (240, 1240), L("ダダダッ", "DASH!"), 140, t, E_["cut"] + .12, .8, 10, WH); bubble(im, (L(180, 270), 640), L(["取らなきゃ!"], ["Must book!"]), (210, 860), L(40, 54), pop(t, E_["cut"] + .75), True)
    elif t < S[2] - .1:
        w = E_["want"]
        if t < w: big(im, (540, 200), L("時間がない!", "No time!"), 150, pop(t, S[1])); onoma(im, (200, 960), L("チクタク", "TICK TOCK"), 100, t, S[1] + .35, 1.2, 12, WH); onoma(im, (870, 960), L("アセアセ", "PANIC"), 100, t, S[1] + .6, 1.0, -12, WH)
        else: big(im, (540, 210), L("[欲しい!!]", "[I WANT IT!!]"), 190, 1 + .7 * (1 - cl((t - w) / .12)), rot=-4)
    elif t < S[3] - .1:
        x, y = anchor("keys", t); x2, y2 = anchor("key1", t); box_text(im, (x, y - 70), [L("たくさん", "Many")], 56, pop(t, S[2] + .15)); box_text(im, (x2, y2 - 150), [L("[1つだけ]", "[Only 1]")], 66, pop(t, S[2] + .5)); big(im, (540, 200), L("[希少性]", "[SCARCITY]"), 200, pop(t, S[2] + .5)); onoma(im, (930, 1130), L("キラーン", "SHINE!"), 100, t, S[2] + .55, .9, -10)
    elif t < S[4] - .1:
        if t < GV: big(im, (540, 200), L("イギリスで…", "In the UK..."), 140, pop(t, S[3]))
        else: big(im, (540, 200), L("[改善しなさい!]", "[FIX THIS!]"), L(150, 190), 1 + .6 * (1 - cl((t - GV) / .1)), rot=-3); onoma(im, (860, 640), L("カンッ!!", "BANG!!"), 170, t, GV + .02, .9, -10)
        b = E_["bow"]; bubble(im, (540, 960), L(["約束します!"], ["We promise!"]), (540, 1130), 62, pop(t, b + .25)); box_text(im, (540, 1830), [L("※2019年。違法と認定されたわけではありません", "*2019. No finding that the law was broken.")], 32, bw=3)
    elif t < S[5] - .1:
        if t < OP: big(im, (540, 210), L("ところが…", "But then..."), 150, pop(t, S[4]))
        else:
            n = min(34, max(0, int((t - OP - .05) / .047))); z = t >= ALL; big(im, (540, 200), L(f"空室 [{34 if z else n}]", f"[{34 if z else n}] MORE!"), 230 if z else 170, 1 + (.6 * (1 - cl((t - ALL) / .12)) if z else 0), hi=RE if z else YE)
            onoma(im, (250, 1330), L("バンッ!", "SLAM!"), 150, t, OP + .05, .5, 10); onoma(im, (830, 1180), L("ズラーッ", "TA-DA!!"), 170, t, ALL, 1.0, -10)
        box_text(im, (540, 1838), [L("※Which?の2019年の調査。同じホテル・同じ夜の例", "*Which? check, 2019. Same hotel, same night.")], 32, bw=3)
    elif t < S[6] - .1:
        x, y = anchor("frame", t); box_text(im, (x, y - 95), [L("[このサイト]", "[THIS SITE]")], 60, pop(t, S[5] + .1)); big(im, (540, 190), L("外には、まだある?", "More elsewhere?"), 115, pop(t, S[5] + .9))
        for i, (bx, by) in enumerate(((190, 1290), (890, 1290), (190, 760), (890, 760))): bubble(im, (bx, by - 60), L(["いるよ!"], ["Hi!"]), (bx, by + 70), 44, pop(t, S[5] + 1.2 + i * .13))
    else:
        if t < ST: big(im, (540, 200), L("急げ急げ…", "Rush, rush..."), 140, pop(t, S[6]))
        elif t < ST + .75: big(im, (540, 230), L("[ストップ!]", "[STOP!]"), L(200, 270), 1 + .7 * (1 - cl((t - ST) / .1)), col=RE, hi=RE, rot=-4)
        else: big(im, (540, 200), L("[焦らず確認!]", "[CHECK FIRST!]"), 160, pop(t, ST + .75)); onoma(im, (840, 700), L("チャリン", "CHA-CHING"), 120, t, ST + 1.4, .9, -10)
def sound():
    for i, a in enumerate(BEATS): s_heart(a, .8 + .12 * i); s_heart(END - 1.4 + a, .5 + .12 * i)
    for k in range(9): s_tick(k * .145, .16, .5 if k % 2 else -.5)
    s_rise(BM - .5, .45, .26); s_don(BM, 1); s_gaan(BM + .02, .3)
    for k in range(9): s_tick(E_["cut"] + .15 + k * .09, .35, -.8 + k * .1); add(sfx, E_["cut"] + .15 + k * .09, tone(95, .1, .03), .3, -.8 + k * .1)
    s_pop(E_["cut"] + .75, 640, .35)
    w = E_["want"]
    for k in range(int((w - S[1]) / .16)): add(sfx, S[1] + k * .16, tone(1900 if k % 2 else 1500, .06, .012), .3, -.6 if k % 2 else .6)
    s_rise(w - .5, .45, .2); s_don(w, .55); s_tada(w + .03, .13); s_coin(S[2] + .5, .2, .5, 1.2); s_tada(S[2] + .6, .1)
    hush(GV - .35, GV + .35); s_don(GV, .9); add(sfx, GV, noise(.12, .02, 4) + .7 * tone(620, .12, .03), .9); add(hall, GV, noise(.12, .02, 4), .9)
    for i in range(6): s_pop(GV + .05 + i * .03, 300 + 40 * i, .15, (i % 3 - 1) * .6)
    s_whoosh(E_["bow"], .4, .35); s_pop(E_["bow"] + .25, 520, .3)
    hush(S[4] - .1, OP + .02); s_wind(S[4] - .1, OP - S[4] + .1, .2); s_heart(S[4] + .3, .6); s_heart(S[4] + 1.0, .75)
    for i in range(1, 35): a = OP + .05 + i * .047; add(sfx, a, noise(.08, .015, 8), L(.2, .42), math.sin(i * 2.1)); s_pop(a, 260 + i * 16, L(.08, .16), math.sin(i * 2.1))
    s_rise(ALL - .8, .75, L(.1, .24)); s_don(ALL, L(.7, 1.05)); s_tada(ALL + .05, .16)
    s_page(S[5] + .1); [s_pop(S[5] + 1.2 + i * .13, 520 + 70 * i, .28, (-.6, .6)[i % 2]) for i in range(4)]
    hush(ST - .02, ST + .75); s_scratch(ST - .12, .5); s_don(ST, .8); s_wind(ST + .1, .7, .12); s_tada(ST + .75, .15); [s_coin(ST + 1.5 + i * .2, .17, .4, 1 + .07 * i) for i in range(5)]
    s_don(E_["home"], .35)
