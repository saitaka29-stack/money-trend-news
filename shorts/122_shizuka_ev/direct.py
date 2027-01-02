# 静かすぎる電気自動車：字幕・ラベル・音。前半は静けさ、装置がついてから曲が始まる
exec(open(HERE + "/sounds.py").read())
C = 1590; B = EV["bt"]; AT, BK, NO, HM = EV["att"], EV["back"], EV["notice"], EV["home"]
CAP = [(0, .54, 1.1, C, ["でも、[音がしません]"]),
    (1, 0, .75, C, ["電気自動車は、", "[ゆっくり走る]と"]), (1, .75, 1.09, C, ["とても[静か]"]),
    (2, 0, .36, C, ["乗る人には[うれしい]"]), (2, .40, 1.08, C, ["でも、歩く人は", "[気づけません]"]),
    (3, 0, .51, C, ["[目の不自由な人]たち", "からも"]), (3, .51, 1.07, C, ["[危ない]という声が"]),
    (4, 0, .75, C, ["そこで国は、わざと", "[音を出す装置]を"]), (4, .75, 1.07, C, ["[義務]にした"]),
    (5, 0, .58, C, ["発進から[時速20km]まで"]), (5, .58, .79, C, ["[バック]のときも"]), (5, .79, 1.06, C, ["[自動]で鳴ります"]),
    (6, 0, .50, C, ["[長所]も、相手が変われば", "[短所]になる"]), (6, .50, 1.08, C, ["だから今日も、静かな車は", "[歌っています]"])]
MUSIC = ()
def draw(im, t):
    if t < S[1] - .15: text(im, (540, 230), "うしろに車!", 150, 1 + .03 * math.sin(t * 7)); text(im, (540, 400), "[でも無音!?]", 160, pop(t, S[0] + D[0] * .42))
    if S[1] + .55 < t < S[2] - .3:
        x, y = anchor("ev", t); tag(im, (x - 90, y - 190), "シーン…", 60, pop(t, S[1] + .55), "#14A89A"); x, y = anchor("gas", t); tag(im, (x + 10, y - 290), "ブルルン!", 60, pop(t, S[1] + .85), "#FF7A00")
    if S[2] + .35 < t < EV["safe"] - .05: text(im, (540, 330), "[快適〜♪]", 140, pop(t, S[2] + .35))
    if EV["safe"] + .5 < t < S[3] - .2: text(im, (540, 300), "[うしろ!!]", 190, pop(t, EV["safe"] + .5) * (1 + .04 * math.sin(t * 25)))
    if S[3] + D[3] * .5 < t < S[4] - .2: text(im, (540, 330), "[危ない!]", 170, pop(t, S[3] + D[3] * .5))
    if NO < t < NO + .9: text(im, (540, 330), "[気づいた!]", 150, pop(t, NO))
    if NO + .9 <= t < BK: tag(im, (540, 330), f"時速 {round(20 * max(0, min(1, (t - S[5]) / max(.1, BK - .35 - S[5]))))} km", 100, 1, "#14A89A")
    if BK <= t < S[6] - .15: tag(im, (540, 330), "バック", 100, pop(t, BK), RE)
    if AT + .5 < t < HM: text(im, (540, 90), "※音や装置の形はイメージです", 34, stroke=5)
def step(a, b, g=.3):
    t = a
    while t < b: add(sfx, t, tone(150, .08, .018) + .6 * noise(.08, .012, 4), g); t += math.pi / 11 * 1.0
def sound():
    step(.05, S[1] - .1, .5); s_whoosh(S[1] - .2, .3, .6)
    n = int((S[2] + .1 - EV["gas"]) * R); t = np.arange(n) / R; f = 46 + 14 * np.minimum(1, t / .8) + 30 * np.clip((t - t[-1] + .6) / .6, 0, 1); ph = np.cumsum(f) / R      # ガソリン車
    x = np.tanh(3 * sum(np.sin(2 * np.pi * k * ph) / k for k in range(1, 9))) * (.7 + .3 * np.sin(2 * np.pi * 13 * t)); add(sfx, EV["gas"], x * np.minimum(1, t / .7) * np.minimum(1, (t[-1] - t) / .25), .13)
    s_ok(S[2] + .35); s_ng(EV["safe"] + .5, .35); step(EV["safe"] + .4, S[3] - .2, .35)
    u = S[3] + .5
    for k in range(4): add(sfx, u + k * .5, tone(900, .05, .012) + .5 * noise(.05, .008), .22)                                    # 杖の音
    s_ng(S[3] + D[3] * .5, .22); s_pop(S[4] + .1, 420, .4); s_thud(EV["stamp"], 1.0); add(sfx, EV["stamp"], noise(.1, .02, 3), .4)
    s_whoosh(AT - .25, .5, .5); s_ok(AT + .3, .3)
    add(sfx, AT + .35, hum(S[5] + .35 - AT, 180, 330), .24); add(sfx, S[5] + .1, hum(BK - .2 - S[5], 200, 430, .6), .24)
    s_pop(NO, 640, .5); s_pop(NO + .1, 860, .5); t = BK + .1
    while t < S[6] - .4: add(sfx, t, hum(.34, 420, 400), .28); t += B
    s_tada(S[6] + .05); s_whoosh(HM - .05, .4, .8); step(HM + .8, END - .02, .45)
def music():
    b_ = np.zeros(N); f = lambda m: 440 * 2 ** ((m - 69) / 12); ch = [(48, 55, 60, 64), (43, 50, 59, 62), (45, 52, 60, 64), (41, 48, 57, 60)]; mel = [72, 76, 79, 76, 71, 74, 79, None, 72, 76, 81, 79, 77, 76, 72, None]
    soft = np.zeros(N)
    for q in range(64):
        T = q * B; c = ch[(q // 4) % 4]; add(b_, T, kick(), .7); add(b_, T + B / 2, noise(.05, .012), .07); add(b_, T, bassn(f(c[0] - 12), .2), .22); add(b_, T + B / 2, bassn(f(c[0]), .15), .24)
        if q % 2: s_clap(T, .2, 4, b_)
        m = mel[q % 16]
        if m: add(b_, T, hum(B * .95, f(m) * .97, f(m), .1), .13); add(b_, T, pluck(f(m), .5, .16), .24)                                                           # 車の音がメロディになる
        for k in (0, 1): add(b_, T + k * B / 2, pluck(f(c[1 + (q + k) % 3] + 12)), .14); add(soft, T + k * B / 2, tone(f(c[1 + (q + k) % 3] + 12), .4, .1, MAR), .15)
    b_ *= .62; mute(b_, 0, AT + .3); mute(b_, HM + .5, END + 1, .4); mute(soft, 0, S[1] - .1); mute(soft, EV["safe"], S[3]); mute(soft, AT + .3, END + 1); return b_ + soft
