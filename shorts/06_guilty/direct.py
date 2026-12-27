# ギルティ炭酸：漫画のコマ割り・字幕・効果音
from manga import *
C = 1640; PU = "#7A2BD0"; YL = "#FFD62E"
CAP = [(0, 0, .3, C, ["健康ブームなのに"]), (0, .3, .62, C, ["[罪]を名乗る炭酸が"]), (0, .62, 1.06, C, ["[1億本]を突破！"]),
    (1, 0, .3, 1465, ["お店の", "[棚]には"], 140), (1, .3, 1.06, C, ["[無糖]や[ゼロ]の", "飲み物がずらり"]),
    (2, 0, .55, 1555, ["そこへ", "[ギルティ]と名乗る"], 106), (2, .55, 1.06, C, ["炭酸が[登場]"]),
    (3, 0, .3, 1340, ["[狙った]のは"], 140), (3, .3, 1.06, C, ["たまには自分を", "[甘やかしたい]気持ち"]),
    (4, 0, .5, C, ["しかも", "[何味なのか]は"]), (4, .5, 1.06, C, ["[はっきり言わない]"]),
    (5, 0, .4, 1440, ["[気になる]から", "飲む"], 130), (5, .4, 1.06, C, ["飲んだら、誰かに", "[話したくなる]"]),
    (6, 0, .5, C, ["みんなが", "[同じ方]を向いたら"]), (6, .5, 1.12, C, ["[反対側]が", "空いているんです"])]
MUSIC = ([(57, 60, 64, 67), (57, 60, 63, 69), (50, 53, 57, 62), (52, 56, 59, 62)], [0, None, 0, 2, None, 3, 1, None], -2)
P = [S[i] - .12 for i in range(7)] + [99]
def tag2(im, x, y, s, col, size=56):
    d = ImageDraw.Draw(im); F = dela(size); w = F.getlength(s) / 2 + 24; d.rectangle((x - w, y - size * .8, x + w, y + size * .8), fill=col, outline=INK, width=7); d.text((x, y), s, font=F, fill="white", anchor="mm")
def p0(im, t):
    panel(im, t, -9 if t < 1 else 0, (24, 370, 1056, 1896), "kick", (1.0, 1.18), (.5, .45), enter="0", lines=dict(inner=1.0), shake=24)
    band(im, t, [("健康ブームなのに", 82, 0), ("「罪な炭酸」が1億本!?", 88, 1)], PU)
    sfx_text(im, t, .0, at(0, .6), (270, 500), "バーン!!", 135, YL, 10, edge=INK); a = at(0, .62)
    if t >= a: sfx_text(im, t, a, 99, (540, 1370), f"{min(10000, int((t - a) / .7 * 10000)):,}万本!" if t < a + .7 else "1億本!!", 150, YL, 5, edge=INK)
    note(im, "※発売150日の出荷本数（メーカー発表）")
def p1(im, t):
    panel(im, t, P[1], (24, 24, 1056, 1010), "shelf", (1.0, 1.15), (.5, .3), enter="R", tilt=(0, 20)); wait_box(im, t, P[1], 1034, "#4B1787", "#2B0B52")
    def row(w, h, u):
        g = tone(w, h, "#DADADA", "#F4F4F4").copy()
        for i in range(-1, 6):
            x = (i * 250 + u * 130) % 1500 - 200; put(g, cut("goody", 640), (x, 800 - 22 * abs(math.sin(u * 9 + i))), 3 * math.sin(u * 9 + i))
        return g
    panel(im, t, at(1, .3), (24, 1034, 1056, 1896), row, enter="L", tilt=(20, 0))
    for a, x, y, s in ((.3, 250, 150, "無糖"), (.42, 820, 210, "ゼロ"), (.6, 250, 700, "無糖"), (.7, 840, 760, "ゼロ")):
        if t > at(1, a): tag2(im, x, y, s, "#4B8B6A", max(8, int(76 * back((t - at(1, a)) / .18))))
def p2(im, t):
    b = at(2, .55); wait_box(im, t, P[2], 1214, "#4B1787", "#2B0B52"); panel(im, t, P[2], (24, 24, 1056, 1190), "enter", (1.0, 1.15), (.5, .4), enter="U", shake=30, tilt=(0, 24), lines=dict(inner=1.0)); panel(im, t, b, (24, 1214, 1056, 1896), "gasp", (1.0, 1.12), (.5, .4), enter="L", tilt=(24, 0), shake=16)
    sfx_text(im, t, P[2] + .15, P[3], (250, 190), "ドン!!", 170, YL, 10, edge=INK); bubble(im, t, at(2, .22), P[3], (880, 830), ["ギルティ", "参上"], 58, (-170, -130), True, True); sfx_text(im, t, b + .15, P[3], (850, 1290), "ざわっ", 100, PU, -8)
