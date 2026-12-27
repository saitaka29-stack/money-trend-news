"""福袋なのに中身が丸見え。福袋キャラが自分で前を開けて見せる。江戸の呉服店の場面つき"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from manga import *

RED, DRED, GOLD, CREAM = mat("E8283C", .4, coat=.3), mat("A81428", .6), mat("FFC21A", .4, coat=.4), mat("FFF6DC", .5)
BLUE, GREEN, PINKM, BROWN, WOOD, DK = mat("4C9BFF", .5), mat("4CC27A", .5), mat("FF8FB0", .5), mat("8A5530", .6), mat("B97A45", .7), mat("1A1420", .5)
GRAY, NAVY, PURP = mat("B9C2D6", .5), mat("2C3F7A", .6), mat("9B6BFF", .5)

class Fuku:
    """福袋。前の布を下ろすと中身が見える"""
    def __init__(s, items=True):
        s.o = empty(); s.b = empty((0, 0, 0), s.o)
        box((3.0, .16, 3.2), (0, .8, 1.6), DRED, s.b, .04); box((3.0, 1.75, .18), (0, 0, .09), RED, s.b, .04)
        for x in (-1.43, 1.43): box((.16, 1.75, 3.2), (x, 0, 1.6), RED, s.b, .04)
        for y in (-.5, .7): line([(math.cos(math.pi * i / 14) * .75, y, 3.15 + math.sin(math.pi * i / 14) * .8) for i in range(15)], .08, GOLD, s.b)
        s.fr = empty((0, -.88, 0), s.b); box((3.0, .16, 3.2), (0, 0, 1.6), RED, s.fr, .05); box((3.02, .18, .22), (0, 0, 2.95), GOLD, s.fr, .03)
        s.f = Face(s.fr, 0, -.1, 1.95, 2.0); noline(cyl(.62, .03, (0, -.1, .85), CREAM, s.fr, 0, (math.pi / 2, 0, 0))); noline(text("福", .85, (0, -.13, .85), RED, s.fr))
        s.lo = empty((0, -.9, 0), s.b); box((3.0, .16, .95), (0, 0, .47), RED, s.lo, .05); s.f2 = Face(s.lo, 0, -.1, .55, 1.6)   # 開いたあとの前面
        s.it = []
        if items:
            a = empty((-.72, .1, 1.35), s.b); box((.85, .3, .9), (0, 0, 0), BLUE, a, .1); [box((.3, .28, .62), (q * .52, 0, .1), BLUE, a, .1) for q in (-1, 1)]; box((.87, .32, .14), (0, 0, 0), CREAM, a, .02)     # セーター
            b = empty((.72, .0, 1.3), s.b); cyl(.36, .7, (0, 0, 0), CREAM, b, .06); bpy.ops.mesh.primitive_torus_add(major_radius=.2, minor_radius=.06, location=(.42, 0, 0), rotation=(math.pi / 2, 0, 0)); fin(bpy.context.object, CREAM, b); noline(ball(.13, (0, -.33, 0), RED, b, (1, .3, 1)))   # マグ
            c = empty((-.1, .35, 2.35), s.b); ball(.5, (0, 0, 0), BROWN, c); [ball(.18, (q * .36, 0, .42), BROWN, c) for q in (-1, 1)]; noline(ball(.2, (0, -.42, -.1), CREAM, c, (1, .5, .8))); s.bear = Face(c, 0, -.47, .06, .62)     # くま
            d = empty((.95, .3, 2.3), s.b); box((.62, .3, .8), (0, 0, 0), GREEN, d, .05); box((.12, .32, .82), (0, 0, 0), GOLD, d, .01)
            s.it = [a, b, c, d]; s.z0 = [q.location.z for q in s.it]
        s.sh = blob(1.95, (0, 0, .005), s.o)
    def pose(s, t, loc, op=0, sad=False, k=1, rz=0, sq=0, ry=0, dance=0):
        s.o.location = loc; s.o.scale = (k,) * 3; s.b.rotation_euler = (0, ry, 0); s.o.rotation_euler.z = rz; s.b.scale = (1 + .08 * sq, 1, 1 - .1 * sq)
        s.fr.location = (0, -.88 - 2.5 * op, 7 * op) if op < .99 else (0, 0, -80); s.lo.location.z = 0 if op > .02 else -80; s.f.set(t, sad); s.f2.set(t, sad)
        for i, q in enumerate(s.it): q.location.z = s.z0[i] + dance * .28 * abs(math.sin(t * 6 + i * 1.3)); q.rotation_euler = (0, .12 * math.sin(t * 5 + i) * dance, 0)

A1 = Fuku(); PP = [Person(c, h, b) for c, h, b in (("FF6B8A", "5B3426", True), ("4C9BFF", "2A2630", False), ("7BC950", "7A4A2A", False), ("FFB52E", "33262B", True))]
QM = [solid("?", 1.0, (0, 0, 0), GOLD, None, .14) for _ in PP]
# 江戸の呉服店（x=100）
ED = empty((100, 0, 0)); noline(box((16, 9, .3), (0, -2, -.15), flat("D9B27C"), ED, 0)); box((10, .3, 6.5), (0, 2.6, 3.25), WOOD, ED, 0)
box((9.2, .3, .5), (0, .9, 4.9), BROWN, ED, .05); [cyl(.2, 5, (q, .9, 2.4), BROWN, ED) for q in (-3.1, 3.1)]
for i in range(5):
    box((1.12, .08, 1.35), ((i - 2) * 1.2, .7, 4.05), NAVY, ED, .02)
    if i in (1, 2, 3): noline(text("呉服屋"[i - 1], .82, ((i - 2) * 1.2, .64, 4.05), WHITE, ED))
box((5.4, 1.0, .9), (0, .9, .45), BROWN, ED, .06)
for i, m in enumerate((RED, GREEN, BLUE, PURP, GOLD)): cyl(.2, 1.0, (-2 + i, .8, 1.12), m, ED, .03, (math.pi / 2, 0, 0))
MER = Person("2C3F7A", "1E1A22", True); box((.95, .1, .16), (0, -.36, .55), CREAM, MER.b, .02)
SACK = empty((101.35, -1.6, 0)); ball(.95, (0, 0, .85), CREAM, SACK, (1, .9, .95), 28); cyl(.42, .3, (0, 0, 1.75), CREAM, SACK, .06); bpy.ops.mesh.primitive_torus_add(major_radius=.43, minor_radius=.07, location=(0, 0, 1.65)); fin(bpy.context.object, RED, SACK); blob(1.05, (0, 0, .01), SACK)
CL = [noline(box((.5, .06, .42), (0, 0, 0), m, None, .02)) for m in (RED, GREEN, BLUE, PURP, GOLD, PINKM)]
NOLINE.difference_update(o.name for o in CL)
# 76%のタンク（x=200）
TK = empty((200, 0, 0)); cyl(1.35, .3, (0, 0, .15), GRAY, TK, .06); cyl(1.35, .25, (0, 0, 4.42), GRAY, TK, .06); [cyl(.07, 4.1, (q, -.2, 2.3), GRAY, TK) for q in (-1.27, 1.27)]
noline(cyl(1.22, 4.0, (0, .3, 2.3), flat("FFFFFF"), TK, 0)); LQ = noline(cyl(1.18, 1.0, (0, 0, .5), PINKM, TK, 0))
KID = Person("FFB52E", "5B3426", k=.62)
# ハズレ箱
HZ = empty(); box((1.5, .9, 1.1), (0, 0, .55), GRAY, HZ, .08); noline(text("ハズレ?", .4, (0, -.47, .55), DK, HZ))
SALE = empty(); prism([(-1.15, 0), (1.15, 0), (1.15, 1.0), (-1.15, 1.0)], .16, (0, 0, 0), mat("FFE03A", .5), SALE, .1); noline(text("値下げ", .68, (0, -.1, .5), RED, SALE))

e = lambda i, k: S[i] + D[i] * k
OP = e(0, .28); LOOP = e(6, 1) + .12; FIL = e(3, .34); OP5 = e(5, .2); TERM = e(6, .55)
json.dump(dict(op=OP, loop=LOOP, fil=FIL, op5=OP5, term=TERM), open(f"{W}/events.json", "w"))
FULL, TOP, BOT = quad(26, 1894), quad(26, 900, 0, 40), quad(926, 1894, 40, 0)
Y0 = ("focus", "FFF0A8", "FFD23A", "2B2030", .5, .52); R0 = ("focus", "FFD5D5", "FF9C9C", "3A1520", .5, .5); B0 = ("dots", "EAF4FF", "8FC4FF"); D0 = ("focus", "8E86B8", "4C4478", "120C22", .5, .5); G0 = ("dots", "E4FFE9", "8CEBAA")
def clear():
    A1.pose(0, HIDE); MER.o.location = SACK.location = HZ.location = SALE.location = KID.o.location = HIDE
    for o in PP: o.o.location = HIDE
    for o in QM + CL: o.location = HIDE
def hook(t, op=None):
    k = ease(t, OP, .22) if op is None else op
    A1.pose(t, (0, 0, .1 + hop(t, OP - .25, .3, .3)), k, sq=.6 * abs(math.sin(t * 6)) * (k < .1), dance=k)
    return [panel("a", FULL, (0, 0, 1.75), (0, -11.2, 3.0), Y0)]
def update(t):
    clear()
    if t < S[1] - .1: return hook(t)
    if t >= LOOP: return hook(t, 1)
    if t < S[2] - .1:                                                      # 江戸の呉服店
        q = ease(t, S[1] - .1, 3); MER.pose(t, (98.9, -1.6, 0), 0, 0, ph=1, up=.5 + .5 * math.sin(t * 7)); SACK.location = (101.2, -1.6, 0); SACK.scale = (1 + .05 * math.sin(t * 7), 1, 1 - .05 * math.sin(t * 7))
        for i, c in enumerate(CL):
            u = ((t - S[1]) * .8 + i / 6) % 1; c.location = (99.4 + 1.8 * u, -1.8, 1.5 + 1.9 * math.sin(math.pi * u) + .35 * u); c.rotation_euler = (t * 3 + i, t * 2 + i * 2, 0)
        return [panel("a", FULL, (100, 0, 2.0), (100, -14.2 + q * 1.4, 2.9), ("flat", "FFE3AE"))]
    if t < S[3] - .1:                                                      # 開けてからのお楽しみ
        PP[0].pose(t, (1.75, -1.0, 0), 0, 0, ph=0, up=.6); A1.pose(t, (-1.1, 0, .1), 0, ry=.08 * math.sin(t * 16), k=.85)
        QM[0].location = (1.75, -1, 2.9 + .15 * math.sin(t * 6)); QM[0].rotation_euler.z = .4 * math.sin(t * 4)
        return [panel("a", FULL, (.1, 0, 1.6), (.1, -13.0, 2.8), ("dots", "F3E8FF", "C3A0FF"))]
    if t < S[4] - .1:                                                      # 76%
        k = .76 * ease(t, FIL, .9); LQ.scale = (1, 1, max(.01, 4.0 * k)); LQ.location.z = .3 + 2.0 * k
        for i, x in enumerate((-2.15, 2.15)): PP[i].pose(t, (200 + x, -.9, 0), 0, abs(math.sin(t * 6 + i)) * .3 * (t > FIL + .9), ph=i, up=1 if t > FIL + .9 else 0)
        KID.pose(t, (200, -2.0, 0), 0, abs(math.sin(t * 7)) * .3, ph=2)
        return [panel("a", FULL, (200, 0, 1.9), (200, -13.2, 3.2), Y0 if t > FIL + .9 else B0)]
    if t < S[5] - .1:                                                      # 店だけが知っている／ハズレが怖い
        k = e(4, .48); A1.pose(t, (0, 0, 0), 0, ry=.05 * math.sin(t * 5)); s2 = t > k
        PP[1].pose(t, (60 + .04 * math.sin(t * 45) * s2, -.6, 0), 0, 0, sad=s2, up=.7 if s2 else 0); HZ.location = (61.75, .3, 2.0 + .12 * math.sin(t * 5)) if s2 else HIDE; HZ.scale = (.9,) * 3
        if not s2: QM[1].location = (61.3, -.6, 2.2)
        return [panel("a", TOP, (0, 0, 1.75), (0, -9.8, 2.6), ("dots", "FFF7D6", "FFD23A")), panel("b", BOT, (60.4, 0, .75), (60.4, -10.8, 1.9), D0 if s2 else B0, (1080 * (1 - ease(t, S[4] - .1, .25)), 0))]
    if t < S[6] - .1:                                                      # 先に見せる → 行列
        k = ease(t, OP5, .22); A1.pose(t, (0, 1.2, 0), k, dance=k, k=1.1)
        for i, p in enumerate(PP):
            q = ease(t, OP5 + .25 + i * .15, .6); p.pose(t, mix((4.6 + i * .8, -1.4 - i * .5, 0), (-1.8 + i * 1.2, -3.0 - (i % 2) * .5, 0), q), 1 if 0 < q < 1 else 0, .3 * abs(math.sin(t * 7 + i)) if q >= 1 else 0, ph=i, up=q)
        return [panel("a", FULL, (0, 0, .9), (0, -13.6, 5.6), Y0 if k > .5 else ("dots", "FFF7D6", "FFD23A"))]
    if t < TERM:                                                           # 値下げより先に
        x = e(6, .32); SALE.location = (0, -2.2, 2.55 + 3.5 * (1 - ease(t, S[6], .2))) if t < x else (6 * ease(t, x, .3), -2.2, 2.55 + 3 * ease(t, x, .3)); SALE.scale = (1.25,) * 3; SALE.rotation_euler = (0, .08 * math.sin(t * 8) + 2 * ease(t, x, .3), 0)
        A1.pose(t, (0, 0, 0), 0, sad=t < x, sq=.5 * hop(t, S[6] + .15, .3, 1)); return [panel("a", FULL, (0, 0, 1.75), (0, -12.0, 3.0), B0)]
    k = ease(t, TERM, .22); A1.pose(t, (0, 0, .1 + hop(t, TERM + .1, .4, .4)), k, dance=k); return [panel("a", FULL, (0, 0, 1.75), (0, -11.6, 3.0), Y0)]
run(update)
