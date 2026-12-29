"""太りすぎた新型電車：描き文字・吹き出し・字幕・音（日英共通）"""
exec(open(f"{V}/../common/comic_talk.py").read(), globals())
if JA: _c = [(0, 0, 1, ["フランスで"]), (0, 1, 2, ["[新しい電車]が"]), (0, 2, 3, ["[駅に入らない]と", "分かりました"]), (1, 0, 1, ["注文したのは"]), (1, 1, 2, ["およそ[2000本]"]), (2, 0, 1, ["原因は"]), (2, 1, 1.45, ["電車会社に渡された"]), (2, 1.45, 2, ["[ホームの寸法]でした"]),
    (3, 0, 1, ["報道によると"]), (3, 1, 2, ["測ってあったのは"]), (3, 2, 3, ["[新しめの駅だけ]"]), (4, 0, 1, ["でも、[古い駅]は"]), (4, 1, 2, ["電車の通り道が"]), (4, 2, 3, ["[もっとせまかった]", "のです"]), (5, 0, 1, ["結局"]), (5, 1, 1.5, ["およそ[1300か所]の"]), (5, 1.5, 2, ["[ホームを削る]ことに"]), (5, 2, 3, ["費用は", "およそ[70億円]"]),
    (6, 0, .55, ["手元のデータより"]), (6, .55, 1, ["[まず現場]"]), (6, 1, 2, ["それが"]), (6, 2, 3, ["[一番安い確認]です"])]
else: _c = [(0, 0, 1, ["France's [new trains]"]), (0, 1, 2, ["were [too wide]", "for its stations"]), (1, 0, 1, ["And it had ordered", "about [2,000] of them"]), (2, 0, 1, ["The problem?"]), (2, 1, 1.5, ["The [platform", "[measurements]"]), (2, 1.5, 2, ["the train company", "was given"]), (3, 0, .35, ["Reports say,"]), (3, .35, .72, ["[only the newer]", "[stations]"]), (3, .72, 1, ["had been", "measured"]),
    (4, 0, 1, ["But in [older stations],"]), (4, 1, 2, ["the space for trains", "was [tighter]"]), (5, 0, .5, ["So about", "[1,300] platforms"]), (5, .5, 1, ["had to be", "[trimmed]"]), (5, 1, 2, ["The cost?"]), (5, 2, 3, ["Around [$68 million]"]), (6, 0, 1, ["Don't just trust", "the [data]"]), (6, 1, 2, ["[Go check]", "the real thing"]), (6, 2, 3, ["It's the", "[cheapest fix]"])]
_c = [(i, a, b, [l.replace("The [platform", "The [platform]") for l in ls]) for i, a, b, ls in _c]
CAP = [(i, _t(i, a) / D[i], _t(i, b) / D[i], 1700, l) for i, a, b, l in _c]
def title(im, t):
    k = 1 + .025 * math.sin(t * 7)
    if JA: text(im, (540, 160), "2000本買った新型電車", 92, k); text(im, (540, 315), "[駅に入らない!?]", 134, k)
    else: text(im, (540, 160), "THEY BOUGHT 2,000 TRAINS", 70, k); text(im, (540, 310), "[THAT DON'T FIT!?]", 112, k)
def arrow(im, a, b, k, col="#FF3B3B"):
    m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2); a, b = [(m[0] + (p[0] - m[0]) * k, m[1]) for p in (a, b)]; d = ImageDraw.Draw(im)
    for w_, c in ((40, WH), (22, col)):
        g = 6 if c == WH else 0; d.line([(a[0] + 30, a[1]), (b[0] - 30, b[1])], fill=c, width=w_)
        d.polygon([(a[0] - g, a[1]), (a[0] + 50, a[1] - 42 - g), (a[0] + 50, a[1] + 42 + g)], fill=c); d.polygon([(b[0] + g, b[1]), (b[0] - 50, b[1] - 42 - g), (b[0] - 50, b[1] + 42 + g)], fill=c)
def mark(im, xy, ok, k):
    r = 92 * k
    if r < 6: return
    d = ImageDraw.Draw(im); x, y = xy
    for w_, c in ((56, WH), (32, "#1FBF5B" if ok else "#FF3B3B")):
        w_ = int(w_ * k); g = 12 if c == WH else 0
        if ok: d.ellipse((x - r - g, y - r - g, x + r + g, y + r + g), outline=c, width=max(1, w_))
        else: [d.line([(x - r * .8 - g * s, y - r * .8 * s - g), (x + r * .8 + g * s, y + r * .8 * s + g)] if s > 0 else [(x - r * .8 - g, y + r * .8 + g), (x + r * .8 + g, y - r * .8 - g)], fill=c, width=max(1, w_)) for s in (1, -1)]
