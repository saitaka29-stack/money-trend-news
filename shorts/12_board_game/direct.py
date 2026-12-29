"""独り占めゲームの皮肉：描き文字・吹き出し・字幕・音（overlay.py から読み込まれる）"""
exec(open(f"{V}/../common/comic_talk.py").read(), globals())
CAP = caps([(0, 0, 1, ["土地を[独り占め]", "したら勝ち"]), (0, 1, 2, ["あの有名な", "ボードゲームには"]), (0, 2, 3, ["[皮肉な秘密]が", "あります"]), (1, 0, 1, ["元になったのは"]), (1, 1, 2, ["[1904年]に"]), (1, 2, 3, ["アメリカの女性が", "[特許]を取ったゲーム"]), (2, 0, 1, ["伝えたかったのは"]), (2, 1, 2, ["[独り占めの怖さ]", "でした"]),
    (3, 0, 1, ["ところが"]), (3, 1, 2, ["広まったのは"]), (3, 2, 3, ["[独り占めして勝つ]", "ルールの方"]), (4, 0, 1, ["別の男性がそれを", "[売り込み]"]), (4, 1, 2, ["世界的な[大ヒット]に", "なります"]), (5, 0, 1, ["一方"]), (5, 1, 2, ["女性が特許を", "売った値段は"]), (5, 2, 3, ["たったの[500ドル]"]), (5, 3, 4, ["と伝えられています"]), (6, 0, 1, ["[アイデアの値段]は"]), (6, 1, 2, ["[契約]で決まる。"])],
   [(0, 0, 1, ["[Own everything,]"]), (0, 1, 2, ["and [you win]"]), (0, 2, 2.5, ["But that famous", "board game"]), (0, 2.5, 3, ["has an [ironic secret]"]), (1, 0, .52, ["It began with a game", "an American woman"]), (1, .52, 1, ["[patented] in [1904]"]), (2, 0, .45, ["She wanted to show"]), (2, .45, 1, ["how [harmful]", "monopolies are"]),
    (3, 0, .5, ["But the version", "that [spread]"]), (3, .5, 1, ["was the one where you", "[crush everyone]"]), (4, 0, 1, ["A man [pitched it]", "to a game company,"]), (4, 1, 2, ["and it became a", "[worldwide hit]"]), (5, 0, 1, ["And [her patent?]"]), (5, 1, 1.45, ["It reportedly", "sold for"]), (5, 1.45, 2, ["just [500 dollars]"]), (6, 0, .5, ["A [great idea]", "is only worth"]), (6, .5, 1, ["[the deal you sign.]"])])
def title(im, t):
    k = 1 + .025 * math.sin(t * 7); text(im, (540, 165), L("作った人の取り分", "THE GAME'S CREATOR GOT"), L(112, 72), k); text(im, (540, 310), L("[これだけ!?]", "[JUST $500?!]"), L(165, 148), k)
def back_(t, a, d): x = max(0, min(1, (t - a) / d)); return (1 + 2.7 * (x - 1) ** 3 + 1.7 * (x - 1) ** 2) if t > a else 0
def card(im, xy, ls, size, col, rot):
    """3Dのカードの上に文字を書く"""
    f = font(int(size)); l = Image.new("RGBA", (700, 700), (0, 0, 0, 0)); d = ImageDraw.Draw(l)
    for i, s in enumerate(ls): d.text((350, 350 + (i - .5) * size * 1.3), s, font=f, fill=col, anchor="mm")
    l = l.rotate(rot, Image.BICUBIC); im.paste(l, (int(xy[0] - 350), int(xy[1] - 350)), l)
