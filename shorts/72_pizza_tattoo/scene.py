"""ピザのタトゥー：腕にロゴがペタッ → ロシアの店 → 箱の塔が1万枚 → 腕がどんどん → 5日で終了 → 381人 → 計算してから → また腕へ"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from comic_props import *
P = json.load(open(f"{W}/phrases.json")); at = lambda i, j, k=0: S[i] + P[i][j][0] + k
CH, CT, PE = "FFD23F", "D98A3D", "E8402A"
def logo(parent, loc, k):
    """架空の店のロゴ：丸にピザ1切れ"""
    e = empty(loc, parent); r = (math.pi / 2, 0, 0); cyl(.5, .07, (0, 0, 0), M("3A2BBF"), e, 0, r); cyl(.42, .09, (0, -.005, 0), W_, e, 0, r); prism([(0, -.3), (.27, .2), (-.27, .2)], .12, (0, 0, 0), M(CH), e, 0); box((.58, .14, .1), (0, 0, .22), M(CT), e, .03)
    for x, z in ((-.08, .07), (.09, .04), (0, -.1)): cyl(.055, .15, (x, 0, z), M(PE), e, 0, r, 14)
    e.scale = (k,) * 3; return e
class Slice:
    def __init__(s):
        s.o = empty(); prism([(0, 0), (1.05, 2.1), (-1.05, 2.1)], .3, (0, 0, 0), M(CH), s.o, .08); cyl(.24, 2.3, (0, 0, 2.2), M(CT), s.o, .1, (0, math.pi / 2, 0)); [cyl(.2, .36, (x, 0, z), M(PE), s.o, .02, (math.pi / 2, 0, 0), 24) for x, z in ((-.55, 1.72), (.58, 1.68), (0, .62))]
        s.f = Face(s.o, 0, -.2, 1.35, 1.25)
    def put(s, loc, t, k=1, rot=0, sad=False): s.o.location = loc; s.o.scale = (k,) * 3; s.o.rotation_euler = (0, rot, 0); s.f.set(t, sad)
    def off(s): s.o.location = HIDE
class Arm:
    """下からつき出す腕。原点は袖口"""
    def __init__(s, i):
        s.o = empty(); m = M(SKIN[i % 5]); cyl(.72, 1.6, (0, 0, -.4), M(CL[i % 6]), s.o, .1); cyl(.78, .24, (0, 0, .4), W_, s.o, .05); ball(.62, (0, 0, 1.5), m, s.o, (1, .9, 2.0), 28); cyl(.42, .9, (0, 0, 2.7), m, s.o, 0); ball(.68, (0, 0, 3.55), m, s.o, (1, .85, .95), 28)
        for j in range(4): ball(.2, (-.45 + j * .3, -.45, 3.72), m, s.o, (.85, 1.1, 1.7), 16)
        ball(.19, (.1, -.66, 3.32), m, s.o, (2.0, .9, .9), 16); s.l = logo(s.o, (0, -.6, 1.65), 1.0)
    def put(s, loc, k=1, rot=0, ink=1, sq=0): s.o.location = loc; s.o.scale = (k * (1 + sq * .5), k, k * (1 - sq)); s.o.rotation_euler = (0, rot, 0); s.l.scale = (max(.01, ink),) * 3
    def off(s): s.o.location = HIDE
def pbox(n, parent=None):
    out = []
    for i in range(n):
        e = empty(HIDE, parent); box((1.9, 1.7, .3), (0, 0, .16), M("FBF7EA"), e, .03); box((1.94, .08, .1), (0, -.84, .16), M(PE), e, 0); out.append(e)
    return out

SL = [Slice() for _ in range(6)]; AR = [Arm(i) for i in (0, 1, 2, 4, 3, 0, 2)]; BX = pbox(66); PP = [Person(i) for i in range(6)]; GV = Person(1, True); GV2 = Person(1, True)
SP = Splash(34, CH, .13)
SW = [ball(.09, HIDE, M("6FD0FF"), GV.b, (1, .6, 1.5)) for _ in range(5)]
floor(0, "FFF3DC"); floor(200, "F4F9FF"); floor(400, "FFF0C9"); floor(600, "FFE3EA"); floor(800, "E4F0FF"); floor(1000, "FFF3DC"); floor(1200, "DDE3F6")
def shop(x, y=1.0):
    box((5.0, 2.0, 4.0), (x, y, 2.0), M("FFE0B0"), bevel=.06); box((5.3, 2.3, .3), (x, y, 4.1), M(PE), bevel=.06); box((3.3, .2, 2.5), (x, y - 1.02, 1.25), M("5A3A2A"), bevel=.02); logo(empty((x, y - 1.1, 5.1)), (0, 0, 0), 1.9)
    for i in range(7): box((.72, 1.0, .16), (x - 2.16 + i * .72, y - 1.35, 3.2), M(PE if i % 2 == 0 else "FFFFFF"), bevel=.02).rotation_euler = (.5, 0, 0)
shop(200); shop(800)
for x, c, h in ((-3.6, "3A86FF", 3.8), (3.7, "2EC4B6", 4.6)):        # 玉ねぎ屋根の町なみ
    cyl(.9, h, (200 + x, 4.2, h / 2), M("FFC9B0"), bevel=.03); ball(1.15, (200 + x, 4.2, h + .7), M(c), None, (1, 1, 1.05), 32); prism([(-.35, 0), (.35, 0), (0, 1.3)], .5, (200 + x, 4.2, h + 1.6), M(c), None, .02); ball(.16, (200 + x, 4.2, h + 3.0), M("FFC400"))
SH = empty(HIDE); box((3.5, .16, 2.7), (0, 0, 1.35), M("AEB9CC"), SH, .03); [box((3.4, .1, .07), (0, -.08, .3 + i * .36), M("7C879B"), SH, 0) for i in range(7)]; box((2.9, .14, 1.0), (0, -.16, 1.45), W_, SH, .06); label("受付終了", .6, (0, -.26, 1.45), "E0262B", SH)
CAL = empty(HIDE); box((2.0, .25, 2.1), (0, 0, 0), W_, CAL, .08); box((2.0, .3, .55), (0, 0, .85), M(PE), CAL, .06); DN = [label(str(i + 1), 1.5, (0, -.17, -.25), "1A1420", CAL) for i in range(5)]
CAL2 = empty(HIDE); box((2.5, .4, 3.4), (0, 0, 1.7), M("3A4560"), CAL2, .15); box((2.1, .1, .8), (0, -.2, 2.8), M("CFF5D8"), CAL2, .04); [box((.48, .2, .42), ((i % 4 - 1.5) * .54, -.22, 1.95 - i // 4 * .54), M("FF7A00" if i % 4 == 3 else "FFFFFF"), CAL2, .05) for i in range(16)]; CF = [label(s, .5, (0, -.27, 2.8), "1A1420", CAL2) for s in ("?????", "OK!")]

CUT = [s - .12 for s in S]; INK = .32; FREE = at(0, 1); REAL = S[1] + P[1][1][0] + 1.0; HUN = at(2, 1); YRS = at(2, 2); ALOT = S[3] + P[3][1][0] + 1.35; DAY = at(4, 1); CLS = S[4] + P[4][1][0] + 1.1; NUM = S[5] + P[5][1][0] + 1.42; MAXQ = at(6, 1); DEC = S[6] + P[6][1][0] + 1.15; BREAK = END - .34
json.dump(dict(cut=CUT, ink=INK, free=FREE, real=REAL, hun=HUN, yrs=YRS, alot=ALOT, day=DAY, cls=CLS, num=NUM, maxq=MAXQ, dec=DEC, brk=BREAK), open(f"{W}/events.json", "w"))
def first(t, q, free):
    """冒頭の画：腕にロゴ → ピザが降る"""
    AR[0].put((-1.15, -.6, .2), 1.18, .06 * math.sin(t * 6), back(q, 0, .2) * 1.15 if q > 0 else .01, punch(q, 0, .12)); g = ease(t, free, .3)
    SL[0].put((1.55, -.5, .5 + .5 * abs(math.sin(t * 8)) * g), t, 1.05, .1 * math.sin(t * 9))
    for i, b in enumerate(BX[:22]):
        u = (t - free) * 1.4 - (i * .618 % 1) * .8; x = (i * 2.39 % 6.4) - 3.2; y = .9 + (i % 4) * .6
        b.location = (x, y, max(.3 * (i // 8), 9 - 9 * u)) if u > 0 else HIDE; b.scale = (.8,) * 3; b.rotation_euler = (0, 0, i)
def update(t):
    for p in SL + AR + PP + [GV, GV2, SP]: p.off()
    for o in BX + SW + [SH, CAL, CAL2]: o.location = HIDE
    if t < CUT[1]:
        first(t, t - INK, FREE); z = .7 * ease(t, INK, .2) + .5 * ease(t, FREE, .3); return [dict(cam=((0, 0, 2.15 + shake(t, INK + .05, .16) + shake(t, FREE)), (0, -13.9 + z, 3.9)), poly=FULL, bg=("burst",), anc=dict(l=(-1.15, -1, 2.0)))]
    if t < CUT[2]:
        x = 200; GV.put((x - 1.3, -1.6, 0), t, 1, k=1.45, arm=1 if t > REAL else None); SL[1].put((x + 1.5, -1.5, 0), t, .95, .12 * math.sin(t * 7))
        return [dict(cam=((x, 0, 2.6), (x, -14.6 + 1.3 * ease(t, REAL - .1, .25), 3.9)), poly=FULL, bg=("dots", "CFE6FF", "8DBDF0"), anc=dict(gv=(x - 1.3, -1.8, 3.2)))]
    if t < CUT[3]:
        x = 400; n = .3 * ease(t, CUT[2], .6) + .7 * ease(t, HUN, .8); h = 0
        for i, b in enumerate(BX[:45]):
            c, r = i % 3, i // 3; a = cl(n * 1.25 - r / 15); k = back(a, 0, .12) if a > 0 else 0; b.location = (x + (c - 1) * 2.05 + .08 * math.sin(r * 2.1 + c), .4 + .1 * math.cos(r * 1.7), r * .47 + 5 * (1 - min(1, k))) if a > 0 else HIDE; b.scale = (1, 1, 1.5); b.rotation_euler = (0, .01 * math.sin(t * 9 + r), .08 * math.sin(r * 3.1 + c))
        GV.put((x - 1.5, -1.7, 0), t, 1, k=1.3, sad=t > HUN, arm=1 if t > YRS else None); SL[2].put((x + 1.4, -1.7, 0), t, .95, .1 * math.sin(t * 8)); q = ease(t, HUN, .6)
        return [dict(cam=((x, 0, 2.3 + .5 * q + shake(t, YRS, .18)), (x, -12.8 - 1.6 * q, 3.6)), poly=FULL, bg=("dots", "FFE3A6", "FFC861") if t < YRS else ("burst",))]
    if t < CUT[4]:
        x = 600; T0 = [CUT[3] + .1 + i * .3 for i in range(7)]; XY = ((0, -1.9, 1.15), (-1.95, -1.2, 1.1), (1.95, -1.2, 1.1), (-1.0, .2, 1.3), (1.05, .2, 1.3), (-2.7, 1.2, 1.4), (2.7, 1.2, 1.4))
        for i, a in enumerate(AR):
            k = back(t, T0[i], .25) if t > T0[i] else 0; X, y, s = XY[i]; a.put((x + X, y, -4.5 * (1 - k) + .1 + .12 * math.sin(t * 9 + i) + .25 * i / 6), s, .07 * math.sin(t * 8 + i * 2), 1, punch(t, T0[i] + .15, .08)) if k > 0 else None
        return [dict(cam=((x, 0, 2.3 + sum(shake(t, q + .1, .05) for q in T0)), (x, -13.8 + .9 * ease(t, ALOT, .2), 4.0)), poly=FULL, bg=("burst", "FFC2D1", "FF9DB5") if t < ALOT else ("burst",))]
    if t < CUT[5]:
        x = 800; s = ease(t, CLS, .16); d = min(4, int(max(0, t - DAY + .1) / .2)); CAL.location = (x, -1.9, 5.75) if t < CLS + .05 else HIDE; CAL.scale = (1.1,) * 3; CAL.rotation_euler = (0, .12 * math.sin(t * 30) * (d < 4), 0)
        [o.__setattr__("location", (0, -.17, -.25) if i == d else HIDE) for i, o in enumerate(DN)]
        SH.location = (x, -.3, 3.0 * (1 - s)) if s > 0 else HIDE; GV.put((x + (0 if t < CLS else -2.25), -1.5, 0), t, 1, sad=True, k=1.35, arm=1, rot=.08 * math.sin(t * 20))
        for i, b in enumerate(SW): u = (t * 1.5 + i * .37) % 1; b.location = ((-1, 1)[i % 2] * (.55 + .3 * u), -.5, 1.9 - .5 * u)
        for i, p in enumerate(PP[:2]): p.put((x + (1.6, 2.7)[i] + .5 * (t > CLS), -1.7, 0), t, i, sad=t > CLS, k=1.1)
        return [dict(cam=((x, 0, 2.5 + shake(t, CLS + .12, .2)), (x, -14.2 + 1.2 * ease(t, CLS, .2), 3.9)), poly=FULL, bg=("speed",) if t < CLS else ("gloom",))]
    if t < CUT[6]:
        x = 1000; up = t > NUM
        for i, p in enumerate(PP):
            r = i // 3; j = (.5 if up else .12) * abs(math.sin(t * 8 + i)); X, y = x + (i % 3 - 1) * 2.05 + (0 if r == 0 else .0), -1.9 + r * 2.3; z = j + r * 1.9
            p.put((X, y, z), t, i, arm=1 if r else None, k=1.2, hands=None if r else [(-.42, -.75, .95), (.42, -.75, .95)]); SL[i].put((X + .6 * (-1, 1, 1)[i % 3], y - .1, z + 2.45) if r else (X, y - 1.0, z + .25), t, .5, .25 * math.sin(t * 9 + i) * r)
        box_ = BX[0]; [b.__setattr__("location", (x + (i % 3 - 1) * 2.05, .6, .04 + .33 * (i // 3))) or b.__setattr__("scale", (1.05,) * 3) or b.__setattr__("rotation_euler", (0, 0, 0)) for i, b in enumerate(BX[:12])]
        if up: SP.put(t, NUM, (x, -.5, 5.0), 6, 7, rep=False)
        return [dict(cam=((x, 0, 2.3 + shake(t, NUM, .16)), (x, -13.8 + .9 * ease(t, NUM, .2), 4.0)), poly=FULL, bg=("dots",) if not up else ("burst",))]
    if t < BREAK:
        x = 1200; ok = t > DEC; GV.put((x - 1.45, -.8, 0), t, 1, sad=not ok, k=1.6, arm=1 if ok else None, rot=0 if ok else .04 * math.sin(t * 40)); CAL2.location = (x + 1.45, -.5, .1 * abs(math.sin(t * 7)) * ok); CAL2.scale = (1.1,) * 3
        [o.__setattr__("location", (0, -.27, 2.8) if i == ok else HIDE) for i, o in enumerate(CF)]
        if not ok:
            for i, b in enumerate(SW): u = (t * 1.5 + i * .37) % 1; b.location = ((-1, 1)[i % 2] * (.55 + .3 * u), -.5, 1.9 - .5 * u)
        return [dict(cam=((x, 0, 2.1 + shake(t, DEC)), (x, -13.6 + .8 * ease(t, DEC, .2), 3.7)), poly=FULL, bg=("gloom", "B7C3EE", "6A78BC") if not ok else ("burst", "A5F0E0", "5AD6C0"))]
    first(t, -1, 99); return [dict(cam=((0, 0, 2.15), (0, -13.9, 3.9)), poly=FULL, bg=("burst",))]
run(update)