def draw(im, t):
    t = fidx(t) / T["fps"]; c = EV["cut"]; e = EV; q = lambda a, d=.2: pop(t, a, d); w = 1 + .06 * math.sin(t * 22)
    if t < c[1] or t > e["drop"]:
        title(im, t)
        if t > e["drop"]: return
        shout(im, (540, 560), L("ムギュッ!!", "SQUISH!!"), L(165, 170), q(.1) * w, 9)
        if t > 1.0: f = at("f", t); bubble(im, (800, 1330), L("く、くるしい…", "I'm stuck!"), 62, q(1.0), (f[0] + 90, f[1] + 70), True)
    elif t < c[2]:
        v = ease_(t, e["ord"] - .3, .8); shout(im, (540, 240), f"{int(2000 * v)}" + L("本!!", "!!") if JA else f"{int(2000 * v):,} TRAINS!!", L(205, 150), (1 if t > e["ord"] - .3 else 0) * (w if v > .99 else 1), 5, "#FF3B3B")
    elif t < c[3]:
        if t < e["mem"]: text(im, (540, 240), L("[原因]は…", "THE [PROBLEM?]"), L(170, 120), q(c[2] + .05))
        else:
            shout(im, (540, 230), L("この寸法!!", "BAD NUMBERS!!"), L(185, 155), q(e["mem"]) * w, 6); bubble(im, (840, 560), L("えっ!?", "Huh?!"), 72, q(e["mem"] + .4), (at("b", t)[0] - 10, at("b", t)[1] - 40), True)
    elif t < c[4]:
        x, y = at("tp", t); tag(im, (540, 130), L("新しめの駅", "NEWER STATIONS"), 78, q(c[3] + .1), "#2F9BFF")
        if t > c[3] + .65: shout(im, (540, 330), L("測定OK!", "MEASURED!"), L(165, 160), q(c[3] + .65) * w, 5, "#1FBF5B")
        if t > e["olds"] + .15 and at("o", t): bubble(im, (540, 1130), L("…ぼくらは?", "...What about us?"), 74, q(e["olds"] + .15), (300, 1330))
    elif t < c[5]:
        mark(im, (900, 170), True, q(c[4] + .75)); tag(im, (300, 120), L("新しめの駅", "NEWER"), 66, q(c[4] + .1), "#2F9BFF")
        if t > c[4] + .55: shout(im, (480, 330), L("スイ〜!", "FITS!"), 130, q(c[4] + .55), 5, "#1FBF5B")
        if t > e["nar"] + .15 and at("l", t):
            tag(im, (L(250, 230), 1110), L("古い駅", "OLDER"), 66, q(e["nar"] + .15), "#9C5B3A")
            if t < e["jam"]: arrow(im, at("l", t), at("r", t), q(e["nar"] + .25)); shout(im, (790, 1130), L("せまっ!", "TIGHT!"), 125, q(e["nar"] + .35), 7)
            else: shout(im, (640, 1085), L("ガコン!!", "CLUNK!!"), 130, q(e["jam"]) * w, 8); mark(im, (930, 1330), False, q(e["jam"] + .2))
        text(im, (540, 1850), L("※幅のちがいは分かりやすく誇張しています", "*Widths exaggerated for clarity"), 40)
    elif t < c[6]:
        if t < e["cost"]:
            a = e["trim"] - .2; v = ease_(t, a, max(.6, (e["cost"] - a) * .7)); shout(im, (540, 200), L(f"約{int(1300 * v)}か所", f"{int(1300 * v):,} PLATFORMS"), L(150, 140), 1 if t > a else 0, 4, "#FF7A00")
            if t > a + .15: shout(im, (300, 1010), L("ガガガッ!", "BZZZZT!"), 135, w * 1.02, 12); shout(im, (840, 860), L("ゴリゴリ", "GRIND!"), 100, w, -10, "#2F6BFF")
        elif JA or t > S[5] + _t(5, 2) - .1: shout(im, (540, 230), L("約70億円!!", "$68 MILLION!!"), L(178, 165), q(e["cost"] if JA else S[5] + _t(5, 2) - .1) * w, 6)
        else: shout(im, (540, 230), "THE COST...?", 170, q(e["cost"]), -4, "#FFFFFF", "#4B3A88")
        text(im, (540, 1850), L("※当時の報道による目安(5000万ユーロ)。1億ユーロとの報道も", "*Early estimate: 50M euros. Some reports said more"), 36)
    else:
        if t < e["gen"]: text(im, (540, 200), L("データより…", "DATA IS NOT ENOUGH"), L(130, 84), q(c[6] + .05))
        elif t < e["cheap"]: shout(im, (540, 220), L("まず現場!!", "GO CHECK!!"), L(200, 200), q(e["gen"]) * w, 6, "#1FBF5B")
        else: shout(im, (540, 220), L("一番安い!!", "CHEAPEST!!"), L(190, 200), q(e["cheap"]) * w, 5, "#FF7A00")
        if t > e["fit"] + .4: bubble(im, (800, 560), L("ピッタリ!", "Perfect fit!"), 72, q(e["fit"] + .4), (at("top", t)[0] + 90, at("top", t)[1] + 40), True)

