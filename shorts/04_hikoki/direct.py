# 飛行機の予約：字幕・描き文字・集中線・効果音（common/overlay.py から読み込まれる）
# 作業フォルダの lang.txt が en なら英語版になる
import os
EN = open(f"{W}/lang.txt").read().strip() == "en"
L = lambda ja, en: en if EN else ja
C = 1590; CSIZE = L(84, 78); SFX = .62
CAP = [(0, .02, .5, 1720, ["飛行機は、[席の数]より"]), (0, .5, 1.06, 1720, ["[多く予約]を", "取ることがあります"]),
    (1, 0, .36, C, ["なぜなら"]), (1, .36, 1.08, C, ["予約しても", "[来ない人]がいるから"]),
    (2, 0, .33, C, ["空いた席は"]), (2, .33, .62, C, ["[飛び立ったら]"]), (2, .62, 1.1, C, ["もう[売れません]"]),
    (3, 0, .5, 190, ["[来ない人数]を予想して"]), (3, .5, 1.06, 190, ["[少し多めに]", "受け付けるんです"]),
    (4, 0, .4, 1680, ["もし席が足りなければ"]), (4, .4, 1.06, 1680, ["[便を変えてくれる人]を", "募ります"]),
    (5, 0, .46, C, ["国内線では、[協力金]が"]), (5, .46, 1.06, C, ["[1万円]や[2万円]の例も"]),
    (6, 0, .42, 1640, ["[予想する力]が", "ムダを減らす"]), (6, .42, 1.03, 1640, ["だから今日も、飛行機は", "[満席]に近づきます"])]
if EN: CAP = [(0, .02, .5, 1720, ["Airlines sometimes", "sell [more seats]"]), (0, .5, 1.06, 1720, ["than they have"]),
    (1, 0, .24, C, ["Why?"]), (1, .24, 1.08, C, ["Some passengers", "[never show up]"]),
    (2, 0, .33, C, ["And once a plane"]), (2, .33, .55, C, ["[takes off]"]), (2, .55, 1.08, C, ["an empty seat is", "[worth nothing]"]),
    (3, 0, .5, 190, ["So airlines", "[predict the no-shows]"]), (3, .5, 1.07, 190, ["and sell", "[a few extra]"]),
    (4, 0, .48, 1680, ["If [too many]", "people come"]), (4, .48, 1.06, 1680, ["they ask for", "[volunteers]"]),
    (5, 0, .5, C, ["In Japan, volunteers"]), (5, .5, 1.06, C, ["can get", "[¥10,000 or ¥20,000]"]),
    (6, 0, .5, 1640, ["[Good predictions]", "cut waste"]), (6, .5, 1.1, 1640, ["That's how", "[planes fill up]"])]

