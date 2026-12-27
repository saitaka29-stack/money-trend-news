# コンテナ：字幕・ラベル・効果音（common/overlay.py から読み込まれる）。作業フォルダの名前が en なら英語版
EN = W.rstrip("/").endswith("en"); C = 1640
CAP = [(0, 0, .5, C, ["This boring", "[metal box]"]), (0, .5, 1.06, C, ["changed [everything]", "you buy"]),
    (1, 0, .7, C, ["Before it, workers", "loaded ships [by hand]"]), (1, .7, 1.07, C, ["[one piece]", "at a time"]),
    (2, 0, .36, C, ["In [1956], that cost"]), (2, .36, 1.07, C, ["almost [$6]", "a ton"]),
    (3, 0, .52, C, ["Then a trucking boss", "had an [idea]"]), (3, .52, 1.07, C, ["Just load", "[the whole box!]"]),
    (4, 0, .5, C, ["The cost reportedly", "dropped to"]), (4, .5, 1.07, C, ["about", "[16 cents]"]),
    (5, 0, .42, C, ["Today, the", "[same box] fits"]), (5, .42, 1.07, C, ["the [ship], the [train]", "and the [truck]"]),
    (6, 0, .3, C, ["Make things", "[fit together]"]), (6, .3, .63, C, ["and everything", "[moves faster]"]), (6, .63, 1.08, C, ["That's how one box", "[moves the world]"])] if EN else [
    (0, 0, .5, C, ["この地味な[鉄の箱]が"]), (0, .5, 1.06, C, ["世界の買い物を", "[変えました]"]),
    (1, 0, .58, C, ["昔は、荷物を", "[ひとつずつ]"]), (1, .58, 1.07, C, ["[人の手]で船に", "積んでいたんです"]),
    (2, 0, .69, C, ["[1956年]、その費用は"]), (2, .69, 1.07, C, ["1トン", "[およそ6ドル]"]),
    (3, 0, .74, C, ["そこで運送会社の", "社長が[ひらめきます]"]), (3, .74, 1.07, C, ["[箱ごと]", "積めばいい！"]),
    (4, 0, .62, C, ["すると費用は", "[約16セント]まで"]), (4, .62, 1.07, C, ["下がった", "と言われています"]),
    (5, 0, .4, C, ["今では", "[同じ形の箱]が"]), (5, .4, 1.07, C, ["[船]にも[列車]にも", "[トラック]にも載ります"]),
    (6, 0, .55, C, ["[形をそろえれば]", "仕事は速くなる"]), (6, .55, 1.08, C, ["今日もこの箱が", "[世界を回しています]"])]
MUSIC = ([(60, 64, 67, 72), (57, 60, 64, 69), (65, 69, 72, 77), (55, 59, 62, 67)], [0, 2, 1, None, 3, None, 2, 1], 2)
SUBJ = ("SHIP", "TRAIN", "TRUCK") if EN else ("船", "列車", "トラック")
def note(im, s):                                         # 小さな注意書き
    ImageDraw.Draw(im).text((540, 1800), s, font=font(34), fill=WH, stroke_width=6, stroke_fill=DK, anchor="mm")
def draw(im, t):
    if t < EV["drop"]:
        k = 1 + .03 * math.sin(t * 6)
        text(im, (540, 200), "THIS BOX" if EN else "ただの鉄の箱が", 124, k); text(im, (540, 350), "[CHANGED THE WORLD]" if EN else "[世界を変えた!?]", 84 if EN else 130, k)
    a, b = EV["coin"][-1] + .1, S[3] - .1
    if S[1] + .3 < t < S[2] - .1: tag(im, (540, 260), "BEFORE 1956" if EN else "昔の積み込み", 64, pop(t, S[1] + .3), "#A8642A")
    if a < t < b: x, y = anchor("big", t); tag(im, (x, y - 40), "$5.83 / ton" if EN else "1トン 約5.83ドル", 62, pop(t, a), RE)
    a = EV["swap"] + .55
    if a < t < S[5] - .2: x, y = anchor("cent", t); tag(im, (x, y + 300), "$5.83 → $0.16", 84, pop(t, a), GR)
    if EV["coin"][0] < t < b or S[4] + D[4] * .5 < t < S[5] - .2: note(im, "*Cost of loading cargo onto a ship. Widely cited estimate." if EN else "※船に積む費用の比較。広く引用されている試算です")
    for n, s, u in zip(("ship", "train", "truck"), SUBJ, EV["ride"]):
        if u <= t < S[6] + D[6] * .4: x, y = anchor(n, t); tag(im, (x + (330 if n != "ship" else 0), y + (70 if n != "ship" else -30)), s, 52, pop(t, u), "#7A3FF2")
def sound():
    s_thud(.05, .4); s_whoosh(EV["drop"], .6, .8); s_thud(EV["drop"] + .65, .5)
    t = S[1] + .4
    while t < S[2] - .1: s_tick(t, .14); t += math.pi / 11
    for k in range(6): s_pop(EV["drop"] + 1.05 + k * .45, 300 + k * 25, .22)
    for k, u in enumerate(EV["coin"]): add(sfx, u, tone(1200 + k * 90, .35, .08, BELL), .16)
    s_ng(EV["coin"][-1] + .35, .22); s_ok(EV["idea"], .2); s_whoosh(EV["fall"] - .35, .4, .4); s_thud(EV["fall"], .8)
    for k, u in enumerate(EV["load"]): s_pop(u + .3, 380 + k * 45, .26)
    s_thud(EV["close"], .35); s_whoosh(EV["lift"], .5, .7); s_whoosh(EV["lift"] + .9, .35, .6); s_thud(EV["set"], .7)
    s_whoosh(EV["swap"], .6, .6)
    for k in range(16): add(sfx, EV["swap"] + .5 + k * .035, tone(2000 + (k % 4) * 160, .2, .04, BELL), .07)
    s_tada(EV["swap"] + 1.05); s_whoosh(S[5] - .1, .35, .8)
    for k, u in enumerate(EV["ride"]): s_thud(u, .4); s_ok(u + .05, .12)
    for k, u in enumerate(EV["stack"]): s_thud(u + .25, .35); s_pop(u + .25, 420 + k * 70, .25)
    s_whoosh(EV["off"], .5, .6); s_whoosh(EV["rise"], .6, .8); s_tada(EV["rise"] + .75, .12)
