"""車より売れるソーセージ：描き文字・吹き出し・字幕・音（overlay.py から読み込まれる）"""
exec(open(f"{V}/../common/comic_talk.py").read(), globals())
CAP = caps([(0, 0, 1, ["この自動車会社"]), (0, 1, 1.45, ["車より"]), (0, 1.45, 2, ["[ソーセージ]のほうが", "売れています"]), (1, 0, 1, ["ドイツの"]), (1, 1, 2, ["[フォルクスワーゲン]の", "実話です"]), (2, 0, 1, ["2024年"]), (2, 1, 2, ["車は"]), (2, 2, 3, ["およそ[520万台]"]), (3, 0, 1, ["対するソーセージは"]), (3, 1, 2, ["およそ[850万本]"]),
    (4, 0, 1, ["しかも"]), (4, 1, 2, ["車と同じように"]), (4, 2, 3, ["[部品番号]まで", "ついています"]), (5, 0, 1, ["始まりは"]), (5, 1, 2, ["[1973年]"]), (5, 2, 3, ["社員が食べる"]), (5, 3, 4, ["工場の[食堂]でした"]), (6, 0, 1, ["[社内の人気者]が"]), (6, 1, 2, ["[外でも]売れた"]), (6, 2, 3, ["ヒットの種は"]), (6, 3, 4, ["[足元]にあるんです。"])],
   [(0, 0, 1, ["This car company sells", "more [sausages]"]), (0, 1, 2, ["than cars"]), (1, 0, 1, ["It's a [true story]", "about Volkswagen"]), (1, 1, 2, ["in Germany"]), (2, 0, 1, ["In 2024"]), (2, 1, 2, ["the brand sold about", "[5.2 million] cars"]), (3, 0, 1, ["And the [sausages?]"]), (3, 1, 2, ["About [8.5 million]"]),
    (4, 0, 1, ["They even have an", "[official part number]"]), (4, 1, 2, ["just like a car part"]), (5, 0, 1, ["It all started", "in [1973]"]), (5, 1, 2, ["in the factory", "[lunch room]"]), (6, 0, 1, ["The [staff favorite]", "became a hit outside"]), (6, 1, 2, ["Your [next big idea]"]), (6, 2, 3, ["may already be", "[in the building.]"])])
def title(im, t): k = 1 + .025 * math.sin(t * 7); text(im, (540, 165), L("車より売れるのは", "MORE SAUSAGES"), L(112, 118), k); text(im, (540, 330), L("[ソーセージ!?]", "[THAN CARS?!]"), L(146, 142), k)
def draw(im, t):
    t = fidx(t) / T["fps"]; c = EV["cut"]; q = lambda a, d=.2: pop(t, a, d); w = 1 + .06 * math.sin(t * 22); vs = L("※フォルクスワーゲンブランドの車と比較（2024年）", "*vs. Volkswagen-brand vehicles, 2024")
    if t < c[1] or t >= EV["drop"]:
        title(im, t)
        if EV["ov"] < t < c[1]: shout(im, (300, 560), L("ビュン!!", "ZOOM!!"), L(150, 170), q(EV["ov"]) * w, 9)
        note(im, vs)
    elif t < c[2]: tag(im, (540, 140), L("ドイツの工場", "GERMANY"), 90, q(c[1] + .05), "#1A1420", YE); shout(im, (540, 330), L("実話です!", "TRUE STORY!"), L(150, 160), q(c[1] + .5) * w, 5)
    elif t < c[4]:
        a, b, qa, qb = (at(n, t) for n in ("a", "b", "qa", "qb")); g = ease_(t, EV["n1"], .7); h = ease_(t, EV["n2"], .5)
        if t < EV["n1"]: text(im, (540, 200), L("[2024年]の対決", "[2024] SHOWDOWN"), L(120, 108), q(c[2] + .05))
        if t > EV["n1"]: tag(im, (a[0], a[1] - 30), L(f"{int(520 * g)}万台", f"{5.2 * g:.1f}M"), 78, 1, "#3A6FD8")
        if t > EV["n2"]: tag(im, (b[0], b[1] - 30), L(f"{int(850 * h)}万本", f"{8.5 * h:.1f}M"), 92, w, "#E0263C")
        if t > EV["n2"] + .55: shout(im, (300, 175), L("勝った!!", "WINNER!!"), L(130, 150), q(EV["n2"] + .55) * w, 8)
        tag(im, qa, L("車", "CARS"), 54, 1, "#1A1420"); tag(im, qb, L("ソーセージ", "SAUSAGES"), 50, 1, "#1A1420"); note(im, vs)
    elif t < c[5]:
        if t > EV["tag"]: shout(im, (540, 200), L("部品番号つき!!", "OFFICIAL PART!!"), L(140, 155), q(EV["tag"]) * w, 5); b = at("tg", t); tag(im, (b[0], b[1] + 60), "No. 199 398 500 A", 74, q(EV["tag"] + .1), "#FFFFFF", BLK)
        else: shout(im, (540, 250), L("部品だなに…!?", "WAIT, WHAT?!"), L(140, 170), q(c[4] + .35), -5, "#FFE03A", "#2B3266")
    elif t < c[6]:
        if t > EV["y73"] or not JA: tag(im, (540, 130), L("1973年", "1973"), 120, q(EV["y73"]), "#8A5A34")
        if t < EV["eat"]: bubble(im, (540, 390), L("今日も焼きたて!", "Fresh today!"), 72, q(c[5] + .15), (at("ck", t)[0], at("ck", t)[1] + 5))
        else: shout(im, (540, 1060), L("うまい!!", "YUM!!"), 150, q(EV["eat"] + .15) * w, 6, "#FF7A00")
    elif t < EV["seed"] - .1:
        if t > EV["hit"]: shout(im, (540, 220), L("大ヒット!!", "SMASH HIT!!"), L(210, 200), q(EV["hit"]) * w, 6)
    elif t < EV["pop"]:
        b = at("boss", t); bubble(im, (430, 420), L("ヒットの種はどこだ…?", "Where's my big idea?"), 62, q(EV["seed"]), (b[0], b[1])); s = at("sp", t); shout(im, (s[0], s[1] - 60), L("ピョコ", "PSST!"), 100, q(EV["seed"] + .25) * w, 8, "#1FBF5B")
    else: shout(im, (540, 230), L("足元にあった!!", "RIGHT HERE!!"), L(146, 190), q(EV["pop"]) * w, 5)
