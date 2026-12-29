# 敵が減ると速くなるゲーム：背景・描き文字・字幕・効果音（common/page.py から読み込まれる）
from board import alive
s, c, b1 = S, C, 1610; NAVY = "#141033"; P_ = PAGES
def cap(i, a, z, ja, y=b1): return (s[i] + D[i] * a - (.02 if a == 0 else 0), s[i] + D[i] * z, y, ja)
J = [cap(0, 0, .46, ["敵を倒すほど、", "なぜか[速くなる]"]), cap(0, .46, 1.02, ["1978年の、", "あの[名作ゲーム]です"], 1720),
    cap(1, 0, .55, ["実はこれ、", "[機械の限界]から"]), cap(1, .55, 1.05, ["生まれたと", "言われています"]),
    cap(2, 0, .36, ["当時の", "[コンピューター]は"]), cap(2, .36, 1.04, ["敵を一度に[1体ずつ]しか", "動かせませんでした"]),
    cap(3, 0, .42, ["[55体]いると…"], 1700), cap(3, .42, 1.04, ["全員が一歩進むだけで", "[大仕事]"], 1700),
    cap(4, 0, .5, ["敵が減ると、", "[仕事も減って]"], 1700), cap(4, .5, 1.0, ["どんどん", "[速くなる]！"], 1700),
    cap(5, 0, .55, ["作った人は、これを", "[直さず]"]), cap(5, .55, 1.04, ["[ドキドキする仕掛け]", "として残しました"], 1700),
    cap(6, 0, .3, ["[弱点]は、"]), cap(6, .3, .52, ["見方を変えれば", "[武器]になる"]), (c["last"], c["loop"], b1, ["だから[最後の1体]が、", "一番[こわい]んです"])]
E_ = [cap(0, 0, .62, ["The more you shoot,", "the [faster] they get"]), cap(0, .62, 1.05, ["[Why?]"], 1740),
    cap(1, 0, .45, ["In this [1978]", "arcade classic,"]), cap(1, .45, 1.05, ["it reportedly began as", "a [hardware limit]"]),
    cap(2, 0, .5, ["The computer could", "only move"]), cap(2, .5, 1.05, ["[one alien] at a time"]),
    cap(3, 0, .42, ["With [55 aliens],"], 1700), cap(3, .42, 1.05, ["a single step", "took [forever]"], 1700),
    cap(4, 0, .6, ["Fewer aliens,", "[less work]"], 1700), cap(4, .6, 1.0, ["so they", "[sped up]!"], 1700),
    cap(5, 0, .52, ["The creator", "[didn't fix it]"]), cap(5, .52, 1.05, ["because it made the", "game [more exciting]"], 1700),
    cap(6, 0, .4, ["A [weakness]"]), cap(6, .4, .58, ["can become your", "[best feature]"]), (c["last"], c["loop"], b1, ["The [last one]", "is the [scariest]"])]
CAP = E_ if EN else J
STAR = np.random.default_rng(3).uniform(0, 1, (90, 3))
def space(k, lines=None, seed=0):
    im = focus(lines, NAVY, seed + k, n=70, r0=.30, col="#3B2F86") if lines else Image.new("RGB", (X, Y), NAVY); d = ImageDraw.Draw(im)
    for x, y, r in STAR: q = 3 + int(r * 6); d.rectangle((x * X, y * Y, x * X + q, y * Y + q), fill=("#FFFFFF", "#8FE8FF", "#FFD23F")[int(r * 9) % 3])
    return im
CRT = {"rush", "loop", "many", "few", "solo", "last"}
_bg = {}
def BG(n, k, t):
    if n == "rush" and t < c["hit"]: n = "loop"
    k = k if n in ("rush", "last", "boy", "run", "thrill", "weak", "weap") else 0
    if n == "weak" and t >= c["flip"]: n = "weap"
    if n == "run" and t < c["run"]: n, k = "run0", 0
    q = (n, k)
    if q not in _bg:
        _bg[q] = {"rush": lambda: space(k, (540, 1000)), "loop": lambda: space(0), "many": lambda: space(0), "few": lambda: space(0), "solo": lambda: space(0), "last": lambda: space(k, (540, 980), 30),
            "boy": lambda: focus((540, 1400), "#FFD23F", 5 + k, n=90, r0=.24), "cab": lambda: tone("#FFF3DC", "#F2B66B"), "one": lambda: tone("#0F4F45", "#2F9E77"), "tired": lambda: tone("#C9C3DA", "#7D74A8"),
            "run": lambda: speed("#FFE36B", k), "run0": lambda: tone("#FFF6DF", "#FFE36B"), "maker": lambda: tone("#FFF6DF", "#9ED8C6"), "thrill": lambda: focus((540, 1420), "#FF9DB6", 11 + k, n=90, r0=.24, col="#FFFFFF"),
            "weak": lambda: tone("#D9DEE8", "#93A0B8"), "weap": lambda: focus((540, 960), "#FF7A3D", 40 + k, n=100, r0=.30, col="#FFE36B")}[n]()
    return _bg[q]
