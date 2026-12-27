# 130万円のぶどう：字幕・ラベル・効果音（common/overlay.py から読み込まれる）。作業フォルダが W/ja か W/en かで言語を決める
EN = W.rstrip("/").endswith("en"); C = 1660
CAP = [(1, 0, .42, C, ["It's [Ruby Roman]"]), (1, .42, 1.2, C, ["a luxury grape", "[from Japan]"]),
    (2, 0, .58, C, ["Every grape must be", "at least [20 grams]"]), (2, .58, 1.3, C, ["and pass a", "[sweetness test]"]),
    (3, 0, .5, 1700, ["But taste isn't", "the [only reason]"]), (3, .5, 1.35, 1700, ["for that price"]),
    (4, 0, .56, C, ["The [first auction]", "of the year"]), (4, .56, 1.35, C, ["makes [the news]"]),
    (5, 0, 1.6, 1770, ["And so does the", "[name of the buyer]"]), (6, 0, .42, 1775, ["Sometimes"]), (6, .42, 1.6, 1775, ["a [high price]", "is the best ad"])] if EN else [
    (1, 0, .5, C, ["石川県のブランド"]), (1, .5, 1.12, C, ["[ルビーロマン]です"]),
    (2, 0, .43, C, ["1粒[20グラム以上]"]), (2, .43, 1.08, C, ["[甘さ]も合格しないと", "出荷できません"]),
    (3, 0, .54, 1700, ["でも[130万円]の理由は"]), (3, .54, 1.08, 1700, ["[味だけ]では", "ありません"]),
    (4, 0, .5, C, ["その年[最初の競り]は"]), (4, .5, 1.1, C, ["[ニュース]に", "なるからです"]),
    (5, 0, .5, 1770, ["落札した", "[旅館の名前]も"]), (5, .5, 1.1, 1770, ["一緒に[広まります]"]),
    (6, 0, .32, 1775, ["[高い値段]は"]), (6, .32, 1.6, 1775, ["それだけで", "[広告]になるのです"])]
MUSIC = ([(60, 64, 67, 72), (65, 69, 72, 76), (57, 60, 64, 69), (55, 59, 62, 67)], [0, 1, 2, 3, None, 2, 3, 1], 2)
def draw(im, t):
    if t < EV["cuts"][1]:
        k = 1 + .025 * math.sin(t * 6)
        text(im, (540, 165), "1 bunch of grapes" if EN else "ぶどう1房が", 96 if EN else 112, k)
        text(im, (540, 318), "[$12,000!?]" if EN else "[130万円!?]", 156, k * (1 + .35 * math.exp(-t * 7) * (t > .04)))
        text(im, (540, 1800), "*First auction of the season, July 2020, about $12,000" if EN else "※2020年7月の初競りでの落札価格", 38 if EN else 42)
    if EV["cuts"][2] + .15 < t < EV["cuts"][3]:
        for a, s, c in (("g1", "Weight" if EN else "重さ", "#3A86FF"), ("g2", "Sweetness" if EN else "甘さ", "#FF5C93")):
            x, y = anchor(a, t); tag(im, (x, y - 60), s, 54, pop(t, EV["cuts"][2] + .15), c)
    if t > EV["ryo"] and t < EV["cuts"][7]: x, y = anchor("ryo", t); tag(im, (x, y - 30), "Buyer" if EN else "落札", 50, pop(t, EV["ryo"] + .1), RE)
    for f in EV["flash"]:
        if 0 <= t - f < .16: im.paste(Image.blend(im, Image.new("RGB", im.size, "white"), .6 * (1 - (t - f) / .16)))
def sound():
    s_thud(.02, .5); s_tada(.15, .12)
    for k in range(9): add(sfx, .6 + k * .33, tone(1900 + 170 * (k * 5 % 4), .3, .06, BELL), .07)
    for c in EV["cuts"][1:]: s_whoosh(c - .12, .5, .4)
    s_pop(EV["cuts"][1] + .3, 520); s_pop(EV["cuts"][1] + .55, 640)
    for g, k in zip(EV["gate"], EV["kind"]):
        if g < EV["cuts"][3] - .2: s_ng(g, .2) if k == 1 else s_ok(g, .11)
        if k == 2: s_ng(g + EV["dg"], .2)
        elif k == 0 and g + EV["dg"] < EV["cuts"][3] - .2: s_pop(g + EV["dg"], 700, .2)
    for k in range(5): s_pop(EV["bid"] + .35 + k * .5, 420 + 60 * k, .3)
    s_thud(EV["cuts"][4], .5)
    for f in EV["flash"]: add(sfx, f, noise(.12, .02), .3); s_tick(f + .07, .25)
    for k in range(4): add(sfx, EV["tv"] + .1 + k * .12, tone((784, 988, 784, 1175)[k], .35, .09, BELL), .2)
    s_ok(EV["ryo"], .16)
    for k in range(4): s_pop(EV["ryo"] + .6 + k * .2, 440 + 80 * k, .3)
    s_tada(EV["cuts"][7] + .75, .14)
