"""夕焼けの海に立つ撮影機。写真が風に舞い、大きなスマホへ入っていく"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from umi import *
SH = shore()

# 写真の絵柄（ふたりの影絵）
def photo(i):
    r = random.Random(i); bgs = [("#F9C6CF", "#FBE3C4"), ("#BFD9EE", "#F3D3E2"), ("#FFD9A8", "#F7A8A0"), ("#CDBDE6", "#F9D3DA"), ("#BDE3D6", "#FBEBC2"), ("#F6B7A9", "#CDB6DC")]
    a, b = bgs[i % 6]; X, Y = 300, 400; im = Image.new("RGB", (X, Y), "#FFFDF8"); g = Image.new("L", (1, 256)); [g.putpixel((0, k), k) for k in range(256)]
    sky = Image.composite(Image.new("RGB", (268, 318), b), Image.new("RGB", (268, 318), a), g.resize((268, 318))); d = ImageDraw.Draw(sky); k = "#4A3558"
    for q, h in ((-1, 0), (1, -14)):
        x = 134 + q * 48; y = 158 + h; d.rounded_rectangle((x - 52, y + 46, x + 52, 400), 40, fill="#FFF8EE" if (i + q) % 4 else "#F2E2EA"); d.rectangle((x - 12, y + 24, x + 12, y + 58), fill="#EBBE9F")
        d.ellipse((x - 40, y - 46, x + 40, y + 42), fill="#F3CBAE"); d.pieslice((x - 46, y - 56, x + 46, y + 34), 180, 360, fill=k if q < 0 else "#6A4634")
        if q < 0: d.rounded_rectangle((x - 47, y - 14, x - 30, y + 62), 9, fill=k); d.rounded_rectangle((x + 30, y - 14, x + 47, y + 62), 9, fill=k)
        for e in (-14, 14): d.arc((x + e - 8, y + 2, x + e + 8, y + 16), 190, 350, fill="#3A2A38", width=4)
        d.arc((x - 10, y + 12, x + 10, y + 28), 20, 160, fill="#C4596A", width=4); hx = x + q * 62; d.line((hx, y + 120, hx, y + 40), fill="#F3CBAE", width=20)
        for e in (-9, 9): d.line((hx, y + 44, hx + e, y + 8), fill="#F3CBAE", width=9)
    for _ in range(9):
        x, y, s = r.randrange(10, 258), r.randrange(8, 90), r.randrange(4, 10); d.line((x - s, y, x + s, y), fill="white", width=3); d.line((x, y - s, x, y + s), fill="white", width=3)
    im.paste(sky, (16, 16)); ImageDraw.Draw(im).text((X / 2, 366), ["放課後", "ずっと友達", "また明日", "夏のおわり", "青い春", "三年二組"][i % 6], font=mincho("", 38), fill="#8A5A6E", anchor="mm"); return im
PIC = [picmat(photo(i), f"ph{i}", .24) for i in range(6)]
def photo_card(i, w=.6, parent=None):
    g = empty(parent=parent); card(w, w * 4 / 3, PIC[i % 6], g, (0, -.006, 0)); box((w, .008, w * 4 / 3), (0, 0, 0), mat("FFFDF8", .5), g, 0); return g

# 撮影機
def booth(parent):
    g = empty((0, 0, 0), parent); W1, PK, DKW = rough("F4EDE6", "E6DAD4", 1.5, .08, .45, .2), rough("D9596B", "C4495E", 1.5, .06, .4, .3), mat("5A3A33", .7)
    box((2.7, 2.0, .22), (0, 0, .28), DKW, g, .04)
    for x in (-1.15, 1.15):
        for y in (-.8, .8): cyl(.1, 1.2, (x, y, -.3), rough("4A3028", "2C1E1A", 3, .4), g, .01, v=16)
    box((.14, 1.8, 2.6), (-1.18, 0, 1.68), W1, g, .05); box((.14, 1.8, 2.6), (1.18, 0, 1.68), W1, g, .05); box((2.4, .12, 2.6), (0, .85, 1.68), W1, g, .02)
    box((2.62, 1.95, .5), (0, 0, 3.15), PK, g, .09); box((2.72, 2.05, .07), (0, 0, 2.88), mat("F6E7C4", .4), g, .02); box((.92, .1, 2.5), (.72, -.82, 1.66), PK, g, .04)
    card(2.0, .4, picmat(sign("思い出写真機", 2.0, .4, "#FFF6DC"), "sg", 1.1, True), g, (0, -.99, 3.16))
    card(.62, .83, PIC[0], g, (.72, -.876, 1.95)); card(.62, .2, picmat(sign("一回の思い出", .62, .2, "#FFF6DC"), "sg2", 1, True), g, (.72, -.876, 1.36))
    IN = glow("FFE9CF", .9); box((1.35, .05, 2.3), (-.42, .77, 1.6), IN, g, 0); box((1.36, 1.5, .05), (-.42, 0, 2.84), IN, g, 0)
    for k in range(6): cyl(.075, 1.75, (-1.0 + k * .075 + (k % 2) * .02, -.8 + (k % 2) * .05, 1.95), rough("E9929C", "D77E8C", 2, .1, .8), g, 0, v=14)
    cyl(.02, 1.5, (-.42, -.8, 2.8), mat("C9A45A", .3, metal=1), g, 0, (0, math.pi / 2, 0), 10); box((.5, .4, .5), (-.35, .2, .65), PK, g, .05)
    return g, IN, lamp((-.4, -.3, 1.8), 40, (1, .85, .68), .4, g)

# 場面1：撮影機
G0 = empty(); BO, IN0, L0 = booth(G0); BO.location = (0, 9.5, 0); BO.rotation_euler = (0, 0, -.16)
FLY0 = [photo_card(i, .5, G0) for i in range(16)]
# 場面2〜3：スマホと扉
G1 = empty(); PH = empty((0, 15, 0), G1); box((3.3, .28, 6.4), (0, 0, 2.95), mat("23222C", .25, metal=.6), PH, .13)
def ui():
    im = Image.new("RGB", (620, 1220)); d = ImageDraw.Draw(im)
    for y in range(1220): d.line((0, y, 620, y), fill=tuple(int(a + (b - a) * y / 1220) for a, b in zip((255, 236, 222), (244, 196, 200))))
    d.text((310, 92), "思い出", font=mincho("", 80), fill="#9A5268", anchor="mm")
    for r in range(4):
        for c in range(3): x, y = 42 + c * 184, 170 + r * 252; d.rounded_rectangle((x, y, x + 168, y + 226), 14, outline="#E3A3AC", width=4)
    return im
SCR = picmat(ui(), "ui", .5); card(3.05, 6.1, SCR, PH, (0, -.146, 2.95))
def slot(k): c, r = k % 3, k // 3; return Vector(((42 + c * 184 + 84) / 620 * 3.05 - 1.525, 15 - .19, 2.95 + 3.05 - (170 + r * 252 + 113) / 1220 * 6.1))
FRM = mat("F3EEE8", .35, coat=.3); GA = empty((0, 10.4, 0), G1)
for x in (-1.42, 1.42): box((.2, .24, 3.5), (x, 0, 1.45), FRM, GA, .03)
box((3.04, .26, .22), (0, 0, 3.2), FRM, GA, .03); box((3.4, 1.0, .16), (0, 0, .06), rough("6A4A3E", "4E352D", 2, .3), GA, .03)
card(1.7, .3, picmat(sign("会員の扉", 1.7, .3, "#A8495E"), "mem", .3, True), GA, (0, -.14, 3.2))
gm = bpy.data.materials.new("glass"); gm.use_nodes = True; q_ = N(gm.node_tree); gm.node_tree.nodes.clear(); a_ = q_.new("ShaderNodeBsdfTransparent"); b_ = q_.new("ShaderNodeEmission"); b_.inputs[0].default_value = srgb("FFF1EA"); b_.inputs[1].default_value = .9
c_ = q_.new("ShaderNodeMixShader"); c_.inputs[0].default_value = .33; o_ = q_.new("ShaderNodeOutputMaterial"); gm.node_tree.links.new(a_.outputs[0], c_.inputs[1]); gm.node_tree.links.new(b_.outputs[0], c_.inputs[2]); gm.node_tree.links.new(c_.outputs[0], o_.inputs[0])
DOOR = []
for q in (-1, 1):
    h = empty((q * 1.31, 0, 0), GA); DOOR.append(h); card(1.3, 2.9, gm, h, (-q * .65, 0, 1.6)); box((.05, .07, 2.95), (-q * 1.28, 0, 1.6), FRM, h, .01); ball(.055, (-q * 1.16, -.07, 1.55), COIN, h)
CO = coin(.62, G1); card(.98, .5, picmat(sign("月550円", .98, .5, "#4A2A08", res=500), "yen", .5, True), CO, (0, -.085, 0))
FLOCK = [photo_card(i, .55, G1) for i in range(12)]
# 場面4：海いっぱいの灯り
G2 = empty(); r_ = random.Random(5)
SC2 = [glow(c, 1.1) for c in ("FFE2B8", "FFC9A6", "FFD2D8", "FFF0D8")]
for m in range(4):
    vs, fs = [], []
    for i in range(800):
        y = 8 + 190 * r_.random() ** 1.7; x = r_.uniform(-1, 1) * (3 + y * .45); a = r_.uniform(-.5, .5); w, h = .1, .36; c, s = math.cos(a), math.sin(a); k = len(vs); z = r_.uniform(.0, .06)
        for u, v in ((-w, 0), (w, 0), (w, h), (-w, h)): vs.append((x + u * c, y + u * s + v * .18, z + v))
        fs.append((k, k+1, k+2, k+3))
    me = bpy.data.meshes.new("ph"); me.from_pydata(vs, [], fs); o = bpy.data.objects.new("ph", me); sc.collection.objects.link(o); me.materials.append(SC2[m]); o.parent = G2
# 場面5：12か月ならぶスマホ
G3 = empty(); MON = []
for i, s in enumerate("四月 五月 六月 七月 八月 九月 十月 十一月 十二月 一月 二月 三月".split()):
    im = Image.new("RGBA", (300, 600), "#FBDDCB"); im.alpha_composite(sign(s, 300 / 220, 600 / 220, "#8E4A5C", vertical=True, pad=.62).resize((300, 600)))
    m = picmat(im, f"mon{i}", .02); g = empty((1.05 - i * .6, 7.6 + i * 1.55, .0), G3); g.rotation_euler.z = -.12
    box((1.06, .12, 2.06), (0, 0, .98), mat("23222C", .25, metal=.6), g, .05); card(.96, 1.92, m, g, (0, -.064, .98)); MON.append((g, m))
# 場面6：ふたり
G4 = empty(); friend(-.36, 5.6, 1.5, parent=G4, lean=.04); friend(.36, 5.6, 1.5, "3A2A22", False, False, G4, -.05); box((9, 1.2, 1.3), (0, 5.5, .8), WALLM, G4, .05)
B4, IN4, L4 = booth(G4); B4.location = (0, 17, 0); B4.rotation_euler.z = -.1
FLY4 = [photo_card(i, .5, G4) for i in range(14)]
FL0, FL4 = S[0] + 2.05, END - .95
ONE = S[2] + D[2] * .66; OPEN = S[3] + D[3] * .42
json.dump(dict(fl0=FL0, fl4=FL4, one=ONE, open=OPEN, cuts=[S[i] - .12 for i in range(1, 7)], mon=S[5] + .25), open(f"{W}/events.json", "w")); json.dump({}, open(f"{W}/anchors.json", "w"))
SHT = Shots([(0, ("sh", "0"), ((.1, 9.5, 3.0), (.6, 0, 1.7)), ((-.1, 9.5, 2.7), (-.2, 1.3, 1.8)), 30),
    (S[1] - .12, ("sh", "1"), ((0, 15, 3.4), (1.5, -1.6, 2.3)), ((0, 15, 3.3), (.3, .2, 2.0)), 32),
    (S[3] - .12, ("sh", "1"), ((0, 14, 3.1), (-1.3, 1.6, 2.0)), ((0, 15, 3.3), (0, 3.4, 2.2)), 32),
    (S[4] - .12, ("sh", "2"), ((0, 60, 3), (0, -2, 3.2)), ((0, 60, 1), (0, -4, 8.5)), 30),
    (S[5] - .12, ("sh", "3"), ((.2, 16, 2.6), (-1.3, 0, 1.5)), ((.1, 18, 2.9), (-.6, .9, 1.9)), 32),
    (S[6] - .12, ("sh", "4"), ((0, 17, 3.7), (0, -.6, 2.55)), ((0, 17, 3.9), (0, .9, 2.6)), 30)],
    {"sh": SH, "0": G0, "1": G1, "2": G2, "3": G3, "4": G4})
def flutter(fl, t, org, spread, up, away):
    for i, g in enumerate(fl):
        r = random.Random(i + 40); u = t - i * .045
        if u <= 0: g.location = HIDE; continue
        e = 1 - math.exp(-1.7 * u); a = r.uniform(-1, 1); g.scale = (min(1, u * 5),) * 3
        g.location = (org[0] + a * spread * e + .25 * math.sin(t * 1.6 + i), org[1] + away * e * r.uniform(.4, 1), org[2] + (r.uniform(-.25, 1) * up) * e + .18 * math.sin(t * 2.1 + i * 2) + .12 * u)
        g.rotation_euler = (.35 * math.sin(t * 2 + i), .45 * math.sin(t * 1.5 + i * 1.7), .8 * math.sin(t * 1.3 + i * 2.3))
def update(t):
    i, u, dt = SHT.set(t); tick(t, [.0, .06, .16, 1.0, .5, .0][i])
    fl = lambda a: math.exp(-max(0, t - a) * 5) if t >= a else 0
    if i == 0:
        f = fl(FL0) + fl(.12) * .8; setglow(IN0, .9 + 5 * f); L0.data.energy = 60 + 1800 * f; flutter(FLY0, t - FL0, (-.4, 8.4, 1.9), 2.3, 2.7, -3.2)
    if i in (1, 2):
        op = .5 * hop(t, ONE - .35, 1.0, 1) + ease(t, OPEN, .6) * 1.0
        for q, d in zip((-1, 1), DOOR): d.rotation_euler.z = -q * op * 1.75
        for k, g in enumerate(FLOCK):
            r = random.Random(k + 3); hold = Vector(((1 if k % 2 else -1) * (1.75 + .42 * (k // 2 % 2) + r.uniform(-.06, .1)), 9.3 + r.uniform(-.5, .5), .75 + (k // 2) * .62 + r.uniform(-.08, .08)))
            hold += Vector((.1 * math.sin(t * 1.3 + k), 0, .1 * math.sin(t * 1.7 + k * 2))); st_ = Vector((-3.5 + r.uniform(-1, .5), 4, 2 + r.uniform(0, 2))); arr = ease(t, S[1] - .3 + k * .08, 1.9)
            go_ = ONE - .2 if k == 0 else OPEN + .15 + k * .065; e = ease(t, go_, 1.25 if k == 0 else .95); mid = Vector((0, 10.4, 1.7)); p = st_.lerp(hold, arr)
            if e > 0: p = hold * (1 - e) ** 2 + mid * 2 * e * (1 - e) + slot(k) * e * e
            g.location = p; w = 1 - e; g.rotation_euler = (.2 * w * math.sin(t * 2 + k), .2 * w * math.sin(t * 1.4 + k), w * .5 * math.sin(t * 1.2 + k)); s_ = 1 + .48 * e; g.scale = (s_, 1, s_)
        setpic(SCR, .12 + .1 * ease(t, ONE + .9, .3) + .16 * ease(t, OPEN + 1.2, .8))
        e = ease(t, S[3] + .1, .8); c = ease(t, OPEN - .35, .35); CO.location = Vector((.3, 6.4, 5.6)).lerp(Vector((0, 8.0, 2.35)), e).lerp(Vector((0, 10.2, 3.2)), c) if t > S[3] - .12 else HIDE
        CO.rotation_euler.z = (1 - e) * 5 + .12 * math.sin(t * 3); CO.scale = (1 - .75 * c,) * 3
        if t > OPEN + .02: CO.location = HIDE
    if i == 3: G2.location.z = .02 * math.sin(t * 1.5)
    if i == 4:
        for k, (g, m) in enumerate(MON): on = ease(t, S[5] + .25 + k * .2, .18); setpic(m, .0 + .75 * on); g.location.z = .04 * math.sin(t * 1.4 + k) + hop(t, S[5] + .25 + k * .2, .35, .14)
    if i == 5: f = fl(FL4) + .8 * fl(S[6] + .9); setglow(IN4, .9 + 6 * f); L4.data.energy = 60 + 2500 * f; flutter(FLY4, t - S[6] - .9, (-.4, 15.5, 2.2), 4.2, 5.0, -4)
go(update)
