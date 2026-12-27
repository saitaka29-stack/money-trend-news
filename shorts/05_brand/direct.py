# 燃やされた高級ブランド品（日本語・英語）：字幕・ラベル・効果音（common/overlay.py から読み込まれる）
EN = W.rstrip("/").endswith("_en"); C = 1640; L = lambda jp, en: en if EN else jp
if EN: CAP = [(0, 0, .5, C, ["This [brand-new] bag"]), (0, .5, 1.1, C, ["could end up", "[in a fire.]"]),
    (1, 0, .3, C, ["One British", "[luxury brand]"]), (1, .3, .74, C, ["destroyed about", "[$37 million] of goods"]), (1, .74, 1.05, C, ["in a [single year]."]),
    (2, 0, 1.15, C, ["Why not just", "put them [on sale]?"]), (3, 0, 1.15, C, ["To protect", "[the brand.]"]),
    (4, 0, .42, C, ["If it gets [cheap],"]), (4, .42, 1.08, C, ["[fewer people] will", "pay full price."]),
    (5, 0, .15, C, ["After a [backlash],"]), (5, .15, .31, C, ["the brand [stopped.]"]), (5, .31, .52, C, ["And in [2026],", "the EU"]), (5, .52, .75, C, ["[banned] big companies"]), (5, .75, 1.04, C, ["from destroying most", "[unsold clothes.]"]),
    (6, 0, .46, C, ["A price is something", "you [protect.]"]), (6, .46, .72, C, ["Now, brands", "must do it"]), (6, .72, 1.15, C, ["[without the fire.]"])]
else: CAP = [(0, 0, .42, C, ["この[新品]のバッグ"]), (0, .42, 1.1, C, ["売れ残ったら", "[燃やされる]かも…"]),
    (1, 0, .42, C, ["実際に、イギリスの", "[高級ブランド]が"]), (1, .42, 1.06, C, ["1年で[約42億円分]の", "商品を処分しました"]),
    (2, 0, .5, C, ["[安く売れば]いいのに"]), (2, .5, 1.12, C, ["なぜでしょう？"]), (3, 0, 1.15, C, ["理由は、[ブランド]を", "守るため"]),
    (4, 0, .42, C, ["[安く]出回ると"]), (4, .42, 1.08, C, ["[高く買う人]が", "減ってしまうから"]),
    (5, 0, .14, C, ["でも[批判]が集まり"]), (5, .14, .33, C, ["ブランドは[中止]"]), (5, .33, .5, C, ["2026年には", "[EU]が"]), (5, .5, .76, C, ["[大企業]による", "売れ残りの服の廃棄を"]), (5, .76, 1.03, C, ["[原則禁止]にしました"]),
    (6, 0, .4, C, ["値段は、[守り方]で", "決まる"]), (6, .4, 1.13, C, ["だから今、[燃やさない]", "守り方が問われています"])]
