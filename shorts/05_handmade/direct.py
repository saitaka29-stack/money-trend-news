# 05 自分で組み立てた箱：字幕・描き文字・音（common/manga_overlay.py から読み込まれる）
JA = LANG == "ja"; C = 1560
if JA:
    CAP = [(0, 0, .43, C, ["[自分で]組み立てた箱"]), (0, .44, .59, C, ["なぜか"]), (0, .6, 1.07, C, ["[高い値段]をつけたくなる"]),
        (1, 0, .38, C, ["本当かどうか"]), (1, .4, 1.08, C, ["アメリカの研究者が", "[実験]しました"]),
        (2, 0, .52, C + 40, ["[自分で組み立てる]人"]), (2, .54, 1.06, C + 40, ["完成品を[見るだけ]の人"]),
        (3, 0, .28, C, ["そして"]), (3, .29, 1.1, C, ["[いくらなら買うか]を", "聞いてみた"]),
        (4, 0, .54, C + 50, ["すると、[高い値段]を", "つけたのは"]), (4, .56, 1.08, C + 50, ["[自分で組み立てた人]"]),
        (5, 0, .5, C + 50, ["[完成させた手ごたえ]が"]), (5, .52, 1.07, C + 50, ["[愛着]になると", "考えられています"]),
        (6, 0, .37, C, ["[手間]は、[価値]に変わる"]), (6, .38, .62, C + 40, ["だから今日も"]), (6, .63, 1.04, C + 40, ["手作りの箱は", "[輝いています]"])]
else:
    CAP = [(0, 0, .41, C, ["You built this box", "[yourself]"]), (0, .43, .86, C, ["and it feels", "[worth more]"]), (0, .9, 1.08, C, ["[Why?]"]),
        (1, 0, .5, C, ["Researchers in the U.S."]), (1, .5, 1.1, C, ["put that [to the test]"]),
        (2, 0, .45, C + 40, ["Some people", "[built] a box"]), (2, .47, 1.08, C + 40, ["Others [just looked]", "at a finished one"]),
        (3, 0, .5, C, ["Then everyone", "was asked"]), (3, .52, 1.1, C, ["[How much]", "would you pay?"]),
        (4, 0, .39, C + 50, ["The people who", "[built it]"]), (4, .41, .72, C + 50, ["offered [more.]"]), (4, .75, 1.12, C + 50, ["[A lot] more."]),
        (5, 0, .42, C + 50, ["The idea is simple"]), (5, .44, 1.07, C + 50, ["[finishing] the job", "makes you [love it]"]),
        (6, 0, .34, C, ["[Effort] turns", "into [value]"]), (6, .36, .77, C + 40, ["That's why your", "handmade box"]), (6, .78, 1.05, C + 40, ["[still shines]"])]
W_ = dict(hit="ドン!", tap="トントン", stare="ジーッ", roll="ドコドコ", win="ジャーン!", click="カチッ!", shine="キラーン!", pop="ドヤッ", burst="バーン!") if JA else \
     dict(hit="BAM!", tap="TAP TAP", stare="STARE...", roll="RATATAT", win="TA-DA!", click="CLICK!", shine="SHINE!", pop="HEY!", burst="BOOM!")
FLASH = [.6, K["p4"], K["win"], K["shine"], K["loop"]]
def hits():
    a, b = K["p2"] + .45, K["p3"] - .35; n = max(4, int((b - a) / .36)); return [a + i * (b - a) / n for i in range(n + 1)]
def tw(im, t, pts, a, b, r=62):
    """きらめきを順番にまたたかせる"""
    if a <= t < b:
        for i, (x, y) in enumerate(pts): star(im, (x, y), r * (1 + .35 * (i % 3)), WH if i % 2 else YE, abs(math.sin(t * 5 + i * 1.9)))
