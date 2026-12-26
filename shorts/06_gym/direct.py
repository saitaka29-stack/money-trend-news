# ジムの幽霊会員：字幕・ラベル・効果音（common/overlay.py から読み込まれる）
C = 1640
CAP = [(0, .34, .72, C, ["実は、ここに…"]), (0, .72, 1.1, C, ["[幽霊がいます]"]),
    (1, 0, .3, C, ["その正体は…"]), (1, .3, .73, C, ["[お金を払っている]のに"]), (1, .73, 1.09, C, ["[来ない会員]"]),
    (2, 0, .34, C, ["ある大手ジムでは"]), (2, .34, .79, C, ["ひと月に[一度も来ない]", "人が…"]), (2, .79, 1.07, C, ["[2割]いました"]),
    (3, 0, .3, C, ["来ても、来なくても"]), (3, .3, .64, C, ["[会費は同じ]"]), (3, .64, 1.07, C, ["だから、ジムの売上は", "[安定]します"]),
    (4, 0, .24, C, ["でも、来ない人は"]), (4, .24, .54, C, ["[いつか気づいて]"]), (4, .54, 1.1, C, ["[やめていく]"]),
    (5, 0, .5, C, ["本当に[強いお店]は"]), (5, .5, 1.07, C, ["[通い続けたくなる]", "工夫をする"]),
    (6, 0, .52, C, ["定額制は、[使われてこそ]", "長く続く"]), (6, .52, .76, C, ["あなたの幽霊は…"]), (6, .76, 1.12, C, ["[今夜も走っています]"])]
BGM = "music_dark"
MUSIC = ([(62, 65, 69, 74), (58, 62, 65, 70), (55, 58, 62, 67), (57, 61, 64, 69)], [0, None, 3, None, 2, 1, None, 2], -2)
def draw(im, t):
    if t < EV["app"] - .02:
        j = 6 * math.sin(t * 40) * (t % 1.2 < .2); text(im, (540 + j, 290), "深夜のジム", 125); text(im, (540 - j, 445), "[誰かいる…？]", 140, 1 + .02 * math.sin(t * 6))
    a = S[1] + D[1] * .3
    if a < t < S[2] - .15: tag(im, (540, 250), "会費は毎月払っている", 58, pop(t, a), "#D98A00")
    if EV["come"] + .1 < t < S[2] - .15: x, y = anchor("sofa", t); tag(im, (x, y - 60), "本人は家", 56, pop(t, EV["come"] + .1), RE)
    if EV["turn"] < t < S[3] - .15: tag(im, (540, 420), "10人のうち2人", 74, pop(t, EV["turn"]), "#7A3BE0")
    if S[2] <= t < S[3]: text(im, (540, 1795), "※大手1社の、コロナ禍前の例（東洋経済オンラインの報道より）", 31, stroke=5)
    for k, s, u, c in (("left", "来る人", S[3] + .1, GR), ("right", "来ない人", S[3] + D[3] * .2 + .1, RE)):
        if u < t < S[4] - .15: x, y = anchor(k, t); tag(im, (x, y - 50), s, 56, pop(t, u), c)
    a = S[3] + D[3] * .5
    if a < t < S[4] - .15: tag(im, (540, 330), "会費は同じ！", 74, pop(t, a), "#D98A00")
    if EV["notice"] < t < EV["leave"]: x, y = anchor("ghost", t); text(im, (x, y - 110), "[!]", 220, pop(t, EV["notice"]))
    if EV["leave"] + .1 < t < EV["on"]: tag(im, (540, 330), "退会", 96, pop(t, EV["leave"] + .1), RE)
    if EV["stp"] < t < EV["off"] - .1: tag(im, (540, 440), "通うほど楽しい！", 70, pop(t, EV["stp"]), GR)
def sound():
    for k in range(int((EV["app"] - .1) / .3)): s_tick(.1 + k * .3, .22); s_thud(.1 + k * .3, .07)
    s_buzz(EV["app"] - .55, .55, .16); s_sting(EV["app"], .18); s_thud(EV["app"], .9); s_ooh(EV["app"] + .1, 560, .8, .1); s_pop(EV["cute"], 700, .35)
    for k in range(7): 
        if S[1] + D[1] * .28 + k * .22 + .4 < S[2]: s_coin(S[1] + D[1] * .28 + k * .22 + .4, .1)
    s_pop(EV["come"] - .1, 400, .4)
    for i in range(10): s_pop(S[2] + .1 + i * .07, 360 + i * 35, .16)
    s_ooh(EV["turn"], 500, .7, .12); s_ooh(EV["turn"] + .15, 620, .7, .1); s_thud(EV["turn"], .4)
    s_pop(S[3]); s_pop(S[3] + D[3] * .2, 480)
    for k in range(6): s_coin(S[3] + D[3] * .3 + k * .42 + .28, .11)
    s_ng(EV["notice"], .2); s_pop(EV["notice"], 800, .4); s_ooh(EV["leave"], 380, 1.2, .13); s_creak(EV["leave"] + .5, .7, .1); s_buzz(S[4] + .3, .4, .07)
    s_buzz(EV["on"], .3, .1); s_tada(EV["on"] + .2, .15)
    for i in range(3): s_pop(EV["on"] + .35 + i * .22, 420 + i * 70, .3)
    for k in range(10): s_ok(EV["stp"] + .15 + k * (S[6] + 1.6 - EV["stp"]) / 10, .05)
    s_buzz(EV["off"], .5, .16); s_thud(EV["off"], .7); s_sting(EV["backg"], .12); s_heart(EV["backg"], .9)
    for k in range(5): s_tick(EV["off"] + .7 + k * .3, .2)
