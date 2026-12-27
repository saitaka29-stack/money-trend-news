# たこ焼き屋の売上：コマ割り・字幕・描き文字・効果音
import os; exec(open(os.path.join(V, "../common/comic.py")).read())
C = 1600; CAP = []
LINES = [(0, 0, .5, C, ["たこ焼き屋さんの", "[売上を増やす]方法は"]), (0, .5, 1.06, C, ["大きく[3つ]です"]),
    (1, 0, 1.08, C, ["1つ目は、お客さんの", "[数]を増やす"]), (2, 0, 1.08, C, ["2つ目は、[飲み物も一緒に]", "買ってもらう"]), (3, 0, 1.08, C, ["3つ目は、", "[また来てもらう]"]),
    (4, 0, .5, C, ["この3つを[1割ずつ]増やすと"]), (4, .5, 1.05, C, ["売上は[どうなる？]"]),
    (5, 0, .45, C, ["答えは、3割ではなく"]), (5, .45, 1.06, C, ["およそ[33%]増"]),
    (6, 0, .38, C, ["大きな一発より"]), (6, .38, 1.2, C, ["[小さな工夫のかけ算]が", "効くんです"])]
MUSIC = ([(60, 64, 67, 72), (57, 60, 64, 69), (65, 69, 72, 77), (67, 71, 74, 79)], [0, None, 1, 2, 3, None, 2, 1], 3)
def head(im, t, a, no, word):
    k = pop(t, a, .2)
    if k: burst(im, (190, 250), 150, 140, RED, t, 14, k); text(im, (190, 246), str(no), 150, k); sfx_text(im, (640, 250), word, 165, k, 4)
def plus(im, t, a, xy): burst(im, xy, 230, 150, YE, t, 16, pop(t, a)); sfx_text(im, xy, "+1割", 110, pop(t, a), 6, RED)
def draw(im, t):
    cut = EV["cut"]; q = lambda a: math.ceil(a * T["fps"] - .5) / T["fps"]; on = lambda i: q(cut[i - 1]) <= t < (q(cut[i]) if i < len(cut) else 99)
    if t < q(cut[0]) or on(7):
        k = 1 + .02 * math.sin(t * 7)
        sfx_text(im, (540, 215), "売上を増やす方法", 112, 1 if t < 5 else pop(t, cut[6] + .1), 3, WH); sfx_text(im, (540, 400), "3つだけ!?", 190, k if t < 5 else pop(t, cut[6] + .1), 3)
        if t < EV["three"]: bubble(im, (830, 760), ["値上げ", "しかない?"], 58, 1, (-1, .75))
    if on(1): head(im, t, cut[0] + .2, 1, "客 数")
    if on(2): head(im, t, cut[1] + .2, 2, "単 価"); sfx_text(im, (800, 640), "スッ", 120, pop(t, S[2] + D[2] * .3 + .2), 10, WH)
    if on(3):
        if t >= EV["back"]:
            e = EV["back"]; rays(im, t, (540, 1100), 640, 50, WH); src = frozen(max(q(cut[2]) + .1, e - .7)).crop((0, 620, X, 1300)); top = Image.new("RGB", (X, Y), WH); top.paste(src, (0, 60)); split(im, top, 640, min(1, (t - e) / .15))
            d = min(1, (t - e) / .15)
            if d == 1: tag(im, (190, 110), "きょう", 52, 1, "#3A86FF"); tag(im, (230, 790), "1週間後", 60, pop(t, e + .15), RED); bubble(im, (800, 830), ["また来たよ!"], 64, pop(t, e + .4), (-.3, 1))
        else: head(im, t, cut[2] + .1, 3, "回 数")
    if on(4):
        for i, w in enumerate(("客数", "単価", "回数")):
            x, y = anchor(f"t{i}", t); tag(im, (x, 1370), w, 56, 1, INKC); a = EV["grow"] + i * .3
            if t > a: sfx_text(im, (x, y - 130), "×1.1", 108, pop(t, a), 5)
        for x in (365, 715): text(im, (x, 1140), "×", 90)
        if t > EV["ask"]: sfx_text(im, (540, 380), "売上は?", 210, pop(t, EV["ask"]), 5, WH)
    if on(5):
        x, y = anchor("old", t); tag(im, (x, y - 60), "いま", 54, 1, "#5B6478")
        if t < EV["ans"]:
            sfx_text(im, (540, 380), "+30%?", 200, pop(t, cut[4] + .25), 4, WH)
            if t > EV["no"]: d = ImageDraw.Draw(im); d.line((230, 280, 850, 490), fill=INKC, width=44); d.line((230, 280, 850, 490), fill=RED, width=28)
        else: rays(im, t, (540, 960), 700, 80, INKC); burst(im, (540, 350), 500, 285, YE, t, 20, pop(t, EV["ans"], .2)); sfx_text(im, (540, 350), "+33%!!", 215, pop(t, EV["ans"], .2), 6, RED); tag(im, (540, 690), "1.1×1.1×1.1＝1.331", 54, pop(t, EV["ans"] + .3), INKC)
        text(im, (540, 1790), "※計算上の例です", 40)
    if on(6):
        if t < EV["team"]: rays(im, t, (540, 1000), 620, 70); sfx_text(im, (540, 330), "ドーン!", 230, pop(t, cut[5] + .42), 7)
        else: sfx_text(im, (540, 330), "コツコツ×3", 170, pop(t, EV["team"] + .2), 5)
    wipe(im, t, cut); captions(im, t, LINES); page(im)
def sound():
    cut = EV["cut"]
    for c in cut: s_whoosh(c - .08, .4, .35)
    s_ng(.15, .2)
    for i in range(3): s_pop(EV["three"] + i * .16, 400 + 90 * i, .35); s_pop(EV["grow"] + i * .3, 420 + 110 * i, .38); s_pop(EV["team"] + .15 + i * .15, 450 + 90 * i, .32)
    for i in range(6): s_pop(cut[0] + .4 + i * .22, 360 + 40 * i, .22)
    s_ok(S[2] + D[2] * .3 + .3); s_thud(EV["back"] + .1, .6); s_ok(EV["back"] + .5); s_pop(EV["ask"], 600, .35)
    for i in range(6): s_tick(cut[4] + .25 + i * .05, .25)
    s_ng(EV["no"], .25); s_thud(EV["ans"], .8); s_tada(EV["ans"] + .1); s_thud(cut[5] + .45, 1); s_whoosh(EV["team"], .4, .6)
