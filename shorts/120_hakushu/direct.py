# 拍手屋：字幕・ラベル・音（common/overlay.py から読み込まれる）。拍手の音と動きは曲の拍に合わせてある
exec(open(HERE + "/sounds.py").read())
C = 1590; B = EV["bt"]; FZ, JO, HM = EV["freeze"], EV["join"], EV["home"]
CAP = [(0, .53, 1.04, C, ["お金で", "[買われた拍手]です"]),
    (1, 0, .45, C, ["[1820年]、パリに"]), (1, .45, 1.07, C, ["[拍手する人]を", "送りこむ会社ができた"]),
    (2, 0, .40, C, ["劇場が注文すると"]), (2, .40, 1.07, C, ["客席にこっそり", "[プロがまぎれこむ]"]),
    (3, 0, .45, C, ["大声で[笑う役]に"]), (3, .45, 1.08, C, ["ハンカチで", "[泣くふりをする役]"]),
    (4, 0, .40, C, ["まわりが拍手すると"]), (4, .40, 1.0, C, ["つい、自分も", "[叩きたくなる]"]),
    (5, 0, .45, C, ["これが[社会的証明]"]), (5, .45, .80, C, ["ほかの人の", "[反応を見て]"]), (5, .80, 1.07, C, ["人は決める"]),
    (6, 0, .58, C, ["[星の数]も[行列]も", "まず疑う"]), (6, .58, 1.1, C, ["その拍手、[本物]とは", "限りません"])]
MUSIC = ()
def draw(im, t):
    if t < S[1] - .2:
        k = 1 + .05 * (1 - abs(math.sin(math.pi * t / B))); text(im, (540, 230), "この拍手", 150, k); text(im, (540, 410), "[有料!?]", 190, k)
    if S[1] + .1 < t < S[2] - .2: tag(im, (540, 250), "1820年 パリ", 84, pop(t, S[1] + .1), RE); text(im, (540, 90), "※イメージです", 34, stroke=5)
    for k, a in enumerate(EV["sit"]):
        if a < t < S[3] - .15: x, y = anchor(f"p{k + 1}" if k != 1 else "p2", t); tag(im, (x, y - 60), "プロ", 44, pop(t, a), RE)
    if S[3] + .3 < t < EV["cry"] - .05: tag(im, (540, 330), "笑う役", 100, pop(t, S[3] + .3), "#FF7A00")
    if EV["cry"] + .35 < t < S[4] - .1: tag(im, (540, 330), "泣く役", 100, pop(t, EV["cry"] + .35), "#2F7BF6")
    if FZ + .25 < t < JO: text(im, (540, 380), "社会的証明", 150, pop(t, FZ + .25), YE)
    if JO <= t < S[6] - .1: text(im, (540, 380), "[パチパチ!]", 160, pop(t, JO))
    if EV["stars"] + 1.7 < t < HM - .1: text(im, (540, 330), "[それ、本物?]", 140, pop(t, EV["stars"] + 1.7))
def sound():
    k = 0
    while k * B < END - .05:                                   # 1人の拍手
        t = k * B
        if t < S[1] - .2 or t > HM + .1: s_clap(t, 1.5)
        k += 1
    for j in range(3): s_coin(EV["paid"] + j * B, .22)
    s_whoosh(S[1] - .35, .6); [s_pop(S[1] + .6 + j * .5, 380 + 80 * j, .35) for j in range(3)]
    for j, a in enumerate(EV["sit"]): s_whoosh(a - .55, .35, .4); s_pop(a + .03, 420 + 90 * j, .4)
    s_lol(S[3] + .05, "man2", .55, .95, D[3] * .45); c = EV["cry"] + .4
    for j in range(3): add(sfx, c + j * .42, ha(520 - 50 * j, .30, "e", 1.15), .15)
    w = EV["wave"]; s_crowd(w, FZ, .15, 300, 2.4); t = math.ceil(w / (B / 2)) * B / 2
    while t < FZ - .03: s_clap(t, .2, 6); t += B / 2
    sfx[:] = room(sfx, .30); mute(sfx, FZ, FZ + .05, .01); mute(sfx, FZ, EV["turn"] - .3)                                # ぴたっと止まる
    for d in (EV["turn"] - .28, EV["turn"]): add(sfx, d, tone(62, .3, .07), .9); add(sfx, d + .16, tone(55, .3, .07), .7)
    s_crowd(JO, S[6] - .1, .12, 240, .15); [s_clap(JO + j * B / 2, .4, 7) for j in range(int((S[6] - .1 - JO) / (B / 2)))]
    for j in range(5): s_pop(EV["stars"] + j * .13, 500 + 70 * j, .3)
    s_whoosh(EV["stars"] + D[6] * .31, .4, .4); s_ng(EV["stars"] + D[6] * .40, .3); s_whoosh(HM - .1, .5, .5)
def music():
    b_ = np.zeros(N); rt = [55, 55, 65.4, 49]; mel = [0, None, 7, None, 12, 7, None, 10]
    for q in range(64):
        T = q * B; r = rt[(q // 4) % 4]; add(b_, T, kick(), .75); add(b_, T + B / 2, bassn(r), .30); add(b_, T + B * .75, bassn(r * 2, .12), .2); add(b_, T + B / 2, noise(.05, .012), .05)
        if q % 2: s_clap(T, .28, 6, b_)
        if q % 8 == 7: s_clap(T + B / 2, .35, 3, b_); s_clap(T + B * .75, .35, 3, b_)
        for h in (0, 1):
            m = mel[(q * 2 + h) % 8]
            if m is not None: add(b_, T + h * B / 2, pluck(r * 8 * 2 ** (m / 12)), .17)
    b_ *= .68; mute(b_, 0, S[1] - .25); mute(b_, FZ, JO); mute(b_, HM, END + 1, .15); return b_
