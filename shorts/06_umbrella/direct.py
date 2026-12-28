# 傘：字幕・ラベル・効果音・曲
import os
EN = os.path.basename(os.path.normpath(W)) == "en"
exec(open(os.path.join(V, "../common/sounds.py")).read())
C = 1640; at_ = lambda i, k: S[i] + D[i] * k
if EN:
    CAP = [(0, 0, .67, C, ["You [left your umbrella]", "on a train in Japan"]), (0, .69, 1.06, C, ["[What happens next?]"]), (1, 0, .56, C, ["In Tokyo, about", "[300,000 umbrellas]"]), (1, .56, 1.06, C, ["get turned in", "[every year]"]),
        (2, 0, .55, C, ["But only about", "[one in a hundred]"]), (2, .55, 1.1, C, ["goes [back to its owner]"]), (3, 0, 1.12, C, ["Storing them all", "takes [space and work]"]),
        (4, 0, .42, C, ["So after about", "[two weeks]"]), (4, .42, 1.06, C, ["one railway can sell them", "to a [secondhand chain]"]), (5, 0, .45, C, ["And a [lost umbrella]"]), (5, .45, 1.08, C, ["saves a stranger", "on a [rainy day]"]),
        (6, 0, .43, C, ["[Value] depends on", "[who you bring it to]"]), (6, .44, 1.13, C, ["So this umbrella is waiting", "for its [next trip]"])]
    TT, TQ, TS = "UMBRELLA LEFT ON A TRAIN", "[What happens next?]", (68, 100); L = dict(top="ABOUT", big="300,000", note="* Tokyo police, 2023 (AFP)", one="1 IN 100", two="2 WEEKS", key="REUSE", sub="same item, new value")
    fmt = lambda q: f"{int(300 * q)},000"; SZ = 190
else:
    CAP = [(0, 0, .4, C, ["電車に[忘れた傘]"]), (0, .4, 1.07, C, ["そのあと、[どうなるか]", "知っていますか？"]), (1, 0, .45, C, ["[東京の警察]に届く傘は"]), (1, .45, 1.08, C, ["[1年]で、およそ30万本"]),
        (2, 0, .5, C, ["でも、[持ち主]に戻るのは"]), (2, .5, 1.1, C, ["[100本に1本]ほど"]), (3, 0, .5, C, ["置いておくだけでも"]), (3, .5, 1.1, C, ["[場所と手間]がかかる"]),
        (4, 0, .42, C, ["そこで、[2週間]ほど", "預かったら"]), (4, .42, 1.06, C, ["[中古品のお店]に売る", "鉄道会社もある"]), (5, 0, .45, C, ["[忘れ物]が、雨の日に"]), (5, .45, 1.08, C, ["困った誰かの", "[助けになる]"]),
        (6, 0, .42, C, ["物の価値は", "[届ける相手]で変わる"]), (6, .42, 1.13, C, ["だから今日も、傘は", "[次の出番]を待っています"])]
    TT, TQ, TS = "電車に忘れた傘", "[このあと、どうなる!?]", (118, 108); L = dict(top="およそ", big="30万本", note="※東京 2023年（AFP）", one="100本に1本", two="2週間", key="リユース", sub="もう一度、使う")
    fmt = lambda q: f"{int(30 * q)}万本"; SZ = 210
def draw(im, t):
    e = EV
    if t < S[1] - .15: k = 1 + .025 * math.sin(t * 2 * math.pi); text(im, (540, 205), TT, TS[0], k); text(im, (540, 360), TQ, TS[1], k)
    if hold(t, e["r0"], S[2] - .14): bignum(im, t, e["r0"], e["r1"], L["top"], fmt, L["big"], SZ, L["note"])
    if hold(t, e["one"], S[3] - .14): text(im, (540, 330), f"[{L['one']}]", 165, pop(t, e["one"], .25)); text(im, (540, 1497), L["note"], 36, 1, WH, 6)
    if hold(t, e["week"] - .05, e["buy"] + .2): tag(im, (540, 330), L["two"], 96, pop(t, e["week"] - .05), "#2F80ED")
    if hold(t, e["sunny"] + .25, e["back"] - .1): k = pop(t, e["sunny"] + .25, .25); text(im, (540, 300), f"[{L['key']}]", 190, k); text(im, (540, 445), L["sub"], 60, k)
def s_train(a, b, g=.3):      # ガタンゴトン
    bed(a, b, 60, .05); t = a + .15
    while t < b - .3: s_thud(t, g); s_tick(t, .2); s_thud(t + .14, g * .7); s_tick(t + .14, .14); t += .62
def s_chime(t, g=.16): [add(sfx, t + k * .16, tone(f, .8, .22, BELL), g) for k, f in enumerate((988, 784, 988, 784))]
def sound():
    e = EV; s_chime(0.0, .2); s_whoosh(.72, .9, .45); s_thud(1.12, .6); s_pop(.98, 820, .5); s_boing(1.02, .35); s_train(1.3, S[1] - .15)
    s_scratch(e["gone"] - .05, .35); s_riser(S[1] - .5, S[1] - .02, .45); s_boom(S[1], .6)
    for k in range(26): s_pop(S[1] + .1 + (e["r1"] - S[1] - .2) * k / 26, 300 + 22 * k, .13)
    s_riser(e["r0"], e["r1"], .3); s_boom(e["r1"], 1.0); s_tada(e["r1"] + .05, .2); cuts(S[2:6]); [s_tick(S[2] + .05 + k * .045, .2) for k in range(12)]
    s_whoosh(e["one"], .5, .7); s_ok(e["one"] + .8, .3); s_pop(e["one"] + .85, 700, .35); [s_boing(e["one"] + .6 + k * .1, .09, 130) for k in range(3)]
    t = S[3]
    while t < S[4] - .4: s_thud(t, .2); s_pop(t + .04, rng.uniform(200, 420), .15); t += .13
    s_ng(S[3] + .5, .22)
    for k in range(14): add(sfx, S[4] + .1 + (e["week"] - S[4]) * k / 14, noise(.09, .025, 2), .24)
    s_pop(e["week"] - .02, 560, .45); s_ok(e["week"] + .15, .22); s_reg(e["buy"] - .18, .24); s_whoosh(e["buy"] + .15, .4, .7); s_pop(e["buy"] + .88, 420, .4); s_coin(e["buy"] + .95, 1319, .3)
    bed(S[5] - .1, e["sunny"] + .3, 2, .07, .25); bed(S[5] - .1, e["sunny"] + .3, 12, .04, .25); [s_drip(S[5] + .1 + k * .17, rng.uniform(600, 1200), .1) for k in range(int((e["sunny"] - S[5]) / .17))]
    s_whoosh(e["rain"] - .05, .5, .4); s_pop(e["rain"] + .22, 380, .6); s_tada(e["rain"] + .3, .16); s_boom(e["sunny"] + .22, .8); s_tada(e["sunny"] + .25, .22)
    s_whoosh(e["back"] - .3, .4, .4); s_train(e["back"], END - .8); s_whoosh(END - .72, .7, .4)
def bgm():      # 少しはねるリズム。雨の場面にもなじむ和音
    return groove([(57, 60, 64, 67), (62, 65, 69, 72), (55, 59, 62, 65), (60, 64, 67, 71)], [3, None, 2, 1, None, 2, 0, None], [0, None, 2, 3, None, 1, 2, None], (0, 3, 5), (2, 6), (0, 3, 6), S[1],
        [(EV["r1"] - .16, EV["r1"]), (EV["rain"] - .2, EV["rain"] + .2)], [(EV["back"] - .08, END)], swing=.22)
