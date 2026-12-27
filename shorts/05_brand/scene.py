"""売れ残りの新品バッグが、ベルトコンベアで炎へ。セールの扉は閉ざされ、最後はEUのシャッターが炎を止める。
作業フォルダの名前が _en で終わると英語版の間（ま）になる。実在のブランドのロゴや柄は使わない"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from kit import *
EN = W.rstrip("/").endswith("_en")
def at(i, jp, en): return S[i] + D[i] * (en if EN else jp)
GOLD, WH, DARK, STEEL = mat("FFC83D", .28, .3, coat=.5), mat("FFFFFF", .4, coat=.2), mat("2B2D52", .7), mat("AEB9D2", .3, .4)
TEAL, SKIN = mat("18B7A6", .35, coat=.5), mat("FFCF9E", .5)

# ---------- 小物とキャラ ----------
def bag(m, k=1, face=True, tagged=True):
    r = empty(); prism([(-.88, 0), (.88, 0), (.7, 1.2), (-.7, 1.2)], .62, (0, 0, 0), m, r, .1)
    prism([(-.74, 1.24), (.74, 1.24), (.68, .86), (0, .74), (-.68, .86)], .7, (0, 0, 0), m, r, .05)
    box((.24, .1, .2), (0, -.37, .82), GOLD, r, .04)
    line([(.42 * math.cos(math.pi * i / 14), 0, 1.18 + .55 * math.sin(math.pi * i / 14)) for i in range(15)], .062, m, r)
    for q in (-1, 1): ball(.09, (q * .42, 0, 1.22), GOLD, r, seg=12)
    if tagged:
        line([(.42, -.1, 1.5), (.78, -.42, 1.16)], .014, WH, r); t = box((.34, .04, .46), (.8, -.44, .94), WH, r, .03); t.rotation_euler = (0, .2, 0); ball(.05, (.77, -.47, 1.08), GOLD, r, (1, .5, 1), 10)
    return r, (Face(r, 0, -.35, .5, 1.0) if face else None)
def perfume(m):
    r = empty(); box((.8, .5, .85), (0, 0, .43), m, r, .1); cyl(.13, .2, (0, 0, .95), GOLD, r); box((.34, .34, .3), (0, 0, 1.15), GOLD, r, .05); return r, Face(r, 0, -.27, .5, .85)
def hatbox(m):
    r = empty(); cyl(.52, .7, (0, 0, .35), m, r, .05); cyl(.56, .2, (0, 0, .78), WH, r, .05); cyl(.16, .1, (0, 0, .92), GOLD, r, .04); return r, Face(r, 0, -.53, .42, .85)
def person(cloth, hair, hat=False):
    r = empty(); ball(.44, (0, 0, .56), mat(cloth, .5), r, (1, .85, 1.15)); ball(.42, (0, 0, 1.3), SKIN, r); ball(.45, (0, .07, 1.4), mat(hair, .6), r, (1, .97, .92))
    for q in (-1, 1): ball(.15, (q * .19, -.05, .08), EYE, r, (1, 1.4, .7)); ball(.13, (q * .46, -.12, .66), SKIN, r)
    if hat:
        cyl(.5, .07, (0, 0, 1.64), EYE, r); cyl(.33, .55, (0, 0, 1.92), EYE, r, .04); cyl(.34, .12, (0, 0, 1.74), GOLD, r)
        for q in (-1, 1): ball(.11, (q * .1, -.42, 1.17), mat(hair, .6), r, (1.3, .5, .55), 12)
    return r, Face(r, 0, -.38, 1.27, .95)
def flame(r, h, m, parent=None):
    o = ball(1, (0, 0, 0), m, parent, seg=20)
    for v in o.data.vertices:
        z = v.co.z
        if z > 0: q = (1 - z) ** .55 / max(.001, math.sqrt(1 - z * z)) if z < .999 else 0; v.co.x *= q; v.co.y *= q; v.co.z = z * h / r
    o.scale = (r,) * 3; return o
def star(r, loc, m, parent=None):
    return prism([((r if i % 2 == 0 else r * .5) * math.sin(math.pi * i / 5), (r if i % 2 == 0 else r * .5) * math.cos(math.pi * i / 5)) for i in range(10)], .1, loc, m, parent, .02)
def shield():
    r = empty(); P = [(-.9, 1.9), (-.45, 1.78), (0, 2.0), (.45, 1.78), (.9, 1.9), (.88, .95), (.55, .35), (0, 0), (-.55, .35), (-.88, .95)]
    prism(P, .2, (0, 0, 0), GOLD, r, .07); prism([(x * .84, .16 + z * .84) for x, z in P], .3, (0, 0, 0), mat("4B5BE0", .35, coat=.5), r, .05)
    prism([(-.42, 0), (.42, 0), (.5, .5), (.22, .26), (0, .6), (-.22, .26), (-.5, .5)], .4, (0, 0, .82), GOLD, r, .04); return r

# ---------- A：炎とベルトコンベア ----------
box((40, 40, .3), (0, 6, -.15), mat("4A4E86", .6, coat=.15), bevel=0); box((30, .3, 16), (0, 10.6, 8), mat("353866", .8), bevel=0)
FW, FY = mat("6B7096", .5, coat=.2), 8.4
for x in (-4.0, 4.0): box((2.6, 2.4, 7.6), (x, FY + .9, 3.8), FW, bevel=.15)
box((10.9, 2.5, 2.4), (0, FY + .8, 7.5), FW, bevel=.15); box((5.6, .3, 6), (0, FY + 1.9, 3.4), mat("5A1A1A", .8, emit=.5), bevel=0)
for x in (-2.72, 2.72): box((.25, .3, 6.3), (x, FY - .32, 3.2), GOLD, bevel=.06)
box((5.7, .3, .25), (0, FY - .32, 6.36), GOLD, bevel=.06); cyl(.7, 3, (3.2, FY + 1.2, 9.6), FW, bevel=.1)
OUT, MID, HOTY = mat("FF5A1F", .6, emit=1.0), mat("FF9A1F", .6, emit=1.15), mat("FFE14D", .6, emit=1.25)
FIRE = []
for i, (x, y, r, h) in enumerate([(-1.9, .9, .85, 3.0), (1.9, .9, .85, 3.2), (-1.0, .7, .95, 4.0), (1.05, .7, .95, 3.8), (0, .5, 1.15, 4.9)]):
    e = empty((x, FY + y, 1.55)); flame(r, h, OUT, e); flame(r * .72, h * .66, MID, e).location = (0, -.42 * r, -.12); q = flame(r * .45, h * .38, HOTY, e); q.location = (0, -.8 * r, -.2); FIRE.append(e)
FF = Face(FIRE[4], 0, -1.32, .75, 1.9, cheeks=False)
SPARK = [ball(.07, (0, 0, 0), HOTY, seg=8) for _ in range(16)]
FLIGHT = bpy.data.lights.new("f", "AREA"); FLIGHT.size = 4; FLIGHT.color = (1, .5, .2)
_o = bpy.data.objects.new("f", FLIGHT); sc.collection.objects.link(_o); _o.location = (0, FY - .4, 4); _o.rotation_euler = (Vector((0, 0, 1)) - Vector((0, FY, 4))).to_track_quat("-Z", "Y").to_euler()
box((2.7, 11.4, .34), (0, 3.6, .72), DARK, bevel=.08)
for x in (-1.42, 1.42):
    box((.2, 11.4, .5), (x, 3.6, .78), mat("FF7A45", .4, coat=.3), bevel=.06)
    for y in (-1.6, 1.6, 4.8, 7.6): box((.24, .24, .7), (x, y, .3), STEEL)
SLAT = [box((2.55, .12, .05), (0, 0, .9), mat("5E6399", .5), bevel=.01) for _ in range(14)]
SHUT = empty(); BLUE = mat("2F57D9", .4, coat=.3)
for i in range(11): box((5.3, .2, .54), (0, 0, .28 + i * .55), BLUE, SHUT, .06)
for i in range(12): star(.27, (1.55 * math.sin(math.pi * i / 6), -.16, 3.5 + 1.55 * math.cos(math.pi * i / 6)), GOLD, SHUT)
HERO, HF = bag(TEAL)
KINDS = [bag(mat("FF6FA3", .4, coat=.4)), perfume(mat("B79CFF", .25, coat=.6)), hatbox(mat("FF5A5F", .4)), bag(mat("FFD166", .4, coat=.4)), perfume(mat("7BDFF2", .25, coat=.6)), bag(mat("8E7CFF", .4, coat=.4)), hatbox(mat("35C98F", .4))]
CROWD = [person(c, h) + (x, y) for c, h, x, y in (("FF8A3D", "3B2A20", -2.35, 1.2), ("7BC950", "6B4226", 2.35, 1.4), ("FF6FA3", "20222E", -2.4, 3.3), ("4DB8FF", "8A5A2B", 2.4, 3.5))]
BUB = []
for i in range(4): e = empty(); ball(.36, (0, 0, 0), WH, e, (1, .5, 1)); text("!", .62, (0, -.2, .0), mat("FF3B3B", .4, emit=.5), e); BUB.append(e)
SH = shield()

# ---------- B：閉ざされたセールの扉 ----------
BX = 25
box((16, 14, .3), (BX, 1, -.15), mat("FFB9A3", .7), bevel=0); box((16, .3, 16), (BX, 4, 7), mat("FFE1C9", .8), bevel=0)
box((3.4, .3, 4.3), (BX, 3.75, 2.15), WH, bevel=.12); box((2.7, .1, 3.7), (BX, 3.62, 1.9), mat("FFF3B0", .5, emit=.6), bevel=.02)
box((3.8, .4, 1.25), (BX, 3.6, 5.1), mat("FF3B4E", .35, coat=.4), bevel=.15); text("SALE", 1.15, (BX, 3.38, 5.08), WHITE)
for i in range(9): box((.44, .7, .16), (BX - 1.76 + i * .44, 3.3, 4.35), WH if i % 2 else mat("FF3B4E", .35, coat=.4), bevel=.03)
DOOR = empty((BX, 3.5, 0)); box((2.7, .14, 3.7), (0, 0, 1.9), mat("5B5F97", .4, coat=.3), DOOR)
for i in range(6): box((2.5, .2, .1), (0, 0, .45 + i * .6), STEEL, DOOR)
GENT, GF = person("22253D", "6B6B78", True); SH2 = shield()

# ---------- C：安く出回ると ----------
CX = 50
box((16, 14, .3), (CX, 1, -.15), mat("A9C8FF", .7), bevel=0); box((16, .3, 16), (CX, 4, 7), mat("D9E6FF", .8), bevel=0)
PED = empty(); cyl(1.15, 3, (0, 0, -1.5), WH, PED, .08); cyl(1.2, .14, (0, 0, -.12), GOLD, PED, .04)
HB, HBF = bag(TEAL); CL = [bag(TEAL, tagged=False) for _ in range(6)]; CPOS = [(-1.75, 1.7), (1.75, 1.7), (-1.0, 2.5), (1.0, 2.5), (-1.95, .75), (1.95, .75)]
FANS = [person(c, h) + (x,) for c, h, x in (("E0457B", "3B2A20", -1.35), ("F2A33A", "20222E", 0), ("3FA66B", "8A5A2B", 1.35))]

for x in (0, BX, CX):
    area((x - 5, -8, 12), (x, 2, 2), 5, 1250, (1, .95, .9)); area((x + 6, -6, 8), (x, 3, 2), 4, 550, (.85, .92, 1))

# ---------- 時間割 ----------
A1 = S[1] - .1; B0 = S[2] - .12; SLAM = S[2] + D[2] * .5; GUARD = S[3] + .1; C1 = S[4] - .12; CHEAP = S[4] + .2; LEAVE = at(4, .42, .45); A5 = S[5] - .12
STOP = at(5, .21, .2); LAW = at(5, .42, .43); SHUTT = LAW + .7; S6 = S[6] - .05; SAFE = at(6, .06, .05); NEW = at(6, .5, .5)
json.dump(dict(a1=A1, b0=B0, slam=SLAM, guard=GUARD, c1=C1, cheap=CHEAP, leave=LEAVE, a5=A5, stop=STOP, law=LAW, shutt=SHUTT, s6=S6, safe=SAFE, new=NEW), open(f"{W}/events.json", "w"))
C0 = ((0, 1.5, 2.75), (0, -7.9, 3.5)); CW = ((0, 4.2, 2.6), (2.6, -9.6, 7.8)); CF = ((0, 4.4, 2.9), (-.6, -9.6, 5.6))
CB = ((BX, 2.5, 2.7), (BX - .4, -10.2, 3.7)); CB2 = ((BX, 2.2, 2.2), (BX, -7.6, 3.2)); CC = ((CX, 1, 2.0), (CX, -10.0, 4.2))
def belt(t):
    """ベルトが進んだ距離"""
    v = 0
    if t < B0: return .62 * min(t, A1) + 1.9 * max(0, t - A1)
    return 1.1 * min(max(0, t - A5), STOP - A5 + .15)

def update(t):
    if t < B0: look(*cams(t, C0, [(A1, .9, CW)]))
    elif t < C1: look(*cams(t, CB, [(GUARD - .1, .8, CB2)]))
    elif t < A5: look(*CC)
    else: look(*cams(t, CF, [(LAW + .2, S6 - LAW - .5, ((0, 4.4, 3.0), (.5, -7.9, 4.6))), (S6 - .1, 1.0, C0)]))
    off = belt(t)
    for i, o in enumerate(SLAT): o.location.y = -1.9 + (i * .8 + off) % 11
    # 炎
    k = 1 - ease(t, LAW + .15, .7) if t > A5 else 1
    big = 1 + .12 * ease(t, A1 + .4, .5) if t < B0 else 1
    for i, e in enumerate(FIRE):
        s = max(.001, k); w = 1 + .1 * math.sin(t * 9 + i * 1.9); e.scale = (s * big * (2 - w), s * big, s * big * w); e.rotation_euler = (0, .07 * math.sin(t * 6 + i), 0)
    FF.set(t, sad=t > STOP and t > A5, ph=1); FLIGHT.energy = 500 * k * (1 + .12 * math.sin(t * 13))
    for i, o in enumerate(SPARK):
        u = (t * .55 + i / 16) % 1; o.location = (2.2 * math.sin(i * 2.4 + u), FY - .6 - 1.2 * u, 1.5 + 5.5 * u) if k > .5 else HIDE; o.scale = (1.4 - u,) * 3
    SHUT.location = (0, FY - .25, .02 + 6.6 * (1 - ease(t, LAW, .7) if t > A5 else 1) + hop(t, SHUTT, .2, .12))
    if t < LAW: SHUT.location = HIDE
    # 主役のバッグ
    sh = .03 * math.sin(t * 45); rot = 0; sad = True
    if t < B0: b = Vector((sh, off - .25 if t < A1 else 9, .93)); b.y = off - .25; hs = 1.15
    elif t < C1: 
        u = t - B0; x = BX - 2.0 + 1.75 * ease(t, B0, .7); b = Vector((x, 1.7, hop(t, B0, .35, .4) + hop(t, B0 + .35, .35, .4) + hop(t, SLAM + .02, .35, .35))); hs = 1.15; sad = t > SLAM
        b.x -= .75 * ease(t, GUARD - .05, .5); rot = -.12 * math.sin(math.pi * cl((t - SLAM) / .4))
    elif t < A5: b = Vector(HIDE); hs = 1
    else:
        y = 1.2 + off; g = ease(t, S6, .7); b = Vector((sh * (t < STOP), y * (1 - g) - .25 * g, .93 + .9 * math.sin(math.pi * g))); hs = 1.15; sad = t < SHUTT
        if t > SHUTT: b.z += (hop(t, SHUTT + .3, .4, .35) + hop(t, SHUTT + .8, .4, .3) + hop(t, SHUTT + 2.0, .4, .35) + hop(t, SHUTT + 2.5, .4, .3) + hop(t, NEW, .4, .25))
    HERO.location = b; HERO.rotation_euler = (0, rot + (.05 * math.sin(t * 38) if sad and not B0 < t < C1 and t < (STOP if t > A5 else 99) else 0), 0); HERO.scale = (hs,) * 3; HF.set(t, sad=sad)
    # 流れていく商品
    for i, (o, f) in enumerate(KINDS):
        if A1 - .02 < t < B0:
            y = (off - .62 * A1) - 1.9 * .15 - 1.1 - i * 1.75; y = y if y < 9 else HIDE[1]; kk = i % 7
            x = (-.35 if i % 2 else .35); yy = y + 0
            n = 7 * 1.75; yy = y if y < 8.6 else y - n - .0
            o.location = (x, yy, .93) if -9 < yy < 8.6 else HIDE; o.scale = (.8 * (1 - .9 * cl((yy - 7.9) / .7)),) * 3; o.rotation_euler = (0, .06 * math.sin(t * 30 + i), 0); f.set(t, sad=True, ph=i)
        elif t > S6:
            g = back(t, SAFE + .5 + i * .07, .35) if t > SAFE + .5 + i * .07 else .001; q = -1 if i % 2 else 1
            o.location = (q * (2.0 + .28 * (i // 2)), .75 + (i // 2) * 1.35, .02 + hop(t, NEW + .1 + i * .08, .4, .3) + hop(t, NEW + .9 + i * .08, .4, .3)); o.scale = (.8 * max(.001, g),) * 3; o.rotation_euler = (0, 0, 0); f.set(t, ph=i)
        elif t > A5: 
            y = 3.3 + i * 1.0 + off; o.location = (.35 if i % 2 else -.35, y, .93) if i < 4 and y < 8.4 else HIDE; o.scale = (.75,) * 3; f.set(t, sad=t < SHUTT, ph=i); o.rotation_euler = (0, 0, 0)
        else: o.location = HIDE
    # 批判する人たち
    for i, (o, f, x, y) in enumerate(CROWD):
        on = A5 < t < S6 + .9; a = A5 + .15 + i * .1; g = ease(t, a, .35); o.location = (x + (1 - g) * (2.5 if x > 0 else -2.5) , y, abs(math.sin(t * 9 + i)) * .3 * (t < STOP + .3) + (abs(math.sin((t - SHUTT) * 5.5 + i)) * .32 if t > SHUTT else 0)) if on else HIDE
        if t > S6: o.location.x += (1 if x > 0 else -1) * 3 * ease(t, S6, .8)
        f.set(t, sad=t < SHUTT, ph=i); o.rotation_euler = (0, 0, 0)
        u = back(t, a + .35, .25) if t > a + .35 else 0
        BUB[i].location = (x * .93, y - .1, 2.35 + .12 * math.sin(t * 12 + i)) if u > 0 and A5 < t < LAW else HIDE; BUB[i].scale = (max(.001, u),) * 3
    # 盾
    g = back(t, SAFE, .4) if t > SAFE else .001; SH.location = (0, .95, 2.05 + .05 * math.sin(t * 3)) if t > SAFE else HIDE; SH.scale = (1.35 * max(.001, g), 1.1, 1.35 * max(.001, g))
    # B
    DOOR.location.z = 4.1 * (1 - ease(t, SLAM - .1, .16)) + hop(t, SLAM + .06, .15, .12)
    if DOOR.location.z > 3.9: DOOR.location.z = -60
    g = ease(t, GUARD, .45); GENT.location = (BX + 3.3 - 2.3 * g, 1.5, hop(t, GUARD, .22, .2) + hop(t, GUARD + .22, .22, .2) + hop(t, GUARD + 1.0, .4, .25)) if B0 < t < C1 else HIDE; GENT.scale = (1.3,) * 3; GF.set(t, ph=2)
    a = GUARD + .4; g = back(t, a, .35) if t > a else .001; SH2.location = (BX + .1, 2.6, 1.5) if a < t < C1 else HIDE; SH2.scale = (1.35 * max(g, .001), 1.2, 1.35 * max(g, .001))
    # C
    sink = 1.5 * ease(t, CHEAP + .25, max(.8, LEAVE - CHEAP + .3)); PED.location = (CX, 1.7, 2.1 - sink)
    HB.location = (CX, 1.7, 2.1 - sink); HB.scale = (1.1,) * 3; HBF.set(t, sad=t > LEAVE - .2)
    for i, ((o, f), (x, y)) in enumerate(zip(CL, CPOS)):
        a = CHEAP + .1 + i * .13; g = back(t, a, .25) if t > a else .001; o.location = (CX + x, y + .3, hop(t, a, .35, .4)); o.scale = (.72 * max(.001, g),) * 3; f.set(t, ph=i, sad=t > LEAVE + .3)
    for i, (o, f, x) in enumerate(FANS):
        a = LEAVE + .1 + i * .28; g = ease(t, a, .7); q = -1 if i == 0 else 1
        o.location = (CX + x + q * 4.2 * g, -1.0 - .3 * (i == 1), abs(math.sin(t * 8 + i)) * (.12 if t < LEAVE else .1)); o.rotation_euler = (0, 0, q * .9 * ease(t, a, .2)); f.set(t, ph=i, sad=t > a - .15); o.scale = (1.05,) * 3

run(update, dict(hero=(0, -.2, 3.1), price=(CX, 1.4, 4.2), fire=(0, FY, 5), door=(BX, 3.3, 2.4), shut=(0, FY - .5, 3.5)))
