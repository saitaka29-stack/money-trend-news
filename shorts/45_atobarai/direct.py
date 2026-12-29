"""年俸はなぜ後払い：描き文字・吹き出し・字幕・音（overlay.py から読み込まれる）"""
exec(open(f"{V}/../common/comic_talk.py").read(), globals())
CAP = caps([(0, 0, 1, ["[大谷選手]の年俸は"]), (0, 1, 3, ["なぜ[後払い]なの", "でしょうか?"]), (1, 0, 2, ["契約は[10年]で"]), (1, 2, 3, ["[7億ドル]"]), (2, 0, 2, ["でも", "その[97%]は"]), (2, 2, 3, ["[2034年]から"]), (2, 3, 4, ["もらう約束です"]), (3, 0, 1, ["しかも"]), (3, 1, 2, ["[利息]はつきません"]), (4, 0, 1, ["今のお金は", "[増やせる]ので"]), (4, 1, 2, ["あとでもらう", "[7億ドル]は"]), (4, 2, 3, ["[今の価値]だと"]), (4, 3, 4, ["約[4億6千万ドル]"]),
    (5, 0, 2, ["そのぶん", "[球団]は"]), (5, 2, 3, ["今の[選手集め]に"]), (5, 3, 4, ["お金を", "使いやすくなります"]), (6, 0, 1, ["[お金の価値]は"]), (6, 1, 2, ["[もらう時期]で"]), (6, 2, 3, ["[変わる]のです。"])],
   [(0, 0, 1, ["Why is [Shohei Ohtani]", "getting paid [so late?]"]), (1, 0, .62, ["His contract is", "[$700 million]"]), (1, .62, 1, ["for [10 years]"]), (2, 0, .45, ["But [97 percent] of it"]), (2, .45, 1, ["doesn't start", "until [2034]"]), (3, 0, 1, ["And it comes with", "[zero interest]"]), (4, 0, 1, ["Money today", "[can grow]"]), (4, 1, 1.45, ["so that deal", "is worth only"]), (4, 1.45, 2, ["about [$460 million]", "in today's money"]),
    (5, 0, .55, ["That makes it easier", "for the [team]"]), (5, .55, 1, ["to pay", "[other stars now]"]), (6, 0, .55, ["[When] you get paid"]), (6, .55, 1, ["matters as much", "as [how much.]"])])
def title(im, t): k = 1 + .02 * math.sin(t * 7); text(im, (540, 135), L("大谷選手の年俸", "OHTANI'S PAY"), L(124, 136), k); text(im, (540, 300), L("[なぜ後払い?]", "[WHY SO LATE?!]"), L(150, 128), k)
def draw(im, t):
    t = fidx(t) / T["fps"]; c = EV["cut"]; q = lambda a, d=.2: pop(t, a, d); w = 1 + .06 * math.sin(t * 22); img = L("※イラストはイメージです", "*Illustration only")
    if t < c[1] or t >= EV["drop"]:
        title(im, t); v = at("v", t); tag(im, (v[0], v[1] - 20), L("2034年まで開きません", "OPENS IN 2034"), L(74, 84), 1, "#E0263C")
        if EV["rat"] + .3 < t < c[1]: b = at("b", t); shout(im, (300, 1290), L("ガチャガチャ!", "RATTLE!"), L(90, 130), q(EV["rat"] + .3) * w, 8, "#FFE03A", "#2B1F4F")
        note(im, img)
    elif t < c[2]:
        if t < EV["deal"]: tag(im, (540, 170), L("10年契約!", "THE CONTRACT"), 120, q(c[1] + .05), "#3A6FD8")
        else: shout(im, (540, 210), L("7億ドル!!", "$700 MILLION!!"), L(210, 170), q(EV["deal"]) * w, 5)
        note(im, img)
    elif t < c[3]:
        if t < EV["shut"]:
            if t > EV["pct"]: shout(im, (540, 230), L("97%が後まわし!?", "97% LATER?!"), L(104, 190), q(EV["pct"]) * w, 4)
        else:
            v, s = at("v", t), at("s", t); shout(im, (540, 180), L("ガシャーン!!", "SLAM!!"), L(170, 220), q(EV["shut"]) * w, 5, "#FFE03A", "#2B1F4F"); tag(im, (v[0], v[1] - 20), L("2034年〜2043年", "2034 TO 2043"), 74, q(EV["shut"] + .15), "#E0263C"); tag(im, (800, 1225), L("今は年200万ドル", "$2M A YEAR NOW"), 54, q(EV["shut"] + .45), "#1F9D5B")
        note(im, L("※2023年12月に報じられた契約内容", "*Contract terms as reported in Dec 2023"))
    elif t < c[4]:
        if t < EV["zero"]: tag(im, (540, 200), L("増える…よね?", "IT GROWS... RIGHT?"), L(110, 88), q(c[3] + .02), "#1A1420", YE)
        else: shout(im, (540, 250), L("利息ゼロ!!", "ZERO INTEREST!!"), L(190, 160), q(EV["zero"]) * w, -4, "#3A6FD8")
    elif t < c[5]:
        if t < EV["fut"] - .12:
            if t > EV["gro"]: shout(im, (540, 200), L("今のお金は育つ!", "MONEY NOW GROWS!"), L(130, 140), q(EV["gro"]) * w, 4, "#1FBF5B")
        else:
            k = ease_(t, EV["dis"] - .1, .7); v = 7 - 2.4 * k; tag(im, (430, 170), L("今の価値にすると…", "IN TODAY'S MONEY"), L(92, 80), q(EV["dis"] - .1), "#1A1420", YE); shout(im, (430, 370), L(f"{v:.1f}億ドル", f"${v * 100:.0f}M"), L(170, 230), q(EV["fut"]) * (w if k >= 1 else 1), 3, "#E0263C" if k > 0 else "#FF9A1F")
        note(im, L("※年4.43%で割り引いた、大リーグの計算での目安", "*Discounted at 4.43% a year under MLB rules"))
    elif t < c[6]:
        if t < EV["newp"]: m = at("m", t); bubble(im, (430, 420), L("予算が空いた!", "Budget freed up!"), L(88, 80), q(EV["team"]), (m[0], m[1] - 10))
        else: shout(im, (540, 220), L("いらっしゃい!!", "WELCOME!!"), L(128, 210), q(EV["newp"]) * w, 5, "#FF3B3B")
    else:
        a, b = at("a", t), at("b", t); tag(im, (a[0], a[1] - 60), L("今もらう", "NOW"), 80, q(EV["now"] - .3), "#1FBF5B"); tag(im, (b[0], b[1] - 60 + 150 * ease_(t, EV["lat"], .3)), L("10年後", "LATER"), 80, q(EV["now"] - .1), "#6B6478")
        if t > EV["lat"]: shout(im, (540, 210), L("時期で変わる!!", "TIMING MATTERS!!"), L(150, 150), q(EV["lat"]) * w, 5)
