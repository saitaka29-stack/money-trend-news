"""忘れ物の傘。電車 → 警察の棚 → 100本に1本 → 保管場所 → 中古品のお店 → 雨の日 → 電車（また忘れられる）"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from world import *
P = dict(gone=.6, n0=.12, n1=.55, one=.42, week=.42, buy=.62, rain=.4, back=.44) if EN else dict(gone=.42, n0=.42, n1=.88, one=.55, week=.42, buy=.66, rain=.45, back=.43)
XA, XB, XC, XD, XE, XF = range(0, 360, 60)
RED, RED2, STEEL, HOOK = mat("FF4F6D", .4, coat=.4), mat("E23457", .4, coat=.4), mat("C9CEDA", .3, coat=.5), mat("FFC94A", .35, coat=.5)
def hook(z, k, m, parent=None): return line([(0, 0, z - .35 * k)] + [(.16 * k - .16 * k * math.cos(a), 0, z + .16 * k * math.sin(a)) for a in [math.pi * i / 12 for i in range(13)]] + [(.32 * k, 0, z - .08 * k)], .055 * k, m, parent)
def closed(col):     # たくさん並べる用。高さ約2
    m = mat(col, .4, coat=.4); o = join([cone(.05, .23, 1.25, (0, 0, .78), m), cone(.23, .06, .18, (0, 0, 1.49), m), cyl(.03, 1.9, (0, 0, 1.0), STEEL, v=10), torus(.2, .025, (0, 0, 1.1), PAPER), hook(1.92, 1, HOOK)]); o.location = HIDE; return o
KIND = [closed(c) for c in ("FF4F6D", "3A86FF", "2EC4B6", "FFB400", "8338EC", "7BC950", "F5F5FF", "22304F")]
def hero():
    r = empty(); cone(.09, .46, 1.6, (0, 0, 1.0), RED, r, .05); cone(.46, .1, .3, (0, 0, 1.95), RED2, r, .04); cyl(.05, .3, (0, 0, .12), STEEL, r); cyl(.05, .6, (0, 0, 2.3), STEEL, r); hook(2.65, 1.7, HOOK, r)
    for i in range(5): a = math.pi * (1.15 + .175 * i); line([(.1 * math.cos(a), .1 * math.sin(a), .22), (.47 * math.cos(a), .47 * math.sin(a), 1.8)], .018, RED2, r)
    return r, Face(r, 0, -.44, 1.5, 1.0)
def canopy():
    r = empty()
    for i in range(8):      # 8枚の布
        me = bpy.data.meshes.new("c"); vs, fs = [], []
        for a in range(7):
            for h in range(9):
                u = (i + a / 6) * math.pi / 4; v = h / 8 * math.pi / 2; dip = .16 * (h / 8) ** 3 * (1 - (2 * a / 6 - 1) ** 2); vs.append((1.5 * math.sin(v) * math.cos(u) * (1 - .03 * (1 - (2 * a / 6 - 1) ** 2)), 1.5 * math.sin(v) * math.sin(u) * (1 - .03 * (1 - (2 * a / 6 - 1) ** 2)), 1.0 * math.cos(v) + dip))
        for a in range(6):
            for h in range(8): fs.append((a * 9 + h, a * 9 + h + 1, a * 9 + h + 10, a * 9 + h + 9))
        me.from_pydata(vs, [], fs); me.update(); o = bpy.data.objects.new("c", me); sc.collection.objects.link(o); fin(o, RED if i % 2 else mat("FF7F96", .4, coat=.4), r); s = o.modifiers.new("s", "SOLIDIFY"); s.thickness = .04
    ball(.1, (0, 0, 1.05), HOOK, r); cyl(.045, 2.3, (0, 0, -.15), STEEL, r); hook(-1.3, -1.5, HOOK, r)
    return r, Face(r, 0, -1.36, .5, 1.6)
HU, HUF = hero(); CU, CUF = canopy()
# ---------- A: 電車 ----------
RA = empty(); WALLC, GRN = mat("F3EBDD", .6), mat("3BA88B", .7); box((30, 12, .3), (0, 0, -.15), mat("9AA6B2", .6), RA, 0); box((30, .12, .02), (0, -1.3, .01), mat("FFD23F", .5), RA, 0)
box((4.1, .3, 2.35), (-1.25, 1.75, 1.17), WALLC, RA, .02); box((9, .3, 3.6), (0, 1.75, 6.0), mat('8CC9BC', .7), RA, .02); box((9, .5, .3), (0, 1.6, 4.35), mat("DDE3EA", .4), RA)
for x in (-3.2, -1.25, .72): box((.3, .3, 2.2), (x, 1.75, 3.3), WALLC, RA, .02)
box((4, .3, 7), (4.55, 1.85, 3), WALLC, RA, .02)
box((3.5, 1.1, .3), (-1.2, .95, .75), GRN, RA, .12); box((3.5, .28, 1.0), (-1.2, 1.45, 1.4), GRN, RA, .12); box((3.5, .9, .55), (-1.2, 1.05, .32), mat("6F7C8A", .5), RA); cyl(.06, 4.2, (.66, .5, 2.2), STEEL, RA)
DR = [empty((0, 1.72, 0), RA) for _ in range(2)]
for d, q in zip(DR, (-1, 1)):
    m = mat("C4CDD6", .35, coat=.4)
    for b in (((.84, .12, 2.0), (0, 0, 1.0)), ((.84, .12, .9), (0, 0, 3.75)), ((.16, .12, 1.4), (-.34, 0, 2.6)), ((.16, .12, 1.4), (.34, 0, 2.6))): box(*b, m, d, .03)
    box((.05, .16, .4), (-q * .33, -.03, 1.7), DARK, d, .02)
OUT = empty((0, 3.4, 0), RA); box((90, .2, 14), (0, 6, 3), mat("AEE3FF", .8, emit=.6), RA, 0); box((30, 5, .25), (0, 4.4, -.05), mat("CFC7B8", .8), RA, 0)
for i in range(26): h = random.uniform(1.6, 3.6); box((random.uniform(.8, 1.3), .5, h), ((i - 6) * 1.7, 1.2, h / 2), mat(random.choice(("FFB4A2", "FFD6A5", "CDB4DB", "A0C4FF", "B5E48C")), .7, emit=.2), OUT, .03)
cyl(.05, 9, (0, .2, 5.0), STEEL, RA, rot=(0, math.pi / 2, 0)); STR = []
for i in range(5): s = empty((-2.2 + i * 1.05, .2, 5.0), RA); box((.07, .03, .6), (0, 0, -.32), mat('FF9F43', .5), s, .01); torus(.17, .035, (0, 0, -.76), mat('FF9F43', .5), s, (math.pi / 2, 0, 0)); STR.append(s)
M1, M1F = person("3A86FF", "5B3A29"); EXC = text("!", 1.1, HIDE, mat("FFE03A", .4, emit=.8))
# ---------- B: 警察の棚 ----------
RB = room(XB, "C8D3E6", "A9BCE0", 8); SHB = []
for r in range(4):
    box((6.2, .8, .16), (0, 1.3 + r * .9, .1 + r * 1.35), mat("8C9BB8", .4), RB); box((6.2, .1, .5), (0, .95 + r * .9, .32 + r * 1.35), mat("6D7FA3", .4), RB)
    for i in range(14): o = dup(KIND[(i * 3 + r * 5) % 8], RB); o.scale = (.62,) * 3; SHB.append((o, (-2.73 + i * .42, 1.3 + r * .9, .16 + r * 1.35), (i * 5 + r * 3) % 14 / 14, random.uniform(-.1, .1)))
def police(par): r, f = person("2F4B8F", "2B2B2B", par); m = mat("2F4B8F", .4); cyl(.46, .2, (0, .02, 1.62), m, r, .06); cyl(.4, .05, (0, -.28, 1.53), DARK, r, .02); ball(.07, (0, -.45, 1.64), GOLD, r); return r, f
PO, POF = police(RB)
# ---------- C: 100本に1本 ----------
RC = room(XC, "E3E8F2", "C6D3EA", 13); GRID = []
for i in range(10):
    for j in range(10): o = dup(KIND[(i * 3 + j * 5) % 7 + 1], RC); o.scale = (.62,) * 3; GRID.append((o, ((i - 4.5) * .5, (j - 1.5) * .62, 0), (i + j) / 18))
OW, OWF = person("FFB400", "C98A4B", RC); O1 = dup(KIND[0], RC); STEP = cyl(.34, .05, HIDE, mat("FFE03A", .4, emit=.6), RC)
# ---------- D: 保管場所 ----------
RD = room(XD, "D8CDBB", "C2B49E", 3.6); ST, STF = person("7A8794", "2B2B2B", RD); PIL = []
for q in (-2.9, 2.9): box((.3, 5, 4.6), (q, 1.5, 2.3), mat("AD9F88", .8), RD)
for i in range(120):
    z = .15 + 2.6 * (i / 120) ** 1.1; a = random.uniform(-2.3, 2.3); o = dup(KIND[i % 8], RD); y = random.uniform(.3, 2.9) + (0 if z > .5 else -.5); PIL.append((o, (a, y + z * .25, z * (1.15 - .2 * abs(a) / 2.3)), (random.uniform(1.1, 2.0), random.uniform(-.5, .5), random.uniform(0, 6.28)))); o.scale = (.7,) * 3
SWT = [ball(.07, HIDE, mat("7FD3FF", .1, coat=1), RD, (1, 1, 1.5), 12) for _ in range(4)]
# ---------- E: 中古品のお店 ----------
RE_ = room(XE, "FFE2A8", "FFC9A3", 13, "FFF0CC"); HS, HSF = house(RE_, "FFF6E6", "2EC4B6", "REUSE", 3.0, sz=.5); CAL, PG = calendar(RE_); DAYT = [text(str(i + 1), .85, (0, -.06, .72), DARK, CAL) for i in range(14)]
TAG = empty(); box((.8, .06, .5), (0, 0, -.45), PAPER, TAG, .05); text("SALE", .26, (0, -.05, -.45), mat("E23457", .5), TAG); cyl(.012, .25, (0, 0, -.1), DARK, TAG)
# ---------- F: 雨の日 ----------
RF = room(XF, "6E93B8", "7C9CC4", 11, "86AACC"); M2, M2F = person("FFB400", "2B2B2B", RF); RP = [(random.uniform(-3.2, 3.2), random.uniform(-2.5, 4), random.random()) for _ in range(110)]; DROP = [cyl(.017, .5, HIDE, mat("D6F1FF", .2, emit=.6), RF, 0, v=6) for _ in RP]
PUD = [cyl(r, .02, (x, y, .075), mat("A9CCE8", .1, coat=1), RF, 0) for x, y, r in ((-1.7, -.8, .55), (1.6, -.3, .7), (.3, -1.9, .45))]
BOW = [torus(3.3 + i * .22, .115, (0, 8, .4), mat(c, .5, emit=.35), RF, (math.pi / 2, 0, 0)) for i, c in enumerate(("8338EC", "3A86FF", "2EC46B", "FFD23F", "FF8A1F", "FF4F6D"))]
SUN = ball(.75, HIDE, mat("FFD23F", .4, emit=.9), RF)

GONE, BACK = at(0, P["gone"]), at(6, P["back"]); ONE, WEEK, BUY = at(2, P["one"]), at(4, P["week"]), at(4, P["buy"]); RAIN = at(5, P["rain"]); SUNNY = S[6] + .1; N0, N1 = at(1, P["n0"]), at(1, P["n1"])
json.dump(dict(gone=GONE, back=BACK, one=ONE, week=WEEK, buy=BUY, rain=RAIN, sunny=SUNNY, r0=N0, r1=N1), open(f"{W}/events.json", "w"))
c = .12; A0 = ((.12, .8, 2.35), (.12, -10.9, 3.1)); A1 = ((-.4, .8, 2.1), (-.3, -8.6, 2.7))
SHOTS = [(0, GONE, XA, A0, A0), (GONE, S[1] - c, XA, A0, A1), (S[1] - c, S[2] - c, XB, ((0, 1.5, 2.2), (0, -9.0, 3.8)), ((0, 1.7, 2.6), (0, -11.0, 4.8))), (S[2] - c, S[3] - c, XC, ((0, -.2, .6), (0, -9.9, 7.9)), ((0, -.3, .6), (0, -9.4, 6.8))),
    (S[3] - c, S[4] - c, XD, ((0, .8, 1.6), (0, -10.4, 3.6)), ((0, .8, 1.8), (0, -9.6, 3.2))), (S[4] - c, S[5] - c, XE, ((0, 1.2, 1.8), (0, -11.4, 5.2)), ((0, 1.2, 1.8), (0, -10.4, 4.4))),
    (S[5] - c, BACK - .08, XF, ((0, .5, 2.0), (0, -10.8, 3.2)), ((0, .5, 2.3), (0, -12.4, 3.6))), (BACK - .08, END + 1, XA, A0, A0)]
RAINY = ((.6, .72, .95), .5, 420, (.8, .88, 1), 260, (.7, .82, 1)); LOOKS = {**{x: DAY for x in (XA, XB, XC, XD, XE)}, XF: RAINY}; LOOKS[XA] = ((.85, .9, 1), .7, 620, (1, .95, .88), 320, (.88, .94, 1))
LT = lambda: [o for o in sc.collection.objects if o.type == "LIGHT"]
def body(t, i, x):
    for o in (HU, CU, M1, EXC, TAG): o.location = HIDE
    if x == XA:
        first = i <= 1; te = END - t; v = max(0, t - 1.25) if first else 0
        go = 1.6 * v ** 1.6 if first else -1.2 * max(0, te - .75) ** 1.6; OUT.location.x = -go % 1.7 - 1.7 if 0 else -go
        op = 1 - ease(t, .75, .4) if first else ease(t, END - .7, .35); DR[0].location.x, DR[1].location.x = 1.31 - .8 * op, 2.15 + .8 * op
        run_ = min(1, v) if first else cl(te - .75); sw = .16 * math.sin(t * 5) * run_
        for j, s in enumerate(STR): s.rotation_euler = (0, sw + .03 * math.sin(t * 7 + j) * run_, 0)
        e = ease(t, .05, .75); M1.location = (1.73, .2 + 3.0 * e, .1 * abs(math.sin(t * 14)) * (e > 0)) if first and t < 1.2 else (1.73, .2, .02 * abs(math.sin(t * 9)) * run_) if not first else HIDE; M1.rotation_euler = (0, 0, math.pi if first or te < .8 else math.pi * ease(t, END - 1.3, .5)); M1.scale = (1.35,) * 3; M1F.set(t)
        sh = first and t > .95; HU.location = (-1.0, .55, .88 + (hop(t, .95, .4, .4) if first else 0) + .03 * abs(math.sin(t * 10)) * run_); HU.rotation_euler = (-.12, -.1 + sw * .4 + (.05 * math.sin((t - .95) * 18) * math.exp(-(t - .95) * 2) if sh else 0), .12 * (sh and t > GONE)); HU.scale = (.98,) * 3
        HUF.set(t, sad=sh, ph=1)
        if sh and t < GONE + .4: wide(HUF)
        EXC.location = (-.05, .3, 3.3) if sh and t < GONE + .5 else HIDE; EXC.scale = (max(.01, back(t, .95, .25)),) * 3; EXC.rotation_euler = (1.5, .1 * math.sin(t * 10), 0)
    if x == XB:
        for o, p, v, r in SHB: g = S[1] + (N1 - S[1] - .1) * v * .98; e = cl((t - g + .3) / .3); o.location = (p[0], p[1], p[2] + 3 * (1 - e * e)) if e > 0 else HIDE; o.rotation_euler = (0, r + .15 * wob(t, g), 0)
        PO.location = (1.5, -.35, .15 * abs(math.sin(t * 9))); PO.rotation_euler = (0, .07 * math.sin(t * 9), -.35); PO.scale = (1.2,) * 3; POF.set(t, sad=t > N1, ph=1)
    if x == XC:
        e = ease(t, ONE, .8)
        for o, p, v in GRID:
            d = ease(t, ONE + .5 + .3 * v, .4); me_ = abs(p[0] - .25) < .1 and abs(p[1] - .93) < .32 and p[1] < 1; o.location = HIDE if me_ else (p[0], p[1], hop(t, S[2] + .05 + v * .5, .35, .3)); o.rotation_euler = (.0, .32 * d * math.sin(p[0] * 9 + p[1] * 5), 0)
        s = (.25, .93, 0); O1.location = arc(s, (.55, -2.35, .35), e, 2.6) if e > 0 else (s[0], s[1], hop(t, S[2] + .3, .35, .3) + .25 * ease(t, ONE - .3, .3)); O1.rotation_euler = (0, 0, 6.28 * e); O1.scale = (.62 + .2 * e,) * 3
        STEP.location = (.25, .93, .03) if t > ONE - .2 else HIDE; OW.location = (-.15, -2.3, hop(t, ONE + .85, .4, .4) + hop(t, ONE + 1.3, .4, .3)); OW.scale = (1.0,) * 3; OWF.set(t, sad=t < ONE + .5)
    if x == XD:
        T0, T1 = S[3] - 1.3, S[4] - .5
        for j, (o, p, r) in enumerate(PIL): g = T0 + (T1 - T0) * j / 120; e = cl((t - g + .35) / .35); o.location = (p[0], p[1], p[2] + 4.5 * (1 - e * e)) if e > 0 else HIDE; o.rotation_euler = (r[0] + 2 * (1 - e), r[1], r[2])
        ST.location = (0, -1.25, .05 * abs(math.sin(t * 12))); ST.rotation_euler = (0, .1 * math.sin(t * 12), 0); ST.scale = (1.3,) * 3; STF.set(t, sad=True)
        for j, o in enumerate(SWT): u = (t * 1.6 + j / 4) % 1; q = (-1, 1)[j % 2]; o.location = (q * (.62 + .5 * u), -1.5, 2.05 + .5 * u - 1.0 * u * u)
    if x == XE:
        n = cl((t - S[4] - .1) / (WEEK - S[4])) * 13.99; d = int(n); fr = n - d
        for j, o in enumerate(DAYT): o.hide_render = j != d
        PG.rotation_euler = (-2.7 * fr, 0, 0); PG.scale = (1 if .05 < fr < .97 and d < 13 else .01,) * 3
        q = ease(t, WEEK + .1, .3); CAL.location = (0 - 6 * q, -1.2, .1 + hop(t, WEEK - .15, .3, .25)); CAL.scale = (1.35,) * 3
        e = ease(t, BUY + .15, .75); a = (0, -1.0, 0); k = .95 - .35 * e; h = back(t, WEEK + .15, .35)
        if t > WEEK + .15 and e < 1: HU.location = V3(arc(a, (0, 1.75, .1), e, 1.4)) + V3((XE, 0, hop(t, BUY - .15, .3, .3))); HU.scale = (k * h,) * 3; HU.rotation_euler = (0, .06 * math.sin(t * 6), 6.28 * e); HUF.set(t, ph=1)
        if t > BUY - .2 and e < 1: TAG.location = HU.matrix_basis @ V3((.5, -.42, 1.95)); TAG.scale = (k * 1.25 * back(t, BUY - .2, .3),) * 3; TAG.rotation_euler = (0, .35 * math.sin(t * 9), 6.28 * e)
        HS.scale = (1 + .06 * wob(t, BUY + .85), 1, 1 - .06 * wob(t, BUY + .85)); HSF.set(t)
    if x == XF:
        got = back(t, RAIN, .45); sun = ease(t, SUNNY, .5); bg.inputs[0].default_value = (.6 + .25 * sun, .72 + .2 * sun, .95 + .05 * sun, 1); bg.inputs[1].default_value = .5 + .25 * sun
        for o, en, a0 in zip(LT(), (420, 260), ((.8, .88, 1), (.7, .82, 1))): o.data.energy = en * (1 + 1.1 * sun); o.data.color = mix(a0, (1, .95, .85), sun)
        hp = .3 * abs(math.sin((t - SUNNY) * 7)) if t > SUNNY + .2 else 0
        M2.location = (0, 0, .06 + hop(t, RAIN + .35, .4, .3) + hp); M2.scale = (1.35,) * 3; M2.rotation_euler = (0, .05 * math.sin(t * 25) * (t < RAIN), 0); M2F.set(t, sad=t < RAIN + .2)
        CU.location = (XF + .35, .1, 2.85 + 3.5 * (1 - got) + hp) if t > RAIN - .02 else HIDE; CU.rotation_euler = (.0, .06 + .04 * math.sin(t * 5), 0); CU.scale = (1.0,) * 3; CUF.set(t, ph=1)
        for j, (o, (px, py, ph)) in enumerate(zip(DROP, RP)):
            z = 6.5 * (1 - (t * 1.9 + ph) % 1); cov = got > .6 and math.hypot(px - .35, py) < 1.55 and z < 3.2 + hp; o.location = (px, py, z) if not cov and ph > sun * 1.05 - .05 and sun < 1 else HIDE
        for j, o in enumerate(BOW): e = back(t, SUNNY + .1 + j * .05, .4); o.location = (0, 8, .4 - 5 * (1 - e)) if t > SUNNY + .1 else HIDE
        SUN.location = (-2.25, 7, 4.9) if t > SUNNY else HIDE; SUN.scale = (max(.01, back(t, SUNNY, .4)),) * 3
stage(SHOTS, LOOKS, body, dict(one=(XC + .25, .93, 1.5), tag=(XE, -1, 2.6)))