MUSIC = ([(57, 60, 64, 69), (53, 57, 60, 65), (60, 64, 67, 72), (55, 59, 62, 67)], [0, None, 2, 1, 3, None, 2, None], 2)
def draw(im, t):
    e = EV
    if t < S[0] + D[0] * .97:
        k = 1 + .03 * math.sin(t * 6); text(im, (540, 230), L("新品なのに", "BRAND NEW."), 124, k); text(im, (540, 400), L("[燃やす!?]", "[BURNED!?]"), L(170, 150), k)
    if e["a1"] + .7 < t < e["b0"]:
        u = min(1, (t - e["a1"] - .7) / (D[1] * .5)); u = 1 - (1 - u) ** 2
        tag(im, (540, 210), L("1年で処分した商品", "DESTROYED IN ONE YEAR"), L(58, 54), pop(t, e["a1"] + .7), RE); text(im, (540, 370), L(f"[約{round(42 * u)}億円]", f"[${round(37 * u)} MILLION]"), L(170, 128))
        text(im, (540, 490), L("※2017/18年度・当時の為替で換算", "*Fiscal 2017/18"), 40)
    if e["slam"] < t < e["guard"]: text(im, (540, 330), L("[安売りしない!?]", "[NO SALE!?]"), L(120, 150), pop(t, e["slam"]))
    if e["guard"] + .4 < t < e["c1"]: tag(im, (540, 125), L("ブランドを守る", "PROTECT THE BRAND"), L(84, 72), pop(t, e["guard"] + .4), "#4B5BE0")
    if e["cheap"] < t < e["a5"]:
        x, y = anchor("price", t); u = min(1, max(0, (t - e["cheap"] - .2) / max(.6, e["leave"] - e["cheap"]))); n = [100, 80, 50, 30][min(3, int(u * 3.99))]
        tag(im, (x, 330), L(f"値段 {n}%", f"PRICE {n}%"), 92, 1 + .1 * math.sin(t * 20) * (0 < u < 1), RE if n < 100 else GR); text(im, (540, 215), L("※イメージ", "*Illustration"), 40)
        if t > e["leave"] + .3: text(im, (540, 480), L("[お客さんが減る…]", "[Buyers leave...]"), 88, pop(t, e["leave"] + .3))
    if e["a5"] + .3 < t < e["stop"]: text(im, (540, 300), L("[批判が殺到]", "[BACKLASH]"), 140, pop(t, e["a5"] + .3))
    if e["stop"] < t < e["law"]: tag(im, (540, 300), L("廃棄を中止", "STOPPED"), 110, pop(t, e["stop"]), RE)
    if e["shutt"] < t < e["s6"]: tag(im, (540, 250), L("EU：廃棄は原則禁止", "EU BAN: 2026"), L(80, 96), pop(t, e["shutt"]), "#2F57D9"); text(im, (540, 380), L("※大企業の売れ残りの服・靴など。例外あり", "*Large companies. Some exceptions."), L(42, 46))
    if e["safe"] + .5 < t < END - .35: tag(im, (540, 230), L("学び：値段は守り方で決まる", "LESSON: PROTECT YOUR PRICE"), L(62, 54), pop(t, e["safe"] + .5), GR)
    if t < e["a1"]: text(im, (540, 520), L("※イメージ映像", "*Illustration"), 38)
def fire(a, d, g):
    n = int(d * R); x = np.convolve(rng.standard_normal(n), np.ones(60) / 60, "same") * 3 * (1 + .4 * np.sin(np.arange(n) / R * 9)); x *= np.minimum(1, np.minimum(np.arange(n), n - np.arange(n)) / (R * .15)); add(sfx, a, x, g)
    for _ in range(int(d * 9)): add(sfx, a + rng.random() * d, noise(.03, .004), .14 * rng.random())
def sound():
    e = EV
    fire(0, e["b0"], .22); fire(e["a5"], e["shutt"] - e["a5"], .2); s_whoosh(.05, .5, .6); s_whoosh(e["a1"], .5, .9)
    for k in range(6): s_whoosh(e["a1"] + 1.0 + k * .7, .3, .35)
    s_ok(e["a1"] + .7 + D[1] * .5, .2)
    s_pop(e["b0"] + .02, 420, .3); s_pop(e["b0"] + .37, 480, .3); s_thud(e["slam"], .9); s_ng(e["slam"] + .12, .2); s_whoosh(e["guard"], .4, .5); s_tada(e["guard"] + .4, .12)
    for k in range(6): s_pop(e["cheap"] + .1 + k * .13, 420 + 40 * k, .24)
    n = int(1.0 * R); q = np.geomspace(700, 180, n); add(sfx, e["cheap"] + .3, np.sin(2 * np.pi * np.cumsum(q) / R) * np.sin(np.pi * np.arange(n) / n), .13)
    for k in range(3): s_whoosh(e["leave"] + .1 + k * .28, .35, .5)
    for k in range(4): s_pop(e["a5"] + .5 + k * .1, 600 + 60 * k, .28)
    s_ng(e["stop"], .28); s_thud(e["stop"], .4); s_whoosh(e["law"], .7, .7); s_thud(e["shutt"], 1.0); s_tada(e["shutt"] + .3, .15)
    s_whoosh(e["s6"], .4, .7); s_ok(e["safe"], .18); s_pop(e["new"], 520, .28)
