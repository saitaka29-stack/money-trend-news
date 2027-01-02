"""シャトレーゼ：安いケーキの謎 → 卵が会社を通るたびにコインが乗る → 農家から直行 → 自分で作って運ぶ → 間の積み木が抜けて利益が残る → 仕組みの歯車 → 冒頭へ"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from comic import *
from comic_cast import *
P = json.load(open(f"{W}/phrases.json"))
at = lambda i, j, k=0: S[i] + P[i][j][0] + k
GO, GO2, W_, RED, LF = M("FFD23F"), M("F0A500"), M("FFFFFF"), M("FF3B4E"), M("2FB344")
def floor(x, c, w=18): box((w, 13, .3), (x, -2.5, -.15), M(c), bevel=0)
class Obj:
    """顔つきの物。put() で位置・大きさ・つぶれ"""
    def __init__(s): s.o = empty(); s.f = None; s.build()
    def put(s, loc, t, k=1, sq=0, rot=0, sad=False, turn=0):
        s.o.location = loc; s.o.scale = (k * (1 + sq * .6), k * (1 + sq * .6), k * (1 - sq)); s.o.rotation_euler = (0, rot, turn)
        if s.f: s.f.set(t, sad)
def berry(r, loc, p):
    e = empty(loc, p); ball(r, (0, 0, 0), RED, e, (1, 1, 1.12)); [ball(r * .36, (r * .45 * math.cos(q), r * .45 * math.sin(q), r * .98), LF, e, (1.4, 1.4, .45), 12) for q in (0, 1.57, 3.14, 4.71)]
    [ball(r * .07, (r * .95 * math.sin(a) * math.cos(b), -r * .97 * math.cos(a) * math.cos(b), r * 1.1 * math.sin(b)), M("FFE3A0"), e, seg=8) for a in (-.75, -.1, .65) for b in (.5, -.62)]
    return e
class Cake(Obj):
    def build(s):
        cyl(1.5, .14, (0, 0, .07), M("C9D6E8"), s.o); cyl(1.25, .55, (0, 0, .42), M("FFD98A"), s.o, .06); cyl(1.27, .16, (0, 0, .72), M("FF8FA8"), s.o, .04); cyl(1.27, .85, (0, 0, 1.2), M("FFF8EA"), s.o, .12)
        for i in range(10): q = 2 * math.pi * i / 10; ball(.24, (1.05 * math.cos(q), 1.05 * math.sin(q), 1.66), M("FFF8EA"), s.o, (1, 1, .9), 14)
        berry(.48, (0, 0, 2.08), s.o); [berry(.27, (.62 * math.cos(q), .62 * math.sin(q), 1.85), s.o) for q in (-2.4, -.75, .8, 2.3)]; s.f = Face(s.o, 0, -1.27, 1.18, 1.35)
class Egg(Obj):
    def build(s): ball(.58, (0, 0, .7), M("FFE9CF"), s.o, (1, 1, 1.22), 32); s.f = Face(s.o, 0, -.55, .72, 1.1)
class Berry(Obj):
    def build(s): berry(.6, (0, 0, .68), s.o); s.f = Face(s.o, 0, -.6, .7, 1.1)
class House(Obj):
    col = "7F9BD8"
    def build(s):
        box((2.3, 1.8, 2.3), (0, 0, 1.15), M(s.col), s.o, .06); prism([(-1.4, 0), (1.4, 0), (0, 1.0)], 2.1, (0, 0, 2.3), M("3F5596"), s.o, .05); [box((.5, .1, .5), (q * .62, -.9, 1.75), M("CDEBFF"), s.o, .03) for q in (-1, 1)]; s.f = Face(s.o, 0, -.94, 1.05, 1.25)
class Truck(Obj):
    """右向きのトラック。bed=荷台が開いている"""
    def __init__(s, bed): s.bed = bed; super().__init__()
    def build(s):
        b = M("FF6B6B"); box((4.1, 1.5, .3), (0, 0, .55), M("3A3F55"), s.o, .05); box((1.25, 1.45, 1.55), (1.4, 0, 1.4), b, s.o, .15); box((.75, 1.5, .6), (1.6, 0, 1.75), M("CDEBFF"), s.o, .06); box((.25, 1.2, .2), (2.1, 0, .85), GO, s.o, .05)
        if s.bed: box((2.6, 1.5, .75), (-.65, 0, .98), M("E8A95B"), s.o, .05)
        else: box((2.6, 1.6, 2.1), (-.65, 0, 1.75), W_, s.o, .08); box((2.62, 1.62, .3), (-.65, 0, 1.0), M("FF9FB8"), s.o, .03)
        s.f = Face(s.o, -.65, -.78 if s.bed else -.83, 1.0 if s.bed else 1.9, 1.0 if s.bed else 1.5); s.wh = []
        for x in (-1.3, 1.25):
            e = empty((x, -.72, .42), s.o); cyl(.45, .3, (0, 0, 0), M("2A2438"), e, .05, (math.pi / 2, 0, 0)); cyl(.2, .34, (0, 0, 0), M("C9D3FF"), e, .02, (math.pi / 2, 0, 0)); box((.1, .36, .36), (0, 0, 0), M("8E99AB"), e, .01); s.wh.append(e)
    def put(s, loc, t, k=1, v=0, **a):
        super().put((loc[0], loc[1], loc[2] + (.05 * abs(math.sin(t * 24)) if v else 0)), t, k, **a)
        for w in s.wh: w.rotation_euler = (0, t * v, 0)
class Block(Obj):
    def __init__(s, label, col, h, face, fc="1A1420"): s.a = (label, col, h, face, fc); super().__init__()
    def build(s):
        l, c, h, fa, fc = s.a; box((3.3, 1.5, h), (0, 0, h / 2), M(c), s.o, .08);
        if fa: s.f = Face(s.o, .95, -.77, h / 2 + .03, .95)
def gear(r, loc, c):
    e = empty(loc); cyl(r, .35, (0, 0, 0), M(c), e, .04, (math.pi / 2, 0, 0)); cyl(r * .45, .42, (0, 0, 0), W_, e, .03, (math.pi / 2, 0, 0))
    for i in range(10): q = 2 * math.pi * i / 10; box((r * .32, .33, r * .36), (r * 1.08 * math.sin(q), 0, r * 1.08 * math.cos(q)), M(c), e, .03).rotation_euler = (0, q, 0)
    return e

CK, CK2, EG, BR, T1, T2 = Cake(), Cake(), Egg(), Berry(), Truck(True), Truck(False)
CA, CB_, FM, CF = Person(5), Person(2), Person(0), Person(1)
cyl(.95, .07, (0, 0, 1.92), M("F2CF7A"), FM.b); cyl(.5, .42, (0, 0, 2.1), M("F2CF7A"), FM.b, .1); cyl(.51, .1, (0, 0, 1.98), RED, FM.b)
cyl(.42, .5, (0, 0, 2.15), W_, CF.b, .05); ball(.55, (0, 0, 2.45), W_, CF.b, (1, 1, .55))
SG = empty(); box((2.9, .25, 1.15), (0, 0, 0), W_, SG, .1); box((2.65, .29, .92), (0, 0, 0), RED, SG, .06); text("安い!?", .74, (0, -.17, 0), W_, SG)
COIN = []
for i in range(3): e = empty(); cyl(.52, .26, (0, 0, 0), GO2, e, .05); cyl(.42, .3, (0, 0, 0), GO, e, .03); COIN.append(e)
floor(0, "FFF3DC"); A1 = 200; floor(A1 + 4, "DCE6F7", 40); HS = [House() for _ in range(3)]
A3 = 400; floor(A3 + 8, "C9EDB0", 50); HQ = [House() for _ in range(3)]
box((2.6, 2, 2.2), (A3 - 2.4, 2.2, 1.1), M("E0584F"), bevel=.05); prism([(-1.6, 0), (1.6, 0), (.9, .9), (-.9, .9)], 2.3, (A3 - 2.4, 2.2, 2.2), M("8C3A34"), bevel=.05)
A4 = 600; floor(A4, "FFE9F0"); box((16, 1.5, .5), (A4, -.9, .75), M("6B7890"), bevel=.1); [cyl(.26, 1.56, (A4 - 6 + i * 1.2, -.9, .75), M("C9D3FF"), None, .02, (math.pi / 2, 0, 0)) for i in range(11)]; CKS = [Cake() for _ in range(3)]
A4B = 700; floor(A4B, "DCEBFF", 60); POLE = [box((.3, .3, 3), (A4B - 9 + 3.4 * i, 2.4, 1.5), W_, bevel=.03) for i in range(7)]
A5 = 800; floor(A5, "FFF0C9"); BK = [Block("材料", "7BD389", .95, False), Block("会社", "9AA6C4", .8, True), Block("会社", "9AA6C4", .8, True), Block("会社", "9AA6C4", .8, True), Block("利益", "FFD23F", 1.15, True)]
A6 = 1000; floor(A6, "FFE3EA"); GR = [gear(1.5, HIDE, "3A86FF"), gear(1.1, HIDE, "2EC4B6"), gear(1.0, HIDE, "FFB400")]

# ---------- 時間割 ----------
CUT = [s - .12 for s in S]; HIT = .55; H = [at(1, 1, .75), at(2, 0, .35), at(2, 1, .55)]; RDY = at(3, 1); GOO = at(3, 2, -.05); CAR = at(4, 1, -.05)
OUT = [at(5, 0, .12 + .2 * i) for i in range(3)]; FALL = OUT[2] + .22; KEEP = at(5, 1, .55); SYS = at(6, 1, -.02); BREAK = END - .3
json.dump(dict(cut=CUT, hit=HIT, h=H, rdy=RDY, go=GOO, car=CAR, out=OUT, fall=FALL, keep=KEEP, sys=SYS, brk=BREAK), open(f"{W}/events.json", "w"))
wob = lambda t, a, k=6: math.exp(-(t - a) * k) * abs(math.cos((t - a) * 16)) if t > a else 0
EX = [-3.3, 0, 3.9, 7.8]                                             # 卵が止まる場所
def update(t):
    for p in (CA, CB_, FM, CF): p.off()
    for o in [x.o for x in [CK, CK2, EG, BR, T1, T2] + CKS + BK + HS + HQ] + COIN + GR + [SG]: o.location = HIDE
    if t >= BREAK: t -= END                                          # 最後は冒頭の直前の絵に戻る
    if t < CUT[1]:
        q = t - HIT; sh = .1 * math.exp(-q * 6) * math.sin(q * 60) if q > 0 else 0; h = .5 * abs(math.sin(q * 8)) * math.exp(-q * 1.5) if q > 0 else 0
        CK.put((0, -.4, 0), t, 1.25 + .04 * math.sin(t * 6), .2 * wob(t, HIT)); SG.location = (0, -1.5, 3.95 + 6 * (1 - cl(t / HIT)) ** 2 if t > 0 else -60); SG.scale = (1.15,) * 3; SG.rotation_euler = (0, -.07 + .05 * math.sin(t * 7), 0)
        CA.put((-2.35, .1, h), t, 5, k=1.15, arm=1 if q > 0 else None); CB_.put((2.35, .1, h), t, 2, k=1.15, arm=1 if q > 0 else None)
        return [dict(cam=((0, 0, 2.35 + sh), (0, -14 + 1.0 * ease(t, HIT, 1.8), 4.0)), poly=FULL, bg=("burst",), anc=dict(a=(-2.35, 0, 2.9), b=(2.35, 0, 2.9)))]
    if t < CUT[3]:
        x = EX[0]; z = 0; n = sum(t > h for h in H)
        for i, h in enumerate(H):
            e = ease(t, h - .55, .5); x += (EX[i + 1] - EX[i]) * e; z += 1.0 * abs(math.sin(math.pi * 2 * e))
        for i, hs in enumerate(HS): hs.put((A1 + EX[i + 1], .6, 0), t, 1.3, .16 * wob(t, H[i]))
        EG.put((A1 + x, -1.9, z), t, 1.15, .12 * max(wob(t, h) for h in H), 0, n >= 2)
        for i, c in enumerate(COIN):
            if t > H[i]: b = back(t, H[i], .25); c.location = (A1 + x + .07 * math.sin(t * 8 + i), -1.9, z + 1.72 + .3 * i + 1.2 * (1 - b)); c.scale = (1.15,) * 3
        return [dict(cam=((A1 + x + .15, 0, 2.3), (A1 + x + .15, -13.2, 3.9)), poly=FULL, bg=("dots", "D5E3FF", "A5C0F2") if n < 1 else ("burst", "C9D6F5", "AEC1EC") if n < 3 else ("gloom",), anc=dict(eg=(A1 + x, -1.9, z + 1.5), hs=(A1 + x, .6, 4.5), **{f"h{i}": (A1 + EX[i + 1], -.4, 3.5) for i in range(3)}))]
    if t < CUT[4]:
        g = cl((t - GOO) / (CUT[4] - GOO)); x = A3 + 1.25 + 20.3 * g ** 1.6; v = t > GOO
        T1.put((x, -.9, 0), t, 1.08, 14 if v else 0, sq=.08 * wob(t, RDY + .45)); FM.put((A3 - 1.95, -.3, .3 * abs(math.sin(t * 8)) if v else 0), t, 0, k=1.3, arm=1 if v or t < RDY else None)
        for o, x0, d in ((EG, -1.25, 0), (BR, -.15, .18)):
            e = ease(t, RDY - .1 + d, .45); p = mix((A3 - .3 + d * 7, -2.7, 0), (x + x0 * 1.1, -1.0, 1.2), e); o.put((p[0], p[1], p[2] + 1.6 * math.sin(math.pi * e) + (.1 * abs(math.sin(t * 20 + d * 9)) if v else 0)), t, 1.05)
        for i, h in enumerate(HQ): h.put((A3 + 7.5 + 4 * i, 1.8, 0), t, 1.2, sad=True)
        return [dict(cam=((x - 1.15 + 1.4 * ease(t, GOO, .4), 0, 2.0), (x - 1.15 + 1.4 * ease(t, GOO, .4), -13.4, 3.6)), poly=FULL, bg=("speed",) if v else ("dots", "CDEFFF", "93D4F7"), anc=dict(tr=(x, -1, 3.9), fm=(A3 - 2.0, 0, 3.3), hq=(A3 + 11.5, 1, 4.6), **{f"h{i}": (A3 + 7.5 + 4 * i, .8, 3.3) for i in range(3)}))]
    if t < CUT[5]:
        e = ease(t, CAR, .22); u, d = split(e, 950)
        CF.put((A4, 1.0, 1.5), t, 1, k=1.35, hands=[(-.6, -.5, .9), (.62, -.9, 1.15 + .35 * abs(math.sin(t * 9)))])
        for i, c in enumerate(CKS): x = (i * 3.1 + (t - CUT[4]) * 2.3) % 9.3 - 4.6; c.put((A4 + x, -.95, 1.0), t, .72, .1 * abs(math.sin(t * 9)))
        r = [dict(cam=((A4, 0, 2.5 + .1 * e), (A4, -12.4 + .6 * e, 3.4)), poly=u, bg=("dots", "FFD0DD", "FFA3BC"), anc=dict(cf=(A4, 1, 5.3)))]
        if e > .02:
            T2.put((A4B + .1 + .12 * math.sin(t * 5), -.6, 0), t, 1.08, 14)
            for i, p in enumerate(POLE): p.location.x = A4B - 12 + (3.4 * i - t * 13) % 23.8
            r.append(dict(cam=((A4B, 0, 1.3), (A4B, -12.2, 2.5)), poly=d, bg=("speed",), anc=dict(tk=(A4B, -1, 3.4))))
        return r
    if t < CUT[6]:
        z = .95; BK[0].put((A5, 0, 0), t, 1.15); zs = 1.15
        for i in (1, 2, 3):
            o = ease(t, OUT[i - 1], .4); s_ = 1 if i % 2 else -1; BK[i].put((A5 + s_ * 7.5 * o, -.9 * o, 1.15 * (.95 + .8 * (i - 1)) + 1.2 * math.sin(math.pi * o)) if o < .99 else HIDE, t, 1.15, 0, s_ * 1.3 * o, t > OUT[0] - .1)
        f = cl((t - FALL) / .28) ** 2; top = 1.15 * (.95 + 2.4 * (1 - f)); j = .55 * abs(math.sin((t - KEEP) * 8)) * (t > KEEP); BK[4].put((A5, 0, top + j), t, 1.15 * (1 + .12 * back(t, KEEP, .25) if t > KEEP else 1), .25 * wob(t, FALL + .28), .05 * math.sin(t * 9) if t > KEEP else 0)
        return [dict(cam=((A5, 0, 2.55), (A5, -13.4, 3.6)), poly=FULL, bg=("burst", "FFE0B8", "FFCB8A") if t < FALL + .28 else ("burst",), anc=dict(top=(A5, -.8, top + 1.35), lo=(A5, -.8, 2.6), m=(A5, -.9, .55), p=(A5 - .8, -1.0, top + j + .68), **{f"b{i}": tuple(BK[i].o.location + Vector((-.8, -.95, .46))) for i in (1, 2, 3)}))]
    q = t - SYS; s_ = t > SYS; k = .8 + .5 * back(t, SYS, .3) if s_ else .8 - .06 * ease(t, CUT[6], .8)
    CK2.put((A6 + (0 if s_ else .05 * math.sin(t * 46)), -.7, .3 * abs(math.sin(q * 8)) if s_ else 0), t, k, .2 * wob(t, SYS) if s_ else .08, 0, not s_)
    if s_:
        for g, p, v in zip(GR, ((A6 - 1.75, .9, 3.9), (A6 + 1.3, .9, 4.6), (A6 + 2.35, .9, 2.45)), (1, -1.36, 1.5)): b = back(t, SYS + .05, .3); g.location = p; g.scale = (max(.01, b),) * 3; g.rotation_euler = (0, t * 2.2 * v, 0)
        CA.put((A6 - 2.3, 0, .35 * abs(math.sin(q * 8))), t, 5, k=1.1, arm=1); CF.put((A6 + 2.3, 0, .35 * abs(math.sin(q * 8 + 1))), t, 1, k=1.1, arm=1)
    return [dict(cam=((A6, 0, 2.2), (A6, -13.4, 3.7)), poly=FULL, bg=("burst",) if s_ else ("gloom",), anc=dict(ck=(A6, -1, 2.6)))]
if __name__ == "__main__": run(update)
