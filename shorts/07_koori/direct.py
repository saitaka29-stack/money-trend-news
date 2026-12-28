# 氷：字幕・効果音・曲。主役の音は「カラン」。曲の拍にも氷の音を入れ、ひと口の直前だけ無音にする
import os; exec(compile(open(os.path.join(os.path.dirname(os.path.abspath(V)), "common/sfx.py")).read(), "sfx.py", "exec"))
C = 1610
if EN:
    CAP = [(0, .4, 1.1, C, ["used to [cross the ocean]", "by ship"]), (1, 0, .56, C, ["200 years ago,", "a [Boston merchant]"]), (1, .56, 1.07, C, ["cut ice from", "[frozen ponds]"]),
        (2, 0, .45, C, ["He packed it in [sawdust]"]), (2, .45, 1.08, C, ["and shipped it", "to [hot islands]"]), (3, 0, .3, C, ["At first, [it flopped]"]), (3, .3, .67, C, ["[Nowhere] to keep it"]), (3, .67, 1.06, C, ["and [no habit]", "of using it"]),
        (4, 0, .4, C, ["So, the story goes,"]), (4, .4, 1.1, C, ["he gave [free ice]", "to bartenders"]), (5, 0, .4, C, ["After [one cold drink]"]), (5, .4, 1.08, C, ["customers didn't want", "to go back to [warm]"]),
        (6, 0, .24, C, ["Don't [explain] it"]), (6, .24, .5, C, ["Let people [try it]"]), (6, .5, 1.2, C, ["That's why your glass", "still goes [clink]"])]
    HOOK = ("This ice", "[came by ship!?]"); FREE, FLOPT, NOTE, WARM = "FREE", "FLOP", "*A popular story. Historians debate the details.", "SO COLD!"; ON = "CLINK!"
else:
    CAP = [(0, .4, .74, C, ["昔は、[船]で", "[海を渡っていた]って"]), (0, .74, 1.07, C, ["知っていますか？"]), (1, 0, .52, C, ["200年ほど前、", "アメリカの[ある商人]が"]), (1, .52, 1.06, C, ["[湖の氷]を", "切り出しました"]),
        (2, 0, .45, C, ["[おがくず]で包み"]), (2, .45, 1.1, C, ["[暑い島]まで", "運んだんです"]), (3, 0, .42, C, ["ところが、最初は", "[大失敗]"]), (3, .42, 1.06, C, ["[置く場所]も", "[使う習慣]もありません"]),
        (4, 0, .42, C, ["そこで、", "[お酒を出す店]に"]), (4, .42, 1.08, C, ["氷を[タダ]で配った", "と言われています"]), (5, 0, .5, C, ["[冷たい一杯]を", "知ったお客さんは"]), (5, .5, 1.08, C, ["もう、[ぬるい物]には", "戻れない"]),
        (6, 0, .46, C, ["良さは、[説明]より", "[体験]で伝わる"]), (6, .46, 1.18, C, ["だから今日も、氷は", "[カラン]と鳴っています"])]
    HOOK = ("この氷", "[船で来た!?]"); FREE, FLOPT, NOTE, WARM = "0円", "大失敗", "※よく紹介される話です。細部には諸説あります", "ひんやり!"; ON = "カラン!"
MUSIC = ([(62, 65, 69, 72), (55, 59, 65, 69), (60, 64, 67, 71), (57, 61, 64, 67)], [0, None, 2, 3, None, 1, None, 2], 0)
quiet += [(S[4] + D[4] + .12, S[5] - .02)]
base = music
def music(*a): return mood(groove(base(*a), [(2, clink(2100), .05), (6, clink(2500), .05), (7, clink(2500), .025)]))
def ono(im, t, a, d=.7, xy=(560, 520)):
    if a <= t < a + d: text(im, (xy[0], xy[1] - 60 * (t - a)), "[" + ON + "]", 150, pop(t, a, .16))
def draw(im, t):
    if t < EV["sail"]: k = 1 + .03 * math.sin(t * 6); text(im, (540, 190), HOOK[0], 130, k); text(im, (540, 360), HOOK[1], 160, k)
    if .1 < t < EV["sail"]: ono(im, t, .18, .8, (780, 620))
    if shown(t, EV["flop"], S[4] - .16): tag(im, (540, 330), FLOPT, 130, pop(t, EV["flop"]), RE)
    if shown(t, S[3], EV["flop"] + 9) and t < S[4] - .16:
        for k in range(3): x, y = anchor(f"q{k}", t); text(im, (x, y - 40), "[?]", 110, pop(t, S[3] + .25 + k * .15))
    if shown(t, S[4] - .1, S[5] - .97): text(im, (540, 90), NOTE, 36, stroke=5)
    if shown(t, EV["pour"], S[5] - .97): tag(im, (540, 420), FREE, 150, pop(t, EV["pour"]), RE)
    if shown(t, EV["wow"], EV["back"]): tag(im, (540, 330), WARM, 120, pop(t, EV["wow"]), "#2F8FE6")
    if t > EV["out"] - 1.0: ono(im, t, EV["out"] - 1.0, .8, (780, 620))
def sound():
    s_clink(.14, .38, 2); add(sfx, .15, noise(.3, .04, 4), .4); s_pop(EV["hat"] + .2, 500, .4)
    s_whoosh(EV["sail"] - .1, .4, .4); s_wave(EV["sail"], 2.4, .5); add(sfx, EV["sail"] + .15, brass(43, .55) + .8 * brass(50, .55), .07)
    t = S[1] - .1; k = 0
    while t < EV["up"]: add(sfx, t, noise(.2, .07, 2) * np.sin(np.pi * np.arange(int(.2 * R)) / (.2 * R)), .55 if k % 2 else .4); t += .285; k += 1
    for k in range(6): s_clink(EV["up"] + .1 + k * .11, .12, 1); s_drip(EV["up"] + k * .11, .15, 500 + 60 * k)
    for k in range(9): s_tick(S[2] + k * .11, .12)
    s_wave(EV["go"] - .2, 2.4, .5); s_whoosh(EV["go"], .3, .8)
    for k in range(3): s_pop(S[3] + .25 + k * .15, 480 - k * 50, .3)
    s_ng(EV["flop"], .45); add(sfx, EV["flop"] + .3, swoop(400, 130, .8), .3)
    t = S[3] + .5
    while t < S[4] - .5: s_drip(t, .13, 800); t += .37
    for k in range(3): s_whoosh(EV["pour"] + k * .22 - .05, .2, .25); s_clink(EV["pour"] + .28 + k * .22, .3, 2)
    s_ok(EV["pour"], .2)
    s_gulp(EV["sip"], .7); s_clink(S[5] - .12, .5, 3); s_tada(EV["wow"], .22)
    for k in range(3): s_pop(EV["wow"] + .1 + k * .12, 600 + 90 * k, .25)
    s_whoosh(EV["back"], .3, .4); s_clink(S[6] + D[6] * .22 + .3, .22, 2); s_clink(EV["out"] - 1.0, .45, 3); s_whoosh(EV["out"], .4, .3)
