"""たこ焼き屋の売上＝客数×単価×回数。たこ焼き3兄弟が少しずつふくらむ。漫画風"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from manga import *

sky("FFB38A")
SH = "3B3560"; RD, WT = mat("E63946"), mat("FFF4E0")
ink(0); box((200, 200, .2), (0, 0, -.1), mat("8C86C9", flat=True), bevel=0)
for i in range(5): box((9, .1, .02), (0, -9 + i * 3.2, .02), mat("7D76BC", flat=True), bevel=0)
# 夕方の町なみと、ちょうちん
ink(.1)
for i, (x, w, h, c) in enumerate(((-9, 4.4, 9, "6C5BB0"), (-4.4, 4, 12, "7F6AC4"), (0, 4.6, 8.5, "6C5BB0"), (4.8, 4.2, 13, "5E4E9E"), (9.4, 4.4, 9.5, "7F6AC4"))):
    box((w, 3, h), (x, 17, h / 2), mat(c), bevel=.05); 
    kit.INKW = 0
    for a in (-1, 1):
        for b in range(int(h / 2.2)):
            if (i * 3 + b * 2 + a) % 5: box((.8, .1, 1), (x + a * w * .22, 15.45, 1.6 + b * 2.1), mat("FFE27A", flat=True), bevel=0)
    kit.INKW = .1
ink(.05); LAN = []
for i in range(7):
    x = -5.4 + i * 1.8; e = empty((x, 5, 6.1 + .25 * math.cos(i))); LAN.append(e)
    ball(.42, (0, 0, 0), RD if i % 2 else mat("FFC93C"), e, (1, 1, 1.15), 18); cyl(.2, .1, (0, 0, .48), mat("2B2D42"), e); cyl(.2, .1, (0, 0, -.48), mat("2B2D42"), e)
ink(.04)

# 屋台
SHOP = empty(); box((3.1, .8, .95), (0, -.9, .48), RD, SHOP); box((3.4, 1.0, .12), (0, -.9, 1.0), mat("D99355"), SHOP)
ink(0); box((2.5, .02, .55), (0, -1.31, .48), WT, SHOP, 0); text("たこやき", .5, (0, -1.34, .47), mat("E63946", flat=True), SHOP); ink(.04)
for x in (-1.62, 1.62): box((.16, .16, 4.0), (x, .5, 2.0), WOOD, SHOP)
for i in range(8):
    o = box((.44, 2.1, .1), (-1.54 + i * .44, -.35, 3.75), (RD, WT)[i % 2], SHOP, .02); o.rotation_euler = (.32, 0, 0)
    ball(.22, (-1.54 + i * .44, -1.33, 3.4), (RD, WT)[i % 2], SHOP, (1, .3, .9), 16)
BOSS = Man("3A86FF", "FFFFFF", pick=False, vest="E63946", band=True, shad=SH)
CO = [("FF9F1C", "3E7CB1"), ("8338EC", "FF6FA3"), ("2EC4B6", "FFC93C"), ("FF6FA3", "5E3F2A"), ("7BC950", "E63946"), ("F4F1DE", "2B2D42")]
G = [Man(*c, pick=False, shad=SH) for c in CO]

ink(.03); BR, SA, AO, MY = mat("E8A24F", shade="B5652A"), mat("7A3416"), mat("4CB944", flat=True), mat("FFF6D6", flat=True)
class Tako:
    def __init__(s, k=1.):
        s.r = empty(HIDE); s.b = empty((0, 0, 0), s.r); b = s.b
        ball(.6, (0, 0, .6), BR, b, seg=32)
        # ソース：上半分にかぶせる（ふちは波形）
        n = 40; R = .625; vs = [(0, 0, .6 + R)]; fs = []
        for j in range(1, 9):
            for i in range(n):
                a = 2 * math.pi * i / n; ph = j / 8 * (1.02 + .2 * math.sin(5 * a + .6)); vs.append((R * math.sin(ph) * math.cos(a), R * math.sin(ph) * math.sin(a), .6 + R * math.cos(ph)))
        idx = lambda j, i: 1 + (j - 1) * n + i % n
        fs += [(0, idx(1, i), idx(1, i + 1)) for i in range(n)] + [(idx(j, i), idx(j + 1, i), idx(j + 1, i + 1), idx(j, i + 1)) for j in range(1, 8) for i in range(n)]
        me = bpy.data.meshes.new("s"); me.from_pydata(vs, [], fs); me.update(); o = bpy.data.objects.new("s", me); sc.collection.objects.link(o); fin(o, SA, b)
        P = lambda ph, a, q=.645: (q * math.sin(ph) * math.cos(a), q * math.sin(ph) * math.sin(a), .6 + q * math.cos(ph))
        w = kit.INKW; kit.INKW = 0
        for q in (-.24, 0, .24):
            pts = []
            for i in range(13):
                x = -.42 + .07 * i; y = q + .06 * math.sin(i * 1.6); z = math.sqrt(max(.01, .65 ** 2 - x * x - y * y)); pts.append((x, y, .6 + z))
            line(pts, .026, MY, b)
        for i in range(14): ball(.035, P(.15 + .06 * i % .8, i * 2.4, .66), AO, b, seg=6)
        kit.INKW = w
        s.f = Face(b, 0, -.585, .56, 1.0); s.ft = [ball(.11, (q * .22, -.05, .03), SA, s.r, (1, 1.3, .7), 14) for q in (-1, 1)]
    def pose(s, t, p, k=1., ph=0, up=0, sq=0, sad=False):
        s.r.location = (p[0], p[1], p[2] + up); s.r.scale = (k,) * 3; s.b.scale = (1 + sq, 1 + sq, 1 - sq); s.b.rotation_euler = (0, .06 * math.sin(t * 6 + ph), 0); s.f.set(t, sad, ph)
TK = [Tako() for _ in range(3)]; BIG = Tako()
# 飲み物
ink(.03); CUP = empty(HIDE); cone(.3, .42, .95, (0, 0, .5), mat("5BC8F5"), CUP); cyl(.45, .08, (0, 0, 1.0), mat("FFFFFF"), CUP); cyl(.045, .6, (.1, 0, 1.3), mat("E63946"), CUP, rot=(0, .2, 0), v=10); CF = Face(CUP, 0, -.4, .6, .75)
# 舟皿
def tray():
    r = empty(HIDE); prism([(-.6, 0), (.6, 0), (.75, .3), (-.75, .3)], .6, (0, 0, 0), mat("F2CF8F"), r, .03)
    for i in range(3): ball(.22, (-.42 + .42 * i, 0, .36), BR, r, seg=16); ball(.2, (-.42 + .42 * i, 0, .43), SA, r, (1, 1, .8), 16)
    return r
TR = tray(); TR2 = tray()
# 売上の棒（コインの山）
ink(.05); GO = mat("FFC51F", shade="E07B00"); COIN = [cyl(.95, .3, HIDE, GO, bevel=.05) for _ in range(9)]; COIN0 = [cyl(.95, .3, HIDE, mat("C9D6E4", shade="7F92AE"), bevel=.05) for _ in range(6)]

FRONT = ((0, 0, 2.2), (0, -12.6, 3.1)); C1 = ((.3, -1.0, 2.0), (-3.4, -15, 4.6)); C2 = ((0, -1, 1.75), (0, -8.6, 2.5)); C3 = ((0, -1, 1.75), (1.2, -12, 3.0))
ROW = ((0, 0, 1.35), (0, -10.6, 1.9)); BAR = ((0, 0, 2.35), (0, -13.5, 2.9)); BIGC = ((0, 0, 1.75), (0, -12, 2.6))
THREE = S[0] + D[0] * .62; BACK = S[3] + D[3] * .42; GROW = S[4] + D[4] * .16; ASK = S[4] + D[4] * .56; NO = S[5] + D[5] * .42; ANS = S[5] + D[5] * .5; TEAM = S[6] + D[6] * .42; HOME = S[6] + D[6] * .8
CUT = [S[1] - .15, S[2] - .15, S[3] - .15, S[4] - .15, S[5] - .15, S[6] - .15, HOME]
json.dump(dict(cut=CUT, three=THREE, back=BACK, grow=GROW, ask=ASK, no=NO, ans=ANS, team=TEAM, home=HOME), open(f"{W}/events.json", "w"))
def tri(t, a, base, z, k=.74):
    for i, o in enumerate(TK): o.pose(t, (base[0] + (i - 1) * 1.02, base[1], z), k * max(.01, back(t, a + i * .16, .25)), i, hop(t, a + .1 + i * .16, .35, .35))

def update(t):
    n = sum(t >= round(c * FPS) / FPS - 1e-6 for c in CUT)
    for o in [*[m.r for m in G], *[k.r for k in TK], BIG.r, CUP, TR, TR2, *COIN, *COIN0]: o.location = HIDE
    for i, l in enumerate(LAN): l.rotation_euler = (0, .1 * math.sin(t * 2.5 + i), 0)
    shop = n in (0, 1, 2, 3, 7); SHOP.location = (0, 0, 0) if shop else HIDE
    BOSS.pose(t, (0, .35, .5) if shop else HIDE)
    for q in (0, 1): BOSS.h[q].location = ((2 * q - 1) * .6, -.12, .8)
    if n in (0, 7):
        look(*FRONT)
        if n == 0 and t < THREE: BOSS.pose(t, (0, .35, .5), sad=True); BOSS.h[0].location = (-.42, -.45, 1.25); BOSS.h[1].location = (.42, -.45, 1.25)
        elif n == 0: BOSS.b.location.z += hop(t, THREE, .4, .3)
        if n == 0: tri(t, THREE, (0, -1.0), 1.08)
        else: tri(t, HOME - 1, (0, -1.0), 1.08); [o.r.__setattr__("scale", (.74,) * 3) for o in TK]
        if n == 7 and t > END - .25:          # 冒頭の画へつなぐ
            for o in TK: o.r.location = HIDE
            BOSS.pose(t, (0, .35, .5), sad=True)
    elif n == 1:                               # 客数：行列がのびる
        look(*C1)
        for i, m in enumerate(G):
            a = CUT[0] + .1 + i * .22; e = ease(t, a, .5); m.pose(t, (1.4 + i * .72 + 5 * (1 - e), -2.0 - i * .8, 0), math.pi * .5 + (.45 if e == 1 else 0) + .3, 1 - e, i, jump=abs(math.sin(t * 7 + i)) * .14 * e)
        TK[0].pose(t, (-.6, -1, 1.08), 1.05, 0, abs(math.sin(t * 6)) * .15); BOSS.h[1].location = (.72, -.2, 1.4 + .1 * math.sin(t * 9))
    elif n == 2:                               # 単価：飲み物も一緒に
        look(*C2); a = S[2] + D[2] * .3; TR.location = (-.62, -1.0, 1.08); TR.scale = (1.15,) * 3
        CUP.location = (.8 + 2.6 * (1 - back(t, a, .35)), -1.05, 1.08 + hop(t, a + .4, .35, .3) + hop(t, a + .9, .35, .3)); CUP.scale = (1.15,) * 3; CF.set(t, ph=1)
        BOSS.h[1].location = (.62, -.4, 1.0); BOSS.b.location.z += hop(t, a + .1, .4, .2)
    elif n == 3:                               # 回数：帰って、また来る
        look(*C3); m = G[0]
        if t < BACK: e = cl((t - CUT[2]) / (BACK - CUT[2])); m.pose(t, (.6 + 3.6 * e, -2.5, 0), math.pi / 2 - .45, 1, 0); TR.location = (.6 + 3.6 * e + .55, -2.95, .75); TR.scale = (.6,) * 3
        else: e = ease(t, BACK, .4); m.pose(t, (3.6 - 2.6 * e, -2.5, 0), -math.pi / 2 + .75 * e + .3, 1 - e, 0, jump=hop(t, BACK + .45, .35, .4) + hop(t, BACK + .9, .35, .4)); m.h[0].location = (-.7, -.2, 1.5)
        TK[2].pose(t, (-.6, -1, 1.08), 1.05, 2, abs(math.sin(t * 6)) * .15); BOSS.h[1].location = (.72, -.2, 1.4 + .1 * math.sin(t * 9))
    elif n == 4:                               # 3つを1割ずつ
        look(*ROW)
        for i, o in enumerate(TK): g = back(t, GROW + i * .3, .25); o.pose(t, ((i - 1) * 1.55, 0, 0), .95 * (1 + .1 * g), i, hop(t, GROW + i * .3, .35, .35) + hop(t, ASK + .1 * i, .4, .25))
    elif n == 5:                               # 売上の山：灰＝前、金＝あと
        look(*BAR)
        for i, c in enumerate(COIN0): c.location = (-1.25, 0, .16 + i * .31)
        for i, c in enumerate(COIN[:8]):
            a = CUT[4] + .1 + i * .05 if i < 6 else ANS + (i - 6) * .12; e = cl((t - a) / .18)
            if e > 0: c.location = (1.25, 0, .16 + i * .31 + 4 * (1 - e) ** 2)
        for i, o in enumerate(TK): o.pose(t, ((i - 1) * 1.25, -2.2, 0), .75, i, abs(math.sin(t * 8 + i)) * .3 * (t > ANS))
    elif n == 6:                               # 大きな一発 と 小さな3つ
        look(*BIGC)
        a = CUT[5] + .15; e = cl((t - a) / .3); r = max(0, t - TEAM); BIG.pose(t, (r * r * 14, 1.2, 5.5 * (1 - e * e)), 2.5, 0, 0, .15 * hop(t, a + .3, .3, 1), t > TEAM - .15); BIG.b.rotation_euler = (0, r * 4, 0)
        for f in BIG.ft: f.hide_render = t > TEAM
        if t > TEAM: 
            for i, o in enumerate(TK): g = back(t, TEAM + .15 + i * .15, .25); o.pose(t, ((i - 1) * 1.6, -.6, 0), 1.2 * max(.01, g), i, abs(math.sin((t - TEAM) * 7 + i * .8)) * .55)

run(update, dict(boss=(0, .35, 2.8), t0=(-1.55, 0, 1.5), t1=(0, 0, 1.5), t2=(1.55, 0, 1.5), old=(-1.25, 0, 2.1), new=(1.25, 0, 2.7), guest=(1, -2.5, 2.4)))