def speed(bg, k):
    im = Image.new("RGB", (X, Y), bg); d = ImageDraw.Draw(im); g = np.random.default_rng(60 + k)
    for _ in range(46): y, w, x, l = g.uniform(0, Y), g.uniform(3, 15), g.uniform(-300, X), g.uniform(300, 1000); d.polygon([(x, y), (x + l, y - w / 2), (x + l, y + w / 2)], fill=INK)
    return im
_scan = {}
def LAY(im, n, t):
    """ブラウン管の画面：走査線・にじみ・丸いふち"""
    if n not in CRT: return im
    h = im.height
    if h not in _scan:
        yy, xx = np.mgrid[0:h, 0:X].astype(np.float32); v = 1 - .55 * np.clip(((xx / X - .5) ** 4 + (yy / h - .5) ** 4) * 16 - .25, 0, 1); _scan[h] = ((np.where(yy % 8 < 3, .72, 1.06)) * v)[..., None]
    a = np.asarray(im, np.float32); a = a * _scan[h]; b = int((t * .35 % 1) * h); a[b:b + 130] *= 1.13
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
def POST(im, t): return retro(im, t)
SHAKE = [(c["hit"], 44), (c["q"], 20), (c["boy"] + .1, 14), (c["limit"], 26), (c["tired"], 18), (c["run"], 16), (c["keep"], 28), (c["thrill"], 14), (c["flip"], 40), (c["loop"], 10)]
DOT = f"{W}/../fonts/DotGothic16-Regular.ttf"
def hud(im, y, a, b, col="#8FE8C6", size=64):
    d = ImageDraw.Draw(im); f = font(DOT, size); d.text((70, y), a, font=f, fill=col, stroke_width=2, stroke_fill=col, anchor="lm"); d.text((1010, y), b, font=f, fill="#FFD23F", stroke_width=2, stroke_fill="#FFD23F", anchor="rm")
def steps():
    """敵の足音（低い音）の時刻：敵が多いとゆっくり、減ると速い"""
    r = []; t = .0
    while t < c["loop"]:
        if t < c["hit"]: g = .14
        elif t < P_[0]["end"]: g = .2
        elif t < P_[2]["start"]: g = .62
        elif t < P_[4]["start"]: g = .8
        elif t < c["zero"]: g = max(.085, .8 * (alive(t, T, c) / 55) ** .62)
        elif t < P_[7]["start"]: g = .46
        elif t < c["last"]: g = .5
        else: g = max(.075, .5 * (1 - (t - c["last"]) / (c["loop"] - c["last"])) ** 1.3)
        if not c["zero"] - .02 < t < c["zero"] + .2 and not c["flip"] - .22 < t < c["flip"] + .1: r.append((t, g))
        t += g
    return r