def draw(im, t):
    t = fidx(t) / T["fps"]; c = EV["cut"]; q = lambda a, d=.2: pop(t, a, d); w = 1 + .06 * math.sin(t * 22)
    if t < c[1]:
        if EV["land"] < t < .7: shout(im, (300, 640), L("ドーン!!", "BOOM!!"), 130, q(EV["land"]) * w, 10)
        elif .7 < t < EV["irony"]: bubble(im, (800, 620), L("全部おれの!", "ALL MINE!"), 58, q(.7), (at("k", t)[0] + 90, at("k", t)[1] + 90), True)
        elif t > EV["irony"]: shout(im, (540, 1425), L("実は、逆!?", "PLOT TWIST!"), 150, q(EV["irony"]) * w, 5, "#8338EC")
        title(im, t)
    elif t < c[2]:
        tag(im, (540, 180), L("1904年 アメリカ", "1904, USA"), 92, q(c[1] + .08), "#3A86FF")
        if t > EV["pat"]: shout(im, (560, 390), L("特許取得!!", "PATENTED!!"), 170, q(EV["pat"]) * w, 5, "#1FBF5B")
        elif t > c[1] + .5: bubble(im, (540, 480), L("できた!", "I made this!"), 66, q(c[1] + .5), (at("w", t)[0], at("w", t)[1] - 10))
    elif t < c[3]:
        if t < EV["fear"]: shout(im, (540, 190), L("独り占めは…", "MONOPOLIES..."), 130, q(c[2] + .05), 3, "#C9D4FF", "#2B3266")
        else: shout(im, (540, 190), L("コワい!!", "HURT EVERYONE!!"), L(220, 140), q(EV["fear"]) * w, 5)
        if t > EV["fear"] + .2: bubble(im, (800, 1410), L("家賃が払えない…", "I can't pay..."), 50, q(EV["fear"] + .2), (at("p", t)[0], at("p", t)[1] + 60))
    elif t < c[4]:
        u = max(0, back_(t, EV["turn"], .4)); card(im, at("g", t), L(("みんなで", "豊かに"), ("EVERYONE", "WINS")), L(80, 72) * (1 - .4 * u), "#1FAE5B", 10 * u); card(im, at("r", t), L(("独り占めで", "勝ち"), ("CRUSH", "THEM ALL")), L(68, 78) * (1 + .42 * u), "#E0342F", 0)
        if t < EV["turn"]: text(im, (540, 230), L("ルールは[2つ]あった", "IT HAD [2 RULE SETS]"), L(100, 88), q(c[3] + .08))
        else: shout(im, (540, 230), L("こっちが広まった!!", "THIS ONE SPREAD!!"), L(118, 130), q(EV["turn"]) * w, 5)
    elif t < c[5]:
        if t < EV["hit"]: bubble(im, (360, 420), L("これ、売れますよ!", "This will sell!"), 64, q(c[4] + .15), (at("m", t)[0], at("m", t)[1] - 10))
        else: shout(im, (540, 150), L("世界的ヒット!!", "WORLDWIDE HIT!!"), L(150, 140), q(EV["hit"]) * w, 4)
    elif t < c[6]:
        if t < EV["bill"]: shout(im, (540, 330), L("大ヒット!!", "HUGE HIT!!"), 180, q(c[5] + .08) * w, 6, "#FFE03A")
        else: tag(im, (540, 110), L("大ヒットしたゲーム", "THE HIT GAME"), 60, q(EV["bill"]), "#FF7A00"); shout(im, (770, 1060), L("500ドル…", "$500..."), L(118, 150), q(EV["bill"] + .1) * w, 4, "#C9D4FF", "#2B3266"); note(im, L("※1935年ごろの金額", "*Around 1935"))
    elif t < EV["drop"]:
        text(im, (540, 190), L("[アイデア]の値段は…", "A [GREAT IDEA] IS WORTH"), L(108, 76), q(c[6] + .08))
        if t > EV["sign"]: shout(im, (540, 380), L("契約で決まる!!", "THE DEAL!!"), L(150, 200), q(EV["sign"] + .1) * w, 5)
    else: title(im, t)
MUSIC = ([(57, 60, 64, 69), (53, 57, 60, 65), (60, 64, 67, 72), (55, 59, 62, 67)], [0, 1, None, 2, 3, None, 2, 1], 2)
def s_pen(t, d): [add(sfx, t + k * .07, noise(.06, .03, 5), .3 if k % 2 else .2) for k in range(int(d / .07))]
def sound():
    c, e = EV["cut"], EV; s_boom(e["land"], .9); [s_pop(.35 + k * .07, 420 + 40 * k, .2) for k in range(8)]; [s_coin(1.0 + k * .4, .08) for k in range(4)]; s_boing(e["irony"], 240, .3); s_boom(e["irony"], .5)
    s_pop(c[1] + .08, 400, .3); s_pop(c[1] + .5, 560, .25); s_thud(e["pat"] + .05, .7); s_tada(e["pat"] + .1, .16); [s_thud(c[2] + .05 + k / 2.2, .55) for k in range(int((c[3] - c[2]) * 2.2))]; s_boom(e["fear"], .7); s_sad(e["fear"] + .25, .2)
    s_ok(c[3] + .1); s_riser(e["turn"] - .4, .38, .3); s_boom(e["turn"], .9); [s_boing(e["turn"] + .3 + k * .13, 320 + 60 * k, .2) for k in range(3)]
    s_pop(c[4] + .15, 480, .3); s_whoosh(c[4] + .7, .3, .5); s_boom(e["hit"], .7); [s_thud(e["hit"] + .2 + k * .05, .14) for k in range(18)]; s_tada(e["hit"] + .2, .2); s_glint(e["hit"] + .8, .1)
    [s_coin(c[5] + k * .13, .1) for k in range(max(2, int((e["bill"] - c[5] - .1) / .13)))]; s_thud(e["bill"], .6); s_sad(e["bill"] + .25, .28)
    s_pop(c[6] + .08, 520, .3); s_pen(e["sign"], .75); s_boom(e["sign"] + .1, .6); s_glint(e["sign"] + .75); s_whoosh(e["drop"] - .05, .5, .4)
def gate(tt): e, c = EV, EV["cut"]; return gates(tt, (0, e["land"] + .5, 0), (e["irony"] - .1, e["irony"] + .4, 0), (c[2], c[3], .35), (e["turn"] - .4, e["turn"], 0), (e["bill"] - .05, c[6], .0))
