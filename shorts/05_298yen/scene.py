"""深夜のスーパー。298円の値札が目を開け、買い物かごが懐中電灯で謎を追う。場面の切り替えは停電でつなぐ"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from kit import *

bg.inputs[0].default_value = (.16, .26, .6, 1); bg.inputs[1].default_value = .1
CARD, BAND, NUM = mat("FFF3CF", .5, emit=.18), mat("FFD21F", .5, emit=.2), mat("D8101C", .45, emit=.25)
STEEL, SHELF, BLACK = mat("7F8BA6", .35, .6), mat("9AA7C4", .6), mat("05060C", .9)

# 通路
box((30, 80, .3), (0, 30, -.15), mat("4C5F8A", .16, coat=.6), bevel=0)
for j in range(26): box((30, .04, .02), (0, j * 2.2 - 8, .006), mat("2E3C60", .4), bevel=0)
COL = [mat(c, .5) for c in ("C94B5B", "D9A13B", "3FA796", "4A78C9", "8A5AC2", "D97BA0", "79B35A", "D9743B")]
for q in (-1, 1):
    box((.2, 60, 6), (q * 4.6, 24, 3), mat("5A688C", .8), bevel=0)
    for z in (.3, 1.7, 3.1, 4.5):
        box((1.3, 60, .12), (q * 3.95, 24, z), SHELF, bevel=.02); box((.06, 60, .2), (q * 3.28, 24, z), mat("E8D9A0", .6), bevel=0)
        for j in range(32):                                          # 缶・果物・箱を交互に並べる
            m = COL[(j * 5 + int(z * 3) + (q > 0) * 3) % 8]; y = -5.6 + j * 1.35; k = (j // 2 + int(z * 2)) % 3; x = q * 3.7
            if k == 0: cyl(.36, .85, (x, y, z + .5), m, v=18); cyl(.375, .34, (x, y, z + .5), mat("E9E4D6", .5), v=18, bevel=0)
            elif k == 1: [ball(.3, (x + dx, y + dy, z + .34 + dz), m, seg=14) for dx, dy, dz in ((-q * .25, -.3, 0), (-q * .25, .3, 0), (-q * .1, 0, .42))]
            else: box((.6, .95, .62), (x, y, z + .38), m, bevel=.08); ball(.2, (x - q * .3, y, z + .4), mat("E9E4D6", .5), scale=(.3, 1, 1), seg=12)
SIGN = empty((0, 13, 6.1)); box((4.2, .15, 1.5), (0, 0, 0), mat("D8101C", .5, emit=.35), SIGN, .06); text("夜の特売", .92, (0, -.1, 0), mat("FFE65C", .5, emit=.8), SIGN)
box((12, .3, 9), (0, 42, 4), mat("1A2342", .9), bevel=0)
TUBE = [box((1.5, 3.4, .12), (0, 6 + 8 * i, 7.4), mat("BFD8FF", .5, emit=(.5, 1.6, .9, 1.4)[i]), bevel=.03) for i in range(4)]

def card(s, w=2.5, h=1.95, face=True, k=1):
    r = empty(); b = empty((0, 0, 0), r)
    box((w, .16, h), (0, 0, 0), CARD, b, .09); box((w * .9, .06, .2), (0, -.08, h * .37), BAND, b, .02)
    text(s, .92 * k, (0, -.1, .22 * h - .02 if face else 0), NUM, b); f = Face(b, 0, -.09, -h * .22, 1.35 * k) if face else None
    return r, b, f
def stand(z): r = empty(); cyl(.07, z, (0, .05, z / 2), STEEL, r); cyl(.55, .1, (0, .05, .05), STEEL, r, bevel=.03); return r
T298, T498, T980, T300 = card("298円"), card("498円"), card("980円"), card("300円"); ST = [stand(1.6) for _ in range(3)]

def basket():
    r = empty(); b = empty(parent=r); o = mat("FF5B34", .4, coat=.4); d = mat("C93A1C", .5)
    prism([(-.62, 0), (.62, 0), (.82, .95), (-.82, .95)], .1, (0, -.5, 0), o, b, .04); prism([(-.62, 0), (.62, 0), (.82, .95), (-.82, .95)], .1, (0, .5, 0), o, b, .04)
    for q in (-1, 1): box((.1, 1.05, 1.0), (q * .73, 0, .48), o, b, .03).rotation_euler = (0, q * .2, 0)
    box((1.3, 1.0, .1), (0, 0, .06), d, b); box((1.74, .16, .13), (0, -.53, .95), d, b); box((1.74, .16, .13), (0, .53, .95), d, b)
    for q in (-1, 1): box((.14, 1.15, .13), (q * .83, 0, .95), d, b)
    line([(.83 * math.cos(math.pi * i / 16), 0, .98 + .75 * math.sin(math.pi * i / 16)) for i in range(17)], .055, STEEL, b)
    f = Face(b, 0, -.57, .5, 1.25); ft = [ball(.15, (x * .32, -.12, -.08), d, r, (1, 1.4, .7)) for x in (-1, 1)]
    return r, b, f, ft
BK = basket()
TOR = empty((.95, -.6, .55), BK[1]); cyl(.12, .5, (0, 0, 0), mat("2B3550", .4), TOR, rot=(math.pi / 2, 0, 0)); cyl(.19, .16, (0, -.3, 0), mat("FFF2B0", .3, emit=2.5), TOR, rot=(math.pi / 2, 0, 0))

# 消えた2円（1円玉のおばけ）
def coin():
    r = empty(); m = mat("DDE6F2", .3, .3, emit=.5); cyl(.55, .16, (0, 0, 0), m, r, rot=(math.pi / 2, 0, 0), v=48, bevel=.05); cyl(.45, .03, (0, -.085, 0), mat("B9C6DA", .4, emit=.3), r, rot=(math.pi / 2, 0, 0), v=48)
    text("1", .42, (0, -.12, .2), mat("6F7F9C", .5), r); f = Face(r, 0, -.1, -.14, .78)
    for i in range(3): ball(.17 - .03 * i, (.05 * (i % 2 * 2 - 1), 0, -.62 - i * .22), m, r)
    return r, f
CO = [coin(), coin()]
# 値札を書きかえる影
MANS = empty(); ball(1.0, (0, 0, 1.4), BLACK, MANS, (1, .7, 1.5)); ball(.72, (0, 0, 3.2), BLACK, MANS); cyl(.76, .3, (0, 0, 3.72), BLACK, MANS); box((1.0, .8, .08), (0, -.5, 3.6), BLACK, MANS)
SEYE = [ball(.11, (q * .27, -.68, 3.25), mat("FFE65C", .5, emit=4), MANS, (1.3, .4, .6)) for q in (-1, 1)]
line([(-.2 + .11 * i, -.66, 2.92 - .1 * math.sin(math.pi * i / 4)) for i in range(5)], .035, mat("FFE65C", .5, emit=4), MANS)
ARM = empty((0, -.3, 2.1), MANS); line([(-.6, 0, 0), (-1.2, -.5, -.1), (-1.7, -.9, -.2)], .2, BLACK, ARM); ball(.28, (-1.75, -.95, -.2), BLACK, ARM)
PUFF = [ball(.55 + .2 * (i % 3), (0, 0, 0), mat("C9D3EA", 1, emit=.12), seg=20) for i in range(14)]
# 巨大な「2」と、影に沈む「98」
BIG = empty(); text("2", 6.2, (0, 0, 0), mat("FF1F2D", .4, emit=.9), BIG); [setattr(o.data, "extrude", .25) for o in BIG.children]
b2 = Face(BIG, -.05, -.42, 1.32, 1.9, ink=mat("FFF6D8", .3, emit=1), cheeks=False)
SML = empty(); text("98", 2.3, (0, 0, 0), mat("8C4A5C", .7, emit=.12), SML)
STREAK = [box((.03, 1.6, .03), (0, 0, 0), mat("FF6A6A", .5, emit=1.4), bevel=0) for _ in range(14)]
# ドルの服
def shirt(c):
    r = empty(); p = [(-.55, 0), (.55, 0), (.55, 1.05), (.8, .85), (1.08, 1.2), (.55, 1.72), (.25, 1.72), (0, 1.55), (-.25, 1.72), (-.55, 1.72), (-1.08, 1.2), (-.8, .85), (-.55, 1.05)]
    prism(p, .34, (0, 0, 0), mat(c, .75, emit=.05), r, .07); return r, Face(r, 0, -.2, .85, 1.1)
SA, SB = shirt("5E7FC2"), shirt("5E7FC2"); PA, PB = card("44ドル", 2.3, .95, False, .8), card("49ドル", 2.3, .95, False, .8)
POD = [cyl(1.15, .7, (0, 0, 0), mat("33426B", .4, coat=.4), v=48, bevel=.06) for _ in range(2)]
def mini(c):
    r = empty(); m = mat(c, .5, coat=.2); box((.72, .56, .42), (0, 0, .22), m, r, .08); f = Face(r, 0, -.3, .24, .75)
    line([(.33 * math.cos(math.pi * i / 10), 0, .42 + .3 * math.sin(math.pi * i / 10)) for i in range(11)], .035, STEEL, r); return r, f
FANS = [mini(("FF5B34", "FFB02E", "57C785", "4AA3FF", "C77DFF", "FF7FAE")[i % 6]) for i in range(8)]
# かごの中身
LOAD = empty(); goods = []
for i, (x, y, z, c) in enumerate(((-.42, .1, .95, "D9A13B"), (.05, .2, 1.1, "3FA796"), (.45, .1, .95, "8A5AC2"), (-.2, -.2, .85, "D97BA0"), (.3, -.2, .85, "4A78C9"))):
    e = empty((x, y, z), LOAD); goods.append(e); e.rotation_euler = (0, .25 * math.sin(i * 2.3), .2 * math.sin(i)); (cyl(.2, .95, (0, 0, 0), mat(c, .5), e) if i % 2 else box((.42, .36, 1.0), (0, 0, 0), mat(c, .5), e, .06))
MT = []
for i, (x, y, z) in enumerate(((-.5, -.55, 1.33), (0, -.6, 1.66), (.5, -.62, 1.31))):
    r, b, f = card("298円", 1.5, 1.15, True, .58); r.scale = (.62,) * 3; r.parent = LOAD; r.location = (x, y, z); r.rotation_euler = (0, .2 * (i - 1), 0); MT.append(f)

def spot(col, ang, size=.4):
    l = bpy.data.lights.new("s", "SPOT"); l.color = col; l.spot_size = ang; l.spot_blend = .5; l.shadow_soft_size = size; o = bpy.data.objects.new("s", l); sc.collection.objects.link(o); return o
def aim(o, a, b, e): o.location = a; o.rotation_euler = (Vector(b) - Vector(a)).to_track_quat("-Z", "Y").to_euler(); o.data.energy = e
L3 = [spot((1, .93, .75), .62) for _ in range(3)]; TL = spot((1, .9, .6), .7, .1); RL = spot((1, .15, .15), 1.2, .8)
area((0, 9, 8), (0, 0, 1.5), 4, 520, (.45, .62, 1)); area((-3, -9, 7), (0, 0, 1), 5, 230, (.5, .62, 1)); FULL = bpy.data.lights.new("f", "AREA"); FULL.size = 6; FULL.color = (.95, .97, 1); fo = bpy.data.objects.new("f", FULL); sc.collection.objects.link(fo); fo.location = (0, -5, 9); fo.rotation_euler = (.5, 0, 0)

d = D; C1, C3, C4, C5, C6 = [S[i] - .16 for i in (1, 3, 4, 5, 6)]
SHOW = [S[1] + .05, S[1] + d[1] * .25, S[1] + d[1] * .48]; SW = S[3] + d[3] * .5; RISE = S[4] + .1; HORA = S[6] + d[6] * .45; GRIN = S[6] + d[6] * .81
WIN = S[5] + d[5] * .72
json.dump(dict(cuts=[C1, C3, C4, C5, C6], show=SHOW, sw=SW, rise=RISE, hora=HORA, grin=GRIN, win=WIN, open=.35), open(f"{W}/events.json", "w"))
ZC = 2.45
def update(t):
    for o in (T298, T498, T980, T300, SA, SB, PA, PB, BK): o[0].location = HIDE; o[0].scale = (1, 1, 1); o[0].rotation_euler = (0, 0, 0)
    for o in ST + POD + PUFF + STREAK + [MANS, BIG, SML, LOAD] + [c[0] for c in CO] + [m[0] for m in FANS]: o.location = HIDE
    for l in L3 + [TL, RL]: l.data.energy = 0
    FULL.energy = 0; shake = .025 * math.sin(t * 40); r, b, f, ft = BK; b.rotation_euler = (0, 0, 0); b.location = (0, 0, 0); TOR.rotation_euler = (0, 0, 0)
    for o in goods: o.rotation_euler.x = 0
    for i, o in enumerate(TUBE): o.scale = (1, 1, 1)
    def put(c, x, z=ZC, i=0, e=900, sad=False, y=0):
        c[0].location = (x, y, z); ST[i].location = (x, y, 0); ST[i].scale = (1, 1, (z - .7) / 1.6); aim(L3[i], (x * .6, y - 6.5, 6.5), (x, y, z - .3), e)
        if c[2]: c[2].set(t, sad, i)
        c[1].rotation_euler = (0, .035 * math.sin(t * 2.2 + i), 0)
    def lamp(tx): aim(TL, (r.location.x + .9, r.location.y - .8, r.location.z + .6), tx, 260)
    def bask(x, y, rz=0, sad=True, z=.12, k=1):
        r.location = (x, y, z); r.scale = (k,) * 3; f.set(t, sad, 2); b.rotation_euler = (0, shake if sad else .05 * math.sin(t * 6), rz)
    if t < C1:                                                             # 値札が目を開ける → かごが後ずさり
        e = ease(t, 1.6, 1.2); look(mix((0, 0, 2.3), (0, 0, 1.9), e), mix((0, -7.2 + .25 * t, 2.7), (0, -12.6, 3.6), e))
        put(T298, 0, e=1000); T298[1].rotation_euler = (0, .03 * math.sin(t * 2), 0); q = ease(t, .35, .35)
        for o in T298[2].eyes: o.scale.z *= .1 + .9 * q
        x = keyed(t, [(1.7, (3.0, -3.6)), (2.9, (1.35, -3.2))]); 
        if t > 1.5: bask(x[0], x[1], .35 if t < 2.9 else .15); b.location.z = abs(math.sin(t * 9)) * .12 * (t < 2.9); lamp((0, 0, 2.3))
    elif t < C3:                                                           # 3枚の値札 → 2円のおばけ
        e = ease(t, S[2] - .2, .7); look(mix((0, 0, 2.5), (0, 0, 3.0), e), mix((0, -14.2, 3.6), (0, -13.6, 2.4), e))
        for i, (c, x, z) in enumerate(((T298, -2.05, 1.9), (T498, 0, 3.55), (T980, 2.05, 1.9))):
            on = t > SHOW[i]; put(c, x, z, i, 1000 if on else 0); c[0].scale = (.82 * (1 + .12 * math.sin(math.pi * cl((t - SHOW[i]) / .3))),) * 3
            if t < SHOW[i]:
                for o in c[2].eyes: o.scale.z = .1
        bask(0, -3.4, .4 * math.sin(t * 1.5), z=.12 + hop(t, SHOW[2] + .9, .35, .35)); lamp((1.6 * math.sin(t * 1.5), 0, 2.4))
        for i, (c, cf) in enumerate(CO):
            u = t - (S[2] - .25) - i * .25
            if u > 0: c.location = ((-1 + 2 * i) * (.5 + .35 * u) + .25 * math.sin(u * 4 + i), -2.6 + 1.0 * u, 1.6 + 1.25 * u); c.rotation_euler = (0, .25 * math.sin(u * 5 + i), .3 * math.sin(u * 3)); cf.set(t, True, i)
    elif t < C4:                                                           # 影が300円を298円に書きかえる
        look((0, 0, 2.4), (.2, -11.6 + .5 * (t - C3), 2.9)); a = t < SW; c = T300 if a else T298; put(c, -.35, 2.3, 0, 1000, sad=a)
        k = 1.2 if a else 1.2 * (1 + .2 * math.sin(math.pi * cl((t - SW) / .35))); c[0].scale = (k,) * 3
        up = ease(t, C3 + .1, .8); MANS.location = (1.55, 1.7, -3.2 + 4.0 * up); ARM.rotation_euler = (0, .25 * math.sin(t * 13) * (abs(t - SW) < .6), 0); MANS.rotation_euler = (0, .03 * math.sin(t * 3), 0)
        for i, o in enumerate(PUFF):
            u = (t - SW + .3) / .95
            if 0 < u < 1: an = i * 2.4; ra = .5 + 1.5 * u; o.location = (-.35 + ra * math.cos(an), -.7 - .2 * (i % 3), 2.3 + ra * .8 * math.sin(an)); s = math.sin(math.pi * u); o.scale = (s, s, s)
        bask(-1.35, -3.3, -.1, z=.12 + hop(t, SW + .1, .4, .4), k=.95)
    elif t < C5:                                                           # 巨大な2に吸い寄せられる
        up = back(t, RISE, .9); g = ease(t, S[4] + d[4] * .2, d[4] * .3); look((.1, 0, 2.9), (0, -15.4 + 1.0 * ease(t, S[4], 5), 3.0))
        BIG.location = (-.95, .6, -4 + 8.1 * up); BIG.rotation_euler = (0, .03 * math.sin(t * 3), 0); u = 1.32 + .04 * math.sin(t * 7); BIG.scale = (u, u, u); b2.set(t, False, 0); aim(RL, (-1, -5, 6), (-.8, -1, 1.5), 700); aim(L3[0], (-1, -8, 7), (-1, 0, 3.4), 700)
        SML.location = (1.95, 1.3, 2.3 * up); put_x = 2.0 - 2.9 * g; bask(put_x, -3.0 + .5 * g, .2, sad=True, z=.12 + .25 * abs(math.sin(t * 8)) * (0 < g < 1)); b.rotation_euler.y = -.28 * math.sin(math.pi * g) + shake
        for i, o in enumerate(STREAK):
            if 0 < g < 1: v = (t * 2.2 + i * .37) % 1; o.location = (2.6 - 3.3 * v, -2.2 - .1 * (i % 4), .5 + (i % 7) * .55); o.rotation_euler = (0, 0, math.pi / 2)
    elif t < C6:                                                           # 44ドルと49ドル
        look((0, 0, 1.95), (0, -14.4, 5.0))
        for i, (s, p, x) in enumerate(((SA, PA, -1.6), (SB, PB, 1.6))):
            on = i == 0 or t > S[5] + d[5] * .57; win = i == 1 and t > WIN
            POD[i].location = (x, 0, .35); s[0].location = (x, 0, .8 + (.25 * abs(math.sin(t * 6)) if win else 0)); s[0].scale = (1.12,) * 3; s[1].set(t, i == 0 and t > WIN, i); s[0].rotation_euler = (0, .05 * math.sin(t * 5) if win else 0, 0)
            p[0].location = (x, 0, 3.55); p[0].scale = (1.08,) * 3; aim(L3[i], (x * .5, -7, 7), (x, 0, 1.8), 3200 if on else 60)
        FULL.energy = 420
        for i, (m, mf) in enumerate(FANS):
            side = 0 if i == 0 else 1; x = -1.6 if side == 0 else (.62 + (i - 1) % 3 * .92); y = -2.5 if side == 0 else -1.9 - (i - 1) // 3 * .95
            u = ease(t, WIN - .1 + i * .09, .5); m.location = (x + (0 if side == 0 else 5 * (1 - u)), y, .22 * abs(math.sin(t * 7 + i)) * (side or .3)); mf.set(t, side == 0, i)
            if t < WIN - .1 and side: m.location = HIDE
    else:                                                                  # ほら、あなたのカゴにも
        if t < HORA:
            look((0, 0, 2.3), (0, -8.6 + .5 * (t - C6), 2.8)); put(T298, 0, 2.45, 0, 1000); T298[0].scale = (1.12,) * 3; T298[1].rotation_euler = (0, .06 * math.sin(t * 5), .12 * math.sin(t * 2.5)); m = T298[2].m; o = math.sin(t * 22) > 0; m[0].hide_render, m[1].hide_render = o, not o
        else:
            e = ease(t, HORA, 2.2); look((0, -2, 1.3 + .1 * e), (0, -9.4 + 1.5 * e, 3.3 - .4 * e)); bask(0, -2, 0, z=.12, k=1.25); b.rotation_euler = (0, shake * .6, 0); TOR.rotation_euler = (0, 0, 0)
            LOAD.location = (0, -2, .22); LOAD.scale = (1.25,) * 3; aim(L3[0], (0, -8, 8), (0, -2, 1.4), 1000); aim(RL, (0, 2.5, 5), (0, -2, 1.2), 500)
            for i, mf in enumerate(MT):
                mf.set(t, False, i); q = ease(t, GRIN + i * .13, .15)
                for o in mf.eyes: o.scale.z = 1.2 * (.08 + .92 * q)
                mf.m[0].hide_render = q < .5
            for o in FANS: pass

run(update, dict(t298=(0, 0, 3.6), a=(-2.05, 0, 2.9), b=(0, 0, 4.55), c=(2.05, 0, 2.9), s44=(-1.6, 0, 4.3), s49=(1.6, 0, 4.3)))
