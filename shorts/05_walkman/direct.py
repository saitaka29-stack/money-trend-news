# 初代ウォークマンの穴が2つある理由：背景・描き文字・字幕・効果音（common/page.py から読み込まれる）
s, c, b1, P_ = S, C, 1610, PAGES
def cap(i, a, z, ja, y=b1): return (s[i] + D[i] * a - (.02 if a == 0 else 0), s[i] + D[i] * z, y, ja)
J = [cap(0, 0, .52, ["1979年の", "[初代ウォークマン]"]), cap(0, .52, 1.04, ["イヤホンの穴が", "[2つ]ありました"], 1740),
    cap(1, 0, .5, ["音楽は、", "[家のオーディオ]で"]), cap(1, .5, 1.05, ["聴くのが", "[当たり前]だった時代"]),
    cap(2, 0, .3, ["ソニーの", "[創業者のひとり]は"], 1700), cap(2, .3, .56, ["試作機を", "[家に持ち帰って]"], 1700), cap(2, .56, 1.04, ["[自分で]", "使ってみました"], 1720),
    cap(3, 0, .42, ["そこで", "思いついたのが"], 1700), cap(3, .42, 1.04, ["[2人で]仲良く", "聴けたらいいのに"], 1720),
    cap(4, 0, .46, ["だから穴を", "[2つ]にして"], 1700), cap(4, .46, 1.04, ["つけたまま[話せる]", "[ボタン]まで付けました"], 1740),
    cap(5, 0, .4, ["その後、", "穴は[1つ]に"], 1700), cap(5, .4, 1.04, ["[外で音楽を聴く]文化は", "残りました"], 1720),
    cap(6, 0, .2, ["[自分で使う]と、"]), cap(6, .2, .52, ["[足りない物]が見える"]), (c["day"], c["loop"], b1, ["ヒントは、", "[使う人の毎日]にある"])]
E_ = [cap(0, 0, .42, ["The [first Walkman],", "in 1979,"]), cap(0, .42, .84, ["had [two]", "headphone jacks"], 1740), cap(0, .84, 1.05, ["[But why?]"], 1740),
    cap(1, 0, .55, ["Back then, you listened", "to music [at home]"]), cap(1, .55, 1.05, ["on a [big stereo]"]),
    cap(2, 0, .32, ["One of [Sony's founders]"], 1700), cap(2, .32, .62, ["took the prototype", "[home]"], 1700), cap(2, .62, 1.04, ["and [tried it]", "himself"], 1720),
    cap(3, 0, .36, ["And he had", "an [idea]"], 1700), cap(3, .36, 1.04, ["What if [two people]", "could listen?"], 1720),
    cap(4, 0, .48, ["So they added a", "[second jack]"], 1700), cap(4, .48, 1.04, ["and a button to [talk]", "with headphones on"], 1740),
    cap(5, 0, .56, ["Later models had", "just [one jack]"], 1700), cap(5, .56, 1.04, ["but [music outdoors]", "was here to stay"], 1720),
    cap(6, 0, .26, ["[Use] your own product"]), cap(6, .26, .53, ["and you'll see", "[what's missing]"]), (c["day"], c["loop"], b1, ["The best ideas hide", "in [everyday life]"])]
