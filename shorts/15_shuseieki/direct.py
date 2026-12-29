"""修正液：描き文字・吹き出し・字幕・音（overlay.py から読み込まれる）"""
exec(open(f"{V}/../common/comic_talk.py").read(), globals())
if JA: _c = [(0, 0, 1, ["文字の[打ち間違い]に", "悩んだ秘書が"]), (0, 1, 2, ["[大金持ち]になりました"]), (1, 0, 1, ["[1950年代]のアメリカ"]), (1, 1, 3, ["ベティさんは", "[銀行の秘書]でした"]), (2, 0, 1, ["当時の[タイプライター]は"]), (2, 1, 2, ["[ミス]を直すのが"]), (2, 2, 3, ["とても[大変]です"]),
    (3, 0, 2, ["ある日、[窓に絵を描く人]が"]), (3, 2, 4, ["失敗を[上から塗って]", "直していました"]), (4, 0, 1, ["そこで、"]), (4, 1, 2, ["[白い塗料]で", "ミスを隠しました"]), (4, 2, 4, ["これが[修正液]の", "誕生です"]), (5, 0, 1, ["会社は1979年、"]), (5, 1, 2, ["[4750万ドル]で", "売れました"]),
    (6, 0, 1, ["あなたの[困りごと]は"]), (6, 1, 2, ["誰かが[欲しい商品]です"])]
else: _c = [(0, 0, .5, ["She kept", "making [typos]"]), (0, .55, 1, ["And it made her [rich]"]), (1, 0, .4, ["[1950s] America"]), (1, .4, 1, ["Bette was a [secretary]", "at a bank"]), (2, 0, 1, ["On her [typewriter],"]), (2, 1, 1.45, ["[one mistake]"]), (2, 1.45, 2, ["could [ruin]", "the whole page"]),
    (3, 0, .47, ["Then she saw", "[window painters]"]), (3, .47, 1, ["fix mistakes by", "[painting over them]"]), (4, 0, .54, ["So she put [white paint]", "on her typos"]), (4, .56, 1, ["That became", "[correction fluid]"]), (5, 0, 1, ["In 1979,"]), (5, 1, 1.35, ["her company sold for"]), (5, 1.35, 2, ["[$47.5 million]"]),
    (6, 0, .45, ["Your [daily problem]"]), (6, .45, 1, ["might be a [product]", "someone else needs"])]
CAP = [(i, _t(i, a) / D[i], _t(i, b) / D[i], C, l) for i, a, b, l in _c]
def title(im, t):
    k = 1 + .025 * math.sin(t * 7)
    if JA: text(im, (540, 140), "ミスだらけの秘書が…", 98, k); text(im, (540, 290), "[大金持ち!?]", 160, k)
    else: text(im, (540, 140), "TERRIBLE TYPIST.", 108, k); text(im, (540, 290), "[HOW IS SHE RICH?!]", 98, k)
def draw(im, t):
    t = fidx(t) / T["fps"]; c = EV["cut"]; q = lambda a, d=.2: pop(t, a, d); w = 1 + .06 * math.sin(t * 22)
    if t < c[1]:
        title(im, t)
        if t < EV["asm"]:
            if t > .3: bubble(im, (540, 620), L("また間違えた…", "Not again..."), 66, q(.3), at("me", t))
        else: shout(im, (540, 560), L("ドーーン!!", "KA-CHING!!"), L(170, 180), q(EV["asm"]) * w, 7)
    elif t < c[2]:
        tag(im, (540, 170), L("1950年代 アメリカ", "AMERICA, 1950s"), L(80, 92), q(c[1] + .1), "#3A6FD8")
        n = int((t - c[1]) * 4); u = (t - c[1]) * 4 % 1
        if t > c[1] + .5 and u < .75: shout(im, ((560, 860, 700)[n % 3], (740, 690, 800)[n % 3]), L("カタ", "CLACK"), L(92, 92), 1.1 - .2 * u, (8, -8, 4)[n % 3], "#FFE03A")
        if t > c[1] + 1.6: tag(im, (at("me", t)[0] + 60, at("me", t)[1] - 70), L("ベティさん", "BETTE"), 60, q(c[1] + 1.6), "#FF3D7F")
    elif t < c[3]:
        if t < EV["ty"]: text(im, (540, 230), L("カタカタカタ…", "CLACK CLACK..."), L(110, 110), q(c[2] + .05))
        elif t < EV["b2"]: shout(im, (540, 230), L("あっ!!", "OOPS!!"), L(280, 270), q(EV["ty"]) * w, -6)
        elif t > EV["b2"] + .15: shout(im, (600, 1100), L("全部やり直し!!", "START OVER!!"), L(125, 160), q(EV["b2"] + .15) * w, -4)
    elif t < c[4]:
        if t < EV["paint"]: tag(im, (640, 330), L("窓に絵を描く人", "WINDOW PAINTER"), 62, q(c[3] + .2), "#FF7A00"); bubble(im, (380, 640), L("あ、失敗", "Oops, a smudge"), 54, q(c[3] + .9), at("mis", t)) if t > c[3] + .9 else None
        elif t < EV["idea"]: shout(im, (560, 300), L("上から塗る!", "PAINT OVER!"), L(168, 178), q(EV["paint"]) * w, 5, "#3A86FF")
        else: shout(im, (540, 300), L("これだ!!", "THAT'S IT!!"), L(260, 205), q(EV["idea"]) * w, -5)
    elif t < c[5]:
        if t < EV["br"]: shout(im, (540, 270), L("ミス退治!", "FIX TIME!"), L(200, 215), q(c[4] + .1) * w, 5, "#3A86FF")
        elif t < EV["gone"]: shout(im, (540, 300), L("ペタペタッ!", "SWIPE SWIPE!"), L(180, 172), q(EV["br"]) * w, -5, "#FFE03A", "#1A1420")
        elif t < EV["new"]: shout(im, (640, 330), L("消えた!!", "GONE!!"), L(230, 240), q(EV["gone"]) * w, 6)
        else: tag(im, (540, 230), L("修正液、誕生!", "CORRECTION FLUID"), L(118, 84), q(EV["new"] + .1), "#FF3D7F")
    elif t < c[6]:
        if t > EV["m5"]:
            u = ease_(t, EV["m5"], .55); s = f"{int(4750 * u):,}万ドル!!" if JA else f"${47.5 * u:.1f}M!!"; shout(im, (540, 260), s, L(132, 270), (1 if u < 1 else w), 4)
        else: tag(im, (540, 220), L("1979年", "1979"), 120, q(c[5] + .1), "#3A6FD8")
    elif t < EV["brk"]:
        if t < EV["h6"]: shout(im, (540, 290), L("困りごと", "PROBLEM"), L(220, 240), q(c[6] + .08) * w, -5, "#8338EC")
        else: shout(im, (540, 290), L("商品!!", "PRODUCT!!"), L(310, 225), q(EV["h6"]) * w, 6)
    else: title(im, t)

