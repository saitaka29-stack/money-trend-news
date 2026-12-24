"""お店（左）→ 工場（中）→ 作りすぎの倉庫（右）。注文票がお店から工場へ飛び、注文の数だけカプセルを作る"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from kit import *

FX, GX = 16.0, 34.0                                    # 工場・倉庫の位置
W_, DARK, STEEL = mat("FFFFFF", .35, coat=.3), mat("22304F", .5), mat("C9CED6", .3, .8)
RED, YEL, TEAL, BLUE = mat("FF4B55", .3, coat=.5), mat("FFC21A", .35, coat=.4), mat("16B8A6", .35, coat=.4), mat("3A86FF", .35, coat=.4)
GREY, GOLD = mat("AEB4C2", .5), mat("FFBE1A", .22, .6)
G_ON, R_ON = mat("1FD35F", .4, emit=.9), mat("FF2A2A", .4, emit=.9)
box((140, .2, 60), (16, 9, 8), mat("8C7BF0", .9), bevel=0); box((140, 44, .4), (16, 0, -.2), mat("7566DB", .8), bevel=0)

def capsule(c, ears=False, k=1):
    """上が白、下が色つきのカプセル。ears=新商品のネコ耳"""
    r = empty(); b = empty((0, 0, 0), r); ball(.4, (0, 0, .4), c, b, seg=28); u = ball(.405, (0, 0, .4), W_, b, seg=28)
    me = u.data                                         # 白い上半分だけ残す
    import bmesh; bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.z < .06], context="VERTS"); bm.to_mesh(me); bm.free()
    cyl(.415, .05, (0, 0, .42), c, b, .015, v=32)
    if ears:
        for q in (-1, 1): prism([(-.14, 0), (.14, 0), (q * .05, .26)], .12, (q * .23, 0, .7), c, b, .03)
    f = Face(b, 0, -.375, .43, .8, cheeks=False)
    return r, f
CC = [RED, YEL, TEAL, BLUE, mat("FF8FAB", .35, coat=.4)]
NEWC = [mat(c, .3, coat=.5) for c in ("FF7F11", "B14CFF", "35D07F", "FF3D9A", "19C3FF")]

# ---------- お店：ガチャの機械 ----------
def machine(x, col, y=0):
    m = empty((x, y, 0)); box((3.3, 2.0, 3.3), (0, 0, 1.75), col, m, .16); box((3.5, 2.2, .3), (0, 0, .15), DARK, m, .06)
    box((3.3, .2, 3.3), (0, .9, 5.0), mat("CFF3FF", .5, emit=.25), m, .06); box((3.3, 2.0, .16), (0, 0, 3.45), W_, m, .05)
    for q in (-1, 1): box((.2, 2.0, 3.2), (q * 1.55, 0, 5.0), col, m, .06)
    box((3.5, 2.2, .95), (0, 0, 6.95), col, m, .16)
    k = empty((-.75, -1.05, 2.35), m); cyl(.52, .14, (0, 0, 0), W_, k, .04, (math.pi / 2, 0, 0)); box((.86, .16, .22), (0, -.1, 0), YEL, k, .06)
    cyl(.46, .1, (.85, -1.0, 1.25), DARK, m, .02, (math.pi / 2, 0, 0)); box((1.1, .5, .12), (.85, -1.1, .72), W_, m, .05)
    return m, k
M, KNOB = machine(0, RED); MF = Face(M, .62, -1.03, 2.5, 1.9); text("ガチャ", .72, (0, -1.13, 6.95), W_, M)
for x, c in ((-4.0, TEAL), (4.0, YEL)):
    m, _ = machine(x, c, .5); Face(m, .62, -1.03, 2.5, 1.9)
    for i in range(7): r, f = capsule(CC[(i * 2) % 5]); r.location = (x - 1 + (i % 4) * .7 + (i // 4) * .3, .4, 3.53 + (i // 4) * .62)
SLOT = [(-1.08 + i * .72, -.25 - .1 * (i % 2), 3.53) for i in range(4)] + [(-.74 + i * .74, -.15, 4.16) for i in range(3)] + [(-.4 + i * .8, -.2, 4.8) for i in range(2)]
OLD = [capsule(CC[i % 5]) for i in range(9)]; NEW = [capsule(NEWC[i % 5], True) for i in range(9)]
BADGE = empty((1.45, -1.35, 7.35)); cyl(.62, .12, (0, 0, 0), YEL, BADGE, .04, (math.pi / 2, 0, 0)); text("NEW", .42, (0, -.09, 0), RED, BADGE)

SK = mat("FFCF9E", .5)
def kid(x, y, hair, wear):
    r = empty((x, y, 0)); b = empty((0, 0, 0), r)
    ball(.5, (0, 0, .6), wear, b, (1, .85, 1.15)); ball(.5, (0, 0, 1.45), SK, b); ball(.53, (0, .08, 1.56), hair, b, (1, .97, .92))
    f = Face(b, 0, -.46, 1.4, 1.05); [ball(.17, (q * .22, -.05, .1), DARK, r, (1, 1.4, .7)) for q in (-1, 1)]
    return r, b, f
KID = [kid(-1.55, -2.6, mat("5B3A29", .6), BLUE), kid(0, -3.0, mat("2B2B33", .6), YEL), kid(1.55, -2.6, mat("A0522D", .6), TEAL)]

# ---------- 注文票 ----------
SLIP = empty(); box((1.7, .08, 2.2), (0, 0, 0), W_, SLIP, .05); box((1.7, .1, .5), (0, -.01, .86), BLUE, SLIP, .05); text("注文", .4, (0, -.08, .86), W_, SLIP)
SF = Face(SLIP, 0, -.07, .3, 1.2); text("5コ", .62, (0, -.06, -.62), DARK, SLIP)

# ---------- 工場 ----------
F = empty((FX, 0, 0)); box((3.0, 2.2, 3.6), (-1.0, .9, 2.8), TEAL, F, .16); box((3.2, 2.4, .35), (-1.0, .9, 4.7), W_, F, .08)
FF = Face(F, -1.0, -.24, 3.3, 2.7); [cyl(.28, 1.3, (-1.9 + i * .8, 1.4, 5.4), W_, F, .05) for i in range(2)]
box((.9, .3, 1.1), (.15, -.2, 1.75), DARK, F, .05)
box((6.0, 1.1, .3), (.6, -.7, .95), DARK, F, .1); [cyl(.2, .06, (-2.0 + i * .74, -1.28, .95), STEEL, F, .02, (math.pi / 2, 0, 0)) for i in range(8)]
for x in (-1.8, 3.0): box((.25, .8, .8), (x, -.7, .4), STEEL, F, .03)
LG, LR = ball(.26, (FX + 1.05, .2, 4.95), G_ON), ball(.26, (FX + 1.05, .2, 4.95), R_ON); cyl(.3, .18, (1.05, .2, 4.75), DARK, F)
MADE = [capsule(CC[i % 5]) for i in range(5)]; NX = [capsule(NEWC[i % 5], True) for i in range(5)]
CARD = empty((FX + 2.05, .5, 3.15)); box((1.75, .1, 2.6), (0, 0, 0), W_, CARD, .06); text("注文 5", .42, (0, -.08, .98), DARK, CARD)
DOT0 = [cyl(.17, .06, (-.5 + (i % 3) * .5, -.07, .35 - (i // 3) * .62), GREY, CARD, .01, (math.pi / 2, 0, 0)) for i in range(5)]
DOT = [cyl(.23, .1, (-.5 + (i % 3) * .5, -.1, .35 - (i // 3) * .62), G_ON, CARD, .02, (math.pi / 2, 0, 0)) for i in range(5)]

# ---------- 倉庫 ----------
H = empty((GX, 0, 0)); [box((.3, 3, 5.4), (q * 3.1, .8, 2.7), GREY, H, .06) for q in (-1, 1)]; box((6.6, .2, 5.6), (0, 2.3, 2.8), mat("D9DDE8", .8), H, .05)
box((6.8, 3.2, .4), (0, .8, 5.6), DARK, H, .08); text("倉庫", .5, (0, -.85, 5.6), W_, H)
PILE = []
for lv, n in enumerate((7, 6, 5, 4, 3)):
    for i in range(n): r, f = capsule(CC[(i * 3 + lv) % 5]); PILE.append((r, f, (GX - (n - 1) * .39 + i * .78, .1 + .25 * (i % 2) + lv * .1, lv * .68)))
CLEAN = [capsule(c) for c in (RED, YEL)]
SPARK = [ball(.09, (0, 0, 0), mat("FFF3A0", .4, emit=1.2), seg=8) for _ in range(12)]

area((-4, -10, 13), (0, 0, 3.5), 5, 1250, (1, .96, .9)); area((6, -11, 6), (0, 0, 3), 5, 720, (.9, .92, 1)); area((0, 3, 15), (0, 0, 4), 5, 350, (.95, .85, 1))
RIG = empty()
for o in list(sc.collection.objects):
    if o.type == "LIGHT": o.parent = RIG

SHOP = ((0, -.5, 4.1), (0, -12.4, 5.2)); SHOP2 = ((0, -1, 3.7), (0, -15.6, 5.2)); FAC = ((FX + .5, -.3, 2.6), (FX + .5, -13.8, 4.6)); FAC2 = ((FX + .9, -.3, 2.3), (FX + .4, -12.6, 4.2)); WH = ((GX, 0, 2.6), (GX, -14.2, 4.4))
s1, d1, s2, d2, s4, d4, s5, d5, s6, d6 = S[1], D[1], S[2], D[2], S[4], D[4], S[5], D[5], S[6], D[6]
GO = s1 + d1 * .5; HOME = s6 + d6 * .5
MOVES = [(GO, 1.0, FAC), (s2 - .1, 1.2, FAC2), (S[3] - .25, .6, SHOP2), (s4 - .25, .6, WH), (s5 - .25, .6, SHOP), (s6 - .25, .6, FAC), (HOME - .15, .7, SHOP)]
OUT = [.55 + i * .2 for i in range(9)]                  # 冒頭：1つずつ売れていく
MK = [s2 + .15 + i * d2 * .17 for i in range(5)]        # 工場で作る
IN = [s5 + d5 * .38 + i * .13 for i in range(9)]        # 新商品が入る
MK2 = [s6 + d6 * .3 + i * .16 for i in range(5)]
SWAP = END - 1.35                                       # 最後にまた入れ替わり、最初の画に戻る
CLEAR = s4 + d4 * .5
json.dump(dict(out=OUT, go=GO, make=MK, new=IN, make2=MK2, swap=SWAP, clear=CLEAR, home=HOME, empty=OUT[-1] + .3), open(f"{W}/events.json", "w"))

def update(t):
    c = cams(t, SHOP, MOVES); look(*c); RIG.location.x = c[0][0]
    sold = OUT[-1] + .3 < t < IN[0]
    MF.set(t, sold, 1); FF.set(t, False, 2)
    KNOB.rotation_euler = (0, (6.28 * 2 * ease(t, .4, 2.0)) + 6.28 * ease(t, s5 + d5 * .3, .8) + 6.28 * ease(t, SWAP - .1, .9), 0)
    M.rotation_euler = (0, .012 * math.sin(t * 30) * (.5 < t < OUT[-1]), 0)
    # カプセル（いまの商品）
    for i, (r, f) in enumerate(OLD):
        x, y, z = SLOT[i]; j = 8 - i; f.set(t, ph=i * .4); r.scale = (.98,) * 3; r.rotation_euler = (0, .05 * math.sin(t * 5 + i), 0)
        if t < OUT[j]: r.location = (x, y, z + .03 * abs(math.sin(t * 6 + i)))
        elif t < OUT[j] + .6:                           # ぽんと飛び出して、画面の手前へ
            u = (t - OUT[j]) / .6; q = -1 if i % 2 else 1; r.location = (x + q * 1.7 * u, y - 4.6 * u, z + 2.2 * math.sin(math.pi * u * .8) - 1.6 * u); r.rotation_euler = (0, q * 5 * u, 0)
        elif t > SWAP: e = ease(t, SWAP + .35 + i * .07, .3); r.location = (x, y, z + 2.2 * (1 - e)) if e > 0 else HIDE
        else: r.location = HIDE
    for i, (r, f) in enumerate(NEW):
        x, y, z = SLOT[i]; f.set(t, ph=i * .3); r.scale = (.98,) * 3; r.rotation_euler = (0, .06 * math.sin(t * 6 + i), 0)
        if t < IN[i]: r.location = HIDE
        elif t < SWAP: r.location = (x, y, z + 2.3 * (1 - ease(t, IN[i], .22)) + hop(t, IN[i] + .22, .25, .2) + .03 * abs(math.sin(t * 6 + i)))
        else:
            u = (t - SWAP - i * .02) / .45; q = -1 if i % 2 else 1
            r.location = HIDE if u > 1 else (x + q * 2.2 * max(0, u), y - 5 * max(0, u), z + 1.6 * math.sin(math.pi * cl(u)))
    b = back(t, IN[-1] + .1, .3) * (1 - ease(t, SWAP, .2)) if t > IN[-1] + .1 else 0; BADGE.scale = (max(.001, b),) * 3; BADGE.rotation_euler = (0, .15 * math.sin(t * 6), 0)
    # 子どもたち
    for i, (r, b, f) in enumerate(KID):
        x0 = (-1.55, 0, 1.55)[i]; on = S[3] - .3 < t < s4 + .3; r.location = (x0, -2.7 - .3 * (i == 1), 0) if on else HIDE
        b.location.z = (hop(t, S[3] + i * .12, .35, .35) + hop(t, S[3] + .45 + i * .1, .35, .35)); f.set(t, t > S[3] + D[3] * .42, i); b.rotation_euler = (0, .06 * math.sin(t * 4 + i), .25 * (1 - i))
    # 注文票：お店 → 工場（2回目はまとめの場面）
    if s1 - .1 < t < s2: e = ease(t, GO + .1, 1.0); p = mix((0, -2.6, 4.6), (FX + 2.05, -.2, 3.15), e); z = 1.6 * math.sin(math.pi * e); k = back(t, s1 - .1, .35) * (1.15 - .3 * e)
    elif s6 - .1 < t < MK2[0]: e = ease(t, s6 + .1, .7); p = mix((FX - 4.5, -2.6, 4.6), (FX + 2.05, -.2, 3.15), e); z = .8 * math.sin(math.pi * e); k = 1.0
    else: p, z, k = HIDE, 0, 1
    SLIP.location = (p[0], p[1], p[2] + z); SLIP.scale = (max(.001, k),) * 3; SLIP.rotation_euler = (0, .09 * math.sin(t * 7), 0); SF.set(t)
    CARD.location.z = 3.15 if (s2 - .1 < t < s6 - .3 or t > MK2[0]) else HIDE[2]
    # 工場
    first = t < s4; ms = MK if first else MK2; run_ = ms[0] - .5 < t < ms[-1] + .35
    F.scale = (1 + .02 * math.sin(t * 22) * run_, 1, 1 - .02 * math.sin(t * 22) * run_)
    LG.location.z, LR.location.z = (4.95, -50) if run_ or t < ms[0] else (-50, 4.95)
    for i, d in enumerate(DOT): d.scale = (max(.001, back(t, ms[i] + .3, .2) if t > ms[i] + .3 else 0),) * 3
    for grp, tt, on in ((MADE, MK, first), (NX, MK2, not first)):
        for i, (r, f) in enumerate(grp):
            u = t - tt[i]; f.set(t, ph=i * .4)
            if not on or u < 0: r.location = HIDE; continue
            x = FX + .15 + min(u * 4.2, 3.0 - i * .82); r.location = (x, -.75 - .1 * cl(u * 3), 1.12 + hop(u, 0, .3, .35) + hop(t, tt[-1] + .6 + i * .07, .35, .3)); r.scale = (min(1.0, .3 + u * 3),) * 3
    # 倉庫：作りすぎの山 → すっきり
    for i, (r, f, p) in enumerate(PILE):
        a = s4 - .55 + (i * 7 % 25) * .016 + p[2] * .1; g = ease(t, CLEAR + (i * 11 % 25) * .012, .25)
        r.location = (p[0], p[1], p[2] + 5 * (1 - ease(t, a, .3)) * 1) if s4 - .55 < t < s5 and g < 1 else HIDE; r.scale = (max(.001, 1 - g),) * 3
        r.rotation_euler = (0, .12 * math.sin(i * 2.3) + .03 * math.sin(t * 9 + i), 0); f.set(t, True, i * .31)
    for i, (r, f) in enumerate(CLEAN):
        r.location = (GX - .7 + i * 1.4, -.2, hop(t, CLEAR + .6 + i * .1, .4, .5)) if CLEAR + .2 < t < s5 else HIDE; r.scale = (1.7 * max(.001, back(t, CLEAR + .2, .35)),) * 3; f.set(t, ph=i)
    for i, o in enumerate(SPARK):
        u = t - CLEAR - .3; a = i * .52; o.location = (GX + 2.6 * math.cos(a) * cl(u * 2), -1, 2.4 + 1.9 * math.sin(a) * cl(u * 2)) if 0 < u < 1.4 else HIDE; o.scale = (.6 + .6 * abs(math.sin(t * 8 + i)),) * 3

run(update, dict(dome=(0, -1, 5.0), made=(FX + 1.4, -.8, 2.0), lamp=(FX + 1.05, 0, 5.2), slip=(0, -2.6, 6.2), pile=(GX, 0, 4.2)))
