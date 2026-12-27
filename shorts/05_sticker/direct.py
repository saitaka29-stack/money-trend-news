# ボンボンドロップシール：漫画のコマ割り・字幕・効果音
from manga import *
C = 1640; PK = "#F0348C"; LP = "#FFD3E6"
CAP = [(0, 0, .5, C, ["[子ども向け]に", "作ったシールに"]), (0, .5, 1.06, C, ["なぜか[大人]が", "夢中です"]),
    (1, 0, .42, C, ["[ぷっくりキラキラ]の"]), (1, .42, 1.06, C, ["ボンボンドロップ", "シール"]),
    (2, 0, .5, 1535, ["最初に考えていた", "[お客さん]は"], 112), (2, .5, 1.06, C, ["[小さな子どもたち]", "でした"]),
    (3, 0, .38, 1340, ["ところが", "[飛びついた]のは"], 118), (3, .38, 1.06, C, ["[平成にシール交換]", "をした世代"]),
    (4, 0, .42, 1525, ["あの頃の", "[ワクワク]を"], 130), (4, .42, 1.06, C, ["今度は[自分のお金]で", "買えるんです"]),
    (5, 0, .52, 1410, ["[新しい]のに", "[なつかしい]"], 130), (5, .52, 1.06, C, ["だから、つい", "[手が伸びる]"]),
    (6, 0, .43, C, ["人は、[物]だけじゃなく"]), (6, .43, 1.12, C, ["[思い出]にも", "お金を払うんです"])]
MUSIC = ([(60, 64, 67, 71), (57, 60, 64, 67), (53, 57, 60, 64), (55, 59, 62, 65)], [0, 1, 2, None, 3, 2, None, 1], 3)
P = [S[i] - .12 for i in range(7)] + [99]
def p0(im, t):
    panel(im, t, -9 if t < 1 else 0, (24, 370, 1056, 900), "stare", (1.0, 1.12), (.45, .3), enter="0", tilt=(0, 24)); a = at(0, .48);
    panel(im, t, -9 if t < a else a, (24, 924, 1056, 1896), "dive", (1.05, 1.0) if t < a else (1.0, 1.15), (.5, .3), enter="0", shake=26, tilt=(24, 0), lines=dict(inner=1.0, col="white"))
    band(im, t, [("子ども向けシールに", 78, 0), ("なぜ大人が夢中!?", 104, 1)], PK)
    bubble(im, t, at(0, .1), 99, (880, 610), ["えっ…⁉"], 58, (-180, 30)); sfx_text(im, t, a + .1, 99, (260, 1060), "うおお!!", 125, PK, 12)
def p1(im, t):
    panel(im, t, P[1], (24, 24, 1056, 1470), "seal", (1.02, 1.25), (.5, .5), enter="U"); panel(im, t, P[1], (24, 1494, 1056, 1896), strip(), enter="U")
    spark(im, t, [(200, 300, 90), (840, 260, 70), (560, 700, 80), (880, 980, 95), (180, 1050, 70), (520, 1300, 60)])
    sfx_text(im, t, at(1, .02), P[2], (320, 180), "ぷっくり", 140, PK, 10); sfx_text(im, t, at(1, .22), P[2], (720, 1330), "キラキラ", 140, "#FFC21A", -6); note(im, "※絵はイメージです。実際の商品ではありません")
def p2(im, t):
    panel(im, t, P[2], (24, 24, 1056, 1150), "kids", (1.0, 1.06), (.5, .2), enter="R", tilt=(0, 20)); b = at(2, .5); wait_box(im, t, P[2], 1174, "#A3195C", "#6E0F3D")
    def girls(w, h, u):
        g = tone(w, h, "#FFB8D6", LP).copy()
        for i in range(3): put(g, cut("girl", 860), (180 + i * 336, 900 - 60 * abs(math.sin(u * 7 + i * .9))), 5 * math.sin(u * 7 + i))
        return g
    panel(im, t, b, (24, 1174, 1056, 1896), girls, enter="U", tilt=(20, 0))
    sfx_text(im, t, at(2, .1), P[3], (540, 1080), "最初のお客さん", 92, PK, 4, 0); bubble(im, t, b - .5, P[3], (180, 640), ["かわいい"], 54, (150, 130))
