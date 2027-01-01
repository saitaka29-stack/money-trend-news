"""巨大アイス：街に押しよせるジュースの波 → 夏の街 → トラックで到着 → クレーンで起こすと溶ける → 道がツルツル・消防車 → 新聞 → 小さく試す → また波へ"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from comic_props import *
P = json.load(open(f"{W}/phrases.json")); at = lambda i, j, k=0: S[i] + P[i][j][0] + k
PK_, PK2_ = "FF6F9F", "FF9DBD"

class Pop_:
    """棒アイス。根元（棒の端）が原点"""
    def __init__(s, n=10):
        s.o = empty(); s.b = empty((0, 0, 0), s.o); box((.6, .34, 2.0), (0, 0, .9), M("E3B778"), s.b, .1)
        pts = [(-1.25, 1.7), (1.25, 1.7)] + [(1.25 * math.cos(q), 5.4 + 1.1 * math.sin(q)) for q in (math.pi * i / 10 for i in range(11))]
        prism(pts, 1.3, (0, 0, 0), M(PK_), s.b, .16); [box((.16, .1, 2.6), (x, -.66, 4.0 + .5), M(PK2_), s.b, .04) for x in (-.85, .85)]
        s.f = Face(s.b, 0, -.72, 3.35, 2.1); s.d = [ball(.17, HIDE, M(PK_), s.b, (1, .7, 1.5)) for _ in range(n)]
    def put(s, loc, t, k=1, rot=0, sad=False, drip=0, sq=0):
        """rot: 0=直立, π/2=右へ横倒し"""
        s.o.location = loc; s.o.rotation_euler = (0, rot, 0); s.o.scale = (k * (1 + sq * .5), k, k * (1 - sq)); s.f.set(t, sad)
        for i, b in enumerate(s.d):
            u = (t * .9 + i * .31) % 1; c, n = math.cos(rot), math.sin(rot); a = 2.0 + (i * 1.37 % 1) * 4; d = 2.6 * u * u
            b.location = (1.15 * (1 if rot > .05 else (-1, 1)[i % 2]) + d * n, -.72, a - d * c) if drip and i < drip * len(s.d) else HIDE; b.rotation_euler = (0, -rot, 0)
    def off(s): s.o.location = HIDE
class Wave:
    def __init__(s):
        s.b = [ball(1, HIDE, M(PK_ if i % 3 else PK2_), seg=24) for i in range(18)]; s.f = [ball(.24, HIDE, W_, seg=14) for _ in range(16)]
    def put(s, c, t, h=1, w=5.4):
        if h < .02: return s.off()
        for i, b in enumerate(s.b):
            r, j = i // 9, i % 9; x = c[0] + (j / 8 - .5) * 2 * w * .62 + .2 * math.sin(t * 3 + i); b.location = (x, c[1] - r * .9, c[2] + h * (.55 - .5 * r) + .22 * math.sin(t * 6 + j * 1.3 + r)); b.scale = (.85, .7, max(.05, h * 1.0))
        for i, b in enumerate(s.f): x = c[0] + (i / 15 - .5) * 2 * w * .66; b.location = (x, c[1] - .25, c[2] + h * 1.52 + .22 * math.sin(t * 6 + i * .7) + .1 * (i % 2)); b.scale = (1.2, 1, .8)
    def off(s): [b.__setattr__("location", HIDE) for b in s.b + s.f]
def city(x0, far=5.5, cols=("FFC46B", "8FD3FA", "FF9A8A", "B9A2F2", "9BE3C0")):
    for i, (x, w, h) in enumerate(((-4.3, 2.3, 8.6), (-2.1, 1.9, 6.0), (0, 2.0, 7.6), (2.1, 1.9, 5.4), (4.3, 2.3, 9.2))):
        box((w, 1.6, h), (x0 + x, far, h / 2), M(cols[i]), bevel=.05); box((w + .2, 1.8, .22), (x0 + x, far, h), W_, bevel=.03)
        for r in range(int(h / 1.25)):
            for q in (-.5, .5): box((.42, .1, .62), (x0 + x + q * w * .48, far - .83, 1.1 + r * 1.2), M("FFF6CF" if (r + i) % 3 else "4A5A86"), bevel=0)
class Truck:
    def __init__(s, c="3A86FF", L_=7.4):
        s.o = empty(); box((L_, 1.9, .35), (0, 0, .8), M("7C879B"), s.o, .05); box((1.5, 1.9, 1.7), (L_ / 2 + .2, 0, 1.45), M(c), s.o, .2); box((.1, 1.4, .7), (L_ / 2 + .96, 0, 1.75), M("BFE9FF"), s.o, .02); box((.7, .1, .6), (L_ / 2 + .3, -.97, 1.75), M("BFE9FF"), s.o, .02)
        for x in (-L_ * .36, -L_ * .22, L_ * .28, L_ * .5): cyl(.45, .3, (x, -.9, .45), M("2A2438"), s.o, rot=(math.pi / 2, 0, 0)); cyl(.2, .34, (x, -.92, .45), M("C7D0DE"), s.o, rot=(math.pi / 2, 0, 0))
class Fire:
    def __init__(s):
        s.o = empty(); R_ = M("F0323C"); box((4.2, 1.8, 1.9), (-.3, 0, 1.45), R_, s.o, .15); box((1.5, 1.8, 1.6), (2.2, 0, 1.3), R_, s.o, .2); box((4.3, .1, .22), (-.3, -.92, 1.0), W_, s.o, .02); box((.9, .1, .7), (2.3, -.92, 1.65), M("BFE9FF"), s.o, .03)
        box((3.8, .14, .14), (-.5, -.5, 2.65), M("E6EBF3"), s.o, .02); box((3.8, .14, .14), (-.5, .2, 2.65), M("E6EBF3"), s.o, .02); [box((.12, .8, .12), (-2.2 + i * .6, -.15, 2.65), M("E6EBF3"), s.o, 0) for i in range(6)]
        s.l = ball(.26, (2.2, 0, 2.2), M("FF3D3D"), s.o); s.f = Face(s.o, -.7, -.95, 1.75, 1.9)
        for x in (-1.6, 1.9): cyl(.5, .3, (x, -.85, .5), M("2A2438"), s.o, rot=(math.pi / 2, 0, 0)); cyl(.22, .34, (x, -.87, .5), M("C7D0DE"), s.o, rot=(math.pi / 2, 0, 0))
class Bottle:
    """飲み物会社のマスコット"""
    def __init__(s):
        s.o = empty(); cyl(.72, 1.7, (0, 0, .9), M(PK_), s.o, .25); cyl(.74, .7, (0, 0, .62), W_, s.o, .03); cyl(.34, .6, (0, 0, 1.95), M(PK2_), s.o, .1); cyl(.42, .3, (0, 0, 2.3), M("2EC4B6"), s.o, .05); s.f = Face(s.o, 0, -.75, 1.3, 1.3)
        s.h = [ball(.16, (q * .85, -.1, 1.0), M(PK_), s.o) for q in (-1, 1)]; s.t = [ball(.08, HIDE, M("6FD0FF"), s.o, (1, .6, 1.5)) for _ in range(6)]
    def put(s, loc, t, k=1, sad=False, up=0):
        s.o.location = (loc[0], loc[1], loc[2] + .08 * abs(math.sin(t * 8))); s.o.scale = (k,) * 3; s.f.set(t, sad)
        for q, h in zip((-1, 1), s.h): h.location = (q * .88, -.1, .95 + up * (.9 + .1 * math.sin(t * 20)))
        for i, b in enumerate(s.t): u = (t * 1.4 + i * .37) % 1; q = (-1, 1)[i % 2]; b.location = (q * (.3 + .35 * u), -.85, 1.25 - .8 * u + .5 * math.sin(math.pi * u)) if sad else HIDE
    def off(s): s.o.location = HIDE
def bike(c):
    e = empty(HIDE); m = M("2A2438")
    for x in (-.62, .62): bpy.ops.mesh.primitive_torus_add(major_radius=.42, minor_radius=.07, location=(x, 0, .48), rotation=(math.pi / 2, 0, 0)); fin(bpy.context.object, m, e)
    line([(-.62, 0, .48), (-.2, 0, 1.0), (.45, 0, 1.0), (.0, 0, .48), (-.2, 0, 1.0)], .06, M(c), e); line([(.62, 0, .48), (.42, 0, 1.25), (.25, 0, 1.3)], .06, M(c), e); return e

POP = Pop_(); WV = Wave(); SP = Splash(40, PK_, .17); SP2 = Splash(22, "9ADFFF", .13, 6); BT = Bottle(); PP = [Person(i) for i in range(5)]; FM = [Person(i, True) for i in (0, 3)]; FT = Fire(); BK = bike("2EC4B6"); TR = Truck()
CB = line([(0, 0, 0), (0, 0, 1)], .05, M("2A2438")); HK = ball(.24, HIDE, M("FFC400"))
CR = empty(); box((2.0, 1.6, 1.4), (0, 0, 1.3), M("FFC400"), CR, .12); box((2.6, 1.8, .5), (0, 0, .4), M("2A2438"), CR, .2); box((.8, .1, .7), (-.4, -.82, 1.5), M("BFE9FF"), CR, .03)
BM = empty(); box((.42, .42, 1), (0, 0, .5), M("FFC400"), BM, 0); [box((.44, .44, .05), (0, 0, .1 + i * .2), M("2A2438"), BM, 0) for i in range(5)]
PD = cyl(1, .1, HIDE, M(PK_), bevel=.03, v=48); PD2 = cyl(1, .1, HIDE, M(PK_), bevel=.03, v=48)
city(0); floor(0, "D5DAE8"); city(200); floor(200, "D5DAE8"); SUN = empty(HIDE); ball(1.15, (0, 0, 0), M("FFB400"), SUN, seg=36); SF = Face(SUN, 0, -1.15, 0, 2.2); RY = [prism([(-.22, 1.35), (.22, 1.35), (0, 1.95)], .2, (0, 0, 0), M("FF7A00"), SUN, 0) for _ in range(12)]
for i, r in enumerate(RY): r.rotation_euler = (0, i * math.pi / 6, 0)
city(400, 6); floor(400, "D5DAE8"); floor(600, "D5DAE8"); city(600, 6); floor(700, "D5DAE8"); city(700, 6); floor(800, "FFE9F0"); floor(1000, "D9F5EC")
NP = empty(HIDE); box((5.0, .16, 5.6), (0, 0, 0), M("FBF7EA"), NP, .03); box((4.5, .1, .1), (0, -.08, 2.05), M("2A2438"), NP, 0); label("大失敗!!", 1.12, (0, -.12, 1.25), "E0262B", NP); box((4.4, .06, 2.1), (0, -.07, -.55), M("BFE9FF"), NP, 0)
NI = Pop_(0); NI.o.parent = NP; NI.put((-1.7, -.35, -1.3), 0, .42, .95, True); NW = box((4.4, .1, .4), (0, -.3, -1.4), M(PK_), NP, .1)
[box((4.4 if i else 3.0, .05, .1), (0 if i else -.7, -.08, -1.95 - i * .25), M("8E99AB"), NP, 0) for i in range(3)]
TB = box((5.8, 1.9, 1.0), (1000, -.2, .5), M("E8A95B"), bevel=.1); box((1.7, 1.2, .12), (1000, -.3, 1.06), W_, bevel=.05); LP = empty((1000, 0, 0))

CUT = [s - .12 for s in S]; HOT = S[1] + .55; REC = at(2, 1); CHL = at(2, 2); LIFT = at(3, 1, -.1); MELT = at(3, 2, -.05); FIR = at(4, 1, -.05); BAD = at(5, 1, .0); COND = at(6, 1); SML = at(6, 2); BREAK = END - .34
json.dump(dict(cut=CUT, hot=HOT, rec=REC, chl=CHL, lift=LIFT, melt=MELT, fir=FIR, bad=BAD, cond=COND, sml=SML, brk=BREAK), open(f"{W}/events.json", "w"))
def boom_to(x, tip, y=1.2, base=(3.4, 1.9)):
    """クレーンの腕とワイヤー"""
    CR.location = (x + base[0], y, 0); p, q = Vector((x + base[0], y, base[1])), Vector((tip[0], y, 8.3)); d = q - p; BM.location = p; BM.scale = (1, 1, d.length); BM.rotation_euler = d.to_track_quat("Z", "Y").to_euler()
    sp = CB.data.splines[0].points; sp[0].co = (q.x, y, q.z, 1); sp[1].co = (*tip, 1); CB.location = (0, 0, 0); HK.location = tip
def tip(loc, rot, k): return (loc[0] + math.sin(rot) * 6.5 * k, loc[1], loc[2] + math.cos(rot) * 6.5 * k)
def flood(t, q):
    """冒頭の画"""
    h = .5 + .5 * (back(q, .12, .4) if q > .12 else 0); L = (-2.5, 1.0, 1.75); r = .78 + .03 * math.sin(t * 5); POP.put(L, t, .86, r, True, 1); boom_to(0, tip(L, r, .86)); WV.put((0, -1.9, 0), t, 1.05 * h + .01, 5.2)
    for i, p in enumerate(PP[:4]): p.put(((-2.4, -.75, .95, 2.5)[i] + .15 * math.sin(t * 5 + i), -2.3 + .2 * (i % 2), 1.35 * h + .22 * math.sin(t * 6 + i)), t, i, sad=True, arm=1, k=.92, rot=.18 * math.sin(t * 7 + i))
    if q > .12: SP.put(t, t - q + .1, (0, -1.6, 1.3), 5.5, 8.5)
def update(t):
    for p in [POP, WV, SP, SP2, BT] + PP + FM: p.off()
    for o in (FT.o, BK, TR.o, CB, HK, CR, BM, PD, PD2, SUN, NP, LP): o.location = HIDE
    if t < CUT[1]:
        flood(t, t - .1); z = .9 * ease(t, .15, .25) + .5 * ease(t, .5, 2.2); return [dict(cam=((0, 0, 2.4 + shake(t, .25, .2)), (0, -14.6 + z, 4.2)), poly=FULL, bg=("burst", "9ADFFF", "6CC8F7"))]
    if t < CUT[2]:
        x = 200; SUN.location = (x + .2, 1.5, 5.6 + .1 * math.sin(t * 6)); SUN.scale = (1.15 * max(.01, back(t, CUT[1], .3)),) * 3; SF.set(t); [r.__setattr__("rotation_euler", (0, i * math.pi / 6 + t * .8, 0)) for i, r in enumerate(RY)]
        for i, p in enumerate(PP[:3]): p.put((x - 2.0 + i * 2.0, -1.6, 0), t, i, sad=t > HOT, k=1.15)
        return [dict(cam=((x, 0, 2.9), (x, -14.2 + .5 * ease(t, CUT[1], 2), 3.6)), poly=FULL, bg=("dots", "FFE3A6", "FFB65C"))]
    if t < CUT[3]:
        x = 400; g = ease(t, CUT[2] - .1, .7); X = x - 10 * (1 - g); TR.o.location = (X - .3, 0, 0); POP.put((X - 3.7, 0, 1.95), t, .98, math.pi / 2, sq=0); BT.put((x - 1.6, -2.0, 0), t, 1.2, up=1 if t > REC else 0); j = .5 * abs(math.sin(t * 8)) if t > CHL else 0
        for i, p in enumerate(PP[:3]): p.put((x + (.3, 1.7, 3.0)[i], -2.0, j * (1 - i * .2)), t, i, arm=1 if t > CHL else None, k=.95)
        return [dict(cam=((x, 0, 2.5 + shake(t, CUT[2] + .55)), (x, -17.5 + 1.2 * ease(t, REC, .3), 4.6)), poly=FULL, bg=("dots",) if t < CHL else ("burst",))]
    if t < CUT[4]:
        x = 600; r = math.pi / 2 - .52 * ease(t, LIFT, MELT - LIFT); m = cl((t - MELT + .5) / 1.4); L = (x - 3.1, 0, 1.6); TR.o.location = (x - .1, 0, 0)
        POP.put(L, t, .92, r + (.012 * math.sin(t * 40) if t > LIFT else 0), t > MELT - .4, m, 0); boom_to(x, tip(L, r, .92), 1.6, (3.2, 1.9))
        if t > MELT - .2: k = ease(t, MELT - .2, 1.6); PD.location = (x, -1.5, .03); PD.scale = (.3 + 4.2 * k, .2 + 1.9 * k, 1)
        for i, p in enumerate(PP[:2]): p.put((x + (-1.9, 1.9)[i], -2.5, 0), t, i, sad=t > MELT, arm=1 if t > MELT else None, k=1.0)
        if t > MELT: SP.put(t, MELT, (x + 1.5, -.8, 2.5), 2.6, 3)
        return [dict(cam=((x, 0, 2.9 + shake(t, MELT)), (x, -16.4 + 1.5 * ease(t, MELT - .1, .3), 4.6)), poly=FULL, bg=("speed",) if t < MELT else ("burst", "FFC2D1", "FF9DB5"))]
    if t < CUT[5]:
        x = 700; e = ease(t, FIR, .22); u, d = split(e, 940); q = (t - CUT[4]); PD.location = (x, -1.2, .03); PD.scale = (5.5, 3.4, 1); s = ease(q, .1, .3)
        PP[0].put((x - 1.2 + 1.7 * math.sin(q * 2.2), -1.6, .55 + .9 * abs(math.sin(q * 5))), t, 0, sad=True, arm=1, rot=1.35 * s + .25 * math.sin(q * 9), k=1.15); PP[2].put((x - 2.1, .3, .1), t, 2, sad=True, arm=1, k=1.1, rot=.3 * math.sin(t * 9))
        BK.location = (x + 1.9, .2, .35); BK.scale = (1.25,) * 3; BK.rotation_euler = (0, .9 * s + .1 * math.sin(t * 8), 0); SP.put(t, CUT[4] + .1, (x, -1.2, .3), 4.5, 6)
        r = [dict(cam=((x, 0, 1.9), (x, -12.6, 3.6)), poly=u, bg=("burst", "FFE9A8", "FFD15C"))]
        if e > .02:
            x = 800; g = ease(t, FIR, .55); FT.o.location = (x + .3 - 8 * (1 - g), .4, 0); FT.o.rotation_euler = (0, .03 * math.sin(t * 22), 0); FT.l.scale = (1.3 + .4 * math.sin(t * 25),) * 3; FT.f.set(t); PD2.location = (x, -2.0, .03); PD2.scale = (5, 1.1, 1)
            for i, p in enumerate(FM): p.put((x + (-1.55, 1.75)[i], -1.9, 0), t, i, k=1.0, hands=[(-.3, -.62, .8), (.3, -.62, .9)] if g > .9 else None)
            if g > .9: SP2.put(t, FIR + .5, (x - .1, -2.6, .5), 4, 4, life=.7)
            r.append(dict(cam=((x, 0, 1.0), (x, -11.6, 2.5)), poly=d, bg=("speed", "FF9A8A", "FFFFFF", "F0616A")))
        return r
    if t < CUT[6]:
        x = 1000 - 100; g = back(t, CUT[5], .5); NP.location = (x, 0, 3.3 + .05 * math.sin(t * 5)); NP.scale = (max(.02, g) * .98,) * 3; NP.rotation_euler = (0, (1 - ease(t, CUT[5], .5)) * 9 + .05, 0); BT.put((x + 1.75, -2.3, 0), t, 1.25, True)
        return [dict(cam=((x, 0, 2.5 + shake(t, BAD)), (x, -13.6 + .6 * ease(t, BAD, .25), 3.5)), poly=FULL, bg=("gloom",) if t < BAD else ("burst", "C6CEEF", "98A5DA"))]
    if t < BREAK:
        x = 1000; m = ease(t, COND - .1, 1.0); POP.put((x, -.35, .9 - .2 * m), t, .42 * (1 - .22 * m), .12 * m, t > COND and t < SML, 1 if m > .1 else 0); PD.location = (x, -.4, 1.1); PD.scale = (.2 + 1.1 * m, .15 + .6 * m, .6)
        SUN.location = (x + 1.75, .3, 5.0); SUN.scale = (.62,) * 3; SF.set(t); [r.__setattr__("rotation_euler", (0, i * math.pi / 6 + t * .8, 0)) for i, r in enumerate(RY)]
        PP[3].put((x - 2.0, .9, .9), t, 3, k=1.25, arm=1 if t > SML + .2 else None); PP[4].put((x + 2.0, .9, .9), t, 4, k=1.25, arm=1 if t > SML + .2 else None)
        return [dict(cam=((x, 0, 2.3), (x, -13.2 + 1.2 * ease(t, CUT[6], 2.5), 3.9)), poly=FULL, bg=("burst", "A5F0E0", "5AD6C0"))]
    flood(t, t - END); return [dict(cam=((0, 0, 2.4), (0, -14.6, 4.2)), poly=FULL, bg=("burst", "9ADFFF", "6CC8F7"))]
run(update)