def draw(im, t):
    c0, p1, p2, p2b, p3, roll, hush, p4, win, p5, p5b, p6, sh, loop = (K[k] for k in ("c0", "p1", "p2", "p2b", "p3", "roll", "hush", "p4", "win", "p5", "p5b", "p6", "shine", "loop"))
    if t < c0 or t >= loop:
        k = 1 + .025 * math.sin(t * 9)
        if JA: text(im, (540, 130), "自分で作ると…", 92); text(im, (540, 275), "[高く感じる!?]", 138, k)
        else: text(im, (540, 130), "YOU BUILT IT?", 92); text(im, (540, 275), "[IT'S WORTH MORE!]", 104, k)
        if t < c0: sfx_text(im, (250, 640), W_["hit"], 170, t, .58, 1.25, RE, -12, 8); tw(im, t, [(130, 900), (640, 640), (120, 1330), (690, 1370)], .85, c0)
        else: sfx_text(im, (560, 1400), W_["burst"], 170, t, loop + .06, END, RE, -8, 8)
    if c0 + .12 <= t < p1: bubble(im, (300, 170), 225, 95, ["宝物だ!"] if JA else ["Treasure!"], 82 if JA else 72, pop(t, c0 + .12), None, True); tw(im, t, [(90, 420), (560, 330), (80, 800), (560, 830)], c0 + .15, p1, 54)
    if c0 + .4 <= t < p1: bubble(im, (330, 1160), 225, 82, ["ただの箱"] if JA else ["It's a box."], 72, pop(t, c0 + .4), (640, 1230))
    if p1 + .75 <= t < p2: bubble(im, (540, 250), 390, 140, ["同じ箱で実験!"] if JA else ["Same box. Let's test!"], 92 if JA else 66, pop(t, p1 + .75), (540, 520), True)
    h = hits()
    for i, a in enumerate(h[:-1]): sfx_text(im, (210 + 60 * (i % 2), 180 + 90 * (i % 2)), "トン" if JA else "TAP", 120, t, a, min(a + .26, h[i + 1]), RE, -12 + 20 * (i % 2), 6)
    sfx_text(im, (300, 1130), W_["stare"], 130, t, p2b + .25, p3, "#8E8BFF", -5, 2)
    if p3 + .1 <= t < hush:
        for x, s, c in ((270, "見ただけ" if JA else "LOOKED", "#6B6878"), (810, "作った" if JA else "BUILT IT", RE)): text(im, (x, 130), s, 84, max(.3, pop(t, p3 + .1)), WH)
        if t < roll: note(im, "箱は、どちらも同じ物" if JA else "Both boxes are the same product")
    sfx_text(im, (540, 1420), W_["roll"], 170, t, roll, hush, RE, -6, 14, .3)
    if hush <= t < p4: text(im, (540, 480), "[結果は…]" if JA else "[AND...]", 130)
    if t >= p4 and t < p5:
        for x, s in ((270, "見ただけ" if JA else "LOOKED"), (810, "作った" if JA else "BUILT IT")): text(im, (x, 1350), s, 62)
        if t < win: text(im, (540, 170), "いくらで買う?" if JA else "HOW MUCH?", 110)
        if t >= p4 + .55: text(im, (270, 625), "48セント" if JA else "48 CENTS", 92 if t < win else 80)
        if t >= win:
            sfx_text(im, (320, 170), W_["win"], 150 if JA else 190, t, win + .05, p5, RE, -8, 3 if t > win + .5 else 9)
            n = min(78, 48 + int(30 * (t - win) / .35)); text(im, (800, 330) if 0 else (800, 345), f"[{n}{'セント' if JA else ' CENTS'}]", 104, 1 + .25 * max(0, 1 - (t - win - .35) / .2) if t > win + .35 else 1); tw(im, t, [(1000, 470), (610, 560), (1010, 820)], win + .2, p5, 58)
        note(im, "※学生52人の平均額。柱の高さは金額の比率どおり" if JA else "Average bids, 52 students. Bars drawn to scale.", 1760)
    sfx_text(im, (300, 170), W_["click"], 150 if JA else 180, t, p5 + .82, p5b + .5 if p5b > p5 + 1.2 else p6, RE, -9, 4)
    if p5b + .2 <= t < p6:
        for i, (x, y) in enumerate(((140, 1100), (930, 1140), (120, 1400), (960, 1390))):
            u = (t * .8 + i * .27) % 1; heart(im, (x + 18 * math.sin(t * 5 + i), y + 90 - 160 * u), 62 * pop(t, p5b + .2 + i * .1) * (1 - .4 * u))
    if p5 <= t < p6: note(im, "※研究者の考えです" if JA else "The researchers' interpretation.", 1770)
    tw(im, t, [(170, 520), (900, 480), (140, 900), (950, 930), (540, 250)], p6 + .6, sh)
    sfx_text(im, (540, 210), W_["shine"], 190 if JA else 250, t, sh + .1, loop, "#FFB400", -7, 3); tw(im, t, [(150, 480), (930, 450), (110, 780), (980, 760)], sh, loop, 72)

