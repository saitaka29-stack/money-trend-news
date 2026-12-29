"""消えたメープルシロップ：タルの上でグラッ → 中は空っぽ → 盗まれたのはシロップ → 倉庫からタルが消えていく → 夜の泥棒と水 → だれも気づかない → 年に一度の点検 → ふたを開けたら水と魚 → また冒頭へ"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from comic_shock import *
AM, WT = "D9822B", "58C4FF"
def leaf(parent, loc, k=1, c="E0263C"):
    h = [(0, -.55), (.05, -.2), (.35, -.28), (.3, -.12), (.6, .1), (.5, .16), (.55, .38), (.32, .32), (.28, .42), (.12, .22), (.18, .6), (.08, .53), (0, .75)]; p = h + [(-x, z) for x, z in h[-2:0:-1]]; e = empty(loc, parent); e.scale = (k,) * 3; prism(p, .1, (0, 0, 0), M(c), e, 0); return e
def body(b, c="E8E2D2", rim="C9573F", opened=None):
    """タルの体。opened=色 で上が開いて中が見える（None=ふたつき）"""
    cyl(.86, 1.9, (0, 0, .97), M(c), b, .08); [cyl(.91, .13, (0, 0, z), M(rim), b, .03) for z in (.12, .97 + .3, 1.86)]
    if opened: cyl(.76, .06, (0, 0, 1.94), M(opened), b, 0)
    else: cyl(.8, .1, (0, 0, 1.94), M(c), b, .03); cyl(.14, .1, (.36, -.2, 2.0), M(rim), b, .02)
class Taru(Thing):
    def __init__(s, c="E8E2D2", rim="C9573F", opened=None, lf=True):
        s.base(.86, M(c), hz=.75, r=.17, fx=.4); body(s.b, c, rim, opened); s.f = SFace(s.b, 0, -.88, .95, 1.35)
        if lf: leaf(s.b, (0, -.93, 1.5), .3)
def plain(x, y, z, c="E8E2D2", rim="C9573F"): e = empty((x, y, z)); body(e, c, rim); leaf(e, (0, -.93, .75), .5); return e
def helmet(p): ball(.58, (0, .04, 1.66), M("FFD23F"), p.b, (1, 1, .85), 28); cyl(.7, .07, (0, -.06, 1.66), M("FFD23F"), p.b, .02); return p
def thief(i):
    p = Shock(i); ball(.585, (0, .06, 1.64), M("2A2438"), p.b, (1, 1, .9), 28); box((.98, .3, .3), (0, -.36, 1.47), M("2A2438"), p.b, .1); p.wh = [ball(.12, (q * .24, -.5, 1.47), M("FFFFFF"), p.b, (1, .5, 1), 16) for q in (-1, 1)]; [ball(.055, (q * .24, -.57, 1.47), M("14110F"), p.b, seg=10) for q in (-1, 1)]; return p
def ware(x, wall="C7D3E6", fl="A9B4C9", beam="8593B0"):
    floor(x, fl); box((18, .3, 18), (x, 4.2, 8.8), M(wall), bevel=0); [box((.35, .4, 18), (x + q, 3.9, 8.8), M(beam), bevel=.04) for q in (-3.9, 0, 3.9)]; box((18, .4, .35), (x, 3.85, 8.6), M(beam), bevel=.04)
class Bottle(Thing):
    """シロップのびん"""
    def __init__(s):
        s.base(.95, M(AM), hz=1.0, r=.18); o = box((1.9, 1.2, 2.2), (0, 0, 1.15), M(AM), s.b, .3); cyl(.36, .6, (0, 0, 2.5), M(AM), s.b, .05); cyl(.46, .34, (0, 0, 2.9), M("E0263C"), s.b, .06); box((1.5, .1, .95), (0, -.6, .72), M("FFF6E0"), s.b, .08); leaf(s.b, (0, -.68, .68), .55); s.f = SFace(s.b, 0, -.6, 1.65, 1.35)
class Cakes(Thing):
    """ホットケーキ"""
    def __init__(s):
        s.base(1.5, M("E9A94F"), hz=.8, r=.18, fx=.5); cyl(1.95, .12, (0, 0, .06), M("FFFFFF"), s.b, .04)
        for i in range(3): cyl(1.42 - .04 * i, .44, (.05 * (i - 1), 0, .36 + .46 * i), M(("E9A94F", "F2BC66", "E9A94F")[i]), s.b, .16)
        box((.5, .5, .24), (0, -.1, 1.68), M("FFE98A"), s.b, .06); s.f = SFace(s.b, 0, -1.45, .9, 1.6)
class Ledger(Thing):
    """帳簿"""
    def __init__(s): s.base(1.1, M("3A6FD8"), hz=1.1, r=.18, fx=.5); box((2.3, .3, 2.9), (0, .05, 1.55), M("3A6FD8"), s.b, .08); box((2.0, .2, 2.55), (0, -.1, 1.55), M("FFFDF2"), s.b, .03); box((.8, .3, .3), (0, -.1, 2.95), M("C9D2E6"), s.b, .06); s.f = SFace(s.b, 0, -.24, 1.05, 1.35)
class Fish:
    def __init__(s): s.o = empty(); ball(.42, (0, 0, 0), M("FF8A3C"), s.o, (1.35, .8, 1)); prism([(-.45, 0), (-.95, .38), (-.95, -.38)], .12, (0, 0, 0), M("FFB400"), s.o, .03); prism([(-.2, .35), (.25, .35), (-.1, .7)], .1, (0, 0, 0), M("FFB400"), s.o, .02); s.f = Face(s.o, .12, -.33, .08, .85)
INS = helmet(Shock(0, "")); INS2 = helmet(Shock(0, "")); INS3 = helmet(Shock(0, ""))
ware(0); PILE = [plain(x, .3, 0) for x in (-2.0, 0, 2.0)] + [plain(x, .3, 2.05) for x in (-1.0, 1.0)]; TOP = Taru()
ware(200, "8E9BC9", "7C86AD", "5F6A96"); big = empty((200, 0, 0)); cyl(2.25, 3.0, (0, 0, 1.5), M("E8E2D2"), big, .08); [cyl(2.35, .28, (0, 0, z), M("C9573F"), big, .04) for z in (.3, 1.7, 3.0)]; cyl(1.95, .1, (0, 0, 3.12), M("2A1E1A"), big, 0); FACEB = SFace(big, 0, -2.36, 1.0, 1.9); WEB = [line([(200 + a, -.3, 3.2), (200 + b, -.3, c)], .035, M("FFFFFF")) for a, b, c in ()]
FLY = empty(); ball(.11, (0, 0, 0), M("1A1420"), FLY); [ball(.1, (q * .12, 0, .1), M("FFFFFF"), FLY, (1.2, .5, .8), 12) for q in (-1, 1)]
floor(400, "FFE0A8"); BO = Bottle(); CA = Cakes(); LV = [leaf(None, HIDE, .6, c) for c in ("E0263C", "FF9A3C", "FF6B4A", "E0263C", "FFB400", "FF9A3C")]
ware(600); RK = [plain(597.05 + 1.95 * i, .8 , .25 + 2.45 * j) for j in range(3) for i in range(4)]; [box((9, 2.4, .2), (600, .8, .13 + 2.45 * j), M("FF9A3C"), bevel=.04) for j in range(3)]
ware(800, "3C4478", "2C3159", "262B52"); ball(.9, (802.0, 3.5, 7.6), M("FFF3B0"), seg=32); box((3.0, .1, 3.0), (802, 3.95, 7.6), M("1E2A5E"), None, 0); [box(s, (802, 3.4, 7.6), M("8593B0"), None, .03) for s in ((.14, .14, 3.0), (3.0, .14, .14))]; [box(s, p, M("8593B0"), None, .03) for s, p in (((.2, .2, 3.2), (800.5, 3.4, 7.6)), ((.2, .2, 3.2), (803.5, 3.4, 7.6)), ((3.2, .2, .2), (802, 3.4, 9.1)), ((3.2, .2, .2), (802, 3.4, 6.1)))]
T1 = Taru(opened=AM); T2 = Taru(opened=WT); T3 = Taru(); TH1, TH2, TH3 = thief(1), thief(6), thief(1); TANK = empty((803.0, 1.4, 0)); cyl(1.0, 2.8, (0, 0, 1.4), M("7C86AD"), TANK, .1); cyl(1.05, .2, (0, 0, 2.7), M("5F6A96"), TANK, .03)
HOSE = line([(799.15 + .19 * i, -.2, 2.15 + 1.75 * math.sin(math.pi * i / 18) + .55 * i / 18) for i in range(19)], .13, M(AM)); BLOB = [ball(.2, HIDE, M("FFB347"), seg=14) for _ in range(5)]
BU = empty(); cyl(.42, .7, (0, 0, 0), M("C9D2E6"), BU, .05); cyl(.36, .04, (0, 0, .35), M(WT), BU, 0); FLOW = cyl(.17, 1.3, HIDE, M(WT), None, .05); floor(1000, "2C3159"); box((18, .3, 18), (1000, 4.2, 8.8), M("3C4478"), bevel=0)
ware(1200); ROW = [Taru() for _ in range(4)]; GU = Shock(9, "26356B"); DR = [drop(1.5) for _ in range(4)]
ware(1400, "FFE3C2", "E0B98C", "D9A86E"); TT = Taru(); CB = empty(); box((.75, .1, 1.0), (0, 0, 0), M("C98B4E"), CB, .04); box((.62, .12, .8), (0, -.02, -.04), M("FFFDF2"), CB, .02); box((.3, .16, .14), (0, 0, .48), M("8B94AD"), CB, .03); [box((.42, .06, .06), (0, -.09, .18 - .18 * i), M("8B94AD"), CB, 0) for i in range(3)]
floor(1600, "FFC94A"); LE = Ledger(); TO = Taru(opened=WT); LID = empty(); cyl(.84, .14, (0, 0, 0), M("E8E2D2"), LID, .03); cyl(.14, .14, (.36, 0, .1), M("C9573F"), LID, .02); FI = Fish(); SP = [drop(1.8) for _ in range(9)]

GRA = .3; EMP = tm(0, 2.0, 1.0); NAN = tm(1, 1.0, .5); TON = tm(2, 1.0, .1); YEN = tm(2, 2.0, 2.0); WAT = tm(3, 1.0, 1.0); BAC = tm(3, 2.0, 2.0); MON = tm(4, 1.0, 1.0); NOB = tm(4, 2.0, 2.0); YR = tm(5, 1.0, 1.0); CHK = tm(5, 2.0, 1.55); LAS = tm(6, 1.0, .5); LOOK = tm(6, 2.0, .72); DROP = END - .3
events(gra=GRA, emp=EMP, nan=NAN, ton=TON, yen=YEN, wat=WAT, bac=BAC, mon=MON, nob=NOB, yr=YR, chk=CHK, las=LAS, look=LOOK, drop=DROP)
ALL = [INS, INS2, INS3, TOP, BO, CA, LV, T1, T2, T3, TH1, TH2, TH3, BLOB, BU, FLOW, ROW, GU, DR, TT, CB, LE, TO, LID, FI, SP, FLY]
def hook(t):
    d = t >= DROP; g = 0 if d or t < GRA else 1; q = t - GRA; r = g * (.2 * math.sin(q * 7.5) + .05 * math.sin(q * 31)) * (1 if q < 1.6 else .75); e = 0 if d else ease(t, EMP - .1, .22)
    TOP.put((.9 * math.sin(r) * .4, .1, 4.12), t, "shock" if g else "", 1.0, rot=r, arm=1 if g else 0); x = 2.15 * math.sin(r); INS.go((x, .1, 6.2 + .1 * abs(r)), t, "shock" if g else "", k=1.2, arm=1 if g else 0, rot=r * 1.5)
    u, p = split(e, 900); o = [shot(0, 14.2, 5.6 + (0 if d else shake(t, GRA, .2)) + 2.6 * e, 5.4, poly=u if e > 0 else FULL, bg=("dots",), i=(x, 0, 8.9))]
    if e > 0:
        INS2.go((200, 1.1, 2.85), t, "shock", k=1.45, arm=1, rot=.05 * math.sin(t * 20)); FACEB.set(t, "sad"); a = t * 5; FLY.location = (200 + 1.6 * math.cos(a), -.8, 4.0 + .5 * math.sin(a * 1.7)); FLY.scale = (1.4,) * 3
        o.append(shot(200, 13.6, 3.2 + shake(t, EMP + .1, .14), 7.4, poly=p, bg=("dots",), f=(200, -1, 3.2)))
    return o
def update(t):
    gone(*ALL)
    if t < CUT[1] or t >= DROP: return hook(t)
    if t < CUT[2]:
        e = back(t, NAN, .35) if t > NAN else 0; CA.put((400 - 1.3 * min(1, e), .6 * min(1, e), 0), t, "sad" if t < NAN else "shock", 1.25 - .25 * min(1, e), arm=0 if t < NAN else 1)
        if t > NAN: BO.put((401.35, -.9, 0), t, "", 1.35 * max(.01, e), arm=1, sq=bounce(t, NAN + .2, .15), rot=.05 * math.sin(t * 9))
        for i, l in enumerate(LV): u = (t * .35 + i / 6) % 1; l.location = (397.3 + i * 1.08 + .4 * math.sin(t * 2 + i), 1.6, 8.5 - 9 * u); l.rotation_euler = (0, t * 1.5 + i, .5 * math.sin(t * 3 + i))
        return [shot(400, 13.0 - .6 * min(1, e), 2.9 + shake(t, NAN + .05, .14), 3.8, bg=("burst",) if t > NAN else ("dots", "FFE9C4", "FFC98A"), b=(401.35, -1, 4.9), c=(400, -1, 2.8))]
    if t < CUT[3]:
        n = cl((t - TON + .1) / max(.6, CUT[3] - TON - .9)) * 12
        for i, b in enumerate(RK):
            k = (i * 5) % 12; u = cl(n - k); x0, z0 = 597.05 + 1.95 * (i % 4), .25 + 2.45 * (i // 4); b.location = (x0 + (9 * u * u if k % 2 else -9 * u * u), .8 - 2.6 * min(1, u * 4), z0 + .5 * math.sin(math.pi * u)); b.rotation_euler = (0, (1 if k % 2 else -1) * u * 3, 0)
        return [shot(600, 14.8 - .5 * ease(t, TON, 2), 3.9, 4.6, bg=("dots",))]
    if t < CUT[4]:
        e = ease(t, WAT - .12, .22); z = ease(t, BAC - .1, .2)
        if t < BAC - .1:
            T1.put((799.15, -.2, 0), t, "shock", 1.0, rot=.04 * math.sin(t * 25)); TH1.go((797.6, -1.1, 0), t, "", k=1.2, arm=.4, turn=.2); TH1.b.rotation_euler = (0, 0, 0)
            for i, b in enumerate(BLOB): q = (t * 1.6 + i / 5) % 1 * 18; b.location = (799.15 + .19 * q, -.32, 2.15 + 1.75 * math.sin(math.pi * q / 18) + .55 * q / 18)
        u, p = split(e, 900); o = [shot(800, 13.2 if e < .01 else 13.2 + 1.2 * e, 3.3 - .1 * e, 4.0, poly=u if e > 0 else FULL, bg=("dots",))] if t < BAC - .1 else []
        if 0 < e and t < BAC - .1:
            T2.put((1000.7, -.2, 0), t, "sad", 1.25, sq=.03 * math.sin(t * 20)); TH2.go((998.2, -.4, .3), t, "", k=1.35, hands=[(-.6, -.2, .8), (.75, -.4, 2.0)], turn=.2); BU.location = (999.95, -.5, 4.0); BU.rotation_euler = (0, 1.75 + .08 * math.sin(t * 9), 0); BU.scale = (1.25,) * 3; FLOW.location = (1000.62, -.5, 3.25); FLOW.scale = (1 + .2 * math.sin(t * 40), 1, 1)
            o.append(shot(999.6, 12.6, 2.6, 4.2, poly=p, bg=("dots",)))
        if t >= BAC - .1:
            x = 1005 - 4.3 * ease(t, BAC - .1, .55); T3.put((x - 1.2, -.3, 0), t, "sad", 1.5, rot=.06 * math.sin(t * 14)); TH3.go((x + 1.35, .4, 0), t, "", k=1.6, turn=-.3, hands=[(-.85, -.2, 1.0), (-.75, -.45, .75)])
            for i, d in enumerate(DR[:3]): u_ = (t * 1.3 + i / 3) % 1; d.location = (x - 1.2 + (-1.45, 1.4, -1.35)[i], -1.5, 2.9 - 1.9 * u_)
            o = [shot(1000, 12.6, 2.9, 3.8, bg=("dots",), t=(x - 1.2, -1, 3.5))]
        return o
    if t < CUT[5]:
        for i, r in enumerate(ROW): r.put((1197.1 + 1.95 * i, .6, 0), t, "sad" if i == 2 else "", .98, ph=i, rot=.03 * math.sin(t * 30) if i == 2 else 0)
        for i, d in enumerate(DR): u = (t * 1.2 + i / 4) % 1; d.location = (1201.0 + (-.75, .75, -.6, .68)[i], -.75, 2.3 - 1.7 * u); d.scale = (1.4,) * 3
        x = 1194.6 + 9.2 * cl((t - CUT[4]) / (CUT[5] - CUT[4])); GU.go((x, -1.9, .1 * abs(math.sin(t * 9))), t, "", k=1.3, ph=2, rot=.05 * math.sin(t * 9))
        return [shot(1200, 13.6 - .8 * ease(t, CUT[4], 3), 2.9, 4.2, bg=("dots",), g=(x, -2, 3.3), w=(1201.0, -.6, 2.5))]
    if t < CUT[6]:
        c = t > CHK; e = ease(t, CUT[5], .4); TT.put((1401.35, -.2, 0), t, "shock" if c else "sad", 1.5, sq=bounce(t, CHK, .15), rot=.05 * math.sin(t * 25) if c else 0); INS3.go((1398.55 - 2 * (1 - e), -.7, 0), t, "shock" if c else "", k=1.65, hands=[(-.62, -.35, .95), (.72, -.5, .95 + (.25 * abs(math.sin(t * 11)) if not c else .8))]); CB.location = (1398.55 - 2 * (1 - e) - .95, -1.55, 1.85); CB.scale = (1.35,) * 3; CB.rotation_euler = (0, -.12, 0)
        return [shot(1400, 12.8 - .9 * ease(t, CHK, .2), 2.9 + shake(t, CHK, .16), 3.8, bg=("dots",), i=(1398.6, -1, 4.2), t=(1401.35, -1, 3.3))]
    o_ = t > LOOK; q = t - LOOK; e = ease(t, LAS - .1, .3); LE.put((1600 - 1.55 * e, .5 * e, 0), t, "" if not o_ else "shock", 1.45 - .4 * e, arm=1 if t < LAS else 0)
    if t > LAS - .1:
        TO.put((1601.3 + 4 * (1 - e), -.7, 0), t, "shock" if o_ else "sad", 1.45, arm=1 if o_ else 0, sq=bounce(t, LOOK, .2)); LID.location = (1601.3 + 4 * (1 - e) + (1.2 * q if o_ else 0), -.7, 3.18 + (max(-3, 7.5 * q - 7 * q * q) if o_ else 0)); LID.scale = (1.45,) * 3; LID.rotation_euler = (0, 6 * q if o_ else 0, 0)
        if o_:
            h = 3.0 + 1.9 * abs(math.sin(q * 3.2)); FI.o.location = (1601.3 - .5 * math.sin(q * 2), -.9, h + .3); FI.o.scale = (1.5,) * 3; FI.o.rotation_euler = (0, .5 * math.cos(q * 6), 0); FI.f.set(t)
            for i, d in enumerate(SP): a = i * 2.4; v = (q * 1.1 + i * .11) % 1; d.location = (1601.3 + 1.7 * math.cos(a) * v, -1.0 - .5 * abs(math.sin(a)), 3.2 + 3.4 * v - 4.2 * v * v)
    return [shot(1600, 12.8 - .7 * ease(t, LOOK, .2), 3.2 + shake(t, LOOK, .18), 4.8, bg=("burst",) if o_ or t < LAS else ("dots", "FFE9B0", "FFCF66"), l=(1600 - 1.55 * e, -.6, 3.4 - .9 * e))]
if __name__ == "__main__": run(update)
