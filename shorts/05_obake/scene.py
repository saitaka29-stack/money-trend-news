"""冬のこたつでヒマなお化けが、江戸の夏の芝居小屋に呼ばれて大忙し。場面はお化けの体で画面をおおって切り替える"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from kit import *

WOOD, DARK, RED = mat("C98B52", .6), mat("6B3F26", .7), mat("D7263D", .5)
GW, GOLD = mat("F4F8FF", .45, emit=.18), mat("FFC21F", .3, .5, .15)

# ---------- 冬の部屋（x=0） ----------
box((9, 18, .3), (0, -3, -.15), mat("B9C77A", .9), bevel=0)
for i in range(-2, 3): box((.07, 18, .02), (i * 1.8, -3, .01), mat("4C6B3C", .8), bevel=0)
box((9, .2, 8), (0, 4.4, 4), mat("F2DDBE", .9), bevel=0)
for x in (-2.75, 2.75): box((.22, .3, 8), (x, 4.25, 4), DARK)
box((9, .3, .22), (0, 4.25, 5.6), DARK)
box((2.3, .1, 2.2), (-1.35, 4.26, 3.9), mat("5B78B8", .6, emit=.35)); [box(s, p, WOOD) for s, p in (((2.5, .2, .14), (-1.35, 4.2, 5.0)), ((2.5, .2, .14), (-1.35, 4.2, 2.8)), ((.14, .2, 2.3), (-2.55, 4.2, 3.9)), ((.14, .2, 2.3), (-.15, 4.2, 3.9)), ((.08, .2, 2.2), (-1.35, 4.2, 3.9)))]
box((2.3, .12, .3), (-1.35, 4.16, 3.0), WHITE, bevel=.1)
SNOW = [ball(.055, HIDE, WHITE, seg=10) for _ in range(26)]
CAL = empty((1.45, 4.2, 4.0)); box((1.5, .06, 1.7), (0, 0, 0), WHITE, CAL, .03); box((1.5, .08, .42), (0, -.02, .66), RED, CAL, .03)
MON = [text(m, .72, (0, -.06, -.12), EYE, CAL) for m in ("1月", "8月")]
# こたつ
KOT = empty(); box((3.3, 2.3, .16), (0, 0, 1.1), WOOD, KOT, .06)
box((4.0, 3.0, .3), (0, 0, .92), mat("E4572E", .8), KOT, .14); prism([(-2.35, 0), (2.35, 0), (1.95, .95), (-1.95, .95)], 3.3, (0, 0, .02), mat("E4572E", .8), KOT, .18)
for i in range(6): ball(.17, (-1.6 + i * .64, -1.62, .42 + .22 * (i % 2)), mat("FFD23F", .7), KOT, (1, .25, 1))
cyl(.55, .16, (.95, -.3, 1.28), mat("8B5E3C", .6), KOT, .05)
MK = mat("FF9F1C", .45, coat=.3)
for x, y, z in ((.75, -.35, 1.48), (1.15, -.35, 1.48), (.95, -.1, 1.48), (.95, -.3, 1.76)): ball(.21, (x, y, z), MK, KOT, (1, 1, .85)); ball(.04, (x, y, z + .18), mat("3FA34D", .6), KOT)
MIK = ball(.2, HIDE, MK, None, (1, 1, .85))

# ---------- お化け ----------
def ghost(k=1):
    r = empty(); r.scale = (k,) * 3; b = empty(parent=r)
    # 体は1枚の回転体。しっぽは毎コマ頂点を動かしてゆらす
    ZS = [2.1 - 2.15 * (i / 26) for i in range(27)]; NV = 28
    def rad(z): return .62 * (math.sqrt(max(0, 1 - ((z - 1.45) / .65) ** 2)) if z > 1.45 else ((z + .05) / 1.5) ** .75)
    vs = [(rad(z) * math.cos(2 * math.pi * j / NV), rad(z) * .92 * math.sin(2 * math.pi * j / NV), z) for z in ZS for j in range(NV)]
    fs = [(i * NV + j, (i + 1) * NV + j, (i + 1) * NV + (j + 1) % NV, i * NV + (j + 1) % NV) for i in range(26) for j in range(NV)]
    me = bpy.data.meshes.new("g"); me.from_pydata(vs, [], fs); me.update(); seg = bpy.data.objects.new("g", me); sc.collection.objects.link(seg); fin(seg, GW, b); seg["v"] = 1; global GV; GV = vs
    prism([(-.24, 0), (.24, 0), (0, .36)], .05, (0, -.56, 1.83), WHITE, b, .02).rotation_euler = (-.5, 0, 0)
    cyl(.545, .08, (0, 0, 1.8), mat('C9D6F2', .5), b, .02).scale = (1, .94, 1)
    f = Face(b, 0, -.555, 1.46, 1.3); tg = ball(.09, (.06, -.63, 1.24), mat("FF5A78", .4), b, (1, .5, 1.3))
    h = [ball(.15, (s * .5, -.5, 1.05), GW, b, (.85, 1, 1.35)) for s in (-1, 1)]
    return dict(r=r, b=b, seg=seg, f=f, h=h, tg=tg)
G = ghost()
def gput(g, t, loc, k=1, sad=False, eye=1, tilt=0, arms=0, spin=0):
    g["r"].location = loc; g["r"].scale = (k,) * 3; g["r"].rotation_euler = (0, tilt, spin); g["f"].set(t, sad, 0, eye); g["tg"].scale = (0.001,) * 3 if sad else (1, .5, 1.3)
    co = []
    for x, y, z in GV: w = max(0, 1.25 - z); co += [x + .26 * w * w * math.sin(t * 2 * math.pi - w * 2.2), y, z]
    g["seg"].data.vertices.foreach_set("co", co); g["seg"].data.update()
    for q_, h in zip((-1, 1), g["h"]): h.location = (q_ * (.5 + .22 * arms), -.5 + .05 * math.sin(t * 5), 1.05 + .6 * arms); h.rotation_euler = (.5 - arms, 0, 0)

# ---------- 芝居小屋（x=X） ----------
X = 40
box((14, 24, .3), (X, 0, -.15), mat("D9B06F", .8), bevel=0)
box((14, .2, 13), (X, 9.5, 6), mat("22304F", .9), bevel=0)
box((9.6, 4.6, 1.3), (X, 6.4, .65), WOOD, bevel=.06); box((9.7, .1, .16), (X, 4.05, 1.25), RED)
for i in range(-5, 6): box((.04, 4.6, .02), (X + i * .9, 6.4, 1.31), DARK, bevel=0)
CC = [mat(c, .7) for c in ("222222", "E07A2F", "2F7D4F")]
for i in range(15): box((.62, .14, 1.1), (X - 4.3 + i * .62, 4.0, 7.4), CC[i % 3], bevel=.04)       # 上の幕
for s in (-1, 1):
    for i in range(4): box((.36, .16, 6.4), (X + s * (4.35 - i * .34), 4.25, 4.5), CC[i % 3], bevel=.08)
    box((.4, .4, 8), (X + s * 3.05, 3.6, 4), DARK)
box((9.6, .3, .35), (X, 3.75, 8.1), DARK)
LAN = [empty((X - 2.4 + i * .96, 3.5, 7.05)) for i in range(6)]
for l in LAN:
    ball(.3, (0, 0, 0), mat("FF6B4A", .5, emit=.7), l, (1, 1, 1.25)); [cyl(.17, .07, (0, 0, z), EYE, l, .01) for z in (-.37, .37)]
MOON = ball(.75, (X + 1.5, 9.2, 6.2), mat("FFE9A8", .7, emit=.8), None, (1, .2, 1))
for x in (-1.9, -.5): 
    for d in range(3): cyl(.05, 3.6, (X + x + d * .28, 8.8, 2.9), mat("4E7D5B", .7)).rotation_euler = (0, .05 * d, 0)
# 客席（前から見るときは背中、舞台から見るときは顔）
box((14, .2, 9), (X, -9.4, 4), mat("8C5A3A", .8), bevel=0)
BACK = bpy.context.object
for i in range(7): box((.12, .3, 9), (X - 3.6 + i * 1.2, -9.25, 4), DARK).parent = None
BK = [o for o in bpy.data.objects if o.type == "MESH" and o.location.y < -9]
SEAT = [(x + (r % 2) * .5 - .25, 1.9 - r * 1.35) for r in range(4) for x in (-2.1, -1.05, 0, 1.05, 2.1)]
for i, (x, y) in enumerate(SEAT): box((.8, .75, .12), (X + x, y, .06), mat(("5B8DEF", "D7263D", "2F9E77")[(i * 2 + i // 5) % 3], .8), bevel=.05)
ST = ["short", "bun", "mage", "bun", "mage", "towel", "mage"]
AUD = [Person(("5B8DEF", "FF7F9F", "4C9F70", "B089E8", "F4A259", "3BA7A0")[i % 6], style=ST[(i * 3) % 7], sash="FFE066", k=.8) for i in range(20)]
# 温度計
TH = empty((X + 2.4, 3.2, 0)); cyl(.3, 4.0, (0, 0, 3.3), mat("FFFFFF", .3, coat=.5), TH, .1); ball(.52, (0, 0, 1.35), mat("FF3B3B", .35, emit=.25), TH, seg=32); THF = Face(TH, 0, -.47, 1.42, 1.1)
for i in range(7): box((.16, .04, .04), (.1, -.3, 2.3 + i * .42), EYE, TH, .01)
MER = cyl(.12, 1, (0, -.24, 0), mat("FF3B3B", .35, emit=.4), TH, .02); COLD = cyl(.125, 1, (0, -.245, 0), mat("3A86FF", .35, emit=.4), TH, .02)
# 看板役者（浮き輪とサングラス）
STAR = Person("8338EC", style="mage", sash="FFC21F", k=1.35)
bpy.ops.mesh.primitive_torus_add(major_radius=.62, minor_radius=.17, location=(0, 0, .55)); fin(bpy.context.object, mat("FF5A5F", .4, coat=.5), STAR.b)
for a in range(4): ball(.19, (.62 * math.cos(a * 1.57 + .78), .62 * math.sin(a * 1.57 + .78), .55), WHITE, STAR.b, (.9, .9, .92))
for s in (-1, 1): box((.3, .06, .2), (s * .21, -.56, 1.44), EYE, STAR.b, .06)
box((.3, .05, .05), (0, -.56, 1.5), EYE, STAR.b, .01)
BAG = empty(); box((.75, .35, .55), (0, 0, .4), mat("2EC4B6", .5), BAG, .08); line([(-.15, 0, .68), (-.15, 0, .82), (.15, 0, .82), (.15, 0, .68)], .035, DARK, BAG)
YNG = [Person("2FA8E0", style="mage", sash="FFFFFF", k=1.15), Person("FF8A1F", style="mage", sash="FFFFFF", k=1.15)]
for p in YNG: cyl(.5, .11, (0, .04, 1.66), WHITE, p.b, .03).scale = (.98, 1, 1)
# 大ちょうちん（割れて、お化けが飛び出す）
BIG = [empty(), empty()]; LM = mat("FFE3A3", .6, emit=.55)
def halfball(par, s):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1.25, segments=32, ring_count=20); o = bpy.context.object
    import bmesh
    bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.z * s < -.01], context="VERTS"); bm.to_mesh(o.data); bm.free()
    o.scale = (1, 1, 1.15); fin(o, LM, par)
    for z in (.3, .65, .98): cyl(1.26 * math.sqrt(max(0, 1 - (z / 1.25) ** 2)), .04, (0, 0, s * z * 1.15), mat("E0A84F", .6), par, .01)
    cyl(.6, .2, (0, 0, s * 1.4), EYE, par, .03)
halfball(BIG[0], 1); halfball(BIG[1], -1)
for s in (-1, 1): ball(.2, (s * .45, -1.08, .52), EYE, BIG[0], (1, .4, 1.2))
FIRE = [ball(.2, HIDE, mat("63D8FF", .5, emit=1.6), None, (1, 1, 1.5)) for _ in range(6)]
SWEAT = [ball(.09, HIDE, mat("6FD3FF", .2, emit=.4, coat=1), None, (1, 1, 1.5), 12) for _ in range(5)]

area((-4, -7, 8), (0, 0, 1.2), 4, 520, (1, .9, .75)); area((5, -6, 5), (0, 0, 1), 5, 260, (.8, .9, 1))
area((X - 4, -6, 13), (X, 4, 1), 5, 1500, (1, .93, .82)); KEY = bpy.context.scene.objects[-1]
area((X + 5, -5, 9), (X, 5, 2), 5, 700, (1, .9, .8)); FILL = bpy.context.scene.objects[-1]
area((X, 4.5, 8), (X, 0, 0), 4, 500, (.55, .75, 1)); REV = bpy.context.scene.objects[-1]

R0 = ((0, 0, 1.95), (0, -10.4, 3.5)); RZ = ((0, 0, 2.2), (0, -8.8, 3.3))
F1 = ((X, 3.2, 2.6), (X, -9.0, 7.0)); F2 = ((X, 5, 2.9), (X, -5.0, 4.4)); FW = ((X, 3.0, 2.9), (X, -10.6, 7.6)); BV = ((X, -.6, .9), (X, 8.6, 4.4))
IN = q(0, .93); OUT = q(6, .84); SHOCK = q(3, .98) + .33 + D[4] * .06; CUT = q(4, .3); CUTB = q(4, .56)
FLIP = q(0, .52); JOIN = q(3, .38); WARM = q(5, .5)
json.dump(dict(inn=IN, out=OUT, flip=FLIP, bye=S[2], join=JOIN, shock=SHOCK, cut=CUT, back=CUTB, warm=WARM), open(f"{W}/events.json", "w"))
FMOV = [(S[2] - .2, .6, F2), (CUTB + 1.0, .7, FW)]
def orbit(t, k=1): return (X + 2.0 * math.sin(t * 2.6) * k, 3.4 + 1.2 * math.cos(t * 2.6) * k, 3.0 + .7 * math.sin(t * 4.1))

def update(t):
    room = t < IN or t >= OUT; rev = CUT <= t < CUTB
    if t < IN: look(*cams(t, R0, [(FLIP - .1, .6, RZ)]))
    elif t >= OUT: look(*cams(t, RZ, [(OUT + .2, .8, R0)]))
    elif rev: look(*BV)
    else: look(*cams(t, F1, FMOV))
    for o in BK: o.location.y = -9.4 if rev else -60
    # 冬の部屋
    for i, s in enumerate(SNOW):
        z = 4.9 - ((t * 6 / END * 1.9 + i * .377) % 1.9); s.location = (-2.35 + (i * .619) % 2.0 + .06 * math.sin(i + 2 * math.pi * 3 * t / END), 4.1, z) if room else HIDE
    aug = FLIP < t < OUT + .3; MON[0].hide_render, MON[1].hide_render = aug, not aug
    CAL.rotation_euler = (0, .1 * math.sin(t * 40) * (FLIP - .15 < t < FLIP + .35), 0); u = 1 + .25 * hop(t, FLIP - .05, .4, 1); CAL.scale = (u, 1, u)
    KOT.location = (0, 0, 0)
    MIK.location = HIDE
    # お化けの位置
    sad = False; eye = 1; k = 1; arms = 0; tilt = 0; spin = 0
    if t < IN:
        L = (-.35, .9, .72 + .06 * math.sin(2 * math.pi * t)); k = 1.35; sad = t < FLIP; eye = .45 if sad else 1.4
        if t < FLIP: m = .5 - .5 * math.cos(2 * math.pi * t / FLIP * 2); MIK.location = (-.05, -.55 - .1 * m, 1.62 + .7 * m); MIK.location.x = .35 * (1 - m) - .35 * m
        arms = .25; L = (L[0], L[1], L[2] + hop(t, FLIP + .05, .4, .5))
        e = ease(t, IN - .55, .55); L = mix(L, (-.05, -7.6, 1.55), e); arms = max(arms, e); 
    elif t < OUT:
        L = HIDE
        if t < IN + .5: e = 1 - (1 - cl((t - IN) / .5)) ** 2; c = F1[1]; L = mix((X, c[1] + 1.1, c[2] - 2.0), (X, 7, 9.6), e); arms = 1; k = 1.35
        if JOIN - .1 < t < S[4] - .2: e = back(t, JOIN - .1, .4); L = (X, 6.2, .1 + 1.9 * e + hop(t, S[4] - .75, .3, .3) - 3.2 * ease(t, S[4] - .45, .25)); k = 1.35; arms = .8; eye = 1.3
        if SHOCK <= t < CUT: e = back(t, SHOCK, .3); L = mix((X, 5.2, 2.0), (X, 2.6, 2.3), e); k = .4 + 1.05 * e; arms = 1; eye = 1.5
        if rev: e = ease(t, CUT, .9); L = (X + 1.9 - 3.8 * e, 2.6, 3.1 + .2 * math.sin(t * 6)); k = 1.1; arms = 1; spin = math.pi
        if t >= CUTB:
            L = orbit(t); k = 1.2; arms = 1; tilt = .25 * math.cos(t * 2.6)
            if t < CUTB + .5: L = mix((X, 5.4, 3.0), L, ease(t, CUTB, .5))
            if t > S[6] - .1: L = (X + 2.1 * math.sin(t * 6), 3.0, 3.4 + .8 * math.sin(t * 9)); tilt = .4 * math.cos(t * 6)
            e = ease(t, OUT - .5, .5); c = FW[1]; L = mix(L, (X, c[1] + 1.1, c[2] - 2.0), e); k = mix((k,), (1.35,), e)[0]
    else:
        e = 1 - (1 - cl((t - OUT) / .6)) ** 2; k = 1.35; L = mix((-.05, -7.6, 1.55), (-.35, .9, .72 + .06 * math.sin(2 * math.pi * (t - END))), e); arms = 1 - .75 * ease(t, OUT + .4, .4)
        sad = t > OUT + .75; eye = 1 if not sad else .45
        if t > OUT + .7: MIK.location = (.35, -.55, 1.62)
    gput(G, t, L, k, sad, eye, tilt, arms, spin)
    for i, s in enumerate(SWEAT):
        u = (t * 1.6 + i / 5) % 1; a = i * 1.26
        s.location = (L[0] + (.7 + .7 * u) * math.cos(a), L[1] - .6, L[2] + 2.0 + .9 * math.sin(a) * .5 + .7 * u - 1.2 * u * u) if S[6] - .1 < t < OUT - .45 else (X + SEAT[7][0] + (.35 + .5 * u) * math.cos(a), SEAT[7][1] - .3, 1.5 + .3 * math.sin(a) + .8 * u - 1.3 * u * u) if IN + .5 < t < S[2] - .2 else HIDE
    if room: return
    # 芝居小屋の光：お化けが出ると青く
    b = ease(t, S[4] - .3, .3) * (1 - .55 * ease(t, S[5] - .2, .5))
    KEY.data.energy = 1500 * (1 - .78 * b); FILL.data.energy = 700 * (1 - .5 * b); KEY.data.color = mix((1, .93, .82), (.6, .75, 1), b); FILL.data.color = mix((1, .9, .8), (.45, .65, 1), b)
    REV.data.energy = 1700 if rev else 250; BK and None
    for i, l in enumerate(LAN): l.rotation_euler = (0, .12 * math.sin(t * 3 + i), 0)
    heat = keyed(t, [(IN + .4, (.35,)), (IN + 1.6, (1,)), (S[4] + .2, (1,)), (CUTB + .1, (.95,)), (CUTB + 1.0, (.15,))])[0]; cold = heat < .5
    TH.location = (X + 2.4 + .04 * math.sin(t * 45) * (heat > .9), 3.0, 0) if t < S[2] or t > CUTB - .1 else HIDE
    for m, on in ((MER, not cold), (COLD, cold)): m.scale = (1, 1, max(.05, 3.1 * heat)) if on else (.001,) * 3; m.location = (0, -.24, 1.85 + 1.55 * heat)
    THF.set(t, not cold, 1)
    # お客さん
    for i, p in enumerate(AUD):
        x, y = SEAT[i]; come = S[4] - .9 + (i * 7 % 20) * .035
        if t < S[3]:                                  # ガラガラ：1人だけ、ぐったり
            if i == 7 and t < S[2] + .2: p.put(t, (X + x, y, .1), math.pi - .4, lean=-.25 + .1 * math.sin(t * 3)); p.f.set(t, True, i)
            else: p.put(t, HIDE)
            continue
        a = ease(t, come, .5); sh = .035 * math.sin(t * 50 + i * 2) * (SHOCK < t < CUTB)
        joy = t > CUTB
        p.put(t, (X + x + sh, y - 5 * (1 - a), .1) if a > 0 else HIDE, math.pi, (1 - a) * (a > 0), up=.28 * abs(math.sin(t * 8 + i * 1.1)) * joy + hop(t, SHOCK + .02 * (i % 5), .35, .5), arms=1 if joy or t > SHOCK else 0)
        p.f.set(t, SHOCK < t < CUTB, i, 1.55 if SHOCK < t < CUTB else 1)
    # 看板役者の夏休み
    if t < S[2] - .3 or t > S[3] + .3: STAR.put(t, HIDE); BAG.location = HIDE
    else:
        x = keyed(t, [(S[2] - .3, (0,)), (q(2, .45), (0,)), (S[3] + .2, (4.6,))])[0]; w = cl((t - q(2, .45)) * 4)
        STAR.put(t, (X + x, 5.4, 1.3), .9 * w, w, up=hop(t, S[2] + .1, .4, .35), arms=.9 * (1 - w)); BAG.location = (X + x + .95, 5.0, 1.3 + .1 * abs(math.sin(t * 11)) * w)
    STAR.f.set(t)
    # 若手
    for i, p in enumerate(YNG):
        s = -1 if i == 0 else 1
        if S[2] - .3 < t < S[4] + .1:
            on = ease(t, S[3] - .15 + .1 * i, .4); y = 7.6 - 2.2 * on; fire = t > q(3, .5)
            p.put(t, (X + s * 1.55, y, 1.3) if t > S[3] - .2 else HIDE, -s * .35, (1 - on) * (on > 0), up=.25 * abs(math.sin(t * 9 + i)) * fire, arms=1 if fire else .1)
        elif t > CUTB: p.put(t, (X + s * 2.0, 5.6, 1.3), -s * .3, up=.3 * abs(math.sin(t * 8 + i)), arms=1)
        else: p.put(t, HIDE)
        p.f.set(t, False, i)
    # 大ちょうちん
    sh = .05 * math.sin(t * 50) * (SHOCK - .35 < t < SHOCK); op = back(t, SHOCK, .25) if t > SHOCK else 0; vis = S[4] - .35 < t < CUT or t >= CUTB
    dn = 1 - back(t, S[4] - .35, .35) if t < S[4] else 0
    for i, o in enumerate(BIG): s = 1 if i == 0 else -1; o.location = (X + sh, 6.6, 3.3 + s * .75 * op + 5 * dn) if vis else HIDE; o.rotation_euler = (-.5 * op * (i == 0), 0, 0)
    for i, o in enumerate(FIRE):
        a = t * 1.5 + i * 1.047; o.location = (X + 2.5 * math.cos(a), 6.2 + .8 * math.sin(a), 4.1 + 1.3 * math.sin(a * 2 + i)) if t > SHOCK - .1 and not rev else HIDE; o.scale = (1, 1, 1.5 + .3 * math.sin(t * 20 + i))
    MOON.location.z = 6.2

run(update, dict(cal=(1.45, 4.2, 4), stage=(X, 5.4, 3.6)))
