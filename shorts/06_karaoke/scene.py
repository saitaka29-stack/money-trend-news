"""海に浮かぶカラオケの部屋。空いた1時間が、夕日のように沈んでいく"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from umi import *
from umi import _m
SH = shore(); WOOD = rough("7A5440", "5E3E30", 2, .3); FR = mat("2E2A33", .4, metal=.4); SOFA = rough("B8434A", "A2363F", 6, .12, .85); WALL = rough("E8D9C6", "DCC9B4", 1.5, .1, .8)
def note(k=1, parent=None, col="FFE2A0"):
    m = _m.setdefault("n" + col, glow(col, 1.5)); g = empty(parent=parent); ball(.13, (0, 0, 0), m, g, (1.2, .5, .85), 16); box((.035, .035, .55), (.13, 0, .28), m, g, 0); box((.2, .035, .09), (.22, 0, .5), m, g, .01).rotation_euler.y = .5; g.scale = (k,) * 3; return g
SG = sign("カラオケ", 2.4, .56, "#FFF1D8")
def screen():
    im = Image.new("RGB", (480, 300)); d = ImageDraw.Draw(im)
    for y in range(300): d.line((0, y, 480, y), fill=tuple(int(a + (b - a) * y / 300) for a, b in zip((92, 104, 170), (246, 170, 130))))
    d.ellipse((190, 90, 290, 190), fill="#FFE9B8"); d.rectangle((0, 170, 480, 300), fill="#5A5A8E"); d.text((240, 236), "あの日の放課後", font=mincho("", 44), fill="white", anchor="mm"); return im
SCRN = screen(); cnt = [0]
def room(parent, loc):
    cnt[0] += 1; n = cnt[0]; g = empty(loc, parent); box((3.5, 3.0, .24), (0, 0, .3), WOOD, g, .03); box((3.3, 2.8, .04), (0, 0, .44), rough("5E4A6A", "4E3C5A", 6, .15, .95), g, 0)
    for x in (-1.6, 1.6):
        for y in (-1.35, 1.35): box((.12, .12, 2.6), (x, y, 1.7), FR, g, .02); cyl(.1, 1.2, (x, y, -.3), rough("4A3028", "2C1E1A", 3, .4), g, 0, v=12)
    box((3.7, 3.2, .2), (0, 0, 3.05), FR, g, .04); LED = glow("FFC48A", .1); box((3.74, .04, .05), (0, -1.6, 2.97), LED, g, 0); box((3.2, 2.7, .03), (0, 0, 2.93), LED, g, 0)
    box((.08, 2.6, 2.45), (-1.6, 0, 1.7), WALL, g, 0); sm = picmat(SCRN, f"scr{n}", .03); box((.08, 1.7, 1.08), (-1.5, .1, 1.95), FR, g, .02); c = card(1.6, 1.0, sm, g, (-1.45, .1, 1.95)); c.rotation_euler.z = math.pi / 2
    box((2.1, .75, .32), (.45, -.35, .62), SOFA, g, .08); box((2.1, .2, .62), (.45, -.72, .85), SOFA, g, .07); box((1.0, .5, .06), (.4, .62, .86), WOOD, g, .02); cyl(.05, .4, (.4, .62, .65), FR, g, 0, v=10)
    box((2.6, .1, .66), (0, -1.45, 3.5), mat("3A2A44", .5), g, .04); sg = picmat(SG, f"ks{n}", .05, True); card(2.4, .56, sg, g, (0, -1.51, 3.5))
    return g, LED, sm, sg, lamp((.2, -.2, 2.6), 0, (1, .72, .5), .4, g)
def lit(r, k): setglow(r[1], .06 + 1.3 * k); setpic(r[2], .03 + .9 * k); setpic(r[3], .05 + 1.5 * k); r[4].data.energy = 75 * k
def mic(parent):
    g = empty(parent=parent); cyl(.045, .42, (0, 0, 0), FR, g, .01, v=20); ball(.085, (0, 0, .26), mat("B9B6BE", .35, metal=.8), g, (1, 1, 1.1)); return g
# 場面1・2：ひと部屋と値札
G0 = empty(); R0 = room(G0, (0, 10.5, 0)); R0[0].rotation_euler.z = -.14
BRD = empty((-1.25, 7.2, 0), G0); cyl(.06, 1.7, (0, .08, .3), WOOD, BRD, 0, v=12); box((1.15, 1.15, .14), (0, 0, -.02), WOOD, BRD, .02); FLIP = empty((0, 0, 1.45), BRD); box((1.0, .07, 1.0), (0, 0, 0), mat("F7EFDF", .6), FLIP, .02)
card(.9, .9, picmat(sign("昼", .9, .9, "#C4562E"), "hiru", .3, True), FLIP, (0, -.045, 0)); q_ = card(.9, .9, picmat(sign("夜", .9, .9, "#FFE2A3", "#2E3A78"), "yoru", 1.0, True), FLIP, (0, .045, 0)); q_.rotation_euler.z = math.pi
PIL_ = [cyl(.33, .1, (1.35, 7.2, 0), COIN if k % 2 else mat("D9A03E", .3, metal=.85), G0, .02, v=32) for k in range(17)]; box((1.0, 1.0, .14), (1.35, 7.2, .0), WOOD, G0, .02)
# 場面3・7：ならぶ部屋
G1 = empty(); ROW = [room(G1, (-1.9 + (i % 2) * 3.9, 9.5 + i * 4.6, 0)) for i in range(6)]
G7 = empty()
for i in range(4): friend(-1.9 + (i % 2) * 3.9 + .1, 9.15 + i * 4.6, .86, parent=G7, lean=.04); friend(-1.9 + (i % 2) * 3.9 + .75, 9.15 + i * 4.6, .86, "3A2A22", False, False, G7, -.05)
N7 = [note(1.5, G1, c) for c in ("FFE2A0", "FFB7A8", "FFF3DC", "F6A8C4") * 6]
# 場面4：家賃
G2 = empty(); R2 = room(G2, (0, 9, 0)); R2[0].rotation_euler.z = .12; CO2 = [coin(.26, G2) for _ in range(9)]
card(1.0, .5, picmat(sign("家賃", 1.0, .5, "#5A2A20", "#F7ECD2"), "rent", .35), G2, (1.05, 7.15, .75)); box((1.06, .06, .56), (1.05, 7.2, .75), WOOD, G2, .02)
# 場面5：沈む1時間
G3 = empty(); CK = empty((0, 17, 5), G3); FACE = glow("FFE3AE", 1.05); cyl(2.6, .2, (0, .1, 0), mat("C98F4E", .35, metal=.6), CK, .05, (math.pi / 2, 0, 0), 64); cyl(2.38, .22, (0, .06, 0), FACE, CK, 0, (math.pi / 2, 0, 0), 64)
INK = mat("6B3A2A", .6)
for k in range(12): a = k * math.pi / 6; box((.09 if k % 3 else .16, .05, .34 if k % 3 else .5), (2.0 * math.sin(a), -.08, 2.0 * math.cos(a)), INK, CK, 0).rotation_euler.y = a
HH = [empty((0, -.12, 0), CK), empty((0, -.15, 0), CK)]; box((.2, .05, 1.15), (0, 0, .5), INK, HH[0], .02); box((.12, .05, 1.8), (0, 0, .8), INK, HH[1], .02); ball(.16, (0, -.15, 0), INK, CK)
L3 = lamp((0, 13, 3), 150, (1, .75, .45), 1.5, G3)
# 場面6：歌うふたり
G4 = empty(); R4 = room(G4, (0, 7.2, 0)); FA = friend(.12, 6.85, .86, parent=G4, lean=.04); FB = friend(.82, 6.85, .86, "3A2A22", False, False, G4, -.05); MI = mic(G4); MI.location = (-.28, 6.95, 1.42); MI.rotation_euler = (0, .5, 0)
N4 = [note(1.0, G4, c) for c in ("FFE2A0", "FFB7A8", "FFF3DC", "F6A8C4") * 4]
FLP = S[1] + D[1] * .42; HI = S[5] + .15
json.dump(dict(cuts=[S[i] - .12 for i in range(1, 7)], flip=FLP, rent=S[3] + .25, sink=S[4], light=HI, row=S[6] + .2), open(f"{W}/events.json", "w")); json.dump({}, open(f"{W}/anchors.json", "w"))
SHT = Shots([(0, ("sh", "0"), ((.0, 10, 2.9), (.9, -.8, 1.7)), ((0, 10, 2.8), (.4, .2, 1.8)), 30),
    (S[1] - .12, ("sh", "0"), ((0, 9, 2.5), (-.9, .2, 1.8)), ((0, 9, 2.6), (.1, .9, 1.9)), 30),
    (S[2] - .12, ("sh", "1"), ((0, 18, 2.8), (-1.2, .2, 2.6)), ((0, 18, 2.8), (1.0, 1.4, 2.8)), 28),
    (S[3] - .12, ("sh", "2"), ((.2, 9, 1.9), (1.2, -.5, 1.5)), ((0, 9, 2.1), (.2, .3, 1.6)), 30),
    (S[4] - .12, ("sh", "3"), ((0, 17, 4.4), (.8, 0, 1.6)), ((0, 17, 4.0), (0, 1.2, 1.5)), 30),
    (S[5] - .12, ("sh", "4"), ((0, 9, 2.4), (.7, -.7, 2.0)), ((0, 9, 2.4), (-.1, .4, 2.0)), 28),
    (S[6] - .12, ("sh", "1", "7"), ((0, 18, 3.4), (.8, 1.2, 2.7)), ((0, 18, 3.6), (0, -.6, 3.0)), 28)],
    {"sh": SH, "0": G0, "1": G1, "7": G7, "2": G2, "3": G3, "4": G4})
def rise(ns, t, f):
    for k, g in enumerate(ns):
        r = random.Random(k); per = 3.2; u = ((t + r.random() * per) % per) / per; x, y, z = f(k); g.location = (x + .3 * math.sin(t * 1.6 + k), y, z + 3.2 * u) if t > 0 and t > u * per else HIDE
        g.rotation_euler = (0, .3 * math.sin(t * 2 + k), 0); s_ = math.sin(math.pi * u) ** .5 * 1.15; g.scale = (s_ + .01,) * 3
def update(t):
    i, u, dt = SHT.set(t); ng = ease(t, FLP - .3, 1.3) * 1. if i == 1 else (0, 0, 0, .3, .1, .3, .36)[i]; tick(t, ng)
    if i in (0, 1):
        lit(R0, .55 + .45 * ng); FLIP.rotation_euler.z = math.pi * ease(t, FLP, .6); FLIP.location.z = 1.45 + .02 * math.sin(t * 2)
        for k, c in enumerate(PIL_): e = 1 if k < 5 else cl((t - FLP - .3 - k * .055) / .2); c.location.z = .12 + k * .103 + (1 - e * e) * 1.4 if e > 0 else -60
    if i in (2, 6):
        for k, r in enumerate(ROW): lit(r, (1 if k == 3 else 0) if i == 2 else ease(t, S[6] + .2 + k * .28, .25)); 
        if i == 6: rise(N7, t - S[6] - .5, lambda k: (-1.9 + (k % 2) * 3.9 + ((k * 37) % 10 - 5) * .2, 8.0 + (k % 6) * 4.6, 2.6))
        else:
            for g in N7: g.location = HIDE
    if i == 3:
        lit(R2, 0)
        for k, c in enumerate(CO2):
            v = t - S[3] - .15 - k * .36
            if v < 0: c.location = HIDE; continue
            x = -.95 + ((k * 7) % 5) * .32; y = 7.5 - min(v, .35) * 1.4; z = .72 if v < .35 else .72 - 4.2 * (v - .35) ** 2; c.location = (x, y, z) if z > -.4 else HIDE; c.rotation_euler = (0, v * 3, .3 * math.sin(k) + v)
    if i == 4: CK.location.z = 4.3 - 5.6 * ease(t, S[4] + .15, D[4] + .1); HH[1].rotation_euler.y = 2 * math.pi * ease(t, S[4] - .1, D[4]); HH[0].rotation_euler.y = 1.6 + .52 * ease(t, S[4] - .1, D[4])
    if i == 5:
        lit(R4, ease(t, HI, .3)); w = ease(t, HI + .2, .4); FA.rotation_euler.y = .04 + .09 * w * math.sin(t * 4.5); FB.rotation_euler.y = -.05 + .09 * w * math.sin(t * 4.5 + .3); rise(N4, t - HI - .2, lambda k: (-1.3 + (k % 5) * .65, 6.4 + (k % 3) * .8, 1.7))
go(update)