CAP = E_ if EN else J
def sunset(k): return rays((540, 1050), "#FFB35C", "#FF8A5C", n=22)
_bg = {}
def BG(n, k, t):
    if n == "holes" and t < c["two"]: n = "loop"
    if n == "plug" and t >= c["plug"]: n = "party"
    if n == "see" and t >= c["see"]: n = "seen"
    k = k if n in ("holes", "why", "idea", "party", "seen") else 0; q = (n, k)
    if q not in _bg:
        _bg[q] = {"loop": lambda: tone("#FFE9A8", "#FF9D5C"), "holes": lambda: focus((540, 900), "#FFD23F", k, r0=.30), "why": lambda: focus((540, 1450), "#7FE0D0", 9 + k, n=90, r0=.22), "home": lambda: tone("#F6E3C0", "#D9A66B"),
            "carry": lambda: tone("#BFE6F5", "#FFFFFF"), "tryon": lambda: rays((540, 1420), "#FFF0B0", "#FFD84D"), "alone": lambda: tone("#E7DFF2", "#B7A8D0"), "idea": lambda: focus((540, 1420), "#FFFFFF", 20 + k, n=90, r0=.22),
            "plug": lambda: tone("#E7DFF2", "#FFFFFF"), "party": lambda: party(k), "talk": lambda: tone("#FFE3EE", "#FF9DB6"), "onej": lambda: tone("#FFFFFF", "#9ED8E8"), "out": lambda: tone("#7CCBF2", "#FFF6DF"),
            "see": lambda: tone("#FFFFFF", "#F2C98A"), "seen": lambda: focus((540, 960), "#FFE36B", 50 + k, n=100, r0=.30, col="#FFFFFF"), "day": lambda: rays((540, 1000), "#FFE9A8", "#FFB35C", n=22)}[n]()
    return _bg[q]
def party(k):
    im = Image.new("RGB", (X, Y)); d = ImageDraw.Draw(im); o = (540, 1000); cs = ("#FF6F91", "#FFC21A", "#5FD68A", "#4FB8F0", "#B98BFF", "#FF9A4D")
    for i in range(24): u = 2 * math.pi * (i + k * .33) / 24; v = u + math.pi / 12; d.polygon([o, (o[0] + 2600 * math.cos(u), o[1] + 2600 * math.sin(u)), (o[0] + 2600 * math.cos(v), o[1] + 2600 * math.sin(v))], fill=cs[i % 6])
    return im
PAST = {"home", "carry", "tryon", "alone", "idea", "plug"}
def LAY(im, n, t):
    """昔の場面は白黒漫画。2本目を挿した瞬間、色がつく"""
    if n not in PAST: return im
    return mono(im, 1 if t < c["plug"] else 0)
def POST(im, t):
    x = t - c["plug"]
    if 0 <= x < .1: return Image.blend(retro(im, t), Image.new("RGB", (X, Y), "#FFFFFF"), .85 * (1 - x / .1))
    return retro(im, t)
