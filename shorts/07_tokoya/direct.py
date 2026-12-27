# 髪を洗わない床屋さん：コマ割り・字幕・描き文字・効果音
import os; exec(open(os.path.join(V, "../common/comic.py")).read())
C = 1600; CAP = []
LINES = [(0, 0, .5, C, ["[髪を洗わない]床屋さん"]), (0, .5, 1.06, C, ["なのに", "[全国に広がりました]"]), (1, 0, .5, C, ["[シャンプー]なし"]), (1, .5, 1.08, C, ["[ひげそり]もなし"]),
    (2, 0, .55, C, ["やるのは", "[髪を切ることだけ]"]), (2, .55, 1.06, C, ["時間は、およそ[10分]"]), (3, 0, 1.1, C, ["え、それって", "[手抜き]じゃないの？"]),
    (4, 0, .22, C, ["[いいえ]"]), (4, .22, 1.07, C, ["[家でできること]は", "思いきってやめた"]), (5, 0, .68, C, ["1つの席で", "[たくさんの人]を切れる"]), (5, .68, 1.06, C, ["だから[値段も抑えられた]"]),
    (6, 0, .28, C, ["何を足すかより"]), (6, .28, .62, C, ["何を[やめる]か"]), (6, .62, 1.2, C, ["それが[強み]になるんです"])]
MUSIC = ([(60, 64, 67, 72), (65, 69, 72, 77), (62, 65, 69, 74), (67, 71, 74, 79)], [0, 1, 2, None, 3, 2, None, 1], 4)
def cross(im, xy, r, k):
    if k <= 0: return
    d = ImageDraw.Draw(im); x, y = xy; r *= k
    for c, w in ((INKC, 60), (WH, 46), (RED, 32)):
        for q in (-1, 1): d.line((x - r, y - r * q, x + r, y + r * q), fill=c, width=w)
def draw(im, t):
    cut = EV["cut"]; q = lambda a: math.ceil(a * T["fps"] - .5) / T["fps"]; on = lambda i: q(cut[i - 1]) <= t < (q(cut[i]) if i < len(cut) else 99)
    if t < q(cut[0]) or on(8):
        k = 1 if t < 5 else pop(t, cut[7] + .1); sfx_text(im, (540, 215), "髪を洗わない", 128, k, 3, WH); sfx_text(im, (540, 405), "床屋さん!?", 190, k * (1 + .02 * math.sin(t * 7)), 3)
        if .75 < t < 5: sfx_text(im, (800, 660), "ポイッ!", 140, pop(t, .8), 12, WH)
    if on(1): sfx_text(im, (540, 300), "全国へ!", 210, pop(t, cut[0] + .4), 5)
    if on(2):
        x, y = anchor("bas", t)
        if t < cut[1] + 1.5: cross(im, (330, 1000), 170, pop(t, cut[1] + .45))
        if EV["raz"] + .2 < t < EV["raz"] + 1: cross(im, (785, 1000), 170, pop(t, EV["raz"] + .3))
        sfx_text(im, (540, 350), "なし!" if t < EV["raz"] else "なし! なし!", 210 if t < EV["raz"] else 170, pop(t, cut[1] + .45 if t < EV["raz"] else EV["raz"] + .3), 5, WH)
    if on(3):
        if t < EV["ten"]: [sfx_text(im, (x, y + 10 * math.sin(t * 20 + x)), "チョキ", 128, pop(t, cut[2] + .2 + i * .25), r, WH) for i, (x, y, r) in enumerate(((250, 330, 12), (800, 270, -8)))]
        else: rays(im, t, (540, 1000), 660, 70); burst(im, (540, 340), 440, 250, YE, t, 18, pop(t, EV["ten"], .2)); sfx_text(im, (540, 340), "約10分!", 170, pop(t, EV["ten"], .2), 5, RED)
    if on(4): rays(im, t, (540, 1000), 600, 80); bubble(im, (540, 390), ["手抜きじゃ", "ないの!?"], 100, pop(t, cut[3] + .1), (.1, 1), True, t)
    if on(5):
        if t > EV["hou"]: sfx_text(im, (540, 330), "家でできる!", 160, pop(t, EV["hou"] + .5), 4)
        else: sfx_text(im, (540, 330), "いいえ!", 210, pop(t, cut[4] + .15), 5, WH)
    if on(6):
        if t < EV["pri"]: sfx_text(im, (540, 330), "次の方どうぞ!", 134, pop(t, cut[5] + .3), 5, WH)
        else: burst(im, (540, 350), 450, 260, YE, t, 18, pop(t, EV["pri"], .2)); sfx_text(im, (540, 350), "お手ごろに!", 136, pop(t, EV["pri"], .2), 5, RED)
    if on(7) and t > EV["stp"]: rays(im, t, (540, 1000), 640, 80, INKC); sfx_text(im, (540, 340), "切るだけ!", 185, pop(t, EV["stp"] + .15), 6)
    wipe(im, t, cut); captions(im, t, LINES); page(im)
def sound():
    cut = EV["cut"]
    for c in cut: s_whoosh(c - .08, .4, .35)
    s_whoosh(.72, .7, .5); s_pop(.8, 500, .3); s_pop(1.7, 600, .3)
    for i in range(12): s_pop(cut[0] + .1 + i * .09, 360 + 35 * i, .2)
    s_ng(cut[1] + .45, .25); s_ng(EV["raz"] + .3, .25)
    for a, b in ((cut[2] + .1, EV["ten"]), (cut[5] + .2, cut[6] - .2)):
        for u in np.arange(a, b, .285): add(sfx, u, noise(.09, .014), .3); add(sfx, u + .07, noise(.06, .01), .22)
    s_thud(EV["ten"], .7); s_ok(EV["ten"] + .1); s_thud(cut[3] + .1, .7); s_pop(cut[4] + .15, 460, .35); s_pop(EV["hou"] + .45, 420); s_ok(EV["hou"] + .8); s_thud(EV["pri"], .7); s_ok(EV["pri"] + .1); s_whoosh(EV["stp"], .5, .5); s_tada(EV["stp"] + .2)
