# 飛行機：漫画の演出・字幕・音（common/manga_overlay.py から読み込まれる）
E_ = EV; C = 1420; BOOM = 1.15
CUTS = [E_["cut"], S[1] - .1, S[2] - .1, S[3] - .1, S[4] - .1, S[5] - .1, S[6] - .1, E_["home"]]
CAP = L([(0, 0, .5, C, ["あなたが[予約した]飛行機"]), (0, .5, 1.1, C, ["[席より多く]", "売られているかも"]),
    (1, 0, .45, C, ["理由は、予約しても"]), (1, .45, 1.1, C, ["[来ない人]がいるから"]),
    (2, 0, .42, C, ["空いたまま飛べば"]), (2, .42, 1.1, C, ["その席の売上は", "[二度と戻らない]"]),
    (3, 0, .52, C, ["[来ない人数]を", "予測して"]), (3, .52, 1.1, C, ["[多めに]", "予約を受ける"]),
    (4, 0, .33, C, ["もし[全員]が来たら"]), (4, .33, 1.1, C, ["[お礼]を払って", "便を変えてもらう"]),
    (5, 0, .56, 1500, ["2023年の夏、国内で", "[乗れなかった人]は"]), (5, .56, 1.1, 1500, ["およそ[18万人に1人]"]),
    (6, 0, .5, C, ["空席は、飛んだ瞬間に", "[価値がゼロ]になる"]), (6, .5, 1.16, C, ["だから今日も、席は", "[多めに売られている]"])],
   [(0, 0, .5, C, ["The flight [you booked]"]), (0, .5, 1.1, C, ["may be sold", "[beyond its seats]"]),
    (1, 0, .3, C, ["Why?"]), (1, .3, 1.1, C, ["Some people book and", "[never show up]"]),
    (2, 0, .5, C, ["If a seat flies [empty]"]), (2, .5, 1.1, C, ["that sale is", "[gone forever]"]),
    (3, 0, .52, C, ["So airlines [predict]", "the no-shows"]), (3, .52, 1.1, C, ["and take", "[extra bookings]"]),
    (4, 0, .42, C, ["If [everyone] shows up"]), (4, .42, 1.1, C, ["they [pay volunteers]", "to switch flights"]),
    (5, 0, .34, 1500, ["In Japan, summer 2023"]), (5, .34, 1.1, 1500, ["only [1 in 180,000]", "was left behind"]),
    (6, 0, .5, C, ["After takeoff, an empty", "seat is [worth nothing]"]), (6, .5, 1.16, C, ["That's why airlines", "[keep overselling]"])])
CAP = [(i, a, b, {0: 1570, 1: 1600, 3: 1600, 4: 1610}.get(i, 1570 if i == 6 and a else y), l) for i, a, b, y, l in CAP]     # 顔に重ならない高さ
BGM = ([(57, 60, 64, 69), (53, 57, 60, 65), (55, 59, 62, 67), (52, 56, 59, 64)], [0, 2, 1, 2, 3, 2, 1, None], 0, E_["cut"], E_["home"], 14)
GAAN = S[4] + .02; DEAD = S[2] + DM[2] * .62; FULL = E_["full"]
hooky = lambda t: t < E_["cut"] or t >= E_["home"]
def base(im, t):
    if hooky(t):
        u = t if t < E_["cut"] else t - E_["home"] + BOOM
        if t < BOOM or t >= END - .55: im = mono(im); b = min(abs(((t if t < BOOM else t - END) % .575) - .08), .2); im = zoom(im, 1.0 + .06 * (1 - b / .2), (540, 900)); rays(im, (540, 860), t, 600)
        else: im = quake(im, u, BOOM); rays(im, (540, 860), t, 640, 60)
        return flash(im, u, BOOM)
    if DEAD <= t < S[3] - .1: im = zoom(mono(im, False), 1.0 + .12 * (t - DEAD), (540, 960)); return im
    if GAAN <= t < E_["env"] - .5: im = quake(im, t, GAAN, .5, 44); im = mono(im) if t < GAAN + .55 else im; rays(im, (540, 800), t, 620, 70)
    if FULL <= t < FULL + .9: im = quake(im, t, FULL, .3, 18); rays(im, (540, 800), t, 760, 60, RE)
    tk = E_["take"]
    if tk + .2 <= t < E_["home"]: im = quake(im, t, tk + .2, 1.2, 12)
    return flash(im, t, GAAN)
