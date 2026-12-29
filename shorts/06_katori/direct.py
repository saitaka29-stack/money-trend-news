# 蚊取り線香はなぜぐるぐるか：背景・描き文字・字幕・効果音（common/page.py から読み込まれる）
s, c, b1, P_ = S, C, 1610, PAGES
def cap(i, a, z, ja, y=b1): return (s[i] + D[i] * a - (.02 if a == 0 else 0), s[i] + D[i] * z, y, ja)
J = [cap(0, 0, .52, ["蚊取り線香、", "昔は[ぐるぐるじゃなく]"]), cap(0, .52, 1.04, ["[まっすぐな棒]でした"], 1740),
    cap(1, 0, .36, ["長さは", "[約20センチ]"]), cap(1, .36, 1.04, ["でも、[40分]ほどで", "燃え尽きてしまう"], 1720),
    cap(2, 0, .6, ["長くすれば、", "今度は[折れる]し"]), cap(2, .6, 1.05, ["[倒れる]と危ない"], 1740),
    cap(3, 0, .43, ["創業者の[妻]が", "ひらめいたのが"]), cap(3, .43, .8, ["[とぐろを巻いた蛇]", "の形"], 1720), cap(3, .8, 1.04, ["と言われています"], 1740),
    cap(4, 0, .36, ["[巻いて]しまえば"]), cap(4, .36, 1.05, ["長いのに、[小さくて]", "[倒れない]"]),
    cap(5, 0, .55, ["今では1巻き", "[約75センチ]"]), cap(5, .55, 1.04, ["およそ[7時間]", "もちます"], 1730),
    cap(6, 0, .24, ["[行き詰まったら]"]), cap(6, .24, .49, ["[形を変える]"]), (c["sleep"], c["loop"], b1, ["朝まで眠れるのは、", "[ぐるぐる]のおかげ"])]
E_ = [cap(0, 0, .54, ["Mosquito coils weren't", "always [coils]"]), cap(0, .54, 1.05, ["They used to be", "[straight sticks]"], 1740),
    cap(1, 0, .48, ["About", "[8 inches] long"]), cap(1, .48, 1.05, ["and gone in around", "[40 minutes]"], 1720),
    cap(2, 0, .62, ["Make them longer,", "and they [snap]"]), cap(2, .62, 1.05, ["or [fall over]"], 1740),
    cap(3, 0, .6, ["Then, the story goes,", "the [founder's wife]"]), cap(3, .6, 1.05, ["was inspired by", "a [coiled snake]"], 1720),
    cap(4, 0, .42, ["[Wind it up,]"]), cap(4, .42, 1.05, ["and a long stick is", "[small and stable]"]),
    cap(5, 0, .56, ["Today, one coil is", "about [30 inches]"]), cap(5, .56, 1.05, ["and burns for", "around [7 hours]"], 1730),
    cap(6, 0, .3, ["When you're [stuck],"]), cap(6, .3, .5, ["[change the shape]"]), (c["sleep"], c["loop"], b1, ["That's why you can", "[sleep until morning]"])]
CAP = E_ if EN else J
def night():
    im = tone("#1B2A5C", "#5B6FB8"); d = ImageDraw.Draw(im); g = np.random.default_rng(4); d.ellipse((770, 330, 970, 530), fill="#FFE9A0", outline=INK, width=8)
    for _ in range(40): x, y, r = g.uniform(30, 1050), g.uniform(30, 900), g.uniform(3, 8); d.ellipse((x - r, y - r, x + r, y + r), fill="#FFFFFF")
    return im
