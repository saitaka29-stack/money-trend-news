# カードの残高：漫画の演出・字幕・音（common/manga_overlay.py から読み込まれる）
E_ = EV; C = 1440; WK = E_["wake"]; HIT = E_["hit"]
CUTS = [E_["cut"], S[1] - .1, S[2] - .1, S[3] - .1, S[4] - .1, S[5] - .1, S[6] - .1, E_["home"]]
CAP = L([(0, 0, .5, 1520, ["財布で眠る", "[カードの残高]"]), (0, .5, 1.1, C, ["いつか[会社の売上]に", "なるかも"]),
    (1, 0, .5, C, ["カードに[入金]した時点では"]), (1, .5, 1.1, C, ["[まだ売上ではない]"]),
    (2, 0, .36, C, ["会社にとっては"]), (2, .36, 1.1, C, ["あとで商品を渡す", "[約束]"]),
    (3, 0, .55, C, ["でも、[ずっと使われない]", "お金が"]), (3, .55, 1.1, C, ["[必ず]出てくる"]),
    (4, 0, .42, C, ["その[見込み分]を"]), (4, .42, 1.1, C, ["会社は[売上にできる]", "場合がある"]),
    (5, 0, .42, C, ["ある[世界的なカフェ]では"]), (5, .42, 1.1, C, ["その額、年に", "[およそ2億ドル]"]),
    (6, 0, .52, C, ["小さな[使い忘れ]も", "集まれば[大きな売上]"]), (6, .52, 1.14, 1520, ["だから今日も、残高は", "[財布で眠っている]"])],
   [(0, 0, .5, 1520, ["The money left on", "your [gift card]"]), (0, .5, 1.1, C, ["could end up as", "[company revenue]"]),
    (1, 0, .55, C, ["When you [load a card]"]), (1, .55, 1.1, C, ["it [isn't a sale] yet"]),
    (2, 0, .36, C, ["To the company"]), (2, .36, 1.1, C, ["it's a [promise] to give", "you something later"]),
    (3, 0, .45, C, ["But [some] of that money"]), (3, .45, 1.1, C, ["[never gets used]"]),
    (4, 0, .42, C, ["And companies can often"]), (4, .42, 1.1, C, ["count that leftover", "as [revenue]"]),
    (5, 0, .4, C, ["At one [global coffee chain]"]), (5, .4, 1.1, C, ["that's about", "[$200 million a year]"]),
    (6, 0, .5, C, ["[Tiny leftovers] add up", "to [big money]"]), (6, .5, 1.14, 1520, ["And yours is [still asleep]", "in your wallet"])])
CAP = [(i, a, b, {1: 1660, 2: 1660, 3: 1660, 4: 1640, 5: 1470}.get(i, (1600 if a else 1560) if i == 0 else y), l) for i, a, b, y, l in CAP]     # 顔に重ならない高さ
BGM = ([(62, 65, 69, 74), (58, 62, 65, 70), (60, 64, 67, 72), (57, 61, 64, 69)], [0, None, 2, 1, 3, None, 2, 1], 0, E_["cut"], E_["home"], 13)
hooky = lambda t: t < E_["cut"] or t >= E_["home"]; NIGHT = S[3] + DM[3] * .5; ZM = S[5] + DM[5] * .52
def night(im, k): return ImageEnhance.Brightness(im).enhance(k)
def base(im, t):
    if hooky(t):
        if t < WK or t >= E_["home"]:
            u = t if t < WK else t - END; b = min(abs((u % .4) - .06), .15); im = zoom(mono(im, False), 1 + .05 * (1 - b / .15) * (t < WK or t > END - .8), (540, 960)); return night(im, .62)
        im = quake(im, t, WK, .5, 40); im = mono(im) if t < WK + .5 else im; rays(im, (540, 960), t, 600, 90); return flash(im, t, WK)
    if E_["rej"] <= t < E_["rej"] + .6: im = quake(im, t, E_["rej"], .4, 26); rays(im, (540, 900), t, 640, 60); return flash(im, t, E_["rej"])
    if NIGHT <= t < S[4] - .1: return night(mono(im, False), 1 - .4 * cl((t - NIGHT) / .4))
    if HIT - .28 <= t < HIT: return mono(im)
    if HIT <= t < HIT + 1.3: im = quake(im, t, HIT, .55, 55); rays(im, (540, 1000), t, 640, 90 if t < HIT + .6 else 40, RE); return flash(im, t, HIT, .16)
    if ZM <= t < ZM + .5: im = quake(im, t, ZM, .4, 28)
    return im
