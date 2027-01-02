"""渋滞：ぎっしりの車 → 事故も工事もなし → 犯人は坂くん → 次々ブレーキ → 円の上を波が伝わる → すき間くんが吸収 → 予定の余白"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from comic_road import *
RD, WHT = "5B6075", M("FFFFFF")
def road(x, c="8FD08A", y=0, w=3.0): floor(x, c); box((18, w, .06), (x, y, .03), M(RD), None, 0); return [box((1.1, .16, .04), HIDE, WHT, None, 0) for _ in range(9)]
def dash(D_, x, t, v, y=0):
    for i, o in enumerate(D_): o.location = (x + (i * 2 - t * v) % 18 - 9, y, .08)
# 0
box((16, 44, .3), (0, 12, -.15), M(RD), None, 0); [box((.16, 1.6, .04), (q * 1.25, -7 + 3.2 * i, .03), WHT, None, 0) for q in (-1, 1) for i in range(13)]; F0 = [Front(CC[(i * 5 + i // 3) % 6]) for i in range(18)]
# 1
A1 = 200; floor(A1, "FFE9B8"); CN = empty(); cone(.75, .12, 1.9, (0, 0, 1.05), M("FF7A1A"), CN); cyl(.47, .32, (0, 0, 1.05), WHT, CN, 0); box((1.9, 1.6, .2), (0, 0, .1), M("FF7A1A"), CN, .05); CR = Auto("8E9AB0"); X1 = [cross(.85), cross(.85)]; B1 = 260; D1 = road(B1); L1 = [Auto(CC[i]) for i in range(3)]
# 2
A2 = 400; floor(A2, "4B5488"); SL = Slope(); C2 = Auto("FFC93C")
# 3
A3 = 600; floor(A3, "8FD08A"); S3 = Slope(9.5, 1.5); C3 = Auto("FFC93C"); B3 = 660; D3 = road(B3, w=3.4); L3 = [Auto(CC[i]) for i in (0, 1, 3)]
# 4 : 最適速度モデル（追従の式）を解いた22台。実際の実験と同じ台数
A4 = 800; box((18, 18, .3), (A4, 0, -.15), M("8FD08A"), None, 0); N4, R4, LL = 22, 3.0, 44.0
torus(R4, .62, (A4, 0, 0), M(RD), None, (0, 0, 0), (1, 1, .1)); L4 = [Auto(CC[i % 6]) for i in range(N4)]
def simulate():
    V = lambda h: math.tanh(h - 2) + math.tanh(2); x = [i * 2.0 for i in range(N4)]; v = [V(2)] * N4; x[0] += .4; out = []
    for n in range(6001):
        if n >= 4000 and n % 10 == 0: out.append((x[:], v[:]))
        a = [V((x[(i + 1) % N4] - x[i]) % LL) - v[i] for i in range(N4)]; v = [p + q * .05 for p, q in zip(v, a)]; x = [p + q * .05 for p, q in zip(x, v)]
    return out
SIM = simulate(); SL.put((A2, 0, 0), 0); S3.put((A3, 0, 0), 0)     # 途中のコマから描いても原点に残らないように
# 5
A5 = 1000; D5 = road(A5, "A8E0C0", w=3.4); H5 = Auto("FFC93C"); F5 = Auto("FF5A5F"); K5 = Auto("3A86FF")
class Gap(Thing):
    """すき間くん（ふかふかのクッション）"""
    def __init__(s): m = M("7CF0B0"); s.base(.8, m, hz=.95, r=.16, fx=.35); ball(.95, (0, 0, 1.05), m, s.b, (1, .7, .95), 32); s.f = SFace(s.b, 0, -.68, 1.1, 1.6)
G5 = Gap()
# 6
A6 = 1200; floor(A6, "D5DAF0"); B6 = 1260; floor(B6, "FFE9B8")
def board(x, rows):
    e = empty((x, .6, 0)); box((3.5, .25, 4.1), (0, 0, 2.3), M("FFFFFF"), e, .06); box((3.5, .3, .5), (0, 0, 4.4), M("FF5A5F"), e, .05); r = []
    for z, c, s in rows: q = empty((0, -.18, z), e); box((3.0, .14, .56), (0, 0, 0), M(c), q, .04); r.append(q)
    return e, r
E6, R6 = board(A6 + 1.35, [(3.75, "3A86FF", "会議"), (3.1, "8338EC", "資料"), (2.45, "2EC4B6", "電話"), (1.8, "FF8A3D", "会議"), (1.15, "3A86FF", "商談"), (.5, "8338EC", "返信")]); P6 = Shock(0)
E7, R7 = board(B6 + 1.35, [(3.6, "3A86FF", "会議"), (2.2, "2EC4B6", "資料"), (.8, "FF8A3D", "商談")]); P7 = Emo(1); G7 = [Gap() for _ in (0, 1)]
def off(): gone(F0, CN, CR, X1, L1, C2, C3, L3, L4, H5, F5, K5, G5, P6, P7, G7)
NOT = CUT[1] + .25; STOP = tm(1, 1); WHO = CUT[2]; HILL = tm(2, 1) + .25; SLOW = CUT[3] + .45; BRK = tm(3, 1); WAVE = CUT[4] + .25; HALT = tm(4, 1) + .2; TIP = tm(5, .45); ABS = tm(5, 1); REST = tm(5, 2); SAME = CUT[6]; FREE = tm(6, 1); GO = tm(6, 2); LOOP = END - .3
events(no=NOT, stop=STOP, hill=HILL, slow=SLOW, brk=BRK, wave=WAVE, halt=HALT, tip=TIP, absb=ABS, rest=REST, free=FREE, go=GO, loop=LOOP)
def hook(t):
    for i, c in enumerate(F0): r, l = divmod(i, 3); c.put((2.5 * (l - 1), -2.6 + 5.0 * r + .5 * (l % 2), 0), t, ("grin", "shock", "sad")[(i * 2 + r) % 3], 1, i, .05 * abs(math.sin(t * 9 + i)))
    return [dict(cam=((0, 0, 1.75), (0, -14.6 + .7 * ease(t, 0, CUT[1]), 8.6)), poly=FULL, bg=("burst",), anc={})]
def update(t):
    off()
    if t < CUT[1] or t >= LOOP: return hook(t if t < CUT[1] else 0)
    if t < CUT[2]:
        e = ease(t, STOP - .1, .22); u, d = split(e, 940); CR.put((A1 - 1.6, 0, 2.9), t, "sad", .95, rot=.12, run=0); CN.location = (A1 + 1.75, 0, 2.75); CN.scale = (1, 1, 1)
        for i, x in enumerate(X1): k = pop_(t, NOT + .32 * i); put(x, ((A1 - 1.6, A1 + 1.75)[i], -1.6, 4.0), .85 * k)
        r = [shot(A1, 14.2, 3.2, 3.9, u, ("dots", "FFF2C2", "FFD36B"))]
        if e > .02:
            dash(D1, B1, 0, 0, -1.2); [c.put((B1 - 2.5 + 2.45 * i + 1.6 * (1 - ease(t, STOP, .3)) * -1, 0, 0), t, "shock", .82, brake=1, run=0, ph=i) for i, c in enumerate(L1)]; r.append(shot(B1, 14.6, .2 + shake(t, STOP + .1, .12), 3.0, d, ("burst", "FFB3C7", "FF8FAE")))
        return r
    if t < CUT[3]:
        n = t > HILL; SL.put((A2, 0, 0), t, "grin" if n else "shock"); x = A2 - 2.6 + 1.5 * (t - CUT[2]); C2.put((x, -.1, SL.at(x)), t, "", .95, rot=-SL.a)
        return [shot(A2, 14.2, 2.4 + shake(t, HILL, .1), 3.0, FULL, ("gloom",) if not n else ("burst", "C9B3FF", "A98BFF"), s=(A2, -1.5, 1))]
    if t < CUT[4]:
        e = ease(t, BRK - .1, .22); u, d = split(e, 900); S3.put((A3, 0, 0), t); x = A3 - 2.2 + 2.6 * (1 - math.exp(-(t - CUT[3]) * .9)); C3.put((x, -.1, S3.at(x)), t, "sad" if t > SLOW else "", 1.1, rot=-S3.a)
        r = [shot(A3, 13.6, 2.9 + .1 * e, 3.3, u, ("dots", "DDF5FF", "9FD8F5"), c=(x, -.6, S3.at(x) + 2))]
        if e > .02:
            dash(D3, B3, t, 3.5 * (1 - ease(t, BRK + .9, .8)), -1.3)
            for i, c in enumerate(L3): b = ease(t, BRK + .25 + .5 * (2 - i), .12); c.put((B3 - 2.5 + 2.5 * i + .25 * b, 0, 0), t, "shock" if b > .5 else "", .84, brake=b, run=1 - b, ph=i)
            r.append(shot(B3, 14.6, .55, 3.0, d, ("speed",) if t < BRK + 1.3 else ("burst", "FFB3C7", "FF8FAE"), **{f"k{i}": (B3 - 2.5 + 2.5 * i, -.6, 2.0) for i in range(3)}))
        return r
    if t < CUT[5]:
        g = .52 * ease(t, WAVE, 1.3); q = min(len(SIM) - 1, int((t - CUT[4]) * 11)); x, v = SIM[q]; off_ = (t - CUT[4]) * 2.2; m = sum(p - i * 2 for i, p in enumerate(x)) / N4
        for i, c in enumerate(L4):
            s = (i * 2 + off_) * (1 - g) + (x[i] - m + off_) * g; a = 2 * math.pi * s / LL - 1.2; w = v[i] < .75 and g > .12; c.put((A4 + R4 * math.cos(a), R4 * math.sin(a), .06), t, "shock" if w else "", .245, brake=float(w) * 2.2, turn=a + math.pi / 2, ph=i, run=0 if w else 1)
        e = ease(t, HALT - .1, .22); u, d = split(e, 1000); r = [dict(cam=((A4, -.3 - .5 * e, .2), (A4, -10.2, 12.6)), poly=u, bg=("dots", "8FD08A", "79C274"), anc={})]
        if e > .02: dash(D3, B3, 0, 0, -1.3); [c.put((B3 - 2.5 + 2.5 * i, 0, 0), t, "shock", .84, brake=1, run=0, ph=i) for i, c in enumerate(L3)]; r.append(shot(B3, 14.6, .3 + shake(t, HALT + .1, .12), 3.0, d, ("burst", "FFB3C7", "FF8FAE")))
        return r
    if t < CUT[6]:
        b = ease(t, ABS, .15); q = ease(t, ABS + .1, .3) - ease(t, REST + .5, .5) * .6; dash(D5, A5, t, 3.2, -1.3); F5.put((A5 + 2.55 - .75 * q, 0, 0), t, "shock" if b > .5 and t < REST + .6 else "", .85, brake=b * (t < REST + .6), ph=1)
        w = 1.0 - .36 * q; u = back(t, TIP, .25); H5.put((A5 - 1.75, 0, 0), t, "", .85, ph=2); K5.put((A5 - 4.3, 0, 0), t, "", .85, ph=3)
        if t > TIP: G5.put((A5 + .42 - .36 * q, -.2, .05), t, "", .8 * u); G5.o.scale = (.8 * u * w, .8 * u, .8 * u * (1 + .25 * q))
        return [shot(A5, 14.6, 1.95, 3.0, FULL, ("dots", "D3F7E9", "8FE3C4") if t < REST else ("burst", "A5F0E0", "5AD6C0"), g=(A5 + .3, -.8, 2.0))]
    e = ease(t, FREE - .1, .22); u, d = split(e, 940); P6.go((A6 - 1.95, -1.4, 0), t, "shock", k=1.15, rot=.06 * math.sin(t * 30), arm=1)
    for i, q in enumerate(R6): q.rotation_euler = (0, .05 * math.sin(t * 24 + i), 0)
    r = [shot(A6, 14.4, 2.9 - .15 * e, 3.6, u, ("gloom",), h0=(A6 + 1.35, .4, 4.4), **{f"a{i}": (A6 + 1.35, .35, 3.75 - .65 * i) for i in range(6)})]
    if e > .02:
        P7.go((B6 - 1.95, -1.4, .45 + .3 * abs(math.sin(t * 8)) * (t > GO)), t, "laugh" if t > GO else "", k=1.1, arm=1 if t > GO else 0)
        for g, z in zip(G7, (2.48, 1.08)): g.put((B6 + 1.35, .3, z), t, "", .36 * back(t, FREE + .1, .25))
        r.append(shot(B6, 14.4, 2.1, 3.4, d, ("burst",), h1=(B6 + 1.35, .4, 4.4), **{f"b{i}": (B6 + 1.35, .35, 3.6 - 1.4 * i) for i in range(3)}))
    return r
def pop_(t, a): return max(0, back(t, a, .2)) if t > a else 0
run(update)