_bg = {}
def BG(n, k, t):
    if n == "stick" and t < c["hit"]: n = "loop"
    if n == "change" and t >= c["change"]: n = "changed"
    if n == "curl" and t >= c["done"]: n = "curled"
    if n == "sleep" and t >= c["morn"]: n = "morn"
    k = k if n in ("stick", "coilp", "swarm", "snap", "fall", "curl", "curled", "changed") else 0; q = (n, k)
    if q not in _bg:
        _bg[q] = {"loop": lambda: tone("#FFF0C4", "#FFC45C"), "stick": lambda: focus((540, 960), "#FFD23F", k, r0=.32), "coilp": lambda: focus((540, 1440), "#FF9DB6", 5 + k, n=90, r0=.24, col="#FFFFFF"), "burn": lambda: tone("#FFF6DF", "#F2C27A"),
            "swarm": lambda: focus((540, 1400), "#B9A6E8", 9 + k, n=90, r0=.24), "snap": lambda: focus((540, 760), "#FFFFFF", 14 + k, n=80, r0=.34) if 1 else 0, "fall": lambda: focus((540, 1450), "#FF8A5C", 20 + k, n=90, r0=.24),
            "wife": lambda: tone("#FFFFFF", "#D9C3EC"), "snake": lambda: rays((540, 1400), "#E3F7C4", "#BDE58A"), "curl": lambda: focus((540, 960), "#8FE0C0", 26 + k, n=90, r0=.26, col="#FFFFFF"), "curled": lambda: focus((540, 960), "#FFE36B", 40 + k, n=100, r0=.34, col="#FFFFFF"),
            "hours": lambda: tone("#CFEFFF", "#FFFFFF"), "flee": lambda: tone("#FFFFFF", "#A9E0C4"), "change": lambda: tone("#D9DEE8", "#93A0B8"), "changed": lambda: focus((540, 960), "#FF9A4D", 50 + k, n=100, r0=.34, col="#FFE36B"), "sleep": night, "morn": lambda: rays((540, 1000), "#FFE9A8", "#FFC45C", n=22)}[n]()
    return _bg[q]
def POST(im, t): return retro(im, t)
SHAKE = [(c["hit"], 44), (c["q"], 20), (c["coil"] + .1, 12), (c["swarm"] + .1, 12), (c["snap"], 36), (c["fall"] + .5, 34), (c["snake"] + .1, 16), (c["done"], 40), (c["push"] + .25, 16), (c["clock"], 16), (c["change"], 40)]
def clock(im, x, y, r, a, k=1):
    if k <= .05: return
    r *= k; d = ImageDraw.Draw(im); d.ellipse((x - r + 8, y - r + 10, x + r + 8, y + r + 10), fill=INK); d.ellipse((x - r, y - r, x + r, y + r), fill="#FFFFFF", outline=INK, width=12)
    for i in range(12): u = i * math.pi / 6; d.line([(x + r * .74 * math.sin(u), y - r * .74 * math.cos(u)), (x + r * .86 * math.sin(u), y - r * .86 * math.cos(u))], fill=INK, width=8)
    for u, l, w, cc in ((a / 12, .45, 16, INK), (a, .68, 11, RE)): d.line([(x, y), (x + r * l * math.sin(2 * math.pi * u), y - r * l * math.cos(2 * math.pi * u))], fill=cc, width=w)
    d.ellipse((x - 14, y - 14, x + 14, y + 14), fill=INK)
