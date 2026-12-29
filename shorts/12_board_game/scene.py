"""独り占めゲームの皮肉：盤の王様 → 1904年の女性 → 独り占めの怖さ → 旗がひっくり返る → 大ヒット → 500ドル → 契約 → また盤へ（盤とコマは架空のデザイン）"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from comic_props import *
W_, INK = M("FFFFFF"), M("1A1420"); COLS = ("FF5A5F", "FFB400", "2EC4B6", "3A86FF", "8338EC", "FF7BAC")
def board(n=6, s=.95):
    e = empty(); w = n * s; box((w + .3, w + .3, .3), (0, 0, .15), M("2F9E77"), e, .06); box((w, w, .04), (0, 0, .31), M("CFF3DF"), e, 0)
    k = 0
    for i in range(n):
        for j in range(n):
            if i in (0, n - 1) or j in (0, n - 1): box((s * .92, s * .92, .08), ((i - (n - 1) / 2) * s, (j - (n - 1) / 2) * s, .34), M(COLS[k % 6]), e, .02); k += 1
    return e
def house(c="FF5A5F", k=1):
    e = empty(); e.scale = (k,) * 3; box((.7, .7, .55), (0, 0, .28), W_, e, .03); prism([(-.5, 0), (.5, 0), (0, .48)], .85, (0, 0, .54), M(c), e, .03); box((.18, .05, .3), (0, -.36, .16), M("7A4226"), e, 0); return e
class Pawn:
    def __init__(s, c, boss=False):
        s.o = empty(); m = M(c); cyl(.62, .22, (0, 0, .11), m, s.o, .06)
        o = cyl(.5, 1.0, (0, 0, .7), m, s.o, 0)
        for v in o.data.vertices:
            if v.co.z > 0: v.co.x *= .5; v.co.y *= .5
        ball(.55, (0, 0, 1.5), m, s.o, seg=32); s.f = Face(s.o, 0, -.53, 1.5, 1.1); s.t = [ball(.075, HIDE, M("7FE0FF"), s.o, (1, .6, 1.5), 12) for _ in range(4)]
        if boss: crown(s.o, (0, 0, 1.95), 1.0)
    def put(s, loc, t, k=1, sad=False, cry=False, sq=0, rot=0, ph=0):
        s.o.location = loc; s.o.scale = (k * (1 + sq * .6), k * (1 + sq * .6), k * (1 - sq)); s.o.rotation_euler = (0, rot, 0); s.f.set(t, sad, ph)
        for i, b in enumerate(s.t): u = (t * 1.3 + i * .5) % 1; q = -1 if i % 2 else 1; b.location = (q * (.28 + .2 * u), -.6, 1.4 - .5 * u + .2 * math.sin(math.pi * u)) if cry else HIDE
    def off(s): s.o.location = HIDE

BD = board(); HS = [house(COLS[i % 6]) for i in range(8)]; KING = Pawn("FFC928", True); PW = [Pawn(c) for c in ("FF5A5F", "3A86FF", "2EC4B6")]; WM = Person(5); MN = Person(3); STF = Person(1, True); BL = [bill(k=1.0) for _ in range(34)]
floor(0, "FFE7C2")
A1 = 200; floor(A1, "F6E9D2"); box((4.8, 1.6, 1.15), (A1, -.7, .57), M("9C5A2E"), bevel=.08); box((5.1, 1.8, .16), (A1, -.7, 1.2), M("C98A4E"), bevel=.04)
CT = empty(); box((1.9, .08, 2.4), (0, 0, 0), W_, CT, .03); box((1.65, .1, .3), (0, 0, .85), M("FFD98A"), CT, .02); [box((1.4, .1, .07), (0, 0, .45 - .22 * i), M("B9C2CF"), CT, 0) for i in range(4)]; cyl(.4, .12, (.4, -.02, -.75), M("E0201B"), CT, rot=(math.pi / 2, 0, 0)); cyl(.28, .16, (.4, -.02, -.75), M("FF8A80"), CT, rot=(math.pi / 2, 0, 0))
B1 = board(6, .3); 
A2 = 400; floor(A2, "B9B4DB"); B2_ = board(6, 1.1); B2_.location = (A2, .6, 0)
A3 = 600; floor(A3, "FFF0C9")
def card(c):
    e = empty(); box((2.75, .25, 3.0), (0, 0, 1.6), M(c), e, .14); box((2.45, .3, 2.7), (0, 0, 1.6), W_, e, .08)
    return e
CG, CR = card("1FAE5B"), card("E0342F")     # 文字は direct.py で書く
A4 = 800; floor(A4, "E4F0FF"); GB = empty(); box((1.6, 1.1, .5), (0, 0, .25), M("2F9E77"), GB, .05); box((1.3, 1.14, .24), (0, 0, .25), M("FFD23F"), GB, .02)
def gbox(i): e = empty(); box((1.55, 1.1, .55), (0, 0, .28), M(COLS[i % 6]), e, .05); box((1.2, 1.14, .26), (0, 0, .28), W_, e, .02); return e
BXS = [gbox(i) for i in range(20)]; A5 = 1000; floor(A5, "FFF3DC")
A6 = 1200; floor(A6, "FFF0C9"); A7 = 1400; floor(A7, "C6CCE6")
A8 = 1600; floor(A8, "E8F7EF"); PG = empty((A8 + .75, .4, 0)); box((3.3, .14, 4.2), (0, 0, 2.2), W_, PG, .05); box((2.8, .18, .42), (0, 0, 3.75), M("3A86FF"), PG, .03); [box((2.6, .18, .09), (0, 0, 3.1 - .3 * i), M("B9C2CF"), PG, 0) for i in range(5)]; box((2.6, .18, .05), (0, 0, .85), INK, PG, 0)
SG = [ball(.075, HIDE, M("2447C9"), None, seg=10) for _ in range(60)]; PEN = empty(); cyl(.13, 1.7, (0, 0, 1.15), M("8338EC"), PEN, .03); bpy.ops.mesh.primitive_cone_add(radius1=.03, radius2=.13, depth=.34, location=(0, 0, .15)); fin(bpy.context.object, M("FFD23F"), PEN)
IDEA = empty(); ball(.85, (0, 0, 1.75), M("FFE14A"), IDEA, seg=36); cyl(.42, .5, (0, 0, .85), M("AEB9CC"), IDEA, .06); cyl(.3, .2, (0, 0, .5), M("7C879B"), IDEA); IF = Face(IDEA, 0, -.84, 1.75, 1.5); IFT = [ball(.17, (q * .3, -.05, .1), M("2A2438"), IDEA, (1, 1.4, .8)) for q in (-1, 1)]

LAND = .18; IRONY = tm(0, 2.0, 2.0); PAT = tm(1, 1.0, .75); FEAR = tm(2, 1.0, .5); TURN = tm(3, 2.0, .4); HIT = tm(4, 1.0, 1.0); BILL = tm(5, 2.0, 1.45); SIGN = tm(6, 1.0, .52); DROP = END - .28
events(land=LAND, irony=IRONY, pat=PAT, fear=FEAR, turn=TURN, hit=HIT, bill=BILL, sign=SIGN, drop=DROP)
def first(t, dz=0):
    BD.location = (0, 0, 0); BD.scale = (1,) * 3; j = .35 * abs(math.sin((t - LAND) * 6)) if dz == 0 else 0
    for i, h in enumerate(HS): q = back(t, .35 + i * .07, .25) if dz == 0 else 0; h.location = ((-1.9, -.95, 0, .95, 1.9, -1.9, 1.9, 0)[i], (2.35, 2.35, 2.35, 2.35, 2.35, 1.4, 1.4, 1.4)[i], .36) if q > .02 else HIDE; h.scale = (max(.02, 1.15 * q),) * 3
    KING.put((0, .2, .36 + dz + j), t, 1.55, sq=bounce(t, LAND))
    for i, p in enumerate(PW): p.put(((-2.2, 0, 2.2)[i], -2.35 - .3 * (i == 1), .36), t, .85, sad=t > .3 and dz == 0, cry=t > .9 and dz == 0, rot=.08 * math.sin(t * 14 + i) if t > LAND else 0, ph=i)
    for i in range(10): v = (t * .55 + i / 10) % 1; BL[i].location = ((i * 7 % 10 / 4.5 - 1) * 3.4, 1.2 - i % 3, 6.8 - 7.0 * v); BL[i].rotation_euler = (t * 2 + i, .4 * math.sin(t * 3 + i), i); BL[i].scale = (.7,) * 3
    return [dict(cam=((0, 0, 1.55 + shake(t, LAND, .14)), (0, -13.6 + .6 * (ease(t, 0, 3) if dz == 0 else 0), 7.2)), poly=FULL, bg=("burst",) if t < IRONY or dz else ("burst", "C9B8FF", "A48BF0"), anc=dict(k=(0, 0, 4.4), p=(2.2, -2.35, 2.0), m=(0, -2.6, 2.0)))]
def update(t):
    for p in [KING, WM, MN, STF] + PW: p.off()
    for o in HS + BL + BXS + SG + [BD, CT, B1, CG, CR, GB, PEN, IDEA]: o.location = HIDE
    if t < CUT[1]: return first(t, 7 * (1 - ease(t, -.25, .43)) if t < LAND else 0)
    if t < CUT[2]:
        g = back(t, PAT, .35); WM.put((A1 + .3 - .5 * cl(g), .5, .75), t, 5, k=1.35, arm=1 if t < PAT else 0, up=0); B1.location = (A1 - 1.6, -.95, 1.28); B1.rotation_euler = (.35, 0, 0)
        if g > .02: CT.location = (A1 + 1.75, -.6, 2.55); CT.scale = (max(.02, 1.05 * g),) * 3; CT.rotation_euler = (0, .05 * math.sin(t * 5), 0)
        return [dict(cam=((A1, 0, 1.95), (A1, -14.0 + .7 * ease(t, CUT[1], 2), 4.0)), poly=FULL, bg=("dots", "FFE3A6", "FFC861"), anc=dict(w=(A1 - .2, .2, 3.9), ct=(A1 + 1.85, -.6, 4.0)))]
    if t < CUT[3]:
        g = ease(t, CUT[2], .8); q = (t * 2.2) % 1; j = 1.1 * math.sin(math.pi * q); KING.put((A2, 1.0, .36 + j), t, 1.55 + .6 * g, sq=.12 * max(0, 1 - q * 5))
        for i, p in enumerate(PW): p.put((A2 + (-2.0, 0, 2.0)[i] + .1 * math.sin(t * 40 + i), -2.3, .36), t, .8, sad=True, cry=True, ph=i)
        return [dict(cam=((A2, 0, 2.3 + .08 * max(0, 1 - q * 5)), (A2, -13.8, 4.8)), poly=FULL, bg=("gloom", "A79BD6", "5A4A9A"), anc=dict(k=(A2, 0, 5.4), p=(A2 + 2.0, -2.3, 2.1), m=(A2 - 2.0, -2.3, 2.1)))]
    if t < CUT[4]:
        g = back(t, TURN, .4) if t > TURN else 0; g = max(0, g); CG.location = (A3 - 1.6 - .1 * g, .3, 1.1 - .2 * g); CG.scale = (1 - .4 * g,) * 3; CG.rotation_euler = (0, -.18 * g, 0); CR.location = (A3 + 1.6 - .5 * g, .3, 1.1 - .1 * g); CR.scale = (1 + .42 * g,) * 3; CR.rotation_euler = (0, .03 * math.sin(t * 9) * g, 0)
        for i, p in enumerate(PW): m = ease(t, TURN + .25 + .12 * i, .5); p.put((A3 + (-2.6, -1.6, -.6)[i] * (1 - m) + (.0, 1.1, 2.2)[i] * m, -2.0 - .3 * (i % 2), .9 * math.sin(math.pi * m) + .25 * abs(math.sin(t * 8 + i))), t, .8, ph=i)
        return [dict(cam=((A3, 0, 2.2 + shake(t, TURN, .1)), (A3, -14.0, 3.6)), poly=FULL, bg=("dots", "BDF5D3", "6FDD9C") if t < TURN else ("burst", "FF9B8A", "FF6B5E"), anc=dict(g=CG.location + Vector((1.6 * CG.scale.x * math.sin(CG.rotation_euler.y), -.2, 1.6 * CG.scale.x)), r=CR.location + Vector((0, -.2, 1.6 * CR.scale.x))))]
    if t < CUT[5]:
        e = ease(t, HIT - .05, .22); u, d = split(e, 830); g = ease(t, CUT[4] + .7, .5); MN.put((A4 - 1.6, 0, 0), t, 3, k=1.2, hands=[(-.2, -.7, .95), (.75, -.6, .95)]); STF.put((A4 + 1.6, 0, 0), t, 1, k=1.2, arm=1 if g > .95 else 0); GB.location = (A4 - .9 + 1.6 * g, -1.1, 1.05 + .6 * math.sin(math.pi * g)); GB.rotation_euler = (.3, 0, 0); GB.scale = (1.0,) * 3
        r = [dict(cam=((A4, 0, 1.75), (A4, -12.0 + .4 * e, 3.2)), poly=u, bg=("dots", "BFE0FF", "7FBCF5"), anc=dict(m=(A4 - 1.6, 0, 3.0)))]
        if e > .02:
            for i, b in enumerate(BXS): k = i % 4; row = i // 4; q = ease(t, HIT + .04 * i, .22); b.location = (A5 - 2.45 + 1.63 * k + .06 * math.sin(i * 5), .4 * (i % 2) * 0, .57 * row + 7 * (1 - q)); b.rotation_euler = (0, 0, .08 * math.sin(i * 7))
            KING.put((A5, -1.6, .5 * abs(math.sin(t * 7))), t, 1.0); r.append(dict(cam=((A5, 0, 1.1), (A5, -13.2, 2.8)), poly=d, bg=("burst",), anc=dict(top=(A5, 0, 3.2))))
        return r
    if t < CUT[6]:
        e = ease(t, BILL - .05, .22); u, d = split(e, 900); 
        for i in range(30): k = i % 6; row = i // 6; q = ease(t, CUT[5] - .1 + .012 * i, .2); BL[i].location = (A6 - 2.6 + 1.04 * k + .3 * (row % 2), .3 - .2 * row, .35 + .6 * row + 5 * (1 - q)); BL[i].rotation_euler = (0, .15 * math.sin(i * 3), 0); BL[i].scale = (1,) * 3
        KING.put((A6, -1.6, .45 * abs(math.sin(t * 7))), t, 1.1)
        r = [dict(cam=((A6, 0, 1.75), (A6, -12.8 + .4 * e, 3.2)), poly=u, bg=("burst",), anc=dict(top=(A6, 0, 3.4)))]
        if e > .02:
            WM.put((A7 - .9, 0, 0), t, 5, k=1.3, sad=True, hands=[(-.56, -.1, .75), (.85, -.5, 1.1)]); BL[33].location = (A7 + 1.35, -.8, 1.65 + .08 * math.sin(t * 6)); BL[33].scale = (1.45,) * 3; BL[33].rotation_euler = (0, .1 * math.sin(t * 5), 0)
            r.append(dict(cam=((A7, 0, 1.0), (A7, -12.0, 2.7)), poly=d, bg=("gloom",), anc=dict(b=(A7 + 1.35, -.8, 2.3), w=(A7 - .9, 0, 3.0))))
        return r
    if t < DROP:
        g = cl((t - SIGN) / .75); IDEA.location = (A8 - 1.85, -1.3, .3 * abs(math.sin(t * 8)) if g >= 1 else 0); IDEA.scale = (1.15,) * 3; IF.set(t)
        f = lambda u: (A8 - .35 + 2.1 * u, .22, 1.15 + .32 * math.sin(u * 19) * (1 - .4 * u))
        for i, b in enumerate(SG):
            if i / 60 < g: b.location = f(i / 60)
        p = f(g) if g > 0 else (A8 + .2, -.2, 1.9); PEN.location = (p[0], p[1] - .12, p[2]); PEN.rotation_euler = (.35, .5, 0)
        return [dict(cam=((A8, 0, 2.2), (A8, -13.4 + .8 * ease(t, SIGN, 1.2), 3.6)), poly=FULL, bg=("dots", "BDF5D3", "6FDD9C") if g < 1 else ("burst",), anc=dict(i=(A8 - 1.85, -1.3, 3.4), pg=(A8 + .75, 0, 4.6)))]
    return first(t, .001 + 7 * ease(t, DROP, END - DROP))
run(update)
