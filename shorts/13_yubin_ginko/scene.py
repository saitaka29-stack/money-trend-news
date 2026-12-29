"""郵便で送った銀行：ポストに銀行を押し込む → 山あいの町 → 運賃が高い → 料金くらべ → レンガの行進 → 郵便局が埋まる → 銀行が積み上がる → またポストへ"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from comic_set import *

MAN, PO, FRT = person(1), person(4, True), person(5); BK = Bank(); PS = Post(); CF = Bits(); BR = [Brick() for _ in range(15)]
CO = [coin() for _ in range(9)]; CB = Bits(objs=CO); PC = [parcel("D9A066" if i % 2 else "C58A4E", 1 + .12 * (i % 3)) for i in range(44)]
floor(0, "FFF0C9")
A1 = 200; floor(A1, "CFE8B0"); mount(A1 - 2.6, 5, 3.2, 5.2, "9DB4D8"); mount(A1 + 2.3, 5.4, 3.6, 6.2, "86A0CC"); [house(A1 + x, y, c, r, k) for x, y, c, r, k in ((-2.4, 1.4, "FFE3B0", "B5482F", 1), (2.3, 1.7, "FFD0C0", "6B4226", 1.1), (-.7, 2.6, "E8F0FF", "3A6FD8", .8))]
A2 = 400; floor(A2, "F3DDBB"); WG = grp((A2 + 1.0, .3, 0)); box((3.0, 1.5, .25), (0, 0, .95), M("8A5A3C"), WG); [box((3.0, .12, .5), (0, y, 1.25), M("A06B45"), WG) for y in (-.72, .72)]
WL = []
for x in (-.95, .95):
    w = empty((x, -.86, .55), WG); cyl(.55, .16, (0, 0, 0), M("5A3A28"), w, .02, (math.pi / 2, 0, 0), 28); cyl(.4, .18, (0, 0, 0), M("E0B078"), w, .02, (math.pi / 2, 0, 0), 28); [box((.09, .2, .84), (0, 0, 0), M("5A3A28"), w, 0).rotation_euler.__setitem__(1, r) for r in (0, math.pi / 3, -math.pi / 3)]; WL.append(w)
for i in range(9): box((.8, .5, .36), (A2 + 1.0 + (-.92, 0, .92)[i % 3] * (1 - .12 * (i // 3)), -.2, 1.35 + .38 * (i // 3)), M("C8553D" if i % 2 else "B8472F"))
A3 = 600; floor(A3, "FFF0C9"); C1 = box((1.8, 1.5, 1), (A3 - 1.45, 0, .5), M("6B7890"), bevel=.03); C2 = box((1.8, 1.5, 1), (A3 + 1.45, 0, .5), M("1FBF5B"), bevel=.03)
T1 = grp(); box((1.5, .9, .5), (0, 0, .5), M("8A5A3C"), T1); [cyl(.26, .14, (x, -.5, .26), M("3A2A20"), T1, .02, (math.pi / 2, 0, 0), 20) for x in (-.45, .45)]; F1 = Face(T1, 0, -.46, .55, .85); [box((.5, .4, .28), (x, 0, .88), M("C8553D"), T1) for x in (-.35, .3)]
T2 = parcel("D9A066", 1.35); F2 = Face(T2, .0, -.6, .42, .95)
A4 = 800; floor(A4, "FFE7A8")
A5 = 1000; floor(A5, "D7E3F5"); box((5.0, .3, 4.0), (A5, 2.3, 2.0), M("9FB6DC")); box((5.4, .5, .5), (A5, 2.2, 4.1), M("3A5FA8")); text("POST OFFICE", .42, (A5, 1.92, 4.1), WHITE)
SG = grp(); box((2.7, .14, 1.35), (0, 0, 0), M("FFFFFF"), SG); box((2.9, .1, 1.55), (0, .05, 0), M("E8322E"), SG)
A6 = 1200; floor(A6, "CFE8B0"); mount(A6 - 3.0, 6, 3.4, 5.0, "9DB4D8"); mount(A6 + 3.1, 6.4, 3.8, 5.6, "86A0CC")

CUT = [s - .12 for s in S]; ASM = .55; G2 = at(2, 1, .62); B3 = at(3, 2, .4); R3 = at(3, 2.999, .66, .04); B5 = at(5, 1, .5); N4 = at(4, 1, .15); W1 = at(1, 2.2, .55); H6 = at(6, 2.5, .62); BREAK = END - .36; BLD = CUT[6] + .1
json.dump(dict(w1=W1, cut=CUT, asm=ASM, g2=G2, b3=B3, r3=R3, n4=N4, b5=B5, h6=H6, brk=BREAK, bld=BLD), open(f"{W}/events.json", "w"))
def hook(t, a):
    """a: 0=ポストの真上 → 1=めりこむ"""
    q = t - ASM if a >= 1 else -1; s = squash(t, ASM, .2) if q > 0 else 0; z = 3.3 - 1.25 * a + (.07 * math.sin(t * 24) if q > .3 else 0)
    PS.put((0, 0, 0), t, s, q > 0); BK.put((0, 0, z), t, 1, .78, s * .5, .05 * math.sin(t * 24) if q > .3 else 0)
    MAN.put((-2.35, -1.3, bounce(t, ASM, .5) if q > 0 else 0), t, 1, arm=1, k=.98); PO.put((2.35, -1.3, 0), t, 2, sad=q > 0, arm=1 if q > 0 else 0, k=.98, rot=.06 * math.sin(t * 30) if q > 0 else 0)
    return [dict(cam=((0, 0, 2.6 + (shake(t, ASM, .16) if q > 0 else 0)), (0, -15.6 + (.9 * ease(t, ASM, CUT[1] - ASM) if q > 0 else 0), 4.6)), poly=FULL, bg=("burst",), anc=dict(po=(2.35, -1.3, 2.3), top=(0, 0, 5)))]
def update(t):
    for p in (MAN, PO, FRT): p.off()
    for o in [b.o for b in BR] + PC + [BK.o, PS.o, T1, T2, SG]: o.location = HIDE
    CF.off(); CB.off()
    if t < CUT[1]: return hook(t, cl(t / ASM) ** 2)
    if t < CUT[2]:
        MAN.put((A1 - .2, -1.5, bounce(t, CUT[1] + 1.4, .3)), t, 1, k=1.25, arm=1 if t > CUT[1] + 1.4 else 0); e = ease(t, CUT[1], CUT[2] - CUT[1])
        v = ease(t, W1 - .05, .22); u, d = split(v, 1010); r = [dict(cam=((A1, 0, 2.3 + .3 * v), (A1 + .8 - 1.6 * e, -14.2 + 1.2 * v, 4.0)), poly=u, bg=("dots", "FFE9B8", "FFC98A"), anc=dict(me=(A1 - .2, -1.5, 2.7)))]
        if v > .02: BK.put((A6, 0, .08 * abs(math.sin(t * 8))), t, 1, 1, 0, .03 * math.sin(t * 8)); r.append(dict(cam=((A6, 0, 1.35), (A6, -12.6, 2.6)), poly=d, bg=("burst", "FFD0E4", "FFA9CC")))
        return r
    if t < CUT[3]:
        g = t > G2; WG.location.z = .04 * abs(math.sin(t * 9)); FRT.put((A2 - .9, -1.5, 0), t, 4, arm=1 if g else 0, k=1.12); MAN.put((A2 - 2.5 + (.05 * math.sin(t * 40) if g else 0), -1.7, 0), t, 1, sad=g, k=1.02 , rot=-.12 if g else 0)
        if g: CB.up(t, G2, (A2 - 2.4, -1.9, 2.0), 3.4)
        return [dict(cam=((A2 - .55, 0, 1.9 + shake(t, G2)), (A2 - .55, -14.2 + .5 * ease(t, G2, .3), 3.6)), poly=FULL, bg=("burst", "FFC9B8", "FF9F8A") if g else ("dots", "FFE3A6", "FFC861"), anc=dict(fr=(A2 - .9, -1.5, 2.5), me=(A2 - 2.5, -1.7, 2.3)))]
    if t < CUT[4]:
        h1 = .3 + 3.3 * back(t, CUT[3] + .3, .5) if t > CUT[3] + .3 else .3; h2 = .3 + (1.05 / 2.5 * 3.6 - .3) * back(t, B3, .4) if t > B3 else .3      # 運賃 2.50：1.05（100ポンドあたり）
        for c, h in ((C1, h1), (C2, h2)): c.scale.z = h; c.location.z = h / 2
        T1.location = (A3 - 1.45, 0, h1); F1.set(t, t > R3); T2.location = (A3 + 1.45, 0, h2 + (bounce(t, R3, .5))); F2.set(t); MAN.put((A3 + .1, -1.9, bounce(t, R3, .45)), t, 1, arm=1 if t > R3 else 0, k=.8)
        return [dict(cam=((A3, 0, 2.3), (A3, -14.0 + .8 * ease(t, R3, .4), 3.8)), poly=FULL, bg=("burst",) if t > R3 else ("burst", "A5DCFF", "7CC6F7"), anc=dict(b1=(A3 - 1.45, -.8, .5), b2=(A3 + 1.45, -.8, .5), t2=(A3 + 1.45, 0, h2 + 1.7)))]
    if t < CUT[5]:
        for i, b in enumerate(BR):
            r, c = i // 3, i % 3; u = ((t - CUT[4]) * 2.6 + r * 2.3) % 11.5; b.put((A4 + (c - 1) * 1.75 + (.35 if r % 2 else -.35), 4.5 - u, .1 * abs(math.sin(t * 16 + i))), t, i, 1.1, .05 * math.sin(t * 8 + i), True)
        return [dict(cam=((A4, -1.5, 1.6), (A4 - .5 + ease(t, CUT[4], 3), -14.5, 6.2)), poly=FULL, bg=("speed",), anc=dict(m=(A4, 0, 3)))]
    if t < CUT[6]:
        n = 0
        for i, o in enumerate(PC):
            t0 = CUT[5] + .1 + i * (B5 + .5 - CUT[5]) / 44; l = 0 if i < 18 else 1 if i < 32 else 2; j = i - (0, 18, 32)[l]; m = (6, 5, 4)[l]
            if t < t0 - .4: continue
            z = l * .84 + fall(t, t0, 6, .4) + (j // m) * .0; o.location = (A5 + (j % m - (m - 1) / 2) * 1.12 + (.2 if j // m % 2 else 0), .9 - (j // m) * .95, z); o.rotation_euler = (0, .12 * math.sin(i * 7), .3 * math.sin(i * 3))
        PO.put((A5, -1.35, 1.35 + .9 * ease(t, CUT[5], 1.2) + .1 * math.sin(t * 9)), t, 2, sad=t < B5 + .5, arm=1, k=1.25, rot=.12 * math.sin(t * 12) if t < B5 else 0)
        if t > B5: SG.location = (A5, -2.5, 1.35 + fall(t, B5 + .2, 5, .3)); SG.rotation_euler = (0, .06 + shake(t, B5 + .2, .1), 0)
        return [dict(cam=((A5, 0, 2.2 + shake(t, B5 + .2)), (A5, -14.0 + .6 * ease(t, B5, .3), 4.4)), poly=FULL, bg=("burst", "FFC9B8", "FF9F8A"), anc=dict(po=(A5, -1.3, 4.9), sg=tuple(SG.location)))]
    if t < BREAK:
        a = cl((t - BLD) / (H6 - BLD)); q = t > H6; BK.put((A6, 0, 0), t, a, 1.12, squash(t, H6, .12)); MAN.put((A6 - 2.3, -1.6, bounce(t, H6, .5)), t, 1, arm=1 if q else 0, k=.95); PO.put((A6 + 2.3, -1.6, bounce(t, H6 + .2, .5)), t, 2, arm=1 if q else 0, k=.95)
        if q: CF.up(t, H6, (A6, -1.5, 2.5), 6)
        return [dict(cam=((A6, 0, 2.4 + shake(t, H6)), (A6, -14.6 + .6 * ease(t, H6, .4), 4.0)), poly=FULL, bg=("burst",) if q else ("dots",), anc=dict(top=(A6, 0, 4.8)))]
    return hook(t, 0)
run(update)
