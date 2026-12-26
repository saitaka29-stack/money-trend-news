"""謎の坂の正体は改札。形を試して、13.5度の傾きにたどり着くまで"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from kit import *

BODY, GREY, NAVY = mat("F4F6FB", .3, coat=.4), mat("AEB9CC", .4), mat("22304F", .5)
TEAL, ORG, YEL = mat("16B8A6", .35, coat=.4), mat("FF7A1A", .35, coat=.4), mat("FFD23A", .5)
GLOW, DULL = mat("37D6FF", .3, emit=.75), mat("8C98AD", .6)
G_ON, R_ON = mat("1FD35F", .4, emit=.9), mat("FF2A2A", .4, emit=.9)
SK = mat("FFCF9E", .5)
box((60, .2, 60), (0, 9, 8), mat("FF9FB2", .9), bevel=0)
box((60, 40, .4), (0, 0, -.2), mat("FFEBCB", .8), bevel=0)

# 改札機
HX, TOP, LEN, ANG = -1.35, 2.1, 1.95, math.radians(13.5)
box((4.6, 1.3, 2.0), (0, 0, 1.05), BODY, bevel=.16); box((4.62, 1.32, .22), (0, 0, .28), TEAL, bevel=.06)
box((1.25, 1.0, .12), (1.45, 0, 2.08), GREY, bevel=.05)
GF = Face(None, -.35, -.68, 1.32, 2.1)
FILL = prism([(0, 0), (LEN, 0), (LEN, LEN * math.tan(ANG))], 1.2, (HX, 0, TOP - .04), BODY, bevel=0)
PAD = empty((HX, 0, TOP)); box((LEN + .05, 1.24, .1), (LEN / 2, 0, 0), NAVY, PAD, .04)
P_ON = box((LEN - .2, 1.02, .08), (LEN / 2, 0, .05), GLOW, PAD, .04); P_OFF = box((LEN - .2, 1.02, .08), (LEN / 2, 0, .05), DULL, PAD, .04)
RING = [cyl(r, .02, (LEN / 2, 0, .09 + i * .012), m, PAD, bevel=0) for i, (r, m) in enumerate(((.4, WHITE), (.32, GLOW), (.14, WHITE)))]
# 試した形：へこみ・ふくらみ・アンテナ・階段
def form(): return empty((HX + LEN / 2, 0, TOP + .06))
F1, F2, F3, F4 = form(), form(), form(), form()
bpy.ops.mesh.primitive_torus_add(major_radius=.62, minor_radius=.2, major_segments=40, minor_segments=14); fin(bpy.context.object, ORG, F1); cyl(.5, .05, (0, 0, .04), NAVY, F1)
ball(.72, (0, 0, 0), mat("8338EC", .35, coat=.4), F2, (1, .8, .75), 32)
cyl(.34, .16, (0, 0, .08), TEAL, F3); cyl(.05, 1.0, (0, 0, .55), GREY, F3); ball(.17, (0, 0, 1.1), R_ON, F3)
for i in range(3): box((.55, .95, .22 * (i + 1)), (-.55 + i * .55, 0, .11 * (i + 1)), YEL, F4, .04)
# 角度の線
ARC = empty((HX, -.72, TOP - .02)); line([(0, 0, 0), (2.35, 0, 0)], .028, NAVY, ARC); line([(0, 0, 0), (2.35 * math.cos(ANG), 0, 2.35 * math.sin(ANG))], .028, NAVY, ARC)
line([(2.1 * math.cos(ANG * i / 10), 0, 2.1 * math.sin(ANG * i / 10)) for i in range(11)], .035, ORG, ARC)

# 駅（冒頭と最後は隠れている）
STN = empty()
FLAP = empty((1.75, 1.45, 0), STN); box((.26, 1.3, 1.5), (0, 0, 2.05), ORG, FLAP, .1); box((.28, .8, .22), (0, 0, 2.3), WHITE, FLAP, .05)
box((4.6, 1.1, 2.0), (0, 3.1, 1.05), BODY, STN, .16); box((.9, .9, .1), (-.4, 3.1, 2.12), GLOW, STN)
box((60, 1.0, .05), (0, 1.5, .03), YEL, STN, 0)
for i in range(-9, 10): cyl(.13, .05, (i * .55, 1.5, .08), mat("F2B90F", .5), STN, .02, v=14)
box((5.0, .3, 1.15), (0, 2.6, 6.0), NAVY, STN, .08); text("改札口", .74, (.45, 2.42, 6.0), WHITE, STN); box((.7, .05, .7), (-1.75, 2.43, 6.0), G_ON, STN, .08)
line([(-1.75, 2.36, 5.75), (-1.75, 2.36, 6.2)], .05, WHITE, STN); line([(-1.95, 2.36, 6.05), (-1.75, 2.36, 6.27), (-1.55, 2.36, 6.05)], .05, WHITE, STN)
for x in (-2.0, 2.0): box((.1, .1, 5), (x, 2.6, 9.05), GREY, STN, 0)
TRAIN = empty((0, 7, 0), STN)
for c in range(2):
    box((9, 1.6, 3.6), (c * 9.3, 0, 2.5), mat("DDE3EC", .3, coat=.3), TRAIN, .3); box((9.02, 1.62, .4), (c * 9.3, 0, 1.6), TEAL, TRAIN, .05)
    for i in range(5): box((1.15, .1, 1.1), (c * 9.3 - 3.4 + i * 1.7, -.8, 3.1), NAVY, TRAIN, .1)
LG, LR = ball(.2, (1.45, -.1, 2.25), G_ON), ball(.2, (1.45, -.1, 2.25), R_ON)

# 人（手だけ浮いている）
def person(col, hair):
    r = empty(); b = empty((0, 0, 0), r); m = mat(col, .5)
    ball(.62, (0, 0, 1.25), m, b, (1, .8, 1.35), 28); ball(.62, (0, 0, 2.95), SK, b, seg=32)
    ball(.66, (0, .1, 3.1), mat(hair, .6), b, (1, .96, .9), 32); f = Face(b, 0, -.57, 2.9, 1.35)
    feet = [ball(.2, (q * .27, -.05, .12), NAVY, r, (1.3, 1.1, .7)) for q in (-1, 1)]
    h = empty(); ball(.2, (0, 0, .12), SK, h); box((.62, .42, .06), (.12, 0, -.02), mat(col, .3, coat=.6), h, .02); box((.16, .13, .07), (.24, -.05, -.015), YEL, h, .01)
    return r, b, f, feet, h
MEN = [person(*c) for c in (("3A86FF", "5B3A29"), ("FF5A5F", "2B2B35"), ("2EC4B6", "8A5A2B"), ("8338EC", "3A2A20"), ("FFB400", "5B3A29"), ("7BC950", "2B2B35"), ("FF5A5F", "5B3A29"), ("3A86FF", "2B2B35"))]
# 冒頭の手
def hand(col):
    r = empty(); g = empty((0, 0, 0), r); g.rotation_euler = (0, .32, 0)
    ball(.36, (0, 0, .95), SK, g, (1, .75, 1)); cyl(.105, .75, (.08, 0, .4), SK, g, .09); ball(.105, (.08, 0, .04), SK, g)
    for i in range(3): ball(.15, (-.2 + i * .02, -.2 + i * .2, .68), SK, g, (1, .9, 1.1), 14)
    cyl(.1, .42, (.34, -.05, .8), SK, g, .08, (0, .7, 0)); cyl(.36, .22, (0, 0, 1.32), WHITE, g, .06); cyl(.33, 5, (0, 0, 3.85), mat(col, .5), g)
    return r
HANDS = [hand(c) for c in ("3A86FF", "FFB400", "8338EC")]
# 説明だらけの看板
SGN = empty((-1.75, -1.5, 0)); SG = empty((0, 0, 0), SGN)
box((2.5, .14, 2.5), (0, 0, 1.75), WHITE, SG, .1); box((2.5, .16, .5), (0, -.01, 2.75), R_ON, SG, .08); text("タッチのご説明", .3, (0, -.12, 2.75), WHITE, SG)
for i in range(9): box((2.0 - (i * 7 % 4) * .22, .03, .07), (-(i * 7 % 4) * .11, -.08, 2.33 - i * .11), GREY, SG, .01)
SF = Face(SG, 0, -.1, 1.02, 1.5); [box((.12, .12, .7), (x, 0, .3), GREY, SG, .02) for x in (-.8, .8)]

area((-5, -8, 12), (0, 0, 2.5), 4, 1100, (1, .96, .9)); area((6, -9, 6), (0, 0, 3), 5, 560, (.86, .92, 1)); area((0, 4, 13), (0, 2, 3), 5, 420, (1, .9, .95))

C0 = ((-.32, -.3, 2.25), (-1.0, -7.8, 4.0)); WIDE = ((-.1, .3, 2.75), (-2.3, -12.9, 5.4)); MID = ((-.45, .2, 2.75), (-1.6, -10.4, 5.0)); CL = ((-.35, -.1, 2.35), (-.9, -7.2, 4.3))
OUT = S[1] + .35; T1 = S[1] + 2.6; HOME = S[6] + 2.75
MOVES = [(OUT, .8, WIDE), (S[3] - .1, .7, MID), (S[4] + .2, .8, CL), (S[5] - .1, .8, WIDE), (HOME, 1.1, C0)]
NG = [S[2] + 1.2, S[2] + 2.05, S[2] + 2.85, S[3] + .95, S[3] + 1.85, S[3] + 2.65, S[3] + 3.4]
FT = [S[3] + .5, S[3] + 1.4, S[3] + 2.3, S[3] + 3.0]; TILT, LIT = S[4] + 1.15, S[4] + 2.7
OK = [S[5] + .8 + i * .58 for i in range(5)] + [S[6] + 1.5, S[6] + 2.3]; FALL = S[6] + 1.25
json.dump(dict(out=OUT, t1=T1, home=HOME, ng=NG, ft=FT, tilt=TILT, lit=LIT, ok=OK, fall=FALL), open(f"{W}/events.json", "w"))
Q = [-.95, -2.2, -3.4]
PATH = [[(S[1] + .8, (-5.5,)), (T1 - .25, (Q[0],)), (T1 + .15, (Q[0],)), (T1 + 1.7, (6,))]]
for i, k in enumerate(OK):
    PATH.append(([(S[2] + .1 + i * .45, (-5.5,)), (S[2] + 1.0 + i * .5, (Q[i],)), (k - .45, (Q[i],))] if i < 3 else [(k - 1.5, (-5.5,))]) + ([(k, (Q[0],))] if i else []) + [(k + .12, (Q[0],)), (k + 1.6, (6,))])
bump = lambda t, a, w: max(0, 1 - abs(t - a) / w)

def update(t):
    look(*cams(t, C0, MOVES))
    st = back(t, OUT + .1, .55) if t < HOME else 1 - ease(t, HOME + .1, .55); st = max(.001, st); STN.scale = (st,) * 3; vis = st > .01
    STN.location.z = 0 if vis else -60
    TRAIN.location.x = 16 - 30 * ease(t, OUT + .2, 3.2) if t < S[2] + 1 else -14 + 30 * ease(t, S[5], 3.6)
    # 坂
    old = S[2] - .1 < t < TILT + .6; k = 1 - ease(t, S[2] - .1, .35) if t < TILT else back(t, TILT, .55)
    PAD.rotation_euler = (0, -ANG * k, 0); FILL.scale = (1, 1, max(.001, k))
    lit = t < S[2] - .05 or t >= LIT; P_ON.hide_render, P_OFF.hide_render = not lit, lit
    for i, o in enumerate(RING):
        o.hide_render = not lit; u = 1 + .12 * math.sin(t * 6) + .5 * bump(t, LIT + .15, .25); o.scale = (u, u, 1)
    for i, f in enumerate((F1, F2, F3, F4)):
        a = FT[i]; b = FT[i + 1] if i < 3 else S[4] - .1
        s = back(t, a, .3) * (1 - ease(t, b - .05, .2)); f.scale = (max(.001, s),) * 3; f.location.z = TOP + .06 if a < t < b + .15 else -60
    ARC.location.z = TOP - .02 if t < OUT + .1 or TILT + .35 < t < S[5] or t > HOME + .55 else -60
    # 表情・ランプ
    bad = max(bump(t, a + .15, .3) for a in NG) > 0; good = any(a < t < a + .5 for a in OK + [T1])
    GF.set(t, S[2] + 1.1 < t < LIT, 1); LR.location.z = 2.25 if bad and vis else -60; LG.location.z = 2.25 if good and vis else -60
    op = max(ease(t, a + .05, .15) * (1 - ease(t, a + 1.0, .2)) for a in OK + [T1]); FLAP.location.z = -1.75 * op
    # 人
    for i, (r, b, f, feet, h) in enumerate(MEN):
        x, = keyed(t, PATH[i]); q, = keyed(t + .08, PATH[i]); w = cl(abs(q - x) / .08 / 1.5)
        on = PATH[i][0][0] < t < PATH[i][-1][0]
        if not on: r.location = h.location = HIDE; continue
        T_ = [T1] if i == 0 else [OK[i - 1]] + (NG if i == 1 else [])
        u = max(ease(t, a - .25, .22) * (1 - ease(t, a + .15, .22)) for a in T_); sad = 0 < i < 4 and S[2] + 1.2 < t < LIT
        kick = -.4 * max(bump(t, a + .28, .22) for a in NG) if i == 1 else 0
        cheer = hop(t, LIT + .15 + i * .1, .4, .3); bz = abs(math.sin(t * 11 + i)) * .14 * w + cheer
        r.location = (x + kick, 1.5, 0); b.location.z = bz; b.rotation_euler = (0, .07 * math.sin(t * 11 + i) * w + kick * .3, 0)
        for j, o in enumerate(feet): o.location.z = .12 + .2 * max(0, math.sin(t * 11 + i + j * math.pi)) * w
        f.set(t, sad, i)
        zt = TOP + .3 + (.95 * math.tan(ANG) * k) + (.55 if FT[0] < t < S[4] - .1 else 0)
        h.location = mix((x + kick + .62, .75, 2.05 + bz + .1 * math.sin(t * 5 + i)), (HX + .95 + kick, .1, zt), u); h.rotation_euler = (0, -ANG * u * k, 0)
    # 冒頭の手：最後と最初で同じ動きになる
    for i, h in enumerate(HANDS):
        tt = t if t < 15 else t - END
        c = .5 + .5 * math.cos(2 * math.pi * (tt / 1.3 - i / 3)); up = 2.9 * (1 - c ** 1.3)
        g = ease(t, OUT - .15, .3) if t < 15 else 1 - ease(t, HOME + .5, .55)
        s = .42 + i * .5; h.location = (HX + s, -.25 + i * .2, TOP + .1 + s * math.tan(ANG) + up + 6 * g) if g < 1 else HIDE
    # 看板
    g = back(t, S[6] - .05, .35); f = ease(t, FALL, .4); SGN.location = (-1.75 - 5 * ease(t, FALL + .15, .55), -1.5, 0) if S[6] - .05 < t < FALL + .75 else HIDE
    SGN.scale = (max(.001, g),) * 3; SG.rotation_euler = (0, -1.3 * f, 0); SF.set(t, True, 4)

run(update, dict(pad=(-.35, 0, 2.4), lamp=(1.45, -.1, 2.4), form=(-.35, 0, 3.2)))