def draw(im, t, k):
    w = 3 * (k - 1); n = next(i for i in reversed(range(len(P_))) if t >= P_[i]["start"] - 1e-6)
    if n in (0, 8):
        if n == 8 or t < c["hit"]: lett(im, (540, 210), tx("これ、何の棒?", "WHAT AM I?"), 130, 1, "#FFFFFF", -3, .4, BL)
        elif t < c["q"]: star(im, (540, 230), 480, 180, stampk(t, c["hit"]), "#FFFFFF", 18, k); lett(im, (540, 230), tx("ポキッ!!", "SNAP!!"), 220, stampk(t, c["hit"]), RE, 6 + w)
        else: lett(im, (540, 170), tx("蚊取り線香", "MOSQUITO COILS"), 130, stampk(t, c["q"]), "#FFFFFF", -3, .4, BL); lett(im, (540, 360), tx("昔は棒!?", "WERE STICKS?!"), 210, stampk(t, c["q"] + .1), YE, 4 + w * .5, .7, RE)
        if n == 0 and t > c["coil"] + .1: lett(im, (225, 1110), tx("えっ!?", "HUH?!"), 130, pop(t, c["coil"] + .12), "#7FE3FF", 10 + w)
    elif n == 1:
        e = cl((t - c["burn"]) / (c["swarm"] - c["burn"] + .5))
        if t < c["burn"]: x, y = anchor("burn.rul", t); lett(im, (max(260, x), y - 70), tx("20cm", "8 IN"), 120, stampk(t, s[1] + D[1] * .14), "#FFFFFF", -4, .3, RE)
        else: lett(im, (tx(375, 350), 190), tx("たった40分", "40 MIN..."), tx(108, 125), stampk(t, c["burn"]), YE, -4 + w * .4, .5, RE)
        clock(im, 860, 250, 150, .667 * e, pop(t, c["burn"] - .1))
        if t > c["swarm"] + .1: lett(im, (255, 1090), tx("プ〜〜ン", "BZZZZZ"), 115, pop(t, c["swarm"] + .12), "#FFFFFF", 8 + w * 1.5)
    elif n == 2:
        if t < c["snap"]: lett(im, (540, 190), tx("長くすると…", "LONGER?"), 140, stampk(t, s[2] - .02), "#FFFFFF", -3, .5, BL)
        else: star(im, (540, 215), 470, 175, stampk(t, c["snap"]), "#FFFFFF", 18, k); lett(im, (540, 215), tx("ボキッ!!", "CRACK!!"), 205, stampk(t, c["snap"]), RE, 6 + w)
        if t > c["fall"] + .5: lett(im, (790, 1130), tx("バタンッ!", "THUD!"), 125, stampk(t, c["fall"] + .5), YE, -8 + w)
    elif n == 3:
        a = c["snake"]
        if t < a - .7: lett(im, (540, 180), tx("どうしよう…", "HMM..."), 130, pop(t, s[3]), "#FFFFFF", -3, .5, BL)
        else: lett(im, (440, 185), tx("ひらめいた!!", "AHA!!"), 145, stampk(t, a - .68), YE, -4 + w * .5, .7, RE)
        if t > a + .1: lett(im, (240, 1095), tx("とぐろ!", "COILED!"), 125, stampk(t, a + .12), "#8CF06A", 9 + w)
    elif n == 4:
        if t < c["done"]: lett(im, (540, 230), tx("ぐるぐるぐる", "ROLL ROLL ROLL"), 160, stampk(t, s[4]), "#FFFFFF", w * 2, 1.4, GR)
        elif t < c["push"]: star(im, (540, 230), 500, 185, stampk(t, c["done"]), RE, 20, k); lett(im, (540, 230), tx("小さい!!", "TINY!!"), 215, stampk(t, c["done"]), YE, -4 + w * .5, .7)
        else: lett(im, (540, 230), tx("倒れない!!", "STAYS UP!!"), 190, stampk(t, c["push"]), YE, 4 + w * .5, .7, RE); lett(im, (215, 760), tx("グイッ", "PUSH"), 90, pop(t, c["push"] + .2), "#FFFFFF", 8 + w)
    elif n == 5:
        a = c["clock"]
        if t < a: lett(im, (540, 210), tx("約75cm", "30 INCHES"), 190, stampk(t, s[5] + D[5] * .22), "#FFFFFF", -3 + w * .3, .4, RE); note(im, (540, 380), tx("※レギュラーサイズの目安", "*Regular size, approx."), 34)
        else: lett(im, (375, 200), tx("約7時間!!", "7 HOURS!!"), tx(138, 118), stampk(t, a), YE, -4 + w * .5, .6, RE); note(im, (365, 350), tx("※燃焼時間は使用環境で変わります", "*Burn time varies"), 32)
        clock(im, 880, 260, 140, 7 * cl((t - a) / 1.3), pop(t, a - .1))
        if t > c["flee"] + .35: [lett(im, ((640, 780, 900, 960)[i], (1170, 1120, 1180, 1100)[i]), tx("ポトッ", "PLOP"), 58, pop(t, c["flee"] + .5 + i * .22), "#FFFFFF", (-8, 6, -5, 8)[i], .5, PK) for i in range(4)]
    elif n == 6:
        a = c["change"]
        if t < a: lett(im, (540, 230), tx("行き詰まった…", "STUCK..."), 145, pop(t, s[6] - .05), "#D5DBE6", -4, .3)
        else: star(im, (540, 240), 515, 190, stampk(t, a), RE, 20, k); lett(im, (540, 240), tx("形を変える!!", "NEW SHAPE!!"), 185, stampk(t, a), YE, 4 + w * .5, .7)
    elif n == 7:
        if t < c["morn"]: lett(im, (300, 260), tx("すや", "Z z z"), 110, .9 + .1 * math.sin(t * 4), "#FFFFFF", 8, .6, BL); lett(im, (480, 420), tx("すや…", "z z..."), 90, .9 + .1 * math.cos(t * 4), "#FFFFFF", -6, .6, BL)
        else: lett(im, (540, 270), tx("朝までぐっすり", "GOOD MORNING!"), 145, stampk(t, c["morn"]), YE, -3 + w * .3, .5, RE)