MUSIC = ([(60, 64, 67, 72), (65, 69, 72, 77), (62, 65, 69, 74), (67, 71, 74, 79)], [0, None, 1, 2, 3, None, 2, 1], 0)     # 応援歌風
def s_metal(t, g=.5): add(sfx, t, tone(210, 1.1, .3, ((1, 1), (2.41, .6), (3.77, .5), (5.9, .3))), g); s_thud(t, .8)
def sound():
    c, e = EV["cut"], EV; s_metal(.02, .35); s_boom(.02, .6); [s_tick(e["rat"] + .09 * k, .7) for k in range(int(min(c[1] - e["rat"] - .2, 2.2) / .09))]; [s_metal(e["rat"] + .5 + .7 * k, .12) for k in range(3) if e["rat"] + .5 + .7 * k < c[1] - .2]
    s_whoosh(c[1] - .05, .35, .35); s_boom(e["deal"], 1); s_tada(e["deal"] + .05, .16); [s_whoosh(e["deal"] + .2 + .2 * k, .15, .25) for k in range(4)]
    s_whoosh(c[2] - .05, .3, .3); s_boom(e["pct"], .7); n = 3; [s_boing(e["pct"] + (e["shut"] - e["pct"] - .25) * k / n, 300 - 30 * k, .25) for k in range(n)]; s_metal(e["shut"], .6); s_boom(e["shut"], .9); [s_tick(e["shut"] + .15 + .07 * k, .6) for k in range(7)]; s_pop(e["shut"] + .45, 700, .25)
    s_whoosh(c[3] - .05, .3, .25); [s_pop(c[3] + .1 + .13 * k, 700 + 60 * (k % 3), .1) for k in range(int((e["zero"] - c[3]) / .13))]; s_sad(e["zero"], .26)
    s_riser(max(c[4], e["gro"] - .4), .4, .3); s_boom(e["gro"], .6); s_glint(e["gro"], .15); s_whoosh(e["fut"] - .15, .35, .35); s_thud(e["fut"], .6); [s_tick(e["fut"] + .25 * k, .5) for k in range(int((e["dis"] - e["fut"]) / .25))]; s_boing(e["dis"] - .05, 330, .35); s_sad(e["dis"] + .1, .16)
    s_whoosh(c[5] - .05, .3, .3); s_ok(e["team"], .2); s_boom(e["newp"], .7); [s_thud(e["newp"] + .4 + .1 * k, .55) for k in range(4)]; s_tada(e["newp"] + .45, .14); s_whoosh(c[6] - .05, .3, .3); s_pop(e["now"] - .3, 520, .3); s_pop(e["now"] - .1, 420, .3); s_boom(e["lat"], .9); s_tada(e["lat"] + .1, .12); s_whoosh(e["drop"] - .05, .5, .3)
def gate(tt): e, c = EV, EV["cut"]; return gates(tt, (0, .2, 0), (e["deal"] - .15, e["deal"], 0), (e["shut"] - .1, e["shut"] + .35, 0), (e["zero"], c[4] - .1, .1), (e["dis"] - .1, e["dis"] + .1, 0), (e["lat"] - .15, e["lat"], 0))
