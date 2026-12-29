"""ただの石：漫画の描き文字・吹き出し・字幕・音（overlay.py から読み込まれる）"""
exec(open(f"{V}/../common/comic_talk.py").read(), globals())     # 吹き出し・描き文字・音の部品
if JA: _c = [(0, 0, 1, ["[ただの石]が、"]), (0, 1, 2, ["[100万個以上]", "売れました"]), (1, 0, 1, ["1975年のアメリカ"]), (1, 1, 3, ["値段は、", "[およそ1200円]"]),
    (2, 0, 1, ["売った男は、"]), (2, 1, 2, ["石を[ペット]だと", "言い張りました"]), (3, 0, 1, ["[空気穴つきの箱]に入れ"]), (3, 1, 2, ["[飼い方の説明書]まで", "つけたのです"]),
    (4, 0, 1, ["[おすわり]は得意"]), (4, 1, 3, ["でも、[お手]は", "できません"]), (5, 0, 1, ["みんなが買ったのは", "[石ではなく]"]), (5, 1, 2, ["[友達と笑える時間]", "でした"]),
    (6, 0, 1, ["[物が同じ]でも、"]), (6, 1, 2, ["[楽しみ方]をつければ", "商品になります。"])]
else: _c = [(0, 0, .33, ["One man sold"]), (0, .33, 1, ["[over a million]", "plain rocks"]), (1, 0, .43, ["It was [1975],"]), (1, .43, 1, ["and each one cost", "[about four dollars]"]),
    (2, 0, .31, ["His [trick?]"]), (2, .31, 1, ["He called the rock", "[a pet]"]), (3, 0, .62, ["It came in a box", "with [air holes]"]), (3, .62, 1, ["and a", "[training manual]"]),
    (4, 0, .49, ["It was great", "at [sit]"]), (4, .49, 1, ["Not so great", "at [shake]"]), (5, 0, .55, ["People weren't just", "buying [a rock]"]), (5, .55, 1, ["They were buying", "[a laugh with friends]"]),
    (6, 0, .71, ["Same old thing,", "[new way to enjoy it]"]), (6, .71, 1, ["That's [a product.]"])]
CAP = [(i, _t(i, a) / D[i] if JA else a, _t(i, b) / D[i] if JA else b, C, l) for i, a, b, l in _c]
def title(im, t):
    k = 1 + .025 * math.sin(t * 7)
    if JA: text(im, (540, 175), "[ただの石]が", 150, k); text(im, (540, 340), "100万個売れた!?", 122, k)
    else: text(im, (540, 175), "[JUST A ROCK]", 138, k); text(im, (540, 325), "1 MILLION SOLD?!", 108, k)
def draw(im, t):
    t = fidx(t) / T["fps"]; c = EV["cut"]; e = EV; q = lambda a, d=.2: pop(t, a, d); w = 1 + .06 * math.sin(t * 22)
    if t < c[1]:
        if t > e["open"] + .35: shout(im, (270, 600), L("ドヤッ!!", "TA-DA!!"), L(150, 170), q(e["open"] + .35) * w * (1 - ease_(t, e["b0"] + .5, .2)), 10)
        if t > e["b0"] + .3: shout(im, (540, 1390), L("ドサドサッ!!", "BOOM BOOM!!"), L(130, 160), q(e["b0"] + .3) * w, -5, "#FFE03A")
        title(im, t)
    elif t < c[2]:
        tag(im, (540, 130), L("1975年 アメリカ", "USA, 1975"), 76, q(c[1] + .05), "#3A6FD8")
        if t < e["b1"]: bubble(im, (L(400, 380), 420), L("え、石だよね？", "Is that... a rock?"), 62, q(c[1] + .35), at("l", t))
        else: shout(im, (540, 258), L("石が!?", "FOR A ROCK?!"), L(135, 135), q(e["b1"] + .25) * w, -6)
        if t > e["b1"]: text(im, (540, 1845), L("※当時のレートで計算した目安", "*$3.95 to $4 depending on the source"), 40)
    elif t < c[3]:
        if t < e["b2"]: text(im, (at("f", t)[0] - 10, at("f", t)[1] - 90), "[？]" if JA else "[?]", 190, q(c[2] + .1))
        else: bubble(im, (540, 330), L("ペットです!!", "IT'S A PET!!"), L(118, 118), q(e["b2"]) * w, (at("sl", t)[0] + 20, at("sl", t)[1] - 10), True)
        if t > e["b2"] + .6: tag(im, (at("f", t)[0], at("f", t)[1] - 70), L("えぇ…", "Umm..."), 56, q(e["b2"] + .6), "#6B7890")
    elif t < c[4]:
        if t > c[3] + 1.05: h = at("hole", t); tag(im, (300, 150), L("空気穴", "AIR HOLES"), 70, q(c[3] + 1.05), "#FF3B3B"); d = ImageDraw.Draw(im); d.line((300, 215, h[0], h[1] - 30), fill=BLK, width=14); shout(im, (800, 190), L("息できる!", "PHEW!"), L(96, 140), q(c[3] + 1.2), -7, "#1FBF5B")
        elif t > c[3] + .3: shout(im, (790, 260), L("スポッ", "PLOP!"), 150, q(c[3] + .3), -8, "#FFE03A")
        if t > e["b3"] + .2: bubble(im, (L(760, 740), 1120), L("ふむふむ…", "Interesting..."), 62, q(e["b3"] + .2), (at("by", t) or (300, 1200)))
    elif t < c[5]:
        if t < e["b4"] - .02: bubble(im, (330, 200), L("おすわり!", "SIT!"), L(92, 110), q(c[4] + .08), at("sl", t), True)
        if t > c[4] + .45: tag(im, (at("rk", t)[0], at("rk", t)[1] - 70), L("完ぺき!!", "PERFECT!!"), 76, q(c[4] + .45) * w, "#1FBF5B")
        if e["b4"] + .15 < t < e["b4"] + .6: bubble(im, (L(520, 540), 1085), L("お手!", "Shake!"), 78, q(e["b4"] + .15), (at("by", t) or (300, 1250)))
        if t > e["b4"] + .6: shout(im, (560, 1090), L("シーン…", "(silence)"), L(130, 130), q(e["b4"] + .6), 0, "#FFFFFF", "#4B5488")
    elif t < c[6]:
        if t < e["b5"]: bubble(im, (540, 330), L("えっ、ぼくじゃないの!?", "Wait... not me?!"), L(72, 88), q(c[5] + .2), at("rk", t))
        else: shout(im, (540, 260), L("わはははは!!", "HA HA HA!!"), L(160, 220), q(e["b5"]) * w, 5); shout(im, (860, 520), L("石て!!", "LOL!!"), 120, q(e["b5"] + .5) * w, -10, "#FFE03A")
    elif t < e["brk"]:
        if t < e["b6"]: tag(im, (at("rk", t)[0], at("rk", t)[1] - 190), L("ただの石", "JUST A ROCK"), 84, q(c[6] + .08), "#6B7890")
        else: shout(im, (540, 250), L("大ヒット商品!!", "A HIT PRODUCT!!"), L(140, 168), q(e["b6"] + .05) * w, 4); tag(im, (540, 1400), L("石＋楽しみ方", "ROCK + FUN"), 78, q(e["b6"] + .5), "#FF3D7F") if t > e["b6"] + .5 else None
    else: title(im, t)

