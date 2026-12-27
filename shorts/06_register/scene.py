"""消費税はなぜ0%でなく1%？ レジのキャラと、レジの中の歯車工場"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from manga import *

BLUE, NAVY, CREAM, GOLD = mat("3FA7F5", .4, coat=.4), mat("27408B", .5), mat("FFF3D6", .5), mat("FFC21A", .4, coat=.4)
REDM, GRN, GRAY, WOOD = mat("FF4B4B", .4, coat=.4), mat("35C46A", .4, coat=.4), mat("B9C2D6", .4), mat("E2A05A", .6)

class Reg:
    def __init__(s):
        s.o = empty(); s.b = empty((0, 0, 0), s.o)
        s.dr = box((2.3, 1.5, .5), (0, -.05, .3), NAVY, s.b, .06); box((.5, .1, .12), (0, -.82, 0), GOLD, s.dr, .03)
        prism([(-1.2, .58), (1.2, .58), (1.05, 2.45), (-1.05, 2.45)], 1.35, (0, .05, 0), BLUE, s.b, .16)
        s.f = Face(s.b, 0, -.68, 1.72, 2.1)
        for i in range(5):
            for j in range(2): box((.24, .12, .16), (-.68 + i * .34, -.68, .98 - j * .23), [CREAM, GOLD][(i + j) % 2], s.b, .03)
        cyl(.1, .5, (0, .2, 2.65), GRAY, s.b); s.top = empty((0, .2, 3.05), s.b); box((1.7, .4, .62), (0, 0, 0), NAVY, s.top, .08)
        s.sw = [drop(s.b, (q * .98, -.74, 2.15), 1.3) for q in (-1, 1)]; s.sh = blob(1.5, (0, 0, .01), s.o)
        s.tx = {k: noline(text(k, .46, (0, -.23, 0), WHITE, s.top)) for k in ("0%", "1%", "8%", "???", "OK")}
    def pose(s, t, loc=(0, 0, 0), sad=False, sweat=False, disp="???", sq=0, rz=0, shake=0, drawer=0):
        s.o.location = loc; s.b.scale = (1 + sq * .1, 1, 1 - sq * .12); s.o.rotation_euler = (0, shake * math.sin(t * 40) * .05, rz); s.f.set(t, sad)
        s.dr.location.y = -.05 - .55 * drawer
        for i, d in enumerate(s.sw): d.location.z = 2.15 - ((t * 1.6 + i * .5) % 1) * .7 if sweat else -60
        for k, o in s.tx.items(): o.hide_render = k != disp
class Num:
    """数字キャラ"""
    def __init__(s, ch, m, k=1.):
        s.o = empty(); s.k = k; s.g = solid(ch, 2.4, (0, 0, .95), m, s.o, .28); s.pc = solid("%", 1.0, (1.0 if ch == "0" else .85, .1, .4), m, s.o, .2)
        if ch == "0": noline(ball(.5, (0, .02, .95), mat("D93636", .5), s.o, (.8, .4, 1.4)))
        s.f = Face(s.o, 0 if ch == "0" else .1, -.4, 1.2, 1.0 if ch == "0" else .62)
        s.ft = [ball(.17, (q * .3, -.1, -.02), NAVY, s.o, (1, 1.4, .7)) for q in (-1, 1)]
    def pose(s, t, loc, sad=False, k=1, rx=0, ry=0): s.o.location = loc; s.o.scale = (s.k * k,) * 3; s.o.rotation_euler = (rx, ry, 0); s.f.set(t, sad, 1)

def gear(r, n, m, loc, parent=None, d=.4):
    pts = []
    for i in range(n):
        for q, rr in ((-.3, r), (-.17, r * 1.2), (.17, r * 1.2), (.3, r)): a = (i + q) / n * 2 * math.pi; pts.append((rr * math.cos(a), rr * math.sin(a)))
    pts = pts[::-1]; e = empty(loc, parent); prism(pts, d, (0, 0, 0), m, e, .03); cyl(r * .62, d + .1, (0, 0, 0), CREAM, e, .02, (math.pi / 2, 0, 0)); return e
class Factory:
    """レジの中。x=原点をずらして2つ作る（0%側と1%側）"""
    def __init__(s, x0):
        s.x = x0; r = s.o = empty((x0, 0, 0))
        box((14, .3, 9), (0, 2.2, 4), mat("6A7FD6", .8), r, 0); noline(box((14, 9, .3), (0, -2, -.15), flat("4A56A8"), r, 0))
        for i in range(-6, 7): noline(box((.06, .05, 9), (i, 2.02, 4), flat("5A6EC4"), r, 0))
        s.g = [gear(1.15, 12, GOLD, (0, .6, 2.75), r), gear(.75, 8, REDM, (-2.15, .6, 3.35), r), gear(.75, 8, GRN, (2.15, .6, 3.35), r), gear(.55, 7, BLUE, (1.72, .6, 1.62), r)]
        s.lab = {}
        for k, c in (("8%", NAVY), ("1%", GRN), ("0%", REDM)): s.lab[k] = solid(k, .78, (0, .3, 2.75), c, r, .05)
        s.w = [Person("FF8A2A", "FFD21F") for _ in range(3)]; s.tool = []
        for p in s.w:
            cyl(.7, .07, (0, .03, 1.72), GOLD, p.b, .02); e = empty((.55, -.2, .85), p.b); cyl(.05, .7, (0, 0, .3), WOOD, e, .01); box((.44, .24, .24), (0, 0, .68), GRAY, e, .03); s.tool.append(e)
        s.sm = [ball(.35, (0, 0, -60), mat("DDDDEE", .9), r) for _ in range(6)]
        s.ladder = empty((-2.9, .0, 0), r)
        for q in (-.28, .28): cyl(.05, 3.4, (q, 0, 1.7), WOOD, s.ladder, .01)
        for i in range(6): cyl(.04, .6, (0, 0, .4 + i * .5), WOOD, s.ladder, .01, (0, math.pi / 2, 0))
        s.cone = [empty((q, -2.0, 0), r) for q in (-3.1, 3.1)]
        for e in s.cone:
            bpy.ops.mesh.primitive_cone_add(radius1=.32, radius2=.06, depth=.8, location=(0, 0, .42), vertices=24); fin(bpy.context.object, REDM, e); box((.75, .75, .07), (0, 0, .04), REDM, e, .02)
    def pose(s, t, label, spin=1, jam=False, work=0, n=3, cheer=False, fall=0):
        a = t * 1.8 * spin if not jam else .09 * math.sin(t * 38)
        for i, (g, q) in enumerate(zip(s.g, (1, -1.5, -1.5, -2))): g.rotation_euler.y = a * q + (.2 if i else 0); g.location.z = (2.75, 3.35, 3.35, 1.62)[i] - (fall * (.5 + i * .6) if i else 0)
        for k, o in s.lab.items(): o.location = (0, .3, 2.75) if k == label else HIDE; o.rotation_euler.y = .1 * math.sin(t * 38) if jam else 0
        pos = [(-1.7, -1.5, 0), (0.0, -1.9, 0), (1.7, -1.5, 0)]
        for i, p in enumerate(s.w):
            v = i < n; j = abs(math.sin(t * 6 + i)) * .35 if cheer else 0
            p.pose(t, (s.x + pos[i][0] if n > 1 else s.x + 1.5, pos[i][1], 0) if v else HIDE, 0, j, jam, i, 1 if cheer else 0)
            s.tool[i].rotation_euler = (0, -.9 * abs(math.sin(t * 8 + i * 1.2)) * work + .3, 0); s.tool[i].location.z = -60 if cheer else .95
        for i, o in enumerate(s.sm):
            q = (t * .9 + i / 6) % 1; o.location = (((i * 5) % 6 - 2.5) * .8 + .2 * math.sin(i * 9), .1, 2.2 + 2.6 * q) if jam else HIDE; o.scale = (.6 + q,) * 3
        big = jam or work; s.ladder.location.z = 0 if big and n > 1 else -60
        for e in s.cone: e.location.z = 0 if big else -60

R = Reg(); N0, N1 = Num("0", REDM), Num("1", GRN); F0, F1 = Factory(100), Factory(200)
WR = empty(); box((.2, .16, 1.3), (0, 0, 0), GRAY, WR, .04)                       # スパナ
for q in (-1, 1): box((.16, .18, .42), (q * .2, 0, .82), GRAY, WR, .04)
box((.56, .18, .2), (0, 0, .6), GRAY, WR, .04)

e = lambda i, k: S[i] + D[i] * k
C1 = e(0, .5); LOOP = e(6, 1) + .12
json.dump(dict(c1=C1, loop=LOOP), open(f"{W}/events.json", "w"))
FULL = quad(26, 1894); TOP = quad(26, 900, 0, 40); BOT = quad(926, 1894, 40, 0)
Y0, R0 = ("focus", "FFF0A8", "FFD23A", "2B2030", .5, .52), ("focus", "FFD5D5", "FF9C9C", "3A1520", .5, .5)
G0, B0 = ("focus", "D9FFE3", "8CEBAA", "14402A", .5, .5), ("dots", "EAF4FF", "8FC4FF")
def hook(t):
    """0と1がレジの前で弾む"""
    R.pose(t, (0, 0, 0), disp="???", sq=.4 * abs(math.sin(t * 6)), sweat=True)
    N0.pose(t, (-1.85, -1.6, .15 + abs(math.sin(t * 6)) * .5), k=.85); N1.pose(t, (1.4, -1.6, .15 + abs(math.cos(t * 6)) * .5), k=.85)
    return [panel("a", FULL, (0, 0, 1.35), (0, -12.0, 2.3), Y0)]
def update(t):
    WR.location = HIDE
    if t < C1 or t >= LOOP: return hook(t - (0 if t < C1 else END))
    if t < S[1] - .1:                                                      # 0は不合格、1は合格
        R.pose(t, HIDE); u = t - C1
        N0.pose(t, (-30, 0, .1), True, 1.0, ry=.12 * math.sin(t * 25)); N1.pose(t, (30, 0, .1 + hop(u, .4, .4, .5) + hop(u, .85, .4, .5)))
        return [panel("a", TOP, (-29.75, 0, 1.15), (-29.75, -8, 1.6), R0, (0, -900 * (1 - ease(t, C1, .2)))), panel("b", BOT, (30.3, 0, 1.25), (30.3, -8, 1.7), G0, (0, 970 * (1 - ease(t, C1 + .2, .2))))]
    N0.pose(t, HIDE); N1.pose(t, HIDE)
    if t < S[2] - .1:                                                      # レジに注目
        hit = e(1, .62); g = ease(t, hit, .18)
        R.pose(t, (0, 0, hop(t, hit, .3, .5)), sad=t > hit, sweat=t > hit, shake=1 if hit < t < hit + .5 else 0)
        return [panel("a", FULL, (0, 0, 1.75), (0, -11.4 + 2.6 * g, 2.4), ("focus", "D7E9FF", "7DB7FF", "101A3A", .5, .5) if t > hit else B0)]
    if t < S[3] - .1:                                                      # 中は歯車工場
        R.pose(t, (0, 0, 0), disp="8%", sq=.3 * abs(math.sin(t * 7))); F0.pose(t, "8%", cheer=t > e(2, .45)); q = ease(t, S[2] - .1, .5)
        return [panel("a", quad(26, 690, 0, 36), (0, 0, 2.15), (0, -8.2 + q * .6, 2.9), B0), panel("b", quad(716, 1894, 36, 0), (100, 0, 1.35), (100, -13.2 + q * .9, 2.6), ("flat", "6A7FD6"), (1080 * (1 - ease(t, S[2] - .12, .25)), 0))]
    if t < S[4] - .1:                                                      # 0% → 大工事
        u = t - S[3]; jam = u > .55; R.pose(t, (0, 0, 0), sad=jam, sweat=jam, disp="0%", shake=jam)
        N0.pose(t, mix((-2.7, -1.5, 1.2), (0, -1.0, 1.3), ease(t, S[3], .45)) if u < .5 else HIDE, k=.8 - .5 * ease(t, S[3] + .1, .4))
        F0.pose(t, "0%", jam=True, work=1, fall=ease(t, S[3] + .8, .4))
        return [panel("a", quad(26, 690, 0, -36), (0, 0, 1.9), (0, -8.6, 2.6), R0), panel("b", quad(716, 1894, -36, 0), (100, 0, 1.35), (100, -12.6, 2.7), ("flat", "6A7FD6"), (-1080 * (1 - ease(t, S[3] - .12, .25)), 0))]
    if t < S[5] - .1:                                                      # 1% → 差し替えだけ
        u = t - S[4]; ok = u > .6; R.pose(t, (0, 0, hop(t, S[4] + .75, .4, .4)), disp="1%" if ok else "8%", sq=.3 * abs(math.sin(t * 7)) * ok)
        N1.pose(t, mix((2.7, -1.5, 1.2), (0, -1.0, 1.3), ease(t, S[4], .45)) if u < .5 else HIDE, k=.8 - .5 * ease(t, S[4] + .1, .4))
        F1.pose(t, "1%" if ok else "8%", 1 if ok else 0, work=0 if ok else 1, n=1, cheer=ok)
        return [panel("a", quad(26, 690, 0, 36), (0, 0, 2.1), (0, -8.6, 2.6), G0), panel("b", quad(716, 1894, 36, 0), (200, 0, 1.35), (200, -12.6, 2.7), ("flat", "6A7FD6"), (1080 * (1 - ease(t, S[4] - .12, .25)), 0))]
    if t < S[6] - .1:                                                      # 左右くらべ
        R.pose(t, HIDE); F0.pose(t, "0%", jam=True, work=1, fall=1); F1.pose(t, "1%", n=1, cheer=True); q = ease(t, S[5] - .1, .25)
        return [panel("a", TOP, (100, 0, 2.35), (100, -13.2, 3.2), ("flat", "6A7FD6"), (-1080 * (1 - q), 0)),
                panel("b", BOT, (200, 0, 1.55), (200, -13.2, 2.6), ("flat", "6A7FD6"), (1080 * (1 - q), 0))]
    R.pose(t, (0, 0, hop(t, e(6, .56), .4, .5)), disp="OK", sq=.25 * abs(math.sin(t * 6)))
    WR.location = (1.6, -.9, 1.4 + .15 * math.sin(t * 6)); WR.scale = (1.3,) * 3; WR.rotation_euler = (0, .35 + .25 * math.sin(t * 6), 0)
    return [panel("a", FULL, (0.2, 0, 1.65), (0.2, -11.2, 2.6), Y0 if t > e(6, .55) else ("dots", "FFF7D6", "FFD23A"))]
run(update)