# ---------- 漫画の飾り ----------
_ln = {}
def focus(im, t, cx=540, cy=960, r=620, a=235, col=(20, 16, 28)):
    """集中線（3種類を順番に出して、ふるえて見せる）"""
    k = (int(t * 12) % 3, cx, cy, r)
    if k not in _ln:
        q = np.random.default_rng(k[0] + 5); m = Image.new("L", (X // 2, Y // 2), 0); d = ImageDraw.Draw(m)
        for i in range(120):
            u = (i + q.uniform(-.4, .4)) * 2 * math.pi / 120; w = q.uniform(.004, .017); s = r * q.uniform(.92, 1.35)
            f = lambda g, z: ((cx + math.cos(g) * z) / 2, (cy + math.sin(g) * z * 1.45) / 2)
            d.polygon([f(u, s), f(u - w, 2300), f(u + w, 2300)], fill=255)
        _ln[k] = m.resize((X, Y), Image.LANCZOS)
    im.paste(col, (0, 0), _ln[k].point(lambda v: v * a // 255))
_sf = {}
def sfx_art(im, xy, s, size, k, rot=0, col=RE, sub=None):
    """描き文字：黒ふち＋白ふち＋色。海外版は日本語の絵のまま、下に小さく英語"""
    if k <= .02: return
    key = (s, size, rot, col, sub)
    if key not in _sf:
        f = font(size); st = max(6, size // 11); adv = [f.getlength(c) * .92 for c in s]; w = int(sum(adv) + st * 6 + size * .3); h = int(size * 1.7 + (size * .5 if sub else 0))
        g = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(g)
        for stk, c in ((st * 2, DK), (st, WH), (0, col)):
            x = st * 3
            for i, ch in enumerate(s): d.text((x, size * .85 + (-1) ** i * size * .05), ch, font=f, fill=c, anchor="lm", stroke_width=stk, stroke_fill=c); x += adv[i]
        if sub: d.text((w / 2, size * 1.72), sub, font=font(int(size * .36) + 8), fill=WH, anchor="mm", stroke_width=9, stroke_fill=DK)
        _sf[key] = g.rotate(rot, Image.BICUBIC, expand=True)
    g = _sf[key]; g = g.resize((max(1, int(g.width * k)), max(1, int(g.height * k))), Image.LANCZOS)
    im.paste(g, (int(xy[0] - g.width / 2), int(xy[1] - g.height / 2)), g)
def slam(t, a, d=.16): x = (t - a) / d; return 0 if x < 0 else 1 + 1.3 * (1 - min(1, x)) ** 2      # 大きく出てドンと決まる
def art(im, t, a, b, xy, ja, en, size, rot=0, col=RE):
    if a <= t < b: j = 5 * math.sin(t * 60) * math.exp(-(t - a) * 4); sfx_art(im, (xy[0] + j, xy[1] - j), ja, size, slam(t, a), rot, col, en if EN else None)
def star(im, xy, r, k, col=YE, n=14):
    if k <= 0: return
    p = [(xy[0] + math.cos(i * math.pi / n) * r * k * (1 if i % 2 else .74), xy[1] + math.sin(i * math.pi / n) * r * k * (.62 if i % 2 else .46)) for i in range(2 * n)]
    d = ImageDraw.Draw(im); d.polygon(p, fill=col); d.line(p + p[:2], fill=DK, width=9, joint="curve")
CUTS = [EV["line1"], EV["empty"], EV["zero"], EV["line"], EV["short"], EV["coin"], EV["fly"], EV["loop"]]
_in = {}
def border(im, t):
    """漫画のコマ枠。場面が変わる瞬間は、ななめの白い帯が走る"""
    d = ImageDraw.Draw(im)
    for c in CUTS:
        x = (t - c) / .16
        if -.35 <= x < 1:
            u = -500 + (x + .35) / 1.35 * 2100; q = [(u, 0), (u + 230, 0), (u - 60, Y), (u - 290, Y)]
            d.polygon(q, fill=WH); d.line(q + q[:1], fill=DK, width=14)
    d.rectangle((0, 0, X - 1, Y - 1), outline=WH, width=16); d.rectangle((16, 16, X - 17, Y - 17), outline=DK, width=8)

def shake(im, t, a, amp=26):
    if a <= t < a + .35:
        e = amp * math.exp(-(t - a) * 11); dx, dy = int(e * math.sin(t * 90)), int(e * math.cos(t * 77)); c = im.copy(); im.paste(c, (dx, dy))
def title(im, t):
    u = t if t < 5 else t - END; k = 1 if u < EV["hit"] else 1 + .16 * math.exp(-(u - EV["hit"]) * 7)
    text(im, (540, 215), L("飛行機なのに", "THE PLANE HAS"), L(104, 96), 1); text(im, (540, 385), L("[席が足りない!?]", "[NOT ENOUGH SEATS!?]"), L(128, 80), k)

def draw(im, t):
    h = EV["hit"]
    if t < EV["line1"]:
        shake(im, t, h); focus(im, t, 540, 1000, 640 if t < 1.1 else 760)
        if h <= t < h + .12: star(im, (540, 860), 520, 1)
        art(im, t, h, 1.45, (540, 1385), "ドンッ!!", "WHAM!", 230, 7); title(im, t)
    elif t >= EV["loop"]: focus(im, t, 540, 1000, 760); title(im, t)
    elif t < EV["empty"]:
        g = EV["gone1"]
        for i, a in enumerate(g):
            x, y = anchor("g1" if i == 0 else "g2", t); art(im, t, a, S[2], (min(x, 900), y + 330), "スッ…", "gone...", 95, 8 - 16 * i, "#8FA3FF")
            if t > a + .35: tag(im, (x, y + 170), L("来ない", "NO-SHOW"), L(50, 40), pop(t, a + .35), RE)
        if t < g[0]: text(im, (540, 330), L("全員 [予約ずみ]", "All [booked]"), 100, pop(t, EV["line1"] + .2))
    elif t < EV["zero"]:
        if t < EV["takeoff"]: x, y = anchor("empty", t); tag(im, (x + 40, y - 30), L("空席", "EMPTY"), 56, pop(t, EV["empty"] + .25), RE)
        else: focus(im, t, 540, 900, 560, 200, (255, 255, 255)); art(im, t, EV["takeoff"], EV["zero"], (540, 330), "ゴォォォッ", "WHOOOSH", 170, 6, "#2F7BF6")
    elif t < EV["line"]:
        focus(im, t, 540, 1000, 800, 150); a = EV["zero"] + .12
        text(im, (540, 290), L("この席の売上", "THIS SEAT EARNS"), L(92, 88), 1); art(im, t, a, EV["line"], (540, 500), L("0円", "¥0"), None, 260, -5)
    elif t < EV["short"]:
        g = EV["gone3"]
        for i in (0, 1):
            x, y = anchor(f"miss{i}", t); art(im, t, g + .2 * i, EV["board"][0] - .3, (x, y + 85), "スッ", "gone", 80, 8, "#8FA3FF")
        n = sum(t >= b for b in EV["board"]); a = EV["line"] + .15
        tag(im, (225, 1258), L("席 10", "SEATS 10"), L(60, 50), pop(t, a), "#2F7BF6"); gone = (t > g) + (t > g + .2)
        if n == 0: tag(im, (855, 1258), L("来た人 10", "CAME 10") if gone == 2 else L("予約 12", "BOOKED 12"), L(60, 50), pop(t, a + .15) * (1 + .15 * (g < t < g + .4)), RE if gone < 2 else GR)
        else: tag(im, (855, 1258), L(f"着席 {n}", f"SEATED {n}"), L(60, 50), 1 + .12 * max(0, 1 - (t - EV["board"][n - 1]) / .1), GR)
        if n == 10: art(im, t, EV["board"][9], EV["short"], (540, 1530), "ピッタリ!", "PERFECT!", 170, 5, "#1FBF5B")
    elif t < EV["coin"]:
        a = EV["short"]; h = EV["hai"]
        if t < h: focus(im, t, 540, 800, 620); art(im, t, a + .12, h, (540, 230), "1人多い!", "ONE TOO MANY!", 170, -4)
        x, y = anchor("extra", t)
        if t < h: text(im, (x, y - 70), "[!]", 130, pop(t, a + .2) * (1 + .1 * math.sin(t * 20)))
        if h <= t < EV["swap"] + .45:                                      # 小さなコマで顔をアップ
            if "vol" not in _in:
                b = Image.open(f"{W}/f/{fidx(h + .13):04d}.png").convert("RGB"); vx, vy = anchor("vol", h + .13); vx = max(200, vx)
                _in["vol"] = b.crop((vx - 135, vy + 15, vx + 135, vy + 245)).resize((594, 506), Image.LANCZOS)
            k = min(1, (t - h) / .1); x0 = int(-640 + 690 * k); p = _in["vol"]; d = ImageDraw.Draw(im)
            d.rectangle((x0 - 24, 96, x0 + 618, 650), fill=WH); d.rectangle((x0 - 10, 110, x0 + 604, 636), fill=DK); im.paste(p, (x0, 120))
            art(im, t, h + .08, 99, (820, 250), "ハイッ!", "ME!", 150, 10, "#FF8A1F")
        if t > EV["swap"] + .5: art(im, t, EV["swap"] + .5, EV["coin"], (540, 250), "解決!", "SOLVED!", 190, 4, "#1FBF5B")
    elif t < EV["fly"]:
        focus(im, t, 540, 950, 800, 120); text(im, (540, 270), L("ゆずった人に", "GIVE UP YOUR SEAT"), L(96, 82), 1); text(im, (540, 410), L("[協力金]", "[GET PAID]"), L(150, 140), pop(t, EV["coin"] + .15))
        for n, c, a, ja, en in ((1, "c1", "c1", ("当日の便", "1万円"), ("Same day", "¥10,000")), (2, "c2", "c2", ("翌日以降", "2万円"), ("Next day+", "¥20,000"))):
            if t < EV[a]: continue
            x, y = anchor(c, t); k = pop(t, EV[a] + .1); s = L(ja, en); x = 235 if n == 1 else 845
            tag(im, (x, y - 215), s[0], 46, k, "#2F7BF6"); tag(im, (x, y - 105), s[1], L(74, 60), k, RE)
        art(im, t, EV["c1"], EV["c1"] + .5, (540, 1375), "チャリン", "clink", 105, -6, YE); art(im, t, EV["c2"], EV["fly"], (540, 1375), "ジャラッ!", "cha-ching!", 120, 5, YE)
        text(im, (540, 1790), L("※ANA・JALの案内による例。条件は変わることがあります", "*Examples from ANA/JAL. Conditions may change."), L(34, 36), 1)
    else:
        focus(im, t, 540, 900, 700, 190, (255, 255, 255)); a = S[6] + D[6] * L(.8, .72)
        if t > a: art(im, t, a, EV["loop"], (540, 270), "満席!", "FULL!", 240, 5)
        else: text(im, (540, 250), L("[予想]の力", "[PREDICT] IT"), 150, pop(t, EV["fly"] + .2))
    border(im, t)

# ---------- 音 ----------
def s_boom(t, g=1.):
    n = int(.7 * R); q = np.geomspace(150, 38, n); add(sfx, t, np.sin(2 * np.pi * np.cumsum(q) / R) * env(n, .2) + .8 * noise(.7, .05, 5) + .35 * noise(.7, .02), g)
def s_rise(t, d=.5, g=.3): n = int(d * R); u = np.arange(n) / n; add(sfx, t, (np.convolve(rng.standard_normal(n), np.ones(6) / 6, "same") + .35 * np.sin(2 * np.pi * np.cumsum(260 + 700 * u ** 2) / R)) * u ** 2.2, g)
def s_jet(t, d, g=.9):
    n = int(d * R); u = np.arange(n) / n; x = np.convolve(rng.standard_normal(n), np.ones(40) / 40, "same") * 4 + .16 * np.sin(2 * np.pi * np.cumsum(300 + 900 * u) / R); add(sfx, t, x * np.sin(np.pi * u ** .7) ** 1.5, g * .4)
def s_chime(t, g=.22): add(sfx, t, tone(1175, 1., .3, ((1, 1), (2, .25))), g); add(sfx, t + .22, tone(932, 1.2, .4, ((1, 1), (2, .25))), g)     # 機内の「ポーン」
def s_poof(t): add(sfx, t, noise(.3, .07, 10) * 2, .5); n = int(.22 * R); add(sfx, t, np.sin(2 * np.pi * np.cumsum(np.geomspace(900, 240, n)) / R) * env(n, .09), .22)
def s_coin(t, g=.13): add(sfx, t, tone(1976, .08, .05, ((1, 1), (3, .3))), g); add(sfx, t + .06, tone(2637, .5, .12, ((1, 1), (3, .25))), g)
def s_sad(t): [add(sfx, t + k * .13, tone(f, .3, .12, ((1, 1), (2, .5), (3, .3))), .2) for k, f in enumerate((392, 370, 349, 330))]
CHO = [(57, 60, 64, 69), (53, 57, 60, 65), (60, 64, 67, 72), (55, 59, 62, 67)]
MUSIC = (CHO, None, 0)
def music(ch, pat, root):
    """はねるベースと手拍子の、テンポのよい曲。動画と同じ長さで、最後が最初につながる"""
    b_ = np.zeros(N); bars = 14; bar = END / bars; e = bar / 8; f = lambda m: 440 * 2 ** ((m - 69) / 12)
    for b in range(bars):
        c = ch[b % 4] if b < 12 else ch[b - 10]; t0 = b * bar
        for k in range(8):
            if k in (0, 3, 4, 6): add(b_, t0 + k * e, tone(f(c[0] - 24 + (12 if k == 3 else 0)), .3, .13, ((1, 1), (2, .6), (3, .3))), .34, True)
            if k in (0, 4) or (k == 7 and b % 2): n = int(.2 * R); add(b_, t0 + k * e, np.sin(2 * np.pi * np.cumsum(np.geomspace(140, 45, n)) / R) * env(n, .07), .5, True)
            if k in (2, 6): add(b_, t0 + k * e, noise(.12, .035, 2), .28, True)
            add(b_, t0 + k * e, noise(.04, .009), .05 if k % 2 else .025, True)
            if k in (0, 1, 3, 5, 6): add(b_, t0 + k * e, tone(f(c[(k + b) % 4] + 12), .4, .09, MAR), .17, True)
    return b_
def GAIN(x):
    """BGM：衝突の直後・落とし穴の場面で一瞬止めて、次を目立たせる"""
    g = np.where((x > S[6] - .15) & (x < S[6] + .8), .55, 1.)
    for a, b in ((EV["hit"], EV["hit"] + .62), (EV["zero"] - .02, EV["zero"] + .75), (EV["short"], EV["hai"] - .02)): g *= 1 - (.97 * np.clip((x - a) / .03, 0, 1) * np.clip((b - x) / .04, 0, 1))
    return g
def sound():
    h = EV["hit"]; s_boom(h, 1.25); add(sfx, h, tone(233, .4, .1, ((1, 1), (1.5, .7), (2.1, .5))), .3); s_pop(h + .28, 300, .3); s_pop(h + .4, 360, .25)
    for c in CUTS[:-1]: s_whoosh(c - .1, .5 if c != EV["fly"] else .12, .3)
    for j in range(4): s_pop(S[1] + .1 + j * .12, 420 + 70 * j, .2)
    for a in EV["gone1"]: s_poof(a)
    s_chime(EV["empty"] + .15); s_rise(EV["takeoff"] - .35, .4, .3); s_jet(EV["takeoff"], .95, .42); s_boom(EV["zero"] + .12, .8); s_sad(EV["zero"] + .35)
    for j in range(12): s_pop(EV["line"] + .05 + j * .035, 380 + 25 * j, .1)
    s_poof(EV["gone3"]); s_poof(EV["gone3"] + .2)
    for k, b in enumerate(EV["board"]):                                    # 席が埋まるたびに音階が上がる
        f = 440 * 2 ** ((60 + (0, 2, 4, 5, 7, 9, 11, 12, 14, 16)[k] - 69) / 12); add(sfx, b, tone(f * 2, .4, .12, MAR) + .5 * tone(f, .4, .1), .34)
    s_tada(EV["board"][-1] + .1, .13)
    s_ng(EV["short"] + .12, .32); s_boom(EV["short"] + .12, .5); s_ok(EV["hai"] + .05, .24); s_whoosh(EV["swap"], .5, .5); s_tada(EV["swap"] + .5, .13)
    for k in range(4): s_coin(EV["c1"] + .12 + k * .05)
    for k in range(8): s_coin(EV["c2"] + .12 + k * .045)
    s_jet(S[6] + 1.1, 1.3, .25); f = S[6] + D[6] * L(.8, .72); s_boom(f, .7); s_tada(f + .05, .16); s_rise(EV["loop"] - .05, .55, .32)
