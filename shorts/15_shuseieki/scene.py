"""修正液：打ち間違いの山で泣く秘書 → 金貨の山 → 銀行の机 → 1文字のミスで全部やり直し → 窓に絵を描く人が上から塗る → 白い塗料がミスのオバケを消す → 4750万ドル → 困りごとが商品に変わる → また紙の山"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from comic_set import *

class Typer:
    """タイプライター。紙つき"""
    def __init__(s, c="2EC4B6"):
        s.o = grp(); m = M(c); box((2.5, 1.9, .4), (0, 0, .22), m, s.o, .12); box((2.5, .9, .75), (0, .45, .65), m, s.o, .14); s.cy = empty((0, .35, 1.2), s.o); cyl(.2, 2.7, (0, 0, 0), M("2A2438"), s.cy, .03, (0, math.pi / 2, 0)); [cyl(.27, .16, (x, 0, 0), M("FFD23F"), s.cy, .03, (0, math.pi / 2, 0)) for x in (-1.42, 1.42)]
        s.k = [cyl(.12, .14, ((c_ - 3) * .31 + r * .08, -.25 - r * .28, .52 - r * .06), M("FFF6E3"), s.o, .03, v=16) for r in range(3) for c_ in range(7)]
        s.p = empty((0, .3, 1.25), s.o); box((1.75, .05, 1.5), (0, 0, .75), WHITE, s.p, 0); s.l = [box((1.3, .03, .07), (0, -.03, 1.25 - .22 * i), M("8E99AB"), s.p, 0) for i in range(4)]
    def put(s, loc, t, k=1, typ=True, sq=0, lines=4):
        s.o.location = loc; s.o.scale = (k * (1 + sq * .5), k, k * (1 - sq)); n = int(t * 9)
        for i, o in enumerate(s.k): o.location.z = .52 - (i // 7) * .06 - (.1 if typ and i == n * 5 % 21 else 0)
        s.cy.location.x = s.p.location.x = (.22 - .44 * (t * 1.1 % 1)) if typ else 0
        for i, o in enumerate(s.l): o.location.x = 0 if i < lines else 60
class Typo:
    """打ち間違いのオバケ"""
    def __init__(s, c="FF3B4E"):
        s.o = grp(); m = M(c); ball(.72, (0, 0, .72), m, s.o, (1, .85, 1), 28); s.f = Face(s.o, 0, -.6, .92, 1.5, cheeks=False)
        for q in (-1, 1): bpy.ops.mesh.primitive_cone_add(radius1=.2, depth=.5, location=(q * .42, 0, 1.45), rotation=(0, q * .4, 0), vertices=16); fin(bpy.context.object, M("2A2438"), s.o)
        s.h = [ball(.17, (q * .8, -.15, .7), m, s.o, seg=16) for q in (-1, 1)]; [box((.09, .05, .36), (q * .3, -.62, 1.2), EYE, s.o, 0).rotation_euler.__setitem__(1, q * 1.05) for q in (-1, 1)]
        for r in (.78, -.78): box((.1, .06, .5), (0, -.63, .38), WHITE, s.o, 0).rotation_euler = (0, r, 0)
    def put(s, loc, t, k=1, rot=0, sad=False, sq=0, turn=0, ph=0):
        s.o.location = loc; s.o.scale = (k * (1 + sq * .6), k, k * (1 - sq)); s.o.rotation_euler = (0, rot, turn); s.f.set(t, sad, ph)
        for q, h in zip((-1, 1), s.h): h.location = (q * .85, -.15, .95 + .3 * math.sin(t * 18 + q + ph))
class Fluid:
    """白い塗料のびん"""
    def __init__(s):
        s.o = grp(); cyl(.72, 1.45, (0, 0, .78), M("FFFFFF"), s.o, .1); cyl(.735, .3, (0, 0, .3), M("3A86FF"), s.o, .02); s.c = empty((0, 0, 1.5), s.o); cyl(.42, .5, (0, 0, .28), M("2A2438"), s.c, .06); s.f = Face(s.o, 0, -.73, 1.0, 1.4); s.h = [ball(.17, (q * .85, -.15, .7), WHITE, s.o, seg=16) for q in (-1, 1)]; s.ft = [ball(.17, (q * .3, -.1, .03), M("2A2438"), s.o, (1, 1.3, .8), 14) for q in (-1, 1)]
    def put(s, loc, t, k=1, rot=0, sq=0, up=0, turn=0, ph=0):
        s.o.location = loc; s.o.scale = (k * (1 + sq * .6), k * (1 + sq * .6), k * (1 - sq)); s.o.rotation_euler = (0, rot, turn); s.f.set(t, False, ph)
        for q, h in zip((-1, 1), s.h): h.location = (q * (.88 + .05 * up), -.15, .7 + .75 * up + up * .1 * math.sin(t * 20 + q))
def wad(k, c="FFFFFF", seed=0):
    """丸めた紙"""
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=k); o = bpy.context.object; rr = random.Random(seed)
    for v in o.data.vertices: v.co *= rr.uniform(.78, 1.12)
    o = fin(o, M(c)); o.data.shade_flat(); o.location = HIDE; return o
def brush():
    e = grp(); cyl(.07, 1.3, (0, 0, .95), M("C98A4B"), e, v=12); cyl(.13, .22, (0, 0, .3), M("9AA6B8"), e, v=16); ball(.17, (0, 0, .06), WHITE, e, (1, .7, 1.4), 16); return e

BET, PNT, BOSS = person(5), person(0), person(1); TY = Typer(); TY2 = Typer("FF9F5A"); MO = [Typo() for _ in range(4)]; FL = Fluid(); FLS = [Fluid() for _ in range(4)]; BRU = brush()
WD = [wad(.3 + .1 * (i % 4), "FFFFFF" if i % 3 else "E6EAF5", i) for i in range(46)]; CS = [coin(.36) for _ in range(46)]; CB = Bits(objs=[coin(.3) for _ in range(20)]); CF = Bits()
SMK = [ball(.5, HIDE, WHITE, seg=16) for _ in range(9)]
floor(0, "FFF0C9")
def desk(x): box((5.2, 2.2, .24), (x, -.2, 1.02), M("B97A48"), bevel=.05); [box((.3, 1.7, .95), (x + q * 2.2, -.2, .48), M("8A5A3C")) for q in (-1, 1)]
A1 = 200; floor(A1, "E8E0F2"); box((9, .3, 7), (A1, 3.4, 3.5), M("F5D9B8"), bevel=0); desk(A1); [cyl(.24, 7, (A1 + x, 2.9, 3.5), M("FFF1D6"), v=20) for x in (-2.6, 2.6)]; box((3.4, .1, 1.15), (A1, 3.15, 5.0), M("1F3A5F"), bevel=.05); text("BANK", 1.0, (A1, 3.07, 5.0), M("FFD23F"))
A2 = 400; floor(A2, "D9E6FF"); desk(A2); A2b = 480; floor(A2b, "E3E0F0")
A3 = 600; floor(A3, "D8E8C8"); box((4.0, .3, 4.6), (A3 + .7, 1.4, 3.0), M("8A5A3C")); box((3.5, .34, 4.1), (A3 + .7, 1.38, 3.0), M("BFE9FF"), bevel=0)
STAR = lambda r: [(r * (1 if i % 2 == 0 else .45) * math.sin(math.pi * i / 5), r * (1 if i % 2 == 0 else .45) * math.cos(math.pi * i / 5)) for i in range(10)][::-1]
for x, z, r, c in ((-.7, 4.4, .42, "FFD23F"), (1.0, 4.4, .3, "FF7BAC"), (1.9, 1.9, .4, "FFD23F")): prism(STAR(r), .06, (A3 + x, 1.16, z), M(c), None, 0)
bpy.ops.mesh.primitive_cone_add(radius1=.85, depth=1.5, location=(A3 - .35, 1.1, 2.9), vertices=7); fin(bpy.context.object, M("2FB344")).data.shade_flat()
MIS = [ball(.34 + .08 * (i % 2), (A3 + .4 + .32 * i, 1.12, 3.15 - .2 * (i % 2)), M("5A3A28"), None, (1.2, .2, .8), 16) for i in range(3)]; COV = [ball(.5, HIDE, M("BFE9FF"), None, (1.2, .3, .85), 18) for _ in range(3)]
LAD = grp((A3 + 2.15, .3, 0)); [box((.12, .12, 2.1), (x, 0, 1.05), M("E0B078"), LAD) for x in (-.5, .5)]; [box((1.0, .12, .1), (0, 0, z), M("E0B078"), LAD) for z in (.4, .95, 1.5, 2.05)]
BLB = grp(); ball(.42, (0, 0, .55), M("FFE03A"), BLB); cyl(.2, .3, (0, 0, .08), M("9AA6B8"), BLB, v=16)
A4 = 800; floor(A4, "D9E6FF"); A5 = 1000; floor(A5, "FFF0C9"); A6 = 1200; floor(A6, "FFE3EA")

CUT = [s - .12 for s in S]; ASM = at(0, 1, .56) - .05; TY1 = at(2, 1.1, .3); B2 = at(2, 2, .62, -.05); PAINT = at(3, 2.4, .62); IDEA = at(3, 3.55, .86); BR4 = at(4, 1.35, .3); GON = at(4, 1.95, .44); NEW = at(4, 3.0, .74); M5 = at(5, 1.2, .55); H6 = at(6, 1.1, .5); BREAK = END - .36
json.dump(dict(cut=CUT, asm=ASM, ty=TY1, b2=B2, paint=PAINT, idea=IDEA, br=BR4, gone=GON, new=NEW, m5=M5, h6=H6, brk=BREAK), open(f"{W}/events.json", "w"))
def heap(objs, x0, t=None, t0=0, wid=5.4, stand=False):
    """山積み。t0 があれば降ってくる"""
    n = 0
    for l, m in enumerate((12, 10, 9, 7, 5, 3)):
        for j in range(m):
            if n >= len(objs): return
            a = (j + .5) / m - .5; x, y, z = x0 + a * wid * (1 - l * .15), .7 + .75 * math.cos(a * 3) * (1 - l * .12) - (j % 2) * .5, .28 + l * .47
            f = 0 if t is None else fall(t, t0 + .1 + n * .012, 6, .3); objs[n].location = (x, y, z + f) if t is None or t > t0 - .2 + n * .012 else HIDE; objs[n].rotation_euler = (0, n * 1.3, .5 * math.sin(n * 2)); n += 1
def hook(t, a):
    q = t - ASM if a else -1
    if q < 0:
        heap(WD, 0); BET.put((0, -1.5, 0), t, 2, sad=True, k=1.35, hands=[(-.3, -.52, 1.2), (.3, -.52, 1.2)], rot=.05 * math.sin(t * 16)); [m.put((x, -.6, z + .15 * abs(math.sin(t * 9 + i))), t, .72, .15 * math.sin(t * 10 + i), ph=i) for i, (m, x, z) in enumerate(zip(MO, (-2.1, 2.1), (.9, 1.0)))]
    else: heap(CS, 0, t, ASM, 6.0); BET.put((0, -1.5, .0 + bounce(t, ASM, .6)), t, 2, arm=1, k=1.35, sq=squash(t, ASM)); CB.up(t, ASM, (0, -1.6, 2.5), 6)
    return [dict(cam=((0, 0, 2.3 + (shake(t, ASM, .16) if q > 0 else 0)), (0, -14.4 + (.8 * ease(t, ASM, .8) if q > 0 else 0), 4.0)), poly=FULL, bg=("burst",) if q > 0 else ("gloom",), anc=dict(me=(0, -1.5, 3.1)))]
def update(t):
    for p in (BET, PNT, BOSS): p.off()
    for o in [m.o for m in MO] + [f.o for f in [FL, TY, TY2] + FLS] + [BRU, BLB] + WD + CS + SMK + COV: o.location = HIDE
    CB.off(); CF.off()
    if t < CUT[1]: return hook(t, True)
    if t < CUT[2]:
        TY.put((A1 + .3, -.45, 1.14), t, .85); h = lambda q: .1 * abs(math.sin(t * 14 + q)); BET.put((A1 - 1.7, -1.6, 0), t, 2, hands=[(-.5, -.35, .95 + h(0)), (.72, -.35, 1.25 + h(1.5))], k=1.35); BOSS.put((A1 + 2.35, 1.4, 0), t, 1, k=1.25); e = ease(t, CUT[1], 3)
        return [dict(cam=((A1, 0, 2.5), (A1 + .7 - 1.4 * e, -14.0 + .6 * e, 4.4)), poly=FULL, bg=("dots",), anc=dict(me=(A1 - 1.7, -1.6, 2.9)))]
    if t < CUT[3]:
        e = ease(t, B2, .22); u, d = split(e, 1000); q = t - TY1; TY.put((A2, -.3, 1.14), t, 1.35, q < 0, squash(t, TY1, .1))
        if q > 0: MO[0].put((A2 + .15, -.9, 2.7 + 1.0 * back(t, TY1, .3)), t, 1.05 * max(.05, back(t, TY1, .3)), .12 * math.sin(t * 12))
        r = [dict(cam=((A2, 0, 2.7 + shake(t, TY1) + .35 * e), (A2, -12.8, 4.4)), poly=u, bg=("burst", "FFB3A8", "FF8577") if q > 0 else ("dots",), anc=dict(mo=(A2, -1, 5.6)))]
        if e > .02:
            BET.put((A2b - 1.2, -.7, 0), t, 2, sad=True, arm=1, k=1.15, rot=.08 * math.sin(t * 18))
            for i, o in enumerate(WD[:22]):
                v = (t - B2) * 1.6 + i / 22; u_ = v % 1; o.location = (A2b - .6 + 3.2 * u_ + .3 * math.sin(i), -.9 + .6 * math.sin(i * 5), 1.6 + 3.2 * u_ - 4.4 * u_ * u_) if i < 9 else (A2b + .5 + (i % 5) * .5, .2 - .3 * (i % 3), .3 + .5 * ((i - 9) // 5)); o.rotation_euler = (t * 5 * (i < 9), i, 0)
            r.append(dict(cam=((A2b + .1, 0, 1.35), (A2b + .1, -11.4, 2.6)), poly=d, bg=("gloom",), anc=dict(me=(A2b - 1.2, -.7, 2.6))))
        return r
    if t < CUT[4]:
        w = cl((t - PAINT) / max(.4, IDEA - PAINT - .15)); PNT.put((A3 + 2.15, -.0, 1.95), t, 0, k=.95, hands=[(-.75 - .1 * math.sin(t * 13), .1, 1.25 + .2 * math.cos(t * 13)), (.56, -.1, .75)]); BRU.location = (A3 + .85 - .1 * math.sin(t * 13), .55, 3.2 + .2 * math.cos(t * 13)); BRU.rotation_euler = (0, .9 + .2 * math.sin(t * 13), 0)
        for i, o in enumerate(COV):
            g = cl(w * 3 - (2 - i)); o.location = (A3 + .4 + .32 * i, 1.04, 3.15 - .2 * (i % 2)) if g > 0 else HIDE; o.scale = (1.3 * g, .3, 1.0 * g)
        q = t > IDEA; BET.put((A3 - 1.5, -1.8, bounce(t, IDEA, .4)), t, 2, k=1.35, arm=1 if q else 0)
        if q: BLB.location = (A3 - 1.5, -1.8, 3.55 + .12 * math.sin(t * 9)); BLB.scale = (1.2 * back(t, IDEA, .25),) * 3
        z = ease(t, CUT[3], IDEA - CUT[3]) * .8
        return [dict(cam=((A3 + .1, 0, 2.6), (A3 + .1, -14.6 + z, 4.0)), poly=FULL, bg=("burst",) if q else ("dots",), anc=dict(me=(A3 - 1.5, -1.8, 3.0), mis=(A3 + .7, 1, 3.8), p=(A3 + 2.15, 0, 4.0)))]
    if t < CUT[5]:
        if t < NEW:
            g = ease(t, CUT[4] + .1, .3); p = cl((t - BR4) / (GON - BR4)); al = t < GON
            if al: MO[0].put((A4 + 1.15 + (.06 * math.sin(t * 50) if p > 0 else 0), -.4, 0), t, 1.75, .1 * math.sin(t * 9), p > 0)
            FL.put((A4 - 4.3 + 2.6 * g, -1.0, bounce(t, CUT[4], .15, 9)), t, 1.35, .1 * math.sin(t * 9), turn=.25); a = math.sin((t - BR4) * 16)
            if p > 0 or al: BRU.location = (A4 + .55 + 1.0 * a * (p > 0), -2.1, (2.9 if p <= 0 else 2.6 - 2.0 * p)); BRU.rotation_euler = (0, .5 + .35 * a, 0); BRU.scale = (2.0,) * 3
            for i, o in enumerate(SMK):
                v = cl(p * 9 - i) if al else 1; o.location = (A4 + 1.15 + (i % 3 - 1) * .8, -1.65, 2.75 - (i // 3) * 1.05) if v > 0 and (al or t < GON + .2) else HIDE; k_ = v * (1.25 if al else max(0, 1.25 - (t - GON) * 6)); o.scale = (1.5 * k_ + .001, .35, 1.3 * k_ + .001)
            return [dict(cam=((A4, 0, 2.3 + shake(t, GON)), (A4, -13.6, 3.8)), poly=FULL, bg=("burst", "FFB3A8", "FF8577") if al else ("burst", "A5DCFF", "7CC6F7"), anc=dict(mo=(A4 + 1.15, -1, 3.6)))]
        FL.put((A4, -.8, fall(t, NEW + .1, 3, .2)), t, 1.75, .06 * math.sin(t * 8), squash(t, NEW + .1), up=1); CF.up(t, NEW + .1, (A4, -1.8, 2.5), 6)
        BET.put((A4 - 2.3, -1.4, bounce(t, NEW, .4)), t, 2, arm=1, k=1.0)
        return [dict(cam=((A4, 0, 2.3 + shake(t, NEW + .1)), (A4, -13.4, 3.8)), poly=FULL, bg=("burst",), anc=dict(fl=(A4, -.8, 4.4)))]
    if t < CUT[6]:
        q = t > M5; heap(CS, A5, t, CUT[5] + .15, 6.2); BET.put((A5, -.9, 2.3 * ease(t, CUT[5] + .2, .7) + bounce(t, M5, .5)), t, 2, arm=1, k=1.3)
        for i, f in enumerate(FLS): f.put((A5 + (-2.4, -1.35, 1.35, 2.4)[i], -2.2 + .2 * (i in (1, 2)), bounce(t + i * .12, M5, .4)), t, .72, ph=i, up=1 if q else 0)
        if q: CB.rain(t, M5, (A5, -1.8, 0), 6, 8, 5)
        return [dict(cam=((A5, 0, 2.7 + shake(t, M5, .18)), (A5, -14.6 + .8 * ease(t, M5, .3), 4.4)), poly=FULL, bg=("burst",) if q else ("burst", "A5F0E0", "5AD6C0"), anc=dict(me=(A5, -1, 5.5)))]
    if t < BREAK:
        q = t - H6; BET.put((A6 - 2.2, -1.5, bounce(t, H6, .5)), t, 2, arm=1 if q > 0 else 0, k=1.0, sad=q < 0); PNT.put((A6 + 2.2, -1.5, bounce(t, H6 + .15, .6)), t, 0, arm=1 if q > 0 else 0, k=1.0)
        if q < 0: MO[0].put((A6, -.6, .1 * abs(math.sin(t * 9))), t, 1.6 * (1 - .8 * ease(t, H6 - .15, .15)), .1 * math.sin(t * 9), False, .3 * ease(t, H6 - .15, .15))
        else: FL.put((A6, -.6, 0), t, 1.75 * max(.1, back(t, H6, .25)), 0, squash(t, H6, .14), up=1); CF.up(t, H6, (A6, -1.8, 2.5), 6)
        return [dict(cam=((A6, 0, 2.3 + shake(t, H6)), (A6, -14.2 + .7 * ease(t, H6, .3), 3.9)), poly=FULL, bg=("burst",) if q > 0 else ("gloom",), anc=dict(mo=(A6, -1, 3.6)))]
    return hook(t, False)
run(update)