def draw(im, t):
    if hooky(t):
        k = 1 + .02 * math.sin(t * 8); big(im, (540, 170), L("その席、", "YOUR SEAT"), L(150, 165), k); big(im, (540, 345), L("[2人]に売れてる!?", "SOLD [TWICE]?!"), L(136, 165), k)
        if t < BOOM or t >= END - .55:
            for a in (.05, .62): onoma(im, (230 if a < .1 else 850, 560), L("ドクン", "BA-DUM"), 120, t, a, .42, -10 if a < .1 else 12, WH)
        else:
            u = t if t < E_["cut"] else t - E_["home"] + BOOM; bubble(im, (285, 600), L(["私の席です!"], ["That's mine!"]), (290, 730), 54, pop(u, BOOM + .1), True); bubble(im, (800, 520), L(["いや、私の!"], ["No, MINE!"]), (800, 730), 54, pop(u, BOOM + .3), True)
        box_text(im, (900 if LANG == "ja" else 880, 1330 - 100), [L("※イメージです", "*Dramatized")], 30, bw=3)
    elif t < S[1] - .1:
        a = E_["cut"] + 1.0; n = int(12 * cl((t - E_["cut"] - .15) / 1.3)); big(im, (540, 190), L(f"席 9 {'<' if t > a else '　'} [予約 {n}]", f"9 SEATS {'<' if t > a else ' '} [{n} SOLD]"), 130, pop(t, E_["cut"] + .1), hi=RE if n > 9 else YE); onoma(im, (780, 1230), L("ドサッ", "THUD!"), 170, t, E_["cut"] + 1.45, .7, 10)
    elif t < S[2] - .1:
        for a, k, dx in zip(E_["nos"], ("s4", "s2"), (0, -40)):
            x, y = anchor(k, t); onoma(im, (x + dx, y - 60), L("ボフッ", "POOF!"), 140, t, a + .02, .4, -10); box_text(im, (x + dx, y + 70), [L("[来ない]", "[NO-SHOW]")], 46, pop(t, a + .42), bw=5)
        big(im, (540, 200), L("予約したのに…", "Booked, but..."), 110, pop(t, S[1]))
    elif t < S[3] - .1:
        if t < DEAD: onoma(im, (240, 330), L("パタパタ", "FLAP FLAP"), 100, t, E_["fly"], DEAD - E_["fly"], 14, WH); big(im, (540, 190), L("[売上]が逃げる!", "There goes [the sale]!"), 110, pop(t, E_["fly"]))
        else: big(im, (540, 230), L("しーん…", "...silence."), 150, 1, WH, face="sfx", rot=4)
    elif t < S[4] - .1:
        x, y = anchor("front", t)
        if t < E_["gone"]: box_text(im, (x, y - 165), [L("[+1人] 多めに予約", "[+1] extra booking")], 56, pop(t, S[3] + .1))
        x, y = anchor("s4", t); onoma(im, (x, y - 40), L("ボフッ", "POOF!"), 140, t, E_["gone"] + .02, .5, -10)
        if E_["sit"] <= t < FULL: onoma(im, (800, 1180), L("ピョン", "HOP!"), 130, t, E_["sit"], .5, -12, WH)
        if t >= FULL: big(im, (540, 230), L("[ぴったり満席!]", "[FULL HOUSE!]"), 160, 1 + .6 * (1 - cl((t - FULL) / .1)), rot=3)
    elif t < S[5] - .1:
        if t < E_["env"] - .45:
            big(im, (540, 210), L("[全員来た!?]", "[EVERYONE CAME?!]"), 170, 1 + .5 * (1 - cl((t - GAAN) / .1)), hi=RE, col=RE, rot=-4)
            inset(im, S[2] + 1.35, (540, 940), 1.25, [(560, 1010), (1030, 960), (1030, 1300), (600, 1330)], pop(t, GAAN + .3)); onoma(im, (260, 1180), L("ガーン", "SHOCK!"), 150, t, GAAN + .3, .9, 12, WH)
        else:
            x, y = anchor("crew", t); bubble(im, (L(700, 700), 330), L(["お礼を", "お渡しします"], ["We'll pay you", "to switch!"]), (x, y - 40), 58, pop(t, E_["env"]) if t < E_["swap"] + .3 else 0)
            if t > E_["swap"] + .5: big(im, (540, 230), L("[解決!]", "[SOLVED!]"), 170, pop(t, E_["swap"] + .5), rot=3)
    elif t < S[6] - .1:
        a = S[5] + DM[5] * .5; x, y = anchor("one", t); n = int(180000 * cl((t - S[5] - .6) / (a - S[5] - .4)) ** 2)
        if t > S[5] + .5: big(im, (540, 170), L("国内の旅客", "Passengers in Japan"), 90, pop(t, S[5] + .5)); big(im, (540, 330), L(f"約[{n // 10000}万]人" if n >= 10000 else f"約[{n}]人", f"~[{n:,}]"), 190)
        if t > a + .1: big(im, (540, 520), L("乗れなかったのは[1人]", "left behind: [1]"), 100, pop(t, a + .1), hi=RE); d = ImageDraw.Draw(im); r = 150 + 12 * math.sin(t * 9); [d.ellipse((x - r - w, y - r + 60 - w, x + r + w, y + r + 60 + w), outline=c, width=q) for w, c, q in ((6, DK, 26), (0, RE, 14))]
        box_text(im, (540, 1665), L(["※2023年7〜9月、国土交通省の資料から計算", "協力して便を変えた人は含みません"], ["*Jul-Sep 2023, from Japan transport ministry data.", "Excludes volunteers who switched flights."]), 32, bw=3)
    else:
        k = E_["take"]; v = int(100 * (1 - cl((t - k - .25) / .9))); z = t > k + 1.15; big(im, (540, 760 if z else 190), L("空席の価値", "Empty seat value"), 110, pop(t, S[6])); big(im, (540, 980 if z else 380), f"[{v}%]", 300 if z else 230, 1 + (.5 * (1 - cl((t - k - 1.15) / .12)) if t > k + 1.15 else 0), hi=RE if v < 50 else YE)
        onoma(im, (300, 1200), L("ゴォォォ", "WHOOOSH"), 170, t, k + .1, 1.3, 14, WH)
