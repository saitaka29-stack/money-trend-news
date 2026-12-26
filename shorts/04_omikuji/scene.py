"""おみくじ：海の鳥居に巨大な「凶」が落ちてくる → 日本地図 → 宮司さんと雑誌 → おみくじが雑誌を助ける"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "../common"))
from wafu import *
sky(DUSK, .8); sea = Sea(); sun((1.0, 0, -.7), 3.0, (1, .87, .72)); torii((0, 8, 0), 1, "運勢神社"); fuji()
kumo((-13, 60, 17), 2.6); kumo((13, 70, 25), 3, seed=2); kumo((9, 60, 12), 1.5, seed=5); rocks((5.4, 14, 0))
PAPER, INK, AKA = mat("FFF8E8", .7), mat("3A2E33", .6), mat("D8302A", .5, emit=.1)

def omikuji(k=1, luck=("凶", "大吉"), paper=PAPER):
    r = empty(); r.scale = (k,) * 3
    box((1.3, .09, 2.5), (0, 0, 1.25), paper, r, .03)
    for x in (-.58, .58): box((.03, .1, 2.3), (x, -.004, 1.25), AKA, r, 0)
    for z in (.1, 2.4): box((1.18, .1, .03), (0, -.004, z), AKA, r, 0)
    w = [text(s, .62 if len(s) == 1 else .5, (0, -.06, 2.02), m, r) for s, m in zip(luck, (INK, AKA))]
    for i in range(6): box((.025, .1, .3 + .1 * (i * 7 % 3)), (-.4 + i * .16, -.004, .42), INK, r, 0)
    return r, Face(r, 0, -.07, 1.35, 1.1), w
def luck(w, good): w[0].hide_render = good; w[1].hide_render = not good
OMI, OF, OW = omikuji(2.1); O2, O2F, O2W = omikuji(.95)
SP, SP2 = Splash(60, 1.4, 9, size=.15), Splash(30, .7, 5, 5, .1)
for s in (0,): pass
# 10枚のおみくじ：7枚が赤くなる
TEN = [(omikuji(.5, ("吉", "吉")), omikuji(.5, ("吉", "吉"), mat("FF7A6B", .6)), i) for i in range(10)]
for a, b, i in TEN: luck(a[2], False); luck(b[2], False)
def tenpos(i): r = [(0, 4), (4, 3), (7, 3)][0 if i < 4 else 1 if i < 7 else 2]; return ((i - r[0] - (r[1] - 1) / 2) * 1.02, 0, [4.3, 2.75, 1.2][0 if i < 4 else 1 if i < 7 else 2])

# 日本地図（南の海の上に別に置く）
MY = -62; K = .37
def geo(lon, lat, z=.2): return ((lon - 137) * K * .81, MY + (lat - 36.4) * K, z)
for poly in json.load(open(os.path.join(HERE, "../common/japan.json"))):
    for m, d, z in ((mat("F3DFB4", .8), .06, .02), (mat("7DBB63", .8), .14, .12)):
        cu = bpy.data.curves.new("j", "CURVE"); cu.dimensions = "2D"; cu.fill_mode = "BOTH"; cu.extrude = d; cu.bevel_depth = .02 if d > .1 else .05
        sp = cu.splines.new("POLY"); sp.points.add(len(poly) - 1); sp.use_cyclic_u = True
        for p, (lo, la) in zip(sp.points, poly): g = geo(lo, la); p.co = (g[0], g[1], 0, 1)
        o = bpy.data.objects.new("j", cu); sc.collection.objects.link(o); cu.materials.append(m); o.location.z = z
YAMA = (131.7, 34.2)
TOWN = [(141.3, 43.0), (143.3, 42.9), (140.7, 40.7), (141.0, 38.4), (140.1, 39.6), (139.0, 37.8), (139.7, 35.8), (138.2, 36.5), (136.7, 36.5), (137.0, 35.1), (135.7, 35.0), (136.0, 33.9), (133.5, 33.7), (133.0, 35.3), (130.6, 33.4), (130.7, 31.7)]
MT = [torii(geo(*c), .085, detail=False) for c in TOWN]; TH = []
for c in TOWN:
    a, b = Vector(geo(*c, .35)), Vector(geo(*YAMA, .4)); L = (a - b).length
    o = line([tuple(b.lerp(a, i / 24) + Vector((0, 0, .32 * L * math.sin(math.pi * i / 24)))) for i in range(25)], .028, mat("FF3B30", .5, emit=.7)); TH.append(o)
def hako(k):
    r = empty(); r.scale = (k,) * 3; cyl(.55, 1.5, (0, 0, .75), SHU, r, .05, (0, 0, math.pi / 6), 6); cyl(.58, .12, (0, 0, 1.5), KIN, r, .02, (0, 0, math.pi / 6), 6); cyl(.58, .12, (0, 0, .06), KIN, r, .02, (0, 0, math.pi / 6), 6)
    cyl(.09, .02, (0, 0, 1.57), KURO, r, 0); box((.7, .06, .72), (0, -.47, .76), PAPER, r, .03); return r, Face(r, 0, -.52, .78, .85)
HM, HMF = hako(.55); BOX, BF = hako(1.7)

# 宮司さんと雑誌
DECK = empty((-.9, 0, 0)); box((4.3, 1.7, .3), (.9, 0, .1), mat("A9764A", .6), DECK, .04)
for i in range(8): box((.02, 1.7, .02), (-.9 + i * .5, 0, .255), mat("7A5232", .7), DECK, 0)
GU, GB, GF = hito("FFFFFF", style="eboshi"); cyl(.5, .52, (0, 0, .36), mat("5BB4C4", .6), GB, .1)
MAG = empty(); box((1.1, .16, 1.45), (0, 0, .73), mat("F0668C", .5, coat=.3), MAG, .04); box((1.02, .12, 1.4), (.06, .06, .73), PAPER, MAG, .01)
box((1.02, .04, .34), (0, -.08, 1.18), PAPER, MAG, .02); text("女性の自立", .2, (0, -.115, 1.18), mat("C22A56", .5), MAG); MF = Face(MAG, 0, -.1, .62, 1.0)
def coin():
    o = cyl(.2, .06, HIDE, mat("F5BE35", .25, metal=.6, emit=.15), None, .015, v=24); return o
OUT = [coin() for _ in range(8)]; RAIN = [coin() for _ in range(22)]
# 舟
BOAT = empty(); prism([(-2.1, .62), (2.1, .62), (1.55, -.15), (-1.55, -.15)], 1.35, (0, 0, .1), mat("B97F4C", .6), BOAT, .08); box((4.0, 1.42, .1), (0, 0, .72), mat("8A5A36", .6), BOAT, .03)
FLAG = box((.05, .05, 2.6), (-1.85, 0, 1.8), mat("8A5A36", .6), BOAT); 

a4, a6 = S[4], S[6]; d0 = S[0] + D[0] * .36; RED = S[0] + D[0] * .58; d6 = a6 + D[6] * .47; SHOT = d6 + 1.55
C0 = ((0, 8, 4.3), (0, -10.5, 2.4)); CT = ((0, 0, 3.0), (0, -11.6, 3.0)); CM = ((.25, MY + .1, 0), (.25, MY - 6.2, 9.6)); CY = ((-1.2, MY - .2, .2), (-1.05, MY - 5.2, 5.6))
C2 = ((-.1, 0, 2.05), (0, -8.6, 2.5)); C3 = ((.2, -.6, 1.7), (.2, -8.4, 2.6)); C4 = ((.1, -.5, 2.4), (.2, -9.6, 2.5)); C5 = ((0, 3, 2.7), (0, -9.0, 2.6))
json.dump(dict(red=RED, shot=SHOT, d6=d6, box=d6), open(f"{W}/events.json", "w"))
def vis(o, on, p): o.location = p if on else HIDE
def update(t):
    sea.set(t)
    if t < S[1] - .12: look(*cams(t, C0, [(d0, .7, CT)]))
    elif t < S[2] - .12: look(*cams(t, CM, [(S[1] + D[1] * .5, 1.3, CY)]))
    else: look(*cams(t, C2, [(S[3] - .1, .8, C3), (a4 - .1, .5, C4), (S[5] - .12, .01, C5), (d6 - .5, .8, C0)]))
    # 巨大な「凶」：先頭で落下、最後に箱から飛び出して画面の外へ
    luck(OW, False); f = ease(t, d0 - .15, .4)
    if t < d0 + .4: vis(OMI, True, (0, 1.5, (9 - 9.4 * min(1, (t / .33)) ** 2) + .25 * math.sin(max(0, t - .33) * 16) * math.exp(-max(0, t - .33) * 4) - 7 * f)); OMI.rotation_euler = (0, .1 * math.sin(t * 5) * math.exp(-t * 1.2), 0)
    elif t > SHOT: u = t - SHOT; vis(OMI, u < 1.2, (0, 4.2, 2.0 + 15 * u)); OMI.rotation_euler = (0, 0, 0)
    else: vis(OMI, False, 0)
    sc_ = 2.1 * (1 if t < 5 else ease(t, SHOT, .25)); OMI.scale = (max(.01, sc_),) * 3; OF.set(t, sad=True)
    if t < a4: SP.set(t, .3, 0, 1.2)
    else: SP.set(t, d6, 0, 4.0)
    # 10枚
    for a, b, i in TEN:
        u = back(t, d0 + .3 + i * .05, .35); on = d0 + .3 + i * .05 < t < S[1] - .1; red = i < 7 and t > RED + i * .07
        p = Vector(tenpos(i)) + Vector((0, 0, .06 * math.sin(t * 5 + i) + (hop(t, RED + i * .07, .35, .35) if i < 7 else 0)))
        vis(a[0], on and not red, p); vis(b[0], on and red, p)
        for q in (a, b): q[0].scale = (.5 * max(.01, u),) * 3; q[1].set(t, sad=i >= 7 and t > RED, ph=i)
    # 地図
    for i, (o, c, th) in enumerate(zip(MT, TOWN, TH)):
        k = .085 * max(.001, back(t, S[1] - .1 + i * .05, .35)); o.scale = (k,) * 3
        g = ease(t, S[1] + D[1] * .52 + i * .02, .6); th.data.bevel_factor_start = 1 - g; th.hide_render = g < .01
    u = back(t, S[1] + D[1] * .74, .35); HM.location = Vector(geo(*YAMA, .24)) + Vector((0, 0, hop(t, S[1] + D[1] * .74, .5, .8))); HM.scale = (.55 * max(.001, u) * 1.3,) * 3; HMF.set(t)
    # 宮司さん・雑誌
    land = S[2] - .2 < t < S[5] - .12; vis(DECK, land, (-.9, 0, 0)); pan = S[3] < t < a4 + .4
    GU.location = (-1.0 + .05 * math.sin(t * 40) * pan, 0, .26) if land else HIDE; GB.location.z = hop(t, S[2] + D[2] * .55, .4, .4) + abs(math.sin(t * 9)) * (.12 if pan else .25 if a4 + .5 < t < S[5] else 0); GF.set(t, sad=pan)
    GB.rotation_euler = (0, 0, .35 if t > S[2] + D[2] * .45 else 0)
    mb = S[2] + D[2] * .55
    if land:
        e = ease(t, S[3] + .1, .4); sink = .62 * ease(t, S[3] + .6, 2.4); up = back(t, a4 + .25, .45) if t > a4 + .25 else 0
        z = .28 * (1 - e) + 1.0 * math.sin(math.pi * e) - sink * (1 if t < a4 + .25 else 0) + (-1.0 + 3.05 * up if t > a4 + .25 else 0)
        MAG.location = (.95 - .1 * e, -1.6 * e, z) if t > mb else HIDE; MAG.scale = (max(.01, back(t, mb, .35)) * 1.05,) * 3; MAG.rotation_euler = (0, .16 * ease(t, S[3] + .8, 1.) * (t < a4 + .25), 0)
        if t < S[3]: MAG.location.x = .9; box_ = 0
        O2.location = (.85, -1.55, -2.35 + 2.25 * up) if up else HIDE
        if t < S[3] + .3 and t > mb: MAG.location.x = .78
    elif S[5] - .12 <= t:
        s = ease(t, a6 + .1, 1.7); bob = .07 * math.sin(t * 3.2); x = -1.1 + 1.1 * ease(t, S[5] - .4, 2.4)
        BP = Vector((x + 1.2 * s, 2.4 + 34 * s * s, bob)); 
        MAG.location = BP + Vector((-.95, -.1, .76 + abs(math.sin(t * 6)) * .1)); O2.location = BP + Vector((.75, -.1, .76 + abs(math.sin(t * 6 + 1.2)) * .1)); MAG.scale = (1.05,) * 3; MAG.rotation_euler = (0, 0, 0)
        if t > d6 + .1: MAG.location = O2.location = HIDE
        BOAT.location = BP if t < d6 + .1 else HIDE; BOAT.rotation_euler = (0, .03 * math.sin(t * 3.2 + 1), 0)
    else: MAG.location = O2.location = HIDE
    if t < S[5] - .12: BOAT.location = HIDE
    MF.set(t, sad=S[3] + .1 < t < a4 + .35, ph=1); good = t > a4 + .75; luck(O2W, good); O2F.set(t, ph=2)
    O2.rotation_euler = (0, 0, 2 * math.pi * ease(t, a4 + .55, .5)); O2.scale = (.95,) * 3
    if t > a4 - 1: SP2.set(t, a4 + .28, .85, -1.3)
    else: SP2.set(t, S[3] + .5, .85, -1.3)
    if t > S[5] - .1: SP2.set(0, 9, 0, 0)
    for i, o in enumerate(OUT):
        u = t - S[3] - .55 - i * .13; z = 1.6 + 4.5 * u - 7 * u * u; q = -1 if i % 2 else 1
        o.location = (.85 + q * (.5 + i * .09) * u * 1.6, -1.5 - .8 * u, z) if u > 0 and z > -.2 else HIDE; o.rotation_euler = (t * 8 + i, t * 5, i)
    for i, o in enumerate(RAIN):
        u = t - a4 - .75 - (i * .37 % 1.3); z = 6.2 - 4.8 * u; o.location = (-1.9 + (i * .618 % 1) * 4, -1.7 + (i * .41 % 1) * 2.4, z) if u > 0 and z > -.2 and t < S[5] - .12 else HIDE; o.rotation_euler = (t * 7 + i, t * 4 + i, 0)
    # 最後の箱
    if t > d6: u = back(t, d6, .45); q = ease(t, SHOT + .55, .55); sh = d6 + .55 < t < SHOT; BOX.location = (.12 * math.sin(t * 38) * sh, 4.2, -2.9 + 3.0 * u - 3.4 * q); BOX.rotation_euler = (0, .13 * math.sin(t * 31) * sh, 0)
    else: BOX.location = HIDE
    BF.set(t)
run(update, dict(yama=geo(*YAMA, 1.6), tokyo=geo(139.7, 35.8, .7), kyoto=geo(135.7, 35.0, .7), mag=(.8, -1.3, 1.9)))
