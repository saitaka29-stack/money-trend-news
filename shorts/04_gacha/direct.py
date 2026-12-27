# 目印チャーム（ガチャ）：漫画のコマ割り・字幕・効果音
from manga import *
C = 1640; RED = "#E8202A"
CAP = [(0, 0, .38, C, ["大人気の", "[目印チャーム]"]), (0, .38, .68, C, ["また[売り切れ]！"]), (0, .68, 1.06, C, ["なぜ、もっと", "[作らない]の？"]),
    (1, 0, .4, 1465, ["実は、", "[ガチャ]の多くは"], 118), (1, .4, 1.06, C, ["お店が[何か月も前]に", "注文します"]),
    (2, 0, .5, 1525, ["[メーカー]は"], 140), (2, .5, 1.06, C, ["[その注文の分だけ]", "を作る"]),
    (3, 0, .5, 1450, ["だから急に", "[人気]が出ても"], 118), (3, .5, 1.06, C, ["すぐには", "[増やせない]んです"]),
    (4, 0, .52, 1450, ["でも、", "[作りすぎて]", "余る心配は"], 118), (4, .52, 1.06, C, ["[ぐっと減ります]"]),
    (5, 0, .45, C, ["売り切れは", "[失敗ではなく]"]), (5, .45, 1.06, C, ["[余らせない]ための", "作戦でもある"]),
    (6, 0, .47, C, ["商売は、[いくつ売るか]", "の前に"]), (6, .47, 1.12, C, ["[いくつ作るか]で", "決まるんです"])]
MUSIC = ([(57, 60, 64, 69), (53, 57, 60, 65), (55, 59, 62, 67), (52, 56, 59, 64)], [0, 2, None, 1, 3, None, 2, 1], 0)
P = [S[i] - .12 for i in range(7)] + [99]
def calendar(im, t, a, x, y):
    if t < a: return
    k = back((t - a) / .2); n = min(3, int(max(0, t - a - .35) / .38)); d = ImageDraw.Draw(im); w, h = 190 * k, 210 * k; q = max(0, 1 - (max(0, t - a - .35) % .38) / .14) if n < 3 else 0
    d.rectangle((x - w - 12, y - h + 14, x + w - 12, y + h + 14), fill=INK); d.rectangle((x - w, y - h, x + w, y + h), fill="white", outline=INK, width=9); d.rectangle((x - w, y - h, x + w, y - h + 84 * k), fill=RED, outline=INK, width=9)
    if k > .9:
        d.text((x, y - h + 42), "カレンダー", font=dela(44), fill="white", anchor="mm"); d.text((x, y + 50), f"{12 - n}月", font=dela(150), fill=INK, anchor="mm")
        if q: d.polygon([(x - w, y - h + 84), (x + w, y - h + 84), (x + w - 60 * q, y - h - 200 * q), (x - w + 100 * q, y - h - 230 * q)], fill="#EDE8DD", outline=INK, width=6)
def p0(im, t):
    panel(im, t, -9 if t < 1 else 0, (24, 370, 1056, 1010), "run", (1.0, 1.3), (.5, .3), enter="0", lines=dict(inner=.9), tilt=(0, 24), dur=4)
    a = at(0, .38) - .1; panel(im, t, -9 if t < a else a, (24, 1034, 1056, 1896), "smug", (1.05, 1.0) if t < a else (1.0, 1.1), (.5, .72), enter="0", shake=26, tilt=(24, 0))
    band(im, t, [("ガチャの目印チャーム", 74, 0), ("なぜ売り切れる!?", 104, 1)], RED)
    sfx_text(im, t, a, at(0, 1.1), (830, 1130), "売り切れ", 120, RED, 10); bubble(im, t, at(0, .68), 99, (250, 650), ["もっと", "作って‼"], 58, (170, 60), True)
def p1(im, t):
    panel(im, t, P[1], (24, 24, 1056, 1010), "order", (1.2, 1.3), (.62, .42), enter="R", tilt=(0, 20)); wait_box(im, t, P[1], 1034, "#8E1218", INK); panel(im, t, at(1, .4), (24, 1034, 1056, 1896), "eyes", (1.0, 1.12), enter="L", tilt=(20, 0), lines=dict(inner=1.0))
    bubble(im, t, at(1, .06), at(1, .42), (880, 330), ["何個", "売れる…"], 58, (-190, 120)); calendar(im, t, at(1, .42), 850, 290)
    sfx_text(im, t, at(1, .5), P[2], (300, 1120), "ドキドキ", 110, INK, 8)