def sound():
    for a in (.05, .62): s_heart(a)
    s_heart(END - .53, .9); s_rise(BOOM - .4, .32, .22); s_don(BOOM, .9); s_ng(BOOM + .32, .22)
    for i in range(12): s_pop(E_["cut"] + .5 + i * .11 + (.25 if i > 8 else 0), 380 + i * 40, .22, (i % 3 - 1) * .6)
    s_don(E_["cut"] + 1.95, .45); s_scratch(S[1] - .02, .25)
    for a, p in zip(E_["nos"], (0, .6)): s_puff(a, .6, p)
    for k in range(7): s_whoosh(E_["fly"] + k * .19, .28, .16, -.5 + k * .15)
    s_coin(E_["fly"], .16); hush(DEAD, S[3] - .1); s_wind(DEAD, S[3] - DEAD, .2); s_gaan(DEAD, .1)
    s_pop(S[3] + .1, 600); s_puff(E_["gone"], .6); s_whoosh(E_["sit"], .4, .5); s_don(FULL, .4); s_tada(FULL + .05)
    hush(S[4] - .22, GAAN + .55); s_don(GAAN, 1); s_gaan(GAAN + .3, .34)
    for k in range(3): s_heart(GAAN + .55 + k * .5, .45)
    s_coin(E_["env"], .2, .5); s_coin(E_["env"] + .25, .16, .5, 1.12); s_whoosh(E_["off"], .3, .4); s_whoosh(E_["swap"], .35, .5); s_tada(E_["swap"] + .55, .12)
    a = S[5] + DM[5] * .5
    for k in range(26): s_tick(S[5] + .6 + (a - S[5] - .4) * (k / 26) ** .7, .16, math.sin(k))
    hush(a - .12, a + .25); s_rise(a - .9, .75, .16); s_don(a + .1, .7)
    s_roar(E_["take"] - .3, 2.4, .8); s_scratch(E_["take"] + 1.1, .16); s_don(E_["take"] + 1.18, .5); s_rise(E_["home"] - .5, .42, .2); s_don(E_["home"], .7)
