"""すなば珈琲：46県にカップ、1県だけない → 砂丘 → 知事のダジャレ → 全国で話題 → 本当に開店 → 12店 → 弱みが武器に → また地図へ"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from comic import *
from comic_parts import *
P = json.load(open(f"{W}/phrases.json")); JA = any("ぁ" <= c <= "ん" for c in json.load(open(f"{W}/lines.json"))[0])
def F(i, x): return S[i] + D[i] * x
def at(i, j, x, k=0): return S[i] + P[i][j][0] + k if j < len(P[i]) else F(i, x)
WHT, SAND, SAND2, CO, CO2, RD = M("FFFFFF"), M("F2C879"), M("DBA552"), M("6B4226"), M("8A5A3A"), M("E8202E")

# ---------- 部品 ----------
class Dune:
    """砂丘くん。原点=底、高さ約1.5"""
    def __init__(s):
        s.o = empty(HIDE); lathe([(1.45, 0), (1.36, .22), (1.08, .62), (.72, 1.05), (.36, 1.4), (.02, 1.52)], SAND, s.o, 36)
        for z, r in ((.45, 1.2), (.85, .9)): bpy.ops.mesh.primitive_torus_add(major_radius=r, minor_radius=.035, location=(0, 0, z), major_segments=40); fin(bpy.context.object, SAND2, s.o)
        fe = empty((0, -.98, .74), s.o); fe.rotation_euler = (-.62, 0, 0); s.f = Face(fe, 0, -.03, .06, 1.7); s.h = [ball(.2, HIDE, SAND, s.o) for _ in (0, 1)]
    def put(s, loc, t, k=1, sad=False, sq=0, arm=0, rot=0, hands=None, ph=0):
        s.o.location = loc; s.o.scale = (k * (1 + sq * .5), k * (1 + sq * .5), k * (1 - sq)); s.o.rotation_euler = (0, rot, 0); s.f.set(t, sad, ph)
        for i, (q, h) in enumerate(zip((-1, 1), s.h)): h.location = hands[i] if hands else (q * (1.45 - .1 * arm), -.45, .4 + 1.05 * arm + arm * .1 * math.sin(t * 20 + q))
    def off(s): s.o.location = HIDE
class Cup:
    """紙コップ（無地）。face つきはカフェの代表"""
    def __init__(s, face=False, n=20):
        s.o = empty(HIDE); lathe([(.02, 0), (.42, 0), (.58, 1.25), (.02, 1.25)], WHT, s.o, n); lathe([(.475, .32), (.565, .92)], CO2, s.o, n); lathe([(.63, 1.22), (.63, 1.38), (.5, 1.46), (.02, 1.46)], CO, s.o, n); s.f = Face(s.o, 0, -.56, .68, 1.0) if face else None
    def put(s, loc, t, k=1, rot=0, sad=False, sq=0): s.o.location = loc; s.o.scale = (k * (1 + sq * .5), k * (1 + sq * .5), k * (1 - sq)); s.o.rotation_euler = (0, rot, 0); s.f and s.f.set(t, sad)
    def off(s): s.o.location = HIDE
def shop(txt, size):
    """お店。原点=底の中心、幅3"""
    e = empty(HIDE); box((3.0, 1.6, 2.1), (0, 0, 1.05), M("F6E3BE"), e, .04); box((3.2, 1.8, .2), (0, 0, 2.2), CO, e, .04); box((.8, .1, 1.35), (-.8, -.82, .7), CO, e, .02); box((1.3, .1, .8), (.6, -.82, 1.0), M("BFE7FF"), e, .02)
    for i in range(6): box((.5, .62, .1), (-1.25 + .5 * i, -1.02, 1.72), RD if i % 2 else WHT, e, 0).rotation_euler = (.5, 0, 0)
    if txt: box((2.8, .16, .8), (0, -.75, 2.68), CO, e, .05); text(txt, size, (0, -.87, 2.66), M("FFE9B8"), e)
    return e
DU = Dune(); CP = Cup(True); GOV = Suit(3, "3A4668", "3AB8A0"); PEO = [Person(i) for i in (0, 1, 2, 4)]; OWN = Person(5); box((.62, .1, .62), (0, -.42, .55), CO, OWN.b, .04)
# 0 日本地図（タイル、行=北から）。最後の x が鳥取
MAP = {(9, 0): 0, (8, 2): 0, (7, 3): 0, (8, 3): 0, (7, 4): 0, (8, 4): 0, (8, 5): 0, (7, 5): 0, (6, 5): 0, (5, 5): 0, (7, 6): 0, (6, 6): 0, (5, 6): 0, (4, 6): 0, (8, 6): 0, (8, 7): 0, (7, 7): 0, (6, 7): 0, (5, 7): 0, (4, 7): 0, (3, 7): 0, (2, 7): 1, (1, 7): 0, (0, 7): 0, (7, 8): 0, (6, 8): 0, (5, 8): 0, (4, 8): 0, (3, 8): 0, (2, 8): 0, (1, 8): 0, (4, 9): 0, (3, 9): 0, (5, 9): 0,
       (2, 10): 0, (3, 10): 0, (2, 11): 0, (3, 11): 0, (0, 9): 0, (-1, 9): 0, (-2, 9): 0, (0, 10): 0, (-1, 10): 0, (-2, 10): 0, (0, 11): 0, (-1, 11): 0, (-2, 12): 0}
assert len(MAP) == 47 and sum(MAP.values()) == 1
TL, U0 = [], .52; TX = lambda c, r: ((c - 3.5) * U0, 5.75 - r * .5)
for (c, r), z in MAP.items(): x, y = TX(c, r); box((.48, .3, .46), (x, .5, y), M("3E4160" if z else "7BC98A"), None, .04); TL.append((x, y, z))
TT = next((x, y) for x, y, z in TL if z); MC = [Cup(n=12) for _ in range(46)]; ML = [(x, y) for x, y, z in TL if not z]
box((14, .2, 16), (0, 1.0, 3), M("8FD3F5"), bevel=0)
# 1 砂丘
A1 = 200; floor(A1, "F2C879", 24); [setattr(lathe([(3.4, 0), (2.9, .5), (1.5, 1.5), (.02, 2.1)], SAND if q % 2 else SAND2, None, 36), "location", (A1 + x, y, 0)) for q, (x, y) in enumerate(((-3.2, 4.5), (2.8, 5.5), (0, 8)))]
CM = empty(HIDE); CMC = M("C98B4E"); ball(.62, (0, 0, 1.35), CMC, CM, (1.35, .8, .8)); [ball(.32, (x, 0, 1.85), CMC, CM) for x in (-.35, .35)]; [cyl(.1, 1.0, (x, y, .5), CMC, CM, v=12) for x in (-.5, .5) for y in (-.25, .25)]; line([(-.7, 0, 1.4), (-1.15, 0, 1.5), (-1.25, 0, 2.3)], .16, CMC, CM); ball(.3, (-1.35, -.02, 2.45), CMC, CM, (1.3, .9, .9)); CMF = Face(CM, -1.45, -.27, 2.45, .7)
# 2 知事の会見
A2 = 400; floor(A2, "C9D8F0"); box((8, .2, 5), (A2, 2.2, 2.5), M("5E7FB8"), bevel=0); box((2.4, 1.0, 1.05), (A2, -.9, .52), M("B87941")); [line([(A2 + x, -1.35, 1.05), (A2 + x * .7, -1.15, 1.4)], .05, M("3A3F55")) for x in (-.4, 0, .4)]; [ball(.13, (A2 + x * .7, -1.15, 1.42), M("23233A"), seg=12) for x in (-.4, 0, .4)]
A2b = 500; floor(A2b, "F2C879"); NG = empty(HIDE); [setattr(box((2.6, .2, .4), (0, 0, 0), RD, NG, .03), "rotation_euler", (0, q * math.pi / 4, 0)) for q in (-1, 1)]
# 3 話題
A3 = 600; floor(A3, "FFD0E0"); TV = []
for i in range(6): e = empty(HIDE); box((1.7, .5, 1.3), (0, 0, 0), M(("3A86FF", "8338EC", "FF5A5F", "2EC4B6", "FFB400", "FF7BAC")[i]), e, .1); box((1.42, .1, 1.02), (0, -.24, 0), M("DDF4FF"), e, .04); prism([(-.55, -.42), (.55, -.42), (.18, .2), (0, .3), (-.18, .2)], .08, (0, -.3, 0), SAND, e, .02); f = Face(e, 0, -.36, -.14, .8); [line([(0, 0, .62), (q * .35, 0, 1.0)], .035, M("23233A"), e) for q in (-1, 1)]; TV.append((e, f))
# 4 開店
A4 = 800; floor(A4, "CDEBB5"); SH = shop("すなば珈琲" if JA else "SUNABA COFFEE", .5 if JA else .3); DC = Cup()
# 5 12店
A5 = 1000; floor(A5, "BFE3A6"); MS = [shop(None, 0) for _ in range(12)]
# 6 武器
A6 = 1200; floor(A6, "FFE9B8"); CAP_ = lathe([(1.0, 0), (.6, .1), (.02, .12)], RD, None)

# ---------- 時間割 ----------
CUT = [s - .12 for s in S]; ZM = F(0, .42)
NO = at(2, 1, .3, -.05); YS = at(2, 2, .62, -.05); TVN = F(3, .35)
OPN = at(4, 1, .45, .05); CNT = at(5, 1, .4); WIN = at(6, 1, .45, .02); BREAK = END - .36
json.dump(dict(cut=CUT, zm=ZM, no=NO, ys=YS, tvn=TVN, opn=OPN, cnt=CNT, win=WIN, brk=BREAK), open(f"{W}/events.json", "w"))
def update(t):
    hide_all([DU, CP, DC, GOV, OWN] + PEO + MC, [CM, NG, SH, CAP_] + MS + [e for e, _ in TV])
    if t < CUT[1] or t >= BREAK:
        lp = t >= BREAK; e = 0 if lp else ease(t, ZM, .45)
        for i, ((x, y), c) in enumerate(zip(ML, MC)): u = 1 if lp else back(t, -.9 + .012 * ((i * 7) % 46), .25); c.put((x, .2, y - .2 + .05 * abs(math.sin(t * 7 + i))), t, max(.01, .33 * u), .12 * math.sin(t * 6 + i))
        DU.put((TT[0], -.1, TT[1] - .2), t, .22 + .12 * e, True, rot=.08 * math.sin(t * 14), hands=((-1.0, -1.1, .95), (1.0, -1.1, .95)))
        return [dict(cam=(mix((0, 0, 2.75), (TT[0] + .3, 0, TT[1] + .15), e), mix((0, -13.6, 3.2), (TT[0] + .3, -6.4, TT[1] + .5), e)), poly=FULL, bg=("dots",), anc=dict(tt=(TT[0], -.3, TT[1] + .3)))]
    if t < CUT[2]:
        DU.put((A1 + .95, -.6, 0), t, 1.15, False, .04 * math.sin(t * 7), arm=ease(t, F(1, .5), .2)); CM.location = (A1 - 1.15 + .25 * math.sin(t * 1.6), -1.9, .08 * abs(math.sin(t * 6))); CM.scale = (.82,) * 3; CMF.set(t, False, 2)
        return [dict(cam=((A1, 0, 2.3), (A1, -13.2 + .9 * ease(t, CUT[1], 2.5), 3.0)), poly=FULL, bg=("dots",), anc=dict(du=(A1 + .95, -1.4, 2.2)))]
    if t < CUT[3]:
        if t < YS:
            e = ease(t, NO, .2); u, d = split(e, 960); GOV.put((A2, .1, .25), t, 3, k=1.35, hands=[(-.6, -.6, 1.0), (.62, -.7, 1.35 + .12 * math.sin(t * 14))])
            r = [dict(cam=((A2, 0, 2.2 + .25 * e), (A2, -12.0 + 1.2 * e, 3.0)), poly=u, bg=("dots",), anc=dict(gv=(A2, -.3, 3.3)))]
            if e > .02:
                CP.put((A2b, 0, .1), t, 2.0, .03 * math.sin(t * 25), True); q = t - NO - .25
                if q > 0: NG.location = (A2b, -1.6, 1.5); NG.scale = (max(.05, 1.25 * back(t, NO + .25, .2)),) * 3
                r.append(dict(cam=((A2b, 0, 1.45), (A2b, -11.0, 2.2)), poly=d, bg=("gloom",), anc=dict(cp=(A2b, 0, 3.2))))
            return r
        v = t - YS; DU.put((A2b, 0, -1.6 + 1.6 * back(t, YS, .25) + .2 * abs(math.sin(v * 8))), t, 1.6, False, .2 * math.exp(-v * 6) * math.cos(v * 18), arm=1)
        return [dict(cam=((A2b, 0, 1.9), (A2b, -12.4 + .7 * ease(t, YS, .3), 2.6)), poly=FULL, bg=("burst",), anc=dict(du=(A2b, -1.5, 2.8)))]
    if t < CUT[4]:
        for i, (e, f) in enumerate(TV): b = back(t, CUT[3] + .05 + .12 * i, .25); e.location = (A3 + (-1.0 if i % 2 == 0 else 1.0) * 1.05, .8, 2.7 + 1.45 * (i // 2) + .08 * math.sin(t * 9 + i)); e.scale = (max(.01, .9 * b),) * 3; e.rotation_euler = (0, .06 * math.sin(t * 8 + i * 2), 0); f.set(t, False, i)
        for i, p in enumerate(PEO): x = (-2.3, -.8, .8, 2.3)[i]; g = t > TVN; p.put((A3 + x, -2.0, .3 * abs(math.sin(t * 11 + i)) if g else 0), t, i, arm=0, rot=.08 * math.sin(t * 13 + i) if g else 0, k=1.0)
        return [dict(cam=((A3, 0, 2.7), (A3, -13.6 + .8 * ease(t, CUT[3], 2), 3.5)), poly=FULL, bg=("burst", "FFC2D1", "FF9DB5"), anc=dict(p1=(A3 - .8, -2, 2.3)))]
    if t < CUT[5]:
        v = t - OPN
        if v > 0: q = back(t, OPN, .28); SH.location = (A4, .8, 0); SH.scale = (1.75, 1.75, max(.02, 1.75 * q)); confetti(t, OPN + .05, (A4, -1, 4.2)); DU.put((A4 - 1.55, -1.6, .2 * abs(math.sin(t * 8))), t, .8, arm=1); OWN.put((A4 + 1.75, -1.6, .25 * abs(math.sin(t * 8 + 1))), t, 5, arm=1, k=1.1)
        else:
            OWN.put((A4 + .1, -.6, 0), t, 5, k=1.45, arm=None, hands=[(-.6, -.1, .75), (.66, -.45, 1.55)]); 
        puff((A4, -.8, 1.6), v, 1.7)
        return [dict(cam=((A4, 0, 2.5), (A4, -13.4 + .7 * ease(t, OPN, .4), 3.3)), poly=FULL, bg=("dots",) if v < 0 else ("burst",), anc=dict(ow=(A4 + .1, -.6, 3.3), sh=(A4, -.5, 5.2)))]
    if t < CUT[6]:
        n = 1 + 11 * cl((t - CNT) / max(.5, F(5, .85) - CNT)) if t > CNT else 1
        for i, s in enumerate(MS):
            if i < int(n + 1e-6): u = cl((n - i) * 2.5) if i else 1; k = .62 * (1 - (1 - u) ** 3 * 1.0); s.location = (A5 + (i % 3 - 1) * 2.0, 3.6 - 1.55 * (3 - i // 3) + .9, .02 + 1.42 * (i // 3)); s.scale = (max(.01, k),) * 3
        e = ease(t, CUT[5] + .1, .35); CP.put((A5 + 4.5 - 2.7 * e, -2.7, .15 * abs(math.sin(t * 9))), t, 1.05, .05 * math.sin(t * 6)); DU.put((A5 - 1.3, -2.7, .2 * abs(math.sin(t * 8)) if t > CNT else 0), t, .85, arm=1 if t > CNT else 0)
        return [dict(cam=((A5, 0, 2.6), (A5, -13.8 + .6 * ease(t, CNT, .5), 3.6)), poly=FULL, bg=("dots",) if t < CNT else ("burst",), anc=dict(cp=(A5 + 1.8, -2.8, 1.8), du=(A5 - 1.3, -2.8, 1.6)))]
    v = t - WIN; e = ease(t, WIN - .1, .2)
    if v < 0: DU.put((A6, 0, 0), t, 1.5, True, .08, rot=.03 * math.sin(t * 5), hands=((-1.0, -1.1, .95), (1.0, -1.1, .95)))
    else:
        j = .35 * abs(math.sin(v * 7)); DU.put((A6, 0, j), t, 1.45, False, .2 * math.exp(-v * 6) * math.cos(v * 18), arm=1); DC.put((A6 + 1.95, -.9, 2.3 + j), t, .75, .1 * math.sin(t * 9)); confetti(t, WIN, (A6, -1, 3.6)); puff((A6, -1.6, 1.6), v, 1.6)
        for i, p in enumerate(PEO[:2]): p.put((A6 + (-2.35, 2.35)[i], -2.3, .3 * abs(math.sin(t * 9 + i))), t, i, arm=1, k=.9)
    return [dict(cam=((A6, 0, 2.0), (A6, -12.6 + .6 * e, 3.0)), poly=FULL, bg=("gloom",) if v < 0 else ("burst",), anc=dict(du=(A6, -1.4, 3.6)))]
run(update)
