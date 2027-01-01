"""チャックのYKK：漫画の描き文字・字幕・音（overlay.py から読み込まれる）"""
exec(open(f"{V}/../common/comic_talk.py").read(), globals())
CAP = caps([(0, 0, 1, ["今すぐ、"]), (0, 1, 2, ["ズボンの[チャック]を", "見てください"]), (1, 0, 1, ["[YKK]と", "書いてあったら"]), (1, 1, 2, ["それは[日本の会社]の", "名前です"]), (2, 0, 1, ["昔の社名、"]), (2, 1, 2, ["[吉田工業株式会社]の"]), (2, 2, 3, ["[頭文字]なんです"]),
    (3, 0, 1, ["戦後、[アメリカの機械]に", "驚いた社長は、"]), (3, 1, 2, ["資本金の[2.5倍]をかけて", "輸入しました"]), (4, 0, 1, ["しかも、"]), (4, 1, 2, ["ただ使うだけでなく、"]), (4, 2, 3, ["[研究]して、"]), (4, 3, 4, ["[それを超える機械]まで", "作ります"]),
    (5, 0, 1, ["[材料から機械まで]、"]), (5, 1, 2, ["[自分たち]で作るから、"]), (5, 2, 3, ["[品質]を守れるのです"]), (6, 0, 1, ["小さな部品でも、"]), (6, 1, 2, ["[作り方]まで握れば、"]), (6, 2, 3, ["[世界]で戦えます"])], [])
def title(im, t): k = 1 + .025 * math.sin(t * 7); text(im, (540, 165), "今すぐズボン見て!", 112, k); text(im, (540, 325), "[この3文字、何?]", 128, k)
def draw(im, t):
    t = fidx(t) / T["fps"]; c, e = EV["cut"], EV; q = lambda a, d=.2: pop(t, a, d); w = 1 + .06 * math.sin(t * 22)
    if t < c[1] or t >= e["loop"]:
        title(im, t)
        if e["zip"] < t < c[1]: shout(im, (540, 560), "ジャッ!!", 170, q(e["zip"]) * w, 12)
    elif t < c[2]:
        if t < e["jp"]: shout(im, (540, 235), "この3文字…", 130, q(c[1] + .4) * w, 4, "#3E7BD6")
        else: shout(im, (540, 235), "日本の会社!!", 155, q(e["jp"]) * w, 5)
    elif t < c[3]:
        if t < e["head"]: tag(im, (540, 175), "昔の社名は…", 88, q(c[2] + .05), "#8338EC")
        else: shout(im, (540, 185), "頭文字だった!!", 138, q(e["head"]) * w, 4)
        for i, s in enumerate(("YOSHIDA", "KOGYO", "KABUSHIKI GAISHA")):
            if t > e[f"f{i}"] + .25: p = at(f"r{i}", t); tag(im, (300, p[1] - 128), s, 42, q(e[f"f{i}"] + .25), ("#FF5A5F", "#3A86FF", "#16A394")[i])
    elif t < c[4]:
        if t < e["buy"] - .1:
            if t > c[3] + .6: shout(im, (540, 215), "ズドーン!!", 170, q(c[3] + .6) * w, 5); p = at("b", t); bubble(im, (250, p[1] - 150), "すごい…", 62, q(c[3] + 1.1), (p[0], p[1] - 10))
        else:
            p = at("a", t); tag(im, (p[0], p[1] - 70), "資本金", 60, q(e["buy"] + .2), "#1FBF5B")
            if t > e["buy"] + 1.0: shout(im, (540, 230), "2.5倍の大勝負!!", 128, q(e["buy"] + 1.0) * w, 4); p = at("c", t); tag(im, (p[0], p[1] - 70), "機械の代金", 54, q(e["buy"] + 1.0), "#FF7A1A")
            note(im, "※YKKの公式資料より。図はイメージです")
    elif t < c[5]:
        if t < e["study"]: tag(im, (540, 215), "ただ使うだけ?", 92, q(e["use"]), "#3E7BD6")
        elif t < e["new"]: shout(im, (540, 225), "じーっ…", 170, q(e["study"]), 5, "#8338EC")
        else: shout(im, (540, 215), "超えたーっ!!", 165, q(e["new"] + .1) * w, 5)
    elif t < c[6]:
        if t < e["qual"]: tag(im, (540, 205), "ぜんぶ自分たちで!", 88, q(e["self"]), "#FF7A1A")
        else: shout(im, (540, 215), "品質を守る!!", 155, q(e["qual"]) * w, 4, "#1FBF5B")
        for i, (n, s) in enumerate((("a", "材料"), ("b", "機械"), ("c", "チャック"))):
            if t > e["mat"] + .3 * i: p = at(n, t); tag(im, (p[0], p[1] - 45), s, 56, q(e["mat"] + .3 * i), "#D8324A")
    else:
        if t < e["grip"]: tag(im, (540, 215), "こんなに小さくても…", 82, q(c[6] + .05), "#3E7BD6")
        elif t < e["world"]: shout(im, (540, 230), "作り方を握る!", 138, q(e["grip"]) * w, 4, "#FF9A00")
        else: shout(im, (540, 230), "世界で戦える!!", 140, q(e["world"]) * w, 5)

