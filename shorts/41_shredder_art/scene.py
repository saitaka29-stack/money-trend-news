"""落札直後に切り刻まれた絵：カンッ！で細切れ → 2018年の会場 → フードの画家と額縁の中の機械 → 半分で停止 → 買った人の決断 → 3年後に値上がり → 物語にお金を払う人たち → また冒頭へ"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from comic_shock import *
from PIL import Image as PI, ImageDraw as PD
# ---------- 絵（オリジナル：星をつかまえたネコ）----------
def picture(p):
    im = PI.new("RGB", (960, 1040), "#FFF3D6"); d = PD.Draw(im); k = "#1A1420"
    d.rectangle((0, 760, 960, 1040), fill="#7CC8B8"); d.ellipse((610, 70, 890, 350), fill="#FFDDE3")
    d.polygon([(250, 470), (270, 250), (420, 380)], fill="#4A4E8C"); d.polygon([(660, 470), (640, 250), (490, 380)], fill="#4A4E8C"); d.ellipse((270, 640, 650, 1000), fill="#4A4E8C"); d.ellipse((230, 340, 680, 720), fill="#5B60A8")
    for x in (350, 560): d.ellipse((x - 42, 480, x + 42, 580), fill="#FFE03A"); d.ellipse((x - 16, 490, x + 16, 570), fill=k)
    d.polygon([(435, 600), (475, 600), (455, 625)], fill="#FF8FA0"); d.arc((405, 605, 455, 660), 0, 180, fill=k, width=9); d.arc((455, 605, 505, 660), 0, 180, fill=k, width=9)
    d.line((620, 760, 750, 400), fill="#5B60A8", width=54); s = [(750 + (130 if i % 2 == 0 else 55) * math.sin(i * math.pi / 5), 235 - (130 if i % 2 == 0 else 55) * math.cos(i * math.pi / 5)) for i in range(10)]; d.polygon(s, fill="#FF4D5E"); d.line((750, 360, 750, 420), fill=k, width=8)
    im.save(p)
_p = f"{W}/pic_{os.getpid()}.png"; picture(_p); IMG = bpy.data.images.load(_p); IMG.pack(); os.remove(_p)
def pmat():
    m = bpy.data.materials.new("pic"); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); x = nt.nodes.new("ShaderNodeTexImage"); x.image = IMG; x.extension = "EXTEND"; d = nt.nodes.new("ShaderNodeBsdfDiffuse"); o = nt.nodes.new("ShaderNodeOutputMaterial"); nt.links.new(x.outputs[0], d.inputs[0]); nt.links.new(d.outputs[0], o.inputs[0]); return m
PM = pmat(); PW, PH, NS, SG = 2.4, 2.6, 11, 8
class Art:
    """額縁のキャラ。s=絵がすべり落ちた割合（0〜1）。openb=True で下の枠の中の機械が見える"""
    def __init__(s, openb=False, plain=False):
        s.o = empty(); b = s.b = empty((0, 0, 0), s.o); g, g2 = M("FFC52E"), M("E89A1C"); t = .46
        for x, z, w, h in ((0, PH + t / 2, PW + 2 * t, t), (-(PW + t) / 2, PH / 2, t, PH + .1), ((PW + t) / 2, PH / 2, t, PH + .1)): box((w, .5, h), (x, 0, z), g, b, .1); box((w - .22 if w > 1 else .16, .54, h - .26 if h < 1 else h - .1), (x, 0, z), g2, b, .04)
        if openb:
            box((PW + 2 * t, .1, .95), (0, .25, -.45), M("3A3A52"), b, .04); box((PW + 2 * t, .5, .1), (0, 0, .0), g, b, .03); box((PW + 2 * t, .5, .12), (0, 0, -.92), g, b, .03); [box((.12, .5, .95), (q * (PW / 2 + t - .06), 0, -.45), g, b, .03) for q in (-1, 1)]
            s.gr = []
            for i, x in enumerate((-1.25, -.75, -.25, .25, .75, 1.25)):
                e = empty((x, -.05, -.45), b); cyl(.2, .2, (0, 0, 0), M("C9D2E6"), e, .02, (math.pi / 2, 0, 0)); cyl(.07, .26, (0, 0, 0), M("E0263C"), e, 0, (math.pi / 2, 0, 0)); s.gr.append(e)
                for j in range(8): a = j * math.pi / 4; c = box((.12, .2, .1), (.23 * math.cos(a), 0, .23 * math.sin(a)), M("C9D2E6"), e, 0); c.rotation_euler = (0, -a, 0)
        else: box((PW + 2 * t, .5, t), (0, 0, -t / 2), g, b, .1); box((PW + 2 * t - .22, .54, t - .26), (0, 0, -t / 2), g2, b, .04); s.gr = []
        [ball(.27, (q * (PW + t) / 2, -.05, z), g, b, (1, 1.1, 1), 20) for q in (-1, 1) for z in (PH + t / 2, -t / 2)]
        box((1.7, .5, .95), (0, -.05, PH + .62), g, b, .25); s.f = SFace(b, 0, -.33, PH + .72, 1.35)
        box((PW + .1, .06, PH + .1), (0, .14, PH / 2), M("EDE6D6"), b, 0); s.bot = -.95 if openb else -t
        s.up = s.mesh(1, 1); s.st = [s.mesh(1, SG) for _ in range(NS)]; s.h = [ball(.2, (0, 0, 0), g, b, seg=16) for _ in (0, 1)]
    def mesh(s, nx, nz):
        vs = [(0, 0, 0)] * (2 * (nz + 1)); me = bpy.data.meshes.new("a"); me.from_pydata([(i, 0, j) for j in range(nz + 1) for i in (0, 1)], [], [(2 * j, 2 * j + 1, 2 * j + 3, 2 * j + 2) for j in range(nz)]); me.uv_layers.new(); o = bpy.data.objects.new("a", me); sc.collection.objects.link(o); me.materials.append(PM); o.parent = s.b; return o
    def shape(s, o, P_, U):
        """P_: [(左, 右)]の点の列、U: 同じ形のuv"""
        me = o.data; me.vertices.foreach_set("co", [c for r in P_ for p in r for c in p]); uv = [q for r in U for q in r]
        me.uv_layers[0].data.foreach_set("uv", [c for l in me.loops for c in uv[l.vertex_index]]); me.update()
    def put(s, loc, t, s_=0, mode="", k=1, rot=0, sq=0, arm=0, spin=1, turn=0):
        s.o.location = loc; s.o.scale = (k * (1 + sq * .4), k, k * (1 - sq)); s.o.rotation_euler = (0, rot, turn); s.f.set(t, mode); d = s_ * PH; w = PW / 2
        s.shape(s.up, [((-w, .05, 0), (w, .05, 0)), ((-w, .05, PH - d), (w, .05, PH - d))], [((0, s_), (1, s_)), ((0, 1), (1, 1))]); L_ = max(.001, d); a = PW / NS
        for i, o in enumerate(s.st):
            P_, U = [], []; ln = L_ * (1 + .1 * math.sin(i * 2.7) * s_)
            for j in range(SG + 1):
                q = j / SG; z = s.bot + .02 - ln * q; y = -.02 - .22 * q * q * math.sin(i * 1.9 + t * 5) - .1 * q; dx = .1 * q * q * math.sin(t * 4 + i * 1.3) + (i - (NS - 1) / 2) * .035 * q; x = -w + a * i + dx
                P_.append(((x + .02, y, z), (x + a - .02, y, z))); U.append(((i / NS, s_ - s_ * q), ((i + 1) / NS, s_ - s_ * q)))
            s.shape(o, P_, U); o.hide_render = s_ < .005
        for i, g in enumerate(s.gr): g.rotation_euler = (0, t * 9 * (1 if i % 2 else -1) * spin, 0)
        for q, h in zip((-1, 1), s.h): h.location = (q * (PW / 2 + .78), -.2, 1.0 + 1.3 * arm + .1 * arm * math.sin(t * 20 + q))
class Gavel:
    def __init__(s):
        s.o = empty(); m = M("9C5A2E"); cyl(.42, 1.3, (0, 0, 1.75), m, s.o, .06, (0, math.pi / 2, 0)); [cyl(.47, .16, (q * .5, 0, 1.75), M("FFC52E"), s.o, .03, (0, math.pi / 2, 0)) for q in (-1, 1)]; cyl(.12, 1.7, (0, 0, .75), M("C98B4E"), s.o, .03)
def hall(x, c="F3B9A4", d="B8323E"):
    floor(x, "A83A4A"); box((16, .3, 18), (x, 3.4, 8.8), M(c), bevel=0); [box((.5, .5, 18), (x + q, 3.1, 8.8), M("FFF1D8"), bevel=.05) for q in (-4.2, 4.2)]
def podium(x, y, w=1.7, h=1.7):
    e = empty((x, y, 0)); box((w, .9, h), (0, 0, h / 2), M("7A4526"), e, .06); box((w + .3, 1.1, .16), (0, 0, h), M("9C5A2E"), e, .04); box((w * .6, .06, h * .5), (0, -.47, h * .5), M("FFC52E"), e, .03); return e
class Paddle:
    def __init__(s, c="3A86FF"): s.o = empty(); box((.12, .1, .8), (0, 0, -.5), M("C98B4E"), s.o, .02); cyl(.42, .1, (0, 0, .2), M(c), s.o, .02, (math.pi / 2, 0, 0)); cyl(.3, .13, (0, 0, .2), M("FFFFFF"), s.o, 0, (math.pi / 2, 0, 0))
class Book(Thing):
    """物語の本。開いたページが体"""
    def __init__(s):
        s.base(1.75, M("FF6B6B"), hz=1.2, r=.2, fx=.7)
        for q in (-1, 1): p = box((1.7, .24, 2.3), (q * .84, .06, 1.3), M("E0263C"), s.b, .06); p.rotation_euler = (0, 0, q * .16); p = box((1.58, .2, 2.12), (q * .82, -.1, 1.32), M("FFF6E0"), s.b, .05); p.rotation_euler = (0, 0, q * .16); [box((1.0, .06, .07), (q * .85, -.3, z), M("CDBE9C"), s.b, 0) for z in (.5, .72)]
        s.f = SFace(s.b, 0, -.32, 1.62, 2.1)
def rich(i): p = Shock(i); [ball(.09, (.3 * math.sin(a), -.42 + .1 * abs(a), .98), M("FFFFFF"), p.b, seg=12) for a in (-1.1, -.66, -.22, .22, .66, 1.1)]; return p
A1, A2, A3, A4 = Art(), Art(), Art(True), Art(); GV = Gavel(); AU = Shock(2); [prism([(0, 0), (q * .2, .11), (q * .2, -.11)], .1, (0, -.46, .98), M("E0263C"), AU.b, .02) for q in (-1, 1)]; CR = [Shock(i) for i in (0, 1, 8, 10)]; PA = [Paddle(c) for c in ("3A86FF", "FF9A3C", "2EC4B6")]; BUY = rich(11); BUY2 = rich(11); BK = Book(); FA = [Shock(i) for i in (0, 7, 4, 1)]
hall(0); hall(200, "BFD4F2"); podium(200, 1.2); hall(600, "F3B9A4"); hall(800, "C9E6D2"); floor(400, "2B2440"); floor(1000, "FFC94A"); floor(1200, "FFD98A")
# ロンドンの時計塔（会場の窓のむこう）
tw = empty((201.9, 2.9, 0)); box((1.5, .3, 6.2), (0, 0, 3.1), M("C99A5B"), tw, .04); box((1.8, .4, 1.6), (0, -.05, 6.6), M("DDB377"), tw, .04); cyl(.62, .12, (0, -.3, 6.6), M("FFFDF2"), tw, 0, (math.pi / 2, 0, 0)); prism([(-1, 0), (1, 0), (0, 1.9)], .4, (0, 0, 7.4), M("4F6A8C"), tw, .02); hd = empty((0, -.4, 6.6), tw); box((.07, .05, .5), (0, 0, .2), M("1A1420"), hd, 0); box((.34, .05, .07), (.14, 0, 0), M("1A1420"), tw and hd, 0)
# フードの画家（顔は見せない）
HO = Thing(); HO.base(.72, M("2A2438"), hz=.75, r=.17); ball(.72, (0, 0, .72), M("4A4560"), HO.b, (1, .85, 1.0), 32); ball(.72, (0, .05, 1.62), M("4A4560"), HO.b, (1, 1, 1.08), 32); ball(.52, (0, -.32, 1.58), M("0E0B14"), HO.b, (1, .8, 1.05), 28)
class _F:
    def __init__(s): s.e = [ball(.1, (q * .19, -.74, 1.64), M("FFFFFF"), HO.b, (1.3, .5, .8), 16) for q in (-1, 1)]
    def set(s, t, mode="", ph=0): [setattr(e, "scale", (1.3, .5, .1 if t % 2.2 < .12 else .8)) for e in s.e]
HO.f = _F(); REM = box((.3, .2, .7), HIDE, M("E8E8F2"), None, .05); ball(.1, (0, -.12, .16), M("FF1F3D"), REM, seg=14)
PD1 = podium(1000, .8, 4.2, 1.2); CW = crown(None, HIDE, 1.5); RN = Rain(16); BL = [bill() for _ in range(4)]; ST = [ball(.2, HIDE, M(c), seg=12) for c in ("FF6B6B", "3A86FF", "2EC4B6", "FFFFFF", "FF9A3C", "C38BFF")]

BAM = .2; SHR = tm(0, 1.0, .85); CUTS = tm(0, 2.0, 1.0); WHO = tm(2, 2.0, 1.0); MEC = tm(2, 3.0, 2.0); STP = tm(3, 1.7, .95) - .25; DEC = tm(4, 2.0, 1.0); Y3 = tm(5, 0, 0); UPP = tm(5, 2.0, 1.45); THG = tm(6, 1.0, .5); STO = tm(6, 2.0, 1.0); DROP = END - .3
events(bam=BAM, shr=SHR, cuts=CUTS, who=WHO, mec=MEC, stp=STP, dec=DEC, y3=Y3, upp=UPP, thg=THG, sto=STO, drop=DROP)
ALL = [A1, A2, A3, A4, GV, AU, CR, PA, BUY, BUY2, BK, FA, HO, REM, CW, RN, BL, ST]
def hook(t):
    d = t >= DROP; s = 0 if d else .1 * ease(t, BAM + .15, .3) + .16 * ease(t, SHR, .7) + .27 * ease(t, CUTS, 1.0); go = s > .02 and not d
    A1.put((0, 1.6, 3.95), t, s, "grin" if go else "", 1.08, rot=.02 * math.sin(t * 45) if go else 0)
    a = 1.1 if d else .1 if BAM - .1 < t < BAM + .5 else 1.1 * (1 - ease(t, 0, BAM)) if t < BAM else .1 + 1.0 * ease(t, BAM + .5, .3)
    GV.o.location = (2.5, -1.7, .75) if t < SHR or d else HIDE; GV.o.rotation_euler = (0, -1.35 + a, 0); GV.o.scale = (1.15,) * 3
    for i, (p, x) in enumerate(zip(CR, (-2.35, -.8, .8, 2.35))):
        if t < SHR and i > 1 and not d: continue
        if d and i > 1: continue
        p.go((x, -1.5 - .3 * (i % 2), .25 * abs(math.sin(t * 12 + i)) if go else 0), t, "shock" if go else "", k=1.15, ph=i, arm=1 if go else 0)
    return [shot(0, 14.2 - 1.0 * (0 if d else ease(t, CUTS, .3)), 3.9 + (0 if d else shake(t, BAM, .2) + shake(t, CUTS, .12)), 4.4, bg=("burst",), a=(0, 1.2, 5.6), g=(1.2, -1.7, 1.6), b=(0, 1, 3.0))]
def update(t):
    gone(*ALL)
    if t < CUT[1] or t >= DROP: return hook(t)
    if t < CUT[2]:
        AU.go((200, 1.95, 1.0), t, "", k=1.35, arm=.6 + .4 * math.sin(t * 5)); hd.rotation_euler = (0, t * 2.5, 0)
        for i, (p, x) in enumerate(zip(CR[:3], (197.9, 200, 202.1))): u = back(t, CUT[1] + .25 + .35 * i, .3); p.go((x, -1.5 - .3 * (i % 2), 0), t, "", k=1.15, ph=i, hands=[(-.56, -.1, .75), (.72, -.3, .8 + .95 * u)]); PA[i].o.location = (x + .85, -1.95 - .3 * (i % 2), 1.35 + 1.25 * u); PA[i].o.rotation_euler = (0, .1 * math.sin(t * 9 + i), 0); PA[i].o.scale = (1.15,) * 3
        return [shot(200, 14.8 - 1.4 * ease(t, CUT[1], 4), 3.7, 4.4, bg=("dots",))]
    if t < CUT[4] and t < MEC - .1 or t < MEC - .1:
        e = ease(t, WHO - .1, .25); HO.put((400, 0, 0), t, "", 1.45 + .25 * e, arm=.12); REM.location = (401.62 + .2 * e, -.75, 1.85); REM.rotation_euler = (0, .12 * math.sin(t * 6), 0); REM.scale = (1.2,) * 3
        return [shot(400, 12.4 - 1.6 * e, 2.4 + shake(t, WHO, .12), 3.0, bg=("gloom", "7C6BB0", "3E3270") if t < WHO else ("burst", "B79BFF", "8E6CE8"), hh=(400, -.5, 4.4))]
    if t < CUT[3]:
        A3.put((400, 0, 2.2), t, .0, "grin", 1.22, spin=1 + 2 * ease(t, MEC, 1)); z = ease(t, MEC + .5, .8)
        return [shot(400, 13.4 - 4.2 * z, 3.6 - 1.7 * z, 3.8 - 1.2 * z, bg=("speed", "3C3560", "7C6BB0", "5A4F8C"), m=(400, -.4, 1.65))]
    if t < CUT[4]:
        s = .5 * cl((t - CUT[3]) / (STP + .25 - CUT[3])); on = t < STP + .25; A2.put((600, 1.0, 3.2), t if on else STP, s, "grin" if on else "shock" if t < STP + 1.0 else "sad", 1.3, rot=(.025 * math.sin(t * 50)) if on else shake(t, STP + .25, .12), sq=bounce(t, STP + .25, .06))
        return [shot(600, 13.6 - 1.6 * ease(t, STP + .25, .2), 4.0 + shake(t, STP + .25, .16), 4.2, bg=("dots",), b=(600, 0, 2.6), a=(600, .6, 7.6))]
    if t < CUT[5]:
        y = t > DEC; A4.put((798.75, 1.2, 3.4), t, .5, "sad" if not y else "", 1.02, sq=bounce(t, DEC + .1, .08), arm=1 if y else 0); BUY.go((801.55, -1.3, hop(t, DEC, .4, .5)), t, "" if y else "flat", k=1.5, arm=1 if y else 0, turn=-.25 if not y else 0)
        return [shot(800, 13.8 - .8 * ease(t, DEC, .2), 3.5 + shake(t, DEC, .12), 4.2, bg=("dots",), m=(801.55, -1.8, 4.3), a=(798.75, .8, 6.9))]
    if t < CUT[6]:
        e = back(t, UPP, .4) if t > UPP else 0; A2.put((1000, .6, 3.05), t, .5, "" if t < UPP else "", 1.05 + .15 * e, arm=1 if t > UPP else 0, rot=.03 * math.sin(t * 8)); CW.location = (1000, .5, 7.05 + .62 * e + (2.5 * (1 - ease(t, Y3 + .3, .35)))); CW.scale = (1.6,) * 3
        if t > UPP: RN.fall(1000, t, UPP - .2, 10, 1.4)
        for q, p in zip((-1, 1), FA[:2]): p.go((1000 + q * 2.5, -1.4, 0), t, "shock" if t > UPP else "", k=1.2, arm=1 if t > UPP else 0, ph=q)
        return [shot(1000, 14.6 - .6 * e, 4.2 + shake(t, UPP + .1, .2), 4.6, bg=("burst",) if t > UPP else ("dots", "BFE0FF", "7FBCF5"))]
    g = back(t, STO, .4) if t > STO else 0; BK.put((1200, .3, 0), t, "" if t > STO else "sad" if t < THG else "", 1.5 + .2 * g, arm=1 if t > STO else 0, sq=bounce(t, STO + .1, .12))
    for i, (p, x) in enumerate(zip(FA, (-2.6, 2.6, -1.5, 1.5))): p.go((1200 + x, -1.2 - 1.0 * (i > 1), 0), t, "", k=1.05, ph=i, arm=.9, turn=.35 if x < 0 else -.35)
    if t > STO:
        for i, c in enumerate(RN.c[:10]): x0 = (-2.6, 2.6, -1.5, 1.5)[i % 4]; u = ((t - STO) * 1.3 + i * .27) % 1; c.location = (1200 + x0 * (1 - u), -1.6 + 1.2 * u, 2.4 + 3.6 * math.sin(math.pi * u * .8)); c.rotation_euler = (0, t * 5 + i, t * 6); c.scale = (1.25,) * 3
        for i, o in enumerate(ST): a = t * 1.8 + i * math.pi / 3; o.location = (1200 + 2.3 * math.cos(a), .2, 5.4 + 1.0 * math.sin(a)); o.scale = (min(1, g) * 1.3,) * 3
    return [shot(1200, 13.6 - .6 * g, 3.4 + shake(t, STO + .05, .16), 4.0, bg=("burst",) if t > STO else ("dots", "FFE9B0", "FFCF66"), b=(1200, -.3, 4.6))]
if __name__ == "__main__": run(update)
