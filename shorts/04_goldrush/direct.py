# ゴールドラッシュ：コマ割り・字幕・描き文字・効果音（common/overlay.py から読み込まれる）
import os; exec(open(os.path.join(V, "../common/comic.py")).read())
C = 1600; CAP = []
LINES = [(0, 0, .47, C, ["みんなが[金を掘りに]行く中"]), (0, .47, 1.06, C, ["[掘らずに稼いだ人]が", "います"]),
    (1, 0, 1.06, C, ["舞台は、およそ[180年前]の", "アメリカ"]),
    (2, 0, .42, C, ["[金]が見つかり"]), (2, .42, 1.06, C, ["人がどっと[押し寄せた]"]),
    (3, 0, .5, C, ["そこで商人[ブラナン]が", "売ったのは"]), (3, .5, 1.05, C, ["金を探すための[お皿]"]),
    (4, 0, .42, C, ["[20セント]で仕入れて"]), (4, .42, .72, C, ["[15ドル]で売った"]), (4, .72, 1.06, C, ["…と言われています"]),
    (5, 0, .46, C, ["金が出るかは[運しだい]"]), (5, .46, 1.06, C, ["でも道具は", "[全員に必要]だった"]),
    (6, 0, .3, C, ["流行を追うより"]), (6, .3, .655, C, ["追う人が[困る物]を探す"]), (6, .655, 1.2, C, ["それが[商売のヒント]です"])]
MUSIC = ([(60, 64, 67, 72), (65, 69, 72, 77), (67, 71, 74, 79), (60, 64, 67, 72)], [0, 2, 1, 2, 0, 2, 3, 2], 2)
RUSHW = [(230, 420, 14), (800, 330, -10), (860, 640, 8)]
def draw(im, t):
    cut = EV["cut"]; q = lambda a: math.ceil(a * T["fps"] - .5) / T["fps"]
    if t < EV["zoom"] or t >= q(cut[7]):
        speed(im, t, 880, 1400, 12)
        title = 1 if t < EV["zoom"] else pop(t, cut[7] + .35, .25)
        if title: sfx_text(im, (540, 225), "金を掘らずに", 118, title, 3, WH); sfx_text(im, (540, 410), "稼いだ男!?", 172, title * (1 + .025 * math.sin(t * 7)), 3)
    elif t < q(cut[0]): rays(im, t, (540, 940), 640, 60); bubble(im, (800, 420), ["掘りません"], 74, pop(t, EV["zoom"] + .3), (-1, 1))
    if q(cut[0]) <= t < q(cut[1]):
        k = pop(t, cut[0] + .5, .2)
        if k: sfx_text(im, (540, 250), "1848年", 170, k, 4, WH); sfx_text(im, (540, 420), "カリフォルニア", 96, k, 4)
    if q(cut[1]) <= t < q(cut[2]): rays(im, t, (540, 1040), 640, 60, YE); sfx_text(im, (560, 400), "キラーン!", 190, pop(t, cut[1] + .25), 8)
    if q(cut[2]) <= t < q(cut[3]):
        rays(im, t, (540, 1050), 760, 50, WH)
        for i, (x, y, r) in enumerate(RUSHW): sfx_text(im, (x, y + 14 * math.sin(t * 22 + i)), "ドドド", 130, pop(t, cut[2] + .1 + i * .18), r, RED)
    if q(cut[3]) <= t < q(cut[4]):
        if t > EV["don"]: rays(im, t, (540, 1020), 560, 70); sfx_text(im, (560, 330), "ドン!", 330, pop(t, EV["don"]), 8)
        else: bubble(im, (800, 520), ["いらっしゃい"], 66, pop(t, cut[3] + .5), (-1, 1))
    if q(cut[4]) <= t < q(cut[5]):
        b = EV["bang"]
        if t < b: burst(im, (790, 420), 250, 175, WH, t, k=pop(t, cut[4] + .4)); sfx_text(im, (790, 420), "20セント", 92, pop(t, cut[4] + .4), 6, "#3A86FF")
        else: rays(im, t, (540, 1000), 640, 90, INKC, 34); burst(im, (540, 330), 480, 270, YE, t, 20, pop(t, b, .2)); sfx_text(im, (540, 335), "15ドル!!", 200, pop(t, b, .2), 6, RED)
    if q(cut[5]) <= t < q(cut[6]):
        u = S[5] + D[5] * .3
        if u < t < EV["tool"]:
            sfx_text(im, (540, 560), "出た!", 150, pop(t, u), 6); bubble(im, (200, 660), ["ない…"], 60, pop(t, u + .25), (.2, 1)); bubble(im, (880, 660), ["ない…"], 60, pop(t, u + .4), (-.2, 1))
        if t > EV["tool"] + .2:
            for i in range(3): x, y = anchor(f"m{i}", t); sfx_text(im, (x, y - 70), "必要!", 92, pop(t, EV["tool"] + .5 + i * .22), 6 - i * 6)
    if q(cut[6]) <= t < q(cut[7]):
        k = pop(t, S[6] + D[6] * .3); sfx_text(im, (540, 270), "ください!", 150, k, 6); 
        x, y = anchor("pan", t)
    wipe(im, t, cut); captions(im, t, LINES); page(im)
def sound():
    for t in np.arange(0, EV["zoom"], .21): s_tick(t, .2)
    for i, c in enumerate(EV["cut"]): s_whoosh(c - .08, .4, .35)
    s_pop(EV["zoom"] + .3, 500, .35); s_pop(EV["cut"][0] + .5, 420, .35); s_tada(EV["cut"][1] + .25)
    for t in np.arange(EV["cut"][2], EV["cut"][3], .12): add(sfx, t, tone(70 + 10 * (int(t * 8) % 2), .2, .05, ((1, 1), (2, .4))), .4)
    s_pop(EV["cut"][3] + .5, 500); s_thud(EV["don"], 1); s_pop(EV["cut"][4] + .4, 480, .35); s_thud(EV["bang"], .9); s_ok(EV["bang"] + .1, .2)
    s_ok(S[5] + D[5] * .3); s_ng(S[5] + D[5] * .3 + .35, .18)
    for i in range(3): s_pop(EV["tool"] + .5 + i * .22, 420 + 90 * i, .32)
    s_pop(S[6] + D[6] * .3, 520, .35); s_pop(EV["home"] + .35, 420, .35)