def p3(im, t):
    panel(im, t, P[3], (24, 24, 1056, 760), "touch", (1.0, 1.15), (.5, .5), (.3, .45), enter="L", tilt=(0, 20)); b = at(3, .38); wait_box(im, t, P[3], 784, "#A3195C", "#6E0F3D")
    panel(im, t, b, (24, 784, 1056, 1896), "class", (1.0, 1.12), (.5, .55), enter="0", tilt=(20, 0), dur=3)
    sfx_text(im, t, at(3, .08), P[4], (790, 640), "ドキッ", 130, PK, -8); sfx_text(im, t, b + .1, P[4], (250, 890), "平成", 150, PK, 6, 0); bubble(im, t, b + .6, P[4], (540, 1090), ["交換", "しよ‼"], 58, (170, 110))
def p4(im, t):
    panel(im, t, P[4], (24, 24, 1056, 1130), "buy", (1.0, 1.12), (.5, .35), enter="U", tilt=(0, -20), shake=16); wait_box(im, t, P[4], 1154, "#A3195C", "#6E0F3D"); panel(im, t, at(4, .42), (24, 1154, 1056, 1896), "bag", (1.0, 1.1), (.5, .3), enter="R", tilt=(-20, 0))
    sfx_text(im, t, at(4, .42), P[5], (330, 960), "大人買い!!", 135, PK, 7); spark(im, t, [(960, 90, 60), (90, 420, 50), (960, 620, 60)])
    bubble(im, t, at(4, .62), P[5], (190, 1390), ["しあわせ"], 54, (150, 0))
def p5(im, t):
    panel(im, t, P[5], (24, 24, 1056, 900), lambda w, h, u: (lambda g: (put(g, cut("ol", 1500), (w / 2, 1500 + 14 * math.sin(u * 6)), 2 * math.sin(u * 3)), g)[1])(tone(w, h, "#FFB8D6", LP).copy()), enter="D", tilt=(0, 24), lines=dict(inner=1.0, col="white"))
    b = at(5, .52); wait_box(im, t, P[5], 924, "#A3195C", "#6E0F3D"); panel(im, t, b, (24, 924, 1056, 1896), "hand", (1.0, 1.25), (.5, .5), enter="U", tilt=(24, 0), shake=20)
    sfx_text(im, t, at(5, .03), P[6], (250, 330), "新しい!", 100, PK, 10); sfx_text(im, t, at(5, .3), P[6], (810, 600), "なつかしい!", 92, "#FFC21A", -8); sfx_text(im, t, b + .15, P[6], (270, 1060), "スッ…", 130, INK, 8)
def p6(im, t):
    panel(im, t, P[6], (24, 24, 1056, 1470), "both", (1.0, 1.08), (.5, .5), enter="0"); panel(im, t, P[6], (24, 1494, 1056, 1896), strip(), enter="U")
    d = ImageDraw.Draw(im)
    for i in range(7):
        u = ((t - P[6]) * .35 + i / 7) % 1; x = (80, 1000, 130, 950, 540, 70, 1010)[i] + 20 * math.sin(t * 2 + i); y = 1400 - 1300 * u; r = 34
        if 80 < y and (i != 4 or y < 300 or y > 1150): d.polygon([(x + r * 1.05 * math.sin(q) ** 3, y - r * (.82 * math.cos(q) - .32 * math.cos(2 * q) - .13 * math.cos(3 * q) - .06 * math.cos(4 * q))) for q in (k / 24 * math.tau for k in range(24))], fill=PK, outline=INK, width=4)
    sfx_text(im, t, at(6, .45), 99, (540, 170), "思い出", 180, PK, 4, 2)
def base(t): im = Image.new("RGB", (X, Y), PAPER); play(im, t, list(zip(P, (p0, p1, p2, p3, p4, p5, p6)))); return im
def draw(im, t): pass
def sound():
    for a in P[1:7]: s_whoosh(a - .05, .45, .35); s_pop(a + .15, 380, .25)
    s_pop(at(0, .1), 520); s_whoosh(at(0, .42), .6, .4); s_thud(at(0, .48), .6); s_tada(at(0, .52), .1)
    s_pop(at(1, .02), 420); s_ok(at(1, .22)); s_ok(at(1, .5), .1); s_pop(at(2, .1), 460); [s_pop(at(2, .5) + k * .22, 420 + 60 * k, .25) for k in range(3)]
    s_thud(at(3, .08), .5); s_whoosh(at(3, .3), .5, .5); s_tada(at(3, .4)); s_pop(at(3, .38) + .6, 560); s_thud(at(4, .42), .6); s_ok(at(4, .45)); s_pop(at(4, .62), 500)
    s_pop(at(5, .03), 440); s_pop(at(5, .3), 600); s_whoosh(at(5, .5), .5, .5); s_ok(at(5, .75)); s_tada(at(6, .45))
