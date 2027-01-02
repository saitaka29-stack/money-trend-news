"""音のしない電気自動車が、歩く人のうしろにいる。音を出す装置がついて、気づいてもらえるようになる"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from person import *
INK, STEEL, GL = mat("23262E", .5), mat("D5DAE2", .25, .9), mat("BFEAFF", .1, emit=.25, coat=1)
RING = mat("18D4FF", .4, emit=1.6); BT = END / 64
box((70, .2, 50), (0, 34, 12), mat("8FD6FF", 1, emit=.25), bevel=0)
box((60, 90, .3), (0, 10, -.27), mat("8BCF7A", .9), bevel=0); box((7.4, 90, .3), (0, 10, -.15), mat("5B6170", .8), bevel=0)
for q in (-1, 1): box((2.5, 90, .3), (q * 4.95, 10, -.06), mat("E9DFCB", .8), bevel=.04)
# 流れる景色（24mで1周）
PER = 24; SCN = []; LT = []
for j in range(8):
    e = empty(); SCN.append((e, j * 3)); box((.22, 1.5, .02), (0, 0, .012), WHITE, e, 0)
for j, (c, h) in enumerate((("FFB3A7", 5.5), ("FFE0A3", 7), ("B9E3D0", 6), ("C9C2F2", 7.6))):
    for q in (-1, 1):
        e = empty(); SCN.append((e, j * 6 + (3 if q > 0 else 0))); cc = mat((c, "FFD1DC", "A8D8EA", "FFF1C1")[(j + (q > 0)) % 4], .8); hh = h + q * .6
        box((3.6, 4.6, hh), (q * 8.4, 0, hh / 2), cc, e, .08); box((3.9, 4.9, .4), (q * 8.4, 0, hh), mat("FFFFFF", .6), e, .1)
        for z in (1.6, 3.4, 5.2):
            for y in (-1.2, 1.2):
                if z + .6 < hh: box((.1, 1.1, 1.0), (q * 6.58, y, z), GL, e); box((1.0, .1, 1.0), (q * 8.2 + y * .8, -2.32, z), GL, e)
        e2 = empty(); SCN.append((e2, j * 6 + (0 if q > 0 else 3))); LT.append(e2) if q < 0 else 0; cyl(.12, 1.5, (q * 5.7, 0, .75), mat("8A5A3C", .8), e2, v=14)
        for a, b, z, r in ((0, 0, 2.1, .85), (.35, .2, 2.7, .6), (-.35, -.1, 2.65, .6)): ball(r, (q * 5.7 + a, b, z), mat("4FB65B", .8), e2, seg=16)
def car(c, ev=True):
    r = empty(); B = empty(parent=r); M = mat(c, .25, coat=.8)
    box((2.5, 4.4, .95), (0, 0, .88), M, B, .3); box((2.2, 2.5, .5), (0, .35, 1.38), M, B, .2)
    box((1.85, 1.9, .1), (0, .45, 1.64), INK, B, .04)                                        # 座席
    for q in (-1, 1): line([(q * .98, -.75, 1.55), (q * .86, -.5, 2.25)], .06, M, B)
    line([(-.86, -.5, 2.25), (.86, -.5, 2.25)], .06, M, B); g = prism([(-.94, 0), (.94, 0), (.84, .68), (-.84, .68)], .03, (0, -.68, 1.58), GL, B, .0); g.rotation_euler = (-.35, 0, 0); g.hide_render = True
    box((2.56, .25, .24), (0, -2.15, .55), WHITE, B, .08); box((2.56, .25, .24), (0, 2.15, .55), WHITE, B, .08)
    for q in (-1, 1): box((.42, .1, .2), (q * .88, 2.22, .95), mat("E5383B", .3, emit=.4), B, .05)
    f = Face(B, 0, -2.22, 1.02, 2.3); WH = []
    for x in (-1.18, 1.18):
        for y in (-1.35, 1.35):
            e = empty((x, y, .44), r); cyl(.44, .32, (0, 0, 0), INK, e, rot=(0, math.pi / 2, 0), bevel=.08); cyl(.24, .35, (0, 0, 0), STEEL, e, rot=(0, math.pi / 2, 0)); box((.36, .1, .4), (0, 0, 0), WHITE, e, .01); WH.append(e)
    if ev: prism([(.12, .42), (-.2, -.04), (-.02, -.04), (-.12, -.42), (.2, .06), (.02, .06)][::-1], .05, (1.27, .6, .95), mat("FFE03A", .4, emit=.4), B, .0).rotation_euler = (0, 0, math.pi / 2)
    return r, B, f, WH
EV_, EB, EF, EW = car("34D1BF"); GC, GB, GF, GW = car("FF7A3D", False)
DR = Person("FF8FAB", hair="5B3A29", parent=EB); DR2 = Person("3A86FF", hair="2B2320", parent=GB)
for p in (DR, DR2): p.at((0, .25, 1.35), 0, .85)
PED = Person("FFB400", hair="6B4A2F", legs=True); CANE = Person("6C63FF", hair="2B2320", shades=True, legs=True)
ST = empty((.52, -.5, .9), CANE.b); line([(0, 0, .2), (.1, -.45, -.86)], .035, WHITE, ST); line([(.08, -.36, -.66), (.1, -.45, -.86)], .04, mat("E5383B", .4), ST)
SMK = [ball(.3, HIDE, mat("B9BDC6", .9), seg=14) for _ in range(5)]
# 音を出す装置と、広がる音の輪
SP = empty(HIDE); box((.95, .42, .7), (0, 0, 0), mat("FFD23F", .35, coat=.5), SP, .14); SF = Face(SP, 0, -.25, .05, .85); cyl(.2, .3, (0, -.05, .42), INK, SP, bevel=.04)
RG = [line([(math.cos(a * math.pi / 24), 0, math.sin(a * math.pi / 24)) for a in range(49)], .035, RING) for _ in range(5)]
NOTE = []
for k in range(6):
    e = empty(HIDE); m = mat(("FF3D7F", "FFE03A", "18D4FF")[k % 3], .4, emit=.6); ball(.15, (0, 0, 0), m, e, (1.25, .6, .9), 14); line([(.15, 0, .03), (.15, 0, .55)], .035, m, e); line([(.15, 0, .55), (.36, 0, .4)], .045, m, e); NOTE.append(e)
# 国の決まり
PAP = empty(HIDE); box((2.5, .1, 3.1), (0, 0, 0), mat("FFFDF2", .6), PAP, .05); text("国のルール", .36, (0, -.07, 1.15), mat("23262E", .5), PAP); text("静かな車は", .38, (0, -.07, .6), mat("23262E", .5), PAP); text("音を出すこと", .38, (0, -.07, .15), mat("23262E", .5), PAP)
STM = empty(HIDE); line([(.62 * math.cos(a * math.pi / 20), 0, .62 * math.sin(a * math.pi / 20)) for a in range(41)], .05, mat("E5383B", .5), STM); text("義務", .5, (0, -.02, -.02), mat("E5383B", .5), STM)

area((-5, -9, 13), (0, 1, 1), 5, 1900, (1, .95, .86)); area((7, -7, 7), (0, 1, 1), 5, 600, (.86, .94, 1)); area((0, 9, 14), (0, 9, 0), 8, 1100, (1, .97, .9))
bg.inputs[1].default_value = .62
C0 = ((0, 0, 1.55), (0, -8.2, 2.1)); CV = ((1.5, 1.5, 1.0), (-5.6, -14.5, 6.6)); CDR = ((0, 2.4, 2.5), (-1.2, -5.4, 4.2)); CPD = ((0, .8, 1.3), (2.6, -9.6, 2.7))
CC = ((-3.6, .3, 1.5), (-2.4, -9.6, 2.8)); CF = ((0, 1, 2.0), (0, -11.6, 3.2)); CR = ((0, 3.0, .9), (-5.7, -13.0, 7.6)); CH = ((0, 1.5, 1.7), (0, -12.6, 4.2))
SAFE2 = S[2] + D[2] * .41; STAMP = S[4] + D[4] * .76; ATT = S[4] + D[4] * .93; BACKT = S[5] + D[5] * .59; NOTICE = S[5] + .45; HOME = S[6] + D[6] * .55; GAS = S[1] + .2
MOVES = [(S[1] - .2, .8, CV), (S[2] - .2, .6, CDR), (SAFE2, .6, CPD), (S[3] - .15, .7, CC), (S[4] - .15, .7, CF), (S[5] - .1, .8, CR), (S[6] - .1, .7, CH), (HOME, 1.0, C0)]
EVK = [(0, (.75, 3.5, 0)), (S[1] - .1, (.75, 3.5, 0)), (S[1] + .7, (-.0, 2.6, 0)), (S[2] - .1, (0, 2.6, 0)), (S[2] + .4, (0, 3.6, 0)), (SAFE2 + .2, (0, 4.4, 0)), (S[3] - .2, (0, 3.3, 0)), (S[3] + .3, (0, 5.5, 0)), (S[4] - .4, (0, 3.0, 0)), (S[5], (0, 3.0, 0)), (S[5] + .3, (0, 4.2, 0)), (BACKT - .2, (0, 2.0, 0)), (BACKT + .2, (0, 2.0, 0)), (S[6] - .2, (0, 6.0, 0)), (S[6] + .6, (0, 3.6, 0)), (HOME + .1, (0, 3.6, 0)), (HOME + .9, (.75, 3.5, 0)), (END, (.75, 3.5, 0))]
PDK = [(0, (-.95, 0, 0)), (S[1] - .1, (-.95, 0, 0)), (S[1] + .4, (0, -2.6, 0)), (S[2] - .2, (0, -2.6, 0)), (S[2] + .1, (2.6, -3.0, 0)), (SAFE2 - .5, (2.6, -3.0, 0)), (SAFE2 - .1, (0, -.4, 0)), (S[3] - .2, (0, -.4, 0)), (S[3] + .3, (-2.1, 1.1, 0)), (S[4] - .2, (-2.1, 1.1, 0)), (S[4] + .2, (-4.9, 1.5, 0)), (S[5] - .02, (-4.9, 1.5, 0)), (S[5] + .0, (0, -1.9, 0)), (NOTICE + .45, (0, -1.9, 0)), (NOTICE + .95, (-3.1, -.6, 0)), (S[6] - .1, (-3.1, -.6, 0)), (S[6] + .5, (-1.9, -.4, 0)), (HOME, (-1.9, -.4, 0)), (HOME + .7, (-.95, 0, 0)), (END, (-.95, 0, 0))]
# 進んだ距離（ループの最後で景色がぴったり戻る）
def speed(t):
    if S[4] - .2 < t < S[5] - .1: return 0
    if BACKT < t < S[6] - .2: return -2.2
    if S[3] < t <= S[4] - .2: return .0
    return 2.2
DS = [0]
for f in range(T["frames"]): DS.append(DS[-1] + speed(f / FPS) / FPS)
kk = max(1, round(DS[-1] / PER)) * PER / DS[-1]; WK = 2 * math.pi * round(11 * END / (2 * math.pi)) / END
json.dump(dict(bt=BT, gas=GAS, safe=SAFE2, stamp=STAMP, att=ATT, back=BACKT, notice=NOTICE, home=HOME), open(f"{W}/events.json", "w"))

def update(t):
    look(*cams(t, C0, MOVES)); n = min(len(DS) - 1, round(t * FPS)); d = DS[n] * kk; v = speed(t)
    for e, y in SCN: e.location.y = (y + d + 10) % PER - 10 + (PER if (y + d + 10) % PER < 2 else 0)
    for e in LT: e.location.z = -60 if e.location.y < -3 else 0
    x, y, z = keyed(t, EVK); on = t > ATT + .3 and t < END - .25; sing = BT and on
    EV_.location = (x, y, 0); q = .035 * abs(math.sin(math.pi * t / BT)) if sing else .0; EB.location.z = q + hop(t, ATT + .3, .35, .25); EB.rotation_euler = (0, .02 * math.sin(math.pi * t / BT) if sing else 0, 0)
    EF.set(t, sad=S[3] + .8 < t < STAMP, ph=1); DR.set(t, "sleep" if SAFE2 > t > S[2] - .1 or t < S[1] else "smile", 2, [(-.3, -.5, .9), (.3, -.5, .9)], .04 * abs(math.sin(t * 5)), .09 * math.sin(t * 5) if S[2] - .2 < t < SAFE2 + .3 else 0)
    for e in EW + GW: e.rotation_euler = (d / .44, 0, 0)
    gx = keyed(t, [(GAS - .1, (3.0, 11, 0)), (GAS + .8, (3.0, 3.2, 0)), (S[2] - .35, (3.0, 2.4, 0)), (S[2] + .25, (3.0, -9, 0))]); gon = GAS - .2 < t < S[2] + .2
    GC.location = gx if gon else HIDE; GB.location.z = .07 * abs(math.sin(t * 34)); GB.rotation_euler = (0, .03 * math.sin(t * 40), 0); GF.set(t, ph=3); DR2.set(t, "flat", 1, [(-.3, -.5, .9), (.3, -.5, .9)])
    for k, o in enumerate(SMK):
        u = (t * 1.5 + k / 5) % 1; o.location = (gx[0] + .8 + .3 * math.sin(k * 2), gx[1] + 2.5 + 1.8 * u, .5 + 1.1 * u) if gon else HIDE; o.scale = (.4 + 1.1 * u,) * 3
    # 歩く人
    p = keyed(t, PDK); w = 1 if v > 0 or (S[3] < t < S[4]) * 0 else 0; hit = t > NOTICE and t < S[6]
    PED.at(p, 0, 1.15); mood = "smile"
    if S[3] - .1 < t < S[5] - .02: mood = "sad"
    if NOTICE < t < NOTICE + .6: mood = "laugh"
    PED.set(t, "sleep" if t < S[1] - .2 or (SAFE2 < t < S[3] - .2) or t > HOME + .8 else mood, 4, [(-.5, -.25, 1.3), (.5, -.25, 1.3)] if NOTICE < t < NOTICE + .7 else None, .12 * abs(math.sin(t * WK / 2)) * w + hop(t, NOTICE, .4, .6), .06 * math.sin(t * WK / 2) * w, .9 * math.sin(math.pi * cl((t - NOTICE) / .9)) * (1 if t > NOTICE else 0), w)
    # 白い杖の人
    con = S[3] - .4 < t < S[4] + .3; a = ease(t, S[4] - .25, .5); CANE.at((-4.3 - 2.5 * a * 0, -.2, .1) if con or S[5] - .1 < t else HIDE, .1, 1.2)
    if t > S[5] - .1: CANE.at((-4.9, .9 if t < S[6] else 2.2, .1), .3, 1.15)
    if t > HOME + .9 or t < S[1] - .1: CANE.at(HIDE)
    CANE.set(t, "flat" if t < S[4] else "smile", 2, [(-.5, -.25, .65), (.52, -.5, .95)], 0, 0, .55 * math.sin(t * 2.6) if t < S[4] else .3); ST.rotation_euler = (0, .14 * math.sin(t * 6), 0)
    # 決まりの紙とハンコ
    e = back(t, S[4] + .05, .45) * (1 - ease(t, ATT + .1, .35)) if S[4] < t < S[5] else 0
    PAP.location = (0, -1.2, 3.75) if e > .02 else HIDE; PAP.scale = (max(e, .02),) * 3; PAP.rotation_euler = (0, .03 * math.sin(t * 5), 0)
    s = cl((t - STAMP + .18) / .18); STM.location = (.45, -1.36 - 3 * (1 - s), 2.95) if t > STAMP - .18 and e > .02 else HIDE; STM.scale = (max(.02, (1 + 2 * (1 - s)) * min(1, e)),) * 3; STM.rotation_euler = (0, -.22, 0)
    # 装置が飛んできてくっつく
    e = ease(t, ATT - .25, .55); off = ease(t, END - .5, .25) if 0 else 0; br = Vector((x, y - 2.45, .42 + EB.location.z))
    if t > ATT - .3: SP.location = Vector((4.5, -3, 4.5)).lerp(br, e) + Vector((0, 0, 1.0 * math.sin(math.pi * e))); SP.rotation_euler = (0, 6.283 * e, 0)
    else: SP.location = HIDE
    SP.scale = (1 + .1 * abs(math.sin(math.pi * t / BT)) if sing else 1,) * 3; SF.set(t, ph=5)
    if t > HOME + .6: k = 1 - ease(t, HOME + .6, .4); SP.scale = (max(.01, k),) * 3
    rear = BACKT < t < S[6] - .2
    for k, o in enumerate(RG):
        u = (t / (BT * 3) + k / 5) % 1; o.location = (x, y + (2.4 + 2.2 * u if rear else -2.7 - 1.9 * u), .75) if on and t < HOME + .6 else HIDE; o.scale = (.35 + 1.9 * u,) * 3
        o.data.bevel_depth = .05 * (1 - u) + .006
    for k, o in enumerate(NOTE):
        u = (t / (BT * 4) + k / 6) % 1; side = 1 if k % 2 else -1; o.location = (x + side * (1.3 + .8 * u) , y - 1.5, 1.6 + 2.6 * u) if S[6] - .1 < t < HOME + .9 else HIDE; o.rotation_euler = (0, .3 * math.sin(t * 5 + k), 0); o.scale = (1.3 * math.sin(math.pi * min(1, u * 1.15 + .05)) + .01,) * 3

run(update, dict(ev=(0, 1.0, 2.6), gas=(3.0, .6, 2.6), ped=(0, 0, 2.9), cane=(-4.3, -.2, 3.1), drv=(0, 4.0, 4.0), notice=(-1.2, -1, 3.4)))
