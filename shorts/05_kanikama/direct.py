# カニカマ：字幕・ラベル・効果音（common/overlay.py から読み込まれる）
C = 1640
CAP = [(0, 0, .44, C, ["カニカマって、もとは"]), (0, .44, 1.08, C, ["[クラゲ]を作ろうとした", "[失敗作]なんです！"]),
    (1, 0, .45, C, ["むかし、ある会社が"]), (1, .45, 1.1, C, ["[人工のクラゲ]作りに", "挑戦！"]),
    (2, 0, .42, C, ["でも、[しょうゆ]を", "かけると…"]), (2, .42, .73, C, ["食感が[くずれて]"]), (2, .73, 1.1, C, ["[大失敗！]"]),
    (3, 0, .4, C, ["ところが", "[細かく切って]"]), (3, .4, .62, C, ["食べてみると…"]), (3, .62, 1.06, C, ["あれ？ [カニみたい！]"]),
    (4, 0, .6, C, ["[かまぼこの材料]で", "作り直して"]), (4, .6, 1.1, C, ["[カニカマ]誕生！"]),
    (5, 0, .38, C, ["失敗を[捨てずに]"]), (5, .38, 1.08, C, ["[「何に似てる？」]", "と考えた"]),
    (6, 0, .5, C, ["失敗は、[見方]を変えれば", "[ヒットの種]"]), (6, .53, 1.15, C, ["だから今日も", "カニカマは[大人気！]"])]
MUSIC = ([(60, 64, 67, 72), (65, 69, 72, 77), (62, 65, 69, 74), (55, 59, 62, 67)], [0, 1, 2, None, 3, 2, None, 1], 4)
def draw(im, t):
    if t < EV["lab"]:
        k = 1 + .03 * math.sin(t * 6); text(im, (540, 200), "カニカマの正体", 122, k); text(im, (540, 365), "[クラゲの失敗作!?]", 112, k)
    if EV["born"] + .15 < t < S[2] - .1: text(im, (540, 250), "[人工クラゲ]", 130, pop(t, EV["born"] + .15))
    if EV["fail"] < t < S[3] - .1: text(im, (540 + 8 * math.sin(t * 50), 260), "ガーン…", 160, pop(t, EV["fail"]))
    for k in range(3):
        a = EV["chop"] + .1 + k * .42
        if a < t < a + .36: text(im, (330 + k * 210, 330 + (k % 2) * 90), "トン", 96, pop(t, a, .12))
    if EV["idea"] < t < S[4] - .15: text(im, (540, 250), "[カニみたい！]", 140, pop(t, EV["idea"]))
    if EV["out"] + .1 < t < S[5] - .15: text(im, (540, 270), "[誕生！]", 180, pop(t, EV["out"] + .1))
    if EV["trash"] + .1 < t < EV["save"] + .8: text(im, (540, 270), "捨てないで〜！", 116, pop(t, EV["trash"] + .1))
    if EV["crb"] < t < S[6] - .15: text(im, (540, 250), "[カニだ！]", 160, pop(t, EV["crb"]))
    if t > EV["hit"]: text(im, (540, 270), "[大ヒット！]", 150, pop(t, EV["hit"]) * (1 + .02 * math.sin(t * 9)))
def squish(t, f=300, g=.3):
    n = int(.3 * R); x = np.arange(n) / R; q = f * (1 - .6 * x / .3 + .2 * np.sin(2 * np.pi * 17 * x)); add(sfx, t, np.sin(2 * np.pi * np.cumsum(q) / R) * env(n, .1), g)
def sound():
    s_whoosh(EV["jin"] - .1, .6, .5); squish(EV["jin"] + .4, 420, .4); s_whoosh(EV["lab"] - .1, .4, .4)
    for k in range(5): s_pop(S[1] + .2 + k * .27, 300 + 60 * (k % 3), .12)
    s_pop(EV["born"], 350, .35); squish(EV["born"] + .15, 380, .35); s_ok(EV["born"] + .3, .12)
    s_whoosh(EV["soy"] - .3, .4, .4)
    for k in range(8): s_pop(EV["soy"] + .45 + k * .09, 260 - k * 8, .16)
    squish(EV["melt"], 260, .5); squish(EV["melt"] + .3, 180, .5); s_ng(EV["fail"], .45); s_thud(EV["fail"], .5)
    n = 5; per = (EV["eat"] - EV["chop"] - .25) / n
    for k in range(n): add(sfx, EV["chop"] + per * (k + .5), noise(.07, .015, 3) + tone(420, .07, .015), .6)
    s_pop(EV["eat"], 560, .3); add(sfx, EV["eat"] + .5, noise(.09, .02), .3); s_pop(EV["idea"], 700, .35); s_tada(EV["idea"] + .05)
    s_pop(EV["into"], 480, .3); s_whoosh(EV["into"], .4, .5); t = EV["into"] + .6
    while t < EV["out"]: add(sfx, t, tone(95, .09, .03, ((1, 1), (2, .6))), .3); t += .1
    s_thud(EV["out"], .4); s_tada(EV["out"] + .05, .16); s_pop(EV["out"] + .55, 520, .25)
    s_whoosh(EV["save"], .6, .5); squish(EV["save"] + .55, 350, .35); s_pop(EV["que"], 440, .35); s_pop(EV["crb"], 700, .35); s_ok(EV["crb"] + .05)
    s_whoosh(EV["turn"], .7, .7); s_tada(EV["turn"] + .4, .12); s_whoosh(EV["hit"] - .1, .4, .4); s_tada(EV["hit"] + .1, .16)
    for k in range(6): s_pop(EV["hit"] + .1 + k * .07, 420 + 50 * k, .2)
