"""折る刃のカッター。ポキッと折れる刃→昔の印刷会社→切れない刃の山→ガラスと板チョコ→新しい刃→世界へ→また折れる"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from film import *
BODY, BODY2, BLADE, OLD, EDGE = mat("19B5A5", .3, coat=.7), mat("0E7F78", .4, coat=.4), mat("D3DAE6", .2, .6), mat("9A938C", .6, .3), mat("F7FBFF", .15, .4)
CHOCO, CHOCO2, GLASS, WOOD, WOOD2, PAPER = mat("6B3B22", .35, coat=.6), mat("7F492B", .35, coat=.6), mat("9FE3F5", .1, .1, emit=.35, coat=1), mat("9A6B45", .7), mat("6E4A33", .8), mat("FFFDF4", .7)
SEG, SK = .52, .24                                             # 刃1こまの長さと、折れ目のななめ
def segment(p, z, m=BLADE, tip=False):
    """刃1こま。下の辺と上の辺がななめの平行四辺形"""
    o = empty((0, 0, z), p); a, b = -.36, .36
    prism([(a, 0), (b, SK), (b, SEG + SK), (a, SEG)], .07, (0, 0, 0), m, o, .012); prism([(a - .015, .02), (a + .09, .02 + .04), (a + .09, SEG + .03), (a - .015, SEG - .02)], .078, (0, 0, 0), EDGE if m is BLADE else m, o, .005)
    line([(a, -.04, .01), (b, -.04, SK + .01)], .012, mat("6D7890", .5), o); return o
def cutter(parent, k=1, n=5, simple=False):
    """主役：立っているカッター。blade を上下に動かすと刃が出入りする"""
    r = empty((0, 0, 0), parent); r.scale = (k,) * 3
    box((1.35, .55, 3.0), (0, 0, 1.5), BODY, r, .22); box((.8, .1, 1.0), (0, -.27, 2.35), BODY2, r, .04); f = Face(r, 0, -.3, 1.35, 1.35)
    if not simple: [box((1.0, .08, .06), (0, -.27, .3 + i * .16), BODY2, r, .02) for i in range(3)]
    b = empty((0, 0, 2.95), r); sg = [segment(b, i * SEG, BLADE) for i in range(n)]; sl = box((.42, .22, .3), (0, -.36, 2.2), mat("FFC83D", .35, coat=.6), r, .07)
    return r, f, b, sg, sl
def choco(parent, nx=3, nz=4, c=.62):
    r = empty((0, 0, 0), parent); g = []
    for j in range(nz):
        e = empty((0, 0, (j - (nz - 1) / 2) * c), r); g.append(e)
        for i in range(nx): x = (i - (nx - 1) / 2) * c; box((c, .2, c), (x, 0, 0), CHOCO, e, .03); box((c * .72, .14, c * .72), (x, -.12, 0), CHOCO2, e, .06)
    return r, g

# 0 主役の舞台
s0 = stage(0)
box((60, 60, .3), (0, 10, -.15), mat("FFC46B", .8), s0, 0)
box((3.6, 2.6, .34), (0, .2, .17), mat("FFF3DC", .5, coat=.3), s0, .12)
HERO, HF, HB, HS, HSL = cutter(s0, .92); HERO.location = (0, 0, .34)
SP0 = Flakes(s0, 26, (-3, -3, 0), (3, 4, 6.5), mat("FFFBE0", .5, emit=2), .035, (.12, 0, .3)); CH0, CG0 = choco(s0, 3, 1, .42)

# 1 昔の印刷会社
s1 = stage(1)
box((16, .3, 10), (0, 3.4, 4), mat("C9A57E", .8), s1, 0); box((16, 14, .3), (0, 0, -.15), WOOD2, s1, 0)
for i in range(-7, 8): box((.05, .05, 1.9), (i * 1.0, 3.22, .95), mat("8C6A4D", .8), s1, 0)
box((16, .1, .14), (0, 3.2, 1.95), WOOD2, s1, .02)
box((2.3, .1, 2.4), (-1.9, 3.22, 4.3), mat("FFD79A", .5, emit=.9), s1, .02)
for x, z, w, h in ((-1.9, 5.55, 2.6, .14), (-1.9, 3.05, 2.6, .14), (-3.1, 4.3, .14, 2.5), (-.7, 4.3, .14, 2.5), (-1.9, 4.3, .08, 2.4), (-1.9, 4.3, 2.3, .08)): box((w, .16, h), (x, 3.14, z), WOOD, s1, .02)
PR = empty((2.3, 1.9, 0), s1); IR = mat("46526B", .4, .5); box((2.2, 1.5, 1.6), (0, 0, .8), IR, PR, .1); ROL = []        # 印刷機
for x, z, r in ((-.5, 2.0, .42), (.5, 2.0, .42)):
    e = empty((x, 0, z), PR); ROL.append(e); cyl(r, 1.5, (0, 0, 0), mat("8C97AC", .3, .7), e, rot=(math.pi / 2, 0, 0)); box((.1, 1.54, .5), (0, 0, 0), IR, e, .02)
for y in (-.8, .8): box((2.1, .12, 1.4), (0, y, 1.9), IR, PR, .1)
SHEET = [box((.8, .9, .02), (0, 0, 0), PAPER, s1, 0) for _ in range(5)]
box((5.4, 1.9, .2), (0, -.75, 1.05), WOOD, s1, .06); [box((.22, 1.5, 1), (x, -.7, .5), WOOD2, s1) for x in (-2.4, 2.4)]
for x, n, y in ((-1.95, 13, -.6), (1.95, 9, -.7)): [box((1.0, .95, .055), (x + .04 * math.sin(i * 7), y + .03 * math.sin(i * 5), 1.18 + i * .058), PAPER, s1, .008) for i in range(n)]
BOY = Person(s1, "F4EFE4", "2E2420", 1.25); box((.6, .3, .7), (0, -.3, .6), mat("3E5C8A", .6), BOY.bod, .1); box((.86, .5, .14), (0, -.3, 1.86), mat("3E5C8A", .6), BOY.bod, .06); ball(.5, (0, .06, 1.68), mat("3E5C8A", .6), BOY.bod, (1.02, 1.0, .75), 28)
WPAP = box((1.7, 1.1, .03), (0, -.95, 1.17), PAPER, s1, 0); CUTL = [box((.01, .12, .012), (-.8 + i * .16, -.95, 1.19), OLD, s1, 0) for i in range(11)]
RAZ = empty((0, 0, 0), s1); box((.46, .05, .26), (0, 0, .13), OLD, RAZ, .02)

# 2 捨てられていく刃
s2 = stage(2)
box((60, 60, .3), (0, 10, -.15), mat("5C5F86", .9), s2, 0); BLD = []; rr = random.Random(12)
for q in (-1, 1): box((.18, 2.6, 1.3), (q * 1.9, 0, .7), WOOD, s2, .04); 
box((3.9, .18, 1.3), (0, -1.25, .7), WOOD, s2, .04); box((3.9, .18, 1.3), (0, 1.25, .7), WOOD, s2, .04); text("すてる", .62, (0, -1.36, .72), WHITE, s2)
for i in range(34):
    e = empty((0, 0, 0), s2); box((1.05, .07, .62), (0, 0, 0), OLD, e, .04); box((1.0, .075, .05), (0, 0, -.29), mat("6F6962", .8), e, .01); f = Face(e, 0, -.06, .05, .85, cheeks=False) if i > 17 else None
    BLD.append((e, f, rr.uniform(-1.2, 1.2), rr.uniform(-.75, .75), .5 + i * .055, rr.uniform(-.6, .6), rr.uniform(-1, 1)))

# 3 ひらめき：ガラス × 板チョコ
s3 = stage(3)
box((60, .3, 60), (0, 6, 5), mat("38306E", .9), s3, 0); box((60, 40, .3), (0, 0, -.15), mat("2C2659", .9), s3, 0)
GL = empty((0, 0, 0), s3); GP = [empty((0, 0, 0), GL) for _ in range(2)]
prism([(-.75, -.9), (.15, -1.0), (.42, .1), (-.35, .35), (-.9, .1)], .14, (0, 0, 0), GLASS, GP[0], .02); prism([(-.35, .35), (.42, .1), (.75, .7), (.1, 1.25), (-.55, .95)], .14, (0, 0, 0), GLASS, GP[1], .02)
for g, z in ((GP[0], -.4), (GP[1], .65)): line([(-.3, -.1, z - .12), (.05, -.1, z + .16)], .03, WHITE, g)
CH, CG = choco(s3, 3, 4, .55); PLUS = empty((0, -.3, 3.1), s3); [box((a, .16, b), (0, 0, 0), mat("FFE27A", .4, emit=1.4), PLUS, .05) for a, b in ((.75, .2), (.2, .75))]
NEW = empty((0, 0, 0), s3); NS = [segment(NEW, i * SEG - 1.3) for i in range(5)]
THK = Person(s3, 'F4EFE4', '2E2420', 1.05); box((.6, .3, .7), (0, -.3, .6), mat('3E5C8A', .6), THK.bod, .1); box((.86, .5, .14), (0, -.3, 1.86), mat('3E5C8A', .6), THK.bod, .06); ball(.5, (0, .06, 1.68), mat('3E5C8A', .6), THK.bod, (1.02, 1.0, .75), 28)
BUR = [ball(.1, HIDE, mat(("FFE27A", "FFFFFF", "7FE8D8")[i % 3], .4, emit=3), s3, seg=10) for i in range(24)]

# 4 店の棚（はじめは人気がない）
s4 = stage(4)
box((60, .3, 20), (0, 3, 6), mat("F2D6B3", .8), s4, 0); box((60, 40, .3), (0, 0, -.15), mat("B98A63", .8), s4, 0)
box((5.0, 1.6, .22), (0, 1.4, 1.5), WOOD, s4, .05); box((5.0, 1.5, 1.4), (0, 1.5, .7), WOOD2, s4, .05); box((5.0, .3, .22), (0, 2.6, 4.9), WOOD, s4, .05)
SHC, SHF, SHB, SHS, _ = cutter(s4, .55, 3); box((1.2, .08, .5), (0, .55, 1.32), PAPER, s4, .03); text("新発売", .3, (0, .5, 1.32), mat("E5383B", .5), s4)
for x, c in ((-1.8, "E88F6A"), (-1.25, "7FA7E0"), (1.3, "F0C24B"), (1.85, "A58BD8")): box((.4, .4, .9), (x, 1.4, 2.06), mat(c, .5), s4, .06)
PAS = [Person(s4, c, h, 1.0, long=l) for c, h, l in (("4C8BF5", "3B2C26", False), ("FF7D8E", "6B4530", True), ("46B58A", "2E2624", False))]

# 5 作り続ける → 世界へ
s5 = stage(5)
box((60, 60, .3), (0, 10, -.15), mat("D9C6A8", .85), s5, 0); box((60, .3, 20), (0, 4.6, 6), mat("BFD6D2", .85), s5, 0)
box((30, 1.5, .3), (0, 0, 1.0), mat("55617C", .6), s5, .1); [cyl(.2, 1.4, (-7 + i, 0, .78), mat("AEB9CC", .3, .6), s5, rot=(math.pi / 2, 0, 0)) for i in range(15)]
LINE_ = [cutter(s5, .5, 3, True) for _ in range(7)]; MKR = [Person(s5, "F4EFE4", "2E2420", 1.1), Person(s5, "F2A93B", "4A3024", 1.05)]
s6 = stage(6)
GLB = empty((0, 0, 3.0), s6); ball(1.75, (0, 0, 0), mat("3E8FE0", .4, coat=.5), GLB, seg=64)
LANDS = {"a": [(-10,35),(0,37),(10,37),(32,31),(43,12),(51,12),(40,-5),(35,-22),(20,-35),(12,-17),(9,4),(-8,5),(-17,15)], "e": [(-9,37),(-9,44),(0,47),(-3,49),(8,54),(10,58),(5,60),(15,69),(30,70),(60,69),(100,76),(140,72),(178,67),(160,60),(155,52),(140,54),(135,43),(127,38),(121,31),(108,20),(103,8),(98,16),(88,22),(78,8),(72,21),(57,25),(48,30),(35,36),(27,38),(20,40),(12,44),(3,42)], "n": [(-168,66),(-130,70),(-95,72),(-80,63),(-56,52),(-70,43),(-81,31),(-81,25),(-97,27),(-95,17),(-83,9),(-105,21),(-117,33),(-124,42),(-130,55),(-150,60)],
    "s": [(-78,8),(-60,9),(-50,0),(-35,-7),(-40,-22),(-57,-37),(-66,-54),(-74,-48),(-71,-20),(-81,-5)], "o": [(114,-22),(130,-12),(142,-11),(153,-27),(147,-38),(130,-32),(116,-34)], "j": [(130,31),(135,34),(140,35),(142,40),(145,44),(141,45),(139,38),(132,35)], "g": [(-52,60),(-22,70),(-20,81),(-60,81),(-70,76)]}
def sph(lo, la, r): a, b = math.radians(lo), math.radians(la); return (r * math.cos(b) * math.sin(a), -r * math.cos(b) * math.cos(a), r * math.sin(b))
def inp(x, y, g):
    c = False
    for (a, b), (d, e) in zip(g, g[1:] + g[:1]):
        if (b > y) != (e > y) and x < (d - a) * (y - b) / (e - b) + a: c = not c
    return c
GRN = mat("8BD07A", .6)                                            # 陸地は小さな丸の集まりで描く
for la in range(-54, 82, 5):
    st = max(5, 5 / max(.15, math.cos(math.radians(la))))
    for q in range(int(360 / st)):
        lo = -180 + q * st
        if any(inp(lo, la, g) for g in LANDS.values()): ball(.095, sph(lo, la, 1.74), GRN, GLB, seg=8)
for lo, la in ((131,32.5),(133.5,34.3),(136.3,35.3),(139.3,36.2),(140.8,39.3),(142.8,43.2)): ball(.085, sph(lo, la, 1.79), mat('FFD84A', .4, emit=.9), GLB, seg=10)      # 日本
for lo, la in ((101,0),(104,-4),(110,-7),(112,0),(116,2),(121,-2),(121,16),(123,11),(125,7),(138,-4),(143,-6),(172,-42),(175,-38),(-2,53),(47,-19)): ball(.085, sph(lo, la, 1.74), GRN, GLB, seg=8)
ORB = [cutter(s6, .3, 3, True) for _ in range(8)]
STR = [ball(rr.uniform(.03, .07), (rr.uniform(-9, 9), 14, rr.uniform(-6, 14)), mat("FFFFFF", .4, emit=3), s6, seg=8) for _ in range(60)]

a2, d2, a3, d3, a4, d4, a5, d5, a6, d6 = S[2], D[2], S[3], D[3], S[4], D[4], S[5], D[5], S[6], D[6]
SNAP, MERGE, SHOP, WORLD, BACK = .72, a4 - .1, a4 + d4 * .46, a5 + d5 * .42, a6 + d6 * .46; SNAP2 = a6 + d6 * .72; CRK1, CRK2 = a3 + d3 * .56, a3 + d3 * .9
WARM0 = Mood(("FFE9B8", "FFD28A", "FFB765"), "FFEBD0", .7, ((-4, -8, 8), (0, 0, 2), 850, "FFF0D8", 4), ((6, -7, 4), (0, 0, 2), 330, "E8E0FF", 5), ((1, 8, 7), (0, 0, 2), 500, "FFB05A", 5))
WORKM = Mood(("C9A57E", "C9A57E", "C9A57E"), "FFE2C4", .5, ((-4, -7, 7), (0, 0, 1.5), 620, "FFDDB0", 3), ((6, -7, 4), (0, 0, 2), 240, "D8D8FF", 5), ((-1.6, 2.2, 4.4), (0, -.6, 1.3), 160, "FFC87A", 1.5))
SADM = Mood(("7A7CA8", "5C5F8C", "3E4170"), "B9C2F0", .45, ((-3, -6, 9), (0, 0, 1), 700, "D8E0FF", 3), ((6, -7, 4), (0, 0, 2), 220, "A8B0FF", 5), ((0, 8, 7), (0, 0, 2), 400, "8FA8FF", 5))
IDEA = Mood(("38306E", "38306E", "38306E"), "B8B0F5", .45, ((-4, -8, 8), (0, 0, 2.8), 800, "FFEBCB", 4), ((6, -8, 4), (0, 0, 2.8), 420, "A8C8FF", 5), ((0, 3, 8), (0, 0, 3), 300, "FFD0F0", 4))
SPACE = Mood(("2B3F8C", "1C2A68", "0E1640"), "B0C0FF", .5, ((-5, -8, 9), (0, 0, 3), 1100, "FFEBC8", 4), ((7, -7, 3), (0, 0, 3), 350, "9AB0FF", 5), ((2, 7, 8), (0, 0, 3), 800, "FFA86A", 5))
H0 = ((0, 0, 2.75), (0, -8.7, 3.4)); H1 = ((0, 0, 2.75), (.5, -9.5, 3.7))
SHOTS = [(0, 0, *H0, *H1, WARM0), (S[1] - .15, 1, (0, 0, 2.5), (.5, -10.6, 4.4), (0, 0, 2.2), (0, -8.6, 3.5), WORKM), (a2 - .15, 2, (0, 0, 1.9), (0, -9.6, 4.4), (0, 0, 1.7), (0, -8.2, 3.5), SADM),
    (a3 - .15, 3, (0, 0, 2.6), (0, -11.0, 3.2), (0, 0, 2.6), (0, -9.8, 3.0), IDEA), (SHOP, 4, (0, 0, 2.1), (.8, -10.4, 3.4), (0, 0, 2.1), (0, -8.8, 2.9), WORKM), (a5 - .15, 5, (0, .4, 1.8), (-1.6, -9.6, 4.0), (0, .4, 1.7), (.8, -9.0, 3.4), DAWN),
    (WORLD, 6, (0, 0, 3.0), (0, -9.2, 3.8), (0, 0, 3.0), (0, -11.0, 3.4), SPACE), (a6 - .15, 3, (0, 0, 2.6), (0, -9.8, 3.0), (0, 0, 2.6), (0, -10.8, 3.2), IDEA), (BACK, 0, (0, 0, 3.1), (-.5, -8.2, 3.3), *H0, WARM0)]
json.dump(dict(cuts=[s[0] for s in SHOTS[1:]], snap=SNAP, snap2=SNAP2, merge=MERGE, shop=SHOP, world=WORLD, back=BACK, crk1=CRK1, crk2=CRK2, fall=[a2 - .1 + i * .11 for i in range(34)], join=a6 + d6 * .26), open(f"{W}/events.json", "w"))

def hero_blade(t, snap, first):
    """先のこまが折れて飛び、次のこまがせり出す"""
    k = t - snap; ext = .62 + .0 * k
    HB.location.z = 1.35 + SEG * ease(t, snap + .55, .4); HSL.location.z = 2.0 + .4 * ease(t, snap + .55, .4)
    tip = HS[-1]; b = cl((k + .22) / .22) if k < 0 else 1
    if k < 0: tip.location = (0, 0, 4 * SEG); tip.rotation_euler = (0, .16 * b * (k > -.22), 0); tip.scale = (1,) * 3
    else: tip.location = (.0 + 1.75 * min(k, 1.6), -.9 * min(k, 1.6), 4 * SEG + 3.0 * k - 5.2 * k * k); tip.rotation_euler = (0, .16 + 7 * k, 2 * k); tip.scale = ((1,) if k < 1.15 else (.001,)) * 3
def update(t):
    n = shoot(t, SHOTS); u = t if t < BACK - 1 else t - END
    # 主役：最後は「折れる前」に戻って終わるので、つなぎ目が自然
    hero_blade(t, SNAP2 if n == 8 else SNAP, n == 0); s = SNAP2 if n == 8 else SNAP
    if n == 8 and t > END - .45: q = ease(t, END - .45, .4); HSL.location.z = 2.0 + .4 * (1 - q)
    HERO.location.z = .34 + hop(t, s + .95, .45, .4) + .03 * math.sin(u * 4) ** 2; HERO.rotation_euler = (0, .035 * math.sin(u * 2.5) - .07 * math.sin(math.pi * cl((t - s) / .3)), 0); HF.set(u + 10.6); SP0.set(t, n in (0, 8))
    CH0.location = HIDE
    if n == 0 and t > 1.9:                                          # 折れた刃のあとに、板チョコがちらっと見える
        q = back(t, 1.9, .4); CH0.location = (1.25, -1.3, .75 + .08 * math.sin(t * 4)); CH0.scale = (max(.01, q),) * 3; CH0.rotation_euler = (-.3, .2, .25)
    # 印刷会社
    BOY.pose(t, (0, .55), .1 * math.sin(t * 1.5), 0, True, dz=-.03); BOY.bod.rotation_euler = (.14, .05 * math.sin(t * 2), 0); x = -.7 + 1.4 * (.5 - .5 * math.cos(t * 3.2)); BOY.hands[1].location = (.25 + x * .5, -.98, .62); BOY.hands[0].location = (-.52, -.95, .6)
    RAZ.location = (.35 + x * .62, -.98, 1.2); RAZ.rotation_euler = (.2, 0, 1.2)
    for e in ROL: e.rotation_euler = (0, t * 3, 0)
    for i, o in enumerate(SHEET): q = (t * .5 + i / 5) % 1; o.location = (2.3 - 1.1 * q, 1.2 - .9 * q, 2.55 + .35 * math.sin(q * 3) - 1.0 * q * q); o.rotation_euler = (0, .5 * math.sin(q * 6), 0); o.scale = (1 if q < .93 else (1 - q) / .07,) * 3
    # 捨てられる刃
    for i, (e, f, x, y, z, r, w) in enumerate(BLD):
        q = cl((t - (a2 - .1 + i * .11)) / .45); e.location = (x, y, z + 5.5 * (1 - q * q) + .12 * math.sin(math.pi * cl((t - (a2 + .35 + i * .11)) / .25))) if q > 0 else HIDE; e.rotation_euler = (-.35 * q + (1 - q) * 4 * w, r + (1 - q) * 3 * w, .5 * w)
        if f: f.set(t, True, i)
    # ひらめき
    again = n == 7; j = a6 + d6 * .26
    gi, ci = (ease(t, a6 - .45, .4), ease(t, a6 - .35, .4)) if again else (back(t, a3 + d3 * .1, .5), back(t, a3 + d3 * .68, .5))
    m = ease(t, j - .1, .35) if again else ease(t, MERGE - .1, .4); vis = m < .98 and n in (3, 7)
    GL.location = (-3.2 + 2.0 * gi + 1.2 * m, -.2, 3.2 + .06 * math.sin(t * 3)) if vis and gi > 0 else HIDE; CH.location = (3.2 - 2.05 * ci - 1.15 * m, -.1, 3.1 + .06 * math.sin(t * 3 + 1)) if vis and ci > 0 else HIDE
    GL.scale = (.85 * (1 - .6 * m),) * 3; CH.scale = (.85 * (1 - .6 * m),) * 3; GL.rotation_euler = (0, .1 * math.sin(t * 2) + 3 * m, 0); CH.rotation_euler = (0, .08 * math.sin(t * 2 + 1) - 3 * m, 0)
    c1 = ease(t, CRK1, .18) * (not again); c2 = ease(t, CRK2, .18) * (not again); GP[1].location = (.22 * c1, 0, .28 * c1); GP[1].rotation_euler = (0, .25 * c1, 0); CG[3].location = (.12 * c2, 0, 1.5 * .55 + .3 * c2); CG[3].rotation_euler = (0, .22 * c2, 0)
    PLUS.location = (0, -.4, 3.1) if vis and ci > .9 and m < .1 else HIDE; PLUS.scale = (1 + .1 * math.sin(t * 8),) * 3
    g0 = j + .15 if again else MERGE + .2; g = back(t, g0, .45) if t > g0 and n in (3, 7) else 0; NEW.location = (0, -.3, 3.0) if g > 0 else HIDE; NEW.scale = (max(.01, g) * 1.25,) * 3; NEW.rotation_euler = (0, .12 * math.sin(t * 2.2), .35 * math.sin(t * 1.7))
    k = t - (g0 + .75)                                              # 新しい刃も、端から折れて新しくなる
    for i, o in enumerate(NS): o.location = (0, 0, i * SEG - 1.3 + (.0 if again else SEG * .5 * ease(k, .1, .4)))
    if k > 0 and not again: NS[4].location = (1.7 * k, -.8 * k, 4 * SEG - 1.3 + 2.6 * k - 5 * k * k); NS[4].rotation_euler = (0, 7 * k, 0)
    else: NS[4].rotation_euler = (0, 0, 0)
    for i, o in enumerate(BUR): r = cl((t - g0) / .7); a = i * math.pi / 12; o.location = (math.cos(a) * 3.0 * r, -.6, 3.0 + math.sin(a) * 3.0 * r) if 0 < r < 1 and n in (3, 7) else HIDE; o.scale = (1.3 * (1 - r),) * 3
    THK.pose(t, (0, .4), .12 * math.sin(t * 1.4), 0, False, 1, hop(t, g0, .4, .3)); THK.bod.rotation_euler = (-.12, .05 * math.sin(t * 1.8), 0)
    # 店の棚
    SHC.location = (0, 1.2, 1.62); SHF.set(t, True); SHC.rotation_euler = (0, .04 * math.sin(t * 2), 0); SHB.location.z = 2.0
    for i, p in enumerate(PAS): v = (1, -1, 1)[i]; p.pose(t, (v * (-3.4 - i * 1.3 + (t - SHOP) * 2.6), -.7 - i * .55), v * math.pi / 2, 1, ph=i)
    # 作り続ける
    for i, (r, f, b, sg, sl) in enumerate(LINE_): r.location = ((i * 1.5 + t * 1.1) % 10.5 - 5.2, -.1, 1.15); f.set(t, ph=i); b.location.z = 2.0; r.location.z += .03 * abs(math.sin(t * 7 + i))
    for i, p in enumerate(MKR): p.pose(t, (-1.35 + 2.6 * i, 1.5), 0, 0, ph=i * 2, dz=.3 + .06 * abs(math.sin(t * 5 + i))); h = abs(math.sin(t * 5 + i)); p.hands[1].location = (.4, -.85, .8 + .22 * h); p.hands[0].location = (-.4, -.85, 1.02 - .22 * h)
    # 地球
    GLB.rotation_euler = (.42, 0, -math.radians(128) + 1.1 * (1 - ease(t, WORLD - .2, 2.4))); 
    for i, (r, f, b, sg, sl) in enumerate(ORB):
        g = back(t, WORLD + .15 + i * .1, .4) if t > WORLD + .15 + i * .1 else 0; a = i * math.pi / 4 + .35 * (t - WORLD); r.location = (math.sin(a) * 2.35, -.9, 2.55 + math.cos(a) * 2.6) if g > 0 else HIDE; r.scale = (.27 * max(.01, g),) * 3; f.set(t, ph=i); b.location.z = 2.0; r.rotation_euler = (0, .15 * math.sin(t * 3 + i), 0)

run(update, dict(glass=(3 * GAPX - 1.2, 0, 4.7), choco=(3 * GAPX + 1.15, 0, 4.7), shop=(4 * GAPX, 1, 4.2)))
