"""1万円札の正体。印刷機 → 日銀の天びん（お札＝負債／国債＝資産）→ さいふの裏 → 最初のお札へ戻る"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from kit import *

GOLD, STEEL = mat("FFBE1A", .22, .85), mat("C9CED6", .25, 1)
RED, NAVY, CREAM = mat("E5383B", .4, coat=.4), mat("22304F", .5), mat("FFF4DC", .6)
FY = math.pi / 2
XB, XW = 16, 32                                        # 天びん・さいふの場所

def stage(x, wall, floor, w=16):
    box((w, .2, 40), (x, 7, 12), mat(wall, .9), bevel=0); box((w, 30, .4), (x, 0, -.2), mat(floor, .8), bevel=0)
stage(0, "7ED0F2", "4FB3E0", 20); stage(XB, "FFD25E", "F2A93B"); stage(XW, "FFA7B8", "F27F97", 20)

def note(k=1, c="F3DDB0", b="B98A4E"):
    """架空のデザインのお札（本物の図柄は使わない）"""
    r = empty(); box((2.3 * k, .12 * k, 1.2 * k), (0, 0, 0), mat(b, .55), r, .07 * k); box((2.1 * k, .08 * k, 1.0 * k), (0, -.04 * k, 0), mat(c, .55), r, .06 * k)
    for x in (-.82, .82): cyl(.13 * k, .03 * k, (x * k, -.085 * k, -.3 * k), mat(b, .5), r, .01, rot=(FY, 0, 0), v=20)
    text("1万", .27 * k, (-.76 * k, -.09 * k, .3 * k), mat("8A5A22", .5), r)
    return r, Face(r, 0, -.12 * k, .06 * k, 1.35 * k)
def coin(r=.24, p=None):
    e = empty(parent=p); cyl(r, .09, (0, 0, 0), GOLD, e, .02, v=24); cyl(r * .68, .1, (0, 0, 0), mat("FFD65A", .3, .6), e, .01, v=20)
    return e

# ---- 印刷機 ----
M = empty((0, 2.3, 0)); box((5.0, 2.0, 3.3), (0, 0, 1.65), mat("5B6EE8", .35, coat=.5), M, .2); box((5.2, 2.1, .35), (0, 0, 3.4), NAVY, M, .1)
box((3.4, .3, 1.2), (0, -1.0, 5.0), mat("5B6EE8", .35, coat=.5), M, .2); box((3.0, .1, .85), (0, -1.16, 5.0), NAVY, M, .1); SIGN = text("PRINT", .62, (0, -1.24, 5.0), mat("FFE03A", .4, emit=.6), M)
box((3.0, .5, .5), (0, -.8, 3.95), STEEL, M, .1)
ROLL = [empty((x, -1.05, 2.6), M) for x in (-1.7, 0, 1.7)]
for e in ROLL: cyl(.45, .3, (0, 0, 0), mat("FF8A1F", .35, coat=.4), e, .05, rot=(FY, 0, 0)); box((.7, .08, .14), (0, -.16, 0), WHITE, e, .02)
LAMP = [ball(.17, (x, -1.05, 3.4), mat(c, .4, emit=.8), M) for x, c in ((-2.1, "1FD35F"), (2.1, "FF4D4D"))]
box((3.4, 1.8, .5), (0, -.6, .25), WHITE, bevel=.15); box((3.0, 1.5, .2), (0, -.6, .55), mat("FFE03A", .4), bevel=.08)   # 台
H, HF = note(1.35)                                     # 主役
TAG = empty((0, -.2, -.72), H)                          # 値札
line([(-.35, 0, .12), (0, -.02, -.18), (.35, 0, .12)], .025, mat("FFFFFF", .5), TAG)
box((1.75, .08, .62), (0, -.05, -.42), RED, TAG, .06); text("原価 約20円", .3, (0, -.11, -.42), WHITE, TAG)
FLY = [note(.55) for _ in range(12)]
for r, f in FLY:
    for m in f.m[1:]: m.hide_render = True
random.seed(9); HEAP = []
for lv, n, rad in ((0, 26, 2.25), (1, 20, 1.75), (2, 14, 1.3), (3, 8, .8)):
    for i in range(n):
        a = i * 2 * math.pi / n + lv * .4; q = rad + random.uniform(-.2, .15)
        HEAP.append((coin(.33), (math.cos(a) * q * 1.12, -.75 + math.sin(a) * q * .55, .12 + lv * .24), (random.uniform(-.5, .5), random.uniform(-.5, .5), 0)))
# 台の前後にあふれる金貨は、台の外側だけ見える

# ---- 日銀風の建物が支える天びん ----
BK = empty((XB, .3, 0)); STONE = mat("F4EFE3", .5, coat=.2)
box((3.0, 1.6, .3), (0, 0, .15), mat("B9AE97", .6), BK, .06); box((2.7, 1.3, 1.9), (0, .1, 1.2), STONE, BK, .06)
for x in (-1.15, 1.15): cyl(.17, 1.8, (x, -.62, 1.2), WHITE, BK)
box((3.0, 1.6, .25), (0, 0, 2.25), mat("B9AE97", .6), BK, .06); prism([(-1.5, 2.38), (1.5, 2.38), (0, 3.15)], 1.5, (0, 0, 0), mat("3E8F7A", .45, coat=.3), BK)
cyl(.27, .1, (0, -.8, 2.68), GOLD, BK, rot=(FY, 0, 0)); BF = Face(BK, 0, -.6, 1.4, 2.0)
cyl(.13, 3.3, (0, .1, 4.5), GOLD, BK); ball(.3, (0, .1, 6.25), GOLD, BK)
BEAM = empty((XB, .3, 6.05)); box((5.0, .2, .24), (0, 0, 0), GOLD, BEAM, .06)
def pan(col, name):
    e = empty(); [line([(0, 0, 0), (q, 0, -1.55)], .03, STEEL, e) for q in (-.95, .95)]
    cyl(1.08, .14, (0, 0, -1.6), GOLD, e, .05); box((1.7, .12, .55), (0, -1.0, -2.0), mat(col, .4, coat=.4), e, .08); text(name, .42, (0, -1.07, -2.0), WHITE, e)
    return e
PL, PR = pan("2F7BF6", "資産"), pan("E5383B", "負債")
NB, NBF = note(.8); NB2 = [note(.72)[0] for _ in range(2)]
def bond(c):
    r = empty(); box((1.25, .1, .85), (0, 0, 0), mat(c, .5), r, .05); box((1.1, .06, .7), (0, -.04, 0), CREAM, r, .04)
    text("国債", .27, (0, -.09, .2), mat("22304F", .5), r); return r, Face(r, 0, -.08, -.1, .75)
BO = [bond(c) for c in ("2F7BF6", "1FA35B", "8A5BE0")]
TRAY = empty((XB, -1.7, 0)); box((2.4, 1.0, .12), (0, 0, .1), mat("8A5BE0", .4, coat=.4), TRAY); [box((.12, 1.0, .5), (x, 0, .3), mat("8A5BE0", .4), TRAY) for x in (-1.2, 1.2)]
box((2.4, .12, .5), (0, -.5, .3), mat("8A5BE0", .4, coat=.4), TRAY); text("利息", .34, (0, -.58, .3), WHITE, TRAY)
IC = [coin(.27) for _ in range(30)]

# ---- 表は笑顔、裏に負債のさいふ ----
box((4.4, 3.4, .3), (XW, 0, .15), WHITE, bevel=.12); TURN = empty((XW, 0, .3)); cyl(1.75, .16, (0, 0, .08), mat("FFE03A", .4), TURN, .05)
BR = mat("9A5A2E", .5, coat=.3); box((2.9, .8, 2.0), (0, 0, 1.2), BR, TURN, .22); box((2.96, .86, .5), (0, 0, 2.05), mat("7C431E", .5, coat=.3), TURN, .15)
WF = Face(TURN, 0, -.46, 1.15, 2.1)
for i in range(3): n = note(.85)[0]; n.parent = TURN; n.location = (-.5 + i * .5, .1 - i * .1, 2.45 + i * .1); n.rotation_euler = (0, -.22 + i * .22, 0)
WC = [coin(.27, TURN) for _ in range(6)]
for i, e in enumerate(WC): e.location = (-1.2 + (i % 3) * .3, -.95, .25 + (i // 3) * .1) if i < 3 else (1.2 - (i % 3) * .3, -.95, .25)
IRON = mat("2B2F3A", .3, .3, coat=.6); BALL = empty((0, 1.15, 1.35), TURN); ball(1.12, (0, 0, 0), IRON, BALL, seg=40)
box((1.7, .1, .75), (0, 1.12, -.35), RED, BALL, .08); tx = text("負債", .6, (0, 1.19, -.35), WHITE, BALL, rot=(FY, 0, math.pi))
G = empty((0, 0, 0), BALL); G.rotation_euler = (0, 0, math.pi); GF = Face(G, 0, -1.06, .38, 1.9, mat("FFFFFF", .3, emit=.6), cheeks=False)
for q in (-1, 1): box((.42, .06, .09), (q * .42, -1.08, .66), mat("FF4D4D", .4, emit=.6), G, .02).rotation_euler = (0, q * .4, 0)
for x in (-1.0, 1.0):
    for i in range(5):
        bpy.ops.mesh.primitive_torus_add(major_radius=.14, minor_radius=.045, location=(x * (1 - i * .06), .42 + i * .17, 2.0 - i * .06), rotation=(FY * (i % 2), 0, FY)); fin(bpy.context.object, STEEL, TURN)

# ---- 虫めがね ----
LENS = empty(HIDE); bpy.ops.mesh.primitive_torus_add(major_radius=.8, minor_radius=.1, rotation=(FY, 0, 0)); fin(bpy.context.object, NAVY, LENS)
hd = cyl(.13, 1.2, (.95, 0, -.95), RED, LENS); hd.rotation_euler = (0, -math.pi / 4, 0)

for x in (0, XB, XW):
    area((x - 4, -8, 12), (x, 0, 3), 4, 1050, (1, .95, .86)); area((x + 6, -9, 5), (x, 0, 3), 5, 480, (.85, .92, 1))

C0 = ((0, -.6, 1.55), (0, -10.5, 2.6)); C1 = ((0, 0, 2.2), (0, -14.5, 4.0)); CH = ((0, -.4, 1.5), (0, -11.6, 3.4))
B0 = ((XB, 0, 2.3), (XB, -15.4, 3.9)); B1 = ((XB, 0, 2.2), (XB, -15.0, 4.2)); W0 = ((XW, 0, 1.4), (XW, -10.6, 2.8))
MOVES = [(S[0] + 1.2, .9, C1), (S[1] - .25, .7, CH), (S[2] - .35, .7, B0), (S[4] - .2, .8, B1), (S[5] - .35, .7, W0), (S[6] - .35, .8, C0)]
PR0 = S[0] + 1.3; DROP = S[1] + .1; POOF = S[1] + D[1] * .75
LAND = S[2] + 1.35; BL = [S[3] + 1.15 + i * .38 for i in range(3)]; INT = S[4] + .2; FLIP = S[5] + 1.25
json.dump(dict(fly=[PR0 + i * .3 for i in range(12)], drop=DROP, poof=POOF, land=LAND, bonds=BL, inter=INT, flip=FLIP, lens=S[6] + .2), open(f"{W}/events.json", "w"))
HZ = 2.25

def update(t):
    look(*cams(t, C0, MOVES))
    # 主役：ショック → 金貨でにっこり → 消えてしょんぼり → 最後は最初と同じ姿
    sway = 2 * math.pi * round(END / .9) / END
    j = .05 * math.sin(t * sway); happy = DROP + .5 < t < POOF
    z = HZ + .05 + j + (hop(t, DROP + .7, .4, .3) + hop(t, DROP + 1.3, .4, .3) + hop(t, DROP + 1.9, .4, .3))
    H.location = (0, -.7, z); H.rotation_euler = (0, .05 * math.sin(t * sway), .6 * math.sin(math.pi * cl((t - S[6] - 2.9) / .9)) if t > S[6] else 0)
    HF.set(t, (not happy and t < S[2] + .5) or t > END - .12); TAG.rotation_euler = (0, .16 * math.sin(t * sway), 0)
    for i, e in enumerate(ROLL): e.rotation_euler = (0, t * 6, 0)
    for i, l in enumerate(LAMP): l.scale = (1.25,) * 3 if int(t * 4) % 2 == i else (.8,) * 3
    SIGN.hide_render = DROP + .55 < t < S[2] - .2      # 看板に字幕を出す間は消す
    M.scale = (1, 1, 1 + (.015 * math.sin(t * 22) if t < S[1] else 0))
    for i, (r, f) in enumerate(FLY):                   # 印刷機の上から左右に飛び出す
        u = t - PR0 - i * .3; q = -1 if i % 2 else 1; e = u / 1.15
        r.location = (q * (.3 + 2.6 * e), 1.0 - 1.6 * e, 4.1 + 6.4 * e - 9.6 * e * e) if 0 < e < 1.25 and t < S[2] else HIDE
        r.rotation_euler = (.3 * math.sin(e * 6), q * e * 5, 0); f.set(t, ph=i)
    for i, (e, p, ro) in enumerate(HEAP):
        a = DROP + (i % 17) * .05 + p[2] * .5; u = (t - a) / .42
        if u < 0 or t > POOF + .5: e.location = HIDE; continue
        s = 1 - ease(t, POOF + (i % 5) * .02, .3); h = max(0, 1 - u) ** 1.0 * 6 * (u < 1) + hop(t, a + .42, .2, .15)
        out = 1 + 1.6 * (1 - s); e.location = (p[0] * out, p[1] * out, p[2] + h + 1.2 * (1 - s)); e.scale = (max(s, .001),) * 3; e.rotation_euler = ro
    # 天びん：お札が乗って右へ傾き、国債が乗ってつり合う
    w = back(t, LAND, .5) * .27 if t > LAND else 0
    for b in BL: w -= .09 * cl(back(t, b + .3, .35)) if t > b + .3 else 0
    w += .02 * math.sin(t * 2.4); BEAM.rotation_euler = (0, w, 0)
    for q, p in ((-1, PL), (1, PR)): p.location = (XB + q * 2.35 * math.cos(w), .3, 6.05 - q * 2.35 * math.sin(w))
    BF.set(t, LAND < t < BL[2], 2); BK.scale = (1, 1, 1 + .02 * math.sin(t * 5))
    nz = PR.location.z - 1.53; f = ease(t, LAND - .5, .5)
    NB.location = (PR.location.x, -.35, nz + .5 + (1 - f) * 4.5); NB.rotation_euler = (0, .06 * math.sin(t * 4), 0); NBF.set(t, LAND < t < S[3], 1)
    for i, r in enumerate(NB2): f = ease(t, LAND - .3 + i * .15, .5); r.location = (PR.location.x + (-.12, .14)[i], -.05 + i * .28, nz + .72 + i * .22 + (1 - f) * 4.5); r.rotation_euler = (0, (-.12, .1)[i], 0)
    for i, (r, fc) in enumerate(BO):
        f = ease(t, BL[i], .35); r.location = (PL.location.x + (0, -.1, .1)[i], -.4 + i * .3, PL.location.z - 1.53 + .45 + i * .33 + (1 - f) * 5 + (hop(t % 1.0, i * .15, .3, .13) if t > INT else 0)); r.rotation_euler = (0, (0, -.08, .08)[i], 0); fc.set(t, ph=i)
    for i, e in enumerate(IC):                         # 国債から利息が飛び出す
        u = (t - INT - i * .11) / .7; g = (XB - .85 + (i % 6) * .34, -1.7 - .18 * (i // 6 % 2), .25 + (i // 6) * .11 + .28)
        if u < 0: e.location = HIDE; continue
        a = (PL.location.x, -.7, PL.location.z - .7); v = cl(u); p = mix(a, g, v); e.location = (p[0], p[1] - 1.0 * math.sin(math.pi * v), p[2] + 1.6 * math.sin(math.pi * v)); e.rotation_euler = (v * 6.28, 0, 0)
    # さいふ：くるっと回ると裏に負債
    TURN.rotation_euler = (0, 0, math.pi * back(t, FLIP, .75) + .1 * math.sin(t * 2.5)); WF.set(t); GF.set(t, ph=1); BALL.scale = (1 + .04 * math.sin(t * 6),) * 3
    # 虫めがね
    a = S[6] + .1; k = ease(t, a, .5) - ease(t, S[6] + D[6] * .52, .5)
    LENS.location = (3.6 - 3.0 * k - .5 * math.sin((t - a) * 2.4) * k, -1.7, HZ + .15 * math.sin(t * 3)) if 0 < k <= 1 else HIDE

run(update, dict(tag=(0, -.9, .4), hero=(0, -.7, HZ), heap=(0, -.7, 3.4), left=(XB - 2.35, 0, 4), right=(XB + 2.35, 0, 4), tray=(XB, -1.7, .5), wallet=(XW, 0, 1.6)))