# ---------- 音 ----------
MUSIC = ([(55, 59, 62, 67), (60, 64, 67, 72), (57, 60, 64, 69), (62, 66, 69, 74)], [0, 1, 2, None, 3, 2, None, 1], 0)
def s_saw(t, d, g=.2): n = int(d * R); q = np.arange(n) / R; f = 95 + 18 * np.sin(2 * np.pi * 5 * q); p = 2 * np.pi * np.cumsum(f) / R; add(sfx, t, (np.sign(np.sin(p)) * .4 + .5 * rng.standard_normal(n)) * np.minimum(1, np.minimum(np.arange(n), n - np.arange(n)) / 2000), g)
def s_horn(t, g=.16): add(sfx, t, tone(370, .7, .4, ((1, 1), (2, .5), (3, .3))) + tone(466, .7, .4, ((1, 1), (2, .5))), g)
def sound():
    c = EV["cut"]; e = EV; s_boom(.05, 1.0); s_boing(.15, 180, .5); s_horn(.45, .13); s_boing(1.0, 260, .35)
    s_whoosh(c[1] - .1, .4, .3); [s_pop(e["ord"] - .3 + k * .045, 380 + 26 * k, .17) for k in range(18)]; s_tada(e["ord"] + .55, .13)
    s_pop(c[2] + .05); s_riser(e["mem"] - .45, .4, .25); s_boom(e["mem"], .9); s_ng(e["mem"] + .2, .22); s_whoosh(c[3] - .1, .4, .3)
    s_whoosh(c[3] + .2, .4, .4); s_ok(c[3] + .65); s_glint(c[3] + .7); s_thud(e["olds"], .6); s_sad(e["olds"] + .15, .2); s_whoosh(c[4] - .1, .5, .8); s_horn(c[4] + .1, .08); s_ok(c[4] + .75)
    s_thud(e["nar"], .5); s_whoosh(e["jam"] - .35, .5, .35); s_boom(e["jam"], 1.0); s_boing(e["jam"] + .05, 170, .4); s_ng(e["jam"] + .25, .22)
    s_whoosh(c[5] - .1, .4, .3); s_saw(e["trim"] - .3, e["cost"] - e["trim"] + .2, .13); s_boom(e["cost"], .7); [s_coin(e["cost"] + .1 + k * .13, .13) for k in range(8)]; s_sad(e["cost"] + .9, .13)
    s_whoosh(c[6] - .1, .4, .3); s_whoosh(c[6] + .15, .4, .4); s_boom(e["gen"], .6); s_glint(e["gen"] + .05); s_whoosh(e["fit"] - .3, .5, .7); s_horn(e["fit"] + .1, .1); s_tada(e["fit"] + .4, .15); s_coin(e["cheap"], .22); s_whoosh(e["drop"] - .15, .6, .4)
def gate(tt):
    e = EV; g = np.ones_like(tt)
    for a, b, v in ((0, S[0] + .6, 0), (e["mem"] - .3, e["mem"], 0), (e["olds"], e["cut"][4], .2), (e["jam"] - .05, e["jam"] + .4, 0), (e["trim"] - .3, e["cost"], .5), (e["gen"] - .25, e["gen"], 0)): g = np.where((tt >= a) & (tt < b), v, g)
    k = int(.02 * R); return np.convolve(g, np.ones(k) / k, "same")