def draw(im, t):
    if hooky(t):
        k = 1 + .02 * math.sin(t * 8)
        if t < E_["cut"] or t >= END - .45: big(im, (540, 170), L("忘れた残高、", "WHO KEEPS"), L(140, 160), k); big(im, (540, 340), L("[誰のもの!?]", "[YOUR MONEY?!]"), L(176, 170), k)
        if t < WK:
            for a in (.05, .45): onoma(im, (860 if a < .1 else 230, 620), L("ドクン", "BA-DUM"), 120, t, a, .34, -10 if a < .1 else 12, WH)
        elif t < E_["cut"]: onoma(im, (250, 1290), L("ギロッ", "GLARE!"), 170, t, WK, 1.3, 12); bubble(im, (640, 590), L(["残り83円…", "忘れてるよね?"], ["83 cents left...", "You forgot me."]), (560, 800), 62, pop(t, WK + .15), True)
        elif t < END - .45:
            for i in range(3): u = ((t * .9 + i / 3) % 1); big(im, (700 + 90 * u + i * 30, 640 - 280 * u), "Z", 70 + 90 * u, 1, WH, face="sfx", rot=12)
    elif t < S[1] - .1: x, y = anchor("card", t); big(im, (540, 210), L("もしかして…", "What if..."), 120, pop(t, E_["cut"] + .1)); onoma(im, (250, 1260), L("チャリン", "CHA-CHING"), 120, t, E_["cut"] + .35, .9, 10)
    elif t < S[2] - .1:
        r = E_["rej"]
        if t < r: big(im, (540, 210), L("[入金!]", "[LOAD IT UP!]"), 160, pop(t, S[1]), rot=-3); onoma(im, (860, 700), L("チャリン", "CLINK"), 110, t, S[1] + .45, .8, -10, WH)
        else: big(im, (540, 210), L("売上[ではない!]", "[NOT] a sale!"), 150, 1 + .6 * (1 - cl((t - r) / .1)), hi=RE, rot=-3); onoma(im, (800, 640), L("カキーン", "CLANG!"), 160, t, r, .8, -12)
    elif t < S[3] - .1:
        g = E_["give"]; x, y = anchor("cup", t); bubble(im, (470, 400), L(["あとで", "渡すからね!"], ["I owe you", "one later!"]), (540, 640), 66, pop(t, S[2] + .3)); box_text(im, (x - 30, y - 90), [L("[約束]", "[PROMISE]")], 66, pop(t, g))
    elif t < S[4] - .1:
        for i in range(4): u = ((t * .55 + i / 4) % 1); big(im, (200 + i * 210 + 60 * u, 900 - 420 * u), "Z", 60 + 80 * u, 1, WH, face="sfx", rot=12)
        if t < NIGHT: big(im, (540, 210), L("[1年後…]", "[ONE YEAR LATER...]"), 140, pop(t, S[3] + .05))
        else: big(im, (540, 230), L("しーん…", "...forgotten."), 150, 1, WH, face="sfx", rot=4)
    elif t < S[5] - .1:
        if t < HIT - .28: big(im, (540, 210), L("使われない[見込み分]", "Expected [leftover]"), 105, pop(t, S[4] + .1))
        elif t < HIT: inset(im, S[3] + .8, (540, 1050), 1.5, [(60, 90), (1020, 60), (1020, 470), (60, 540)], pop(t, HIT - .28, .1)); big(im, (880, 200), "[!?]", 200, 1, hi=RE, rot=-10)
        else:
            k = 1 + 1.4 * (1 - cl((t - HIT) / .12)); L_ = Image.new("RGBA", (L(620, 860), 330), (0, 0, 0, 0)); d = ImageDraw.Draw(L_); w = L_.width; d.rounded_rectangle((6, 6, w - 6, 324), 30, fill=(255, 255, 255, 245), outline=RE, width=22); d.text((w / 2, 160), L("売 上", "REVENUE"), font=font(L(210, 165)), fill=RE, anchor="mm"); stamp(im, L_, (540, 390), k, 9)
            onoma(im, (830, 720), L("ドンッ!!", "STAMP!!"), 180, t, HIT + .05, 1.0, -10)
        box_text(im, (540, 1800), [L("※国やカードの種類によって扱いは異なります", "*Rules vary by country and card type")], 32, bw=3)
    elif t < S[6] - .1:
        if t < ZM - .1: n = int(200 * cl((t - S[5] - .2) / (ZM - S[5] - .4)) ** 2); big(im, (540, 230), L(f"[{n / 100:.1f}億]ドル", f"[${n}M]"), 190, pop(t, S[5] + .15))
        else: big(im, (540, 110), L("年に およそ", "EVERY YEAR"), 90); big(im, (540, 262), L("[2億ドル]", "[$200,000,000]"), 190, 1 + .7 * (1 - cl((t - ZM) / .12)) if t >= ZM else .9)
        box_text(im, (540, 1645), [L("※会社の年次報告書にもとづく2025年度の額。約2.2億ドル", "*Fiscal 2025, based on the company's annual report: about $222M")], 32, bw=3)
    else: big(im, (540, 110), L("ちりも積もれば…", "Small change..."), 100, pop(t, S[6])); big(im, (540, 258), L("[山となる!]", "[BIG MONEY!]"), 160, pop(t, S[6] + 1.0), rot=-3); onoma(im, (250, 640), L("ジャラジャラ", "KA-CHING!"), 110, t, S[6] + .4, 1.6, 14, WH)
