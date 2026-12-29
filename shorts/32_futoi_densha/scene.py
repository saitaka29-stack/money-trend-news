"""太りすぎた新型電車：駅につっかえる → 2000本 → 渡された寸法 → 新しい駅だけ測る → くらべる → ホームを削る → まず現場"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from comic import *
from comic_cast import *
P = json.load(open(f"{W}/phrases.json")); JA = any("ぁ" <= c <= "ん" for c in json.load(open(f"{W}/lines.json"))[0])
def tm(i, q):
    j = int(q); p = P[i]
    return S[i] + (p[-1][1] if j >= len(p) else p[j][0] + (p[j][1] - p[j][0]) * (q - j))
class Train:
    def __init__(s):
        s.o = empty(); s.b = empty((0, 0, 0), s.o); w, b, d = M("FFFFFF"), M("2F6BFF"), M("2A2438")
        box((4.3, 9, 3.5), (0, 4.5, 2.3), w, s.b, .7); box((4.42, 8.2, .55), (0, 4.7, 1.75), b, s.b, .2); box((3.5, .3, 1.15), (0, -.02, 3.05), M("9FE3FF"), s.b, .14); box((4.0, .3, .5), (0, .05, .8), b, s.b, .14)
        box((1.5, .2, .42), (0, .12, 3.86), d, s.b, .08); [cyl(.2, .1, (q * 1.72, -.04, 1.3), M("FFD23F"), s.b, .02, (math.pi / 2, 0, 0)) for q in (-1, 1)]
        s.f = Face(s.b, 0, -.06, 1.95, 2.3); s.mo = ball(.27, HIDE, M("7A1020"), s.b, (1, .4, 1.1)); s.ck = [ball(.55, (q * 1.62, -.02, 1.55), w, s.b, (1, .5, .85), 28) for q in (-1, 1)]
        s.sw = [ball(.14, HIDE, M("7FE0FF"), s.b, (1, .6, 1.4)) for _ in range(4)]
    def put(s, loc, t, w=1, sad=False, open_=False, j=0, sweat=False, puff=0):
        s.o.location = loc; s.b.location.z = j; s.b.scale = (w, 1, 1 + (1 - w) * .4); s.f.set(t, sad)
        if open_: s.f.m[0].hide_render = s.f.m[1].hide_render = True; s.mo.location = (0, -.08, 1.62)
        else: s.mo.location = HIDE
        for q, c in zip((-1, 1), s.ck): c.location = (q * 1.62, -.02, 1.55) if puff else HIDE; c.scale = (1 + .12 * math.sin(t * 20), .5, .85)
        for i, b in enumerate(s.sw): u = (t * 1.3 + i * .25) % 1; b.location = ((-1) ** i * (1.5 + .9 * u), -.2, 3.6 + .7 * math.sin(math.pi * u) - .5 * u) if sweat else HIDE
    def off(s): s.o.location = HIDE
class Station:
    """gap＝線路の中心からホームのふちまで"""
    def __init__(s, x, new):
        s.x = x; top, side, y_ = (M("EAF6FF"), M("8CCBF5"), M("FFD23F")) if new else (M("D9B08C"), M("A9694A"), M("E8C54A")); s.p = []
        box((24, 40, .3), (x, 8, -.15), M("C8CDD9") if new else M("B8AFA6"), bevel=0); [box((4.6, .45, .1), (x, -10 + i * 1.3, .03), M("8A6A4F"), bevel=0) for i in range(22)]; [box((.16, 30, .16), (x + q * 1.05, 4, .16), M("5B5670"), bevel=0) for q in (-1, 1)]
        for q in (-1, 1):
            e = empty((0, 0, 0)); box((5, 7, 1.15), (q * 2.5, -3.5, .57), side, e, .03); box((5.0, 7.04, .16), (q * 2.5, -3.5, 1.2), top, e, .03); box((.3, 7.06, .04), (q * .4, -3.5, 1.3), y_, e, 0)
            if new: box((.3, .3, 4.4), (q * 2.6, -.8, 3.4), M("FFFFFF"), e, .05); box((3.6, 5.6, .22), (q * 2.6, -2.6, 5.6), M("3FA7F5"), e, .08)
            else:
                [box((.05, .02, .24), (q * (.5 + .9 * i + .4 * (r % 2)), -7.02, .25 + .32 * r), M("7D4632"), e, 0) for i in range(5) for r in range(3)]; [box((5, .02, .05), (q * 2.5, -7.02, .4 + .33 * r), M("7D4632"), e, 0) for r in range(2)]
                cyl(.1, 3.4, (q * 2.4, -1.2, 2.9), M("4A3B35"), e); ball(.36, (q * 2.4, -1.2, 4.7), M("FFE9A8"), e)
            s.p.append(e)
        s.f = [Face(e, q * 1.95, -7.05, .72, 1.25) for q, e in zip((-1, 1), s.p)]
    def put(s, t, gap, sad=False, shake=0):
        for i, (q, e, f) in enumerate(zip((-1, 1), s.p, s.f)): e.location = (s.x + q * (gap + shake * abs(math.sin(t * 30))), 0, 0); f.set(t, sad, i)
OLD, NEW = Station(0, False), Station(100, True); TR = Train(); TR2 = Train(); PP = [Person(i) for i in range(5)]; WK = [Person(i, True) for i in (0, 3)]
# ---------- 2000本 ----------
FX = 300; box((60, 60, .3), (FX, 10, -.15), M("BDEB9A"), bevel=0)
def joined(parts):
    bpy.ops.object.select_all(action="DESELECT")
    for o in parts: o.select_set(True)
    bpy.context.view_layer.objects.active = parts[0]; bpy.ops.object.convert(target="MESH"); bpy.ops.object.join(); o = bpy.context.object; bpy.ops.object.transform_apply(); o.location = HIDE; return o.data
MT = joined([box((1.3, 2.3, 1.15), (0, 0, .62), M("FFFFFF"), None, .2), box((1.34, 2.1, .2), (0, 0, .42), M("2F6BFF"), None, .05), box((1.0, .1, .36), (0, -1.15, .88), M("9FE3FF"), None, .04)] + [ball(.15, (q * .3, -1.17, .5), EYE, seg=8) for q in (-1, 1)])
MTS = []
for j in range(13):
    for i in range(9): o = bpy.data.objects.new("i", MT); sc.collection.objects.link(o); o.location = HIDE; o.rotation_euler = (-.55, 0, 0); MTS.append((o, FX + (i - 4) * 1.75, -4 + j * 2.9))
# ---------- 寸法のメモ ----------
MX = 500; box((30, 24, .3), (MX, 4, -.15), M("FFE7C2"), bevel=0); MEMO = empty(); box((3.3, .12, 3.5), (0, 0, 0), M("FFFFFF"), MEMO, .04); [box((1.0, .06, .8), (q * .95, -.09, -.75), M("D9B08C"), MEMO, .02) for q in (-1, 1)]; box((3.0, .06, .08), (0, -.09, -1.2), M("5B5670"), MEMO, 0)
line([(-.42, -.12, -.3), (.42, -.12, -.3)], .05, M("FF3B3B"), MEMO); [line([(q * .25, -.12, -.12), (q * .45, -.12, -.3), (q * .25, -.12, -.48)], .05, M("FF3B3B"), MEMO) for q in (-1, 1)]; MF = Face(MEMO, 0, -.1, .75, 1.5)
# ---------- 小物 ----------
TAPE = box((1, .1, .3), (0, 0, 0), M("FFD93B"), None, 0); TB = [box((.7, .5, .7), (0, 0, 0), M("FF7A00"), None, .12) for _ in range(2)]
SAW = []
for q in (-1, 1):
    e = empty(); r = empty((0, 0, 0), e); cyl(.75, .1, (0, 0, 0), M("DDE3EE"), r, .01, (math.pi / 2, 0, 0)); cyl(.2, .14, (0, 0, 0), M("FF4D4D"), r, .01, (math.pi / 2, 0, 0))
    for i in range(10): a = i * math.pi / 5; b = box((.2, .1, .2), (.76 * math.cos(a), 0, .76 * math.sin(a)), M("8A8FA3"), r, 0); b.rotation_euler = (0, -a + .78, 0)
    SAW.append((e, r))
DEB = [box((.3, .3, .24), HIDE, M(("A9694A", "D9B08C")[i % 2]), None, .03) for i in range(18)]; COIN = [cyl(.42, .13, HIDE, M("FFD23F"), None, .02, (math.pi / 2, 0, 0)) for _ in range(26)]
rg = random.Random(7); CR = [(rg.uniform(-2.9, 2.9), rg.uniform(-9, -4), rg.random()) for _ in COIN]

# ---------- 時間割 ----------
CUT = [s - .12 for s in S]; ORD = CUT[1] + .4; MEM = tm(2, 1) - .1; OLDS = tm(3, 2.45 if JA else .72); NAR = tm(4, 1) - .1; JAM = tm(4, 2) if JA else tm(4, 1.45); TRIM = tm(5, .95 if JA else .15); COST = tm(5, 2 if JA else 1); GEN = tm(6, .55); FIT = tm(6, 1); CHEAP = tm(6, 2); DROP = END - .3
json.dump(dict(cut=CUT, ord=ORD, mem=MEM, olds=OLDS, nar=NAR, jam=JAM, trim=TRIM, cost=COST, gen=GEN, fit=FIT, cheap=CHEAP, drop=DROP), open(f"{W}/events.json", "w"))
def people(t, x, z0, sad, arm, gap, ids=(0, 1, 2, 3), y=-3.2, k=.82):
    for n, i in enumerate(ids): q = -1 if n % 2 == 0 else 1; PP[i].put((x + q * (gap + 1.15 + .25 * (n // 2)), y + 1.7 * (n // 2) - .3 * n % 1, z0 + (.3 * abs(math.sin(t * 9 + i)) if arm else 0)), t, i, sad=sad, arm=arm, k=k)
def jam_shot(t, z=0):
    s = t - .28; y = 2.6 * (1 - cl(t / .28)) if t < .28 else .25 * math.exp(-s * 4) * abs(math.sin(s * 12)); w = 1 - .10 * math.exp(-max(0, s) * 3) * (s > 0) - .025 * abs(math.sin(t * 11))
    OLD.put(t, 1.55, True, .05); TR.put((.03 * math.sin(t * 40), y, .1), t, w, sad=True, open_=True, sweat=True, puff=1); people(t, 0, 1.28, True, 1, 1.4, (0, 1), -1.7)
    sh = .12 * math.exp(-s * 6) * math.sin(s * 60) if s > 0 else 0
    return [dict(cam=((0, -1, 1.9 + sh), (.2, -15.2 + 1.2 * z, 5.0)), poly=FULL, bg=("burst",), anc=dict(l=(-2.1, 0, 2), r=(2.1, 0, 2), f=(0, -.1, 1.95), top=(0, 0, 4.2)))]
def update(t):
    for p in PP + WK + [TR, TR2]: p.off()
    for o in [m[0] for m in MTS] + [MEMO, TAPE] + TB + [s[0] for s in SAW] + DEB + COIN: o.location = HIDE
    if t < CUT[1]: return jam_shot(t + .2, ease(t, 0, CUT[1]))
    if t < CUT[2]:       # 2000本
        for n, (o, x, y) in enumerate(MTS):
            k = back(t, ORD - .3 + (n // 9) * .055 + (n % 9) * .012, .2); o.location = (x, y, .62 + .12 * abs(math.sin(t * 9 + n))) if k > .02 else HIDE; o.scale = (max(.01, k),) * 3
        z = ease(t, CUT[1], CUT[2] - CUT[1]); return [dict(cam=((FX, 4.5, 0), (FX, -13.5 - 3.2 * z, 14.5 + 3.5 * z)), poly=FULL, bg=("dots", "FFE9A8", "FFC94D"))]
    if t < CUT[3]:       # 寸法のメモ
        k = back(t, MEM - .2, .3); r = t > MEM; MEMO.location = (MX, -.4, 2.4 + 6 * (1 - k)); MEMO.rotation_euler = (0, .07 * math.sin(t * 5), 0); MF.set(t, True)
        for q, p, i in ((-1, WK[0], 0), (1, PP[4], 4)): p.put((MX + q * 2.55, -.2, 0), t, i, sad=r and q > 0, arm=0, k=1.05, turn=-q * .35 if not r else 0)
        z = ease(t, MEM, .3); return [dict(cam=((MX, 0, 2.7), (MX, -15.4 + 1.0 * z, 3.4)), poly=FULL, bg=("burst", "FFB08A", "FF7B4A") if r else ("dots", "BFE9FF", "6CC3F5"), anc=dict(m=(MX, -.5, 4.4), a=(MX - 2.55, 0, 2.5), b=(MX + 2.55, 0, 2.5)))]
    if t < CUT[4]:       # 新しい駅だけ測る
        e = ease(t, OLDS - .05, .22); u, d = split(e, 1010); g = 2.45; NEW.put(t, g); w = ease(t, CUT[3] + .2, .5)
        for q, p in zip((-1, 1), WK): p.put((100 + q * 3.45, -5.4, 1.28), t, q, arm=0, k=.95)
        TAPE.scale = (max(.02, 2 * g * w), 1, 1); TAPE.location = (100 - g + g * w, -7.15, 1.62); TB[0].location = (100 - g, -7.15, 1.62); TB[1].location = (100 - g + 2 * g * w, -7.15, 1.62)
        r = [dict(cam=((100, -3, 2.4 - .3 * e), (100, -20.5, 5.2)), poly=u, bg=("burst", "A5F0E0", "5AD6C0"), anc=dict(tp=(100, -7.1, 1.6)))]
        if e > .02: OLD.put(t, 1.55, True); r.append(dict(cam=((0, -5, 1.0), (0, -16.8, 3.0)), poly=d, bg=("gloom",), anc=dict(o=(-2.6, -7, 1.6))))
        return r
    if t < CUT[5]:       # 新しい駅 ○ / 古い駅 ×
        e = ease(t, NAR - .05, .22); u, d = split(e, 960); NEW.put(t, 2.45); y = 9 - 12.5 * ease(t, CUT[4] - .1, .85); TR.put((100, y, .1), t, 1, j=.05 * abs(math.sin(t * 9)))
        r = [dict(cam=((100, -3, 2.4 - .2 * e), (100, -17.6, 4.6)), poly=u, bg=("dots", "BDF5D3", "6FDD9C"), anc=dict(n=(100, -4, 4.2)))]
        if e > .02:
            s = t - JAM; OLD.put(t, 1.55, True, .06 if s > 0 else 0); y = 7 * (1 - ease(t, JAM - .4, .4)) + (.4 * math.exp(-s * 5) * abs(math.sin(s * 12)) if s > 0 else 0); TR2.put((0, y, .1), t, 1 - (.1 * math.exp(-s * 3) if s > 0 else 0), sad=s > 0, open_=s > 0, sweat=s > 0, puff=s > 0)
            r.append(dict(cam=((0, -3, 2.0), (0, -17.4, 4.8)), poly=d, bg=("burst", "FF9B8A", "FF6B5E") if s > 0 else ("dots", "FFE4C9", "F0B98A"), anc=dict(l=(-1.55, -2.5, 1.3), r=(1.55, -2.5, 1.3), o=(0, 0, 4.2))))
        return r
    if t < CUT[6]:       # ホームを削る
        g = 1.55 + .85 * ease(t, TRIM - .2, max(.8, COST - TRIM - .2)); c = t > COST; OLD.put(t, g, True, .04 if not c else 0)
        for q, p, (e, r) in zip((-1, 1), WK, SAW):
            p.put((q * (g + .95), -5.0, 1.28), t, q, arm=0, k=.95, hands=[(-.45, -.55, .85), (.45, -.55, .85)] if not c else None, sad=c)
            if not c: e.location = (q * (g + .12), -6.9 + .5 * math.sin(t * 6 + q), 1.35); r.rotation_euler = (0, t * 26, 0)
        for i, b in enumerate(DEB):
            if not c and t > TRIM - .3: u = (t * 1.6 + i / 18) % 1; q = -1 if i % 2 else 1; b.location = (q * (g - .2 - (1.2 + i % 3 * .5) * u), -7.2, 1.3 + 2.6 * u * (1.15 - u) * (1 + i % 4 * .3)); b.rotation_euler = (u * 7, i + u * 5, 0)
        for i, b in enumerate(COIN):
            if c: x, y, f = CR[i]; u = ((t - COST) * .75 + f) % 1.1; b.location = (x, y, 9.5 - 11 * u) if t - COST > f * .5 else HIDE; b.rotation_euler = (math.pi / 2, t * 6 + i, 0)
        sh = .03 * math.sin(t * 70) if not c and t > TRIM - .2 else 0
        return [dict(cam=((sh, -3, 2.5), (0, -20.6 + .8 * ease(t, CUT[5], 4), 5.0)), poly=FULL, bg=("burst", "FFE9A8", "FFC94D") if not c else ("gloom",), anc=dict(l=(-1.6, -7, 1.6), r=(1.6, -7, 1.6)))]
    if t > DROP: return jam_shot(0, 0)
    # まず現場
    g = 2.4; OLD.put(t, g); f = ease(t, FIT - .25, .7); m = t < FIT - .2; TR.put((0, 10 - 13 * f, .1), t, 1, j=.07 * abs(math.sin(t * 9)))
    for q, p in zip((-1, 1), WK): p.put((q * 3.4, -5.4, 1.28 + (0 if m else .3 * abs(math.sin(t * 9 + q)))), t, q, arm=0 if m else 1, k=.95)
    if not m: people(t, 0, 1.28, False, 1, 2.9, (0, 1), -2.6)
    w = ease(t, CUT[6] + .15, .45)
    if m: TAPE.scale = (max(.02, 2 * g * w), 1, 1); TAPE.location = (-g + g * w, -7.15, 1.62); TB[0].location = (-g, -7.15, 1.62); TB[1].location = (-g + 2 * g * w, -7.15, 1.62)
    return [dict(cam=((0, -3, 2.5), (0, -20.4 + .6 * f, 4.8)), poly=FULL, bg=("dots", "BFE9FF", "6CC3F5") if m else ("burst", "A5F0E0", "5AD6C0"), anc=dict(tp=(0, -7.1, 1.6), top=(0, -3, 4.3)))]
OLD.put(0, 1.55); NEW.put(0, 2.45)     # 途中のコマから書き出しても位置がそろうように
run(update)