def p3(im, t):
    b = at(3, .3); wait_box(im, t, P[3], 784, "#4B1787", "#2B0B52"); panel(im, t, P[3], (24, 24, 1056, 760), "tired", (1.0, 1.12), (.4, .6), enter="D", tilt=(0, 20)); panel(im, t, b, (24, 784, 1056, 1896), "whisper", (1.0, 1.14), (.5, .4), enter="0", tilt=(20, 0))
    sfx_text(im, t, at(3, .04), P[4], (240, 150), "ぐったり", 105, "#5B5B70", 8); bubble(im, t, b + .35, P[4], (205, 1010), ["今日くらい", "いいだろ?"], 52, (240, 60), False, True)
def p4(im, t):
    panel(im, t, P[4], (24, 24, 1056, 1470), "secret", (1.0, 1.15), (.5, .35), enter="U"); panel(im, t, P[4], (24, 1494, 1056, 1896), strip(), enter="U")
    for i, (x, y, z) in enumerate(((160, 260, 190), (900, 330, 230), (190, 860, 150), (900, 960, 170))): sfx_text(im, t, at(4, .1 + i * .1), P[5], (x, y + 18 * math.sin(t * 3 + i)), "?", z, YL, 12 * (-1) ** i, edge=INK)
    bubble(im, t, at(4, .52), P[5], (860, 1230), ["ヒミツ"], 70, (-190, -190))
def p5(im, t):
    b = at(5, .4); wait_box(im, t, P[5], 984, "#4B1787", "#2B0B52"); panel(im, t, P[5], (24, 24, 1056, 960), "drink", (1.0, 1.15), (.5, .4), enter="R", tilt=(0, 24), shake=22, lines=dict(inner=1.05)); panel(im, t, b, (24, 984, 1056, 1896), "tell", (1.0, 1.12), (.5, .35), enter="L", tilt=(24, 0))
    d = ImageDraw.Draw(im)
    if t > P[5] + .25:
        for i in range(14):
            u = ((t - P[5]) * .8 + i * .37) % 1; x = 90 + (i * 271) % 900; y = 900 - 850 * u; r = 10 + (i * 7) % 24; d.ellipse((x - r, y - r, x + r, y + r), fill="#C79BFF", outline=INK, width=5)
    sfx_text(im, t, at(5, .06), P[6], (790, 150), "シュワァッ", 115, PU, -8); bubble(im, t, b + .3, P[6], (190, 1120), ["これ", "知ってる⁉"], 52, (260, 60), True)
def p6(im, t):
    def stage(w, h, u):
        g = tone(w, h, "#E3D3F7", "#F7F1FF", 30, 7).copy(); k = ease((t - at(6, .45)) / .8)
        for i in range(9): put(g, cut("goody", 430), (420 + i * 175 - u * 260 - 160 * k, 560 - 16 * abs(math.sin(u * 9 + i))), 3 * math.sin(u * 9 + i))
        d = ImageDraw.Draw(g); d.line((0, 566, w, 566), fill=INK, width=9)
        if t > at(6, .3): put(g, cut("villain", 860), (-260 + 760 * k + 30 * max(0, u - 3), 1420 - 14 * abs(math.sin(u * 8)) * (1 if k < 1 else .3)), 2 * math.sin(u * 8))
        return g
    panel(im, t, P[6], (24, 24, 1056, 1470), stage, enter="U"); panel(im, t, P[6], (24, 1494, 1056, 1896), strip(), enter="U")
    sfx_text(im, t, at(6, .08), 99, (300, 100), "← みんな", 80, "#5B5B70", 0, 0); sfx_text(im, t, at(6, .52), 99, (790, 720), "ガラ空き →", 88, PU, 0, 2)
def base(t): im = Image.new("RGB", (X, Y), PAPER); play(im, t, list(zip(P, (p0, p1, p2, p3, p4, p5, p6)))); return im
def draw(im, t): pass
def sound():
    s_thud(.02, .9)
    for a in P[1:7]: s_whoosh(a - .05, .5, .35); s_thud(a + .15, .3)
    a = at(0, .62); [s_tick(a + k * .07, .2) for k in range(10)]; s_thud(a + .7, .8); s_tada(a + .72)
    [s_pop(at(1, f), 420 + 300 * f, .3) for f in (.3, .42, .6, .7)]; s_thud(P[2] + .15, .9); s_pop(at(2, .22), 300, .35); s_ng(at(2, .58), .2)
    s_ng(at(3, .04), .15); s_whoosh(at(3, .22), .5, .5); s_pop(at(3, .3) + .35, 300, .35); [s_pop(at(4, .1 + i * .1), 400 + i * 70) for i in range(4)]; s_ok(at(4, .52), .12)
    s_whoosh(at(5, .02), .7, 1.0); [s_pop(at(5, .1) + k * .09, 700 + (k * 137) % 400, .12) for k in range(9)]; s_pop(at(5, .4) + .3, 520); s_thud(at(6, .52), .6); s_tada(at(6, .55))
