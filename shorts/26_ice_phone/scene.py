"""赤い電話：鳴り響く電話 → アイス専用ダイヤル → 銀のお盆で全力疾走 → 元アパートの小さなホテル → 口コミで高級ホテルに勝つ → 一瞬の価値 → また電話が鳴る"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from comic_props import *
W_, RED, DR_ = M("FFFFFF"), M("FF2E3F"), M("B3122A")

class Phone:
    """赤い電話のキャラ。lift=1 で受話器が外れる"""
    def __init__(s):
        s.o = empty(HIDE); s.b = empty((0, 0, 0), s.o); prism([(-1.25, 0), (1.25, 0), (.8, 1.35), (-.8, 1.35)], 1.2, (0, 0, 0), RED, s.b, .14)
        cyl(.5, .14, (0, -.66, .62), W_, s.b, rot=(math.pi / 2, 0, 0)); s.f = Face(s.b, 0, -.76, .66, 1.35); [box((.2, .3, .3), (q * .55, 0, 1.45), DR_, s.b) for q in (-1, 1)]
        s.r = empty((0, 0, 1.72), s.o); box((2.2, .36, .3), (0, 0, .1), RED, s.r, .12); [cyl(.34, .4, (q * .98, 0, -.08), RED, s.r, .1) for q in (-1, 1)]
    def put(s, loc, t, k=1, ring_=0, hand=None, sq=0):
        j = ring_ * math.sin(t * 60); s.o.location = loc; s.o.scale = (k * (1 + sq * .5), k, k * (1 - sq)); s.o.rotation_euler = (0, .07 * j, 0); s.f.set(t)
        s.r.location, s.r.rotation_euler = ((0, 0, 1.72 + .28 * abs(j)), (0, .16 * j, 0)) if hand is None else (hand[:3], (0, hand[3], 0))
class Pop:
    """アイスキャンディーのキャラ"""
    def __init__(s, col, face=True):
        s.o = empty(HIDE); c = M(col); box((.95, .42, 1.0), (0, 0, .95), c, s.o, .1); cyl(.475, .42, (0, 0, 1.42), c, s.o, .08, (math.pi / 2, 0, 0), 32); box((.2, .12, .6), (0, 0, .22), M("E3B778"), s.o, .04)
        [box((.09, .04, .5), (q * .3, -.22, 1.02 + .3), M("FFFFFF"), s.o, .02) for q in (-1,)]; s.f = Face(s.o, 0, -.23, 1.0, 1.15) if face else None
    def put(s, loc, t, k=1, rot=0, sq=0):
        s.o.location = loc; s.o.scale = (k * (1 + sq * .5), k, k * (1 - sq)); s.o.rotation_euler = (0, rot, 0); s.f and s.f.set(t)
def hotel(x, w, h, c, lux=False):
    e = empty((x, 0, 0)); box((w, 1.6, h), (0, 0, h / 2), M(c), e, .05)
    n, m = (3, int(h / .9)) if lux else (4, 2)
    for i in range(n):
        for j in range(m):
            z = (.75 + j * .85) if lux else (.62 + j * 1.15); X_ = (i - (n - 1) / 2) * w / n
            if not lux and j == 0 and i in (1, 2): continue
            box((w / n * .55, .1, .5), (X_, -.8, z), M("BFEFFF" if not lux else "FFF3B0"), e, .02)
    if lux: box((w * 1.12, 1.8, .22), (0, 0, h), M("FFD23F"), e, .05); prism([(-.4, 0), (.4, 0), (0, .9)], .3, (0, 0, h + .1), M("FFD23F"), e)
    else: box((w * 1.08, 1.9, .2), (0, 0, h + .05), M("E8590C"), e, .05); box((w * 1.02, .5, .1), (0, -1.0, 1.28), M("FFFFFF"), e, .02); box((1.1, .1, 1.05), (0, -.82, .52), M("8B5A2B"), e, .04)
    f = Face(e, 0, -.92 if lux else -.95, h * .55 if lux else 1.78, 1.9 if not lux else 2.0); return e, f
def star(loc, m, par=None, r=.42): return prism([(r * (1 if i % 2 == 0 else .45) * math.sin(i * math.pi / 5), r * (1 if i % 2 == 0 else .45) * math.cos(i * math.pi / 5)) for i in range(10)][::-1], .16, loc, m, par, .03)
def gloves(p): [setattr(h, "scale", (1.25,) * 3) or h.data.materials.__setitem__(0, W_) for h in p.h]; return p
class Tray:
    def __init__(s): s.o = empty(HIDE); cyl(1.05, .08, (0, 0, 0), M("DDE5F0"), s.o); ring(1.05, .06, (0, 0, .04), M("9FB0C8"), s.o, (0, 0, 0))

PH = Phone(); TR = Tray(); PS = [Pop(c) for c in ("FF4D6D", "FF9F1C", "8338EC")]; BP = Pop("FF4D6D"); BP2 = Pop("FF9F1C"); MINI = [Pop(c, False) for c in ("FF4D6D", "FF9F1C", "8338EC", "2EC4B6", "FF7BAC", "FFD23F") * 2]
ME = Person(3); C2 = Person(0); C3 = Person(2); C4 = Person(1); ST = gloves(Person(0, "D62839")); DC = Person(1, True); HE = Hearts(); ST_ = [star(HIDE, M("FFC21F")) for _ in range(5)]; DR = drops(6, M("5CC8FF"))
hide(PH.o, TR.o, BP.o, BP2.o, ME, C2, C3, C4, ST, DC, *[p.o for p in PS + MINI], *ST_)
def pool(x):
    floor(x, "FFF1D0"); box((18, 5, .12), (x, 4.6, .06), M("FFFFFF"), bevel=0); box((17, 4.4, .06), (x, 4.6, .13), M("35C5F0"), bevel=0); [box((1.6, .12, .02), (x + dx, y, .18), M("B8F1FF"), bevel=0) for dx, y in ((-2.6, 3.4), (1.2, 3.9), (3.0, 3.1), (-.6, 4.8), (-3.6, 5.4), (2.4, 5.6))]
def ring_float(x, y): ring(.62, .24, (x, y, .3), M("FF7BAC"), None, (0, 0, 0))
ST.g.location = (0, 0, -90)                          # 接客なので眼鏡なし
pool(0); ring_float(-2.6, 3.8); cyl(.95, 1.5, (.55, 0, .75), W_, bevel=.06); cyl(1.15, .16, (.55, 0, 1.55), M("35C5F0"), bevel=.05)
A1 = 200; floor(A1, "FFE1EC"); box((4.8, 1.2, 1.3), (A1, -1.2, .65), M("FF7BAC"), bevel=.08); box((5.1, 1.45, .16), (A1, -1.2, 1.36), W_, bevel=.05); box((9, .3, 7), (A1, 2.2, 3.5), M("FFF6DC"), bevel=0)
HS = empty((A1, 0, 0)); box((1.5, .3, .24), (0, 0, 0), RED, HS, .1); [cyl(.24, .3, (q * .68, 0, -.08), RED, HS, .08) for q in (-1, 1)]
A2 = 400; pool(A2); A2b = 440; pool(A2b)
A3 = 600; floor(A3, "FFE9C9"); HO, HF = hotel(A3, 3.3, 2.5, "FFD93B"); LX, LF = hotel(A3 - 2.9, 2.0, 7.2, "6C7BB5", True); LY, LG = hotel(A3 + 2.9, 2.0, 6.2, "8E6FBF", True)
A4 = 800; floor(A4, "FFF0C9"); H4, H4F = hotel(A4 + 1.35, 3.3, 2.5, "FFD93B"); L4, L4F = hotel(A4 - 1.6, 2.0, 4.2, "6C7BB5", True); H4.scale = (.72,) * 3; L4.scale = (.8,) * 3; BA = box((2.6, 1.7, 1), (A4 + 1.35, 0, .5), M("FF5A5F"), bevel=0); BB = box((2.0, 1.7, 1), (A4 - 1.6, 0, .5), M("AEB9CC"), bevel=0)
A5 = 1000; floor(A5, "E1E6F7"); H5, H5F = hotel(A5 + 1.0, 3.3, 2.5, "FFD93B"); H5.scale = (.85,) * 3; A5b = 1040; pool(A5b)
MG = empty(HIDE); ring(.5, .09, (0, 0, .75), M("3A3348"), MG); cyl(.07, .7, (0, 0, -.05), M("8B5A2B"), MG); hide(MG)
A6 = 1200; pool(A6)

PICK = at(0, 1.05, 1.1); FREE = at(2, 2, 3); B4 = at(4, 1.25, 1.35); B5 = at(5, 2, 1) - .03; H6 = at(6, 1, 1) + .1; BRK = END - .45; R3 = at(3, 1, 1)
events(pick=PICK, free=FREE, b4=B4, b5=B5, h6=H6, brk=BRK, r3=R3)
CAM0 = ((0, 0, 2.55), (0, -13.6, 4.3))
def update(t):
    clear()
    if t < CUT[1] or t >= BRK:
        q = t - PICK; p = 0 <= q < 9 and t < CUT[1]; u = ease(t, PICK, .22) if p else 0
        j = 1 if (t * 1.0) % 1 < .8 else .15
        if p: PH.put((.55, 0, 1.63), t, 1.15, 0, (-1.55 * u + 0, -.3 * u, 1.72 + .95 * u, 1.35 * u), damp(q, .14))
        else: PH.put((.55, 0, 1.63 + .12 * abs(math.sin(t * 30)) * j), t, 1.15, j)
        g = ease(t, PICK - .35, .35) if t < CUT[1] else 0; ME.put((-1.95 + .15 * g, -.9, 0), t, 3, k=1.18, hands=[(-.6, -.2, .8), (.62 + .1 * g, -.35, .8 + 1.15 * g)] if g > 0 else None, sq=damp(q, .1) if p else 0)
        if p:
            for i, o in enumerate(MINI[:8]):                                # 受話器を取った瞬間にアイスが飛び出す
                a = math.pi * (i + .5) / 8; v = q - .08
                if v > 0: o.put((.55 + math.cos(a) * 3.0 * min(v, .75) * 1.15, .4, 2.9 + math.sin(a) * 3.0 * min(v, .75) * 1.15 + .08 * math.sin(t * 7 + i)), t, .75 * min(1, v * 6), math.pi / 2 - a)
        z = 1.0 * ease(t, .1, 2.4) if t < CUT[1] else 0
        return [dict(cam=((0, 0, 2.55 + (shake(q) if p else 0)), (0, -13.6 + z, 4.3)), poly=FULL, bg=("burst",) if p else ("burst", "8FE3FF", "4FC9F5"), anc=dict(ph=(.55, -.5, 4.1), me=(-1.9, -.9, 2.7)))]
    if t < CUT[2]:
        ST.put((A1, .1, .55 + .05 * abs(math.sin(t * 9))), t, 0, k=1.3, hands=[(-.62, -.35, 1.35), (.7, -.4, 1.75 + .1 * math.sin(t * 15))], sq=damp(t - CUT[1], .14)); HS.location = (A1 - .82, -.42, 2.42); HS.rotation_euler = (0, 1.25, 0)
        for i, o in enumerate(PS): o.put((A1 + (-1.65, 1.35, 2.1)[i], -1.3 - .1 * i, 1.42 + .25 * abs(math.sin(t * 7 + i))), t, .85, .1 * math.sin(t * 6 + i))
        return [dict(cam=((A1, 0, 2.35), (A1, -12.4 + .8 * ease(t, CUT[1], 1.5), 3.3)), poly=FULL, bg=("dots",), anc=dict(st=(A1 + .1, -.4, 3.5)))]
    if t < CUT[3]:
        e = ease(t, FREE - .08, .2); u, d = split(e, 900); r_ = t * 15; q = t - CUT[2]; x = A2 - 5.0 + 5.2 * ease(t, CUT[2] - .1, .7); jn = .28 * abs(math.sin(r_ * .7))
        ST.put((x, -.7, jn), t, 0, k=1.3, rot=.12, hands=[(-.75, .1, .7 + .3 * math.sin(r_)), (.5, -.4, 1.95)]); [setattr(f, "location", (s_ * .22 + .3 * math.sin(r_ * .7 + s_ * 1.57), -.05, .12 + .16 * max(0, math.cos(r_ * .7 + s_ * 1.57)))) for s_, f in zip((-1, 1), ST.ft)]
        TR.o.location = (x + .98, -1.2, 2.85 + jn); TR.o.rotation_euler = (0, .08 * math.sin(t * 9), 0)
        for i, o in enumerate(PS): o.put((x + .98 + (i - 1) * .62, -1.25 - .1 * (i % 2), 2.9 + jn + .12 * abs(math.sin(t * 12 + i))), t, .72, (i - 1) * .12 + .08 * math.sin(t * 9))
        r = [dict(cam=((A2 + .1, 0, 2.2), (A2 + .1, -12.8, 3.2)), poly=u, bg=("speed",), anc=dict(st=(x, -.7, 3.4), tr=(x + .98, -1.2, 4.2)))]
        if e > .02:
            v = t - FREE; ME.put((A2b - 1.25, -.6, .5 * abs(math.sin(v * 7))), t, 3, k=1.15, arm=1, sq=damp(v, .1)); BP.put((A2b + 1.15, -.7, .15 + .2 * abs(math.sin(v * 7 + 1))), t, 1.45, .1 * math.sin(t * 9), damp(v, .16)); HE.put(t, FREE - .4, (A2b, -.2, 1.2), 2.6, 2.4)
            r.append(dict(cam=((A2b, 0, 1.55), (A2b, -11.8, 2.8)), poly=d, bg=("burst",), anc=dict(me=(A2b - 1.25, -.6, 2.7))))
        return r
    if t < CUT[4]:
        q = t - CUT[3]; g = back(t, CUT[3] + .05, .4); HO.scale = (1, 1, max(.05, g)); HF.set(t); LF.set(t, False, 1); LG.set(t, False, 2); LX.rotation_euler = (0, .03 * math.sin(t * 3), 0); LY.rotation_euler = (0, -.03 * math.sin(t * 3), 0)
        z = ease(t, CUT[3] + .2, 1.6); return [dict(cam=((A3, 0, 3.3 - 1.0 * z), (A3, -17.5 + 3.2 * z, 4.4)), poly=FULL, bg=("dots", "FFE3A6", "FFC861"), anc=dict(ho=(A3, -1, 2.9), l=(A3 - 2.7, -1, 5.2)))]
    if t < CUT[5]:
        g = back(t, B4 - .05, .45) if t > B4 - .05 else 0; a, b = .5 + 2.3 * g, .5 + .15 * ease(t, CUT[4], .4)
        for o, h, x in ((BA, a, H4), (BB, b, L4)): o.scale.z = h; o.location.z = h / 2; x.location.z = h + (.25 * abs(math.sin((t - B4) * 7)) if x is H4 and t > B4 + .4 else 0)
        H4F.set(t); L4F.set(t, t > B4)
        for i, s_ in enumerate(ST_):
            k = back(t, B4 + .1 + i * .12, .25)
            if t > B4 + .1 + i * .12: s_.location = (A4 + 1.35 + (i - 2) * .55, -1.0, a + 2.55 + .12 * math.sin(t * 8 + i) - .1 * abs(i - 2)); s_.scale = (max(.01, k) * .75,) * 3
        if t > B4: sweat(DR, t, (A4 - 1.6, -1.2, b + 3.0), 1.3)
        return [dict(cam=((A4, 0, 2.5 + shake(t - B4)), (A4, -14.0 + .6 * ease(t, CUT[4], 2), 4.0)), poly=FULL, bg=("burst", "A5DCFF", "7CC6F7") if t < B4 else ("burst",), anc=dict(h=(A4 + 1.35, -1, a * .45), l=(A4 - 1.6, -1, .3), lt=(A4 - 1.6, -.8, 4.6)))]
    if t < CUT[6]:
        e = ease(t, B5 - .05, .22); u, d = split(e, 860); DC.put((A5 - 1.7, -1.1, 0), t, 1, k=1.12, hands=[(-.6, -.3, .8), (.66, -.6, 1.1)]); MG.location = (A5 - .95, -1.85, 1.3 + .08 * math.sin(t * 6)); MG.rotation_euler = (0, .35 + .1 * math.sin(t * 5), 0); H5F.set(t, True)
        r = [dict(cam=((A5, 0, 1.75), (A5, -12.0, 2.9)), poly=u, bg=("gloom", "AEB9DC", "7380B0"), anc=dict(h=(A5 + 1.0, -1, 1.2), dc=(A5 - 1.7, -1.1, 2.7)))]
        if e > .02:
            v = t - B5; ME.put((A5b - 1.45, -.6, .4 * abs(math.sin(v * 7))), t, 3, k=1.12, arm=1); C3.put((A5b + 1.9, -.2, .4 * abs(math.sin(v * 7 + 1))), t, 2, k=1.05, arm=1); BP.put((A5b + .3, -.9, .1), t, 1.7, .1 * math.sin(t * 8), damp(v, .16)); HE.put(t, B5 - .5, (A5b, 0, 1.4), 2.8, 2.4)
            r.append(dict(cam=((A5b, 0, 1.6), (A5b, -12.2, 2.8)), poly=d, bg=("burst", "FFC2D1", "FF9DB5"), anc=dict(p=(A5b + .3, -1, 3.0))))
        return r
    q = t - H6; w = t > H6
    BP2.put((A6, -.4, .1 + (.3 * abs(math.sin(q * 7)) if w else 0)), t, 1.75, .07 * math.sin(t * 8), damp(t - CUT[6], .16))
    for p, x, y, f in ((ME, -2.0, -1.0, 3), (C2, 2.05, -1.0, 0), (C3, -1.5, 1.0, 2), (C4, 1.7, 1.0, 1)): p.put((A6 + x, y, (.35 * abs(math.sin(t * 8 + f)) if w else 0)), t, f, arm=1 if w else 0, k=1.05)
    if w:
        HE.put(t, H6 - .3, (A6, .4, 2.6), 3.2, 3.0)
    return [dict(cam=((A6, 0, 2.35 + (shake(q) if w else 0)), (A6, -13.8 + .8 * ease(t, CUT[6], 2), 3.9)), poly=FULL, bg=("burst",) if w else ("burst", "8FE3FF", "4FC9F5"), anc=dict(a=(A6 - 2.0, -1, 2.6), b=(A6 + 2.05, -1, 2.6), p=(A6, -.6, 3.4)))]
run(update)