def p2(im, t):
    panel(im, t, P[2], (24, 24, 1056, 1130), "factory", (1.0, 1.14), (.5, .6), enter="U", tilt=(0, -20)); b = at(2, .5); wait_box(im, t, P[2], 1154, "#8E1218", INK)
    panel(im, t, b, (24, 1154, 1056, 1896), "dark", (1.0, 1.08), (.4, .4), enter="R", tilt=(-20, 0))
    for a, y, s, n in ((at(2, .15), 130, "注文した数", 12), (at(2, .32), 300, "作った数", 12)):
        if t >= a:
            k = back((t - a) / .2); d = ImageDraw.Draw(im); w = 330 * k; d.rounded_rectangle((400 - w, y - 68, 400 + w, y + 68), 20, fill="white", outline=INK, width=9)
            if k > .9: d.text((90, y), s, font=dela(54), fill=INK, anchor="lm"); d.text((715, y), f"{min(n, int((t - a) * 30))}こ", font=dela(76), fill=RED, anchor="rm")
    sfx_text(im, t, b + .25, P[3], (330, 1270), "カチッ", 110, RED, 12)
    bubble(im, t, b + .4, P[3], (905, 1370), ["おしまい"], 56, (-130, 20))
def p3(im, t):
    panel(im, t, P[3], (24, 24, 1056, 980), "queue", (1.0, 1.2), (.5, .5), enter="D", tilt=(0, 24), shake=20); wait_box(im, t, P[3], 1004, "#8E1218", INK); panel(im, t, at(3, .5), (24, 1004, 1056, 1896), "shock", (1.0, 1.15), (.5, .3), enter="U", tilt=(24, 0), shake=24)
    sfx_text(im, t, at(3, .1), P[4], (250, 160), "ワアア", 130, RED, 14); sfx_text(im, t, at(3, .52), P[4], (860, 1130), "ガーン", 130, "#5B5B70", -10)
    bubble(im, t, at(3, .62), P[4], (190, 1330), ["次は", "数か月後⁉"], 52, (170, 0), True)
def p4(im, t):
    b = at(4, .52); wait_box(im, t, P[4], 1004, "#8E1218", INK); panel(im, t, P[4], (24, 24, 1056, 980), "pile", (1.0, 1.15), (.5, .5), enter="L", tilt=(0, 24)); panel(im, t, b, (24, 1004, 1056, 1896), "relief", (1.08, 1.15), (.5, .35), enter="R", tilt=(24, 0))
    sfx_text(im, t, at(4, .12), P[5], (300, 150), "作りすぎ!!", 110, "#5B5B70", 6); sfx_text(im, t, b + .2, P[5], (270, 1130), "スッキリ", 110, RED, 8)
    if t > b + .2: spark(im, t, [(880, 1150, 60), (960, 1300, 40), (200, 1330, 50)])
def p5(im, t):
    panel(im, t, P[5], (24, 24, 1056, 1470), "wink", (1.0, 1.1), (.5, .5), enter="U", shake=20, lines=dict(inner=1.05)); panel(im, t, P[5], (24, 1494, 1056, 1896), strip(), enter="U")
    sfx_text(im, t, at(5, .05), at(5, .42), (300, 170), "失敗?", 130, "#5B5B70", 8); sfx_text(im, t, at(5, .45), P[6], (540, 190), "作戦!!", 190, RED, 6)
    note(im, "※見方の一つです。商品や会社によって異なります")
def p6(im, t):
    panel(im, t, P[6], (24, 24, 1056, 1470), "duo", (1.0, 1.08), (.5, .5), enter="U", lines=dict(inner=1.05)); panel(im, t, P[6], (24, 1494, 1056, 1896), strip(), enter="U")
    sfx_text(im, t, at(6, .12), 99, (330, 1190), "いくつ売る?", 90, "#5B5B70", 3, 0); sfx_text(im, t, at(6, .5), 99, (560, 1360), "いくつ作る!", 135, RED, 4)
def base(t): im = Image.new("RGB", (X, Y), PAPER); play(im, t, list(zip(P, (p0, p1, p2, p3, p4, p5, p6)))); return im
def draw(im, t): pass
def sound():
    for a in P[1:7]: s_whoosh(a - .05, .5, .35); s_thud(a + .15, .3)
    a = at(0, .38) - .1; s_thud(a, .7); s_ng(a + .1); s_pop(at(0, .68), 500)
    s_pop(at(1, .06)); [s_tick(at(1, .42) + .35 + k * .38, .3) for k in range(3)]; s_whoosh(at(1, .4), .3)
    s_pop(at(2, .15), 480); s_pop(at(2, .32), 600); s_whoosh(at(2, .5), .4); s_tick(at(2, .5) + .25, .6); s_thud(at(2, .5) + .26, .4)
    s_tada(at(3, .1), .1); s_thud(at(3, .5), .9); s_ng(at(3, .55)); s_thud(at(4, .12), .5); s_whoosh(at(4, .52), .4); s_ok(at(4, .52) + .25)
    s_ng(at(5, .05), .2); s_thud(at(5, .45), .8); s_tada(at(5, .47)); s_pop(at(6, .12), 420); s_thud(at(6, .5), .7); s_tada(at(6, .52))
