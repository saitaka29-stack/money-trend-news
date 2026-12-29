# 買い物カートの発明：字幕・描き文字・吹き出し・効果音（common/overlay.py から読み込まれる）
exec(compile(open(f"{V}/../common/comic.py").read(), "comic.py", "exec"), globals())
C = 1600; CSIZE = L(84, 78); SFX = .6
CAP = [(0, .02, .36, 1725, ["[買い物カート]。"]), (0, .36, 1.05, 1725, ["実は、最初は", "[嫌がられた]んです"]),
    (1, 0, .68, C, ["登場したのは[1937年]"]), (1, .68, 1.07, C, ["アメリカの", "[スーパー]"]),
    (2, 0, .38, C, ["男性は", "[かっこ悪い]と言い"]), (2, .39, 1.05, C, ["女性は、[ベビーカー]", "みたいだと嫌がりました"]),
    (3, 0, .29, C, ["そこで店主は"]), (3, .29, .8, C, ["カートを[押す役の人]を", "雇った"]), (3, .8, 1.08, C, ["…と言われています"]),
    (4, 0, .5, C, ["[楽しそうに使う姿]を見て"]), (4, .5, 1.06, C, ["お客さんも", "[まね]し始めました"]),
    (5, 0, .61, C, ["変えたのは、", "[商品]ではなく"]), (5, .61, 1.1, C, ["[見せ方]だったんです"]),
    (6, 0, .46, C, ["人は、[使っている人]を", "見て動く"]), (6, .46, 1.05, C, ["だから今日も、カートは", "[店を走っています]"])]
if EN: CAP = [(0, .02, 1.1, 1725, ["Nobody wanted the", "[first shopping cart]"]),
    (1, 0, .5, C, ["It showed up in [1937]"]), (1, .5, 1.06, C, ["in an American", "[supermarket]"]),
    (2, 0, .47, C, ["Men said", "it looked [weak]"]), (2, .48, 1.05, C, ["Women said it looked", "like a [baby carriage]"]),
    (3, 0, .33, C, ["So, [the story goes],"]), (3, .33, 1.06, C, ["the owner [hired people]", "to push carts around"]),
    (4, 0, .5, C, ["Shoppers saw them", "[having fun]"]), (4, .5, 1.06, C, ["and started to", "[copy them]"]),
    (5, 0, .5, C, ["He didn't change", "[the product]"]), (5, .5, 1.08, C, ["He changed", "[how people saw it]"]),
    (6, 0, .46, C, ["[People follow people]"]), (6, .46, 1.08, C, ["That's why carts are", "[still rolling] today"])]
CUTS = [EV["store"], EV["man"], EV["lady"], EV["idea"], EV["act"], EV["watch"], EV["same"], EV["show"], EV["march"], EV["loop"]]
def title(im, t):
    u = t if t < 5 else t - END; k = 1 if u < EV["hit"] else 1 + .15 * math.exp(-(u - EV["hit"]) * 7)
    text(im, (540, 215), L("最初の買い物カート", "THE FIRST SHOPPING CART"), L(88, 70), 1); text(im, (540, 385), L("[だれも使わない!?]", "[NOBODY WANTED IT!?]"), L(118, 84), k)
def bulb(im, x, y, k):
    if k <= .05: return
    d = ImageDraw.Draw(im); r = 82 * k
    for i in range(9):
        g = math.pi * (1 + i / 8); d.line((x + math.cos(g) * r * 1.4, y + math.sin(g) * r * 1.4, x + math.cos(g) * r * 1.85, y + math.sin(g) * r * 1.85), fill=DK, width=12)
    d.ellipse((x - r, y - r, x + r, y + r), fill=YE, outline=DK, width=10); d.rounded_rectangle((x - r * .45, y + r * .8, x + r * .45, y + r * 1.45), 10, fill="#C9CED6", outline=DK, width=9)
