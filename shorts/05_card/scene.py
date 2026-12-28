"""カードの残高とブレイケージ。財布の中・カフェの前・コインの山の3セット"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from kit import *

LEA, LEAD, STI = mat("A8552F", .8), mat("6E3018", .85), mat("FFD9A0", .7)
CARD, CARDD, WH, RED, GOLD, GOLDD = mat("7B4DFF", .5), mat("4B28C4", .5), mat("FFFFFF", .5), mat("FF3B4E", .5), mat("FFCB2E", .5), mat("E39A12", .5)
GRN, WOOD, CRM = mat("2FA37C", .6), mat("B9793F", .8), mat("FFF1D6", .8)
def coin(k=1):
    o = empty(HIDE); b = empty((0, 0, 0), o); cyl(.42, .15, (0, 0, .42), GOLD, b, .04, (math.pi / 2, 0, 0)); cyl(.34, .17, (0, 0, .42), GOLDD, b, .01, (math.pi / 2, 0, 0)); cyl(.31, .18, (0, 0, .42), GOLD, b, .01, (math.pi / 2, 0, 0))
    o.scale = (k,) * 3; return o, Face(b, 0, -.11, .47, .78), b
class Card:
    def __init__(s):
        s.o = o = empty(HIDE); box((2.5, .14, 1.62), (0, 0, .81), CARD, o, .07); box((2.5, .03, .26), (0, -.07, 1.28), CARDD, o, 0)
        s.st = [prism([(.17 * (1 if i % 2 == 0 else .45) * math.sin(math.pi * i / 5), .17 * (1 if i % 2 == 0 else .45) * math.cos(math.pi * i / 5)) for i in range(10)], .06, (-.92, -.08, .3), GOLD, o, .01)]
        s.f = Face(o, 0, -.1, .76, 1.75)
        s.lid = [line([(q * .37 + math.cos(math.pi * i / 10) * .14, -.13, .74 - math.sin(math.pi * i / 10) * .07) for i in range(11)], .025, EYE, o) for q in (-1, 1)]
    def look(s, t, close=0, sad=False):
        s.f.set(t, sad)
        for l in s.lid: l.hide_render = close < .85
        for e in s.f.eyes: e.scale = (1, .5, 1.2 * max(.04, (1 - close)) * (e.scale[2] / 1.2 if close < .1 else 1)); e.hide_render = close >= .85
        for e in s.f.eyes:
            for c in e.children: c.hide_render = close > .3
KD = Card()
CO = [coin(.8) for _ in range(14)]

# ---------- 財布の中（x=0） ----------
WAL = empty((0, 0, 0))
box((6.6, .4, 7.6), (0, 1.5, 3.4), LEAD, WAL, .2); box((6.8, 12, .4), (0, -4, -.2), LEAD, WAL, .1)
for x in (-3.3, 3.3): box((.5, 4.2, 7.6), (x, 0, 3.4), LEAD, WAL, .2)
box((5.9, .35, 1.0), (0, .75, .5), LEA, WAL, .12)
for i in range(13): box((.26, .05, .07), (-2.6 + i * .433, .55, .86), STI, WAL, .02)
for k, (z, c) in enumerate(((3.1, "2EC4B6"), (4.3, "FF8FAB"))): box((4.6, .12, 2.2), (0, 1.15 - k * .02 + .02 * k, z), mat(c, .6), WAL, .08)
box((5.9, .3, 1.4), (0, 1.02, 2.0), LEA, WAL, .12)
for i in range(13): box((.26, .05, .07), (-2.6 + i * .433, .85, 2.56), STI, WAL, .02)
DUST = [ball(.045, HIDE, WH, seg=8) for _ in range(22)]

# ---------- カフェ（x=50） ----------
Q = 50
box((60, 60, .3), (Q, 20, -.15), mat("FFD9A8", .9), bevel=0); box((60, .3, 60), (Q, 22, 20), mat("8FDDF2", .9, emit=.3), bevel=0)
SHOP = empty((Q, 1.6, 0)); box((4.2, 2.4, 3.6), (0, 0, 1.8), CRM, SHOP, .12); box((4.5, 2.6, .5), (0, 0, 3.7), WOOD, SHOP, .1)
for i in range(7): box((.62, 1.0, .16), (-1.86 + i * .62, -1.55, 2.95), GRN if i % 2 == 0 else WH, SHOP, .05).rotation_euler = (.45, 0, 0)
SHF = Face(SHOP, 0, -1.28, 1.95, 2.6); box((3.4, .5, .9), (0, -1.45, .45), WOOD, SHOP, .08)
def cup():
    o = empty(HIDE); b = cyl(.42, 1.1, (0, 0, .55), WH, o, .06); cyl(.47, .16, (0, 0, 1.14), WOOD, o, .05); cyl(.44, .42, (0, 0, .52), GRN, o, .02); return o, Face(o, 0, -.43, .58, .8)
CUP, CUF = cup()
cyl(.455, .12, (0, 0, .92), RED, CUP, .01); [ball(.15, (q * .16, -.47, .93), RED, CUP, (1.2, .5, .8)) for q in (-1, 1)]
STAMP = empty(HIDE); cyl(.95, .5, (0, 0, .25), RED, STAMP, .06); cyl(.34, 1.5, (0, 0, 1.2), WOOD, STAMP, .1); ball(.5, (0, 0, 2.1), WOOD, STAMP); STF = Face(STAMP, 0, -.47, 2.1, .9)
for x, z, k in ((Q - 7, 13, 1.3), (Q + 6, 16, 1.6), (Q + 1, 21, 1.4)):
    for a, b, c in ((-1, 0, .7), (0, .35, 1), (1, 0, .75)): ball(c * k, (x + a * k, 19, z + b * k), mat("FFFFFF", .8, emit=.3))

# ---------- コインの山（x=110） ----------
M = 110
box((80, 80, .3), (M, 20, -.15), mat("5B3FA8", .9), bevel=0); box((90, .3, 70), (M, 30, 25), mat("8E6BE8", .9, emit=.3), bevel=0)
def heap():
    r = random.Random(3); m = 18; vs, fs = [], {0: [], 1: []}
    for i in range(1500):
        a = r.uniform(0, 2 * math.pi); d = 6.6 * r.random() ** .5; h = 9.2 * (1 - d / 6.7) ** 1.05; c = (M + d * math.cos(a), 3 + d * .8 * math.sin(a), h)
        if i > 1330: a = -math.pi * r.random(); d = r.uniform(5.4, 6.9); h = r.uniform(.15, 1.6) * (7 - d); c = (M + d * math.cos(a), 3 + d * .8 * math.sin(a), h)
        if math.sin(a) > .45: continue
        n = Vector((math.cos(a) * .55 + r.uniform(-.35, .35), math.sin(a) * .5 - .15 + r.uniform(-.3, .3), .8)).normalized(); u = n.orthogonal().normalized(); v = n.cross(u); b = len(vs)
        for s in (-.07, .07): vs += [tuple(Vector(c) + n * s + (u * math.cos(2 * math.pi * j / m) + v * math.sin(2 * math.pi * j / m)) * .46) for j in range(m)]
        fs[i % 2] += [tuple(range(b + m, b + 2 * m)), tuple(range(b + m - 1, b - 1, -1))] + [(b + j, b + (j + 1) % m, b + m + (j + 1) % m, b + m + j) for j in range(m)]
    for k, mt in ((0, GOLD), (1, GOLDD)):
        me = bpy.data.meshes.new("h"); me.from_pydata(vs, [], fs[k]); me.update(); o = bpy.data.objects.new("h", me); sc.collection.objects.link(o); o.data.materials.append(mt); o.parent = HEAP
HEAP = empty(); heap(); prism([(-4.6, 0), (4.6, 0), (0, 3.4)], .4, (M, .4, 0), GOLDD, HEAP); cone = prism([(-6.2, 0), (6.2, 0), (.2, 8.9), (-.2, 8.9)], .6, (M, 3.6, 0), GOLDD, HEAP)
MINI = empty(HIDE); box((2.1, 1.1, 1.8), (0, 0, .9), CRM, MINI, .08); box((2.3, 1.2, .3), (0, 0, 1.9), WOOD, MINI, .06)
for i in range(5): box((.44, .5, .12), (-.88 + i * .44, -.72, 1.5), GRN if i % 2 == 0 else WH, MINI, .04).rotation_euler = (.45, 0, 0)
MIF = Face(MINI, 0, -.6, .85, 1.5)
def purse(c):
    o = empty(HIDE); box((1.5, .55, 1.0), (0, 0, .5), c, o, .14); box((1.54, .6, .34), (0, 0, .88), LEAD, o, .1); ball(.1, (0, -.32, .78), GOLD, o); return o, Face(o, 0, -.29, .42, .9)
PU = [purse(mat(c, .7)) for c in ("A8552F", "2EC4B6", "FF6B6B", "FFD166", "4D96FF", "F15BB5")]

for x in (0, Q, M): area((x - 5, -9, 13), (x, 1, 2.5), 5, 1900, (1, .97, .92))
area((5, -8, 5), (0, 0, 2), 4, 260, (.8, .85, 1)); area((Q + 7, -10, 12), (Q, 1, 2), 6, 700, (.9, .95, 1)); area((M + 9, -14, 16), (M, 2, 5), 8, 2600, (1, 1, 1))

A0 = ((0, 0, 1.5), (0, -6.2, 1.9)); A1 = ((0, 0, 1.75), (0, -9.2, 3.0)); SH_ = ((Q, 0, 2.1), (Q, -11.6, 3.4)); HP = ((M, 2, 4.9), (M, -21.5, 8.6))
WAKE = S[0] + .75; CUTA = S[0] + D[0] * .5; HOME = S[6] + D[6] * .55; REJ = S[1] + D[1] * .55; GIVE = S[2] + D[2] * .45; HIT = S[4] + D[4] * .56; ZOOM = S[5] + .25
json.dump(dict(wake=WAKE, cut=CUTA, home=HOME, rej=REJ, give=GIVE, hit=HIT, zoom=ZOOM), open(f"{W}/events.json", "w"))
PILE = [(-1.15, -1.2, 0), (-.4, -1.3, 0), (.4, -1.25, 0), (1.15, -1.2, 0), (-.75, -1.0, .62), (0, -1.05, .62), (.75, -1.0, .62), (-.38, -.9, 1.22), (.38, -.9, 1.22), (0, -.85, 1.82)]

def sleepers(t, n, wob=1):
    for i in range(n):
        o, f, b = CO[i]; x = (-2.1, -1.35, 1.4, 2.15, -.3, .55)[i % 6]; o.location = (x, -1.05 - .25 * (i % 2) - .3 * (i > 3), 0); b.rotation_euler = (0, .16 * math.sin(t * 2 + i) * wob, 0)
        f.set(t, True); [setattr(e, "scale", (1, .5, .16)) for e in f.eyes]
def dust(t):
    for i, d in enumerate(DUST): d.location = (2.9 * math.sin(i * 7.1) + .2 * math.sin(t + i), -1.2 + .8 * math.sin(i * 3.3), (i * .37 - t * .16) % 4.6)

def update(t):
    for o, f, b in CO: o.location = HIDE; o.scale = (.8,) * 3; b.rotation_euler = (0, 0, 0)
    for d in DUST: d.location = HIDE
    KD.o.location = CUP.location = STAMP.location = MINI.location = HIDE; KD.o.scale = (1,) * 3; KD.o.rotation_euler = (0, 0, 0); HEAP.location = (0, 0, 0); SHOP.scale = (1, 1, 1)
    for o, f in PU: o.location = HIDE; o.scale = (1.35,) * 3; o.rotation_euler = (0, 0, 0)
    if t < CUTA or t >= HOME:                # 財布の奥で、カードが目を開く
        o = 1 - ease(t, WAKE, .13) if t < CUTA else 1
        look(*(A0 if t >= HOME else (mix(A0[0], (0, 0, 1.45), ease(t, WAKE, .2)), mix(A0[1], (0, -5.0, 1.7), ease(t, WAKE, .2)))))
        KD.o.location = (0, -.35, .42 + .05 * math.sin((t if t < CUTA else t - END) * 3) + hop(t, WAKE, .35, .25)); KD.look(t, o); dust(t if t < CUTA else t - END); sleepers(t if t < CUTA else t - END, 4)
    elif t < S[1] - .1:                      # 引き：残高のコインたちが起きる
        look(*A1); KD.o.location = (0, -.35, .42 + .25 * abs(math.sin(t * 6))); KD.o.rotation_euler = (0, .08 * math.sin(t * 6), 0); KD.look(t); dust(t)
        for i in range(4): c, f, b = CO[i]; c.location = ((-2.1, -1.35, 1.4, 2.15)[i], -1.25, hop(t, CUTA + .1 + i * .12, .4, .5) + .16 * abs(math.sin(t * 7 + i))); f.set(t, False, i)
    elif t < S[2] - .1:                      # 入金：まだ売上ではない
        look(*SH_); sad = t > REJ; SHF.set(t, sad); KD.o.location = (Q - .15, -1.7, .1); KD.look(t); KD.o.scale = (1,) * 3
        for i in range(4):
            a = S[1] + .05 + i * .22; e = ease(t, a, .45); c, f, b = CO[i]; c.location = mix((Q - 2.6, -2.3, 3.4), (Q - .1, -1.75, 1.1), e); c.location.z += 1.0 * math.sin(math.pi * e); f.set(t)
            if e >= 1 or t < a: c.location = HIDE
        if t > REJ - .35:                    # ハンコが来るが、はじかれる
            e = ease(t, REJ - .35, .35); k = cl((t - REJ) / .7); STAMP.location = (Q + .3 + 3.4 * k, -1.7, 5.5 - 3.6 * e + 2.6 * math.sin(math.pi * k * .6)); STAMP.rotation_euler = (0, 1.6 * k, 0); STF.set(t, k > 0)
    elif t < S[3] - .1:                      # あとで商品を渡す約束
        look(*SH_); SHF.set(t); STAMP.rotation_euler = (0, 0, 0); KD.o.location = (Q - 1.15, -2.2, .05 + hop(t, GIVE + .5, .4, .35)); KD.o.scale = (.85,) * 3; KD.look(t)
        e = ease(t, S[2] + .15, .5); CUP.location = (Q + 1.35 + .02 * math.sin(t * 5), -2.3, .05 + (1 - e) * 5 + .15 * abs(math.sin(t * 5))); CUP.scale = (1.3,) * 3; CUF.set(t)
    elif t < S[4] - .1:                      # ずっと使われないお金
        u = ease(t, S[3], 2.6); look(mix((0, 0, 1.75), (0, -.3, 1.2), u), mix((0, -9.0, 3.2), (0, -7.0, 2.4), u)); KD.o.location = (0, -.35, .42); KD.look(t, 1); dust(t * 2); sleepers(t, 6)
    elif t < S[5] - .1:                      # 見込み分に「売上」のハンコ
        look((Q, 0, 2.3), mix((Q, -12.0, 3.4), (Q, -10.8, 3.2), ease(t, HIT, .15))); SHF.set(t); sq = max(0, 1 - (t - HIT) / .35) if t > HIT else 0
        for i, p in enumerate(PILE):
            a = S[4] + .02 + i * .1; c, f, b = CO[i]; e = cl((t - a) / .35); c.location = (Q + p[0], p[1] - 1.1, p[2] * (1 - .4 * sq) + (1 - e) * 7); c.scale = (.8 * (1 + .2 * sq), .8, .8 * (1 - .35 * sq)); f.set(t, HIT - .5 < t < HIT + .5, i)
        e = cl((t - HIT + .16) / .16) ** 2; up_ = ease(t, HIT + .45, .5); STAMP.location = (Q, -1.9, 6.2 - 3.75 * e + 3.0 * up_ if t > HIT - 1.0 else -60); STAMP.rotation_euler = (0, .06 * math.sin(t * 20) * (t < HIT - .1), 0); STF.set(t)
    elif t < S[6] - .1:                      # 巨大な山
        e = ease(t, ZOOM, 2.0); look(mix((M, 2.5, 9.3), HP[0], e), mix((M, -5.6, 10.6), HP[1], e)); MINI.location = (M, 2.7, 8.6 + hop(t, S[5] + .1, .4, .4) + .2 * abs(math.sin(t * 5))); MIF.set(t)
        for i in range(12):                  # コインの雨
            c, f, b = CO[i]; c.location = (M + 5.2 * math.sin(i * 2.4), -2.2 + (i % 3) * .5, (13 - (t * 7 + i * 2.7) % 13)); b.rotation_euler = (0, t * 5 + i, 0); c.scale = (1.1,) * 3; f.set(t, False, i)
    else:                                    # 世界中の財布から集まる
        look((M, 1.5, 4.6), (M, -20, 7.6)); MINI.location = (M, 2.7, 8.6 + .2 * abs(math.sin(t * 5))); MIF.set(t)
        for i, (o, f) in enumerate(PU): o.location = (M + (-3.3, 0, 3.3)[i % 3], -4.0 - 2.2 * (i > 2), .1 + .22 * abs(math.sin(t * 6 + i))); f.set(t, False, i)
        for i in range(14):
            q = PU[i % 6][0].location; e = ((t - S[6]) * 1.15 + i * .173) % 1; c, f, b = CO[i]; tx = M + 2.4 * math.sin(i * 1.9)
            c.location = (q[0] + (tx - q[0]) * e, q[1] + (.4 - q[1]) * e, 1.2 + 4.3 * e + 2.2 * math.sin(math.pi * e)); c.scale = (.75,) * 3; f.set(t, False, i)

run(update, dict(card=(0, -.4, 2.2), pile=(Q, -2.0, 1.2), kd=(Q - .15, -1.7, 1.9), kd2=(Q - 1.15, -2.2, 1.6), cup=(Q + 1.35, -2.3, 1.9), top=(M, 2.7, 11), shop=(Q, 0, 4.2)), manga=True)