# ---------- 音 ----------
MUSIC = ([(60, 64, 67, 72), (65, 69, 72, 77), (62, 65, 69, 74), (55, 59, 62, 67)], [0, None, 2, 3, None, 1, 2, None], 0)
def s_rock(t, g=.4): add(sfx, t, tone(145, .22, .05, ((1, 1), (2.7, .5), (5.3, .3))) + .7 * noise(.22, .02, 3), g)
def s_bell(t, g=.12): [add(sfx, t + k * .06, tone(f, .5, .12, BELL), g) for k, f in enumerate((2349, 2794))]
def s_laugh(t, g=.16): [s_boing(t + k * .13, 520 - 40 * (k % 3), g) for k in range(6)]
def sound():
    c, e = EV["cut"], EV
    for k in range(4): s_rock(.01 + k * .05, .16)
    s_boom(e["open"], .5); s_pop(e["open"], 300, .4); s_rock(e["open"] + .4, .8); s_tada(e["open"] + .42, .12)
    for k in range(14): s_rock(e["b0"] + .25 + k * .068, .2 + .02 * (k % 3))
    s_whoosh(c[1] - .08, .4, .3); s_boing(c[1] + .35, 300, .2); s_boom(e["b1"], .5); s_coin(e["b1"] + .12, .24); s_ng(e["b1"] + .3, .14)
    s_whoosh(c[2] - .05, .4, .3); s_pop(c[2] + .1, 380, .3); s_riser(e["b2"] - .35, .33, .3); s_boom(e["b2"], .85); s_bell(e["b2"] + .1); s_bell(e["b2"] + .35, .08); s_sad(e["b2"] + .6, .1)
    s_whoosh(c[3], .4, .3); s_rock(c[3] + .35, .6); s_whoosh(c[3] + .7, .5, .3); s_thud(c[3] + 1.03, .7); s_pop(c[3] + 1.1, 620, .3); s_ok(e["b3"] + .2); s_whoosh(e["b3"], .4, .3)
    s_pop(c[4] + .08, 500, .3); s_rock(c[4] + .42, .3); s_tada(c[4] + .47, .16); s_thud(e["b4"], .4); s_pop(e["b4"] + .15, 420, .3)
    for k in range(3): add(sfx, e["b4"] + .55 + k * .22, tone(4200, .12, .05, ((1, 1), (1.02, 1))), .035)     # 虫の声
    s_sad(c[5] + .1, .2); s_boom(e["b5"], .8); s_laugh(e["b5"] + .05); s_laugh(e["b5"] + .8, .11); s_tada(e["b5"] + .1, .1)
    s_rock(c[6] + .05, .5); s_riser(e["b6"] - .32, .3, .35); s_boom(e["b6"], .9); s_tada(e["b6"] + .1, .16); s_glint(e["b6"] + .3, .08)
    for k in range(10): s_rock(e["b6"] + .3 + k * .07, .14)
    s_whoosh(e["brk"] - .05, .6, .3); s_thud(e["brk"] + .25, .6)
def gate(tt):
    e, c = EV, EV["cut"]; g = np.ones_like(tt)
    for a, b, v in ((0, e["open"] + .4, 0), (e["b2"] - .33, e["b2"], 0), (e["b4"], c[5], .0), (c[5], e["b5"], .15), (c[6], e["b6"], .1)): g = np.where((tt >= a) & (tt < b), v, g)
    k = int(.02 * R); return np.convolve(g, np.ones(k) / k, "same")