# ---------- 音：工具の音を楽器にしたビート ----------
def wood(f, d=.16): return tone(f, d, .035, ((1, 1), (2.7, .45), (5.2, .2)))
def saw(d=.16, up=True):
    n = int(d * R); x = rng.standard_normal(n); x = x - np.convolve(x, np.ones(9) / 9, "same"); q = np.arange(n) / R; return x * (.5 + .5 * np.sign(np.sin(2 * np.pi * (75 if up else 58) * q))) * np.sin(np.pi * np.arange(n) / n) * .5
def ratchet(t, g=.2, n=7, pan=0):
    for i in range(n): add("sfx", t + i * .026, tone(1900 + 90 * i, .04, .006, ((1, 1), (1.7, .7))), g, pan)
def hammer_(t, g=.7, f=210, pan=0): add("sfx", t, wood(f, .2), g, pan); add("sfx", t, drum(120, .2, .05, 1.4), g * .8, pan); add("sfx", t, tone(2350, .25, .05, BELL), g * .13, pan)
def band():
    nb = round(END * 138 / 60 / 4) * 4; b = END / nb; e = b / 2; hz = lambda m: 440 * 2 ** ((m - 69) / 12)
    sec = lambda t: "full" if t < K["c0"] else "mid" if t < K["p2"] else "work" if t < K["p3"] else "ask" if t < K["roll"] else "none" if t < K["p4"] else "ask" if t < K["win"] else "full" if t < K["p5"] else "mid" if t < K["p6"] else "full"
    ch = [(60, 64, 67, 72), (57, 60, 64, 69), (65, 69, 72, 77), (55, 59, 62, 67)]; pat = [0, 2, 3, None, 2, 3, 1, 2]; mel = [84, None, 83, 84, None, 79, 76, None, 81, None, 79, 81, None, 77, 74, None]
    for i in range(nb * 2):
        t = i * e; s = sec(t + .02); c = ch[i // 8 % 4]
        if s == "none": continue
        if i % 4 == 0 or (s == "full" and i % 8 == 5): add("bgm", t, drum(60, .32, .1, .5), .75 if s != "ask" else .5)
        if i % 4 == 2 and s != "ask": add("bgm", t, wood(330), .5, .15); add("bgm", t, noise(.09, .025, 2), .22, -.1)
        if s in ("work", "full"): add("bgm", t + e * .5 * 0, saw(.12, i % 2 == 0), .2 if i % 2 else .12, .45 if i % 2 else .3)
        elif i % 2: add("bgm", t, noise(.03, .008), .12, .3)
        if s == "work" and i % 8 in (6, 7): [add("bgm", t + k * e / 3, tone(2100, .04, .006, ((1, 1), (1.7, .6))), .1, -.5) for k in range(3)]
        p = pat[i % 8]
        if p is not None: add("bgm", t, tone(hz(c[p] + (0 if s != "ask" else -12)), .4, .1, ((1, 1), (4, .3), (10, .07))), .3, -.3)
        if i % 4 in (0, 3): add("bgm", t, tone(hz(c[0] - 24), .3, .14, ((1, 1), (2, .6), (3, .25))), .42)
        if s == "full" and mel[i % 16]: add("bgm", t, tone(hz(mel[i % 16]), .4, .12, ((1, 1), (2, .3), (3, .12), (4, .2))), .2, .3); add("bgm", t, pluck(hz(mel[i % 16] - 12), .4, .3), .16, .3)
def sound():
    band(); c0, p1, p2, p2b, p3, roll, hush, p4, win, p5, p5b, p6, sh, loop = (K[k] for k in ("c0", "p1", "p2", "p2b", "p3", "roll", "hush", "p4", "win", "p5", "p5b", "p6", "shine", "loop"))
    whoosh(0, .3, .8, True, (-.7, .5))                                      # 0秒：板が次々とはまる → 金づちドン!
    for i in range(6): add("sfx", .26 + i * .055, wood(260 * 1.12 ** i, .15), .5, (-.6, .6)[i % 2])
    slam(.6, .85, 84); hammer_(.6, .6)
    for a in (1.0, 1.4, 1.8): (hammer_(a, .4, 240, .2) if a < c0 else None)
    for k, f in enumerate((1568, 2093, 2637)): bell(.86 + k * .07, f, .09, (k - 1) * .5, .3)
    slam(c0, .55); cheer(c0 + .05, .9, .1); popp(c0 + .13, 500, .3, -.3); slam(c0 + .16, .5, 66); add("sfx", c0 + .42, tone(196, .3, .1, ((1, 1), (2, .5), (3, .3))), .22, .2)
    slam(p1, .55); popp(p1 + .72, 420, .36); [hammer_(p1 + 1.0 + i * .15, .25, 300 + 60 * i, (-.6, .6)[i]) for i in (0, 1)]
    h = hits(); slam(p2, .4); ratchet(p2 + .12, .16, 8, -.3)
    for i, a in enumerate(h): hammer_(a, .62, 200 * 1.06 ** i, .25)       # トントン：1打ごとに音が上がる
    slam(p2b, .4, 66); add("sfx", p2b + .3, sweep(520, 470, .5) * np.sin(np.pi * np.linspace(0, 1, int(.5 * R))), .07, -.2)
    slam(p3, .5); popp(p3 + .5, 400, .32, -.5); popp(p3 + .7, 480, .32, .5)
    t = roll                                                              # 太鼓の連打 → 無音 → 発表
    while t < hush - .02: u = (t - roll) / (hush - roll); add("sfx", t, drum(rng.uniform(150, 175), .14, .04, 1.2), .3 + .45 * u, .4 * (-1) ** int(t * 40)); t += .052 - .014 * u
    slam(hush - .02, .5, 60)
    for b in ("sfx", "bgm"): cut(b, hush + .1, hush + .16)
    add("sfx", hush + .2, drum(46, .2, .06, .1), .9); slam(p4, .6); add("sfx", p4 + .08, sweep(220, 520, .5) * np.linspace(.3, 1, int(.5 * R)), .13); popp(p4 + .6, 440, .34, -.4)
    riser(win - .6, win, .1); add("sfx", win, sweep(500, 1500, .35) * np.linspace(.4, 1, int(.35 * R)), .12, .4); slam(win, 1.0, 66); cash(win + .33, .85); cheer(win + .35, 1.7, .26)
    for k, f in enumerate((523, 659, 784, 1047)): add("sfx", win + .02, tone(f, .9, .3, ((1, 1), (2, .6), (3, .5), (4, .3), (5, .2))), .1, (k - 1.5) * .3)        # ジャーン!
    slam(p5, .4); whoosh(p5 + .5, .3, .5); hammer_(p5 + .82, .7, 320); ratchet(p5 + .9, .12, 4); bell(p5 + .95, 2093, .13); slam(p5b, .4); [popp(p5b + .2 + i * .12, 420 * 1.2 ** i, .22, (-.6, .6, -.3, .3)[i]) for i in range(4)]
    slam(p6, .5); whoosh(p6 + .2, .4, .8); slam(p6 + .62, .5, 100); [bell(p6 + .66 + k * .08, f, .1, (k - 1) * .6, .3) for k, f in enumerate((1319, 1568, 2093))]
    slam(sh, .7); [bell(sh + .08 + k * .06, f, .12, (k - 2) * .4, .5) for k, f in enumerate((1047, 1319, 1568, 2093, 2637))]; cheer(sh + .1, 1.8, .2)
    slam(loop, .45, 90); whoosh(loop + .02, .5, .9, False, (0, -.7)); [add("sfx", loop + .08 + i * .07, wood(620 / 1.13 ** i), .4, (-.7, .7)[i % 2]) for i in range(6)]