STEPS = steps()
def draw(im, t, k):
    w = 3 * (k - 1); n = next(i for i in reversed(range(len(P_))) if t >= P_[i]["start"] - 1e-6)
    if n in (0, 9):
        x = t if n == 0 else t - c["loop"]
        hud(im, 78, "SCORE 0540", "1978")
        if n == 9 or t < c["hit"]: lett(im, (540, 250), tx("残り1体…", "ONE LEFT..."), 120, 1, "#FFFFFF", 0, 0, PK)
        else:
            lett(im, (540, 265), tx("なぜ", "WHY SO"), 190, stampk(t, c["hit"]), "#FFFFFF", 5 + w * .5, .6, RE); lett(im, (540, 480), tx("速くなる!?", "FAST?!"), 190, stampk(t, c["hit"] + .1), YE, -3 + w * .5, .8, RE)
        if n == 0 and t > c["boy"] + .12: lett(im, (215, 1090), tx("ひぃぃっ!", "AAAH!"), 105, pop(t, c["boy"] + .15), "#7FE3FF", 10 + w)
    elif n == 1:
        a = c["limit"]
        if t < a: lett(im, (540, 170), tx("1978年", "1978"), 150, stampk(t, s[1]), YE, -3, .4)
        else: lett(im, (540, 175), tx("機械の限界!!", "LIMIT!!"), 165, stampk(t, a), RE, 4 + w * .5, .8); lett(im, (860, 560), tx("プスプス…", "PFFT..."), 80, pop(t, a + .35), "#FFFFFF", 10 + w)
        if t >= a: note(im, (540, 330), tx("※諸説あります", "*According to widely reported accounts"), 32)
    elif n == 2:
        lett(im, (540, 170), tx("1体ずつ!?", "ONE BY ONE?!"), 160, stampk(t, c["one"]), YE, -3 + w * .4, .7); x, y = anchor("one.cpu", t); u = (t - P_[2]["start"] - .15) / .46; f = u % 1
        if u > 0 and f > .1: lett(im, (min(850, max(230, x + (170 if x < 540 else -170))), y - 130), tx("ヨイショ!", "HEAVE!"), 80, pop(f, .1, .25), "#FFFFFF", 8 if int(u) % 2 else -8, .8, RE)
    elif n == 3:
        q = int((t - s[3] + .2) * 14) % 55; hud(im, 78, tx("敵 55", "ALIENS 55"), f"{q + 1:02d}/55")
        lett(im, (800, 800), tx("55体!!", "x55!!"), 130, stampk(t, s[3] + .05), RE, 6 + w * .5)
        if t > c["tired"] + .1: lett(im, tx((255, 1090), (330, 1085)), tx("ゼェ…ゼェ…", "HUFF... PUFF..."), tx(92, 76), pop(t, c["tired"] + .15), "#7FE3FF", -8 + w)
    elif n == 4:
        m = alive(t, T, c); hud(im, 78, tx(f"敵 {m:02d}", f"ALIENS {m:02d}"), tx("速さ ", "SPEED ") + "|" * min(6, 1 + int((55 - m) / 10)))
        d = ImageDraw.Draw(im); g = np.random.default_rng(int(t * 12))      # 倒した敵の爆発
        if m > 1:
            for _ in range(2): x, y = g.uniform(120, 960), g.uniform(230, 560); [d.rectangle((x + r * math.cos(a) - 7, y + r * math.sin(a) - 7, x + r * math.cos(a) + 7, y + r * math.sin(a) + 7), fill=("#FFFFFF", YE)[i % 2]) for i, (a, r) in enumerate((j * math.pi / 4, 26 + 22 * (j % 2)) for j in range(8))]
        if t > c["run"] + .1: lett(im, (270, 1095), tx("ビュンッ!!", "ZOOM!!"), 125, stampk(t, c["run"] + .1), RE, -8 + w * 1.4)
    elif n == 5: lett(im, (540, 330), "…", 200, 1, "#FFFFFF", 0, 0)
    elif n == 6:
        a = c["keep"]
        if t < a: balloon(im, (330, 230), [tx("直す？", "Fix it?")], 88, pop(t, s[5] - .02), (370, 520))
        else: star(im, (540, 235), 480, 175, stampk(t, a), RE, 18, k); lett(im, (540, 235), tx("このまま!!", "KEEP IT!!"), 180, stampk(t, a), YE, -4 + w * .5, .7)
        if t > c["thrill"] + .1: lett(im, tx((225, 1080), (185, 1060)), tx("ドキ", "BA-DUM"), tx(110, 66), pop((t * 1.67) % 1, 0, .3), PK, -10); lett(im, tx((870, 1080), (905, 1050)), tx("ドキ", "BA-DUM"), tx(110, 66), pop((t * 1.67 + .5) % 1, 0, .3), PK, 10)
    elif n == 7:
        a = c["flip"]
        if t < a: lett(im, (540, 300), tx("弱点…", "WEAKNESS..."), 170, pop(t, s[6] - .05), "#D5DBE6", -4, .3)
        else: star(im, (540, 290), 500, 215, stampk(t, a), "#FFFFFF", 20, k); lett(im, (540, 290), tx("武器!!", "SUPERPOWER!!"), 260 if not EN else 190, stampk(t, a), RE, 5 + w * .5, .8)
    elif n == 8:
        hud(im, 78, tx("敵 01", "ALIENS 01"), tx("速さ ", "SPEED ") + "|" * 6); lett(im, (540, 270), tx("最後の1体", "THE LAST ONE"), 165, stampk(t, c["last"]), "#FFFFFF", -3 + w * .4, .5, RE)
