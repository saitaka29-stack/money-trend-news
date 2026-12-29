"""トイレのハエ：便器の中のドヤ顔のハエ → オランダの空港 → 床が水びたし → ペタッと貼る → 水鉄砲でつい狙う → 前と後 → 張り紙とハエの対決 → 冒頭へ
水は水鉄砲としずくだけで見せる（清潔に）"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from comic import *
from comic_cast import *
P = json.load(open(f"{W}/phrases.json")); JA = len(P[0]) == 3
def at(i, q, k=0):
    """i文目の q句目（小数は句の途中）の時刻"""
    j = int(q); p = P[i]; return S[i] + k + (p[-1][1] if j >= len(p) else p[j][0] + (p[j][1] - p[j][0]) * (q - j))
pk = lambda a, b: a if JA else b
WT, WT2, IN, BLU = M("F4F8FF"), M("DCE6F5"), M("BFD0E8"), M("59B8FF")

def quad(pts, m):
    me = bpy.data.meshes.new("q"); me.from_pydata(pts, [], [(0, 1, 2, 3)]); me.update(); o = bpy.data.objects.new("q", me); sc.collection.objects.link(o); me.materials.append(m)
def floor(x, c, c2=None):
    """タイルの線は厚みのない面で描く（厚みがあると輪郭線が破線になる）"""
    box((18, 15, .3), (x, -2.5, -.15), M(c), bevel=0)
    if c2:
        for i in range(-5, 6): a = x + i * 1.6; quad([(a - .05, -10, .01), (a + .05, -10, .01), (a + .05, 5, .01), (a - .05, 5, .01)], M(c2))
        for i in range(8): b = -8 + i * 1.6; quad([(x - 9, b - .06, .01), (x + 9, b - .06, .01), (x + 9, b + .06, .01), (x - 9, b + .06, .01)], M(c2))
def wall(x, c, c2, y=2.2):
    box((18, .3, 14), (x, y, 7), M(c), bevel=0).visible_shadow = False; y -= .17
    for i in range(-5, 6): a = x + i * 1.6; quad([(a - .04, y, 0), (a + .04, y, 0), (a + .04, y, 14), (a - .04, y, 14)], M(c2))
    for i in range(1, 9): b = i * 1.6; quad([(x - 9, y, b - .04), (x + 9, y, b - .04), (x + 9, y, b + .04), (x - 9, y, b + .04)], M(c2))
class Pot:
    """小便器のキャラ。内側の壁の真ん中（FLY）にハエが付く"""
    FLY = (0, -.62, 1.85)
    def __init__(s, x, y=1.0, k=1):
        s.o = empty((x, y, 0)); s.o.scale = (k,) * 3; s.k = k
        arch = lambda w, z0, z1: [(-w, z0), (w, z0)] + [(w * math.cos(q), z1 + w * .55 * math.sin(q)) for q in (math.pi * i / 16 for i in range(17))]
        prism(arch(1.3, .55, 3.7), 1.0, (0, 0, 0), WT, s.o, .12); prism(arch(.92, .95, 2.45), .12, (0, -.5, 0), IN, s.o, .03)
        ball(1.18, (0, -.55, .95), WT, s.o, (1.08, .95, .52), 40); ball(.92, (0, -.72, 1.2), IN, s.o, (1.0, .84, .36), 36)
        cyl(.13, .7, (0, 0, 4.7), M("AEB9CC"), s.o); ball(.24, (0, -.1, 4.5), M("8E99AB"), s.o)
        s.f = Face(s.o, 0, -.53, 3.55, 1.5)
    def at(s, dz=0, dy=0): p = s.o.location; return (p[0] + s.FLY[0] * s.k, p[1] + (s.FLY[1] + dy) * s.k, (s.FLY[2] + dz) * s.k)
class Fly:
    def __init__(s):
        s.o = empty(HIDE); ball(.3, (0, 0, -.12), M("3D3A55"), s.o, (1, .7, 1.25)); ball(.27, (0, -.04, .3), M("524E73"), s.o, (1.1, .8, .9))
        s.e = [ball(.17, (q * .17, -.17, .38), M("FF4D4D"), s.o) for q in (-1, 1)]; [ball(.055, (q * .15, -.33, .4), WHITE, s.o, seg=12) for q in (-1, 1)]
        s.w = [ball(.34, (0, 0, 0), M("CFF1FF"), s.o, (.5, .12, 1)) for _ in (0, 1)]
        s.m = line([(math.cos(math.pi * i / 10) * .1 + .02, -.27, .17 - .06 * math.sin(math.pi * i / 10)) for i in range(11)], .02, WHITE, s.o)
        for z in (.05, -.12, -.3): [line([(q * .24, -.05, z), (q * .42, -.1, z + .04), (q * .5, -.12, z - .13)], .025, M("2A2438"), s.o) for q in (-1, 1)]
    def put(s, loc, t, k=1, rot=0, buzz=0):
        s.o.location = loc; s.o.scale = (k,) * 3; s.o.rotation_euler = (0, rot, 0)
        for q, w in zip((-1, 1), s.w): a = q * (.75 + buzz * .5 * math.sin(t * 60)); w.rotation_euler = (0, a, 0); w.location = (math.sin(a) * .4, .12, .05 + math.cos(a) * .32 - .1)
class Mop:
    def __init__(s):
        s.o = empty(HIDE); cyl(.09, 2.6, (0, 0, 2.3), M("E8A95B"), s.o, v=16); cyl(.4, .28, (0, 0, 1.0), M("3A86FF"), s.o); [ball(.24, (.42 * math.cos(q), .42 * math.sin(q), .4), M("FFF3D6"), s.o, (.8, .8, 1.8), 14) for q in (2 * math.pi * i / 9 for i in range(9))]
        ball(.46, (0, -.1, .55), M("FFF3D6"), s.o); s.f = Face(s.o, 0, -.56, .62, 1.0)
class Gun:
    """水鉄砲と水の線"""
    def __init__(s, c): s.o = empty(HIDE); s.o.scale = (1.7,) * 3; box((.62, .16, .24), (0, 0, .1), M(c), s.o, .05); box((.15, .14, .36), (-.2, 0, -.1), M(c), s.o, .04); ball(.16, (-.05, 0, .3), M("BDF3FF"), s.o, (1.3, .8, 1)); s.d = [ball(.075, HIDE, BLU, seg=12) for _ in range(16)]
    def off(s): s.o.location = HIDE; [setattr(d, "location", HIDE) for d in s.d]
    def put(s, loc, tgt, t, on, wob=0):
        s.o.location = loc; v = Vector(tgt) - Vector(loc); s.o.rotation_euler = (0, -math.atan2(v.z, math.hypot(v.x, v.y)) * .6, math.atan2(v.y, v.x))
        for i, d in enumerate(s.d):
            if not on: d.location = HIDE; continue
            u = (i / 16 + t * 2.3) % 1; d.location = Vector(loc) + v * u + Vector((wob * math.sin(t * 9) * u, 0, .55 * math.sin(math.pi * u) + .1)); d.scale = (1 + .4 * u,) * 3
_rs = random.Random(7); RND = [(_rs.random(), _rs.random() * 6.283, .55 + .45 * _rs.random()) for _ in range(40)]
def drops(n, m=BLU, r=.16): return [ball(r, HIDE, m, seg=12) for _ in range(n)]
def splash(D_, t, c, r=1.6, h=1.5, rate=1.3, on=True):
    for i, d in enumerate(D_):
        if not on: d.location = HIDE; continue
        a, q, g = RND[i]; u = (t * rate + a) % 1; d.location = (c[0] + math.cos(q) * r * g * (.3 + .7 * u), c[1] - abs(math.sin(q)) * r * .5 * u - .3, c[2] + 4 * h * g * u * (1 - u) - c[2] * u * u); d.scale = (1 - .4 * u,) * 3
def puddle(x, y, r): return cyl(r, .05, (x, y, .03), BLU, bevel=.02)

# ---------- 場所 ----------
FL = Fly(); FL2 = Fly(); MP = Mop(); G1, G2, G3 = Gun("FF5A5F"), Gun("FFB400"), Gun("2EC4B6"); PS = [Person(i) for i in (0, 1, 2)]; PB = [Person(i) for i in (0, 2)]; ST = Person(3, True); DR = drops(22); GL = drops(8, M("FFE03A"), .12)
floor(0, "BFE3F2", "9CCBE0"); P0 = Pot(0)
A1 = 200; floor(A1, "8FD66B"); box((3.0, 15, .06), (A1 + .9, -3, .02), M("7B8296"), bevel=0); [box((.16, .8, .04), (A1 + .9, -8 + i * 1.7, .07), WHITE, bevel=0) for i in range(8)]
cyl(.42, 3.2, (A1 - 1.9, 2.2, 1.6), M("FF9F5A"), bevel=.05); cyl(.75, .7, (A1 - 1.9, 2.2, 3.4), M("BDF3FF"), bevel=.08); cyl(.85, .18, (A1 - 1.9, 2.2, 3.85), M("FF5A5F"))      # 管制塔
prism([(-.75, 0), (.75, 0), (.42, 2.2), (-.42, 2.2)], .9, (A1 + 2.5, 3.2, 0), M("C47F3A")); ball(.55, (A1 + 2.5, 3.2, 2.3), M("8D5A3B")); VN = empty((A1 + 2.5, 2.55, 2.4))      # 風車
for i in range(4): e = empty((0, 0, 0), VN); e.rotation_euler = (0, i * math.pi / 2, 0); box((.1, .08, 1.7), (0, 0, .85), M("8D5A3B"), e, .01); box((.42, .05, 1.2), (.2, 0, 1.05), M("FFF6E3"), e, .02)
for i in range(16):
    x, y = A1 - 3.1 + (i % 6) * .42 + .1 * (i % 2), -2.2 - .75 * (i // 6); cyl(.03, .45, (x, y, .22), M("2FB344"), v=8); ball(.15, (x, y, .52), M(("FF4D6D", "FFD23F", "FF7BAC")[i % 3]), scale=(.85, .85, 1.25), seg=14)
PL = empty(HIDE); ball(.72, (0, 0, 0), WT, PL, (2.4, 1, 1), 36); prism([(-.35, 0), (.5, 0), (-.35, 1.9), (-.8, 1.9)], .14, (0, -.3, -.1), M("4FA3FF"), PL).rotation_euler = (math.pi / 2, 0, 0); prism([(-.3, 0), (.45, 0), (-.25, 1.1), (-.65, 1.1)], .16, (-1.3, 0, .4), M("FF7A00"), PL)
[ball(.12, (x, -.68, .16), M("2C6FC9"), PL, (1, .4, 1), 14) for x in (-.8, -.4, 0, .4)]; PF = Face(PL, 1.15, -.6, .1, .9)
A2 = 400; floor(A2, "BFE3F2", "9CCBE0"); wall(A2, "D5E3F5", "B3C6DF"); P2 = Pot(A2 + .9, 1.0, .92); [puddle(A2 + x, y, r) for x, y, r in ((.9, -1.0, 1.1), (-.9, -1.9, .85), (2.2, -2.2, .7), (-2.3, -.4, .5), (.6, -3.1, .55))]
A3 = 600; floor(A3, "BFE3F2", "9CCBE0"); P3 = Pot(A3 + .3)
A4 = 800; floor(A4, "BFE3F2", "9CCBE0"); P4 = Pot(A4, 1.6)
A5 = 1000; floor(A5, "A9BDD6", "8AA1BF"); wall(A5, "B9C6DF", "98A8C8"); P5 = Pot(A5 + 1.2, 1.0, .85); [puddle(A5 + x, y, r) for x, y, r in ((1.2, -.8, 1.0), (-.5, -1.5, .8), (-2.2, -.7, .6), (2.4, -2.0, .6))]
A6 = 1200; floor(A6, "D6FFF0", "A8EBD5"); P6 = Pot(A6 + 1.2, 1.0, .85)
A7 = 1400; floor(A7, "C9CFDD"); SG = empty((A7, .3, 0)); cyl(.07, 2.0, (0, .1, 1.0), M("8E99AB"), SG, v=12); box((2.3, .14, 1.5), (0, 0, 2.3), WHITE, SG, .08); box((2.1, .06, 1.3), (0, -.06, 2.3), M("FFD9D9"), SG, .06); SF = Face(SG, 0, -.1, 2.05, 1.05)
A8 = 1600; floor(A8, "FFE9A8"); P8 = Pot(A8, 1.6)

# ---------- 時間割 ----------
CUT = [s - .12 for s in S]
WHY = at(0, 1.9) if JA else at(0, 1.45); PET = at(3, 2.35) if JA else at(3, 1.25); AIM = at(4, 1) if JA else at(4, .35); HIT = at(4, 1.5) if JA else at(4, .72)
AFT = at(5, 1.0) if JA else at(5, 1.0); LOW = at(6, 2, -.1) if JA else at(6, 2, -.1); BACK = END - .42
json.dump(dict(cut=CUT, why=WHY, pet=PET, aim=AIM, hit=HIT, aft=AFT, low=LOW, back=BACK), open(f"{W}/events.json", "w"))
def hero(t, q0):
    """冒頭と最後の画：便器とハエ"""
    P0.f.set(t); b = math.exp(-max(0, q0) * 5) * math.sin(q0 * 40) * .12 if q0 > 0 else 0
    FL.put(P0.at(.05 * math.sin(t * 8), -.12), t, 1.35 + (.25 * back(q0, 0, .3) if q0 > 0 else 0), .12 * math.sin(t * 5) + b, 1)
    return dict(top=(0, .4, 4.9), fly=(0, .3, 2.0))
def update(t):
    for p in PS + PB + [ST]: p.off()
    for o in DR + GL + [FL.o, FL2.o, MP.o]: o.location = HIDE
    for g in (G1, G2, G3): g.off()
    if t < CUT[1]:
        a = hero(t, t - WHY); z = 1.6 * ease(t, 0, .5) + 1.2 * ease(t, WHY - .1, .25); return [dict(cam=((0, 0, 2.35), (0, -12.3 + z, 3.3)), poly=FULL, bg=("burst",), anc=a)]
    if t < CUT[2]:
        q = ease(t, CUT[1] - .1, D[1] + .5); PL.location = (A1 - 3.2 + 4.6 * q, -.6, 5.6 - 1.7 * q + .1 * math.sin(t * 6)); PL.rotation_euler = (0, .16 - .1 * q, 0); PF.set(t); VN.rotation_euler = (0, t * 2.2, 0)
        return [dict(cam=((A1, 0, 2.7), (A1, -14.2 + .8 * q, 4.6)), poly=FULL, bg=("dots",), anc=dict(pl=(A1 - 3.2 + 4.6 * q, -.6, 6.4)))]
    if t < CUT[3]:
        P2.f.set(t, True); splash(DR, t, (A2 + .9, -.4, 1.0), 2.6, 1.6); x = .25 * math.sin(t * 13); MP.o.location = (A2 - .75 + x, -1.9, 0); MP.o.rotation_euler = (0, .22 * math.sin(t * 13), 0); MP.f.set(t, True); ST.put((A2 - 1.75 + x * .5, -1.3, 0), t, 3, sad=True, hands=[(-.5, -.3, .8), (.85 + x * .5, -.5, 1.35)], k=1.1)
        return [dict(cam=((A2 - .25, 0, 1.8), (A2 - .25, -13.0 + .6 * ease(t, CUT[2], 1.5), 3.9)), poly=FULL, bg=("gloom",), anc=dict(st=(A2 - 1.75, -1.3, 2.7), pd=(A2 + 1.2, -1.4, .2)))]
    if t < CUT[4]:
        g = ease(t, PET - .5, .5); e = max(0, t - PET); sq = .15 * math.exp(-e * 7) * math.cos(e * 24) if e > 0 else 0; P3.o.scale = (1 + sq, 1, 1 - sq); P3.f.set(t, t < PET)
        a = Vector((A3 - 1.35 + .1 * math.sin(t * 9), -2.0, 2.1 + .1 * math.sin(t * 14))); b = Vector(P3.at(0, -.1)); p = a.lerp(b, g); FL.put(p, t, 1.15 + .5 * math.sin(math.pi * g), (1 - g) * .3 * math.sin(t * 11), 1 if e <= 0 else .15)
        ST.put((A3 - 1.95, -1.6, .3 * abs(math.sin(e * 8)) if e > 0 else 0), t, 3, arm=1 if e > .1 else None, hands=None if e > .1 else [(-.55, -.2, .8), (.6 + .5 * g, -.35 + .3 * g, 1.3)], k=1.05); z = 1.4 * ease(t, PET - .1, .2)
        return [dict(cam=((A3 - .3 + .3 * g, 0, 2.2), (A3 - .3 + .3 * g, -12.8 + z, 3.6)), poly=FULL, bg=("burst",), anc=dict(fly=tuple(p), st=(A3 - 1.95, -1.6, 2.8)))]
    if t < CUT[5]:
        P4.f.set(t, t < HIT); hit = t > HIT; T4 = P4.at(0, -.2); j = .12 * math.sin(t * 45) if hit else 0; FL.put((T4[0] + j, T4[1], T4[2]), t, 1.4, .3 * math.sin(t * 30) if hit else 0, 1); on = t > AIM - .05
        for i, (p, g, x) in enumerate(zip(PS, (G1, G2, G3), (-2.0, 0, 2.0))):
            y = -2.1 - (.9 if i == 1 else 0); s = (.5, .42, -.5)[i]; p.put((A4 + x, y, 0), t, i, hands=[(-.3 if s > 0 else -.45, -.52, 1.0), (.42 if s > 0 else .3, -.52, 1.0)], k=.95, turn=(2.45, math.pi, -2.45)[i])
            g.put((A4 + x * .82 + (.55 if i == 1 else 0), y + .7, 1.45), (T4[0], T4[1], T4[2]), t, on, .3 * (1 - ease(t, AIM, HIT - AIM)))
        splash(DR[:12], t, (T4[0], T4[1] - .2, T4[2]), 1.2, .7, 2.2, hit); z = 1.6 * ease(t, HIT - .1, .25)
        return [dict(cam=((A4, 0, 2.2), (A4, -13.6 + z, 5.2)), poly=FULL, bg=("burst",) if hit else ("burst", "A5DCFF", "7CC6F7"), anc=dict(fly=T4, p0=(A4 - 2, -2.1, 2.3), p2=(A4 + 2, -2.1, 2.3)))]
    if t < CUT[6]:
        e = ease(t, AFT - .05, .25); u, d = split(e, 900); P5.f.set(t, True); splash(DR, t, (A5 + 1.2, -.3, .9), 2.4, 1.3); MP.o.scale = (.9,) * 3
        r = [dict(cam=((A5, 0, 1.7 + .25 * e), (A5, -12.2 + .4 * e, 3.6)), poly=u, bg=("gloom",), anc=dict(bf=(A5 - 1.6, -1, 2.6)))]
        if e <= .02: MP.o.location = (A5 - 1.3 + .2 * math.sin(t * 13), -1.4, 0); MP.o.rotation_euler = (0, .2 * math.sin(t * 13), 0); MP.f.set(t, True)
        else:
            q = max(0, t - AFT - .2); P6.f.set(t); FL.put(P6.at(0, -.12), t, 1.15, .1 * math.sin(t * 6), .3); MP.o.location = (A6 - 1.4, -1.2, .45 * abs(math.sin(q * 7))); MP.o.rotation_euler = (0, .12 * math.sin(q * 7), 0); MP.f.set(t)
            r.append(dict(cam=((A6, 0, 1.0), (A6, -12.4, 2.6)), poly=d, bg=("burst",), anc=dict(af=(A6 - 1.4, -1, 3.0), fl=(A6 + .2, -1.6, .1))))
        return r
    if t < BACK:
        e = ease(t, LOW - .05, .22); u, d = split(e, 860); SF.set(t, True); q = t - CUT[6]
        for i, p in enumerate(PS):
            x = -4.6 + i * 1.9 + q * 2.0; x = (x + 4.6) % 8.2 - 4.1; e2 = t * 9 + i * 2; p.put((A7 + x, -1.6 - .5 * i, .12 * abs(math.sin(e2))), t, i, rot=.08 * math.sin(e2), k=.9, turn=1.0)
        r = [dict(cam=((A7, 0, 1.75 + .2 * e), (A7, -12.0 + .6 * e, 3.3)), poly=u, bg=("gloom",), anc=dict(sg=(A7, .2, 2.75), hd=(A7, .2, 3.3)))]
        if e > .02:
            h = max(0, t - LOW - .15); P8.f.set(t); T8 = P8.at(.05 * math.sin(t * 8), -.2); FL.put(T8, t, 1.7, .15 * math.sin(t * 7), 1)
            for i, (p, x) in enumerate(zip(PB, (-2.15, 2.15))): p.put((A8 + x, -1.2, .35 * abs(math.sin(h * 8 + i))), t, i, arm=1, k=.95, turn=(.5, -.5)[i])
            r.append(dict(cam=((A8, 0, 2.35), (A8, -12.6, 3.6)), poly=d, bg=("burst",), anc=dict(f8=T8)))
        return r
    a = hero(t, 0); return [dict(cam=((0, 0, 2.35), (0, -12.3, 3.3)), poly=FULL, bg=("burst",), anc=a)]
run(update)