# ---------- 音 ----------
def buzz(t, d, g=.1, f0=590, lap=1.1, ph=0):
    """蚊の羽音：左右の耳のあいだを飛び回り、急に止まる"""
    x = tm(d); f = f0 + 45 * np.sin(2 * np.pi * 1.7 * x + ph) + 22 * np.sin(2 * np.pi * 5.3 * x); p = 2 * np.pi * np.cumsum(f) / R; y = sum(np.sin(p * h) / h ** .8 for h in (1, 2, 3, 4, 5)) * np.minimum(1, x / .04) * np.minimum(1, (d - x) / .01)
    q = np.sin(2 * np.pi * x / lap + ph); near = .55 + .45 * np.cos(2 * np.pi * x / lap * .5 + ph); i = int(max(0, t) * R); y = (y * near * g)[:N - i]; sfx[i:i + len(y), 0] += y * (1 - q[:len(y)]) * .5; sfx[i:i + len(y), 1] += y * (1 + q[:len(y)]) * .5
def furin(t, g=.16, pan=.3):
    for f, a, d in ((2093, 1, .9), (3140, .5, .6), (5200, .25, .3)): x = tm(1.6); add(t, np.sin(2 * np.pi * f * x) * env(x, d) * a, g, pan)
def cricket(t, d, g=.035):
    k = 0
    while k < d: [add(t + k + j * .045, np.sin(2 * np.pi * 4300 * tm(.035)) * np.sin(np.pi * tm(.035) / .035), g, -.6 if int(k / .55) % 2 else .5) for j in range(5)]; k += .55
def fizz(t, d, g=.05): x = tm(d); add(t, (nz(d) - lp(nz(d), 3))[:len(x)] * (.5 + .5 * (rng.random(len(x)) > .985)) * np.minimum(1, (d - x) / .1), g)
def BGM():
    """昭和の夏：五音音階の琴ふうの音と太鼓"""
    b = np.zeros((N, 2)); n = round(END / 2.0); bar = END / n; e = bar / 8; hz = lambda m: 440 * 2 ** ((m - 69) / 12); SC = [62, 65, 67, 69, 72, 74, 77, 79]
    def p(t, x, g, pan=0): ix = (int(t * R) + np.arange(len(x))) % N; np.add.at(b, ix, np.outer(x * g, (1 - pan, 1 + pan)))
    koto = lambda f: tone_(f, .7, .22, ((1, 1), (2, .6), (3, .35), (4, .22), (5, .12)))
    M = [(0, None, 3, 4, None, 3, 2, None), (1, None, 2, 3, None, 5, 4, None), (5, None, 4, 3, None, 2, 1, 2), (3, 2, None, 1, 0, None, 0, None)]; ro = (38, 41, 43, 38)
    for i in range(n):
        for k, m in enumerate(M[i % 4]):
            if m is not None: p((i * 8 + k) * e, koto(hz(SC[m])), .13, (-.35, .35)[k % 2]); p((i * 8 + k) * e + .012, koto(hz(SC[m] + 12)), .035, .4)
        for k in (0, 3, 6): p((i * 8 + k) * e, tone_(hz(ro[i % 4]), .4, .15, ((1, 1), (2, .5), (3, .25))), .26)
        for k in (0, 4): x = tm(.3); p((i * 8 + k) * e, np.sin(2 * np.pi * (62 * x + 3 * (1 - np.exp(-x * 30)))) * env(x, .09), .42)
        for k in (2, 6, 7): x = tm(.08); p((i * 8 + k) * e, np.sin(2 * np.pi * 1150 * x) * env(x, .012) + .3 * nz(.08) * env(x, .006), .10, -.3)      # 拍子木
        for k in range(8): p((i * 8 + k) * e, (lambda q: q - lp(q, 2))(nz(.04)) * env(tm(.04), .008), .03, .3)
    t = np.arange(N) / R; m = np.ones(N)
    for a, z in ((0, c["hit"] + .3), (c["snap"] - .2, c["snap"] + .1), (c["done"] - .15, c["done"]), (c["change"] - .25, c["change"]), (c["loop"], END)): m *= 1 - np.clip((t - a) / .02, 0, 1) * np.clip((z - t) / .02, 0, 1)
    m *= 1 - .6 * ((t > c["sleep"]) & (t < c["morn"])); return b * m[:, None]