def sound():
    for a in (.05, .45): s_heart(a, .95)
    s_heart(END - .75, .5); s_heart(END - .37, .8); s_don(WK, .9); s_gaan(WK + .02, .3); s_scratch(E_["cut"] - .05, .22)
    for i in range(4): s_coin(E_["cut"] + .35 + i * .13, .13, i * .4 - .6, 1 + .06 * i)
    for i in range(4): s_coin(S[1] + .45 + i * .22, .15, -.3, 1 + .08 * i)
    r = E_["rej"]; s_rise(r - .5, .42, .2); hush(r - .08, r + .4); s_don(r, .55); add(sfx, r, tone(1480, 1.2, .3, BELL), .3); add(hall, r, tone(1480, 1.2, .3, BELL), .3); s_whoosh(r + .1, .4, .6, .7)
    s_whoosh(S[2] + .15, .3, .5); s_pop(S[2] + .6, 500); s_tada(E_["give"], .12)
    hush(S[3] - .15, S[4] - .1, .0); s_wind(S[3], DM[3], .28)
    for k in range(6): s_tick(S[3] + .1 + k * .45, .3, -.5 if k % 2 else .5)
    s_gaan(NIGHT, .1)
    for i in range(10): s_coin(S[4] + .35 + i * .1, .08, (i % 4 - 1.5) * .4, 1 + .04 * i)
    hush(HIT - .3, HIT + .3); s_heart(HIT - .27, .5); s_don(HIT, 1.1); s_coin(HIT + .3, .24); s_tada(HIT + .55, .1)
    for k in range(28): s_coin(S[5] + .15 + k * .075, .045, math.sin(k * 2), 1 + (k % 5) * .06)
    s_rise(ZM - .75, .65, .22); hush(ZM - .08, ZM + .25); s_don(ZM, .8); s_tada(ZM + .1)
    for k in range(20): s_coin(S[6] + .2 + k * .12, .06, math.sin(k * 1.7), .95 + (k % 6) * .05)
    h = E_["home"]; s_rise(h - .4, .35, .16); s_page(h, .3); s_wind(h, END - h, .22); s_gaan(h, .1)