SFXDUCK, VOL = .62, 1.35     # 声を優先する
MUSIC = ([(65, 69, 72, 77), (62, 65, 69, 74), (58, 62, 65, 70), (60, 64, 67, 72)], [0, 1, 2, None, 3, 2, None, 1], 0)
def s_key(t, g=.16): add(sfx, t, tone(1150, .06, .012, ((1, 1), (2.3, .6))) + .8 * noise(.06, .008), g)
def s_ding(t, g=.2): add(sfx, t, tone(2349, 1.0, .3, BELL), g)
def s_brush(t, g=.3): n = int(.17 * R); add(sfx, t, np.convolve(rng.standard_normal(n), np.ones(9) / 9, "same") * np.sin(np.pi * np.arange(n) / n) * 1.8, g)
def sound():
    c, e = EV["cut"], EV
    s_boom(.02, .5); s_sad(.2, .16); s_pop(.3, 300, .2); s_riser(e["asm"] - .4, .38, .3); s_boom(e["asm"], .95); [s_coin(e["asm"] + .08 + k * .1, .13) for k in range(6)]; s_tada(e["asm"] + .15, .13)
    s_whoosh(c[1] - .06, .35, .35); s_pop(c[1] + .12, 380, .25); k, i = c[1] + .3, 0
    while k < c[2] - .15: s_key(k, .15); k += (.125, .125, .19, .1)[i % 4]; i += 1
    s_ding(c[2] - .15, .12); s_pop(c[1] + 1.6, 520, .25); k = c[2] + .05
    while k < e["ty"] - .05: s_key(k, .17); k += .11
    s_ng(e["ty"], .3); s_boing(e["ty"] + .05, 240, .3); s_boom(e["ty"], .5); s_thud(e["b2"], .5); [add(sfx, e["b2"] + .15 + k * .16, noise(.12, .03, 2), .22) for k in range(5)]; s_sad(e["b2"] + .3, .12)
    s_whoosh(c[3] - .06, .35, .35); s_pop(c[3] + .2, 420, .25); s_pop(c[3] + .9, 300, .25); k = e["paint"]
    while k < e["idea"] - .2: s_brush(k, .3); k += .24
    s_ding(e["idea"], .2); s_glint(e["idea"] + .05, .12); s_boom(e["idea"], .5)
    s_whoosh(c[4] - .06, .35, .35); s_boing(c[4] + .15, 340, .25); k = e["br"]
    while k < e["gone"] - .05: s_brush(k, .45); s_pop(k + .08, 360, .12); k += .19
    s_pop(e["gone"], 700, .4); s_glint(e["gone"] + .05, .13); s_thud(e["new"] + .1, .6); s_tada(e["new"] + .15, .18)
    s_whoosh(c[5] - .06, .35, .35); [s_coin(c[5] + .25 + k * .09, .07) for k in range(7)]; s_riser(max(c[5] + .2, e["m5"] - .5), .45, .3); s_boom(e["m5"] + .5, .9); [s_coin(e["m5"] + k * .08, .1) for k in range(12)]; s_tada(e["m5"] + .6, .16)
    s_whoosh(c[6] - .06, .3, .3); s_ng(c[6] + .08, .18); s_whoosh(e["h6"] - .3, .5, .3); s_boom(e["h6"], .8); s_tada(e["h6"] + .08, .18); s_glint(e["h6"] + .25, .08); s_whoosh(e["brk"], .6, .36)
def gate(tt):
    e, c = EV, EV["cut"]; g = np.ones_like(tt)
    for a, b, v in ((0, e["asm"], .12), (e["ty"] - .1, e["b2"], 0), (e["idea"] - .25, e["idea"], 0), (e["gone"] - .02, e["gone"] + .3, 0), (e["m5"] - .3, e["m5"], 0), (c[6], e["h6"], .25)): g = np.where((tt >= a) & (tt < b), v, g)
    k = int(.02 * R); return np.convolve(g, np.ones(k) / k, "same")