def draw(im, t):
    h = EV["hit"]
    if t < EV["store"] or t >= EV["loop"]:
        shake(im, t, h, 18); focus(im, t, 540, 1000, 640 if h < t < 1.3 else 780)
        art(im, t, h, 1.6, (540, 1385), "プイッ!!", "HMPH!", 220, 6, "#8338EC"); title(im, t)
    elif t < EV["man"]:
        art(im, t, EV["jan"] + .3, EV["man"], (540, 420), "ジャーン!", "TA-DA!", 190, 5); k = pop(t, EV["store"] + .1)
        tag(im, (540, 170), L("1937年 アメリカ", "1937, USA"), 72, k, "#2F7BF6")
    elif t < EV["lady"]:
        a = EV["man"] + .35; focus(im, t, 540, 1000, 760, 170); bubble(im, (470, 420), L(["かっこ", "悪い!"], ["Too", "weak!"]), 128, slam(t, a), (-.7, 1))
    elif t < EV["idea"]:
        a = EV["lady"] + .3; focus(im, t, 540, 1000, 760, 170); bubble(im, (565, 380), L(["ベビーカー", "みたい!"], ["Like a baby", "carriage!"]), L(112, 100), slam(t, a), (.6, 1), "#FFE3EE")
        art(im, t, EV["hood"], EV["hood"] + .8, (250, 660), "ポンッ", "pop", 100, 8, "#FF5C9A")
    elif t < EV["act"]:
        a = EV["idea"] + .25; focus(im, t, 540, 1050, 700); x, y = anchor("keep", t); bulb(im, x, 470, pop(t, a)); art(im, t, a, EV["act"], (540, 215), "ひらめいた!", "I'VE GOT IT!", 140, -4, "#FF8A1F")
    elif t < EV["watch"]:
        a = EV["act"]
        for k in (1, 2, 3): x, y = anchor(f"a{k}", t); tag(im, (x, y - 95), L("押す役", "HIRED"), 44, pop(t, a + .85 + k * .1), RE)
        art(im, t, a + .15, EV["watch"], (540, 270), "コロコロ〜", "roll roll", 170, -4, "#2F7BF6")
        text(im, (540, 1800), L("※店主本人が後年に語った話です", "*As the owner himself told it years later"), L(38, 38), 1)
    elif t < EV["same"]:
        n = 3 + sum(t >= j for j in EV["join"]); last = [j for j in EV["join"] if t >= j]
        text(im, (540, 215), L(f"カート [{n}台]", f"[{n}] CARTS"), 130, 1 + .16 * (max(0, 1 - (t - last[-1]) / .14) if last else 0))
        if last: art(im, t, last[-1], last[-1] + .3, (540 + (-1) ** len(last) * 270, 1390), "私も!", "Me too!", 100, 8, "#FF8A1F")
    elif t < EV["show"]: text(im, (540, 250), L("商品は [同じ]", "SAME [CART]"), 130, pop(t, EV["same"] + .15))
    elif t < EV["march"]:
        focus(im, t, 540, 980, 720, 200, (255, 255, 255)); text(im, (540, 200), L("[見せ方]を変えた", "[NEW LOOK]"), L(116, 130), 1); art(im, t, EV["show"] + .05, EV["march"], (540, 390), "パァッ!", "SHINE!", 170, 5, "#FF5C9A")
    else:
        a = S[6] + D[6] * .5; art(im, t, EV["march"] + .1, a, (540, 260), "ガラガラッ", "RATTLE", 170, -4, "#2F7BF6"); art(im, t, a, EV["loop"], (540, 260), "大行列!", "EVERYONE!", 210, 5)
    border(im, t)

