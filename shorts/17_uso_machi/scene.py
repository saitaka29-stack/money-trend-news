"""地図にだけある町：地図の町 → 行くと野原 → 地図職人がウソの町を置く → 丸写し泥棒 → ライバルの地図に同じ町 → 本当にあると反論 → 建物が建つ → 自分だけの印 → また地図へ"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from comic_more import *
NM = "AGLOE"
class House:
    """顔のついた町。board=True で名前の看板つき"""
    def __init__(s, wall="FFF3D6", roof="FF5A5F", board=False):
        s.o = empty(); b = s.b = empty((0, 0, 0), s.o); box((2.2, 1.6, 1.7), (0, 0, .85), M(wall), b, .06); prism([(-1.4, 0), (0, 1.15), (1.4, 0)], 1.9, (0, 0, 1.65), M(roof), b, .05); box((.32, .32, .8), (.75, .2, 2.5), M("9C5A2E"), b, .03)
        s.f = Face(b, 0, -.83, 1.12, 1.5); box((.5, .1, .62), (0, -.8, .3), M("9C5A2E"), b, .03)
        if board: box((2.5, .14, .62), (0, -1.02, 1.98), M("3A86FF"), b, .05); text(NM, .52, (0, -1.11, 1.98), M("FFFFFF"), b)
        s.h = [ball(.17, (q * 1.3, -.2, .9), M(wall), b) for q in (-1, 1)]; s.ft = [ball(.19, (q * .55, -.35, .05), M("2A2438"), s.o, (1, 1.4, .7)) for q in (-1, 1)]
    def put(s, loc, t, k=1, rot=0, sq=0, arm=0, sad=False, turn=0):
        s.o.location = loc; s.o.scale = (k * (1 + sq * .5), k * (1 + sq * .5), k * (1 - sq)); s.o.rotation_euler = (0, rot, turn); s.f.set(t, sad)
        for q, h in zip((-1, 1), s.h): h.location = (q * (1.3 + .2 * arm), -.2, .9 + arm * (1.0 + .12 * math.sin(t * 20 + q)))
def maker(i=3):
    """地図職人：緑のベレー帽と白いひげ"""
    p = Person(i); ball(.62, (0, .05, 1.92), M("2FA36B"), p.b, (1.05, 1, .38)); ball(.09, (0, .05, 2.2), M("2FA36B"), p.b); [ball(.17, (q * .15, -.5, 1.24), M("FFFFFF"), p.b, (1.2, .5, .55), 16) for q in (-1, 1)]; return p
def thief():
    """丸写しする人：黒いマスクと帽子"""
    p = Person(10); box((.98, .12, .24), (0, -.42, 1.46), M("2A2438"), p.b, .08); [ball(.085, (q * .23, -.53, 1.46), M("FFFFFF"), p.b, (1, .5, 1.1), 14) for q in (-1, 1)]; [ball(.045, (q * .23, -.58, 1.46), M("14110F"), p.b, seg=10) for q in (-1, 1)]; ball(.58, (0, .05, 1.75), M("4B3B7A"), p.b, (1, 1, .7)); return p
def rival():
    p = Person(1); box((.2, .12, .5), (0, -.44, .72), M("8338EC"), p.b, .03); cyl(.44, .6, (0, .05, 2.15), M("2A2438"), p.b, .04); cyl(.72, .08, (0, .05, 1.87), M("2A2438"), p.b, .02); return p
def pencil():
    e = empty(); cyl(.1, 1.1, (0, 0, .75), M("FFB400"), e, 0, v=12); cone(.02, .1, .25, (0, 0, .1), M("F6E3B4"), e, 12, 0); cyl(.1, .15, (0, 0, 1.35), M("FF8FA0"), e, 0, v=12); return e
MP, MP2, MP3 = Map_(), Map_(), Map_("DCEBFF"); MP4 = Map_(); PIN = empty(); ball(.36, (0, 0, .95), M("FF3B3B"), PIN); cone(.02, .3, .8, (0, 0, .45), M("FF3B3B"), PIN, 24, 0); ball(.15, (0, -.3, .97), M("FFFFFF"), PIN, (1, .5, 1))
FK = House("F1E6FF", "B08CFF"); RL = House("FFF3D6", "FF5A5F", True); FK2 = House("F1E6FF", "B08CFF"); TRV, TRV2 = Person(0), Person(0); MK, MK2 = maker(), maker(); TH, RV = thief(), rival(); PC, PC2 = pencil(), pencil()
def pack(p): box((.75, .45, .85), (0, .5, .8), M("9C5A2E"), p.b, .12); cyl(.72, .07, (0, 0, 1.88), M("F6E3B4"), p.b); cyl(.44, .36, (0, 0, 2.05), M("F6E3B4"), p.b, .08)
pack(TRV); pack(TRV2)
XS = [200 * i for i in range(11)]
for x, c in zip(XS, ("FFE7C2", "A9DE8C", "FFE7C2", "3A3560", "FFF0C9", "FFE3EC", "DDEBFF", "A9DE8C", "FFF0C9", "", "")):
    if c: floor(x, c)
for x in (200, 1400):
    for i in range(16): cone(.1, .01, .4, (x + 6.4 * (i * .618 % 1) - 3.2, -3 + 5.5 * (i * .37 % 1), .18), M("5CB85C"), v=8, bevel=0)
    [ball(r, (x + a, 7, -.6), M("7CC96B"), None, (1.6, .5, 1), 28) for a, r in ((-3.2, 2.2), (2.6, 2.7))]
TW = empty(); [line([(.42 * math.cos(q) * math.cos(a), .42 * math.sin(a), .42 * math.sin(q) * math.cos(a)) for q in [k * math.pi / 8 for k in range(17)]], .035, M("B9843F"), TW) for a in (-.7, -.3, .1, .5, .9)]
box((5.2, 1.5, .25), (400, -.6, 1.15), M("9C5A2E"), bevel=.05); [box((.25, 1.2, 1.1), (400 + q * 2.3, -.6, .5), M("7A4226"), bevel=.03) for q in (-1, 1)]; box((4.2, .95, .06), (400, -.72, 1.31), M("F7EDCF"), bevel=0); line([(398.2, -.5, 1.37), (399.5, -.8, 1.37), (400.6, -.6, 1.37), (401.8, -.9, 1.37)], .04, M("E86A5A"))
box((3.6, 1.3, .22), (600.4, -.6, 1.05), M("6A5A9A"), bevel=.05); [box((.22, 1.1, 1.0), (600.4 + q * 1.5, -.6, .5), M("4B3F78"), bevel=.03) for q in (-1, 1)]
MG = empty(); bpy.ops.mesh.primitive_torus_add(major_radius=.62, minor_radius=.1, rotation=(math.pi / 2, 0, 0)); fin(bpy.context.object, M("2A2438"), MG); cyl(.1, 1.0, (0, 0, -1.15), M("9C5A2E"), MG)
RG = []
for _ in range(2): bpy.ops.mesh.primitive_torus_add(major_radius=.62, minor_radius=.075, rotation=(math.pi / 2, 0, 0)); o = bpy.context.object; o.parent = None; fin(o, M("FF2020"), None); RG.append(o)
ART = empty(); box((3.6, .2, 3.0), (0, 0, 1.5), M("9C5A2E"), ART, .06); box((3.1, .26, 2.5), (0, 0, 1.5), M("CDEFFF"), ART, .02); ball(.45, (-.8, -.14, 2.2), M("FFB400"), ART, (1, .1, 1)); prism([(-1.5, 0), (-.5, 1.2), (.1, .5), (.7, 1.0), (1.5, 0)], .1, (0, -.16, .3), M("5CC86A"), ART, 0)
def star(r, c, d): return prism([((r if i % 2 == 0 else r * .45) * math.sin(math.pi * i / 5), (r if i % 2 == 0 else r * .45) * math.cos(math.pi * i / 5)) for i in range(10)], d, (0, 0, 0), M(c), None, .02)
SG = star(.55, "FF3B3B", .12); STP = empty(); cyl(.62, .3, (0, 0, .15), M("C4302B"), STP, .05); cyl(.2, .9, (0, 0, .7), M("9C5A2E"), STP, .05); ball(.36, (0, 0, 1.3), M("9C5A2E"), STP)

GO = tm(0, 1.95, 1.0); NAI = tm(0, 2.55, 1.5); PUT = tm(1, 2.0, 1.0); TRAP = tm(2, 2.0, .8); SAME = tm(3, 2.2, 1.35); SAY = tm(4, 1.0, .75); NO = tm(4, 1.5, 1.2); LK = tm(5, 1.0, 1.1); UP = tm(5, 2.45, 2.35); MARK = tm(6, 1.1, .33); DROP = END - .3
events(go=GO, nai=NAI, put=PUT, trap=TRAP, same=SAME, say=SAY, no=NO, lk=LK, up=UP, mark=MARK, drop=DROP)
def first(t):
    z = .5 * abs(math.sin(t * 6)); MP.put((0, .6, .5), 1.28, .02 * math.sin(t * 5)); PIN.location = (.13, .15, 2.45 + z); PIN.scale = (1.35,) * 3; TRV.put((-1.75, -2.0, .15 * abs(math.sin(t * 7))), t, 0, k=.88, hands=[(-.6, -.1, .8), (.75, -.3, 1.75)])
    return [shot(0, 13.0 - .8 * (ease(t, 0, 1.6) if t < 5 else 0), 2.35, 3.4, bg=("burst",), pin=(.13, .1, 2.6), trv=(-1.9, -2, 2.4))]
def update(t):
    for o in [p.o for p in (MP, MP2, MP3, MP4, FK, FK2, RL, TRV, TRV2, MK, MK2, TH, RV)] + [PIN, PC, PC2, TW, MG, ART, SG, STP] + RG: o.location = HIDE
    if t < GO or t >= DROP: return first(t)
    if t < CUT[1]:
        TW.location = (200 + 4.2 - (t - GO) * 3.2, -2.6, .5 + .5 * abs(math.sin(t * 6))); TW.rotation_euler = (0, -t * 7, 0); TRV.put((200, -.4, 0), t, 0, k=1.35, sad=True, turn=.25 * math.sin(t * 4), hands=[(-.62, -.35, .8), (.62, -.35, .8)] if t < NAI else [(-.5, -.35, 1.75), (.5, -.35, 1.75)])
        return [shot(200, 13.6 - .8 * ease(t, NAI, .3), 2.3, 3.4, bg=("dots", "BFE9FF", "7CC6F7"), trv=(200, -.4, 3.3))]
    if t < CUT[2]:
        g = ease(t, PUT - .3, .3); MK.put((400, .75, .55), t, 3, k=1.35, hands=[(-.75, -.75, .95), (.8, -.75, 1.0 + 1.0 * (1 - g))]); FK.put((401.1 if t < PUT + 9 else 0, -1.15, 1.38 + 3.2 * (1 - g)), t, .55, 0, bounce(t, PUT, .2), arm=1) if t > PUT - .3 else None
        if t < PUT - .3: PC.location = (401.0 + .35 * math.sin(t * 13), -.95, 1.4); PC.rotation_euler = (0, .45, 0)
        return [shot(400, 12.6 - .6 * ease(t, PUT, .3), 2.3 + shake(t, PUT, .1), 3.8, bg=("dots", "FFE3A6", "FFC861") if t < PUT else ("burst", "E0CCFF", "B99AF5"), mk=(400, .5, 3.7), fk=(401.1, -1.2, 2.9))]
    if t < CUT[3]:
        g = t > TRAP; TH.put((600.4, .55, .35), t, 4, k=1.35, rot=.05 * math.sin(t * 30) if g else 0, hands=[(-.8, -.75, .9), (.75, -.8, .95 + .1 * math.sin(t * 24) * (not g))] if not g else [(-.75, -.2, 1.9), (.75, -.2, 1.9)]); MP3.put((600.4, -.95, 1.2), .5, 0, 0, -1.15)
        if not g: PC.location = (601.4 + .1 * math.sin(t * 24), -1.0, 1.25); PC.rotation_euler = (0, .4, 0)
        k = ease(t, TRAP - .1, .25); MK.put((598.0 - 2.6 * (1 - k), -2.0, 0), t, 3, k=1.05, hands=[(-.6, -.1, .8), (.85, -.4, 1.35)]); MG.location = (599.25 - 2.6 * (1 - k), -2.6, 2.05); MG.scale = (.8,) * 3; MG.rotation_euler = (0, .2, 0)
        return [shot(600, 13.0 - .5 * k, 2.1, 3.4, bg=("gloom",) if not g else ("burst", "FFE03A", "FFB400"), th=(600.4, .3, 3.6), mk=(598.0, -2, 2.8))]
    if t < CUT[4]:
        g = t > SAME; e = back(t, CUT[3] + .02, .3); MP.put((800 - 5 * (1 - e), .3, 3.3), 1.0, -.05); MP3.put((800 + 5 * (1 - e), .3, -.05), 1.0, .05)
        if g:
            for o, (x, z) in zip(RG, ((800.0, 4.82), (800.17, 1.45))): o.location = (x, -.25, z); o.scale = (back(t, SAME, .25) * (1 + .08 * math.sin(t * 14)),) * 3
        return [shot(800, 14.2 - .8 * ease(t, SAME, .25), 3.0, 3.6, bg=("burst", "FF9B8A", "FF6B5E") if g else ("dots", "FFE3A6", "FFC861"), a=(800, 0, 6.7), b=(800, 0, 3.4))]
    if t < CUT[5]:
        e = ease(t, SAY - .05, .22); u, d = split(e, 960); MK.put((1000, 0, 0), t, 3, k=1.45, sad=t > NO, hands=[(-.6, -.2, .8), (.7, -.75, 1.25)] if t < NO else [(-.5, -.35, 1.75), (.5, -.35, 1.75)], rot=.04 * math.sin(t * 34) if t > NO else 0)
        r = [shot(1000, 12.0, 1.8 + .55 * e, 3.0, u, ("burst", "FFB8A8", "FF8A78") if t < SAY else ("gloom",) if t > NO else ("dots", "FFD0C6", "FF9B8A"), mk=(1000, 0, 3.4))]
        if e > .02: RV.put((1200 - .2, 0, .12 * abs(math.sin(t * 7))), t, 1, k=1.02, hands=[(-.62, -.3, .75), (.85, -.35, 1.5)], rot=-.06); r.append(shot(1200, 12.0, .95, 3.0, d, ("burst", "C9B8FF", "A48BF0"), rv=(1199.8, 0, 2.6)))
        return r
    if t < CUT[6]:
        z = 9 * (1 - ease(t, UP - .24, .24)); g = t > UP
        if t < LK: MK2.put((1600, 0, 0), t, 3, k=1.6, sad=True, hands=[(-.45, -.45, .95), (.45, -.45, .95)]); return [shot(1600, 11.6, 2.0, 3.0, bg=("burst", "FF9B8A", "FF6B5E"), mk=(1600, 0, 3.8))]
        TRV2.put((1398.15, -2.2, .4 * abs(math.sin((t - UP) * 9)) if g else 0), t, 0, k=1.05, arm=1 if g else 0, hands=None if g else [(-.3, -.6, .85), (.5, -.6, .85)]); 
        if not g: MP4.put((1398.25, -3.0, .55), .3, 0, 0, -.25)
        RL.put((1400.75, .4, z), t, 1.45, 0, bounce(t, UP, .2), arm=1 if g else 0)
        return [shot(1400, 13.4 - .5 * ease(t, UP, .3), 2.4 + shake(t, UP, .16), 3.5, bg=("burst",) if g else ("dots", "BFE9FF", "7CC6F7"), rl=(1400.75, 0, 4.4), trv=(1398.15, -2.2, 2.7))]
    g = ease(t, MARK - .2, .2); up = ease(t, MARK + .12, .25); v = 1 - g + up; ART.location = (1600, .5, .9); ART.scale = (1.25,) * 3; ART.rotation_euler = (0, shake(t, MARK, .04), 0)
    STP.location = (1601.25 + 2.5 * v, -.1 - 1.6 * v, 1.9 + 2.2 * v); STP.rotation_euler = (math.pi / 2 - .1, 0, .2)
    if t > MARK: SG.location = (1601.25, .18, 1.9); SG.scale = (1.3 * (1 + .06 * math.sin(t * 8)),) * 3
    MK2.put((1598.1, -1.7, .35 * abs(math.sin((t - MARK) * 8)) if t > MARK else 0), t, 3, k=1.1, arm=1 if t > MARK else 0)
    return [shot(1600, 13.4 - .6 * ease(t, MARK, .3), 2.5, 3.5, bg=("dots", "FFE3A6", "FFC861") if t < MARK else ("burst",), sg=(1601.25, .1, 2.8))]
run(update)
