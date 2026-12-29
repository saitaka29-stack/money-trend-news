"""参加したら負けのオークション：千円札に1200円と叫ぶ2人 → 2番目も払うルール → みんな得だと手を挙げる → やめたら900円ムダ → 値段の柱が天井を突き破る → 教室で204ドル → 先に上限を決めた人だけ笑う → また冒頭へ"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from comic_fun import *
class Bill:
    """架空のお札キャラ（本物に似せない）"""
    def __init__(s, n, c="6FCB8A", c2="D6F5DE"):
        s.o = empty(); box((3.4, .14, 1.9), (0, 0, 0), M(c), s.o, .06); box((3.05, .18, 1.55), (0, 0, 0), M(c2), s.o, .04)
        for x, z in ((-1.02, .47), (1.02, -.47)): text(n, .42, (x, -.11, z), M("2B7A4B"), s.o)
        s.f = Face(s.o, 0, -.14, .06, 1.7)
    def put(s, loc, t, k=1, rot=0, turn=0, sad=False): s.o.location = loc; s.o.scale = (k,) * 3; s.o.rotation_euler = (0, rot, turn); s.f.set(t, sad)
def yell(p):
    """怒り眉＋大きく開いた口"""
    for o in p.g_["laugh"][2:5]: o.hide_render = False
    p.g_["angry"][2].hide_render = True
def host():
    """司会者：蝶ネクタイとシルクハット"""
    p = Emo(5); [ball(.13, (q * .13, -.45, .98), M("FFD23F"), p.b, (1.2, .5, .9), 14) for q in (-1, 1)]; cyl(.42, .6, (0, .05, 2.2), M("2A2438"), p.b, .04); cyl(.7, .08, (0, .05, 1.92), M("2A2438"), p.b, .02); cyl(.43, .13, (0, .05, 2.0), M("FF3B3B"), p.b, 0); return p
def gavel():
    e = empty(); cyl(.07, 1.1, (0, 0, -.35), M("8A5A34"), e, .01, v=14); cyl(.27, .8, (0, 0, .25), M("B5733F"), e, .05, (0, math.pi / 2, 0)); [cyl(.29, .12, (q * .32, 0, .25), M("FFD23F"), e, .02, (0, math.pi / 2, 0)) for q in (-1, 1)]; return e
def podium(x, y, k=1, c="7A4A2A"): e = empty((x, y, 0)); e.scale = (k,) * 3; box((1.7, .8, 1.5), (0, 0, .75), M(c), e, .06); box((2.0, 1.0, .2), (0, 0, 1.55), M("FFB400"), e, .05); return e
def wing(c): e = empty(); e.scale = (1.5,) * 3; cyl(.3, .1, (0, 0, 0), M("FFD23F"), e, rot=(math.pi / 2, 0, 0)); cyl(.2, .12, (0, 0, 0), M("FFB400"), e, rot=(math.pi / 2, 0, 0)); w = [ball(.3, (q * .45, .05, .12), M("FFFFFF"), e, (1.1, .2, .55), 14) for q in (-1, 1)]; return e, w

R_, B_ = Emo(0), Emo(1); BL = Bill("1000" if JA else "10"); BL2 = Bill("20", "8FB8E8", "E2EEFF"); H = host(); G = gavel(); CR = [Emo(i) for i in (2, 3, 4, 5, 8)]; CO = [coin(1.25) for _ in range(12)]; WG = [wing(0) for _ in range(6)]; COOL = Emo(2); OW = Emo(6)
SW = [ball(.13, HIDE, M("58C4FF"), None, (.8, .6, 1.3), 12) for _ in range(10)]; LIM = Sign("上限\n500円" if JA else "MY MAX\n$5", .8 if JA else .72, 3.2, 2.2, "1FBF5B", "FFFFFF", "FFFFFF")
PA, PB = ([cyl(1.12, .42, HIDE, M(c1 if i % 2 else c2), None, .06) for i in range(26)] for c1, c2 in (("FFD23F", "FFB400"), ("FFD23F", "FFB400")))
# 場所
floor(0, "6B2740"); podium(0, .5, 1.25)
floor(200, "8A5A34"); box((12, .3, 9), (200, 3.2, 4.4), M("5B2A86"), bevel=0); podium(201.5, -.6, .95); floor(300, "4A4668")
for q in (-1, 1): [cyl(.42, 9, (200 + q * (3.2 + .62 * i), 1.6 + .15 * i, 5.0), M("E0364F" if i % 2 else "C4243F"), bevel=0) for i in range(5)]
floor(400, "C98A4A"); floor(600, "FF9B5A"); floor(700, "4A4668"); floor(800, "6B2740"); floor(1200, "7BD389"); floor(1000, "C9A06A"); box((3.6, 1.6, 1.7), (998.35, 1.4, .85), M("B5733F"), None, .06)
ROOF = [box((3.3, 3, .5), (800 + q * 1.62, .2, 0), M("8E99AB"), None, .05) for q in (-1, 1)]; CHIP = [box((.45, .4, .35), HIDE, M("8E99AB"), None, .05) for _ in range(8)]
box((8.6, .3, 4.6), (1000, 2.6, 4.9), M("8A5A34"), bevel=.05); box((8.2, .34, 4.2), (1000, 2.55, 4.9), M("1F6B4F"), bevel=.02); [box((1.7, .9, .18), (1000 + x, -1.9, .95), M("E8C48A"), None, .04) for x in (-2.05, 0, 2.05)]
[box((.14, .7, .9), (1000 + x + q * .7, -1.9, .45), M("8E99AB"), None, 0) for x in (-2.05, 0, 2.05) for q in (-1, 1)]

ASK = tm(0, 2.0, 1.0); BUT = tm(1, 1.0, 1.0); PAY = tm(1, 3.15, 1.62); TWO = tm(2, 1.0, 1.0); ALL = tm(2, 2.0, 2.0); SAY = tm(3, 1.0, .6); GET = tm(3, 2.0, 1.1); QUIT = tm(3, 3.0, 2.0); LOSE = tm(3, 4.0, 3.0); B2 = tm(4, 1.0, 1.0); GO = tm(4, 2.0, 2.0); TW = tm(5, 1.0, 1.0); BIG = tm(5, 2.0, 3.0); CALM = tm(6, 1.0, 1.0); LIMT = tm(6, 2.0, 1.35); DROP = END - .3
events(ask=ASK, but=BUT, pay=PAY, two=TWO, all=ALL, say=SAY, get=GET, quit=QUIT, lose=LOSE, b2=B2, go=GO, tw=TW, big=BIG, calm=CALM, limt=LIMT, drop=DROP)
def sweat(t, L):
    """汗：L=(x, z, 大きさ) の人の両側に飛ぶ"""
    for i, o in enumerate(SW):
        x, y, z, k = L[i % len(L)]; u = (t * 1.7 + i * .37) % 1; q = 1 if (i // len(L)) % 2 else -1; o.location = (x + q * k * (.5 + .5 * u), y - .3, z + k * (.5 * math.sin(math.pi * u) - .3 * u)); o.scale = (.8 * k * .6, .5 * k * .6, 1.2 * k * .6)
def fight(p, x, t, k, q, z=0, ph=0, on=True, y=-.3):
    """にらみ合い：q=向き（1なら右を向く）"""
    a = abs(math.sin(t * 8 + ph)); p.go((x, y, z + .12 * a), t, "angry", k=k, turn=q * .38, rot=q * (.05 + .05 * a), hands=[(-.62, -.35, .8 + (1.05 * a if q > 0 else 0)), (.62, -.35, .8 + (1.05 * a if q < 0 else 0))], ph=ph)
    if on: yell(p)
def hook(t):
    turnA = (t * 1.6) % 1 < .5; j = shake(t, ASK, .1); fight(R_, -1.62, t, 1.72, 1, on=turnA); fight(B_, 1.62, t, 1.72, -1, ph=1.6, on=not turnA); sweat(t, [(-1.62, -1.2, 3.1, 1.7), (1.62, -1.2, 3.1, 1.7)])
    BL.put((0, .5, 4.75 + .1 * math.sin(t * 5)), t, 1.08 + .05 * math.sin(t * 9), .05 * math.sin(t * 16), 0, True)
    return [shot(0, 13.4 - .9 * ease(t, 0, 1.6) * (t < DROP), 2.75 + j, 3.3, bg=("burst",), r=(-1.6, -.8, 3.6), b=(1.6, -.8, 3.6))]
def update(t):
    hideall(OW, R_, B_, BL, BL2, H, G, *CR, *CO, *[w[0] for w in WG], COOL, *SW, LIM, *PA, *PB, *ROOF, *CHIP)
    if t < CUT[1] or t >= DROP: return hook(t)
    if t < CUT[2]:
        e = ease(t, BUT, .22); q = t - CUT[1]; u, d = split(e, 960); hit = CUT[1] + .3
        H.go((201.5, .3, .6), t, "laugh" if t > hit else "", k=1.35, hands=[(-.6, -.45, 1.5), (.62, -.2, .8)]); G.location = (200.75, -.7, 3.0); G.scale = (1.25,) * 3; G.rotation_euler = (0, -1.5 * ease(t, hit - .12, .12) + .5, 0)
        R_.go((198.7, -.5, .3 * abs(math.sin(t * 8))), t, "laugh", k=1.35, arm=1); BL.put((198.7, -.8, 4.35 + .4 * abs(math.sin(t * 8))), t, .72, .08 * math.sin(t * 9))
        r = [shot(200, 13.2, 2.6 + .3 * e, 3.3, u, ("dots", "FFD36B", "FFB02E"), w=(198.7, -.8, 5.2), ho=(201.5, 0, 4.3))]
        if e > .02:
            p = t > PAY; B_.go((300 + (.04 * math.sin(t * 60) if p else 0), -.3, 0), t, "angry" if not p else "hold", k=1.45, sad=True, hands=[(-.52, -.35, 1.7), (.52, -.35, 1.7)] if p else None)
            if p:
                for i, (o, ws) in enumerate(WG):
                    v = ((t - PAY) * .9 + i / 6) % 1; s_ = -1 if i % 2 else 1; o.location = (300 + s_ * (1.0 + 2.6 * v), -.6, 1.2 + 2.2 * v + .15 * math.sin(t * 12 + i)); [setattr(w, "rotation_euler", (0, g * .6 * math.sin(t * 26 + i), 0)) for w, g in zip(ws, (1, -1))]
            r.append(shot(300, 12.4, 1.0, 2.6, d, ("gloom",) if p else ("burst", "C9D4FF", "9FB0EE"), b=(300, -.5, 3.0)))
        return r
    if t < CUT[3]:
        g = t > ALL; BL.put((400, .8, 4.9 + .12 * math.sin(t * 6)), t, 1.15, .06 * math.sin(t * 7))
        for i, (p, x, y) in enumerate(zip(CR, (-2.2, 2.2, 0, -1.15, 1.15), (.2, .2, .3, -1.5, -1.5))):
            up = g or (i == 0 and t > CUT[2] + .1) or (i == 1 and t > TWO); p.go((400 + x, y, .28 * abs(math.sin(t * 9 + i * 1.1)) if up else 0), t, "laugh" if up else "", k=1.12, ph=i, hands=[(-.6, -.2, .8), (.62, -.2, 2.0 + .12 * math.sin(t * 20 + i))] if up else None)
        return [shot(400, 13.4 - .8 * ease(t, ALL, .3), 2.5, 3.6, bg=("burst", "FFE98A", "FFD23F") if g else ("dots", "BFE9FF", "6CC3F5"), a=(397.8, 0, 3.0), b=(402.2, 0, 3.0))]
    if t < CUT[4]:
        e = ease(t, GET - .1, .22)
        if JA and t < SAY - .08:      # 日本版は先に「900円の人」を見せる
            B_.go((700, -.3, .15 * abs(math.sin(t * 7))), t, "", k=2.0, hands=[(-.6, -.2, .8), (.62, -.3, 1.9)]); return [shot(700, 13.2, 2.6, 3.2, bg=("dots", "BFE9FF", "6CC3F5"), b=(700, -.5, 4.4))]
        if t < LOSE:
            u, d = split(e, 860); g = t > SAY; R_.go((600 + (0 if e < .02 else 0), -.3, .2 * abs(math.sin(t * 9))), t, "angry", k=2.0, hands=[(-.6, -.2, .8), (.62, -.3, 1.9)] if g else None, sq=bounce(t, SAY, .14)); (yell(R_) if g else None)
            r = [shot(600, 13.2 - .6 * ease(t, SAY, .15), 2.3 + .55 * e, 3.2, u, ("burst", "FF9B8A", "FF6B5E"), r=(600, -.6, 4.4))]
            if e > .02:
                q = t > QUIT; j = .03 * math.sin(t * 58); B_.go((700 + j, -.3, 0), t, "hold" if q else "flat", k=1.7, sad=q, hands=[(-.52, -.35, 1.7), (.52, -.35, 1.7)] if q else [(-.2, -.6, .95), (.2, -.6, .95)]); sweat(t, [(700, -1.1, 2.9, 1.5)])
                r.append(shot(700, 12.6, 1.35, 2.8, d, ("gloom",), b=(700, -.5, 3.6)))
            return r
        B_.go((700 + .03 * math.sin(t * 58), -.3, 0), t, "hold", k=1.9, sad=True, hands=[(-.52, -.35, 1.7), (.52, -.35, 1.7)])
        for i, (o, ws) in enumerate(WG):
            v = ((t - LOSE) * .8 + i / 6) % 1; s_ = -1 if i % 2 else 1; o.location = (700 + s_ * (1.2 + 1.6 * v), -.6, 1.0 + 4.6 * v + .15 * math.sin(t * 12 + i)); [setattr(w, "rotation_euler", (0, g * .6 * math.sin(t * 26 + i), 0)) for w, g in zip(ws, (1, -1))]
        return [shot(700, 13.4 - 1.2 * ease(t, LOSE, .2), 2.6 + shake(t, LOSE, .12), 3.2, bg=("gloom",), b=(700, -.5, 4.3))]
    if t < CUT[5]:
        # 値段の柱：交互にせり上がり、天井を突き破る
        x = t - CUT[4]; ha = 1.2 * back(t, CUT[4] + .05, .25) + (1.7 * back(t, GO, .2) if t > GO else 0); hb = 2.2 * back(t, B2, .25) if t > B2 else .2
        if t > GO: v = t - GO; ha += 5.5 * v * v; hb += 5.5 * max(0, v - .12) ** 2 + (1.6 * back(t, GO + .1, .2) if t > GO + .1 else 0)
        for P_, h, s_ in ((PA, ha, -1), (PB, hb, 1)):
            for i, o in enumerate(P_):
                z = h - .21 - .42 * i
                if z > -.4: o.location = (800 + s_ * 1.55 + .05 * math.sin(i * 2.3), 0, z)
        up = max(ha, hb); fight(B_, 800 - 1.55, t, 1.25, 1, ha, on=t < B2 or t > GO); fight(R_, 800 + 1.55, t, 1.25, -1, hb, 1.6, on=t > B2); sweat(t, [(798.45, -1, ha + 2.3, 1.2), (801.55, -1, hb + 2.3, 1.2)])
        BR = 7.6; hz = up + 2.9; br = hz > BR; tb = GO + .62
        for q, o in zip((-1, 1), ROOF): w = ease(t, tb - .12, .3); o.location = (800 + q * (1.62 + 1.1 * w), .2, BR + .5 * w); o.rotation_euler = (0, -q * .7 * w, 0)
        if t > tb:
            for i, o in enumerate(CHIP): v = t - tb; a = i * .8 + .2; o.location = (800 + 3.4 * v * math.cos(a) * 1.4, -1, BR + 5 * v * abs(math.sin(a)) - 7 * v * v); o.rotation_euler = (v * 9, v * 7 + i, 0)
        cz = 2.5 + max(0, up - 1.6) * .82; BL.put((800, .9, cz + 2.55), t, .7, .1 * math.sin(t * 18), 0, True)
        return [shot(800, 13.6, cz + shake(t, GO, .12) + shake(t, tb, .15), cz + .9, bg=("burst",) if t > GO else ("speed", "FFD36B", "FFFFFF", "FFB02E"), a=(798.45, -.5, ha + 3.0), b=(801.55, -.5, hb + 3.0))]
    if t < CUT[6]:
        g = t > BIG; OW.go((998.35, 1.1, 1.75), t, "laugh" if g else "", k=1.3, hands=[(-.6, -.2, .8), (.75, -.3, 1.55)]); BL2.put((1001.1, 1.5, 4.9 + .08 * math.sin(t * 6)), t, .95 + .12 * (math.exp(-(t - TW) * 6) if t > TW else 0), .05 * math.sin(t * 8), 0, g)
        for i, (p, x) in enumerate(zip((CR[1], CR[0], CR[4]), (-2.05, 0, 2.05))):
            up = t > CUT[5] + .3 + i * .25; m = "angry" if g and i != 1 else ("laugh" if up and i != 1 else ("hold" if g else "")); p.go((1000 + x, -1.2, .55 + (.22 * abs(math.sin(t * 10 + i)) if g else 0)), t, m, k=.98, ph=i, hands=[(-.6, -.2, .8), (.62, -.2, 2.0 + .1 * math.sin(t * 22 + i))] if up else None)
            if g and i != 1: yell(p)
        return [shot(1000, 13.8 - .9 * ease(t, CUT[5], 3), 2.9 + shake(t, BIG, .16), 3.9, bg=("dots", "FFF1CF", "FFE0A0"), b=(1001, 1.2, 5.6))]
    # 上限を決めた人だけが笑って立っている。奥の2人はまだ叫んでいる
    g = t > LIMT; fight(R_, 1200 - 2.15, t, .95, 1, y=2.2); fight(B_, 1200 + 2.15, t, .95, -1, ph=1.6, y=2.2); sweat(t, [(1197.85, 1.3, 1.8, .9), (1202.15, 1.3, 1.8, .9)])
    COOL.go((1200, -1.4, .3 * abs(math.sin((t - LIMT) * 9)) if g else 0), t, "", k=1.45, arm=1 if t > CALM else 0, sq=bounce(t, LIMT, .15))
    if t > CALM - .1: LIM.put((1200, -1.5, 4.75), back(t, CALM - .1, .25), .04 * math.sin(t * 8))
    return [shot(1200, 13.2 - .7 * ease(t, LIMT, .25), 2.7 + shake(t, LIMT, .1), 3.4, bg=("burst", "9BF0C8", "52D9A0") if g else ("dots", "BFE9FF", "6CC3F5"), c=(1200, -1.5, 3.4))]
run(update)
