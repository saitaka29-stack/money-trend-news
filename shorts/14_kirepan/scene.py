"""切った食パンの禁止：鉄格子が落ちて逮捕 → 1943年のパン屋 → 乾く・包み紙が厚い → 禁止のハンコ → 家で毎朝ギコギコ＋不満の行進 → 釈放 → トースターでよろこぶ → また鉄格子"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from comic_set import *

CR, CU, WX = M("B8692F"), M("FFF0CF"), M("F4F1E4")
OUT = [(-.8, 0), (.8, 0), (.8, 1.05), (.98, 1.3), (.9, 1.62), (.6, 1.78), (0, 1.84), (-.6, 1.78), (-.9, 1.62), (-.98, 1.3), (-.8, 1.05)]
class Loaf:
    """n枚切りの食パン。gap=すき間（0なら切れていない1本）"""
    def __init__(s, n=5, th=.34, face=True):
        s.o = grp(); s.n, s.th, s.sl = n, th, []
        for i in range(n):
            e = empty((0, 0, 0), s.o); prism(OUT, th, (0, 0, 0), CR, e, .05); prism([(x * .87, .1 + z * .89) for x, z in OUT], .06, (0, -th / 2, 0), CU, e, 0); s.sl.append(e)
        s.f = Face(s.sl[0], 0, -th / 2 - .03, .95, 1.75) if face else None; s.ft = [ball(.17, (q * .42, -.1, .02), M("2A2438"), s.sl[0], (1, 1.3, .8), 14) for q in (-1, 1)] if face else []
        s.h = [ball(.17, (q * 1.05, -.15, .75), CU, s.sl[0], seg=16) for q in (-1, 1)] if face else []
    def put(s, loc, t, gap=.12, k=1, turn=.55, rot=0, sad=False, sq=0, up=0, fan=0):
        s.o.location = loc; s.o.scale = (k * (1 + sq * .6), k * (1 + sq * .6), k * (1 - sq)); s.o.rotation_euler = (0, rot, turn)
        for i, e in enumerate(s.sl): e.location = (0, i * (s.th + gap), 0); e.rotation_euler = (-.05 * gap * i, fan * (i - s.n / 2), 0)
        if s.f: s.f.set(t, sad)
        for q, h in zip((-1, 1), s.h): h.location = (q * (1.05 + .08 * up), -.15, .75 + .95 * up + up * .1 * math.sin(t * 20 + q))
class Cuffs:
    def __init__(s, r=.3):
        s.o = grp(); m = M("9AA6B8")
        for q in (-1, 1): bpy.ops.mesh.primitive_torus_add(major_radius=r, minor_radius=.075, location=(q * .55, 0, 0), rotation=(math.pi / 2, 0, 0)); fin(bpy.context.object, m, s.o)
        for x in (-.16, 0, .16): bpy.ops.mesh.primitive_torus_add(major_radius=.11, minor_radius=.035, location=(x, 0, 0), rotation=(math.pi / 2 * (x == 0), 0, 0)); fin(bpy.context.object, m, s.o)
def bars(x0):
    e = grp(); m = M("5B6680"); [cyl(.1, 5.4, (x, 0, 2.7), m, e, .02, v=16) for x in (-1.9, -1.14, -.38, .38, 1.14, 1.9)]; [box((4.4, .3, .28), (0, 0, z), m, e, .03) for z in (.15, 5.3)]; return e
def knife():
    e = grp(); box((2.0, .05, .3), (-.2, 0, 0), M("DDE4EE"), e, .01); box((.8, .16, .24), (1.15, 0, .02), M("6B3F24"), e, .05); return e
def placard(s, c="FFFFFF"):
    e = grp(); cyl(.05, 1.4, (0, 0, .7), M("8A5A3C"), e, v=10); box((1.15, .08, .8), (0, 0, 1.6), M(c), e, .03); prism([(x * .3 - .0, z * .3) for x, z in OUT], .05, (0, -.06, 1.33), CR, e, 0); prism([(x * .24, .03 + z * .26) for x, z in OUT], .05, (0, -.08, 1.33), CU, e, 0); return e

LF = Loaf(); WH1 = Loaf(1, 2.0); DRY = Loaf(4); CUF = Cuffs(); BAR = bars(0); KN = knife(); SL1 = Loaf(1); SL2 = Loaf(1); STK = Loaf(4, face=False)
COP, BKR, MOM, KID, GOV = person(4, True), person(0), person(2), person(5), person(3); CRW = [person(i) for i in (0, 1, 2, 3, 5, 7)]; PL = [placard(0, c) for c in ("FFFFFF", "FFE27A", "FFD0DD")]
hatm = M("1F1B2E"); cyl(.42, .5, (0, .05, 2.2), hatm, GOV.b); cyl(.66, .07, (0, .05, 1.97), hatm, GOV.b)
CF = Bits(); CRM = Bits(objs=[box((.12, .1, .1), HIDE, CU if i % 2 else CR, None, 0) for i in range(22)])
STP = grp(); cyl(.32, 1.0, (0, 0, 1.35), M("8A5A3C"), STP, .06); ball(.5, (0, 0, 2.0), M("8A5A3C"), STP); box((2.6, 1.8, .5), (0, 0, .6), M("8A5A3C"), STP, .08); box((2.5, 1.7, .36), (0, 0, .2), M("E8322E"), STP, .05)
RL = grp(); cyl(.95, 2.1, (0, 0, .95), M("FFFFFF"), RL, .03, (0, math.pi / 2, 0)); cyl(.3, 2.3, (0, 0, .95), M("C9965A"), RL, .02, (0, math.pi / 2, 0)); RLF = Face(RL, 0, -.96, 1.0, 1.7)
WRP = [grp() for _ in range(4)]
for i, e in enumerate(WRP): g = .14 * (i + 1); [box(s_, l_, M(("FFFFFF", "EDE6D2")[i % 2]), e, .03) for s_, l_ in (((.09, 2.2, 1.95 + g), (-1.05 - g, .9, .95)), ((.09, 2.2, 1.95 + g), (1.05 + g, .9, .95)), ((2.2 + 2 * g, 2.2, .09), (0, .9, 1.93 + g)))]
floor(0, "E9E1F5"); box((9, .3, 7), (0, 3.2, 3.5), M("B9B2D6"), bevel=0)
A1 = 200; floor(A1, "E7D9C3"); box((5.4, 1.3, 1.1), (A1, 0, .55), M("A06B45"), bevel=.08); box((5.7, 1.5, .16), (A1, 0, 1.18), M("E0B078"), bevel=.04); [box((.62, .5, .5), (A1 + x, -.0, 4.35), M("FF5A5F" if i % 2 else "FFFFFF"), bevel=.05) for i, x in enumerate([-2.8 + .62 * j for j in range(10)])]; [cyl(.08, 4.2, (A1 + x, .3, 2.1), M("8A5A3C"), v=12) for x in (-2.75, 2.75)]; SHOP = [Loaf(4) for _ in range(2)]
A2 = 400; floor(A2, "FBE3C0"); A3 = 600; floor(A3, "F6D5D5"); box((3.6, 2.6, .5), (A3 + .6, -.2, .25), M("8A5A3C"), bevel=.06)
A4 = 800; floor(A4, "FFE9C9"); box((5.0, 1.8, .22), (A4 + .3, -.6, .9), M("C98A4B"), bevel=.05); box((2.6, 1.3, .12), (A4 + .9, -.8, 1.06), M("F0D09A"), bevel=.04); A4b = 900; floor(A4b, "D9DEEA")
A5 = 1000; floor(A5, "FFF0C9"); A6 = 1200; floor(A6, "FFE0EA"); TS = grp((A6, -.3, 0)); box((3.4, 1.9, 2.1), (0, 0, 1.25), M("5EC7D8"), TS, .22); [box((2.3, .36, .1), (0, y, 2.29), M("2A2438"), TS, 0) for y in (-.4, .4)]; TSF = Face(TS, 0, -.97, 1.35, 2.2); box((.16, .3, .3), (1.8, 0, 1.6), M("2A2438"), TS)

CUT = [s - .12 for s in S]; ASM = at(0, 1, .42) - .1; ASM = min(ASM, .95); B2 = at(2, 1, .54, -.08); R2 = at(2, 1.5, .76); ST = at(3, 2, .62); B4 = at(4, 2, .66, -.05); FR5 = at(5, 1.6, .6); H6 = at(6, 1.4, .56); BREAK = END - .4; KW = 2.6
json.dump(dict(cut=CUT, asm=ASM, b2=B2, r2=R2, st=ST, b4=B4, fr=FR5, h6=H6, brk=BREAK, kw=KW), open(f"{W}/events.json", "w"))
def jail(t, z):
    q = t - ASM if z <= 0 else -1; LF.put((.1, 0, 0), t, .14, 1.35, .55, .04 * math.sin(t * 26) if q > 0 else .06 * math.sin(t * 8), sad=q > 0, sq=squash(t, ASM, .1) if q > 0 else 0, up=0 if q > 0 else 1)
    BAR.location = (.2, -1.9, max(0, z)); BAR.scale = (1.15, 1, .95)
    if q > .12: CUF.o.location = (-.25, -1.35, .75 + .06 * math.sin(t * 26)); CUF.o.scale = (1.7,) * 3
    COP.put((-2.45, -2.4, bounce(t, ASM, .35, 9) if 0 < q < 1.2 else 0), t, 2, arm=.0, hands=[(-.55, -.1, .8), (.75, -.45, 1.35)] if q > 0 else None, k=1.05)
    return [dict(cam=((-.4, 0, 2.35 + (shake(t, ASM, .16) if q > 0 else 0)), (-.4, -14.8 + (.8 * ease(t, ASM, 1.6) if q > 0 else 0), 4.2)), poly=FULL, bg=("burst",), anc=dict(cop=(-2.45, -2.4, 2.5), lf=(0, 0, 3)))]
def update(t):
    for p in [COP, BKR, MOM, KID, GOV] + CRW: p.off()
    for o in [l.o for l in [LF, WH1, DRY, SL1, SL2, STK] + SHOP] + PL + WRP + [CUF.o, BAR, KN, STP, RL]: o.location = HIDE
    CF.off(); CRM.off(); STP.scale = (1, 1, 1)
    if t < CUT[1]: return jail(t, 5.5 * (1 - cl((t - ASM + .22) / .22) ** 2))
    if t < CUT[2]:
        for i, l in enumerate(SHOP): l.put((A1 - .55 + 1.75 * i, -.3, 1.26), t, .07, .62, .5, .05 * math.sin(t * 6 + i))
        BKR.put((A1 - 1.9, .5, .75), t, 0, k=1.0); e = ease(t, CUT[1], .8); MOM.put((A1 + 3.3 - 2.0 * e, -2.0, .12 * abs(math.sin(t * 10)) * (1 - e)), t, 2, k=1.1); KID.put((A1 + 4.2 - 1.75 * e, -2.4, 0), t, 5, k=.75)
        return [dict(cam=((A1 + .2, 0, 2.3), (A1 + .2 - .5 * ease(t, CUT[1], 3), -14.0, 3.8)), poly=FULL, bg=("dots", "F3E3BF", "D9BC85"), anc=dict(bk=(A1 - 1.9, .5, 3.0), mom=(A1 + 1.6, -2, 2.8)))]
    if t < CUT[3]:
        e = ease(t, B2 - .05, .22); u, d = split(e, 940); w = ease(t, CUT[2] + .5, 1.0); DRY.put((A2 - .1, 0, 0), t, .12 + .06 * w, 1.3, .55, .05 * math.sin(t * 30) * w, sad=w > .3, sq=.08 * w, fan=.05 * w)
        if t > CUT[2] + .5: CRM.rain(t, CUT[2] + .5, (A2, -1.2, 0), 4.2, 2.4, 1.8)
        r = [dict(cam=((A2, 0, 1.6), (A2, -12.6 + .6 * w, 3.0)), poly=u, bg=("burst", "FFD9A0", "FFBF6B"), anc=dict(d=(A2, 0, 2.7)))]
        if e > .02:
            WH1.put((A3 - .0 - 21.7, 0, 0), t, 0, 1.0, 0)
            for i, o in enumerate(WRP):
                q = t - (B2 + .25 + i * .22)
                if q > 0: o.location = (A3 - 21.7, -.9, fall(t, B2 + .4 + i * .22, 2.5, .2))
            RL.location = (A3 - 19.0, -.4, .1 * abs(math.sin(t * 9))); RL.rotation_euler = (0, .05 * math.sin(t * 9), -.2); RLF.set(t)
            r.append(dict(cam=((A3 - 20.45, 0, .62), (A3 - 20.45, -12.4, 2.2)), poly=d, bg=("dots", "BFE0FF", "7FBCF5"), anc=dict(rl=(A3 - 19.0, -1, 2.1), wb=(A3 - 21.7, -.9, 2.9))))
        return r
    if t < CUT[4]:
        q = t - ST; z = .5 + 1.5 + 2.0 * (1 - cl((t - ST + .16) / .16) ** 2) if q < 0 else .5 + .28 + 2.6 * ease(t, ST + .45, .35)
        if q < 0: SL1.put((A3 + .6, -.4, .5), t, 0, 1.0, 0, .05 * math.sin(t * 12), up=1)
        else: SL1.put((A3 + .6, -.4, .5), t, 0, 1.0, 0, 0, True, .72 * math.exp(-max(0, q - .45) * 6)); 
        STP.location = (A3 + .6, -.4, z + (.45 if q < 0 else 0) * 1); GOV.put((A3 - 2.1, -1.0, bounce(t, ST, .3)), t, 3, arm=1, k=1.2)
        return [dict(cam=((A3, 0, 2.5 + shake(t, ST, .2)), (A3, -14.2 + .9 * ease(t, ST, .3), 4.2)), poly=FULL, bg=("burst", "FFB3A8", "FF8577") if q > 0 else ("gloom",), anc=dict(gov=(A3 - 2.1, -1, 3.2)))]
    if t < CUT[5]:
        e = ease(t, B4, .22); u, d = split(e, 960); s = math.sin((t - CUT[4]) * KW * 2 * math.pi); MOM.put((A4 - 1.5, -.9, 0), t, 2, True and False, sad=True, hands=[(-.45, -.45, 1.2), (.72 + .28 * s, -.5, 1.45)], k=1.2, rot=.05 * s)
        STK.put((A4 + .75, -.55, 1.1), t, .05, .8, 1.35, .02 * s); KN.location = (A4 + .55 + .45 * s, -1.6, 1.95 - .12 * ((t - CUT[4]) * .8 % 1) * 4); KN.rotation_euler = (0, math.pi - .12, 0); CRM.up(t % 1.1 + CUT[4], CUT[4], (A4 + .9, -1.7, 1.6), 3, 2)
        r = [dict(cam=((A4, 0, 1.9 - .15 * e), (A4, -12.6 + .4 * e, 3.4)), poly=u, bg=("dots", "FFE3A6", "FFC861"), anc=dict(m=(A4 - 1.5, -.9, 3.0), k=(A4 + .8, -1.4, 2.8)))]
        if e > .02:
            for i, p in enumerate(CRW):
                x = A4b + (i % 3 - 1) * 1.7 + (.5 if i > 2 else -.1); y = -1.4 if i > 2 else .4; h = .3 * abs(math.sin(t * 9 + i)); p.put((x, y, h), t, i, sad=True, arm=1, k=.95)
                if i in (0, 2, 4): PL[i // 2].location = (x + .72, y - .2, .95 + h); PL[i // 2].rotation_euler = (0, .15 * math.sin(t * 9 + i), 0)
            r.append(dict(cam=((A4b, 0, 1.5), (A4b, -11.6, 3.0)), poly=d, bg=("burst", "FFB3A8", "FF8577")))
        return r
    if t < CUT[6]:
        q = t > FR5; BAR.location = (A5 + .2, -1.9, 7.5 * ease(t, FR5, .3)); BAR.scale = (1.15, 1, .95); z = bounce(t, FR5, 1.0, 6); LF.put((A5 + .1, 0, z), t, .14 + .1 * (1 if q else 0), 1.35, .55, .1 * math.sin(t * 9) if q else 0, not q, up=1 if q else 0)
        COP.put((A5 - 2.45, -2.4, bounce(t, FR5 + .1, .4)), t, 2, arm=1 if q else 0, k=1.05)
        if q: CF.up(t, FR5, (A5, -2, 2.5), 6)
        return [dict(cam=((A5 - .4, 0, 2.6 + shake(t, FR5)), (A5 - .4, -14.4 + .5 * ease(t, FR5, .3), 4.2)), poly=FULL, bg=("burst", "A5F0E0", "5AD6C0") if q else ("gloom",), anc=dict(lf=(A5, 0, 4)))]
    if t < BREAK:
        q = t - H6; up = 2.35 * (1 - math.exp(-max(0, q) * 9)) + (.12 * math.sin(t * 12) if q > 0 else 0)
        for i, l in enumerate((SL1, SL2)): l.put((A6 + (-.05, .05)[i] + (0 if q < 0 else (-.75, .8)[i] * cl(q * 4)), -.7 + .8 * i, .35 + up), t, 0, 1.05, 0, (-.12, .14)[i] * cl(q * 4), up=1)
        TS.rotation_euler = (0, .03 * math.sin(t * 40) if q < 0 else 0, 0); TS.scale = (1, 1, 1 - squash(t, H6, .18)); TSF.set(t); MOM.put((A6 - 2.5, -1.4, bounce(t, H6, .5)), t, 2, arm=1 if q > 0 else 0, k=1.0); KID.put((A6 + 2.4, -1.6, bounce(t, H6 + .1, .7)), t, 5, arm=1 if q > 0 else 0, k=.8)
        if q > 0: CF.up(t, H6, (A6, -1.6, 3), 6)
        return [dict(cam=((A6, 0, 2.6 + shake(t, H6)), (A6, -14.6 + .6 * ease(t, H6, .3), 4.2)), poly=FULL, bg=("burst",) if q > 0 else ("dots", "FFD0DD", "FFA3BC"), anc=dict(top=(A6, 0, 5)))]
    return jail(t, 5.5)
run(update)
