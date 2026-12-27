# スーパーのBGM：字幕・ラベル・音。曲は画面の拍(EV["beat"], 20分の1秒きざみ)に合わせ、本当に速さが変わる
C, BGM = 1600, .62
CAP = [(0, .37, .7, C, ["実は、あなたの", "[足を遅く]して"]), (0, .7, 1.07, C, ["いるかも", "しれません"]),
    (1, 0, .42, C, ["[アメリカ]の", "スーパーで"]), (1, .42, 1.08, C, ["[曲の速さ]を", "変える実験"]),
    (2, 0, .62, C, ["速い曲だと", "お客さんは[スタスタ]"]), (2, .62, 1.07, C, ["棚の前を", "[通りすぎます]"]),
    (3, 0, .71, C, ["ゆっくりな曲だと", "[歩くのもゆっくり]"]), (3, .71, 1.07, C, ["棚が[よく見える]"]),
    (4, 0, .25, C, ["その結果…"]), (4, .25, 1.07, C, ["売上は、およそ", "[38%も多かった]そうです"]),
    (5, 0, .34, C, ["[長くいる]ほど"]), (5, .34, 1.09, C, ["[欲しい物]に", "出会いやすくなる"]),
    (6, 0, .45, C, ["お店の時間は", "[音楽で変わる]"]), (6, .45, 1.14, C, ["だから今日も", "[ゆったりした曲]が", "流れています"])]
MUSIC = ()
def draw(im, t):
    if t < S[1] - .3:
        k = 1 + .025 * math.sin(t * 6); text(im, (540, 110), "スーパーの曲で", 112, k); text(im, (540, 255), "[足が遅くなる!?]", 128, k)
    if S[1] + .3 < t < S[2] - .2:
        f = t > EV["fast"] + .1; tag(im, (540, 330), "速い曲" if f else "ゆっくりな曲", 76, pop(t, EV["fast"] + .1 if f else S[1] + .3), RE if f else "#2F6BFF")
    if S[2] + .1 < t < S[3] - .35: tag(im, (540, 330), "速い曲", 76, pop(t, S[2] + .1), RE)
    if S[3] + .1 < t < S[4] - .3: tag(im, (540, 690), "ゆっくりな曲", 76, pop(t, S[3] + .1), "#2F6BFF")
    if EV["bar"][0] + .5 < t < S[5] - .25:
        tag(im, anchor("barA", t), "速い曲", 54, pop(t, EV["bar"][0] + .5), "#2F6BFF")
        if t > EV["bar"][1] + .75:
            tag(im, anchor("barB", t), "ゆっくりな曲", 54, pop(t, EV["bar"][1] + .75), "#F0338C"); text(im, (540, 330), "[約38%] 多い", 160, pop(t, EV["bar"][1] + .75))
        text(im, (540, 1790), "※1982年に報告された実験の一例。いつも同じ結果とは限りません", 33, stroke=5)
def at_beat(b): return float(np.interp(b, EV["beat"], np.arange(len(EV["beat"])) / 20))
def music():
    """電子ピアノ風のやわらかい音。速い所は軽く、遅い所は長くひびかせる"""
    b_ = np.zeros(N); ch = [(60, 64, 67, 71), (57, 60, 64, 67), (62, 65, 69, 72), (55, 59, 62, 65)]; mid = lambda m: 440 * 2 ** ((m - 69) / 12)
    EP = ((1, 1), (2, .28), (3, .08), (7, .03)); last = np.interp(END, np.arange(len(EV["beat"])) / 20, EV["beat"]); mel = [2, None, 3, 1, None, 2, 0, None]
    for i in range(int(last * 2 + 1e-3)):
        t, t2 = at_beat(i / 2), at_beat(i / 2 + 1); slow = min(1, max(0, (t2 - t - .4) / .5)); c = ch[i // 8 % 4]; k = i % 8
        if mel[k] is not None: add(b_, t, tone(mid(c[mel[k]] + 12), 1.2 + slow, .14 + .4 * slow, EP), .15, True)
        if k % 2 == 0: add(b_, t, noise(.06, .01, 3), .05 + .07 * (1 - slow), True)
        else: add(b_, t, noise(.05, .01), .02 * (1 - slow), True)
        if k in (0, 4): add(b_, t, tone(mid(c[0] - 24), .9 + slow, .2 + .35 * slow, ((1, 1), (2, .4))), .3, True)
        if k == 0 or (k == 4 and slow > .5): [add(b_, t + j * .025 * slow, tone(mid(p), 1 + 2 * slow, .12 + .8 * slow, EP), .075, True) for j, p in enumerate(c)]
    return b_
def sound():
    for i in range(int(EV["beat"][-1])):
        t = at_beat(i)
        if S[1] - .2 < t < S[2] - .2: add(sfx, t, tone(1050 if i % 2 else 1400, .12, .02, ((1, 1), (2.4, .3))), .3)      # メトロノーム
        elif t < S[4] - .2 or t > S[5]: add(sfx, t, tone(120, .08, .02) + .3 * noise(.08, .012, 12), .2)                    # 足音
    s_whoosh(S[1] - .3, .3, .6); s_whoosh(S[2] - .3, .5, .7); s_whoosh(S[3] - .5, .3, .7)
    s_pop(S[3] + 2.75, 520, .25); s_pop(EV["bar"][0], 320); s_pop(EV["bar"][1], 420)
    n = int(.75 * R); q = np.geomspace(260, 720, n); add(sfx, EV["bar"][1], np.sin(2 * np.pi * np.cumsum(q) / R) * np.sin(np.pi * np.arange(n) / n), .12)
    s_tada(EV["bar"][1] + .75, .12); [s_ok(EV["bar"][1] + .9 + k * .25, .035) for k in range(6)]
    for k, p in enumerate(EV["pick"]): s_whoosh(p, .18, .4); s_pop(p + .48, 440 + 90 * k, .32); add(sfx, p + .5, tone((1047, 1319, 1568)[k], .9, .25, BELL), .08)