SHAKE = [(c["hit"], 36), (c["two"], 26), (c["two"] + .16, 26), (c["idea"] + .1, 20), (c["plug"], 46), (c["talk"] + .1, 12), (c["one"], 24), (c["see"], 26), (c["day"], 20)]
def draw(im, t, k):
    w = 3 * (k - 1); n = next(i for i in reversed(range(len(P_))) if t >= P_[i]["start"] - 1e-6)
    if n in (0, 8):
        a = c["two"]
        if n == 8 or t < a:
            if n == 8 or t < c["hit"]: lett(im, (540, 230), tx("この機械…", "THIS THING..."), 130, 1, "#FFFFFF", -3, .4, BL)
            else: lett(im, (540, 230), tx("何かヘン!?", "NOTICE IT?"), 170, stampk(t, c["hit"]), YE, -3 + w * .4, .7, RE)
        else:
            star(im, (540, 215), 500, 180, stampk(t, a), RE, 20, k); lett(im, (540, 215), tx("穴が2つ!?", "TWO HOLES?!"), 200, stampk(t, a), YE, -4 + w * .5, .7)
            for i in (0, 1):
                x, y = anchor(f"holes.j{i}", t); q = stampk(t, a + .16 * i)
                if t < c["why"]: lett(im, (x + (-150 if i == 0 else 150), y - 40), "12"[i], 150, q, "#FFFFFF", (-10, 10)[i] + w, 0, RE)
        if n == 0 and t > c["why"] + .1: lett(im, (tx(265, 200), 1150), tx("なんで？", "WHY?"), 120, pop(t, c["why"] + .12), "#7FE3FF", 10 + w)
    elif n == 1: lett(im, (540, 180), tx("音楽＝家で聴く", "MUSIC = HOME"), 135, stampk(t, s[1]), YE, -3 + w * .3, .4, RE); lett(im, (tx(200, 220), 480), tx("ズンチャ♪", "BOOM CHA"), 84, pop(t, s[1] + .5), "#FFFFFF", 10 + w)
    elif n == 2:
        if t < c["tryon"]: lett(im, (540, 180), tx("家で試そう！", "LET'S TEST IT"), 135, stampk(t, s[2] + D[2] * .28), YE, -3, .5, RE)
        else: lett(im, (540, 180), tx("自分で使う", "TRY IT YOURSELF"), 150, stampk(t, c["tryon"]), YE, -3 + w * .3, .5, RE); lett(im, (215, 1090), tx("ノリノリ♪", "GROOVY"), 92, pop(t, c["tryon"] + .3), PK, 10 + w)
    elif n == 3:
        x, y = anchor("alone.gal", t); balloon(im, (770, 190), [tx("つまんない…", "I'm bored...")], 62, pop(t, s[3] + .12), (x, y - 5))
        if t > c["idea"] + .1: lett(im, (270, 1100), tx("ピコーン!!", "BING!!"), 110, stampk(t, c["idea"] + .12), YE, -8 + w)
    elif n == 4:
        a = c["plug"]
        if t < a: lett(im, (540, 200), tx("もう1つ…", "ONE MORE..."), 130, pop(t, s[4] - .05), "#FFFFFF", -3, .4, BL)
        else: star(im, (540, 220), 480, 180, stampk(t, a), "#FFFFFF", 18, k); lett(im, (540, 220), tx("カチッ!!", "CLICK!!"), 210, stampk(t, a), RE, 5 + w * .5, .8)
        if t > c["talk"] + .15: balloon(im, (270, 1130), [tx("ねぇねぇ", "Hey!")], 58, pop(t, c["talk"] + .2), (250, 1290)); balloon(im, (815, 1110), [tx("なに？", "Yeah?")], 58, pop(t, c["talk"] + .6), (830, 1290))
    elif n == 5:
        if t >= c["one"]: lett(im, (540, 190), tx("穴は1つに", "JUST ONE"), 160, stampk(t, c["one"]), "#FFFFFF", -3 + w * .4, .5, BL)
        if t > c["out"] + .1: lett(im, (345, 985), tx("外で音楽♪", "ANYWHERE!"), 115, stampk(t, c["out"] + .1), YE, -5 + w * .5, .6, RE)
    elif n == 6:
        a = c["see"]
        if t < a: lett(im, (540, 220), tx("自分で使うと…", "USE IT..."), 135, stampk(t, s[6]), "#FFFFFF", -3, .4, BL)
        else: star(im, (540, 235), 505, 185, stampk(t, a), RE, 20, k); lett(im, (540, 235), tx("見えた!!", "I SEE IT!!"), 200, stampk(t, a), YE, 4 + w * .5, .7)
    elif n == 7: lett(im, (540, 250), tx("ヒントは毎日に", "IT'S IN DAILY LIFE"), 150, stampk(t, c["day"]), YE, -3 + w * .3, .5, RE)
