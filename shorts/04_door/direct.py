# 車のドア：字幕・ラベル・効果音（common/overlay.py から読み込まれる）
C, BGM = 1590, .3      # 効果音が主役なので曲は小さめ
CAP = [(0, .37, .62, C, ["実は、わざわざ"]), (0, .62, 1.07, C, ["[設計されている]んです"]),
    (1, .55, 1.12, C, ["どちらが", "[高そう]に聞こえる？"]),
    (2, 0, .24, C, ["音の正体は…"]), (2, .24, 1.04, C, ["[3つの部品]"]),
    (3, 0, .66, C, ["低い音、中くらいの音", "高い音が"]), (3, .66, 1.05, C, ["[重なって]できている"]),
    (4, 0, .53, C, ["だからメーカーは", "[響きを調べて]"]), (4, .53, 1.06, C, ["[形や構造]を", "工夫する"]),
    (5, 0, .66, C, ["エンジンの中は", "[見えなくても]"]), (5, .66, 1.06, C, ["[ドアの音]は", "わかるから"]),
    (6, 0, .5, C, ["品質は、[小さな音]", "からも伝わる"]), (6, .5, 1.12, C, ["だから今日も、ドアは", "[ボムッ]と閉まるんです"])]
MUSIC = ([(60, 64, 67, 71), (57, 60, 64, 67), (65, 69, 72, 76), (55, 59, 62, 65)], [0, None, 2, None, 3, None, 1, None], 3)
def big(im, t, a, s, xy, size, col, d=.7):
    if a <= t < a + d: text(im, xy, s, size, pop(t, a, .14), col)
def draw(im, t):
    if t < S[1] - .35:
        k = 1 + .025 * math.sin(t * 6); text(im, (540, 250), "車のドアの音", 130, k); text(im, (540, 430), "[実は設計!?]", 160, k)
    sh = EV["shut"]
    big(im, t, sh[0], "ボムッ", (700, 700), 130, YE, .8); big(im, t, EV["tin"], "バンッ!", (540, 180), 170, RE, .95)
    big(im, t, sh[2], "ボムッ", (540, 890), 170, YE, 1.0); big(im, t, sh[3], "ボムッ!", (540, 470), 190, YE, .9)
    big(im, t, EV["bad"], "バンッ", (540, 200), 150, RE, .8); big(im, t, sh[5], "ボムッ", (540, 200), 150, GR, .75)
    big(im, t, sh[6], "ボムッ", (600, 520), 140, YE, .65); big(im, t, EV["last"], "ボムッ", (700, 700), 130, YE, .8)
    for i, (n, s) in enumerate((("外の板", "低い音"), ("ゴム", "中くらい"), ("カギ", "高い音"))):
        if EV["fly"][i] + .3 < t < EV["merge"]:
            on = t >= EV["hit"][i]; b = EV["hit"][i] if on else EV["fly"][i] + .3
            tag(im, anchor(f"p{i}", t), s if on else n, 56, pop(t, b), ("#2F6BFF", "#1FA765", "#F0338C")[i] if on else DK)
    if S[2] + .3 < t < S[4] - .2 or S[4] + .3 < t < S[5] - .2: text(im, (540, 1790), "※しくみを簡単にしたイメージです。車種で異なります", 36, stroke=5)
def bomu(t, g=1.):
    """低い胴鳴り＋ゴムの吸いつき＋カギの小さな音。耳に痛い高音は入れない"""
    n = int(.6 * R); u = np.arange(n) / R; f = 58 + 46 * np.exp(-u / .035); add(sfx, t, np.sin(2 * np.pi * np.cumsum(f) / R) * env(n, .13), .72 * g)
    add(sfx, t, tone(172, .35, .075, ((1, 1), (1.5, .45), (2.2, .2))), .6 * g); add(sfx, t, noise(.25, .035, 40), 1.5 * g); add(sfx, t + .035, noise(.08, .012, 8), .5 * g); add(sfx, t + .04, tone(900, .08, .014), .16 * g)
def ban(t, g=1.):
    add(sfx, t, noise(.3, .03, 3), .75 * g); add(sfx, t, tone(310, .5, .09, ((1, 1), (1.47, .7), (2.09, .6), (3.3, .4), (4.7, .2))), .42 * g)
    for k in range(6): add(sfx, t + .05 + k * .045, noise(.04, .008, 3), .35 * g * .75 ** k)
def low(t, g=1.): add(sfx, t, tone(98, .8, .28, ((1, 1), (2, .6), (3, .3))), .5 * g)
def mid(t, g=1.): add(sfx, t, tone(294, .7, .2, MAR), .42 * g)
def high(t, g=1.): add(sfx, t, tone(1175, .7, .16, BELL), .2 * g)
def sound():
    for c in EV["shut"]:
        if abs(c - EV["bad"]) > .02: bomu(c); s_whoosh(c - .32, .16, .32)
    ban(EV["tin"]); ban(EV["bad"], .8); s_thud(EV["drop"] + .32, .35); s_pop(S[1] + 2.25, 480); s_pop(S[1] + 2.6, 400)
    for k, a in enumerate(EV["fly"]): s_whoosh(a, .2, .3); s_pop(a + .3, 360 + 90 * k, .25)
    low(EV["hit"][0]); mid(EV["hit"][1]); high(EV["hit"][2]); s_whoosh(EV["merge"], .3, .7)
    c = EV["shut"][3]; low(c, .5); mid(c, .5); high(c, .5)
    for k in range(4): s_ok(S[4] + 2.45 + k * .19, .035)
    c = EV["shut"][5]; [add(sfx, c + .12 + k * .09, tone(f, .8, .22, BELL), .07) for k, f in enumerate((784, 988, 1175))]
    s_pop(S[5] + .85, 520); [s_pop(EV["shut"][6] + .1 + k * .32, 440 + 40 * k, .12) for k in range(5)]
