"""一生乗り放題の券：金の券 → 25万ドルで発売 → 1万回 → 会社の負担 → 無効のハンコ → 裁判 → 一番使う人の棒 → また券へ"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from comic_props import *
GD, W_, INK = M("FFC928"), M("FFFFFF"), M("1A1420")
class Ticket:
    def __init__(s):
        s.o = empty(); b = s.b = empty((0, 0, 0), s.o); box((3.9, .3, 2.0), (0, 0, 1.0), GD, b, .12); box((3.6, .34, 1.7), (0, 0, 1.0), M("FFE98A"), b, .06)
        for q in (-1, 1): cyl(.27, .42, (q * 1.95, 0, 1.0), GD, b, rot=(math.pi / 2, 0, 0))
        for i in range(6): box((.06, .38, .16), (1.12, 0, .3 + i * .28), M("E09A00"), b, 0)
        prism([(-.26, -.05), (0, .06), (.02, .3), (.1, .3), (.13, .07), (.3, .05), (.3, -.05), (.13, -.07), (.1, -.3), (.02, -.3), (0, -.06)], .38, (1.5, 0, 1.0), M("FF5A5F"), b, .02)
        s.f = Face(b, -.15, -.2, 1.05, 1.75); s.h = [ball(.2, (q * 2.15, -.1, .8), GD, b) for q in (-1, 1)]; s.ft = [ball(.2, (q * .7, -.1, .02), M("2A2438"), s.o, (1, 1.4, .7)) for q in (-1, 1)]
    def put(s, loc, t, k=1, rot=0, sq=0, sad=False, arm=0):
        s.o.location = loc; s.o.scale = (k * (1 + sq * .5), k, k * (1 - sq)); s.o.rotation_euler = (0, rot, 0); s.f.set(t, sad); s.b.location.z = .1
        for q, h in zip((-1, 1), s.h): h.location = (q * 2.15, -.1, .8 + arm * (1.1 + .12 * math.sin(t * 20 + q)))
class Seat:
    def __init__(s, x):
        c, d = M("8A4FD0"), M("6A35AB"); box((2.1, 1.5, .8), (x, 0, .45), c, None, .15); box((2.1, .45, 2.8), (x, .8, 1.6), c, None, .18); [box((.35, 1.5, .45), (x + q * 1.1, 0, 1.0), d, None, .1) for q in (-1, 1)]; box((1.3, .5, .5), (x, .72, 2.75), W_, None, .12)
TK = Ticket(); MAN = Person(0); STF = Person(1, True); PL, PF = plane(); JD = Person(3); CLD = [cloud() for _ in range(6)]; CN = [coin(1.2) for _ in range(14)]; PP = [Person(2), Person(4), Person(5)]
def hat(p):
    """旅行好きの帽子"""
    e = empty((0, 0, 2.0), p.b); cyl(.72, .07, (0, 0, -.12), M("F6E3B4"), e); cyl(.44, .36, (0, 0, .06), M("F6E3B4"), e, .08); cyl(.46, .1, (0, 0, -.03), M("FF5A5F"), e)
hat(MAN)
floor(0, "FFF3DC")
A1 = 200; floor(A1, "FFE7C2"); box((3.4, 1.1, 1.2), (A1 - 1.3, -.3, .6), M("3F7BFF"), bevel=.12); box((3.7, 1.3, .18), (A1 - 1.3, -.3, 1.28), W_, bevel=.06)
BAG = empty(); ball(.62, (0, 0, .55), M("6FCB8A"), BAG, (1, .8, .95)); cyl(.2, .25, (0, 0, 1.15), M("6FCB8A"), BAG, .04); cyl(.24, .1, (0, 0, 1.05), M("FFD23F"), BAG); BGT = text("$", .8, (0, -.52, .55), W_, BAG)
A2 = 400; GL = empty((A2, 0, 0)); ball(1.75, (0, 0, 0), M("4FB4EE"), GL, seg=48)
for a, b, r, sx, sz in ((.3, .4, .75, 1.2, .8), (-.8, -.2, .6, .8, 1.3), (1.7, .1, .8, 1.3, 1), (2.9, .5, .7, 1.1, .7), (3.9, -.5, .65, 1, .9), (4.9, .5, .6, 1.2, .8), (.6, -.7, .5, 1, .8)):
    v = Vector((math.cos(a) * math.cos(b), math.sin(a) * math.cos(b), math.sin(b))) * 1.3; ball(r, v, M("5CC86A"), GL, (sx, 1, sz), 20)
A3 = 600; Seat(A3); floor(A3, "EFE3FF")
GLS = empty((A3 + 1.15, -.55, 1.3)); cyl(.12, .3, (0, 0, .35), M("FFD98A"), GLS, 0); cyl(.03, .3, (0, 0, .1), W_, GLS, 0)
A4 = 800
A5 = 1000; floor(A5, "D9DEF2")
A6 = 1200; floor(A6, "E4F0FF"); [box((.35, 1.6, 2.4), (A6 + q * 2.6, .9, 1.2), M("8FA3C9"), bevel=.08) for q in (-1, 1)]; box((5.6, .5, .5), (A6, .9, 2.65), M("3F7BFF"), bevel=.08)
A7 = 1400; floor(A7, "FFD9D4"); STP = empty(); cyl(1.05, .35, (0, 0, .18), M("C4302B"), STP, .05); cyl(.8, .4, (0, 0, .5), M("9C5A2E"), STP, .08); cyl(.3, 1.0, (0, 0, 1.1), M("9C5A2E"), STP, .05); ball(.48, (0, 0, 1.8), M("9C5A2E"), STP)
VD = empty(); _v = text("無効" if JA else "VOID", 1.5 if JA else 1.35, (0, 0, 0), M("E0201B"), VD); _v.data.extrude = .04; _v.data.bevel_depth = .03
A8 = 1600; floor(A8, "F3E2CF"); box((3.6, 1.2, 2.0), (A8, 1.6, 1.0), M("9C5A2E"), bevel=.1); box((3.9, 1.4, .2), (A8, 1.6, 2.05), M("7A4226"), bevel=.06); [box((1.5, .8, .95), (A8 + q * 1.95, -1.6, .47), M("B9743F"), bevel=.08) for q in (-1, 1)]
for i in range(9): q = math.pi * i / 8; ball(.21, (.58 * math.cos(q), .0, 1.45 + .62 * math.sin(q)), W_, JD.b, seg=14)
GV = empty(); cyl(.07, 1.0, (0, 0, -.4), M("7A4226"), GV); cyl(.24, .7, (0, 0, .1), M("7A4226"), GV, .04, rot=(0, math.pi / 2, 0))
A9 = 1800; floor(A9, "FFF0C9"); BX = (-2.45, -1.15, .15, 1.95); BH = (.5, .8, .35, 3.0); BARS = [box((1.05, 1.0, 1), (A9 + x, 0, .5), M(c), bevel=.02) for x, c in zip(BX, ("9CC8F5", "9CC8F5", "9CC8F5", "FF5A5F"))]

LAND = .18; REAL = tm(0, 3.4, 3.3); PAY = tm(1, 2.0, .62); CNT0, CNT1 = tm(2, 1.0, .2), tm(2, 2.55, .85); SEAT = tm(2, 2.2, .55); B3 = tm(3, 1.0, .42); STAMP = tm(4, 2.05, .8); FIGHT = tm(5, 1.0, 1.0); H6 = tm(6, 1.0, 1.0); H6B = tm(6, 1.45, 1.6); DROP = END - .28
events(land=LAND, real=REAL, pay=PAY, c0=CNT0, c1=CNT1, seat=SEAT, b3=B3, stamp=STAMP, fight=FIGHT, h6=H6, h6b=H6B, drop=DROP)
def clouds(t, x, y=4, v=5):
    for i, c in enumerate(CLD): c.location = (x + 7 - (t * v + i * 2.7) % 14, y + i % 2, (-3.6, 3.2, -1.8, 4.6, 1.6, -5)[i]); c.scale = (.8 + .1 * i,) * 3
def first(t, dz=0):
    sq = bounce(t, LAND); TK.put((.2, 0, .35 + dz), t, 1.4, .05 * math.sin(t * 6), sq, arm=1); MAN.put((-2.2, -2.4, .4 * abs(math.sin(max(0, t - LAND) * 7)) if dz == 0 else 0), t, 0, arm=1, k=.82)
    x = 9 - (t * 6) % 18; PL.location = (x, 5, 6.1 + .2 * math.sin(t * 5)); PL.scale = (.5,) * 3; PL.rotation_euler = (0, 0, -1.25); PF.set(t); clouds(t, 0, 7, 2)
    return [dict(cam=((0, 0, 2.3 + shake(t, LAND, .14)), (0, -14.4 + .7 * (ease(t, 0, 3) if dz == 0 else 0), 4.0)), poly=FULL, bg=("burst",), anc=dict(tk=(.15, 0, 3.2), man=(-1.7, -2.2, 2.4)))]
def update(t):
    for p in [MAN, STF, JD] + PP: p.off()
    for o in CLD + CN + [TK.o, PL, BAG, STP, VD, GV]: o.location = HIDE
    if t < CUT[1]: return first(t, 7 * (1 - ease(t, -.25, .43)) if t < LAND else 0)
    if t < CUT[2]:
        g = ease(t, PAY, .45); STF.put((A1 - 2.0, .75, .75), t, 1, k=1.2, arm=1 if g > .9 else 0); MAN.put((A1 + 1.75, -.7, .5 * abs(math.sin((t - PAY) * 7)) if g > .9 else 0), t, 0, k=1.2, arm=1 if g > .9 else 0)
        z = 1.1 * math.sin(math.pi * g); TK.put(mix((A1 - .55, -.75, 1.4), (A1 + 1.25, -1.7, 2.95), g)[:2] + (1.4 + 1.75 * g + z,), t, .52, .08 * math.sin(t * 7)); BAG.location = mix((A1 + 1.0, -1.5, .1), (A1 - 2.3, -.7, 1.4), g)[:2] + (.1 + 1.3 * g + z * .6,); BAG.scale = (1.1,) * 3
        return [dict(cam=((A1, 0, 2.0), (A1, -13.4 + .9 * ease(t, CUT[1], 2), 3.6)), poly=FULL, bg=("dots", "FFE3A6", "FFC861"), anc=dict(tk=(A1 - 1.0, -.6, 2.8), bag=(A1 + 1.0, -1.5, 1.4), s=(A1 - 1.7, .75, 3.2)))]
    if t < CUT[3]:
        e = ease(t, SEAT - .05, .22); u, d = split(e, 1010); v = ease(t, CNT0 - .3, 1.2); a = t * 4.2 + 3 * v; GL.rotation_euler = (.2, 0, t * 1.2)
        PL.location = (A2 + 2.35 * math.cos(a), 2.35 * math.sin(a), .75 * math.sin(a + .8)); PL.scale = (.33,) * 3; PL.rotation_euler = (0, 0, a + math.pi); PF.set(t); MAN.put(PL.location + Vector((0, .1, .3)), t, 0, sit=True, k=.55, arm=1); clouds(t, A2, 5, 3)
        r = [dict(cam=((A2, 0, .1), (A2, -13.0 + .8 * e, 3.0)), poly=u, bg=("burst", "A5DCFF", "7CC6F7"), anc=dict(g=(A2, 0, 2.2)))]
        if e > .02:
            MAN2.put((A3, -.35, .72 + .05 * math.sin(t * 5)), t, 0, sit=True, k=1.15, hands=[(-.75, -.1, .7), (.8, -.35, .95)])
            r.append(dict(cam=((A3, 0, 1.25), (A3, -11.4, 2.5)), poly=d, bg=("speed",), anc=dict(m=(A3, -.5, 3.3))))
        else: MAN2.off()
        return r
    MAN2.off()
    if t < CUT[4]:
        e = ease(t, B3 - .05, .22); u, d = split(e, 1010); th = 1 - .3 * ease(t, CUT[3], 2.2)
        PL.location = (A4, 0, .1 + .12 * math.sin(t * 9)); PL.scale = (1.0 * th, 1, .9 * th); PL.rotation_euler = (0, .1 * math.sin(t * 5), -.35); PF.set(t, True); clouds(t, A4, 5, 4)
        for i, c in enumerate(CN): v = (t * .9 + i / 14) % 1; c.location = (A4 + (i * 5 % 14 / 6.5 - 1) * (.8 + 2.2 * v), -.6 - .6 * (i % 2), -.7 - 4.4 * v); c.rotation_euler = (0, 0, t * 6 + i)
        r = [dict(cam=((A4, 0, -.35 * (1 - e) - .3), (A4, -12.6, 1.2)), poly=u, bg=("speed", "B8C4EC", "FFFFFF", "8C9AD0"), anc=dict(p=(A4, 0, 1.8)))]
        if e > .02: STF.put((A5, 0, 0), t, 1, sad=True, k=1.35, hands=[(-.5, -.42, 1.62 + .04 * math.sin(t * 40)), (.5, -.42, 1.62 + .04 * math.sin(t * 40))], rot=.05 * math.sin(t * 30)); r.append(dict(cam=((A5, 0, .95), (A5, -11.4, 2.5)), poly=d, bg=("gloom",), anc=dict(s=(A5, 0, 3.1))))
        return r
    if t < CUT[5]:
        if t < STAMP - .3:
            g = ease(t, CUT[4], .7); STF.put((A6 + 1.65, -.4, 0), t, 1, k=1.2, hands=[(-.95, -.35, 1.25), (.56, -.1, .75)]); MAN.put((A6 - 3.8 + 2.15 * g, -.9, .3 * abs(math.sin(t * 9)) * (1 - g)), t, 0, k=1.2, sad=t > CUT[4] + 1.0); TK.put((A6 - 2.3 + 2.35 * g, -2.4, .05), t, .5, sad=t > CUT[4] + 1.0)
            return [dict(cam=((A6, 0, 1.75), (A6, -13.0 + .6 * g, 3.2)), poly=FULL, bg=("dots", "BFE0FF", "7FBCF5"), anc=dict(s=(A6 + 1.5, -.4, 3.1), m=(A6 - 1.4, -.9, 3.2)))]
        g = ease(t, STAMP - .28, .28); up = ease(t, STAMP + .12, .22); TK.put((A7, 0, 0), t, 1.4, sq=bounce(t, STAMP, .16), sad=True); STP.rotation_euler = (math.pi / 2 - .45, 0, .35); STP.scale = (1.0,) * 3; v = 1 - g + up; STP.location = (A7 + .1 + 4.5 * v, -.55 - 2.5 * v, 1.6 + 5 * v)
        if t >= STAMP: VD.location = (A7 - .1, -.62, 1.5); VD.rotation_euler = (0, .16, 0); VD.scale = (1.25,) * 3
        return [dict(cam=((A7, 0, 1.8 + shake(t, STAMP, .16)), (A7, -13.4, 3.0)), poly=FULL, bg=("burst", "FF9B8A", "FF6B5E"), anc=dict(tk=(A7, 0, 3.1)))]
    if t < CUT[6]:
        f = t > FIGHT; JD.put((A8, 1.7, 1.55), t, 3, k=1.15, hands=[(-.56, -.4, .75), (.85, -.6, .95)]); b = abs(math.sin((t - FIGHT) * 9)) if f else .5; GV.location = (A8 + 1.05, .7, 2.75 + .45 * b); GV.rotation_euler = (0, .9 - 1.0 * b, 0)
        MAN.put((A8 - 1.85, -1.1, .55), t, 0, k=1.15, sad=True, hands=[(-.6, -.2, .8), (.95 + .06 * math.sin(t * 40), -.4, 1.15)], rot=.12); STF.put((A8 + 1.85, -1.1, .55), t, 1, k=1.15, sad=True, hands=[(-.95 + .06 * math.sin(t * 37), -.4, 1.15), (.6, -.2, .8)] if f else None, rot=-.12)
        return [dict(cam=((A8, 0, 2.3 + (.03 * math.sin(t * 50) if f else 0)), (A8, -13.6 + .8 * ease(t, CUT[5], 1.5), 4.2)), poly=FULL, bg=("burst", "C9B8FF", "A48BF0"), anc=dict(m=(A8 - 1.85, -1.1, 3.1), s=(A8 + 1.85, -1.1, 3.1), j=(A8, 1.7, 4.4)))]
    if t < DROP:
        g = [back(t, CUT[6] + .1 + .1 * i, .4) if i < 3 else ease(t, CUT[6] + .3, max(.5, H6 - CUT[6] - .2)) for i in range(4)]
        for i, (b, x, h) in enumerate(zip(BARS, BX, BH)):
            z = max(.05, h * g[i]); b.scale.z = z; b.location.z = z / 2; p = PP[i] if i < 3 else MAN; p.put((A9 + x, -.05, z + (.35 * abs(math.sin(t * 8)) if i == 3 and t > H6 else 0)), t, (2, 4, 5, 0)[i], k=.78, arm=1 if i == 3 and t > H6 else 0)
        return [dict(cam=((A9, 0, 2.5), (A9, -14.4 + .6 * ease(t, H6, 1), 3.8)), poly=FULL, bg=("burst", "A5F0E0", "5AD6C0") if t < H6B else ("burst",), anc=dict(top=(A9 + 1.95, -.6, BH[3] * g[3] + 1.9), low=(A9 - 1.15, -.6, 2.7), base=(A9 + 1.95, -.6, .6)))]
    return first(t, .001 + 7 * ease(t, DROP, END - DROP))
MAN2 = Person(0); hat(MAN2)
run(update)