# ---------- 音 ----------
MUSIC = ([(60, 64, 67, 72), (65, 69, 72, 77), (67, 71, 74, 79), (60, 64, 67, 72)], [0, 2, None, 1, 3, None, 2, 1], 0)
def s_zip(t, d=.25, g=.5):
    n = int(d * R); q = np.arange(n) / R; f = np.geomspace(60, 210, n); add(sfx, t, (np.sin(2 * np.pi * np.cumsum(f) / R) > .3) * np.diff(rng.standard_normal(n + 1)) * .5 * np.sin(np.pi * np.arange(n) / n) ** .4, g)
def sound():
    c, e = EV["cut"], EV; s_boom(0, .14); s_pop(.12, 480, .18); s_zip(e["zip"], .26, .55); s_boom(e["zip"] + .2, .7); s_boing(e["zip"] + .3, 300, .2); s_zip(e["zip"] + .95, .3, .3)
    [s_thud(c[1] + .23 + k * .16, .4) for k in range(3)]; s_boom(e["jp"], .7); s_tada(e["jp"] + .1, .13)
    [(s_whoosh(e[f"f{k}"], .35, .3), s_pop(e[f"f{k}"] + .28, 440 + 120 * k, .25)) for k in range(3)]; s_ok(e["head"], .18)
    s_whoosh(c[3] + .2, .5, .5); s_boom(c[3] + .62, .95); s_boing(c[3] + .9, 240, .2); [s_coin(e["buy"] + .1 + k * .075, .1) for k in range(11)]; s_boom(e["buy"] + 1.0, .85)
    s_ng(e["use"] + .6, .16); [s_tick(e["study"] + k * .1, .3) for k in range(5)]; s_riser(e["new"] - .4, .4, .25); s_boom(e["new"] + .2, .95); s_tada(e["new"] + .3, .12)
    [s_pop(e["mat"] + .3 * k, 420 + 110 * k, .28) for k in range(3)]; s_whoosh(e["self"], .4, .3); s_glint(e["qual"], .14); s_ok(e["qual"] + .1)
    s_pop(c[6] + .1, 700, .2); s_boing(e["grip"], 320, .25); s_riser(e["world"] - .45, .42, .25); s_boom(e["world"] + .05, .9); s_tada(e["world"] + .15, .13); s_zip(e["close"], .5, .5)
def gate(tt): e = EV; return gates(tt, (e["zip"] - .12, e["zip"] + .45, 0), (e["jp"] - .15, e["jp"], 0), (e["buy"] + .8, e["buy"] + 1.0, 0), (e["study"], e["new"] + .1, .25), (e["world"] - .4, e["world"], 0))
