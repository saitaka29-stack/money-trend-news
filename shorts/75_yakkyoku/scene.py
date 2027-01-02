"""薬局：ぐるぐる回る時計 → 袋に入れるだけ？ → 3つの確認 → 医者に電話 → 10枚中8枚が変わる → 時計がまちがいを止める → 2人の目 → 冒頭へ"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from comic import *
import comic_cast
comic_cast.CL[4] = "F4F8FF"                                          # 白衣
from comic_cast import *
P = json.load(open(f"{W}/phrases.json"))
at = lambda i, j, k=0: S[i] + P[i][j][0] + k
W_, GR_, RED, BL, NV = M("FFFFFF"), M("22B573"), M("FF4D5E"), M("3A86FF"), M("26356B")
def floor(x, c): box((18, 13, .3), (x, -2.5, -.15), M(c), bevel=0)
def torus(R_, r, loc, m, p):
    bpy.ops.mesh.primitive_torus_add(major_radius=R_, minor_radius=r, location=loc, rotation=(math.pi / 2, 0, 0), major_segments=36); return fin(bpy.context.object, m, p)
class Obj:
    def __init__(s, *a): s.o = empty(); s.f = None; s.build(*a)
    def put(s, loc, t, k=1, sq=0, rot=0, sad=False, turn=0):
        s.o.location = loc; s.o.scale = (k * (1 + sq * .6), k * (1 + sq * .6), k * (1 - sq)); s.o.rotation_euler = (0, rot, turn)
        if s.f: s.f.set(t, sad)
class Cap(Obj):
    """カプセルの薬"""
    def build(s, c, c2="FFFFFF", ink=EYE): cyl(.5, .6, (0, 0, .8), M(c2), s.o, 0); ball(.5, (0, 0, .5), M(c2), s.o, seg=32); cyl(.53, .5, (0, 0, 1.33), M(c), s.o, .02); ball(.53, (0, 0, 1.56), M(c), s.o, seg=32); s.f = Face(s.o, 0, -.48, .72, 1.05, ink)
class Bag(Obj):
    def build(s): box((1.7, .9, 1.9), (0, 0, .95), W_, s.o, .05); box((1.5, .7, .06), (0, 0, 1.91), M("B9C2CF"), s.o, 0); box((1.72, .92, .22), (0, 0, 1.5), GR_, s.o, .02); s.f = Face(s.o, 0, -.48, .8, 1.35)
class Clock(Obj):
    def build(s):
        R_ = (math.pi / 2, 0, 0); cyl(1.3, .35, (0, 0, 0), M("FF8A3D"), s.o, .08, R_); cyl(1.1, .4, (0, 0, 0), W_, s.o, .02, R_); [ball(.3, (q * .85, 0, 1.18), M("FFD23F"), s.o) for q in (-1, 1)]
        for i in range(12): a = math.pi * i / 6; box((.08, .1, .2), (.94 * math.sin(a), -.2, .94 * math.cos(a)), NV, s.o, 0).rotation_euler = (0, a, 0)
        s.f = Face(s.o, 0, -.24, -.3, 1.35); s.h = [empty((0, -.27 - .05 * i, .12), s.o) for i in (0, 1)]; box((.12, .06, .56), (0, 0, .26), NV, s.h[0], .02); box((.09, .06, .82), (0, 0, .39), RED, s.h[1], .02); ball(.1, (0, -.33, .12), NV, s.o)
    def put(s, loc, t, spin=0, **a): super().put(loc, t, **a); s.h[1].rotation_euler = (0, spin, 0); s.h[0].rotation_euler = (0, spin / 12 + 1.1, 0)
class Paper(Obj):
    """処方箋。表=白 裏=オレンジ（変わった）"""
    def build(s):
        box((1.15, .08, 1.5), (0, .04, .75), W_, s.o, .03); box((1.15, .08, 1.5), (0, .125, .75), M("FF9F1C"), s.o, .03); [box((.8 - .2 * i, .03, .09), (-.05 - .1 * i, -.01, 1.25 - .2 * i), M("8FA4C8"), s.o, 0) for i in (0, 1)]
        s.f = Face(s.o, 0, -.03, .55, .95); s.g = empty((0, .165, 0), s.o); s.g.rotation_euler = (0, 0, math.pi); s.f2 = Face(s.g, 0, -.03, .55, .95); line([(-.28, -.04, 1.2), (-.08, -.04, 1.02), (.32, -.04, 1.38)], .06, W_, s.g)
    def put(s, loc, t, **a): super().put(loc, t, **a); s.f2.set(t)
class Mag(Obj):
    def build(s): torus(.72, .12, (0, 0, 0), NV, s.o); cyl(.11, 1.1, (.88, 0, -.88), M("FFB400"), s.o, .03, (0, -math.pi / 4, 0))
class Phone(Obj):
    def build(s): line([(.28 * math.cos(a) - .1, 0, .5 * math.sin(a)) for a in (-1.2, -.7, 0, .7, 1.2)], .11, BL, s.o); [ball(.2, (-.06, 0, q * .5), BL, s.o, (1.1, 1.1, .8)) for q in (-1, 1)]
def check(loc): e = empty(loc); line([(-.34, 0, .02), (-.1, 0, -.24), (.42, 0, .4)], .12, GR_, e); return e
def white(p, kind):
    """白衣の飾り。kind=p 薬剤師（緑十字・めがね）/ d 医者（額の鏡・聴診器）"""
    if kind == "p":
        for a in ((.3, .08, .1), (.1, .08, .3)): box(a, (.2, -.43, .78), GR_, p.b, .01)
        for q in (-1, 1): torus(.2, .032, (q * .235, -.56, 1.42), NV, p.b)
    else: torus(.52, .05, (0, 0, 1.72), NV, p.b).rotation_euler = (0, 0, 0); cyl(.2, .08, (0, -.52, 1.78), M("C9D3FF"), p.b, .02, (math.pi / 2, 0, 0)); line([(-.24, -.4, 1.02), (-.18, -.46, .72), (0, -.48, .58), (.18, -.46, .72), (.24, -.4, 1.02)], .04, NV, p.b); ball(.1, (0, -.5, .52), M("8E99AB"), p.b)

PH, PH2, DR, PT = Person(4), Person(16), Person(10), Person(5); white(PH, "p"); white(PH2, "p"); white(DR, "d")
CLK, BAG, BAD = Clock(), Bag(), Cap("5A4B8C", "8D7CC9", WHITE); CP = [Cap("FF4D5E"), Cap("3A86FF"), Cap("FFB400")]; PP = [Paper() for _ in range(10)]; MG, MG2, FN, FN2 = Mag(), Mag(), Phone(), Phone()
CHK = [check(HIDE) for _ in range(3)]; BOLT = prism([(-.1, .7), (.35, .7), (.08, .15), (.4, .15), (-.25, -.75), (0, -.08), (-.32, -.08)][::-1], .2, HIDE, M("FFE03A"), None, .03)
def counter(x, y=-.5): box((7, 1.3, 1.25), (x, y, .62), M("BFE8D6"), bevel=.06); box((7.2, 1.5, .18), (x, y, 1.32), W_, bevel=.05)
floor(0, "E9F7F0"); counter(3.9, .3); BN = box((2.3, 1.0, .3), (-1.75, -.55, .62), M("FF9F6B"), bevel=.08); [box((.2, .8, .5), (-1.75 + q * .85, -.55, .25), M("8C5A3C"), bevel=.03) for q in (-1, 1)]
A1 = 200; floor(A1, "FFF3DC"); counter(A1)
A2 = 400; floor(A2, "DCEBFF"); box((7.5, 2.2, 1.9), (A2, .9, .95), M("9DB7F2"), bevel=.08); BD = empty((A2 + 1.05, .3, 1.9)); box((2.9, .16, 3.3), (0, 0, 1.75), M("E8A95B"), BD, .06); box((2.55, .2, 2.95), (0, -.02, 1.7), W_, BD, .03); [box((1.25, .05, .17), (-.4, -.13, 2.65 - .9 * i), M("8FA4C8"), BD, .01) for i in range(3)]
A3 = 600; floor(A3, "FFE9F0"); A3B = 700; floor(A3B, "DFF3FF"); A4 = 800; floor(A4, "FFF0C9"); A5 = 1000; floor(A5, "E4E0F7"); A6 = 1200; floor(A6, "D9F5EC"); counter(A6, -.9)

# ---------- 時間割 ----------
CUT = [s - .12 for s in S]; HIT = .55; IN = at(1, 0, .75); NOT = at(1, 1, -.02); K = [at(2, 0, .55), at(2, 1, .6), at(2, 2, .5)]; Q2 = at(2, 1, -.05); Q3 = at(2, 2, -.05)
ODD = at(3, 0, .1); TEL = at(3, 1, -.05); EIGHT = at(4, 1, 1.02); BLOCK = at(5, 1, .05); TWO = at(6, 1, -.02); BREAK = END - .3
json.dump(dict(cut=CUT, hit=HIT, inn=IN, no=NOT, k=K, q2=Q2, q3=Q3, odd=ODD, tel=TEL, eight=EIGHT, block=BLOCK, two=TWO, brk=BREAK), open(f"{W}/events.json", "w"))
wob = lambda t, a, k=6: math.exp(-(t - a) * k) * abs(math.cos((t - a) * 16)) if t > a else 0
ALL = [CLK, BAG, BAD, MG, MG2, FN, FN2] + CP + PP
def update(t):
    for p in (PH, PH2, DR, PT): p.off()
    for o in [x.o for x in ALL] + CHK + [BOLT]: o.location = HIDE
    if t >= BREAK: t -= END
    if t < CUT[1]:
        q = t - HIT; sh = .1 * math.exp(-q * 6) * math.sin(q * 60) if q > 0 else 0; k = 1.0 + .18 * back(t, HIT, .25) if q > 0 else 1.0
        CLK.put((.1, .6, 4.0 + .06 * math.sin(t * 5)), t, t * 11, k=k, sq=.15 * wob(t, HIT), rot=.06 * math.sin(t * 9)); PT.put((-1.75, -.7, .62), t, 5, k=1.25, sit=True, sad=q > 0, rot=-.06 * (q > 0))
        PH.put((2.0, .95, .55), t, 4, k=1.2, hands=[(-.55, -.6, .95 + .12 * math.sin(t * 20)), (.55, -.6, .95 - .12 * math.sin(t * 20))]); BAG.put((1.75, -.1, 1.4), t, k=.42)
        return [dict(cam=((0, 0, 2.5 + sh), (0, -13.8 + 1.0 * ease(t, HIT, 1.8), 3.9)), poly=FULL, bg=("burst",), anc=dict(pt=(-1.75, -.7, 3.3), ph=(2.0, .9, 3.4)))]
    if t < CUT[2]:
        q = t - NOT; e = ease(t, IN - .5, .5); no = q > 0; PH.put((A1 - 1.35, .75, .55 + (.3 * abs(math.sin(q * 9)) * math.exp(-q * 2) if no else 0)), t, 4, k=1.45, arm=1 if no else None, hands=None if no else [(-.55, -.55, .95), (.6, -.6, 1.0 + .5 * (1 - e))])
        BAG.put((A1 + 1.35 + (.08 * math.sin(t * 50) * math.exp(-q * 3) if no else 0), -.5, 1.41), t, k=1.1, sq=.14 * wob(t, IN), sad=no); p = mix((A1 - .2, -.9, 1.41), (A1 + 1.35, -.45, 2.1), e)
        if e < .98: CP[0].put((p[0], p[1], p[2] + 1.9 * math.sin(math.pi * e)), t, k=.9 - .15 * e, rot=e * 6.28)
        return [dict(cam=((A1, 0, 2.5), (A1, -12.6 + .5 * ease(t, NOT, .2), 3.7)), poly=FULL, bg=("dots", "FFE3A6", "FFC861") if not no else ("burst", "FFB3B3", "FF8A8A"), anc=dict(bag=(A1 + 1.35, -.9, 3.6)))]
    if t < CUT[3]:
        zz = [2.65, 1.75, .85]; zc = zz[0] + (zz[1] - zz[0]) * ease(t, Q2 - .1, .25) + (zz[2] - zz[1]) * ease(t, Q3 - .1, .25)
        PH.put((A2 - 1.6, .3, 1.9), t, 4, k=1.3, hands=[(-.55, -.4, .8), (.85, -.75, .55 + .3 * zc)]); MG.put((A2 + .55 + .25 * math.sin(t * 6), -.35, 1.9 + zc), t, k=.8)
        for c, h, z in zip(CHK, K, zz):
            if t > h: c.location = (A2 + 1.95, -.05, 1.9 + z); c.scale = (max(.01, back(t, h, .22)),) * 3
        d = ease(t, Q2 - .05, .2) * (1 - ease(t, K[1] + .05, .25))
        for i, c in enumerate(CP):
            x = (-1.7, 0, 1.7)[i]; fight = d > .5 and i < 2
            if i < 2: x += ((-.72, .72)[i] - x) * d
            c.put((A2 + x + (.05 * math.sin(t * 45) if fight else 0), -1.9, (-6 * d if i == 2 else 0) + .4 * abs(math.sin(t * 7 + i * .8)) * (1 - d)), t, k=.95, sad=fight)
        if d > .5: BOLT.location = (A2, -2.1, 1.75 + .1 * math.sin(t * 30)); BOLT.scale = (1.0 + .2 * math.sin(t * 25),) * 3
        return [dict(cam=((A2, 0, 2.75), (A2, -13.6, 4.0)), poly=FULL, bg=("burst", "BFD9FF", "97BEF8") if d < .5 else ("burst", "FFC7A8", "FF9F7A"), anc=dict(ph=(A2 - 1.6, 0, 5.2), bd=(A2 + 1.05, 0, 5.5)))]
    if t < CUT[4]:
        e = ease(t, TEL - .02, .22); u, d = split(e, 950); o = t > ODD
        PH.put((A3 - 1.2, 0, .25 * abs(math.sin((t - ODD) * 9)) * math.exp(-(t - ODD) * 3) if o else 0), t, 4, k=1.55, sad=o and e < .5, hands=[(-.55, -.55, .8), (.62, -.62, 1.35) if e > .5 else (.7, -.6, .9)]); PP[0].put((A3 + 1.2, -.5, .35 + .08 * math.sin(t * 7)), t, k=1.55, sad=o, rot=.08 * math.sin(t * 12) if o else 0)
        if e > .5: FN.put((A3 - .25, -1.0, 2.15), t, k=.95, rot=.2)
        r = [dict(cam=((A3, 0, 1.95 - .1 * e), (A3, -11.6, 3.0)), poly=u, bg=("dots", "FFD0DD", "FFA3BC") if not o else ("burst", "FFC7A8", "FF9F7A"), anc=dict(ph=(A3 - 1.2, -.5, 3.6), pp=(A3 + 1.2, -.6, 2.9)))]
        if e > .02:
            DR.put((A3B + 1.0, 0, 0), t, 10, k=1.5, hands=[(-.62, -.62, 1.35), (.6, -.5, .8)]); FN2.put((A3B + .05, -1.0, 2.1), t, k=.95, turn=math.pi, rot=.2)
            r.append(dict(cam=((A3B, 0, 1.6), (A3B, -11.6, 2.5)), poly=d, bg=("dots", "BFE9FF", "7FC4F5"), anc=dict(dr=(A3B + 1.0, -.5, 3.4))))
        return r
    if t < CUT[5]:
        for i, p in enumerate(PP):
            b0 = CUT[4] + .05 + i * .05; f = ease(t, EIGHT + .05 * i, .3) if i < 8 else 0; x, z = (i % 5 - 2) * 1.24, 2.35 - 2.0 * (i // 5)
            if t > b0: p.put((A4 + x, -1, z + .15 + .07 * math.sin(t * 6 + i) + .5 * math.sin(math.pi * f)), t, k=.98 * max(.01, back(t, b0, .25)), turn=math.pi * f)
        h = t > EIGHT; return [dict(cam=((A4, 0, 2.3), (A4, -13.9 + .5 * ease(t, EIGHT, 1), 3.3)), poly=FULL, bg=("dots", "FFF0B8", "FFDB70") if not h else ("burst",), anc=dict(top=(A4, -1, 4.2)))]
    if t < CUT[6]:
        q = t - BLOCK; h = q > 0; a = cl((t - CUT[5]) / (BLOCK - CUT[5])); sh = .12 * math.exp(-q * 6) * math.sin(q * 60) if h else 0
        x = A5 - 3.6 + 1.7 * a ** 1.3 if not h else A5 - 1.9 - 3.3 * ease(t, BLOCK, .5)
        BAD.put((x, -1.2, .35 * abs(math.sin(t * 11)) if not h else 2.2 * math.sin(math.pi * cl(q / .5))), t, k=1.35, rot=.15 if not h else -5 * cl(q / .6), sad=True)
        CLK.put((A5 - .25, -1.0, 1.55 + 11 * (1 - cl((q + .22) / .22) ** 2)), t, t * 3, k=1.1, sq=.2 * wob(t, BLOCK)); PT.put((A5 + 2.15, 0, .35 * abs(math.sin(q * 8)) if q > .3 else 0), t, 5, k=1.3, sad=not h, arm=1 if q > .3 else None, rot=.06 * math.sin(t * 40) if not h else 0)
        return [dict(cam=((A5, 0, 2.3 + sh), (A5, -13.0, 3.7)), poly=FULL, bg=("gloom",) if not h else ("burst",), anc=dict(bad=(x, -1.2, 2.9), pt=(A5 + 2.15, 0, 3.3)))]
    q = t - TWO; h = q > 0; e = ease(t, TWO - .15, .3)
    PH.put((A6 - 1.15 - .75 * e, .5, 1.0), t, 4, k=1.35, hands=[(-.55, -.5, .85), (.6, -.65, .95)])
    if e > 0: PH2.put((A6 + 1.95 + 5 * (1 - e), .5, 1.0), t, 2, k=1.35, hands=[(-.6, -.65, .95), (.55, -.5, .85)])
    PP[0].put((A6 + .03 + .55 * (1 - e), -1.45, 1.45), t, k=1.15, sq=.1 * wob(t, TWO)); MG.put((A6 + .35 - .95 * e + .15 * math.sin(t * 6) * (1 - e), -1.75, 2.0 + .08 * math.sin(t * 6)), t, k=.58, turn=math.pi)
    if e > .02: MG2.put((A6 + .68 + 5 * (1 - e), -1.75, 2.0 + .08 * math.sin(t * 6 + 1)), t, k=.58)
    for c, x, d in zip(CHK, (-1.3, 1.3), (.3, .5)):
        if q > d: c.location = (A6 + x * 1.35, -.6, 5.3); c.scale = (1.6 * max(.01, back(t, TWO + d, .22)),) * 3
    return [dict(cam=((A6, 0, 2.5), (A6, -12.8, 3.8)), poly=FULL, bg=("burst", "A5F0E0", "5AD6C0") if not h else ("burst",), anc=dict(ph=(A6 - 1.55, 0, 3.7)))]
if __name__ == "__main__": run(update)
