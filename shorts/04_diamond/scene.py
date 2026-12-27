"""婚約指輪のダイヤ。プロポーズ → 花嫁20人 → 広告の看板 → 石と愛の証 → 指輪が広がる → 最初へ。
日英で同じシーンを使う。看板の文字だけ LANG2=en で切り替える。"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from kit import *
EN = os.environ.get("LANG2") == "en"

GOLD = mat("F5B82E", .22, metal=.55, coat=.6); SKIN = mat("FFCF9E", .5); DRESS = mat("FFFFFF", .5, emit=.12)
RED = mat("FF3D6E", .3, coat=.6, emit=.15); NAVY = mat("27407A", .5)
GEM = [mat(c, .12, coat=1, emit=.35) for c in ("8FE3FF", "C9F3FF", "5CC8F5", "E9FBFF")]

def gem(parent, r=1., loc=(0, 0, 0)):
    """横から見たブリリアントカット。面ごとに色を変えてきらっと見せる"""
    n = 8; ring = lambda rr, z, o=0: [(rr * math.cos(2 * math.pi * (i + o) / n), rr * math.sin(2 * math.pi * (i + o) / n), z) for i in range(n)]
    vs = ring(.62 * r, .42 * r, .5) + ring(r, .1 * r) + ring(r, 0) + [(0, 0, -.95 * r)]
    fs = [tuple(range(n))]; mi = [3]
    for i in range(n):
        j = (i + 1) % n
        fs += [(i, n + i, n + j), (i, n + j, j), (n + i, 2 * n + i, 2 * n + j, n + j), (2 * n + i, 3 * n, 2 * n + j)]
        mi += [i % 2, 2 + i % 2, 3, (i * 3 + 2) % 3]
    me = bpy.data.meshes.new("g"); me.from_pydata(vs, [], fs); me.update()
    for m in GEM: me.materials.append(m)
    for p, k in zip(me.polygons, mi): p.material_index = k
    o = bpy.data.objects.new("g", me); sc.collection.objects.link(o); o.parent = parent; o.location = loc
    return o
def torus(R, r, loc, m, parent=None, rot=(math.pi / 2, 0, 0), seg=40):
    bpy.ops.mesh.primitive_torus_add(major_radius=R, minor_radius=r, location=loc, rotation=rot, major_segments=seg, minor_segments=12)
    return fin(bpy.context.object, m, parent)
def ring(face=False, k=1.):
    """原点=輪の下端。kは宝石の大きさ"""
    o = empty(); torus(.6, .1, (0, 0, .7), GOLD, o, seg=40 if face else 24); cyl(.2, .22, (0, 0, 1.36), GOLD, o, .03, v=16)
    g = gem(o, .72 * k, (0, 0, 1.3 + .8 * k))
    return o, (Face(o, 0, -.76 * k, 1.3 + .8 * k, 1.15 * k, cheeks=False) if face else None), g
def heart(s, depth, m, parent=None, loc=(0, 0, 0)):
    pts = []
    for i in range(40):
        a = 2 * math.pi * i / 40
        pts.append((s * 16 * math.sin(a) ** 3 / 16, s * (13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a)) / 16))
    return prism(pts[::-1], depth, loc, m, parent, .06 * s)

def person(kind, hair, k=1.):
    r = empty(); b = empty((0, 0, 0), r)
    if kind == "bride":
        bpy.ops.mesh.primitive_cone_add(radius1=.78, radius2=.22, depth=1.25, location=(0, 0, .62), vertices=28); fin(bpy.context.object, DRESS, b, .1)
        ball(.56, (0, .17, 1.62), DRESS, b, (1.12, .8, 1.12)); ball(.12, (.32, -.12, 2.13), RED, b, seg=12); ball(.1, (.14, -.14, 2.21), mat("FFB3C7", .5), b, seg=12)
    else:
        ball(.52, (0, 0, .65), NAVY, b, (1, .85, 1.2)); box((.3, .08, .42), (0, -.42, .84), DRESS, b, .03)
        for q in (-1, 1): prism([(0, 0), (.17, .1), (.17, -.1)] if q > 0 else [(0, 0), (-.17, -.1), (-.17, .1)], .1, (0, -.47, 1.02), RED, b, .02)
        for q in (-1, 1): ball(.17, (q * .23, -.05, .1), mat("22304F", .5), r, scale=(1, 1.4, .7), seg=16)
    ball(.48, (0, 0, 1.6), SKIN, b); ball(.5, (0, .08, 1.71), hair, b, (1, .96, .9))
    f = Face(b, 0, -.44, 1.56, 1.05)
    hands = [ball(.13, (q * .56, -.3, .95), SKIN, b, seg=14) for q in (-1, 1)]
    return r, b, f, hands
HAIR = [mat(c, .55) for c in ("4A2E22", "2B2230", "7A4A2B", "3A2A3F")]

# ---------- A：プロポーズ (x=0) ----------
box((40, 40, .3), (0, 8, -.15), mat("FFC4D3", .9), bevel=0); box((40, .3, 26), (0, 9, 10), mat("FFDDE6", .9, emit=.1), bevel=0)
cyl(3.4, .16, (0, 1.2, .08), mat("FFD98A", .7), bevel=.05, v=64)
FLOW = [mat(c, .6) for c in ("FF7FA3", "FFFFFF", "FFD166", "FFA9C0", "B8E986")]
for i in range(34):
    a = math.pi * i / 33; ball(.34 + .1 * ((i * 7) % 3), (3.0 * math.cos(a), 3.2 + .2 * (i % 2), 1.7 + 3.3 * math.sin(a)), FLOW[i * 3 % 5], seg=14)
for q in (-1, 1): cyl(.13, 1.9, (q * 3.0, 3.2, .95), DRESS, v=16)
GR = person("groom", HAIR[1]); BR = person("bride", HAIR[0])
RNG, RF, _g = ring(True, 1.05)
CASE = empty((0, -.9, 0)); box((1.5, 1.1, .62), (0, 0, .52), RED, CASE, .12); box((1.2, .8, .1), (0, 0, .82), mat("7A1230", .8), CASE)
LID = empty((0, .52, .83), CASE); box((1.5, .55, 1.1), (0, .22, .5), RED, LID, .12); LID.rotation_euler = (-.32, 0, 0)
cyl(.75, .3, (0, 0, .15), GOLD, CASE, .06)
QS = [text("?", 1.0, (0, 0, 0), mat("8338EC", .4, emit=.4)) for _ in range(2)]
HTS = [heart(.26, .14, RED) for _ in range(12)]

# ---------- B：花嫁20人と看板 (x=40) ----------
BX = 40; NIGHT = mat("9FD8E8", .9)
box((44, 44, .3), (BX, 10, -.15), NIGHT, bevel=0); box((44, .3, 30), (BX, 17, 12), mat("BFE8F2", .9, emit=.1), bevel=0)
box((8.6, 9.6, .14), (BX, 3.8, .07), mat("FFC98A", .8), bevel=.05)
POS = [((c - 1.5) * 1.95 + (.3 if r % 2 else -.3), r * 1.95) for r in range(5) for c in range(4)]
BRD = [person("bride", HAIR[(i * 3 + i // 4) % 4]) for i in range(20)]
RGS = [ring(False, 1.0)[0] for _ in range(20)]
FIRST = 5; ORDER = [6, 1, 9, 2, 10, 4, 13, 7, 14, 8, 17]      # 5%=1人、60%=12人
WHEN = {}
BB = empty((BX, 11.2, 0)); FR = mat("FF8A1F", .4, coat=.4)
for q in (-1, 1): box((.34, .34, 5), (q * 2.6, .2, 2.5), mat("5B6B8C", .5), BB)
box((8.4, .4, 5.4), (0, 0, 7.2), FR, BB, .15); OFFP = box((7.8, .1, 4.8), (0, -.2, 7.2), mat("44506E", .6), BB); ONP = box((7.8, .1, 4.8), (0, -.21, 7.2), mat("FF6F96", .5, emit=.55), BB)
ART = empty((0, -.4, 0), BB); H = heart(1.75, .16, DRESS, ART, (0, .02, 7.75)); GA = gem(ART, 1.05, (0, -.5, 8.0))
FA = Face(ART, 0, -1.55, 8.02, 1.6, cheeks=False)
text("PROOF OF LOVE" if EN else "愛の証", .78 if EN else 1.0, (0, -.12, 5.5), WHITE, ART)
LAMP = [((i - 6) * .66, z) for i in range(13) for z in (4.62, 9.78)] + [(x, 4.62 + j * .74) for j in range(1, 7) for x in (-4.05, 4.05)]
LON = [ball(.13, (x, -.26, z), mat("FFF2A8", .3, emit=2.2), BB, seg=10) for x, z in LAMP]; LOF = [ball(.12, (x, -.25, z), mat("B98A55", .5), BB, seg=10) for x, z in LAMP]
# 広告を始める会社の人（シルクハット）
BOSS = person("groom", HAIR[3]); HAT = mat("1E1A2B", .4, coat=.4)
cyl(.62, .07, (0, .05, 2.02), HAT, BOSS[1]); cyl(.4, .62, (0, .05, 2.34), HAT, BOSS[1], .05); cyl(.41, .12, (0, .05, 2.12), RED, BOSS[1])
bpy.ops.mesh.primitive_cone_add(radius1=.42, radius2=.1, depth=.75, location=(.78, -.45, 1.45), rotation=(0, -1.9, -.3), vertices=24); fin(bpy.context.object, FR, BOSS[1], .03)

# ---------- C：石と愛の証 (x=80) ----------
CX = 80
box((40, 40, .3), (CX, 8, -.15), mat("B9A4EE", .9), bevel=0); box((40, .3, 26), (CX, 9, 10), mat("D9CCFA", .9, emit=.1), bevel=0)
cyl(1.7, .5, (CX, 0, .25), DRESS, bevel=.1, v=56); cyl(1.35, .5, (CX, 0, .75), GOLD, bevel=.1, v=56)
ROCK = empty(); o = ball(1, (0, 0, .8), mat("8B8FA0", .85), ROCK, (1.1, .9, .82), 14)
for v in o.data.vertices: v.co *= 1 + random.uniform(-.09, .09)
o.data.shade_flat(); KF = Face(ROCK, 0, -.97, .85, 1.5)
LOVE = empty(); heart(2.0, .5, RED, LOVE, (0, .5, 2.2)); LG = gem(LOVE, 1.05, (0, -.5, 2.35)); LF = Face(LOVE, 0, -1.55, 2.37, 1.7, cheeks=False)
RAYS = empty((CX, 5, 4)); RM = mat("F4EDFF", .8, emit=.35)
for i in range(12):
    a = 2 * math.pi * i / 12; o = prism([(0, 0), (12 * math.cos(a - .12), 12 * math.sin(a - .12)), (12 * math.cos(a + .12), 12 * math.sin(a + .12))], .05, (0, 0, 0), RM, RAYS, 0)
CON = [box((.16, .05, .24), HIDE, mat(c, .5, emit=.2), bevel=0) for c in ("FF5A5F", "FFB400", "2EC4B6", "3A86FF", "FFFFFF", "FF8FAB") for _ in range(8)]
CR = [(random.uniform(-1, 1), random.uniform(-1, 1), random.uniform(.5, 1), random.uniform(0, 6)) for _ in CON]

for x, p in ((0, 1), (BX, 2.2), (CX, 1)):
    k = 1.7 if p > 2 else 1
    area((x - 5 * k, -6 * k, 9 * k), (x, 1, 1.5), 4 * k, 900 * p * 1.15, (1, .95, .9)); area((x + 6 * k, -3 * k, 7 * k), (x, 1, 1.5), 4 * k, 420 * p * 1.1, (.88, .92, 1))

# ---------- 時間割 ----------
ASK = S[0] + D[0] * (.72 if EN else .62)
A0 = ((0, 0, 1.8), (0, -10.0, 3.1)); A1 = ((0, 0, 1.95), (0, -11.0, 3.5))
CROWD = ((BX, 4.2, .6), (BX, -11.5, 13.5)); NEAR = ((BX, 1.6, 1.6), (BX, -8.6, 6.4))
SHOW1 = S[1] + D[1] * .55; RISE = S[2] + .15; LIT = S[2] + D[2] * .55
SWAP = S[3] + D[3] * (.46 if EN else .5); WAVE = S[4] + D[4] * .1; WEND = S[4] + D[4] * (.5 if EN else .62)
C2 = S[6] - .12; BACK = S[6] + D[6] * (.47 if EN else .41)
CUT = [(0, "A"), (S[1] - .16, "B"), (S[3] - .16, "C"), (S[4] - .16, "B"), (C2, "C"), (BACK, "A")]
for n, i in enumerate(ORDER): WHEN[i] = WAVE + (WEND - WAVE) * n / (len(ORDER) - 1)
json.dump(dict(ask=ASK, show=SHOW1, rise=RISE, lit=LIT, swap=SWAP, waves=list(WHEN.values()), wave=WAVE, wend=WEND, c2=C2, back=BACK, cuts=[c[0] for c in CUT]), open(f"{W}/events.json", "w"))

def put(p, x, y, t, ph, bob=.07, turn=0, z=0, lean=0, sad=False, wave=False):
    p[0].location = (x, y, z); p[1].location.z = bob * abs(math.sin(t * 5 + ph)); p[1].rotation_euler = (0, lean + .05 * math.sin(t * 2.5 + ph), turn); p[2].set(t, sad, ph)
    for q, h in zip((-1, 1), p[3]): h.location = (q * .56, -.3, .95) if not wave else (q * .62, -.15, 1.75 + .16 * math.sin(t * 12 + q))

def update(t):
    s = [c for a, c in CUT if t >= a][-1]; a, b, c = s == "A", s == "B", s == "C"
    for o in HTS + QS + CON: o.location = HIDE
    if a:
        last = t >= BACK; u = t - END if last else t          # 最後と最初をつなぐ
        look(*cams(u, A0, [(ASK - .1, .5, A1)]) if not last else cams(t, A1, [(END - .95, .9, A0)]))
        doubt = not last and t > ASK
        put(GR, -1.52, .5, u, 0, turn=.55 if not doubt else .3 + .5 * math.sin(t * 5), sad=doubt); put(BR, 1.52, .5, u, 1.5, turn=-.55 if not doubt else -.3 + .5 * math.sin(t * 5), sad=doubt, wave=last and t < END - .5)
        j = hop(t, ASK, .4, .5) + (hop(t, BACK + .3, .45, .5) if last else 0)
        RNG.location = (0, -.9, .8 + .05 * math.sin(u * math.pi * 2) + j); RNG.rotation_euler = (0, .09 * math.sin(u * math.pi) + (.18 * ease(t, ASK, .3) if doubt else 0), 0); RF.set(u, ph=1)
        CASE.location = (0, -.9, 0)
        if doubt:
            for i, q in enumerate(QS): e = back(t, ASK + .12 + i * .15, .3); q.location = (-1.6 + 3.2 * i, .3, 2.75 + .1 * math.sin(t * 6 + i)); q.scale = (max(.01, e),) * 3; q.rotation_euler.y = .2 * math.sin(t * 5 + i)
        if last or t < .5:                                      # 愛のハート
            for i, h in enumerate(HTS):
                v = (u * .45 + i / 12) % 1; k = min(1, (t - BACK) * 3 if last else (.5 - t) * 3) * math.sin(math.pi * v)
                if k > .02: h.location = (3.2 * math.sin(i * 2.4), 2.0, .8 + 5 * v); h.scale = (1.3 * k,) * 3; h.rotation_euler.z = .5 * math.sin(u * 3 + i)
    elif b:
        early = t < S[3]
        if early: look(*cams(t, CROWD, [(SHOW1 - .3, .9, NEAR), (S[2] - .15, .9, ((BX, 8, 3.3), (BX, -18, 11)))]))
        else: look(*cams(t, ((BX, 4.2, 1.2), (BX, -11, 12.5)), [(S[5] - .1, 1., ((BX, 8, 3.3), (BX, -18, 11)))]))
        for i, (x, y) in enumerate(POS):
            has = i == FIRST or (not early and t > WHEN.get(i, 1e9)); lands = SHOW1 if i == FIRST else WHEN.get(i, 1e9)
            joy = hop(t, lands + .3, .4, .35) if (i != FIRST or early) else 0
            if t > S[5] and has and not early: joy += .28 * abs(math.sin(t * 6 + i * .3))
            if early and t > LIT: joy += hop(t, LIT + .1 + (i % 5) * .06, .4, .3)
            fx, fy = POS[FIRST]; tn = 0
            if early and SHOW1 + .4 < t < S[2] and i != FIRST: tn = max(-.7, min(.7, (fx - x) * .3))
            put(BRD[i], BX + x, y, t, i * .9, z=joy, turn=tn, sad=early and SHOW1 + .3 < t < S[2] and i != FIRST, wave=has and t > lands + .3)
            if has and (i != FIRST or not early or t > SHOW1):
                f = 1 - ease(t, lands, .35) if (early or i != FIRST) else 0
                RGS[i].location = (BX + x, y, 2.3 + joy + 5 * f + .06 * math.sin(t * 4 + i)); RGS[i].scale = (.66,) * 3; RGS[i].rotation_euler = (0, 0, .4 * math.sin(t * 2.5 + i))
            else: RGS[i].location = HIDE
        up = back(t, RISE if early else S[5] - .1, .7); on = (t > LIT + .22 or LIT < t < LIT + .1) if early else True
        BB.location.z = -14 * (1 - up) if up > .001 else -40
        OFFP.hide_render = on; ONP.hide_render = not on
        for k, (x, y) in enumerate(zip(LON, LOF)): l = on and (k + int(t * 6)) % 3 != 0; x.hide_render = not l; y.hide_render = l
        ART.scale = (1 if on else .001,) * 3; ART.rotation_euler = (0, 0, 0); FA.set(t); GA.rotation_euler.z = .15 * math.sin(t * 2)
        put(BOSS, BX, 11.2, t, 0, bob=.18, z=9.85 + BB.location.z, lean=.08 * math.sin(t * 9)); BOSS[0].scale = (1.25,) * 3
        if t > S[5]:
            for i, h in enumerate(HTS): v = ((t - S[5]) * .4 + i / 12) % 1; h.location = (BX + (3.3 + .35 * (i % 4)) * (1 if i % 2 else -1), 6 + i % 3, 2 + 7 * v); h.scale = (max(.01, 2.2 * math.sin(math.pi * v)),) * 3; h.rotation_euler.z = .5 * math.sin(t * 3 + i)
    else:
        fin2 = t >= C2; e = 1 if fin2 else back(t, SWAP, .45); gone = 1 if fin2 else ease(t, SWAP - .08, .35)
        z = t - (C2 if fin2 else S[3]); look((CX, 0, 2.0), (CX, -10.2 + .22 * z, 3.2))
        if fin2:                                                # 石は小さく、愛の証は大きく
            g = ease(t, C2 + (BACK - C2) * .42, .4); ROCK.location = (CX - 1.25, -.7, 1.0 + hop(t, C2 + .1, .35, .25)); ROCK.scale = (.68 * (1 - .4 * g),) * 3
            LOVE.location = (CX + .55, .4, .95 + .06 * math.sin(t * 5)); k = .6 + .22 * g; KF.set(t, g > .5)
        else:
            ROCK.location = (CX - 7 * gone, 0, 1.0 + 1.6 * math.sin(math.pi * gone) + hop(t, S[3] + .3, .35, .25)); ROCK.rotation_euler = (0, -5 * gone, 0); ROCK.scale = (1.15,) * 3; KF.set(t, True); k = max(.01, e)
            LOVE.location = (CX, 0, .95 + .06 * math.sin(t * 5)) if t > SWAP else HIDE
        if fin2: ROCK.rotation_euler = (0, 0, 0)
        LOVE.scale = (k * (1 + .03 * math.sin(t * 9)),) * 3; LF.set(t); RAYS.rotation_euler.y = t * .35; RAYS.location.z = 3.2 if fin2 or t > SWAP else -60
        if not fin2 and t > SWAP:
            v = t - SWAP
            for o, (x, y, w, p) in zip(CON, CR): o.location = (CX + 3.4 * x * min(1, v * 2.5), -.5 + y, 2.6 + 5.5 * w * v - 4.2 * v * v); o.rotation_euler = (v * 6 + p, v * 5, p)

run(update, dict(first=(BX + POS[FIRST][0], POS[FIRST][1], 4.1), rock=(CX, 0, 3.0), love=(CX, 0, 5.1), ring=(0, -.9, 3.6), board=(BX, 11, 10.4)))
