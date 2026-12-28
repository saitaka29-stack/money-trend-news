# 噴水：字幕・ラベル・効果音・曲
import os
EN = os.path.basename(os.path.normpath(W)) == "en"
exec(open(os.path.join(V, "../common/sounds.py")).read())
C = 1640
if EN:
    CAP = [(0, 0, .6, C, ["You toss a [coin]", "into a fountain"]), (0, .6, 1.08, C, ["So [who gets it?]"]), (1, 0, .52, C, ["At one [famous fountain]", "in Rome"]), (1, .52, 1.06, C, ["the coins get", "[collected regularly]"]),
        (2, 0, .45, C, ["In just [one year]"]), (2, .45, 1.06, C, ["it added up to"]), (3, 0, .5, C, ["It goes to [a charity]"]), (3, .5, 1.08, C, ["that helps", "[people in need]"]),
        (4, 0, .5, C, ["So your coin", "can [end up as food]"]), (4, .5, 1.08, C, ["in a", "[free supermarket]"]), (5, 0, .46, C, ["[Small amounts],", "from lots of people"]), (5, .46, 1.06, C, ["Donations and subscriptions", "[work the same way]"]),
        (6, 0, .5, C, ["Small money gets", "[strong in a crowd]"]), (6, .53, 1.14, C, ["And that's why the coins", "[keep waiting] underwater"])]
    TT, TQ, TS = "COINS IN A FOUNTAIN", "[Who gets them?]", (80, 120); L = dict(ch="CHARITY", don="DONATIONS", sub="SUBSCRIPTIONS", top="ABOUT", big="€1.4 million", note="* Trevi Fountain, 2022 (Reuters)", key="SMALL x MANY = BIG")
    fmt = lambda q: f"€{1.4 * q:.1f} million"; SZ, KZ = 140, 84
else:
    CAP = [(0, 0, .43, C, ["噴水に投げた[コイン]"]), (0, .43, 1.08, C, ["あれ、[誰のもの]に", "なると思う？"]), (1, 0, .43, C, ["ローマの", "[有名な噴水]では"]), (1, .43, 1.1, C, ["定期的に", "[集められています]"]),
        (2, 0, .62, C, ["その額、[1年]で"]), (2, .62, 1.06, C, ["日本円で", "[2億円以上]"]), (3, 0, .3, C, ["受け取るのは"]), (3, .3, 1.1, C, ["[困っている人]を", "助ける団体"]),
        (4, 0, .39, C, ["1枚は[小さなお金]でも"]), (4, .39, 1.08, C, ["集まると、誰かの", "[食べ物]になる"]), (5, 0, .42, C, ["[小さな金額]を", "たくさんの人から"]), (5, .42, 1.05, C, ["寄付も、月額サービスも", "[同じ考え方]です"]),
        (6, 0, .42, C, ["小さなお金は", "[集まると強い]"]), (6, .42, 1.14, C, ["だから今日も、コインは", "[水の中で待っています]"])]
    TT, TQ, TS = "噴水に投げたコイン", "[誰のもの!?]", (108, 168); L = dict(ch="慈善団体", don="寄付", sub="月額サービス", top="およそ", big="140万ユーロ", note="※トレビの泉 2022年（ロイター）", key="少額 × 多人数")
    fmt = lambda q: f"{int(14 * q) * 10}万ユーロ"; SZ, KZ = 150, 130
def draw(im, t):
    e = EV
    if t < S[1] - .15: k = 1 + .025 * math.sin(t * 2 * math.pi); text(im, (540, 215), TT, TS[0], k); text(im, (540, 385), TQ, TS[1], k)
    if hold(t, e["r0"], S[3] - .14): bignum(im, t, e["r0"], e["r1"], L["top"], fmt, L["big"], SZ, L["note"])
    if hold(t, at_(3, .3), S[4] - .14): tag(im, (540, 420), L["ch"], 84, pop(t, at_(3, .3)), "#FF3D7F")
    if hold(t, e["sec"], S[6] - .12):
        tag(im, (270, 400), L["don"], 54 if EN else 66, pop(t, e["sec"]), "#FF3D7F"); tag(im, (765, 400), L["sub"], 54 if EN else 66, pop(t, e["sec"] + .35), "#2F80ED")
    if hold(t, e["hit"], e["back"] - .1): text(im, (540, 380), f"[{L['key']}]", KZ, pop(t, e["hit"], .25))
at_ = lambda i, k: S[i] + D[i] * k
def sound():
    e = EV; s_splash(.03, 1.0); bed(0, e["q"], 220, .05); s_bub(.25, 9, .16); s_thud(e["land"], .3); s_bub(e["land"], 5)
    s_pop(e["q"], 620, .4); s_boing(e["q"] + .05, .3); s_bub(e["q"] + .2, 6, .12); s_riser(S[1] - .5, S[1] - .02, .45); s_boom(S[1], .6)
    bed(S[1] - .1, S[2] - .1, 5, .035); [s_drip(S[1] + .2 + k * .19, 420 + 60 * (k % 4), .22) for k in range(int((S[2] - S[1] - .4) / .19))]; [s_coin(S[1] + .5 + k * .3, PEN5[(k * 2) % 9 + 1], .13) for k in range(int((S[2] - S[1] - .8) / .3))]
    cuts(S[2:6]); roll(e["r0"], e["r1"]); s_riser(e["r0"], e["r1"], .3); s_boom(e["r1"], 1.0); s_reg(e["r1"], .28); s_tada(e["r1"] + .05, .2)
    if not EN: s_pop(at_(2, .64), 760, .4); s_ok(at_(2, .64) + .08, .2)
    for k, g in enumerate(e["got"]): s_whoosh(g - .5, .2, .4); s_coin(g, PEN5[k * 2 + 1], .3)
    s_ok(at_(3, .3), .22)
    for k, g in enumerate(e["turn"]): s_riser(g - .4, g, .18); s_pop(g, 400 + 140 * k, .5); s_ok(g + .05, .24); s_boing(g + .1, .14, 300)
    a, b = S[5] + .1, e["sec"] + .3
    for k in range(21): s_coin(a + .45 + (b - a) * k / 21, PEN5[k // 2], .1 + .004 * k)
    s_pop(e["sec"], 520, .4); s_pop(e["sec"] + .35, 660, .4); s_whoosh(S[6] - .1, .4, .4); s_boom(e["hit"], 1.1); s_tada(e["hit"] + .03, .2)
    s_splash(e["back"] - .08, .7); bed(e["back"], END, 220, .05); [s_bub(e["back"] + .4 + k * .8, 4, .13) for k in range(int((END - e["back"] - .6) / .8))]
def bgm():      # 水辺の陽気な曲。水の中ではオルゴールだけになる
    return groove([(60, 64, 67, 71), (65, 69, 72, 76), (62, 65, 69, 72), (55, 59, 65, 67)], [2, None, 3, 2, None, 1, None, 0], [0, 2, None, 3, 1, None, 2, 3], (0, 3, 4, 7), (2, 6), (0, 3, 4, 7), S[1],
        [(EV["r1"] - .16, EV["r1"]), (EV["hit"] - .2, EV["hit"])], [(EV["back"] - .08, END)])
