# レジのチーン：字幕・ラベル・効果音（common/overlay.py から読み込まれる）
C, U = 1640, 300
CAP = [(0, 0, .36, C, ["レジの「[チーン]」"]), (0, .36, 1.05, C, ["実は、[お客さん]の", "ための音じゃない"]),
    (1, 0, .48, C, ["昔のアメリカの", "お店では…"]), (1, .48, 1.05, C, ["店員が売上を", "[こっそり抜く]ことが"]),
    (2, 0, .42, U, ["困った[酒場の店主]が"]), (2, .42, 1.06, U, ["[売上を記録する]", "機械を考えた"]),
    (3, 0, .3, C, ["やがてレジは"]), (3, .3, .65, C, ["[引き出し]が開くと"]), (3, .65, 1.04, C, ["[ベルが鳴る]ように"]),
    (4, .25, .58, C, ["奥にいる[店長]にも"]), (4, .58, 1.06, C, ["[売れた]ことが", "すぐわかる"]),
    (5, 0, .5, C, ["ずっと", "[見張らなくても]"]), (5, .5, 1.06, C, ["[音]が知らせてくれる"]),
    (6, 0, .5, C, ["疑うより、", "[仕組みで防ぐ]"]), (6, .5, 1.1, C, ["それが、", "[チーンの正体]です"])]
MUSIC = ([(60, 64, 67, 72), (57, 60, 64, 69), (62, 65, 69, 74), (55, 59, 62, 67)], [0, None, 2, 1, None, 3, 2, None], 2)
H = EV["hits"]; SILENCE = [(0, .8), (S[3] + D[3] - .05, H[1])]
def draw(im, t):
    if t < S[1] - .35:
        k = pop(t, H[0], .16) * (1 + .02 * math.sin(t * 6)) if t > H[0] else 1
        text(im, (540, 190), "[チーン!]", 190, k); text(im, (540, 385), "この音、誰のため?", 104)
    for a in EV["steal"]:
        if a - .05 < t < a + .24: x, y = anchor("pocket", t); tag(im, (x, y - 250), "コソッ", 54, pop(t, a - .05, .12), "#6B4FA0")
    if H[1] < t < S[4] + D[4] * .25: text(im, (540, 1620), "[チーン!]", 200, pop(t, H[1], .14))
    if EV["turn"] + .15 < t < S[5] - .1: x, y = anchor("boss", t); tag(im, (x, y - 60), "売れた!", 72, pop(t, EV["turn"] + .15), GR)
    if H[2] + .1 < t < H[2] + 1.2: x, y = anchor("clerk", t); tag(im, (x - 20, y - 130), "ギクッ!", 64, pop(t, H[2] + .1, .14), RE)
    if H[2] + .45 < t < H[2] + 1.9: x, y = anchor("boss", t); tag(im, (x, y - 60), "ん?", 72, pop(t, H[2] + .45, .14), "#2F7BF6")
_bar = END / 16
def groove(b_):
    k_ = np.concatenate([noise(.07, .01), noise(.08, .014, 6)])
    def hook(b, k):
        if k in (1, 5): return k_, .16
        if k == 7 and b % 2: return tone((1568, 1760, 1976, 1760)[b // 2 % 4], .6, .15, BELL), .07
    beat(b_, hook)
def sound():
    s_kacha(0, .7); s_bell(H[0], .8); s_boom(H[0], .35)
    s_whoosh(S[1] - .35, .5)
    for i, a in enumerate(EV["steal"]): s_pop(a - .3, 520 + i * 60, .3); add(sfx, a + .22, tone(1700 + i * 200, .3, .06, BELL), .22)
    s_whoosh(S[2] - .25, .4); s_ok(EV["idea"], .22); s_whoosh(EV["drop"] - .3, .45, .4); s_thud(EV["drop"] + .17, .9); s_boom(EV["drop"] + .17, .4)
    s_whoosh(S[3] - .25, .4); [s_tick(EV["open"] - .35 + k * .05, .3) for k in range(5)]; s_kacha(EV["open"], .7)
    for k in range(7): s_tick(EV["open"] + .5 + k * .11, .06 + k * .012)
    s_kacha(H[1] - .07, .6); s_bell(H[1], .95); s_boom(H[1], .8); s_pop(EV["turn"], 480, .35)
    s_kacha(H[2] - .07, .5); s_bell(H[2], .55); s_pop(H[2] + .1, 300, .4); s_pop(H[2] + .45, 620, .3); add(sfx, H[2] + .98, tone(1600, .3, .06, BELL), .2)
    s_kacha(H[3] - .07, .5); s_bell(H[3], .5); s_whoosh(EV["zoom"], .5, .9); s_kacha(EV["zoom"] + .65, .45)
