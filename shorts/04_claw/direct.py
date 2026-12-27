# クレーンゲーム（日本語・英語）：字幕・ラベル・効果音（common/overlay.py から読み込まれる）
EN = W.rstrip("/").endswith("_en"); C, P = 1640, 1725
if EN: CAP = [(0, 0, 1.06, 1560, ["You may [not] be bad", "at claw machines."]),
    (1, 0, .3, C, ["On some machines,"]), (1, .3, .62, C, ["[the owner] can set"]), (1, .62, 1.07, C, ["how [strong]", "the claw is."]),
    (2, 0, .43, P, ["Most of the time,", "it's [weak]."]), (2, .43, .8, P, ["Up it goes..."]), (2, .8, 1.08, P, ["and [drop.]"]),
    (3, 0, .48, P, ["Then, at a [set rate],"]), (3, .48, 1.1, P, ["it suddenly", "[grips hard.]"]),
    (4, 0, .34, C, ["Say it's [one in ten]."]), (4, .34, .7, C, ["Now the owner", "can [plan]"]), (4, .7, 1.05, C, ["the [cost of prizes]."]),
    (5, 0, .5, C, ["You're playing", "with [luck]."]), (5, .5, 1.08, C, ["They're working", "with [odds]."]),
    (6, 0, .36, C, ["Profit can be", "[designed.]"]), (6, .36, .7, 1660, ["And that's why", "it always drops"]), (6, .7, 1.15, 1660, ["at the [last second.]"])]
else: CAP = [(0, 0, .38, 1560, ["クレーンゲームが", "[取れない]のは…"]), (0, .38, 1.06, 1560, ["[下手だから]じゃない", "かもしれません"]),
    (1, 0, .48, C, ["実は、[アームの力]を"]), (1, .48, 1.07, C, ["お店が[設定できる]", "機械があるんです"]),
    (2, 0, .5, P, ["ふだんは[弱い力]"]), (2, .5, .88, P, ["持ち上げても…"]), (2, .88, 1.12, P, ["[ポロッ]"]),
    (3, 0, .55, P, ["ところが", "[決めた確率]で"]), (3, .55, 1.08, P, ["急に、力が", "[強くなる]"]),
    (4, 0, .6, C, ["たとえば[10回に1回]", "だけ強ければ"]), (4, .6, 1.07, C, ["[景品代]も", "計算できます"]),
    (5, 0, .45, C, ["お店は[運]ではなく"]), (5, .45, 1.08, C, ["[確率]で", "商売しているんです"]),
    (6, 0, .42, C, ["もうけは、[確率]で", "設計できる"]), (6, .42, 1.12, 1660, ["だから今日も、", "[あと少し]で落ちるんです"])]
MUSIC = ([(60, 64, 67, 72), (57, 60, 64, 69), (65, 69, 72, 77), (55, 59, 62, 67)], [0, 2, None, 1, 3, None, 2, 1], 2)
L = lambda jp, en: en if EN else jp
def draw(im, t):
    e = EV
    if t < e["drop0"] + 1.0:
        k = 1 + .03 * math.sin(t * 6); text(im, (540, 210), L("クレーンゲーム", "CLAW MACHINES"), L(118, 104), k); text(im, (540, 380), L("[下手じゃない!?]", "[It's not you!?]"), L(122, 118), k)
    if e["drop0"] + .05 < t < e["drop0"] + .85: text(im, (720, 1010), L("ポロッ", "Oops!"), 110, pop(t, e["drop0"] + .05))
    for a, b in ((e["turn"] - .5, S[2] - .2), (e["s5"] + .1, S[6] - .2)):
        if a < t < b:
            for n, s, c, dx in (("weak", L("弱い", "WEAK"), "#2F9BFF", -20), ("strong", L("強い", "STRONG"), RE, 20)): x, y = anchor(n, t); tag(im, (x + dx, y + 70), s, 44, pop(t, a), c)
    if e["g1"] - .2 < t < e["drop1"] - .05: tag(im, (540, 330), L("力：弱い", "POWER: WEAK"), 74, pop(t, e["g1"] - .2), "#2F9BFF")
    if e["drop1"] - .02 < t < S[3] + .3: text(im, (540, 380), L("ポロッ", "Oops!"), 150, pop(t, e["drop1"]))
    if e["strong"] - .1 < t < e["s4"]: tag(im, (540, 330), L("力：強い！", "POWER: STRONG!"), 80, pop(t, e["strong"] - .1) * (1 + .04 * math.sin(t * 20)), RE)
    if e["s4"] + .1 < t < e["s5"]:
        text(im, (540, 250), L("[10回に1回]だけ強い", "Strong [1 in 10]"), L(92, 110), pop(t, e["s4"] + .1)); text(im, (540, 360), L("※説明のための例です", "*Example only"), 44)
        u = e["cnt"] + (e["ce"] - e["cnt"]) * .9
        if t > u: x, y = anchor("win", t); tag(im, (x, y - 5), L("当たり！", "WIN!"), 50, pop(t, u), RE)
    if e["s5"] + .5 < t < S[6] - .2: text(im, (540, 330), L("[確率]で商売", "[ODDS] > LUCK"), 120, pop(t, e["s5"] + .5))
    if S[6] + .3 < t < e["carry"] - .1: tag(im, (540, 210), L("学び：確率の設計", "LESSON: DESIGN THE ODDS"), L(66, 56), pop(t, S[6] + .3), GR)
    if e["s4"] > t > S[1] or t > S[6]: text(im, (540, 130), L("※店が設定できる機種の例。すべての機械ではありません", "*Some machines only. Settings vary."), L(34, 38))
def sound():
    e = EV
    s_whoosh(e["drop0"], .4, .4); s_thud(e["drop0"] + .45, .4); s_ng(e["drop0"] + .6, .16); s_whoosh(e["drop0"] + .75, .4, .8)
    s_whoosh(e["open"], .6, .7); s_pop(e["open"] + .5, 520)
    for k in range(5): s_tick(e["turn"] + k * .09, .3); s_tick(e["turn"] + 1 + k * .09, .3)
    s_pop(e["g1"], 340, .3); s_whoosh(e["drop1"], .4, .3); s_thud(e["drop1"] + .38, .5); s_ng(e["drop1"] + .5, .18)
    s_ok(e["strong"] - .1, .2); s_pop(e["g2"], 420, .35); s_whoosh(e["g2"] + .3, .5, .7); s_tada(e["win"] + .05)
    st = (e["ce"] - e["cnt"]) / 10
    for k in range(9): s_pop(e["cnt"] + k * st, 330, .18)
    s_tada(e["ce"] - st, .17)
    for k in range(9): add(sfx, e["s5"] + .85 + k * .12, tone(2200 + 130 * (k % 4), .25, .06, BELL), .09)
    s_whoosh(S[6] - .15, .4, .8); s_pop(S[6] + .3, 480, .3); s_whoosh(e["carry"], .4, 1.1)
