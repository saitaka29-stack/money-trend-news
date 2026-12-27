# 新幹線：字幕・ラベル・効果音（common/overlay.py から読み込まれる）。EN=英語版
C = 1600
if EN:
    CAP = [(0, .45, 1.07, C, ["spotless in just", "[seven minutes]"]), (1, 0, .42, C, ["At [Tokyo Station]"]), (1, .42, 1.08, C, ["it turns around", "in [about twelve]"]),
        (2, 0, .5, C, ["Take out", "[boarding time]"]), (2, .5, 1.08, C, ["only [seven]", "are left"]), (3, 0, 1.15, C, ["So [how] do", "they do it?"]),
        (4, 0, .34, 1690, ["They [split the work]"]), (4, .34, 1.06, 1690, ["Basically, one person", "takes [one car]"]),
        (5, 0, .5, C, ["[Trash], [seats],", "[lost items]"]), (5, .5, 1.05, C, ["Every job is", "[already decided]"]),
        (6, 0, .56, C, ["Speed comes from", "[never having to guess]"]), (6, .56, 1.01, C, ["That's how the train", "[leaves on time]"])]
    HOOK, BAR, WHAT, CAR = ("7 minutes left", "[Can they do it!?]"), ("Off", "Clean", "On"), ("Trash", "Seats", "Lost items"), "Car"
    NOTE = "*Typical Tokyo Station turnaround (JR East)"
else:
    CAP = [(0, .45, 1.07, C, ["[たった7分]で", "ピカピカになります"]), (1, 0, .6, C, ["[東京駅]で", "折り返す時間は"]), (1, .6, 1.1, C, ["[およそ12分]"]),
        (2, 0, .3, C, ["[乗り降り]を引くと"]), (2, .3, 1.08, C, ["掃除に使えるのは", "[7分だけ]"]), (3, 0, 1.15, C, ["どうやって", "[間に合わせるの？]"]),
        (4, 0, .48, 1690, ["答えは、[分担]"]), (4, .48, 1.06, 1690, ["基本は、", "[1人が1両]を受け持つ"]),
        (5, 0, .56, C, ["[ゴミ]も、[座席]も、", "[忘れ物]も"]), (5, .56, 1.07, C, ["[やること]が", "決まっている"]),
        (6, 0, .53, C, ["速さは、[迷わない仕組み]", "で作れる"]), (6, .53, 1.01, C, ["だから今日も、新幹線は", "[時間どおり]です"])]
    HOOK, BAR, WHAT, CAR = ("残り7分の新幹線", "[間に合う!?]"), ("降りる", "掃除", "乗る"), ("ゴミ", "座席の向き", "忘れ物"), "号車"
    NOTE = "※東京駅・JR東日本の折り返しの目安"
MUSIC = ([(62, 66, 69, 74), (57, 61, 64, 69), (59, 62, 66, 71), (55, 59, 62, 67)], [0, 1, 2, 1, 3, 1, 2, 1], 0)
def clock(im, sec, y=250, k=1):
    s = f"{int(sec) // 60}:{int(sec) % 60:02d}"; d = ImageDraw.Draw(im); w, h = 250 * k, 105 * k
    d.rounded_rectangle((540 - w, y - h, 540 + w, y + h), 45, fill=DK, outline=WH, width=8)
    d.text((540, y - 6), s, font=font(max(8, int(165 * k))), fill=RE if sec < 60 else YE, anchor="mm")
def draw(im, t):
    if t < S[1] - .15 or t >= EV["back"]:
        clock(im, 420 if t < EV["sweep"] or t >= EV["back"] else 420 * max(0, 1 - (t - EV["sweep"]) / (S[1] - .35 - EV["sweep"])))
    if t < S[0] + D[0] * .45: k = 1 + .03 * math.sin(t * 6); text(im, (540, 1560), HOOK[0], 118, k); text(im, (540, 1715), HOOK[1], 135, k)
    if S[1] + D[1] * .5 < t < S[3] - .15:                                     # 12分の内訳
        d = ImageDraw.Draw(im); x = 90; u = min(1, (t - S[1] - D[1] * .5) / .5); y = 300
        d.rounded_rectangle((x - 12, y - 72, x + 924, y + 72), 40, fill=DK, outline=WH, width=6)
        split = t > S[2] - .1
        for m, n, c, l in ((2, 0, "#3A86FF", BAR[0]), (7, 2, "#FF7F11", BAR[1]), (3, 9, "#7B4DFF", BAR[2])):
            a, b = x + n * 75, x + (n + m) * 75; hot = n == 2 and t > S[2] + D[2] * .45
            if split:
                d.rounded_rectangle((a + 5, y - 56, b - 5, y + 56), 24, fill=c if hot or t < S[2] + D[2] * .45 else "#5A6072")
                d.text(((a + b) / 2, y - 4), str(m), font=font(92 if hot else 74), fill=YE if hot else WH, anchor="mm"); tag(im, ((a + b) / 2, y + 125), l, 42, 1, c)
        if not split: d.rounded_rectangle((x, y - 58, x + 912 * u, y + 58), 28, fill="#FFB400"); text(im, (540, y - 4), "12 min" if EN else "12分", 105)
        text(im, (540, 90), NOTE, 38, stroke=5)
    if S[3] - .15 <= t < S[4] - .15: clock(im, 420 - (t - S[3]) * 25, 250, 1 + .04 * math.sin(t * 14))
    if S[5] <= t < S[6] - .15:
        for i, (w, a) in enumerate(zip(WHAT, (S[5] + .15, EV["turn"], EV["lost"]))):
            if t > a: tag(im, (540, 170 + i * 118), "✓ ".replace("✓ ", "") + w, 62, pop(t, a), GR)
    if EV["go"] < t < EV["back"]: clock(im, 0); 
def sound():
    n = 9
    for k in range(n): s_whoosh(EV["sweep"] + k * (S[1] - EV["sweep"] - .3) / n, .22, .22)
    for k in range(int((S[1] - .3) * 6)): s_tick(k / 6, .09)
    s_ok(S[1] - .35, .2); s_whoosh(S[1] - .1, .7, 1.1); s_pop(S[1] + D[1] * .5, 520, .4)
    for k in range(3): s_pop(S[2] + k * .12, 400 + k * 90, .3)
    s_thud(S[2] + D[2] * .45, .45); s_ng(S[3], .16)
    for k in range(int(D[3] * 6)): s_tick(S[3] + k / 6, .14)
    for k, a in enumerate(EV["join"]): s_pop(a + .25, 380 + k * 70, .32)
    for k in range(6): s_whoosh(S[4] + D[4] * .45 + k * .33, .16, .25)
    for k in range(5): s_whoosh(S[5] + k * .22, .22, .2)
    for a in (S[5] + .15, EV["turn"], EV["lost"]): s_ok(a, .15)
    for k in range(9): s_tick(EV["turn"] + k * .09, .15)
    s_tada(EV["lost"] + .5); s_pop(S[6] + .3, 480, .25)
    add(sfx, EV["go"] - .35, tone(660, .3, .12, BELL), .16); add(sfx, EV["go"] - .15, tone(880, .4, .15, BELL), .16); s_whoosh(EV["go"], .8, 1.3)