# ---------- 音：車輪の「コロコロ」が1台ずつ増えて、合奏になる ----------
CHO = [(60, 64, 67, 72), (57, 60, 64, 69), (53, 57, 60, 65), (55, 59, 62, 67)]
MUSIC = (CHO, None, 0)
def music(ch, pat, root):
    """軽快な行進曲ふう。まねする人が増えるほど楽器が増える"""
    b_ = np.zeros(N); bars = 16; bar = END / bars; e = bar / 8; f = lambda m: 440 * 2 ** ((m - 69) / 12)
    for b in range(bars):
        c = ch[b % 4]; t0 = b * bar; late = t0 > EV["join"][0] and not EV["same"] - .3 < t0 < EV["show"] - .3
        for k in range(8):
            q = t0 + k * e
            if k % 4 == 0: add(b_, q, tone(f(c[0] - 24), .35, .15, ((1, 1), (2, .6), (3, .3))), .36, True); n = int(.2 * R); add(b_, q, np.sin(2 * np.pi * np.cumsum(np.geomspace(140, 45, n)) / R) * env(n, .07), .45, True)
            if k % 4 == 2: add(b_, q, tone(f(c[2] - 24), .3, .12, ((1, 1), (2, .6))), .3, True); add(b_, q, noise(.12, .03, 2), .26, True); [add(b_, q, tone(f(m), .25, .07, MAR), .1, True) for m in c[1:]]
            if k % 2: add(b_, q, noise(.04, .009), .05, True)
            if k in (0, 2, 3, 5, 6): add(b_, q, tone(f(c[(k * 2 + b) % 4] + 12), .35, .08, MAR), .15, True)
            if late: add(b_, q, tone(f(c[k % 4] + 24), .3, .07, BELL), .05, True); add(b_, q + e / 2, noise(.03, .006), .05, True)
    return b_
def GAIN(x):
    g = np.where((x > S[6] - .15) & (x < S[6] + .8), .6, 1.)
    for a, b in ((EV["hit"], EV["hit"] + .75), (EV["idea"] - .02, EV["idea"] + .24), (EV["same"], EV["show"] - .02)): g *= 1 - (.95 * np.clip((x - a) / .03, 0, 1) * np.clip((b - x) / .04, 0, 1))
    return g
def s_roll(a, b, n=1, g=.1):
    """車輪の音。n台ぶん、音の高さとタイミングをずらして重ねる"""
    for k in range(n):
        t = a + k * .031
        while t < b: add(sfx, t, tone((523, 659, 784, 587, 698, 880, 988, 1047)[k % 8], .07, .02, MAR) + noise(.07, .01)[: int(.07 * R)] * .5, g / n ** .55); t += .125
def s_huh(t, f0=330, g=.22):
    n = int(.32 * R); u = np.arange(n) / n; add(sfx, t, sum(a * np.sin(2 * np.pi * k * np.cumsum(f0 * (1 - .35 * u)) / R) for k, a in ((1, 1), (2, .6), (3, .4))) * np.sin(np.pi * u) ** .6, g)
def sound():
    h = EV["hit"]; s_whoosh(h - .1, 1., .3); s_boom(h, .9); [s_huh(h + .02 + k * .05, f, .16) for k, f in enumerate((300, 380, 450))]; s_sad(h + .55)
    for c in CUTS[:-1]: s_whoosh(c - .1, .45 if c not in (EV["march"],) else .12, .3)
    s_roll(EV["store"], EV["store"] + .5, 1, .16); s_tada(EV["jan"] + .3, .15)
    s_boom(EV["man"] + .35, .45); s_huh(EV["man"] + .4, 210, .14); s_boom(EV["lady"] + .3, .45); s_huh(EV["lady"] + .35, 420, .12); s_pop(EV["hood"] + .2, 500, .35)
    s_ok(EV["idea"] + .25, .28); s_roll(EV["act"], EV["watch"], 3, .1)
    j = EV["join"] + [EV["same"] - .05]; s_roll(EV["watch"], j[0], 3, .09)
    for k in range(5):
        s_roll(j[k], j[k + 1], 4 + k, .1); f = 523 * 2 ** ((0, 2, 4, 7, 12)[k] / 12); add(sfx, j[k], tone(f, .4, .12, MAR), .34); s_pop(j[k], 420 + 60 * k, .2)
    s_sad(EV["same"] + .3); s_rise(EV["show"] - .4, .4, .2); s_tada(EV["show"] + .05, .17); s_boom(EV["show"], .45)
    s_roll(S[6] + 1., EV["loop"], 8, .11); a = S[6] + D[6] * .5; s_boom(a, .4); s_tada(a + .05, .1); s_rise(EV["loop"] - .05, .55, .28)