# ---------- 音 ----------
def clunk(t, g=.5, pan=0): x = tm(.12); add(t, (np.sin(2 * np.pi * 210 * x) * env(x, .02) + .8 * (nz(.12) - lp(nz(.12), 3)) * env(x, .008)), g, pan); add(t + .055, (np.sin(2 * np.pi * 140 * x) * env(x, .03) + .5 * nz(.12) * env(x, .01)), g * .8, pan)
def rewind(t, d, g=.1): x = tm(d); f = 700 + 900 * x / d; add(t, (np.sin(2 * np.pi * np.cumsum(f) / R) * (.5 + .5 * np.sin(2 * np.pi * 38 * x)) + .4 * lp(nz(d), 4)[:len(x)]) * np.minimum(1, x / .04) * np.minimum(1, (d - x) / .04), g)
def BGM():
    """昔の場面はラジカセのようにこもった片寄りの音。2本目を挿した瞬間、左右に広がる"""
    CH = [(60, 64, 67, 71), (57, 60, 64, 67), (62, 65, 69, 72), (55, 59, 62, 65)]; b = music(CH, 2, [(0, c["hit"]), (c["two"] - .12, c["two"] + .2), (c["plug"] - .32, c["plug"]), (c["see"] - .15, c["see"]), (c["loop"], END)])
    n = 2 * round(END / 1.86 / 2); bar = END / n; pad = np.zeros((N, 2)); hz = lambda m: 440 * 2 ** ((m + 2 - 69) / 12)
    for i in range(n):      # 左右でわずかに音程をずらした厚い和音
        x = tm(bar); e = np.minimum(1, x / .03) * np.exp(-x * .7) * np.minimum(1, (bar - x) / .03); k = int(i * bar * R)
        for p in CH[i % 4]:
            for ch, d in ((0, .997), (1, 1.003)): y = sum(np.sin(2 * np.pi * hz(p) * d * h * x) / h for h in (1, 2, 3)) * e * .035; y = y[:N - k]; pad[k:k + len(y), ch] += y
    b = b + pad; a = c["plug"]; t = np.arange(N) / R; old = (t > s[1] - .16) & (t < a); m = b.mean(1); m = lp(lp(m, 34), 34) * 1.5; h = rng.standard_normal(N) * .006      # こもった音＋テープの「サー」
    o = np.stack([m * 1.1 + h, m * .35 + h], 1); b[old] = o[old]; b[t >= a] *= 1.25; b[~old & (t < a)] *= 1.0; return b
def sound():
    h = c["hit"]; s_whoosh(.05, .4, .3); clunk(h, .9); s_boom(h, .7); [(s_ban(c["two"] + i * .16, .75, (-.7, .7)[i]), s_bell(c["two"] + i * .16, (988, 1319)[i], .22, .18, (-.8, .8)[i])) for i in (0, 1)]; s_whoosh(c["why"] - .12, .3, .2); s_pop(c["why"] + .12, 420, .35)
    rewind(P_[1]["start"] - .12, .42, .13); clunk(s[1] + .22, .55); s_ban(s[1], .4)
    s_paper(P_[2]["start"], .4); [s_ban(s[2] + .1 + i * .285, .16, (-.2, .2)[i % 2]) for i in range(int((c["tryon"] - s[2]) / .285))]; clunk(c["tryon"] - .05, .7); s_ban(c["tryon"] + .05, .5)
    s_paper(P_[3]["start"], .4); s_wah(s[3] + .12, .14); s_whoosh(c["idea"] - .12, .3, .2); s_tada(c["idea"] + .1, .2); s_ban(c["idea"] + .1, .5)
    a = c["plug"]; s_whoosh(a - .3, .55, .3, .5); clunk(a, 1.); s_boom(a, .9); s_kira(a + .06, .16); s_tada(a + .1, .2)
    s_whoosh(c["talk"] - .12, .3, .2); s_ban(c["talk"] + .03, .5); [clunk(c["talk"] + .18 + i * .8, .5) for i in range(max(1, int((P_[5]["start"] - c["talk"]) / .8)))]; s_pop(c["talk"] + .2, 480, .35, -.6); s_pop(c["talk"] + .6, 620, .35, .6)
    s_paper(P_[5]["start"], .4); s_pop(c["one"], 800, .5, .4); s_ban(c["one"], .5); s_whoosh(c["out"] - .12, .35, .22); s_ban(c["out"] + .08, .55)
    s_paper(P_[6]["start"], .4); clunk(s[6], .5); s_boom(c["see"], .9); s_ban(c["see"], .6); s_kira(c["see"] + .1); s_ban(c["day"], .6); s_tada(c["day"] + .05, .16); rewind(c["loop"] - .05, .5, .14)