# ---------- 音 ----------
def sq(f, d, dec, duty=.5): x = tm(d); return (np.where((f * x) % 1 < duty, 1., -1.)) * env(x, dec)
def s_pew(t, g=.12, pan=0): x = tm(.16); q = np.geomspace(1900, 260, len(x)); add(t, np.sign(np.sin(2 * np.pi * np.cumsum(q) / R)) * env(x, .07), g, pan)
def s_bit(t, g=.2, pan=0): x = tm(.22); h = np.repeat(rng.standard_normal(len(x) // 14 + 1), 14)[:len(x)]; add(t, h * env(x, .06), g, pan)
def s_step(t, i, g=.6): f = (98, 82.4, 92.5, 77.8)[i % 4]; x = tm(.2); add(t, (lp(np.sign(np.sin(2 * np.pi * f * x)), 22) + .7 * np.sin(2 * np.pi * f / 2 * x)) * env(x, .075), g)
def BGM():
    """8ビット風の音楽。場面が進むほど厚くなり、オチの前で止まる"""
    b = np.zeros((N, 2)); n = round(END / 1.9) * 16; e = END / n; ch = [(57, 60, 64, 69), (53, 57, 60, 65), (55, 59, 62, 67), (52, 56, 59, 64)]; hz = lambda m: 440 * 2 ** ((m - 69) / 12)
    def p(t, x, g, pan=0): ix = (int(t * R) + np.arange(len(x))) % N; np.add.at(b, ix, np.outer(x * g, (1 - pan, 1 + pan)))
    MEL = (0, None, 2, 3, None, 2, 1, None, 3, None, 2, None, 1, 2, 0, None)
    for i in range(n):
        q = ch[(i // 16) % 4]; j = i % 16
        if j % 2 == 0: p(i * e, lp(sq(hz(q[0] - 24 + (12 if j % 4 == 2 else 0)), .16, .09), 10), .13)
        if MEL[j] is not None: p(i * e, sq(hz(q[MEL[j]] + 12), .13, .07, .25), .045, (-.3, .3)[j % 2])
        p(i * e, sq(hz(q[i % 3] + 24), .06, .025, .125), .016, .4)
        if j % 8 == 4: p(i * e, nz(.1) * env(tm(.1), .025), .05)
        if j % 2: p(i * e, (lambda z: z - lp(z, 2))(nz(.03)) * env(tm(.03), .007), .035)
    t = np.arange(N) / R; m = np.ones(N)
    for a, z in ((0, c["hit"] + .3), (c["zero"] - .9, c["zero"] + .2), (c["flip"] - .24, c["flip"]), (c["last"] - .02, END)): m *= 1 - np.clip((t - a) / .02, 0, 1) * np.clip((z - t) / .02, 0, 1)
    return b * m[:, None]
def sound():
    for i, (t, g) in enumerate(STEPS): s_step(t, i, .85 if t > c["last"] or P_[4]["start"] < t < c["zero"] else .55)
    h = c["hit"]; s_whoosh(.05, .5, .36); s_boom(h, 1.); s_bit(h, .5); s_ban(c["q"] - .0, .5); s_whoosh(c["boy"] - .12, .3, .2); s_ban(c["boy"] + .1, .6)
    s_paper(P_[1]["start"], .4); s_coin(s[1] + .05, .16); s_boom(c["limit"], .8); [s_bit(c["limit"] + .05 + i * .17, .28 - .05 * i, (-.4, .4)[i % 2]) for i in range(4)]
    s_paper(P_[2]["start"], .4); s_ban(c["one"], .6); a = P_[2]["start"] + .15
    while a < P_[3]["start"] - .2: s_boing(a + .08, .13); s_ban(a + .4, .22); a += .46
    s_paper(P_[3]["start"], .4); s_ban(s[3] + .05, .7); s_ban(c["tired"] + .1, .5); s_wah(s[3] + D[3] * .45, .16)
    s_paper(P_[4]["start"], .4); a = P_[4]["start"] + .1; i = 0
    while a < c["zero"] - .3: s_pew(a, .10, (-.5, .5)[i % 2]); s_bit(a + .07, .16, (.5, -.5)[i % 2]); a += .17; i += 1
    s_whoosh(c["run"] - .12, .4, .25); s_ban(c["run"] + .1, .6)
    s_pop(c["zero"] + .03, 700, .3); s_pop(s[5] - .02, 420, .35); s_boom(c["keep"], .85); s_tada(c["keep"] + .05, .2); s_whoosh(c["thrill"] - .12, .3, .2); s_ban(c["thrill"] + .05, .5)
    s_paper(P_[7]["start"], .4); s_wah(s[6] + .02, .12); s_whoosh(c["flip"] - .22, .5, .22); s_boom(c["flip"], 1.); s_ban(c["flip"], .6); s_kira(c["flip"] + .1); s_tada(c["flip"] + .06, .2)
    s_ban(c["last"], .7); [add(c["last"] + i * .11, sq(330 * 2 ** (i / 12), .1, .05, .25), .035 + .004 * i) for i in range(int((c["loop"] - c["last"]) / .11))]; s_bit(c["loop"], .3)