MUSIC = ([(60, 64, 67, 72), (65, 69, 72, 77), (67, 71, 74, 79), (60, 64, 67, 72)], [0, 2, 1, 2, 0, 3, 1, 2], 0)     # 行進曲風
def sound():
    c, e = EV["cut"], EV; s_boom(0, .9); s_jet(.05, max(.6, e["ov"]), .35); s_boom(e["ov"], .9); s_boing(e["ov"] + .1, 420, .25); s_whoosh(e["ov"] - .2, .4, .4)
    s_ring(c[1] + .05, .25, .04); s_thud(c[1] + .1, .5); s_boom(c[1] + .5, .5); s_tada(c[1] + .55, .1); s_pop(c[2] + .05, 420, .3); s_riser(e["n1"], .65, .3); s_thud(e["n1"] + .7, .7); s_whoosh(c[3], .3, .25); s_riser(e["n2"], .5, .4); s_boom(e["n2"] + .5, 1); s_tada(e["n2"] + .6, .17)
    s_whoosh(c[4], .35, .35); s_thud(c[4] + .32, .7); s_boing(c[4] + .36, 280, .2); s_thud(e["tag"], 1); s_boom(e["tag"], .7); s_ok(e["tag"] + .15)
    s_pop(c[5] + .15, 480, .25); add(sfx, c[5] + .1, noise(1.6, .9, 2), .05); s_ok(e["y73"], .12); s_whoosh(e["eat"] - .08, .4, .3); [s_pop(e["eat"] + .15 + k * .14, 380 + 60 * k, .2) for k in range(4)]
    s_whoosh(e["hit"] - .3, .5, .35); s_boom(e["hit"], .9); s_tada(e["hit"] + .1, .16); s_boing(e["seed"] + .25, 520, .22); s_glint(e["seed"] + .3, .05); s_riser(e["pop"] - .35, .33, .3); s_boom(e["pop"], 1); s_tada(e["pop"] + .1, .17); s_whoosh(e["drop"] - .05, .5, .3)
def gate(tt): e, c = EV, EV["cut"]; return gates(tt, (0, .4, 0), (e["ov"] - .15, e["ov"] + .1, 0), (e["n2"] - .3, e["n2"] + .5, .05), (c[4], e["tag"], .2), (e["seed"] - .1, e["pop"], .15), (e["pop"] - .1, e["pop"], 0))
