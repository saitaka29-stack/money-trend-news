"""銭湯。壁の富士山が主役。色あせる→絵の下にお店の広告が並ぶ→コインが絵の具になって塗り直される"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from kit import *

TILE, SH, WOOD, NAVY = mat("E9F6F5", .25, coat=.5), mat("FFFFFF", .35, coat=.3), mat("C98A4B", .55), mat("22304F", .5)
# 塗り直しで色が変わる素材（きれいな色, 色あせた色）
PAL = {k: (own(a), a, b) for k, a, b in (("sky", "6CC9F5", "C9C6BC"), ("fuji", "2F6BE0", "8D929C"), ("snow", "FFFFFF", "DAD6CC"), ("sea", "1E9BD7", "A5AAA8"), ("pine", "1FA35B", "8F9484"), ("sun", "FF5A4D", "B9A79C"), ("cloud", "FFFFFF", "D8D5CC"))}
P = {k: v[0] for k, v in PAL.items()}
GROUT = mat("BFDCDB", .6)
box((60, 60, .3), (0, 5, -.45), mat("4FB7B3", .9), bevel=0); box((60, .2, 60), (0, 16, 8), mat("8ED8E8", .9, emit=.35), bevel=0)
box((9.2, 13, .3), (0, 1.2, -.15), TILE, bevel=.05); box((9.2, .3, 10.4), (0, 6.6, 5.1), TILE, bevel=.05)
for x in (-4.65, 4.65): box((.3, 4.6, 3.4), (x, 4.4, 1.7), TILE, bevel=.05)
for i in range(-6, 7): box((.03, 12.8, .02), (i * .72, 1.2, .005), GROUT, bevel=0); box((.03, .02, 10.2), (i * .72, 6.44, 5.1), GROUT, bevel=0)
for j in range(18): box((9.1, .03, .02), (0, -5 + j * .72, .005), GROUT, bevel=0)
for j in range(14): box((9.1, .02, .03), (0, 6.44, .3 + j * .72), GROUT, bevel=0)
box((9.6, .7, .35), (0, 6.5, 10.35), WOOD, bevel=.08)

# 絵：額ぶち・空・海・雲・松
Y = 6.3; Z0 = 3.75
box((8.5, .25, 5.9), (0, Y + .1, Z0 + 2.75), WOOD, bevel=.1); box((8.1, .1, 5.5), (0, Y - .03, Z0 + 2.75), P["sky"], bevel=.02)
box((8.1, .22, 1.0), (0, Y - .1, Z0 + .5), P["sea"], bevel=.03)
for i in range(7): box((.8 + .3 * (i % 3), .05, .06), (-3.2 + i * 1.08, Y - .23, Z0 + .3 + .22 * (i % 3)), P["snow"], bevel=.02)
cyl(.52, .1, (-3.0, Y - .12, Z0 + 4.55), P["sun"], rot=(math.pi / 2, 0, 0), bevel=.03)
CLD = []
for x, z, k in ((2.7, 4.5, 1), (-2.9, 2.5, .8), (3.2, 2.2, .7)):
    e = empty((x, Y - .12, Z0 + z)); CLD.append((e, x)); [ball(.42 * k * q, (d * k, 0, h * k), P["cloud"], e, (1, .3, .8)) for d, h, q in ((-.45, 0, .8), (0, .15, 1.1), (.5, 0, .85))]
for x, k in ((-3.45, 1.0), (3.5, .85)):
    cyl(.09 * k, 1.0 * k, (x, Y - .3, Z0 + .75), WOOD)
    for h, r in ((.75, .62), (1.12, .48), (1.45, .33)): ball(r * k, (x, Y - .3, Z0 + .45 + h * k), P["pine"], None, (1, .4, .55))
# 富士山くん
FUJ = empty((0, Y - .3, Z0 + .55))
prism([(-2.55, 0), (2.55, 0), (1.75, .75), (1.1, 1.7), (.55, 2.85), (-.55, 2.85), (-1.1, 1.7), (-1.75, .75)], .5, (0, 0, 0), P["fuji"], FUJ, .1)
prism([(-.55, 2.92), (.55, 2.92), (1.02, 1.95), (.72, 1.72), (.42, 2.02), (.1, 1.66), (-.22, 2.02), (-.55, 1.68), (-1.02, 1.95)], .62, (0, 0, 0), P["snow"], FUJ, .07)
FF = Face(FUJ, 0, -.34, 1.12, 2.35)

# 湯船とお湯
WAT = mat("5FD0EA", .08, coat=1, emit=.12); BLUE = mat("2F8FC4", .3, coat=.5)
box((8.9, .5, 1.25), (0, .75, .62), BLUE, bevel=.12); box((9.0, .62, .18), (0, .75, 1.3), SH, bevel=.07)
box((8.9, 5.2, .9), (0, 3.6, .5), WAT, bevel=0)
RIP = [torus(1, .035, (0, 0, .97), SH, rot=(0, 0, 0)) for _ in range(6)]
DROP = [ball(random.uniform(.09, .24), HIDE, mat("9BE8F7", .1, coat=1, emit=.25), seg=14) for _ in range(46)]
STEAM = [ball(random.uniform(.18, .34), HIDE, mat("FFFFFF", .9, emit=.35), seg=14) for _ in range(0)]
# 入浴客（後ろ向き⇔前向き）
GUEST = []
for x, y, c in ((-2.6, 1.9, "FFCF9E"), (2.65, 2.0, "FFDDB8"), (-.95, 1.75, "E8B07E"), (1.05, 1.8, "FFCF9E")):
    r = empty((x, y, .9)); sk = mat(c, .5); ball(.56, (0, 0, -.12), sk, r, (1.05, .85, .8)); ball(.47, (0, 0, .68), sk, r, seg=32)
    ball(.49, (0, .07, .78), mat(random.choice(("2B2B2B", "6A3B22", "3B2417")), .6), r, (1, .97, .92), 32); box((.62, .5, .14), (0, 0, 1.27), SH, r, .06); box((.63, .1, .15), (0, -.1, 1.27), mat("FF6B6B", .5), r, .03)
    GUEST.append((r, Face(r, 0, -.43, .64, 1.05), x))
# 手前の桶
OKE = empty((-2.9, -.9, 0)); cyl(.55, .5, (0, 0, .27), mat("FFD23F", .4, coat=.4), OKE, .05); cyl(.45, .06, (0, 0, .52), mat("D9A514", .5), OKE); OF = Face(OKE, 0, -.55, .3, .85)

# お店の広告5枚（目と口つき。下から飛び出す）
AD = []
for i, (n, c) in enumerate((("とうふ", "2EC4B6"), ("床屋", "FF5A5F"), ("パン", "FF9F1C"), ("魚", "3A86FF"), ("くすり", "8338EC"))):
    r = empty(); box((1.5, .16, 1.45), (0, 0, 0), SH, r, .06); box((1.38, .14, 1.33), (0, -.03, 0), mat(c, .45, coat=.3), r, .05)
    text(n, .5 if len(n) < 3 else .42, (0, -.13, .3), WHITE, r); AD.append((r, Face(r, 0, -.13, -.25, 1.05), -3.2 + i * 1.6))
AZ = 2.72
# 絵かきさん（ゴンドラで上下する）
PNT = person("FF7F11", None, .95); cyl(.46, .16, (0, 0, 1.92), mat("FFFFFF", .5), PNT[1], .05); ball(.42, (0, 0, 1.95), mat("FFFFFF", .5), PNT[1], (1, 1, .6))
BRS = empty((.62, -.25, 1.0), PNT[1]); cyl(.06, .9, (0, 0, .3), WOOD, BRS); cyl(.13, .2, (0, 0, .8), mat("C9CED6", .3, .8), BRS); BT = ball(.2, (0, 0, 1.0), P["sun"], BRS, (.8, .8, 1.3))
GON = empty(); box((1.7, .8, .12), (0, 0, -.06), WOOD, GON); BUC = cyl(.24, .35, (-.6, -.15, .2), mat("FFD23F", .4), GON)
for x in (-.75, .75): line([(x, .0, 0), (x, .0, 9)], .03, NAVY, GON)
COIN = [coin(.27) for _ in range(10)]; TAGS = []
for i in range(5):
    e = empty(); box((.95, .12, .55), (0, 0, 0), mat("FFE03A", .45, emit=.2), e, .08); text("¥", .5, (0, -.08, 0), mat("B4232A", .5), e); TAGS.append(e)

area((-5, -6, 13), (0, 4, 3), 5, 1020, (1, .96, .9)); area((6, -6, 8), (0, 5, 4), 5, 540, (.9, .95, 1)); area((0, 2, 11), (0, 6, 5), 4, 240, (1, .95, .85))

f3 = lambda i, k: S[i] + D[i] * k
C0 = ((0, 6, 5.0), (0, -7.2, 5.2)); WIDE = ((0, 5, 4.35), (0, -15.0, 7.0)); LOW = ((0, 5.6, 4.5), (0, -9.8, 4.6)); ADS = ((0, 6, 3.95), (0, -11.2, 4.9)); BATH = ((0, 6, 4.35), (0, -9.8, 6.0))
LEAP, HOMEW = f3(0, .66), f3(1, .60); FADE = f3(2, .1); POP = [f3(3, .44) + i * .24 for i in range(5)]; PAY = f3(4, .28); PAINT = f3(4, .45); LOOK = f3(5, .05); TAGT = f3(6, .27); HOME = f3(6, .62)
MOVES = [(LEAP - .15, .7, WIDE), (S[2] - .2, .8, LOW), (S[3] - .1, .8, ADS), (S[4] - .1, .8, WIDE), (S[5] - .1, .8, BATH), (S[6] - .05, .7, ADS), (HOME, 1.3, C0)]
json.dump(dict(leap=LEAP, home=HOMEW, fade=FADE, pop=POP, pay=PAY, paint=PAINT, look=LOOK, tag=TAGT, end=HOME), open(f"{W}/events.json", "w"))
WALLP = Vector((0, Y - .3, Z0 + .55)); TUB = Vector((0, 3.7, .35)); LAND = LEAP + .75

def update(t):
    look(*cams(t, C0, MOVES))
    old = ease(t, FADE, 1.6) * (1 - ease(t, PAINT, 1.7))
    for m, a, b in PAL.values(): tint(m, a, b, old)
    for i, (e, x) in enumerate(CLD): e.location.x = x + .22 * math.sin(t * 2 * math.pi / END * 2 + i * 2)
    # 富士山：お湯に飛び込んで、絵に戻る
    e1 = cl((t - LEAP) / .75); e2 = cl((t - HOMEW) / .7); q = e1 * e1 * (3 - 2 * e1) - e2 * e2 * (3 - 2 * e2)
    p = WALLP.lerp(TUB, q); air = 1.3 * math.sin(math.pi * e1) + 1.0 * math.sin(math.pi * e2)
    bob = .1 * math.sin((t - LAND) * 5) if LAND < t < HOMEW else 0
    FUJ.location = p + Vector((0, -.9 * math.sin(math.pi * e1) - .9 * math.sin(math.pi * e2), air * (.9 if q < 1 else 0) + bob))
    peek = (hop(t, .15, 1.0, 1) + hop(t, 1.25, .75, 1)) if t < LEAP else 0
    nod = hop(t, S[5] + .1, .5, .5) + hop(t, f3(6, .05), .45, .6) + hop(t, f3(6, .75), .5, .6)
    FUJ.rotation_euler = (.16 * peek + .1 * nod, .05 * math.sin(t * 4) * (1 - old) + (.12 * math.sin(t * 6) if LAND < t < HOMEW else 0) + 2 * math.pi * (e1 * e1 * (3 - 2 * e1) if 0 < e1 < 1 else 0) * 0, 0)
    FUJ.location.y -= .5 * peek + .35 * nod; k = 1 + .06 * peek + .05 * nod - .06 * old; sq = hop(t, LAND, .35, .14); FUJ.scale = ((k + sq) * (1 - .12 * q), k, (k - sq) * (1 - .12 * q)); FF.set(t, old > .45, 1)
    # 水しぶき・波紋・湯気
    rnd = random.Random(3)
    for i, o in enumerate(DROP):
        a, v, h, dl = rnd.uniform(-math.pi, math.pi), rnd.uniform(.8, 2.8), rnd.uniform(4.5, 8.5), rnd.uniform(0, .12)
        T0 = LAND if i % 3 else HOMEW; u = t - T0 - dl + .12; pw = 1 if i % 3 else .6
        z = .9 + h * pw * u - 7.5 * u * u; o.location = (v * pw * 1.6 * math.cos(a) * min(u, 1.2), 3.5 + v * .6 * math.sin(a) * u, z) if 0 < u < 1.3 and z > .85 else HIDE
    for i, o in enumerate(RIP):
        big = 0 < t - LAND - i * .2 < 1.4; u = (t - LAND - i * .2) / 1.4 if big else (t * .35 + i / 6) % 1
        g = GUEST[i % 4][0].location; o.location = (0, 3.6, .97) if big else (g.x, g.y + .0, .965); s = .4 + (2.4 if big else .75) * u; o.scale = (s, s * .6, 1.2 * (1 - u) + .02)
    for i, o in enumerate(STEAM):
        u = (t / END * 6 + i * .37) % 1; o.location = (-3.7 + i * .93 + .2 * math.sin(u * 6 + i), 2.6 + (i % 3) * .8, 1.0 + 2.0 * u); o.scale = (math.sin(math.pi * u) * .75 + .01,) * 3
    # 入浴客：ふり返って壁を眺める
    for i, (r, f, x) in enumerate(GUEST):
        b = ease(t, LOOK + i * .1 - .1, .4) - ease(t, HOME + .1, .5) + (ease(t, S[1] - .1, .3) - ease(t, S[2] - .1, .4) if 0 else 0)
        r.rotation_euler = (-.12 * b, 0, math.pi * b * (1 if x < 0 else -1)); r.location.z = .9 + .04 * math.sin(t * 3 + i) + hop(t, LAND + .1, .5, .55) + hop(t, LOOK + .5 + i * .2, .35, .15); f.set(t, ph=i)
        # 富士山が湯に入る間は左右によける
        r.location.x = x + (-1 if x < 0 else 1) * (.75 if abs(x) < 2 else .55) * (ease(t, LEAP + .1, .5) - ease(t, HOMEW + .4, .5)) + (.0)
    OKE.location.z = hop(t, LAND + .15, .4, .45); OKE.rotation_euler = (0, 0, .25 * math.sin(t * 2)); OF.set(t, ph=2)
    # 広告
    for i, (r, f, x) in enumerate(AD):
        u = back(t, POP[i], .4) if t < HOME else 1 - ease(t, HOME + .15 + i * .05, .5); z = AZ - 2.9 * (1 - u)
        r.location = (x, Y - .15, z + hop(t, PAY + i * .12, .3, .16) + hop(t, TAGT + i * .1, .3, .14)) if u > .01 else HIDE; r.scale = (1 + hop(t, POP[i] + .1, .3, .14),) * 3; f.set(t, ph=i)
    # コインが広告→バケツへ
    ps = keyed(t, [(S[4] - .2, (2.9, 0, 11.5)), (S[4] + .5, (2.9, 0, 6.2)), (PAINT, (2.9, 0, 6.2)), (PAINT + .55, (-2.6, 0, 7.6)), (PAINT + 1.05, (2.3, 0, 7.0)), (PAINT + 1.6, (-2.7, 0, 5.4)), (S[5] - .1, (-2.7, 0, 5.4)), (S[5] + .6, (-2.7, 0, 12.5))])
    s1 = keyed(t, [(S[1] + D[1] * .0, (2.5, 0, 12.0)), (f3(1, .22), (2.5, 0, 6.3)), (f3(1, .5), (-2.3, 0, 7.2)), (f3(1, .72), (2.4, 0, 6.0)), (S[2] - .2, (2.6, 0, 6.0)), (S[2] + .5, (2.6, 0, 12.5))]) if t < S[3] else ps
    show = S[1] < t < S[2] + .6 or S[4] - .25 < t < S[5] + .7; GON.location = (s1[0], Y - 1.0, s1[2] - 1.3) if show else HIDE; PNT[0].location = GON.location
    wk = PAINT - .1 < t < PAINT + 1.7 or f3(1, .2) < t < f3(1, .75); walk(PNT, t, .15 if wk else 0); BRS.rotation_euler = (0, (.9 * math.sin(t * 15) if wk else .15 * math.sin(t * 3)), 0)
    PNT[0].rotation_euler = (0, 0, .35 * (1 if s1[0] < 0 else -1)); PNT[2].set(t, ph=2)
    for i, e in enumerate(COIN):
        a = PAY + i * .1; u = cl((t - a) / .7); src = Vector((AD[i % 5][2], Y - .5, AZ + .3)); dst = GON.location + Vector((-.6, -.15, .4))
        e.location = src.lerp(dst, u * u * (3 - 2 * u)) + Vector((0, -.6 * math.sin(math.pi * u), 1.3 * math.sin(math.pi * u))) if 0 < u < 1 else HIDE; e.rotation_euler = (0, 0, t * 9 + i)
    for i, e in enumerate(TAGS):
        u = back(t, TAGT + i * .1, .35) - ease(t, HOME, .3); e.location = (AD[i][2] + .38, Y - .5, AZ + .78 + .05 * math.sin(t * 6 + i)) if t > TAGT + i * .1 and u > .02 else HIDE; e.scale = (max(.01, u),) * 3; e.rotation_euler = (0, .15 * math.sin(t * 5 + i), 0)

run(update, dict(fuji=(0, 6, 7.4), tub=(0, 3.5, 2.6), ads=(0, 6.1, 3.7), bucket=(2.3, 5.3, 5.2)))
