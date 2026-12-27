# 新幹線：字幕（英語大・日本語小）・ラベル・効果音（common/overlay.py から読み込まれる）
C = 1440
SUB = [(0, 0, 1.1, C, ["This bullet train gets", "cleaned in [7 minutes]"], "この新幹線、7分でピカピカになります"),
    (1, 0, 1.08, C, ["It turns around in Tokyo", "in about [12 minutes]"], "東京駅で折り返す時間は、およそ12分"),
    (2, 0, .55, C, ["Subtract the time", "to get [off and on]..."], "乗り降りの時間を引くと"), (2, .55, 1.08, C, ["Only [7 minutes] left"], "残りは7分だけ"),
    (3, 0, .6, C, ["[Trash, seats,]", "[floors, toilets]"], "ゴミ、座席、床、トイレ"), (3, .6, 1.06, C, ["So much to do!"], "やることは山ほど"),
    (4, 0, 1.08, C, ["So everyone knows", "[their job] in advance"], "だから、誰がどこをやるか、先に決めておく"),
    (5, 0, 1.12, C, ["[Zero] time wasted", "deciding what to do"], "迷う時間が、ゼロになるんです"),
    (6, 0, .5, C, ["Speed isn't rushing.", "It's [dividing the work]."], "速さは、急ぐことではなく、分担で決まる"), (6, .5, 1.1, C, ["And the train leaves", "[right on time]"], "だから今日も、新幹線は時間どおりです")]
MUSIC = ([(60, 64, 67, 72), (65, 69, 72, 76), (57, 60, 64, 67), (55, 59, 62, 67)], [0, 1, 2, 3, None, 2, 3, 1], 4)
def clock(t): 
    r = 420 * (1 - min(1, max(0, (t - EV["go"] - .3) / (EV["done"] - EV["go"] - .4)))); return f"{int(r) // 60}:{int(r) % 60:02d}"
def draw(im, t):
    d = ImageDraw.Draw(im)
    if t < S[1] - .3:
        k = 1 + .04 * abs(math.sin(t * math.pi * 2)); text(im, (540, 230), "[7:00]", 250, k); text(im, (540, 420), "MINUTES. GO!", 100, k)
    if S[1] <= t < S[3] - .25:   # 12分のうち、乗り降りに約5分
        cut = t > S[2] + D[2] * .3; w, x0 = 72, 540 - 6 * 76 + 2
        text(im, (540, 175), "[7] MIN TO CLEAN" if t > S[2] + D[2] * .6 else "[12] MIN STOP", 104, pop(t, S[2] + D[2] * .6 if t > S[2] + D[2] * .6 else S[1]))
        for i in range(12):
            a = S[1] + .15 + i * .05
            if t < a: continue
            off = i >= 7 and cut; dy = 0
            c = "#8E8A99" if off else ("#FFB400" if i >= 7 else GR); x = x0 + i * 76
            d.rounded_rectangle((x - 3, 285 + dy, x + w - 1, 385 + dy), 16, fill=DK); d.rounded_rectangle((x + 2, 290 + dy, x + w - 6, 380 + dy), 13, fill=c)
        if cut: tag(im, (x0 + 9.5 * 76, 445), "OFF & ON ~5 MIN", 42, pop(t, S[2] + D[2] * .3), "#8E8A99")
    if S[3] - .05 < t < S[4] - .25:
        for n, l, u, c in (("junk", "TRASH", 0, "#FF7F11"), ("seat", "SEATS", 1, "#3A86FF"), ("floor", "FLOOR", 2, "#8A5A35"), ("toilet", "TOILET", 3, "#8338EC")):
            if t >= EV["key"][u]: tag(im, anchor(n, t), l, 58, pop(t, EV["key"][u]), c)
    if S[4] < t < EV["go"] + .2:
        for i, (n, l, c) in enumerate((("car0", "CAR 1", "#FF5A5F"), ("car1", "CAR 2", "#E89A00"), ("car2", "CAR 3", "#1FA79A"), ("wc", "TOILET", "#8338EC"))):
            if t >= EV["drop"][i]: x, y = anchor(n, t); tag(im, (x + (-190 if i == 3 else 230), y), l, 52, pop(t, EV["drop"][i]), c)
        text(im, (540, 95), "※Simplified. Usually 1 cleaner per car / 基本は1人1両（イメージ）", 30, stroke=5)
    if EV["go"] + .2 <= t < EV["done"]: text(im, (250, 200), f"[{clock(t)}]", 150)
    if EV["done"] <= t < EV["bye"]: text(im, (540, 260), "[DONE!]", 200, pop(t, EV["done"], .18))
    if EV["bye"] <= t < EV["next"]: text(im, (540, 300), "ON TIME!", 150, pop(t, EV["bye"], .18))
def sound():
    for k in range(6): s_tick(.1 + k * .5, .3)
    s_whoosh(S[1] - .35, .5, .8)
    for k in range(12): s_pop(S[1] + .15 + k * .05, 380 + k * 25, .12)
    s_ng(S[2] + D[2] * .3, .22); s_pop(S[2] + D[2] * .6, 640, .35); s_whoosh(S[3] - .45, .2, .4)
    for k, u in enumerate(EV["key"]): s_pop(u, 420 + 70 * k, .14)
    s_whoosh(S[4] - .2, .45, .8)
    for k, u in enumerate(EV["drop"]): s_thud(u + .06, .5); s_pop(u + .06, 440 + 60 * k, .25)
    s_whoosh(EV["go"], .6, .8); t = EV["go"] + .35
    while t < EV["done"] - .3: g = .25 if t > S[6] else .7; s_tick(t, .22 * g); add(sfx, t + .1, noise(.16, .06, 5), .22 * g); t += .23
    for k in range(6): s_ok(EV["go"] + 1.2 + k * .5, .015)
    s_tada(EV["done"], .2); s_whoosh(EV["bye"] + .1, .7, 1.2); s_ok(EV["bye"], .12); s_whoosh(EV["next"] - .1, .5, .9)