def crack(t, g=.8): [add(t + i * .018, (nz(.09) - lp(nz(.09), 4)) * env(tm(.09), .012), g * (1 - .25 * i)) for i in range(3)]; add(t, np.sin(2 * np.pi * 320 * tm(.12)) * env(tm(.12), .025), g * .7)
def sound():
    h = c["hit"]; buzz(0, h - .02, .22, 620, .5); crack(h, 1.); s_boom(h, .7); s_ban(c["q"], .5); s_ban(c["q"] + .1, .6); s_whoosh(c["coil"] - .12, .3, .2); s_boing(c["coil"] + .08, .3)
    s_paper(P_[1]["start"], .4); s_ban(s[1] + D[1] * .14, .4); furin(s[1] + .1, .12); fizz(c["burn"], c["swarm"] - c["burn"] + .3, .16); [s_bell(c["burn"] + i * .09, (1568, 1319)[i % 2], .07, .03) for i in range(int((c["swarm"] - c["burn"]) / .09))]
    e = P_[2]["start"]; [buzz(c["swarm"], e - c["swarm"], .10, 520 + 70 * i, .8 + .35 * i, i * 2) for i in range(3)]; s_ban(c["swarm"] + .08, .5)
    s_paper(e, .4); s_whoosh(s[2] - .05, .35, .5); crack(c["snap"], 1.); s_boom(c["snap"], .7); s_whoosh(c["fall"] + .1, .4, .4); s_boom(c["fall"] + .5, .9); s_ban(c["fall"] + .5, .5); fizz(c["fall"] + .6, .5, .2)
    s_paper(P_[3]["start"], .4); furin(s[3] + .2, .12, -.4); s_tada(c["snake"] - .68, .2); s_ban(c["snake"] + .1, .55); fizz(c["snake"] + .3, .45, .3)
    s_paper(P_[4]["start"], .4); n = 9; [s_pop(c["curl"] + (c["done"] - c["curl"]) * (i / n) ** .8, 300 * 2 ** (i / 6), .3, (-1) ** i * .6) for i in range(n)]; s_boom(c["done"], .9); s_ban(c["done"], .6); s_kira(c["done"] + .06); s_whoosh(c["push"], .35, .25, -.5); s_boing(c["push"] + .25, .35)
    s_paper(P_[5]["start"], .4); s_ban(s[5] + D[5] * .22, .5); furin(s[5] + .15, .1); s_ban(c["clock"], .5); [s_bell(c["clock"] + i * .11, 1175 + 60 * i, .08, .04) for i in range(12)]
    buzz(c["flee"] - .1, .45, .16, 600, .6); [(s_pop(c["flee"] + .5 + i * .22, 300 - 40 * i, .35, -.2 + .25 * i)) for i in range(4)]
    s_paper(P_[6]["start"], .4); s_wah(s[6] + .02, .05); s_whoosh(c["change"] - .24, .3, .24); s_boom(c["change"], .75); s_tada(c["change"] + .05, .2); s_kira(c["change"] + .12)
    cricket(c["sleep"], c["morn"] - c["sleep"], .05); furin(c["sleep"] + .15, .2); furin(c["sleep"] + .95, .13, -.4); s_ban(c["morn"], .5); s_tada(c["morn"] + .05, .16); furin(c["morn"] + .3, .14)
