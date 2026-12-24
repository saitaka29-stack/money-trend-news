"""新幹線の1両を、屋根を外して上から。ごみ→座席→テーブル→床の順に、4人が7分できれいにする"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from kit import *

SH, INK, STEEL = mat("FFFFFF", .35, coat=.4), mat("2B2F3A", .5), mat("C6CFDA", .3, .5)
BLUE, SEAT, ORG = mat("2E7BE6", .45), mat("3E63C9", .7), mat("FF8A1F", .4, coat=.3)
bg.inputs[1].default_value = .62
box((120, .2, 70), (0, 40, 20), mat("9ADCFB", .9, emit=.75), bevel=0); box((120, 90, .3), (0, 5, -1.35), mat("A9A39A", .9), bevel=0)
# ホームと線路
box((9, 60, 1.1), (-7.35, 5, -.65), mat("BFC8D4", .8), bevel=.05); box((.45, 60, .03), (-3.6, 5, -.09), mat("FFD23A", .5), bevel=0); box((.3, 60, .02), (-2.98, 5, -.09), SH, bevel=0)
for x in (-1.3, 1.3): box((.14, 60, .16), (x, 5, -1.1), STEEL, bevel=.01)
for i in range(30): box((3.8, .4, .12), (0, -22 + i * 1.6, -1.18), mat("7A6A5C", .9), bevel=.02)
for y in (4, 12): cyl(.16, 6, (-8.4, y, 2.9), STEEL); box((3.6, 5.4, .16), (-8.4, y, 6), mat("CFE3FF", .5))
box((.24, 2.3, .8), (-8.4, .5, 3.1), mat("22304F", .4)); cyl(.07, 3.2, (-8.4, .5, 1.4), STEEL)
box((9, 60, 1.1), (7.35, 5, -.65), mat("AEB9C8", .85), bevel=.05)

TR = empty()
# 車体
box((5.0, 13.6, .3), (0, 0, -.18), STEEL, TR); box((4.7, 13.4, .06), (0, 0, 0), mat("CBD6E4", .4, coat=.3), TR); box((.8, 13.2, .03), (.42, 0, .035), mat("8FA6C6", .6), TR, 0)
for s in (-1, 1):
    ys = [(-6.8, 6.8)] if s > 0 else [(-6.8, 4.75), (6.05, 6.8)]
    for a, b in ys:
        box((.18, b - a, 1.5), (s * 2.42, (a + b) / 2, .6), SH, TR, .05); box((.2, b - a, .16), (s * 2.43, (a + b) / 2, .28), BLUE, TR, .02); box((.2, b - a, .07), (s * 2.43, (a + b) / 2, .08), ORG, TR, .01)
box((5, .18, 1.9), (0, 6.75, .8), SH, TR, .05)
# 先頭（顔つき）
def nose():
    n, q, vs, fs = 14, 28, [], []
    for i in range(n + 1):
        u = i / n * .985; w = 2.5 * (1 - u ** 2.6) ** .5 + .02; h = 2.15 * (1 - u ** 1.7) ** .62 + .02
        for j in range(q + 1):
            f = math.pi * j / q; vs.append((-w * math.copysign(abs(math.cos(f)) ** .7, math.cos(f)), -6.8 - 4.4 * u, -.3 + h * math.sin(f) ** .8 + .3 * u * (1 - math.sin(f))))
    for i in range(n):
        for j in range(q): fs.append((i * (q + 1) + j, (i + 1) * (q + 1) + j, (i + 1) * (q + 1) + j + 1, i * (q + 1) + j + 1))
    me = bpy.data.meshes.new("n"); me.from_pydata(vs, [], fs); me.validate(); me.update(); o = bpy.data.objects.new("n", me); sc.collection.objects.link(o); return fin(o, SH, TR)
nose(); box((5, .2, 2.0), (0, -6.78, .75), SH, TR, .05)
NF = Face(TR, 0, -10.35, 1.0, 2.6)
prism([(-1.0, 0), (1.0, 0), (.75, .5), (-.75, .5)], .5, (0, -8.6, 1.72), mat("2B3A55", .1, coat=1), TR, .1).rotation_euler = (.9, 0, 0)

# 座席（3人がけ・2人がけを、ひとまとまりで回す）
ROWS = [4.0, 2.35, .7, -.95, -2.6, -4.25]; ST = []; TB = []
def seats(cx, n, y):
    e = empty((cx, y, 0), TR); w = .72
    for i in range(n):
        x = (i - (n - 1) / 2) * w
        box((.66, .66, .22), (x, -.06, .42), SEAT, e, .07); box((.66, .2, .92), (x, .34, .86), SEAT, e, .08); box((.5, .22, .28), (x, .33, 1.2), SH, e, .06)
        if i: box((.07, .55, .12), (x - w / 2, -.05, .62), INK, e, .02)
    box((n * w * .7, .4, .3), (0, 0, .16), STEEL, e, .03); ST.append((e, cx, y))
    for i in range(n):
        x = (i - (n - 1) / 2) * w; TB.append((box((.52, .4, .05), (0, 0, 0), mat("F6E3C0", .4), TR, .03), cx + x, y))
for y in ROWS: seats(-1.1, 3, y); seats(1.52, 2, y)

# ---------- ごみたち ----------
def can(c): r = empty(); cyl(.22, .52, (0, 0, .26), mat(c, .3, coat=.6), r); cyl(.2, .04, (0, 0, .53), STEEL, r); return r, Face(r, 0, -.2, .32, .52)
def paper(): r = empty(); ball(.27, (0, 0, .26), mat("FFFDF4", .9), r, seg=9); return r, Face(r, 0, -.24, .28, .55)
def bento(): r = empty(); box((.6, .46, .2), (0, 0, .12), INK, r, .04); box((.5, .36, .06), (0, 0, .23), mat("FFF3DC", .6), r, .02); ball(.07, (0, 0, .27), mat("E5383B", .5), r, seg=12); return r, Face(r, 0, -.22, .13, .45, WHITE)
def bottle(): r = empty(); cyl(.17, .5, (0, 0, .25), mat("7BD88F", .2, coat=.6), r, .05); cyl(.08, .14, (0, 0, .56), SH, r); return r, Face(r, 0, -.15, .3, .45)
TRASH = []
for i, (x, y, z) in enumerate([(-1.82, 3.9, .54), (-.4, 3.9, .54), (1.2, 3.95, .54), (.42, 3.0, .06), (-1.1, 2.25, .54), (1.88, 2.25, .54), (-1.82, .6, .54), (.4, .9, .06), (1.2, .6, .54), (-.4, .6, .54), (-1.1, -1.05, .54), (1.88, -1.05, .54), (.42, -1.5, .06), (-1.82, -2.7, .54), (-.4, -2.7, .54), (1.2, -2.7, .54), (.42, -3.7, .06), (-1.1, -4.35, .54), (1.88, -4.35, .54)]):
    r, f = (lambda: can(("FF5A5F", "FFB400", "3A86FF")[i % 3]), paper, bento, bottle)[(i * 3 + i // 4) % 4](); TRASH.append((r, f, x, y, z, random.uniform(-.4, .4)))

# ---------- 人 ----------
CLN = [Person("FF7FA3", "3A2A20", cap="E8447A", k=.86) for _ in range(4)]
BAG = empty((.62, -.2, .1), CLN[0].b); ball(.42, (0, 0, .3), mat("BDEBFF", .3, coat=.5), BAG, (1, 1, 1.05), 20); cyl(.1, .16, (0, 0, .74), mat("7CCBEF", .4), BAG)
ball(.2, (.55, -.42, .6), mat("FFF07A", .8), CLN[2].b, (1.3, .7, .8), 14)
BR = empty((.6, -.35, 0), CLN[3].b); cyl(.04, 1.5, (0, 0, .95), mat("C98B52", .6), BR, v=12); prism([(-.2, 0), (.2, 0), (.1, .34), (-.1, .34)], .16, (0, 0, -.02), mat("FFD23A", .7), BR, .02)
PAX = [Person(c, h, k=.82) for c, h in (("3A86FF", "2B2F3A"), ("FFB400", "5B3A29"), ("2EB872", "2B2F3A"), ("8E6BE8", "8A5A3A"))]
STAR = [ball(.09, (0, 0, 0), mat("FFF27A", .4, emit=1.2), None, seg=8) for _ in range(26)]
SP = [(random.uniform(-2.1, 2.1), random.uniform(-5, 5), random.uniform(.6, 1.7), random.random()) for _ in STAR]

area((-5, -6, 14), (0, 0, 0), 6, 980, (1, .95, .88)); area((6, 2, 11), (0, 1, 0), 5, 520, (.88, .94, 1)); area((-2, -20, 7), (0, -8, 0), 6, 480, (1, .97, .92))

# ---------- 時間割 ----------
C0 = ((0, -.3, .3), (.5, -8.6, 11.2)); NEAR = ((-.5, 1.0, .5), (.2, -4.6, 6.6)); FRONT = ((-.9, -7.5, 1.1), (-3.0, -22.0, 5.0)); PLAT = ((-3.5, 1.4, .6), (-6.2, -10.5, 10.6)); IN = ((0, -.2, .3), (.4, -8.6, 12.6)); LINE = ((-5.35, -4.0, 1.35), (-5.2, -14.6, 3.6)); BOW = ((-3.5, -7.8, 1.2), (-4.5, -23.8, 4.9))
a3, d3 = S[3], D[3]; ACT = [a3, a3 + d3 * .28, a3 + d3 * .56, a3 + d3 * .82]; HOME = S[6] + D[6] * .48; GO = HOME + .35
json.dump(dict(act=ACT, home=HOME, go=GO), open(f"{W}/events.json", "w"))
a2, d2 = S[2], D[2]
def trainy(t):
    if t < GO: return 0
    u = cl((t - GO) / 1.05)
    if u < 1: return -26 * u * u
    v = cl((t - GO - 1.05) / max(.4, END - .12 - GO - 1.05)); return 26 * (1 - v) ** 2

def update(t):
    look(*cams(t, C0, [(S[0] + D[0] * .3, 1.0, NEAR), (S[1] - .15, .75, FRONT), (S[2] - .25, .75, PLAT), (S[3] - .3, .7, IN), (S[4] - .1, .7, LINE), (S[5] - .1, .7, IN), (S[6] - .15, .7, BOW), (HOME, .75, C0)]))
    ty = trainy(t); fresh = t > GO + 1.05; TR.location = (0, ty, 0); NF.set(t, ph=1)
    # ごみ：座席の上ではねて、係の人の袋へ飛びこむ
    sweep = lambda y: ACT[0] + .05 + (5 - y) / 10 * (ACT[1] - ACT[0])
    c0y = 5.2 - 10.4 * ease(t, ACT[0] - .25, ACT[1] - ACT[0] + .35)
    for i, (r, f, x, y, z, ro) in enumerate(TRASH):
        b = .22 * abs(math.sin((t + (.0 if not fresh else -END)) * 6 + i * 1.3)); f.set(t, ph=i); r.scale = (1.4,) * 3; r.rotation_euler = (0, 0, ro)
        u = ease(t, sweep(y), .32)
        if fresh or u <= 0: r.location = (x, y + ty, z + b)
        elif u < 1: r.location = mix((x, y, z), (.9, c0y - .3, .8), u); r.location.z += 1.1 * math.sin(math.pi * u); r.scale = (1.4 - .95 * u,) * 3
        else: r.location = HIDE
    # 座席の回転
    for i, (e, x, y) in enumerate(ST):
        k = back(t, ACT[1] + .05 + (i // 2) * .09, .42) if ACT[1] < t and not fresh else 0; e.rotation_euler = (0, 0, math.pi * k)
        e.location.z = hop(t, ACT[1] + .05 + (i // 2) * .09, .4, .16) + (hop(t, S[5] + .5 + (i // 2) * .1, .35, .15))
    # テーブル
    for i, (o, x, y) in enumerate(TB):
        a = ACT[2] + .02 + (i // 5) * .05; k = ease(t, a, .18) * (1 - ease(t, ACT[3] - .02 + (i // 5) * .02, .18)); o.location = (x, y - .62, .95) if k > .02 else HIDE; o.scale = (max(k, .01), max(k, .01), 1)
    # 係の人
    clean = S[3] - .3 < t < S[4] + .15
    for i, p in enumerate(CLN):
        if S[2] + d2 * .52 < t <= S[3] - .3:
            u = ease(t, a2 + d2 * .56 + i * .1, .75); q = mix((-4.4, 1.2 - i * 1.0, -.1), (-4.4 if u < .5 else -4.4, 5.4, -.1), min(1, u * 1.5)); q = mix(q, (-.6, 5.4, .02), max(0, u * 1.5 - .7) / .8 if u > .47 else 0)
            p.set(t, q, .9 if u > .47 else 2.4 * (0 < u), 1 if 0 < u < 1 else 0, hop(t, a2 + d2 * .56 - .3, .3, .3), ph=i)
        elif clean:
            if i == 0: y = c0y; p.set(t, (.42, y if t < ACT[1] + .1 else -5.7, .03), 0, 1 if t < ACT[1] else 0, ph=0)
            elif i == 1: y = 5.2 - 9.0 * ease(t, ACT[1] - .1, ACT[2] - ACT[1] + .1); p.set(t, (.42, y, .03) if ACT[1] - .25 < t < ACT[2] + .05 else HIDE, .3 * math.sin(t * 9), 1, ph=1)
            elif i == 2: y = 5.2 - 8.0 * ease(t, ACT[2] - .1, ACT[3] - ACT[2] + .1); p.set(t, (.42, y, .03) if ACT[2] - .05 < t < ACT[3] + .05 else HIDE, .7 * math.sin(t * 14), 1, ph=2)
            else: y = 5.2 - 9.0 * ease(t, ACT[3] - .1, S[4] - ACT[3] + .1); p.set(t, (.42, y, .03) if t > ACT[3] - .05 else HIDE, .5 * math.sin(t * 16), 1, ph=3)
        elif S[4] + .15 <= t < S[5] + .35:
            g = S[4] + D[4] * .32 + i * .3; p.set(t, (-7.1 + i * 1.16, -4.0, -.1), .1, 0, hop(t, g, .36, .5) + hop(t, S[4] + D[4] * .85, .35, .3), ph=i * .4)
        elif S[5] + .35 <= t < HOME + .65:
            bow = .62 * ease(t, S[6] + .55, .3) * (1 - ease(t, S[6] + 1.35, .3)); p.set(t, (-6.3 + i * 1.0, -10.4, -.1), .1, 0, hop(t, S[6] + .15 + i * .08, .35, .3), ph=i * .4, bow=bow)
        else: p.set(t, HIDE)
    # お客さん：降りる → 並んで待つ
    for i, p in enumerate(PAX):
        if S[1] + .9 < t < S[3] + .4:
            a = a2 - .05 + i * .22; u = ease(t, a, .9); q = mix((-1.0, 5.4, .02), (-6.9 + i * .3, 4.6 - i * 1.75, -.1), u) if t > a else HIDE
            p.set(t, q, -.6 + .5 * u, 1 if u < 1 else 0, hop(t, a2 + d2 * .32 + i * .1, .35, .35), ph=i)
        else: p.set(t, HIDE)
    # きらきら
    on = S[5] - .1 < t < S[6] + .3
    for o, (x, y, z, q) in zip(STAR, SP):
        u = (t * 1.1 + q) % 1; o.location = (x, y, z + .4 * u) if on else HIDE; s = 1.5 * math.sin(math.pi * u) ** 3 + .001; o.scale = (s, s, s)

run(update, {f"n{i}": (-7.1 + i * 1.16, -4.0, 2.35) for i in range(4)})
