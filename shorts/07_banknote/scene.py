"""お札の一生。シュレッダーの上 → 寿命くらべ → 人の手を渡る → 検査と裁断 → 紙吹雪 → 新しいお札 → 旅
お札は架空のデザイン（本物は再現しない）"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from world import *
from PIL import Image, ImageDraw, ImageFont, ImageFilter
P = dict(sm=.02, lg=.62, red=.62, cut=.78, n0=.05, n1=.4, new=.12, back=.42) if EN else dict(lg=.04, sm=.56, red=.36, cut=.66, n0=.26, n1=.6, new=.1, back=.43)
XA, XB, XC, XD, XE, XF, XG = range(0, 420, 60); SYM = "$" if EN else "¥"
# ---------- お札 ----------
def tex(name, base, dark, stage):
    w, h = 1200, 560; im = Image.new("RGB", (w, h), base); d = ImageDraw.Draw(im); f = ImageFont.truetype(f"{W}/MPLUSRounded1c-Black.ttf", 120); lite = tuple(int(c + (255 - c) * .45) for c in base)
    d.rounded_rectangle((28, 28, w - 28, h - 28), 44, outline=dark, width=12); d.rounded_rectangle((58, 58, w - 58, h - 58), 30, fill=lite)
    for i in range(16): d.arc((90 + i * 62, 90, 300 + i * 62, h - 90), 0, 360, fill=base, width=6)
    d.ellipse((330, 40, 870, 520), fill=lite, outline=dark, width=10)
    for x, y in ((130, 130), (w - 130, 130), (130, h - 130), (w - 130, h - 130)): d.ellipse((x - 74, y - 74, x + 74, y + 74), fill=base, outline=dark, width=8); d.text((x, y), SYM, font=f, fill=dark, anchor="mm")
    R_ = random.Random(name + str(stage))
    if stage:
        ov = Image.new("L", (w, h), 0); o = ImageDraw.Draw(ov)
        for _ in range(7 * stage): x, y, q = R_.randint(0, w), R_.randint(0, h), R_.randint(40, 130); o.ellipse((x - q, y - q * .7, x + q, y + q * .7), fill=50 + 45 * stage)
        im.paste(Image.new("RGB", (w, h), (134, 104, 70)), mask=ov.filter(ImageFilter.GaussianBlur(26))); d = ImageDraw.Draw(im)
        for x in (300, 600, 900)[:1 + stage]: d.line([(x + R_.randint(-14, 14), y) for y in range(0, h + 1, 40)], fill=(110, 88, 66), width=4 + 2 * stage)
        d.line([(x, 280 + R_.randint(-12, 12)) for x in range(0, w + 1, 50)], fill=(120, 96, 72), width=3 + 2 * stage)
        if stage == 2: d.polygon(((930, 330), (1130, 250), (1150, 320), (950, 400)), fill=(255, 244, 214)); d.polygon(((60, 380), (250, 440), (230, 505), (40, 445)), fill=(255, 244, 214))
    p = f"{W}/{name}{stage}.png"; im.save(p); return p
def bill_mesh(name, base, dark, stage):
    w, h, nx, nz = 2.4, 1.12, 48, 22; a = (.0, .05, .105)[stage]; vs, uv = [], []
    for j in range(nz + 1):
        for i in range(nx + 1): x, z = (i / nx - .5) * w, (j / nz) * h; vs.append((x * (1 - .03 * stage), a * (math.sin(5.2 * x + 1.5 * z) + .6 * math.sin(11 * x - 5 * z) + .5 * math.sin(3 + 9 * z)), z * (1 - .03 * stage))); uv.append((i / nx, j / nz))
    fs = [(j * (nx + 1) + i, j * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i) for j in range(nz) for i in range(nx) if not (stage == 2 and ((nx - i) + (nz - j) * 1.1 < 8 + 1.5 * math.sin(i * 2.3) or (abs(i - 11) < (j < 5) * (5 - j) * .5)))]
    me = bpy.data.meshes.new(name); me.from_pydata(vs, [], fs); l = me.uv_layers.new()
    for q in me.loops: l.data[q.index].uv = uv[q.vertex_index]
    m = bpy.data.materials.new(name); m.use_nodes = True; n = m.node_tree; b = next(k for k in n.nodes if k.type == "BSDF_PRINCIPLED"); t = n.nodes.new("ShaderNodeTexImage"); t.image = bpy.data.images.load(tex(name, base, dark, stage)); n.links.new(t.outputs[0], b.inputs["Base Color"]); b.inputs["Roughness"].default_value = .55
    me.materials.append(m); me.update(); o = bpy.data.objects.new(name, me); sc.collection.objects.link(o); s = o.modifiers.new("s", "SOLIDIFY"); s.thickness = .035; o.data.shade_smooth(); o.location = HIDE; return o
MESH = {k: [bill_mesh(k, b, d, s) for s in range(3)] for k, b, d in (("lg", (238, 196, 120), (140, 92, 40)), ("sm", (150, 205, 235), (40, 92, 140)))}
if EN: MESH = {k: [bill_mesh(k, b, d, s) for s in range(3)] for k, b, d in (("lg", (150, 214, 160), (40, 110, 66)), ("sm", (190, 222, 140), (86, 120, 36)))}
class Bill:
    def __init__(s, kind, parent=None, face=True):
        s.r = empty(parent=parent); s.m = [dup(o, s.r) for o in MESH[kind]]; s.f = Face(s.r, 0, -.17, .66, 1.0) if face else None; m = mat("5B3A29", .5)
        for o in s.m: o.location = (0, 0, 0)
        for q in (-1, 1): ball(.1, (q * .42, -.03, -.03), m, s.r, (1, 1.3, .7))
        s.set(0)
    def set(s, st, t=0, sad=None, ph=0):
        for i, o in enumerate(s.m): o.hide_render = i != st
        if s.f: s.f.set(t, sad=st == 2 if sad is None else sad, ph=ph)
CONF = [mat(c, .6) for c in ("EEC478", "96CDEB", "FFFFFF", "D7A24E", "6FB2D8")] if not EN else [mat(c, .6) for c in ("96D6A0", "BEDE8C", "FFFFFF", "5FB473", "8FBF5A")]
def confetti(n, par): return [box((.16, .02, .07), HIDE, random.choice(CONF), par, 0) for _ in range(n)]
# ---------- つかむアーム ----------
ARM_ = empty(); STL, YEL = mat("C9CEDA", .3, coat=.5), mat("FFB400", .4, coat=.4); cyl(.05, 7, (0, 0, 3.9), STL, ARM_); cyl(.3, .3, (0, 0, .42), YEL, ARM_, .06); ball(.17, (0, 0, .2), STL, ARM_)
FING = []
for q in (-1, 1): g = empty((q * .14, 0, .3), ARM_); line([(0, 0, 0), (q * .32, 0, -.1), (q * .34, 0, -.34), (q * .1, 0, -.52)], .06, YEL, g); FING.append(g)
# ---------- A: シュレッダー ----------
RA = room(XA, "5A5F86", "6C6FA3", 8, "686D98"); SHR = empty((0, 0, 0), RA); BDY, BDY2 = mat("E2465A", .4, coat=.4), mat("B92F45", .4, coat=.4)
box((3.7, .35, 2.0), (0, -.95, 1.0), BDY, SHR, .1); box((3.7, .35, 2.0), (0, .95, 1.0), BDY, SHR, .1); box((3.6, 2.0, .3), (0, 0, .15), BDY2, SHR)
for q in (-1.7, 1.7): box((.35, 2.1, 2.0), (q, 0, 1.0), BDY, SHR, .1)
for q in (-1, 1): box((3.9, .3, .16), (0, q * .98, 2.0), PAPER, SHR, .05); box((.3, 2.2, .16), (q * 1.8, 0, 2.0), PAPER, SHR, .05)
SHF = Face(SHR, 0, -1.16, 1.2, 2.0); RL = []
for q in (-1, 1):
    r = empty((0, q * .42, 1.72), SHR); RL.append(r); cyl(.27, 3.0, (0, 0, 0), STL, r, .02, (0, math.pi / 2, 0))
    for i in range(10):
        for j in range(6): a = j * math.pi / 3 + i * .5; cone(.12, .02, .28, (-1.35 + i * .3, .36 * math.cos(a), .36 * math.sin(a)), mat("F2F4F8", .25, coat=.8), r, 0, (-(a - math.pi / 2), 0, 0) if 0 else (a - math.pi / 2, 0, 0), 8)
BA = Bill("lg"); LAMP = [ball(.12, (q * 1.5, -1.16, 1.65), mat("FF5A4D", .3, emit=1.5), SHR) for q in (-1, 1)]
# ---------- B: 寿命くらべ ----------
RB = room(XB, "FFE3B3", "FFD08A", 9); BL, BS = Bill("lg", RB), Bill("sm", RB)
for z in (.35, 3.0): box((4.6, 1.3, .22), (0, .2, z - .15), WOOD, RB, .06)
for q in (-2.15, 2.15): box((.18, 1.1, 5.0), (q, .3, 2.4), mat("8A4F2A", .6), RB)
# ---------- C: 人の手 ----------
RC = room(XC, "BDE8D0", "93D1B5", 12, "D2F2E1"); PP = []
for i in range(6): a = math.pi * (-.05 + 1.1 * i / 5); q = person(("FF5A5F", "FFB400", "2EC4B6", "3A86FF", "8338EC", "FF8FAB")[i], ("5B3A29", "2B2B2B", "C98A4B", "E8C06A")[i % 4], RC, ("FFCF9E", "C98B5E", "FFE0BD")[i % 3]); PP.append((*q, (1.75 * math.cos(a), .7 + 1.5 * math.sin(a), 0)))
BC = Bill("sm", RC)
# ---------- D: 検査 ----------
RD = room(XD, "C9D6EE", "9DB8E8", 14, "DAE4F6"); BNK = empty((0, 4.2, 0), RD); ST_ = mat("F4EFE4", .6)
box((5.0, 2, .4), (0, 0, .2), ST_, BNK); box((4.6, 1.6, 2.6), (0, .3, 1.7), mat("E3DBCB", .7), BNK); box((5.0, 2, .4), (0, 0, 3.2), ST_, BNK); prism([(-2.7, 0), (2.7, 0), (0, 1.1)], 1.9, (0, 0, 3.4), ST_, BNK, .06); [cyl(.2, 2.5, (-1.95 + i * .78, -.8, 1.7), ST_, BNK) for i in range(6)]; BNF = Face(BNK, 0, -1.0, 3.75, 1.3)
box((9, 1.5, .5), (0, .2, .35), mat("5B6478", .5), RD); box((9, 1.3, .06), (0, .2, .63), DARK, RD); TK = [box((.06, 1.3, .03), HIDE, mat("8892A8", .5), RD, 0) for _ in range(14)]
for q in (-1, 1): box((.28, 1.7, 2.5), (q * .8 - .5, .2, 1.25), mat("7A5CFF", .4, coat=.4), RD, .08)
box((2.1, 1.8, .6), (-.5, .2, 2.55), mat("7A5CFF", .4, coat=.4), RD, .1); OK_, NG_ = ball(.24, (-.5, -.75, 2.58), mat("3DFF7E", .3, emit=1.6), RD), ball(.24, (-.5, -.75, 2.58), mat("FF4433", .3, emit=1.8), RD)
SH2 = empty((1.15, -1.75, 0), RD); box((1.9, .9, .95), (0, 0, .48), BDY, SH2, .1); box((1.5, .4, .06), (0, 0, .97), DARK, SH2, .02); SH2F = Face(SH2, 0, -.47, .5, 1.0)
BD = [Bill("sm", RD), Bill("sm", RD), Bill("lg", RD)]; CD_ = confetti(60, RD); CV = [(random.uniform(-1, 1), random.uniform(-.6, .4), random.uniform(1.5, 3)) for _ in CD_]
# ---------- E: 紙吹雪 ----------
RE_ = room(XE, "E9C9F2", "CDA6E8", 11, "F1DBF7"); CE = confetti(420, RE_); [setattr(o, 'scale', (1.7, 1.5, 1.9)) for o in CE]; CP = []
for i in range(420): q = 2.3 * math.sqrt(random.random()); a = random.uniform(0, 6.28); CP.append((q * math.cos(a), .4 + q * .77 * math.sin(a), max(.05, -.1 + 1.42 * math.sqrt(max(0, 1 - (q / 1.75) ** 2)) + random.uniform(-.02, .08)), random.uniform(-.6, .6), random.uniform(-.6, .6), random.uniform(0, 6.28)))
HILL = ball(1.0, (0, .4, -.1), CONF[0], RE_, (1.75, 1.35, 1.4), 32)
# ---------- F: 新しいお札 ----------
RF = room(XF, "BFE3FF", "8CC6FF", 12, "D8EEFF"); BF, BO = Bill("lg", RF), Bill("lg", RF); F1, F1F = person("FF5A5F", "2B2B2B", RF); F2, F2F = person("27B36A", "C98A4B", RF); CF_ = confetti(80, RF)
SPK = [prism([(0, .16), (.04, .04), (.16, 0), (.04, -.04), (0, -.16), (-.04, -.04), (-.16, 0), (-.04, .04)], .04, HIDE, mat("FFF3A0", .4, emit=1.2), RF, 0) for _ in range(14)]
CLO = box((.42, .12, .34), HIDE, mat("FF8FAB", .8), RF, .08)
# ---------- G: 旅 ----------
RG = empty((XG, 0, 0)); box((60, .3, 40), (0, 9, 6), mat("7FB8FF", .8, emit=.15), RG, 0); GL = empty((0, .6, -.6), RG); ball(2.0, (0, 0, 0), mat("58B7F0", .4, coat=.3), GL, seg=48)
for i in range(16): a, b = i * 2.4, math.asin(-.9 + 1.8 * (i + .5) / 16); ball(.62, (1.62 * math.cos(b) * math.cos(a), 1.62 * math.sin(b), 1.62 * math.cos(b) * math.sin(a)), mat("6CCB7A", .6), GL, (1.05, 1.05, 1.05), 20)
for i in range(12):
    a = i * math.pi / 6 + .2; e = empty((2.12 * math.sin(a), -.35 if i % 2 else .35, 2.12 * math.cos(a)), GL); e.rotation_euler = (0, a, 0)
    if i % 2: box((.36, .36, .36), (0, 0, .15), PAPER, e); cone(.32, .02, .28, (0, 0, .46), mat(("FF5A5F", "FFB400", "8338EC")[i // 2 % 3], .5), e, v=4)
    else: cyl(.05, .25, (0, 0, .1), WOOD, e); cone(.22, .02, .5, (0, 0, .42), mat("2E9E5B", .6), e)
CLD = []
for i in range(5):
    k = empty(((i - 2) * 1.6, 3.5 + i % 2, 3.0 + (i * 1.3) % 2.6), RG); CLD.append(k); [ball(r_, (x_, 0, 0), PAPER, k, seg=16) for r_, x_ in ((.32, -.35), (.45, 0), (.3, .38))]
BG_ = Bill("lg", RG)

LG, SM, RED_, CUT, N0, N1, NEW, BACK = at(1, P["lg"]), at(1, P["sm"]), at(3, P["red"]), at(3, P["cut"]), at(4, P["n0"]), at(4, P["n1"]), at(5, P["new"]), at(6, P["back"]); HOP = [S[2] + .15 + i * (S[3] - S[2] - .5) / 8 for i in range(8)]
Y0, Y1 = S[1] + .05, S[2] - .5; LIFE = (7, 24, 24) if EN else (1.5, 4.5, 5)
DIE = [Y0 + (Y1 - Y0) * LIFE[0] / LIFE[2], Y0 + (Y1 - Y0) * LIFE[1] / LIFE[2]]
json.dump(dict(lg=LG, sm=SM, red=RED_, cut=CUT, r0=N0, r1=N1, new=NEW, back=BACK, hop=HOP, y0=Y0, y1=Y1, ymax=LIFE[2], die=DIE), open(f"{W}/events.json", "w"))
c = .12
SHOTS = [(0, S[1] - c, XA, ((0, 0, 2.45), (0, -9.8, 5.2)), ((0, 0, 2.4), (0, -9.0, 4.8))), (S[1] - c, S[2] - c, XB, ((0, .2, 2.45), (0, -10.8, 3.4)), ((0, .2, 2.45), (0, -10.4, 3.0))), (S[2] - c, S[3] - c, XC, ((0, .5, 1.35), (0, -8.6, 4.9)), ((0, .5, 1.35), (0, -7.9, 4.0))),
    (S[3] - c, S[4] - c, XD, ((0, .2, 1.7), (.6, -10.8, 5.2)), ((.1, .2, 1.6), (-.2, -9.8, 4.5))), (S[4] - c, S[5] - c, XE, ((0, .3, 1.6), (0, -10.2, 4.2)), ((0, .3, 1.7), (0, -11, 4.0))), (S[5] - c, BACK - .08, XF, ((0, .3, 1.6), (0, -10.6, 3.8)), ((0, .3, 1.5), (0, -9.6, 3.0))), (BACK - .08, END + 1, XG, ((0, .4, 1.4), (0, -9.8, 3.2)), ((0, .3, 1.7), (0, -9.0, 3.0)))]
NIGHT = ((.62, .62, .95), .5, 620, (1, .88, .75), 300, (.7, .75, 1)); LOOKS = {**{x: DAY for x in (XB, XC, XD, XE, XF, XG)}, XA: NIGHT}
def grab(x, y, z, open_=0):
    ARM_.location = (x, y, z)
    for g, q in zip(FING, (-1, 1)): g.rotation_euler = (0, -q * .7 * open_, 0)
def body(t, i, x):
    ARM_.location = HIDE; BA.r.location = HIDE
    if x == XA:
        z = 2.95 - .6 * ease(t, .15, S[1] - .5) + .05 * math.sin(t * 40) * (t > .5) * .5; sw = .1 * math.sin(t * 2.2); BA.r.location = (-1.25 * sw, 0, z - .0); BA.r.rotation_euler = (0, sw + .02 * math.sin(t * 45), 0); BA.r.scale = (1.0,) * 3; BA.set(2, t); wide(BA.f)
        ARM_.rotation_euler = (0, sw, 0); grab(-1.25 * sw + 1.25 * math.sin(sw), 0, z + 1.38 * math.cos(sw))
        for r, q in zip(RL, (-1, 1)): r.rotation_euler = (q * t * 7, 0, 0)
        SHF.set(t); SHR.location = (.02 * math.sin(t * 50), 0, .02 * abs(math.sin(t * 31)))
        for o in LAMP: o.scale = (1 + .5 * max(0, math.sin(t * 12)),) * 3
    if x == XB:
        ARM_.rotation_euler = (0, 0, 0); yr = LIFE[2] * cl((t - Y0) / (Y1 - Y0))
        for b, z, lf, d, ph in ((BL, 3.0, LIFE[1], DIE[1], 0), (BS, .35, LIFE[0], DIE[0], 1)):
            st = 0 if yr < lf * .4 else 1 if yr < lf * .85 else 2; fall = ease(t, d, .3) if t > d else 0; b.r.location = (0, .1, z + .08 + (.12 * abs(math.sin(t * 8 + ph)) * (1 - .4 * st) if t < d else 0)); b.r.scale = (1.3,) * 3; b.r.rotation_euler = (-.55 * fall, .05 * math.sin(t * 8 + ph) * (t < d), 0); b.set(st, t, ph=ph)
            if t > d: shut(b.f)
    if x == XC:
        n = sum(t >= h for h in HOP); j = max(0, n - 1); od = (0, 3, 5, 1, 4, 2, 0, 5, 3); k = ease(t, HOP[j], .34) if n else 0; a, b = PP[od[j]][2], PP[od[j + 1]][2]
        p = arc((a[0], a[1] - .55, 1.0), (b[0], b[1] - .55, 1.0), k, .9); BC.r.location = p; BC.r.scale = (.9,) * 3; BC.r.rotation_euler = (0, 6.28 * k * (1 if b[0] > a[0] else -1) if 0 < k < 1 else 0, 0); BC.set(0 if n < 4 else 1 if n < 7 else 2, t)
        for q, (r, f, l) in enumerate(PP): h = [HOP[m] for m in range(8) if od[m] == q or od[m + 1] == q]; r.location = (l[0], l[1], sum(hop(t, m + .05, .35, .25) for m in h)); r.scale = (1.12,) * 3; f.set(t, ph=q)
    if x == XD:
        v = 3.1; stop = RED_; tt = t - S[3]; X = lambda off: -3.4 + off + (t - S[3] + .3) * 2.0
        BNF.set(t); on = "ok" if RED_ - .75 < t < RED_ - .1 else "ng" if RED_ <= t < CUT + .3 else ""
        OK_.location = (-.5, -.75, 2.58) if on == "ok" else HIDE; NG_.location = (-.5, -.75, 2.58) if on == "ng" else HIDE; NG_.scale = (1 + .3 * max(0, math.sin(t * 22)),) * 3
        px = keyed(t, [(S[3] - .3, (-2.4, 0)), (RED_ - .7, (-.5, 0)), (RED_ - .45, (-.5, 0)), (RED_ + .3, (4.0, 0))])[0]; b = BD[0]; b.r.location = (px, 0, .7) if px < 3.9 else HIDE; b.set(0, t); b.r.scale = (.85,) * 3
        p2 = keyed(t, [(S[3] - .3, (-5.4, 0)), (RED_ - .4, (-2.6, 0)), (RED_ + .02, (-.5, 0)), (CUT - .45, (-.5, 0))])[0]; b = BD[1]; e = ease(t, CUT - .5, .5); b.r.location = arc((p2, 0, .7), (1.15, -1.75, .75 - .5 * 0), e, 1.5) if t < CUT else (1.15, -1.75, .75 - 1.3 * cl((t - CUT) / .45)) if t < CUT + .45 else HIDE; b.r.rotation_euler = (0, .1 * math.sin(t * 40) * (RED_ < t < CUT - .4) + 6.28 * e * (e < 1), 0); b.r.scale = (.85 - .15 * e,) * 3; b.set(2, t, ph=1)
        p3 = keyed(t, [(RED_, (-5.6, 0)), (CUT + .2, (-2.4, 0)), (S[4], (-.4, 0))])[0]; b = BD[2]; b.r.location = (p3, 0, .7) if p3 > -5 else HIDE; b.set(0, t, ph=2); b.r.scale = (.85,) * 3
        for j, o in enumerate(TK): o.location = (-4.2 + (j * .62 + t * 2.0) % 8.7, .2, .67)
        SH2.location = (1.15 + .05 * math.sin(t * 60) * (CUT < t < CUT + .7), -1.75, .0); SH2F.set(t)
        for j, (o, q) in enumerate(zip(CD_, CV)): u = t - CUT - .08 - (j % 6) * .07; o.location = (1.15 + q[0] * u * 1.6, -1.9 + q[1] * u, max(.06, 1.0 + q[2] * 1.5 * u - 4.5 * u * u)) if u > 0 else HIDE; o.rotation_euler = (9 * u + j, 7 * u, j)
    if x == XE:
        for j, (o, p) in enumerate(zip(CE, CP)): g = S[4] - .5 + (N1 - S[4] + .35) * j / 420; e = cl((t - g + .8) / .8); o.location = (p[0] + .3 * math.sin(e * 9 + j) * (1 - e), p[1], p[2] + 6.5 * (1 - e)) if e > 0 else HIDE; o.rotation_euler = (p[3] + 11 * (1 - e), p[4] + 8 * (1 - e), p[5])
        k = .25 + .75 * ease(t, S[4] - .3, N1 - S[4] + .3); HILL.scale = (1.75 * k, 1.35 * k, 1.38 * k)
    if x == XF:
        e = ease(t, NEW - .1, .5); b = back(t, NEW + .1, .45); s6 = t > S[6] - .1
        BO.r.location = (0, 0, .35 + 0 * e) if t < NEW else HIDE; BO.r.scale = (1.1 * (1 - .9 * e),) * 3; BO.r.rotation_euler = (0, 6.28 * e, 0); BO.set(2, t)
        BF.r.location = (0, 0, .35 + .14 * abs(math.sin(t * 7)) * (not s6)) if t > NEW + .1 else HIDE; BF.r.scale = (max(.02, 1.1 * b),) * 3; BF.set(0, t)
        if s6: shut(BF.f)
        for j, o in enumerate(CF_): u = (t - NEW) * 1.0; a = j * 2.4; q = 1 + (j * .37) % 1; o.location = (q * 1.7 * math.cos(a) * u * 1.4, -.3, .9 + q * 2.6 * u * abs(math.sin(a)) + .5 * u - 3.4 * u * u) if 0 < u < 1.1 else HIDE; o.rotation_euler = (9 * u + j, 5 * u, j)
        for j, o in enumerate(SPK): u = (t * 1.1 + j / 14) % 1; a = j * 2.4; o.location = (1.5 * math.cos(a), -.5, .95 + .85 * math.sin(a)) if t > NEW + .4 else HIDE; o.scale = (max(.01, math.sin(math.pi * u)) * (1.5 if s6 else 1),) * 3
        for j, (r, f, q) in enumerate(((F1, F1F, -1), (F2, F2F, 1))): r.location = (q * 1.62, .75, .2 * abs(math.sin(t * 6.5 + j)) if t > NEW + .3 else 0); r.scale = (1.4,) * 3; r.rotation_euler = (0, 0, -.3 * q); f.set(t, sad=t < NEW, ph=j)
        w = (t - S[6]) * 5; CLO.location = (.85 + .2 * math.cos(w), -.42, .95 + .3 * math.sin(w)) if s6 else HIDE; CLO.rotation_euler = (0, .4 * math.sin(w), 0)
    if x == XG:
        u = (t - BACK) / (END - BACK); GL.rotation_euler = (0, -(t - BACK) * .75, 0); g = ease(t, END - .95, .5); up = ease(t, END - .4, .4); st = 0 if u < .33 else 1 if u < .62 else 2
        BG_.r.location = (0, .1, 1.5 + .16 * abs(math.sin(t * 9)) * (g < 1) + 1.2 * up); BG_.r.scale = (.95,) * 3; BG_.r.rotation_euler = (0, .07 * math.sin(t * 9) * (g < 1), 0); BG_.set(st, t, sad=g > .8)
        ARM_.rotation_euler = (0, 0, 0); grab(XG, .1, 6.5 - 3.65 * g + 1.2 * up, 1 - ease(t, END - .5, .12)) if g > 0 else None
        for j, k in enumerate(CLD): k.location.x = 4 - ((j * 1.7 + (t - BACK) * .8) % 8)
stage(SHOTS, LOOKS, body, dict(lg=(XB, .1, 4.8), sm=(XB, .1, 2.15)))
