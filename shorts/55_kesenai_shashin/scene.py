"""消そうとした写真：巨大消しゴム → 海辺の家 → 裁判 → 42万人 → 6回のうち2回は弁護士 → 負け → こするほど増える"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from comic_props import *
W_, GO, BK = M("FFFFFF"), M("FFC83A"), M("2A2438")
def star(r, d, loc, m, parent=None):
    return prism([(r * (1 if i % 2 == 0 else .45) * math.sin(math.pi * i / 5), r * (1 if i % 2 == 0 else .45) * math.cos(math.pi * i / 5)) for i in range(10)][::-1], d, loc, m, parent, .03)
# ---------- 写真のキャラ（原点が足もと。幅2.6） ----------
def card(e):
    p = [box((2.6, .16, 2.3), (0, 0, 1.55), W_, e, .05), box((2.3, .04, .95), (0, -.09, 2.1), M("A8E1FF"), e, 0), box((2.3, .05, .85), (0, -.09, 1.28), M("3F9BE8"), e, 0),
         prism([(-1.15, .86), (-.1, .86), (-.25, 1.35), (-.4, 1.78), (-1.15, 1.82)], .06, (0, -.1, 0), M("7CC46A"), e, 0), box((.52, .1, .34), (-.78, -.12, 1.98), W_, e, 0), prism([(-.36, 0), (.36, 0), (0, .3)], .12, (-.78, -.13, 2.15), M("FF5A5F"), e, 0), ball(.16, (.8, -.1, 2.3), M("FFE03A"), e, (1, .3, 1), 20)]
    return p
class Photo:
    def __init__(s):
        s.o = empty(); s.b = empty((0, 0, 0), s.o); card(s.b); s.f = Face(s.b, .28, -.17, 1.5, 1.9); s.g = Gyo(s.b, -.17, 1.52, 1.9); s.g.o.location.x = .28; s.t = Tears(s.b, 1.5)
        s.h = [ball(.2, (q * 1.45, -.1, 1.3), W_, s.b) for q in (-1, 1)]; s.ft = [ball(.2, (q * .5, -.1, .16), M("FF5A5F"), s.o, (1, 1.3, .8)) for q in (-1, 1)]
    def put(s, loc, t, k=1, sq=0, rot=0, sad=False, gyo=False, cry=False, arm=0):
        s.o.location = loc; s.o.scale = (k * (1 + sq * .4), k, k * (1 - sq)); s.o.rotation_euler = (0, rot, 0); s.b.location.z = .05 * abs(math.sin(t * 7)); s.f.set(t, sad); s.g.on(gyo); s.t.set(t, cry)
        for q, h in zip((-1, 1), s.h): h.location = (q * 1.5, -.1, 1.3 + 1.1 * arm + .1 * arm * math.sin(t * 22 + q))
    def off(s): s.o.location = HIDE
_p = card(None) + (lambda f: [*f.eyes, f.m[0]])(Face(None, .28, -.17, 1.5, 1.9)); [bpy.data.objects.remove(c) for o in _p for c in list(o.children)]; CARD = joined(_p)
for o in [o for o in bpy.data.objects if o.parent is None and o.type == "CURVE"]: o.location = HIDE      # 使わない口
# ---------- 大スター ----------
class Star(Person):
    def __init__(s):
        super().__init__(5); dress(s, 5, GO)
        for q in (-1, 1): box((.36, .08, .25), (q * .24, -.56, 1.46), BK, s.b, .05); box((.1, .03, .05), (q * .3, -.61, 1.52), W_, s.b, 0)
        box((.16, .06, .05), (0, -.57, 1.5), BK, s.b, 0); star(.34, .12, (0, -.05, 2.25), M("FFE03A"), s.b); [ball(.16, (.5 * math.cos(a), .42 * math.sin(a), 1.0), M("FF7BAC"), s.b, seg=14) for a in (2 * math.pi * i / 10 for i in range(10))]
        s.br = Brow(s.b, -.6, 1.68, 1.1); s.t = Tears(s.b, 1.4)
    def put(s, *a, brow=False, cry=False, **k): super().put(*a, **k); s.br.on(brow); s.t.set(a[1], cry)
PH, PH2 = Photo(), Photo(); SS = Star(); S2 = Star()
ER = empty(); box((1.5, .9, 1.1), (0, 0, .55), M("FF8FB4"), ER, .14); box((1.56, .96, 1.25), (0, 0, 1.55), M("3A6BFF"), ER, .06); box((1.58, .98, .3), (0, 0, 1.65), W_, ER, .02)
floor(0, "FFE3EA")
# ---------- 海辺の家 ----------
AX = 100; box((40, 40, .2), (AX, 8, -.1), M("3F9BE8"), bevel=0); [box((1.6 + .5 * (i % 3), .12, .03), (AX - 3.4 + (i * 2.3) % 8, -4.4 + i * .75, .03), M("62B0F0"), None, .01) for i in range(9)]
box((5.2, 4.0, 2.2), (AX - .5, 2.2, 1.0), M("C98F5A"), None, .25); box((5.3, 4.1, .35), (AX - .5, 2.2, 2.2), M("7CC46A"), None, .15)
HS = empty((AX - .7, 1.9, 2.35)); box((2.7, 1.5, 1.4), (0, 0, .7), W_, HS, .05); box((1.3, 1.2, .9), (.35, .1, 1.85), M("FFF0D8"), HS, .05); prism([(-1.0, 0), (1.0, 0), (0, .8)], 1.5, (.35, .1, 2.3), M("FF5A5F"), HS, .03)
for x in (-.95, .95): box((.42, .06, .5), (x, -.77, .85), M("8FD8FF"), HS, .02)
HF = Face(HS, 0, -.8, .72, 1.5); star(.3, .1, (.35, -.55, 1.95), GO, HS)
for x, y in ((-2.3, .5), (1.7, .6)): cyl(.1, 1.5, (x, y, .7), M("9C6A3E"), HS, v=12); [ball(.38, (x + .38 * math.cos(a), y, 1.55 + .14 * math.sin(a * 2)), M("2FB344"), HS, (1.2, .6, .35), 14) for a in (0, 1.5, 3.1, 4.6)]
HC = empty(); ball(.62, (0, 0, 0), M("FFB400"), HC, (1.25, 1, 1)); box((1.5, .2, .22), (1.3, 0, .1), M("FFB400"), HC, .05); box((.12, .2, .6), (2.0, 0, .3), M("FF5A5F"), HC, .03); cyl(.05, .3, (0, 0, .7), BK, HC, v=10); RT = empty((0, 0, .88), HC); box((2.9, .18, .05), (0, 0, 0), BK, RT, 0); box((.18, 2.9, .05), (0, 0, 0), BK, RT, 0)
HCF = Face(HC, -.1, -.6, .05, 1.1); cyl(.2, .3, (-.2, -.5, -.62), BK, HC, rot=(math.pi / 2, 0, 0), v=20); cyl(.12, .33, (-.2, -.52, -.62), M("8FD8FF"), HC, rot=(math.pi / 2, 0, 0), v=20)
# ---------- 裁判 ----------
floor(200, "E9DAF7"); floor(300, "E9DAF7"); GV = empty(); cyl(.5, 1.5, (0, 0, 0), M("B5713F"), GV, .08, rot=(0, math.pi / 2, 0)); [cyl(.56, .18, (q * .62, 0, 0), GO, GV, rot=(0, math.pi / 2, 0)) for q in (-1, 1)]; cyl(.12, 2.6, (0, 1.4, 0), M("8A5230"), GV, rot=(math.pi / 2, 0, 0), v=20)
cyl(1.15, .4, (300, 0, .2), M("8A5230"), None, .06); cyl(1.0, .14, (300, 0, .46), M("B5713F"), None, .03)
def gavel(x, z, up, k=1): GV.location = (x, -.1, z); GV.scale = (k,) * 3; GV.rotation_euler = (-1.0 * up, 0, .35)
# ---------- 新聞と42万人 ----------
NP = empty(); box((3.3, .1, 4.1), (0, 0, 0), M("FFF8E8"), NP, .03); text("号外" if JA else "NEWS", 1.05, (0, -.07, 1.52), M("E8352E"), NP); _c = inst(CARD); _c.parent = NP; _c.location = (0, -.12, -1.5); _c.scale = (.9,) * 3
for i in range(4): box((2.8, .03, .12), (0, -.06, -1.42 - i * .17), M("8A8496"), NP, 0)
QX = 500; box((60, 60, .3), (QX, 0, -.15), M("FFF0C9"), bevel=0); SM = [small(i) for i in range(6)]; CR = []
for r, n in ((3.0, 15), (4.3, 22), (5.6, 29), (6.9, 36), (8.2, 43)):
    for i in range(n): a = 2 * math.pi * (i + .5 * (len(CR) % 2)) / n; CR.append((inst(SM[(len(CR) * 7 + n) % 6]), r, a, random.random()))
TILT = -.5
def crowd(t, t0, dur):
    for o, r, a, j in CR:
        e = ease(t, t0 + (r - 3) / 6 * dur + j * .25, .5); R_ = r + 9 * (1 - e); o.location = (QX + R_ * math.cos(a), .2 + R_ * 1.12 * math.sin(a), .3 + .45 * abs(math.sin(t * 8 + j * 9))) if e > .01 else HIDE; o.rotation_euler = (TILT, 0, 0)
# ---------- 6回のうち2回 ----------
floor(700, "DDF3FF"); SIX = [Person(i) for i in (0, 1, 2, 3, 4, 5)]; SG = [Gyo(p.b) for p in SIX]; LW = [Person(1), Person(4)]
for p, i in zip(LW, (1, 4)):
    dress(p, i, BK); prism([(-.2, .25), (.2, .25), (0, -.2)], .1, (0, -.42, .86), W_, p.b, 0); box((.1, .08, .36), (0, -.5, .78), M("FF3D3D"), p.b, .02); p.bag = empty((.72, -.3, .4), p.b); box((.55, .2, .4), (0, 0, 0), M("9C6A3E"), p.bag, .05); torus(.12, .03, (0, 0, .24), M("5A4632"), p.bag)
    for q in (-1, 1): torus(.17, .03, (q * .22, -.58, 1.42), M("5A4632"), p.b)
# ---------- お金が飛んでいく ----------
floor(900, "FFF0C9"); CM = Person(2); box((.62, .25, .42), (0, -.62, .8), BK, CM.b, .05); cyl(.16, .2, (0, -.8, .8), M("8FD8FF"), CM.b, rot=(math.pi / 2, 0, 0), v=20)
CN = [cyl(.24, .09, HIDE, GO, None, .02, rot=(math.pi / 2, 0, 0), v=28) for _ in range(14)]
# ---------- 増える写真と炎 ----------
floor(1100, "FFE3BF"); GR = [inst(CARD) for _ in range(60)]; GP = sorted([(x * 1.55 + (.77 if z % 2 else 0), z * 1.5) for x in range(-3, 4) for z in range(-2, 7)], key=lambda p: abs(p[0]) + abs(p[1] - 2.2) * .8 + .01 * p[0])[:60]
FI = []
for i in range(9):
    e = empty(); ball(.55, (0, 0, .6), M("FF5A2E"), e, (1, .6, 1.7), 20); ball(.34, (0, -.25, .42), M("FFD23F"), e, (1, .6, 1.5), 16); FI.append(e)

# ---------- 時間割 ----------
LAND = .2; SIXT = tt(0, 1, .52, -.05); SHOT = tt(1, 1.3, .5); HOUSE = tt(1, 2, .42); ERASE = tt(2, 1, 0, .02); HIT = tt(2, 2.35, 1.72); NEWS = tt(3, 0, 0, .05); RUSH = tt(3, 1, 1, -.1); FILL = tt(3, 2, 1.35)
TWO = tt(4, 2, 1, -.02); LAW = tt(4, 3, 1.45, .05); LOSE = tt(5, .45, .3); PAY = tt(5, 1, .48); RUB = tt(6, 0, 0, .15); SPR = tt(6, 1, 1); FIRE = tt(6, 2, 2, -.05); DROP = END - .45; CUT = [s - .12 for s in S]
json.dump(dict(cut=CUT, land=LAND, six=SIXT, shot=SHOT, house=HOUSE, erase=ERASE, hit=HIT, news=NEWS, rush=RUSH, fill=FILL, two=TWO, law=LAW, lose=LOSE, pay=PAY, rub=RUB, spr=SPR, fire=FIRE, drop=DROP), open(f"{W}/events.json", "w"))
NR = 5; rubt = [RUB + (FIRE - .1 - RUB) * i / NR for i in range(NR)]
def hook(t, hit):
    k = ease(t, hit - .2, .2); q = t - hit; sq = .3 * math.exp(-max(0, q) * 2.2) * (q > 0) + (.05 * math.sin(q * 16) if q > 0 else 0)
    PH.put((-.75, 0, 0), t, 1.25, sq=sq, sad=q > 0, gyo=q > 0, cry=q > .2, arm=1 if q > 0 else 0)
    x = -.75 + (.45 * math.sin(q * 13) if q > .25 else 0); z = 3.3 * (1 - sq) + 2.7 * (1 - k); ER.location = (x, -.05, z); ER.rotation_euler = (0, .18 + .12 * math.sin(q * 13) * (q > .25), 0); ER.scale = (1, 1, 1)
    SS.put((2.15, -.9, .35 * abs(math.sin(t * 8))), t, 0, k=1.25, sad=True, brow=True, arm=1, turn=-.2)
def update(t):
    for p in [PH, PH2, SS, S2, CM] + SIX + LW: p.off()
    for o in [ER, HC, GV, NP] + CN + GR + FI: o.location = HIDE
    for o, *_ in CR: o.location = HIDE
    if t < CUT[1]:
        if t < SIXT: hook(t, LAND); return [dict(cam=((.2, 0, 2.9 + shk(t, LAND, .14)), (.2, -14.2 + .7 * ease(t, 0, 2), 4.4)), poly=FULL, bg=("burst",), anc=dict(st=(2.15, -.9, 3.3), ph=(-.75, 0, 2)))]
        z = ease(t, SIXT, 1.2); PH.put((0, 0, 0), t, 1.3, sad=True, cry=True, rot=.05 * math.sin(t * 3)); return [dict(cam=((0, 0, 2.3), (0, -12.2 + 1.4 * z, 3.4)), poly=FULL, bg=("gloom",), anc=dict(ph=(0, 0, 3.6)))]
    if t < CUT[2]:       # 海辺の家
        e = ease(t, CUT[1] - .2, SHOT - CUT[1]); HC.location = (AX + 4.5 - 2.9 * e, -1.2, 6.9 + .15 * math.sin(t * 6)); HC.rotation_euler = (0, -.15 * (1 - e), 0); RT.rotation_euler = (0, 0, t * 31); HCF.set(t); HF.set(t, sad=t > HOUSE + .3); q = t - SHOT; HS.scale = (1, 1, 1 + .16 * math.exp(-q * 5) * math.sin(q * 18)) if q > 0 else (1, 1, 1)
        z = ease(t, HOUSE - .1, .6); return [dict(cam=((AX + .1 - .4 * z, 0, 4.1), (AX + .1 - .4 * z, -15.5 + 2.4 * z, 6.2)), poly=FULL, bg=("dots",), anc=dict(hc=(HC.location.x - .2, -1.7, HC.location.z - .7), hs=(AX - .5, 1, 5.6), hb=(AX - .7, 0, 2.2)))]
    if t < CUT[3]:       # 消して！ → 裁判
        e = ease(t, HIT - .5, .22); u, d = split(e); a = t > ERASE; S2.put((200, 0, .3 * abs(math.sin(t * 9)) if a else 0), t, 0, k=1.45 + .12 * (back(t, ERASE, .2) if a else 0), sad=True, brow=a, arm=1 if a else 0, rot=.05 * math.sin(t * 30) if a else 0)
        r = [dict(cam=((200, 0, 1.9 + .3 * (1 - e)), (200, -10.6 + .6 * e, 2.7)), poly=u, bg=("burst", "FF9B8A", "FF6B5E") if a else ("gloom",), anc=dict(st=(200, 0, 3.9)))]
        if e > .02: k = ease(t, HIT - .14, .14); q = t - HIT; gavel(300, 1.05, (1 - k) + (.25 * math.exp(-q * 6) * abs(math.sin(q * 14)) if q > 0 else 0), 1.15); r.append(dict(cam=((300, 0, 1.15 + shk(t, HIT, .14)), (300, -9.6, 2.9)), poly=d, bg=("burst", "CDB9F2", "A98BE0"), anc=dict(gv=(300, 0, 1.2))))
        return r
    if t < CUT[4]:       # ニュース → 42万人
        if t < RUSH: k = ease(t, CUT[3] - .05, .5); NP.location = (QX + 100, 0, 2); NP.scale = (max(.05, k),) * 3; NP.rotation_euler = (0, (1 - k) * 9 + .04 * math.sin(t * 20), 0); return [dict(cam=((QX + 100, 0, 2), (QX + 100, -11, 2.6)), poly=FULL, bg=("speed", "FFD9A0", "FFFFFF", "FFB85C"), anc={})]
        crowd(t, RUSH, max(.6, FILL + .7 - RUSH)); PH2.put((QX, .2, .2), t, 1.15, gyo=True, arm=1); PH2.o.rotation_euler = (-.5, 0, .05 * math.sin(t * 15)); z = ease(t, RUSH, 2.2); return [dict(cam=((QX, -.3, 0), (QX, -15 - 4 * z, 24 + 6 * z)), poly=FULL, bg=("burst",), anc=dict(ph=(QX, .2, 3)))]
    if t < CUT[5]:       # 2回は弁護士
        for i, p in enumerate(SIX):
            x, b = -1.8 + 1.8 * (i % 3), i // 3; z = back(t, CUT[4] + .12 * i, .22); g = i in (1, 5); on = t > LAW
            if g and on: continue
            p.put((700 + x + (.45 if b else -.1), 1.6 * b, .75 * b - (1 - z) * 3), t, i, arm=0, up=.35 * abs(math.sin((t - TWO) * 10)) if g and t > TWO else 0); SG[i].on(t > LAW and not g)
        if t > LAW:
            k = back(t, LAW, .25)
            for j, p in enumerate(LW): p.put((700 + (-1.05, 1.15)[j], -1.9, .3 * abs(math.sin((t - LAW) * 7 + j)) * math.exp(-(t - LAW))), t, j, k=.9 + .45 * k, arm=0)
        z = ease(t, LAW - .05, .25); return [dict(cam=((700 + .1, 0, 1.9 - .1 * z), (700 + .1, -12.6 + .2 * z, 3.6)), poly=FULL, bg=("burst", "A5F0E0", "5AD6C0") if t > LAW else ("dots", "FFE9A8", "FFC94D"), anc=dict(l0=(700 - 1.05, -1.9, 2.9), l1=(700 + 1.15, -1.9, 2.9), a=(700 - .1, 0, 2.4), b=(700 + 2.25, 1.6, 3.1)))]
    if t < CUT[6]:       # 負けて、お金を払う
        k = ease(t, LOSE - .15, .15); q = t - LOSE; z = ease(t, PAY - .2, .4); sq = .55 * math.exp(-q * 1.6) if q > 0 else 0; S2.put((900 - 1.5 * z, 0, 0), t, 0, k=1.35, sad=True, sq=sq, cry=q > 0, arm=0 if q > 0 else 1)
        gavel(900 + 0 * z, 1.6 + 1.9 * (1 - sq) - .5 + 9 * ease(t, PAY - .45, .3), 1 - k, 1.2)
        if z > .02:
            CM.put((900 + 1.75 + 2.5 * (1 - z), 0, .25 * abs(math.sin(t * 8))), t, 2, k=1.2, arm=0)
            for i, c in enumerate(CN): u = (t - PAY - i * .1) * 1.15; u = u % 1.4 if u > 0 else -1; c.location = (900 - 1.2 + 2.7 * u, -.9, 1.6 + 2.4 * math.sin(math.pi * u) + .3 * (i % 3)) if 0 < u < 1 else HIDE; c.rotation_euler = (math.pi / 2, 0, t * 9 + i)
        return [dict(cam=((900, 0, 2.3 + shk(t, LOSE, .14)), (900, -12.6, 3.4)), poly=FULL, bg=("gloom",) if t < PAY else ("dots", "CDB9F2", "A98BE0"), anc=dict(st=(900 - 1.5 * z, 0, 3.4), cm=(900 + 1.75, 0, 3.0)))]
    if t < DROP - .2:    # こするほど増える → 炎上
        n = sum(t > a for a in rubt); cnt = min(60, (1, 2, 4, 12, 28, 60)[n])
        for i, o in enumerate(GR[:cnt]):
            b0 = next(a for a, c in zip([-9] + rubt, (1, 2, 4, 12, 28, 60)) if i < c); k = back(t, b0, .22); x, z = GP[i]; o.location = (1100 + x, 2.0 - .02 * i, z + .06 * math.sin(t * 9 + i)); o.scale = (.58 * max(.02, k),) * 3; o.rotation_euler = (0, .12 * math.sin(i * 2.4) + .05 * math.sin(t * 8 + i), 0)
        f = back(t, FIRE, .3) if t > FIRE else 0
        if t < FIRE: x = .55 * math.sin(t * 15); ER.location = (1100 + x, -1.2, 2.3); ER.rotation_euler = (0, .2 * math.sin(t * 15), 0); ER.scale = (.8,) * 3
        else:
            for i, e in enumerate(FI): e.location = (1100 - 2.8 + .7 * i, -.6 - .3 * (i % 2), -.3); e.scale = (1.1 * f, 1, f * (1.5 + .4 * math.sin(t * 13 + i * 2)))
        up = ease(t, FIRE - .2, .25); SS.put((1100 + 1.9 * (1 - up), -1.9, .0 + .5 * up), t, 0, k=1.15 + .1 * up, sad=True, brow=t < FIRE, arm=1, cry=t > FIRE)
        return [dict(cam=((1100, 0, 2.6 + shk(t, FIRE, .12)), (1100, -12.8, 3.4)), poly=FULL, bg=("dots", "FFE9A8", "FFC94D") if t < FIRE else ("burst", "FF9B5A", "FF5A3C"), anc=dict(st=(1100, -1.9, 3.3)))]
    hook(t, END + LAND); return [dict(cam=((.2, 0, 2.9), (.2, -14.2, 4.4)), poly=FULL, bg=("burst",), anc={})]
run(update)
