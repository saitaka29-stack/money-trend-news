"""世界最古のクレーム：怒る粘土板 → 銅を買う客 → ボロい銅 → 使者が追い返される → 刻む → 3800年後の博物館 → 評判は残る"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from comic_props import *
W_, GO, BK, CL_, CL2 = M("FFFFFF"), M("FFC83A"), M("2A2438"), M("D9A066"), M("A86F3C")
# ---------- 粘土板のキャラ（原点が足もと） ----------
def wedge(x, z, rot, parent, k=1, y=-.33):
    o = prism([(-.09 * k, .1 * k), (.09 * k, .1 * k), (.02 * k, -.16 * k), (-.02 * k, -.16 * k)], .05, (x, y, z), CL2, parent, 0); o.rotation_euler = (0, rot, 0); return o
class Tab:
    def __init__(s, marks=True):
        s.o = empty(); s.b = empty((0, 0, 0), s.o); box((2.3, .6, 3.1), (0, 0, 1.9), CL_, s.b, .28); s.f = Face(s.b, 0, -.34, 2.0, 2.1); s.br = Brow(s.b, -.38, 2.36, 2.1, .04); s.w = []
        rng_ = random.Random(2)
        for z in (3.15, 2.85, 1.3, 1.0, .7):
            for i in range(6): s.w.append(wedge(-.85 + .34 * i, z, rng_.choice((0, 0, 1.57, .6)), s.b))
        s.h = [ball(.23, (q * 1.35, -.1, 1.6), M("C98A4E"), s.b) for q in (-1, 1)]; s.ft = [ball(.24, (q * .5, -.1, .2), M("C98A4E"), s.o, (1, 1.3, .8)) for q in (-1, 1)]
        s.st = [torus(.11, .035, HIDE, W_, s.b) for _ in range(2)]
    def put(s, loc, t, k=1, sq=0, rot=0, mad=True, n=30, arm=0, turn=0):
        s.o.location = loc; s.o.scale = (k * (1 + sq * .5), k, k * (1 - sq)); s.o.rotation_euler = (0, rot, turn); s.b.location.z = .05 * abs(math.sin(t * 9)); s.f.set(t, mad); s.br.on(mad)
        for i, w in enumerate(s.w): w.hide_render = i >= n
        for q, h in zip((-1, 1), s.h): h.location = (q * (1.35 + .1 * arm), -.1, 1.6 + 1.5 * arm + .12 * arm * math.sin(t * 24 + q))
        for q, o in zip((-1, 1), s.st): o.location = HIDE
    def off(s): s.o.location = HIDE
# ---------- 古代の人 ----------
def ancient(i, robe, hat=None, beard=None):
    p = Person(i); dress(p, i, M(robe)); box((.16, .06, .95), (.18, -.44, .62), GO, p.b, .02).rotation_euler = (0, .5, 0)
    if beard: [ball(r, (x, -.38, z), M(beard), p.b, seg=16) for r, x, z in ((.2, 0, 1.13), (.16, -.2, 1.2), (.16, .2, 1.2), (.14, 0, .97))]
    if hat: cyl(.5, .26, (0, .03, 1.98), M(hat), p.b); cyl(.54, .1, (0, .03, 1.86), GO, p.b)
    p.g = Gyo(p.b); p.br = Brow(p.b); p.t = Tears(p.b); p.br.on(False); p.g.on(False); p.t.set(0, False); return p
NA, NA2 = ancient(0, "3A86FF", None, "4A2E20"), ancient(0, "3A86FF", None, "4A2E20"); EA = ancient(3, "8338EC", "FF5A5F", "221A1A"); EA2 = ancient(3, "8338EC", "FF5A5F", "221A1A"); MS = ancient(4, "2EC4B6")
ALL = [NA, NA2, EA, EA2, MS]
# ---------- 古代の市場 ----------
def ruins(x, sand="F6DDA8"):
    floor(x, sand, 30); [box((7.5 - 1.7 * i, 3 - .5 * i, 1.15), (x + .6, 8.5, .55 + 1.15 * i), M(("D9A066", "E3B47C", "EDC795", "F5D9AE")[i]), None, .04) for i in range(4)]; box((1.0, .3, 4.0), (x + .6, 6.6, 1.5), M("C48A50"), None, .02).rotation_euler = (-.55, 0, 0)
    for q, h in ((-4.2, 3.0), (5.3, 2.4)):
        cyl(.16, h, (x + q, 6, h / 2), M("9C6A3E"), v=12); [ball(.62, (x + q + .6 * math.cos(a), 6, h + .15 * math.sin(2 * a)), M("2FB344"), None, (1.2, .6, .35), 14) for a in (0, 1.3, 2.6, 3.9, 5.2)]
ruins(100); box((3.0, 1.1, 1.0), (101.2, -.3, .5), M("B5713F"), None, .08); [cyl(.09, 3.6, (101.2 + q * 1.45, .2, 1.8), M("8A5230"), v=12) for q in (-1, 1)]
for i in range(6): box((.56, 1.9, .12), (99.8 + .56 * i, -.2, 3.7), M("FF5A5F") if i % 2 else W_, None, .03); _a = bpy.context.object; _a.rotation_euler = (.25, 0, 0); _a.visible_shadow = False
def ingot(col, parent=None, face=True):
    e = empty((0, 0, 0), parent); m = M(col); prism([(-.75, 0), (.75, 0), (.55, .55), (-.55, .55)], .8, (0, 0, 0), m, e, .07); return e
for i, (x, z) in enumerate(((-.9, 1.0), (.0, 1.0), (.9, 1.0), (-.45, 1.5), (.45, 1.5))): o = ingot("F08A4B"); o.location = (101.2 + x, -.3, z); o.scale = (.55,) * 3
SV = [cyl(.2, .08, HIDE, M("DCE4EE"), None, .02, rot=(math.pi / 2, 0, 0), v=24) for _ in range(6)]
# ---------- きれいな銅とボロい銅 ----------
floor(300, "FFF0C9"); floor(400, "D9C8F0"); GDI = ingot("FF9A55"); GDF = Face(GDI, 0, -.44, .32, 1.1); BDI = ingot("8C7A5E"); BDF = Face(BDI, .05, -.44, .3, 1.1)
for x, z, r in ((-.5, .38, .11), (.5, .18, .13), (-.28, .08, .08), (.3, .47, .07)): ball(r, (x, -.4, z), M("5FA88A"), BDI, (1, .3, 1), 14)
line([(-.1, -.43, .55), (.0, -.44, .47), (-.12, -.44, .42)], .02, BK, BDI); line([(.58, -.42, .5), (.5, -.44, .36), (.62, -.43, .28)], .02, BK, BDI); CHIP = [box((.16, .16, .12), HIDE, M("8C7A5E"), None, .02) for _ in range(6)]
ruins(600, "FBE6BC"); box((.3, 2.6, 4.4), (598.2, 1.5, 2.2), M("C98F5A"), None, .08); box((3.4, .4, 4.4), (596.6, 2.6, 2.2), M("D9A066"), None, .08); BAG = empty((-.5, .2, .8), MS.b); ball(.3, (0, 0, 0), M("9C6A3E"), BAG)
# ---------- 刻む ----------
floor(800, "E8C79A"); TB, TB2 = Tab(), Tab(); STY = empty(); prism([(-.09, 0), (.09, 0), (.05, 1.7), (-.05, 1.7)], .16, (0, 0, 0), M("F5D9AE"), STY, .02); prism([(-.09, 0), (.09, 0), (0, -.28)], .16, (0, 0, 0), BK, STY, 0)
# ---------- 砂に埋もれて → 博物館 ----------
SND = box((30, 15, 6), (1000, -1.5, -3.0), M("F2CF8D"), None, 0); box((30, .3, .2), (1000, 9, -3.4), M("E3B97A"), None, 0); DUN = [ball(1, HIDE, M("F7DCA3"), None, (3.4, 1.6, 1.1), 28) for _ in range(5)]
floor(1200, "DCE6F5"); box((16, .3, 12), (1200, 5, 5), M("B9C9E8"), None, 0); cyl(1.9, .5, (1200, .6, .25), W_, None, .06); cyl(1.6, 1.0, (1200, .6, .9), M("F2F5FA"), None, .08); cyl(1.75, .2, (1200, .6, 1.45), GO, None, .05)
for q in (-1, 1): cyl(.45, 9, (1200 + q * 3.1, 3.6, 4.5), W_, v=28); [cyl(.13, 1.3, (1200 + q * 2.5, y, .65), GO, v=14) for y in (-1.0,)]; ball(.18, (1200 + q * 2.5, -1.0, 1.4), GO)
line([(1200 - 2.5 + 5 * i / 12, -1.0, 1.15 - .45 * math.sin(math.pi * i / 12)) for i in range(13)], .07, M("E8352E")); VIS = [Person(i) for i in (1, 2, 5)]; VG = None
# ---------- 評判は残る ----------
floor(1400, "FFE3EA"); PL = []
for i, (x, z) in enumerate(((-.95, 0), (.0, 0), (.95, 0), (-.48, .55), (.48, .55), (0, 1.1))): o = ingot("FF9A55"); PL.append((o, x, z))
PUF = [ball(.4, HIDE, W_, None, seg=18) for _ in range(9)]; floor(1600, "DDF3FF"); CH = empty(); box((2.9, 1.7, 1.2), (0, 0, .6), M("B5713F"), CH, .08); [box((.2, 1.76, 1.26), (q * 1.05, 0, .6), GO, CH, .04) for q in (-1, 1)]; CHF = Face(CH, 0, -.88, .6, 1.8)
LID = empty((0, .85, 1.2), CH); box((2.95, 1.75, .45), (0, -.85, .22), M("8A5230"), LID, .12); HT = None
def heart(r, d, loc, m): return prism([(r * math.sin(q) ** 3, r / 16 * (13 * math.cos(q) - 5 * math.cos(2 * q) - 2 * math.cos(3 * q) - math.cos(4 * q))) for q in (2 * math.pi * i / 36 for i in range(36))][::-1], d, loc, m, None, .06)
HT = empty(); _h = heart(1.15, .5, (0, 0, 0), M("FF3B5F")); _h.parent = HT; HTF = Face(HT, 0, -.32, .12, 1.5); HS = [ball(.13, HIDE, GO, seg=14) for _ in range(12)]; CU = [Person(i) for i in (2, 1)]

# ---------- 時間割 ----------
LAND = .2; OLD = tt(0, 2, 1, .05); SHOW = tt(1, 1, .5); BAD = tt(2, 1.2, 1.62); KICK = tt(3, 2, .52, -.05); CARVE = tt(4, .6, .25); BURY = tt(5, 0, 0, -.1); MUS = tt(5, .62, .75); GIN = tt(5, 1.9, 1.35)
GONE = tt(6, .5, .45); STAY = tt(6, 1, 1); TRUST = tt(6, 2, 2, -.05); DROP = END - .45; CUT = [s - .12 for s in S]; CUT[5] = S[5] - .05
json.dump(dict(cut=CUT, land=LAND, old=OLD, show=SHOW, bad=BAD, kick=KICK, carve=CARVE, bury=BURY, mus=MUS, gin=GIN, gone=GONE, stay=STAY, trust=TRUST, drop=DROP, hz=6), open(f"{W}/events.json", "w"))
def hook(t, hit):
    k = ease(t, hit - .2, .2); q = t - hit; sq = .3 * math.exp(-q * 5) * abs(math.cos(q * 15)) if q > 0 else 0; TB.put((0, 0, 4.2 * (1 - k)), t, 1.25, sq=sq, arm=1, rot=(.05 * math.sin(t * 26) if q > 0 else .12))
    EA.put((-2.45, -1.2, .5 * abs(math.sin(t * 9)) if q > 0 else 0), t, 0, k=1.05, sad=q > 0, arm=1 if q > 0 else 0, turn=.2); EA.g.on(q > 0); EA.t.set(t, q > .2)
def update(t):
    for p in ALL + [TB, TB2] + VIS + CU: p.off()
    for p in ALL: p.br.on(False); p.g.on(False); p.t.set(0, False)
    for o in SV + CHIP + DUN + PUF + HS + [GDI, BDI, STY, CH, HT] + [a[0] for a in PL]: o.location = HIDE
    if t < CUT[1]:
        hook(t, LAND); z = ease(t, OLD - .15, .35); return [dict(cam=((-.25 + .25 * z, 0, 2.9 + shk(t, LAND, .16) + .5 * z), (-.25 + .25 * z, -13.8 + .5 * ease(t, 0, 1.2) + 3.2 * z, 4.2)), poly=FULL, bg=("burst", "FF9B8A", "FF6B5E"), anc=dict(ea=(-2.45, -1.2, 2.5), tb=(0, 0, 4.4)))]
    if t < CUT[2]:       # 銅を買うお客さん
        g = t > SHOW; NA.put((98.9, -.8, .3 * abs(math.sin(t * 7)) if g else 0), t, 0, k=1.25, arm=0); EA.put((101.3, .9, .25), t, 2, k=1.15, arm=1 if g else 0)
        for i, c in enumerate(SV): u = (t - SHOW - .07 * i) * 1.6; c.location = (99.3 + 1.7 * u, -1.1, 1.9 + 1.5 * math.sin(math.pi * u)) if 0 < u < 1 else HIDE; c.rotation_euler = (math.pi / 2, 0, t * 12)
        z = ease(t, CUT[1], 2); return [dict(cam=((100.1, 0, 2.6), (100.1, -13.2 + .9 * z, 3.6)), poly=FULL, bg=("dots",), anc=dict(na=(98.9, -.8, 2.7), ea=(101.3, .9, 3.1)))]
    if t < CUT[3]:       # ピカピカのはずが、ボロい
        e = ease(t, BAD - .1, .2); u, d = split(e); GDI.location = (300, 0, 1.0 + .12 * math.sin(t * 5)); GDI.scale = (2.5,) * 3; GDI.rotation_euler = (0, .08 * math.sin(t * 4), 0); GDF.set(t); r = [dict(cam=((300, 0, 1.75 + .2 * e), (300, -11 + 1.0 * e, 2.5)), poly=u, bg=("burst",), anc=dict(gd=(300, 0, 2.9)))]
        if e > .02:
            q = t - BAD - .1; h = max(0, 1 - cl((q + .15) / .15)) * 3; BDI.location = (400, -.2, h); BDI.scale = (2.2 * (1 + .1 * math.exp(-max(0, q) * 6)), 2.2, 2.2 * (1 - .15 * math.exp(-max(0, q) * 6))); BDI.rotation_euler = (0, .05 * math.sin(t * 20) * math.exp(-max(0, q)), 0); BDF.set(t, True)
            for i, c in enumerate(CHIP): v = q * 1.4; c.location = (400 + (i - 2.5) * (.5 + .9 * v), -1, max(.06, .5 + 2.6 * v - 4 * v * v)) if q > 0 else HIDE; c.rotation_euler = (q * 5 + i, q * 4, 0)
            NA2.put((401.95, 1.4, .0), t, 0, k=1.15, sad=True, arm=1); NA2.g.on(True); r.append(dict(cam=((400.15, 0, .45 + shk(t, BAD + .1, .1)), (400.15, -10.6, 2.1)), poly=d, bg=("gloom",), anc=dict(bd=(400, 0, 1.4))))
        return r
    if t < CUT[4]:       # お使いの人が追い返される
        q = t - KICK; k = ease(t, KICK - .15, .15); EA2.put((598.9 - .15 * 0 + .5 * k, .2, 0), t, 0, k=1.35, sad=True, arm=1 if q > -.5 else 0, rot=.18 * k * (q < .5)); EA2.br.on(True); EA2.g.on(False); EA2.t.set(t, False)
        if q < 0: MS.put((601.2, -.5, 0), t, 1, k=1.0, arm=0); MS.g.on(q > -.5); MS.t.set(t, False)
        else: u = q * .95; MS.put((601.2 + .55 * u, -.5 - 1.3 * u, 5.0 * u - 2.6 * u * u), t, 1, k=1 + .25 * u, sad=True, arm=1, rot=q * 7); MS.g.on(True); MS.t.set(t, True)
        return [dict(cam=((600.2, 0, 2.7 + shk(t, KICK, .12)), (600.2, -12.8, 3.6)), poly=FULL, bg=("dots", "FFD9B0", "FFB877") if q < 0 else ("burst",), anc=dict(ea=(599.2, .2, 3.1), ms=(601.2, -.5, 2.3)))]
    if t < CUT[5]:       # 文句を刻む
        HZ = 6; n = int(cl((t - CARVE) / (CUT[5] - .35 - CARVE)) * 30); TB2.put((800.5, .3, 0), t, 1.25, mad=n > 14, n=n, arm=0); i = min(n, 29); w = TB2.w[i].location; u = ((t - CARVE) * HZ) % 1; h = .5 * abs(math.sin(math.pi * u)) if t > CARVE else 1
        tip = (800.5 + w.x * 1.25, -.35 - h * .7, w.z * 1.25 + .1); STY.location = tip; STY.rotation_euler = (.5, .55, 0); NA.put((798.55, -1.0, .1 * abs(math.sin(t * 20))), t, 0, k=1.35, sad=True, arm=0, rot=.05 * math.sin(t * 30)); NA.br.on(True)
        NA.h[1].location = tuple((a - b) / 1.35 for a, b in zip((tip[0] + .55, tip[1] - .3, tip[2] + .9), (798.55, -1.0, 0)))
        z = ease(t, CUT[4], 2.4); return [dict(cam=((800 - .05, 0, 2.5), (800 - .05, -13.0 + 1.0 * z, 3.4)), poly=FULL, bg=("burst", "FF9B8A", "FF6B5E"), anc=dict(tip=tip, na=(798.55, -1, 2.9)))]
    if t < MUS:          # 砂に埋もれる
        k = ease(t, CUT[5], MUS - CUT[5] - .1); TB.put((1000, 1.2, -.2 - 3.0 * k), t, 1.2, rot=.15 + .25 * k)
        for i, o in enumerate(DUN): o.location = (1000 - 9 + ((t * 9 + i * 4.3) % 18), -.8 + .5 * (i % 3), -.35)
        return [dict(cam=((1000, 0, 2.2), (1000, -12.5, 3.2)), poly=FULL, bg=("speed", "FFD9A0", "FFFFFF", "F5B565"), anc={})]
    if t < CUT[6]:       # 博物館
        TB.put((1200, .6, 1.55), t, .95 + .12 * back(t, GIN, .25) * (t > GIN), arm=1 if t > GIN else 0, rot=.03 * math.sin(t * 22)); up = t > MUS + .2
        for i, p in enumerate(VIS): p.put((1200 - 1.9 + 1.9 * i, -3.2, -.4), t, i, k=1.05, turn=math.pi, arm=1 if t > GIN else 0, up=.3 * abs(math.sin(t * 8 + i)) if t > GIN else 0)
        z = ease(t, MUS, 1.5); return [dict(cam=((1200, 0, 3.1), (1200, -13.4 + .9 * z, 4.0)), poly=FULL, bg=("dots",), anc=dict(tb=(1200, .6, 5.3)))]
    if t < TRUST:        # 商品は消える、評判は残る
        q = t - GONE
        for i, (o, x, z) in enumerate(PL): k = 1 - ease(t, GONE + .02 * i, .12); o.location = (1400 + .15 + x * 1.15 - 1.5, -.9, z * 1.05) if k > .02 else HIDE; o.scale = (max(.02, k) * .95,) * 3
        for i, o in enumerate(PUF): a = i * .7; r = .15 + 1.0 * ease(t, GONE, .5); s_ = 1.9 * math.sin(math.pi * cl(q / .6)); o.location = (1400 - 1.35 + r * math.cos(a), -1.2, .8 + r * .8 * abs(math.sin(a))) if 0 < q < .6 else HIDE; o.scale = (max(.02, s_),) * 3
        g = ease(t, STAY - .1, .3); TB.put((1400 + 1.05 * (1 - g), .5, 0), t, 1.0 + .35 * g, arm=g, rot=.04 * math.sin(t * 24)); return [dict(cam=((1400, 0, 2.5 + shk(t, STAY, .1)), (1400, -12.6, 3.5)), poly=FULL, bg=("dots", "FFE9A8", "FFC94D") if t < STAY else ("burst", "FF9B8A", "FF6B5E"), anc=dict(pl=(1398.6, -.9, 1.9), tb=(1400, .5, 4.5)))]
    if t < DROP - .2:    # 信用は財産
        k = back(t, TRUST + .15, .4); CH.location = (1600, 0, 0); LID.rotation_euler = (-1.7 * ease(t, TRUST + .1, .2), 0, 0); CHF.set(t); HT.location = (1600, -.1, 1.0 + 2.3 * k + .1 * math.sin(t * 6)); HT.scale = (max(.05, k) * 1.15,) * 3; HT.rotation_euler = (0, .07 * math.sin(t * 5), 0); HTF.set(t)
        for i, o in enumerate(HS): a = 2 * math.pi * i / 12 + t * 1.2; o.location = (1600 + 2.2 * math.cos(a), .2, 3.5 + 1.9 * math.sin(a)) if k > .5 else HIDE
        for i, p in enumerate(CU): p.put((1600 + (-2.15, 2.15)[i], -1.3, .5 * abs(math.sin(t * 8 + i))), t, i, arm=1, k=1.0)
        return [dict(cam=((1600, 0, 2.7), (1600, -13.0, 3.7)), poly=FULL, bg=("burst",), anc=dict(ht=(1600, 0, 3.4)))]
    hook(t, END + LAND); return [dict(cam=((-.25, 0, 2.9), (-.25, -13.8, 4.2)), poly=FULL, bg=("burst", "FF9B8A", "FF6B5E"), anc={})]
floor(0, "FBE6BC")
run(update)
