# 金を掘らずに大金持ち：字幕・ラベル・音（common/overlay.py から読み込まれる）
sys.path.insert(0, V + "/../common")
from cine import vtext, label, note, star, grade, bgm_wa, boom, splash, shine
CAP = []; bgm = lambda: bgm_wa(END, ((50, 57, 62), (53, 60, 65), (46, 53, 62), (48, 55, 64)))
q = lambda i, k: S[i] + D[i] * k
def draw(im, t):
    grade(im); X = 1010; Y = 150
    vtext(im, t, 0, S[1] - .1, ["この男、", "[金を掘って]", "いません"], X, Y, 124, first=True)
    vtext(im, t, S[1], q(1, .24), ["百八十年", "ほど前"], X, Y); vtext(im, t, q(1, .24), q(1, .62), ["[金]が見つかり", "人が押し寄せた"], X, Y); vtext(im, t, q(1, .62), S[2] - .1, ["カリフォルニア"], X, Y)
    note(im, t, S[1] + .1, S[2] - .1, "1848年からのゴールドラッシュ　※景色はイメージです")
    vtext(im, t, S[2], q(2, .48), ["買い集めたのは", "金ではなく"], X, Y); vtext(im, t, q(2, .48), S[3] - .1, ["金を採るための", "[皿]"], X, Y, 112)
    note(im, t, S[2] + .1, S[3] - .1, "商人 サミュエル・ブラナン")
    vtext(im, t, S[3], EV["upt"] - .1, ["仕入れは", "二十セント"], X, Y); vtext(im, t, EV["upt"] - .1, S[4] - .1, ["売値は", "[十五ドル]"], X, Y, 116)
    label(im, t, S[3] + .1, EV["upt"] - .05, "20セント", (540, 1300), 130); label(im, t, EV["upt"] - .05, S[4] - .1, "[15ドル]", (540, 1290), 190); label(im, t, EV["upt"] + .35, S[4] - .1, "75倍", (540, 1430), 80); note(im, t, S[3] + .1, S[4] - .1, "※金額は諸説あります", 1520)
    if EV["upt"] + .3 < t < S[4] - .1: h = anchor("hero", t); star(im, (h[0] + 90, h[1] - 40), .9 + .4 * math.sin(t * 6))
    vtext(im, t, S[4], EV["buy"] - .35, ["掘る人は", "当たるか不明"], X, Y)
    for i, k in enumerate(("b0", "b1", "b2")): label(im, t, S[4] + .4 + i * .25, EV["buy"] - .35, "？", anchor(k, t), 120)
    vtext(im, t, EV["buy"] - .3, S[5] - .1, ["でも[皿]は", "全員が買う"], X, Y, 116)
    vtext(im, t, S[5] - .05, S[6] - .1, ["[周辺]", "[ビジネス]"], X, 120, 150)
    if S[5] < t < S[6] - .1: p = anchor("pile", t); star(im, p, 1.1 * math.sin(math.pi * min(1, (t - S[5]) / 1.8)))
    vtext(im, t, S[6], EV["tool"] - .05, ["みんなが[宝]を", "追うときは"], X, Y); vtext(im, t, EV["tool"] - .05, END - .1, ["宝ではなく", "[道具]を見る"], X, Y, 120)
def clink(t, n, g=.09, d=.09): [add(sfx, t + k * d, tone(1500 + 230 * (k * 3 % 5), .35, .07, BELL), g) for k in range(n)]
def sound():
    add(sfx, .02, boom(), .8); clink(.05, 24, .07); s_whoosh(S[1] - .3, .6, .6); add(sfx, S[1], splash(3), .4); add(sfx, q(1, .24), shine(), .4)
    s_whoosh(S[2] - .3, .5, .5)
    for k in range(18): add(sfx, EV["stack"] + .05 + k * .09, tone(620 + 24 * k, .3, .05, ((1, 1), (2.4, .6), (4.1, .3))), .16)
    s_whoosh(S[3] - .3, .5, .5); add(sfx, S[3], tone(700, .8, .2, ((1, 1), (2.4, .6), (4.1, .3))), .22); add(sfx, EV["upt"], boom(), 1.0); add(sfx, EV["upt"] + .1, shine(), .5); clink(EV["upt"] + .3, 9, .1, .07)
    s_whoosh(S[4] - .3, .4, .5); [s_pop(S[4] + .4 + k * .25, 420 + 60 * k, .3) for k in range(3)]; s_whoosh(EV["buy"] - .3, .6, .7); clink(EV["buy"] + .6, 14, .1)
    s_whoosh(S[5] - .3, .5, .4); add(sfx, S[5] - .05, boom(), 1.1); add(sfx, S[5], shine(), .5); clink(S[5] + .3, 10, .06); s_whoosh(S[6] - .3, .5, .6); add(sfx, EV["tool"], boom(), .8); clink(EV["tool"] + .2, 16, .06)
