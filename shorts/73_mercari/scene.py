"""メルカリ：お金が空中で止まる → にらみ合い → 金庫が割って入る → 荷物と評価でお金が届く → 10%の手数料 → 売り物は安心 → 不安が消える → 冒頭へ"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from comic import *
from comic_cast import *
P = json.load(open(f"{W}/phrases.json"))
at = lambda i, j, k=0: S[i] + P[i][j][0] + k
GO, GO2, CB, CB2 = M("FFD23F"), M("F0A500"), M("D9A066"), M("F4E1B8")

def floor(x, c): box((18, 13, .3), (x, -2.5, -.15), M(c), bevel=0)
class Coin:
    def __init__(s, r=.72, face=True):
        s.o = empty(); R_ = (math.pi / 2, 0, 0); cyl(r, .26, (0, 0, 0), GO2, s.o, .05, R_); cyl(r * .84, .3, (0, 0, 0), GO, s.o, .03, R_); s.f = None
        if face: s.f = Face(s.o, 0, -.17, .05, r * 1.35)
        else: text("円", r * 1.15, (0, -.17, 0), M("B36B00"), s.o)
    def put(s, loc, t, k=1, rot=0, sad=False, sq=0):
        s.o.location = loc; s.o.rotation_euler = (0, rot, 0); s.o.scale = (k * (1 + sq), k, k * (1 - sq))
        if s.f: s.f.set(t, sad)
class Parcel:
    def __init__(s):
        s.o = empty(); box((1.35, 1.1, 1.05), (0, 0, .53), CB, s.o, .05); box((.3, 1.14, 1.09), (0, 0, .53), CB2, s.o, .03); s.f = Face(s.o, 0, -.6, .55, 1.0)
    def put(s, loc, t, k=1, rot=0, sad=False): s.o.location = loc; s.o.scale = (k,) * 3; s.o.rotation_euler = (0, rot, 0); s.f.set(t, sad)
class Safe:
    """金庫のキャラ。上のふたが開いてお金が入る"""
    def __init__(s):
        s.o = empty(); b, d, l = M("5B6CFF"), M("3543B8"), M("C9D3FF")
        box((2.1, 1.5, 1.9), (0, 0, 1.2), b, s.o, .16); box((1.72, .14, 1.5), (0, -.74, 1.2), l, s.o, .1); box((1.6, 1.0, .06), (0, 0, 2.15), M("1A1F4D"), s.o, 0)
        for q in (-1, 1): cyl(.2, .34, (q * .7, -.2, .17), d, s.o, .05); box((.12, .2, .34), (q * .93, -.78, 1.65), d, s.o, .03); box((.12, .2, .34), (q * .93, -.78, .75), d, s.o, .03)
        s.f = Face(s.o, 0, -.84, 1.5, 1.35); s.d = empty((0, -.86, .84), s.o); cyl(.27, .14, (0, 0, 0), M("FFD23F"), s.d, .03, (math.pi / 2, 0, 0))
        for i in range(3): box((.62, .1, .1), (0, -.06, 0), M("F0A500"), s.d, .03).rotation_euler = (0, i * math.pi / 3, 0)
        s.l = empty((0, .7, 2.17), s.o); box((2.2, 1.6, .26), (0, -.7, .1), d, s.l, .1); s.h = [ball(.2, (q * 1.25, -.25, 1.1), b, s.o) for q in (-1, 1)]
    def put(s, loc, t, k=1, op=0, sq=0, arm=0, dial=0, rot=0, sad=False):
        s.o.location = loc; s.o.scale = (k * (1 + sq * .6), k, k * (1 - sq)); s.o.rotation_euler = (0, rot, 0); s.l.rotation_euler = (-1.75 * op, 0, 0); s.d.rotation_euler = (0, dial, 0); s.f.set(t, sad)
        for q, h in zip((-1, 1), s.h): h.location = (q * (1.25 + .1 * arm), -.25, 1.1 + 1.15 * arm + .08 * math.sin(t * 9 + q))
def star(r, loc, m, parent=None): return prism([((r if i % 2 == 0 else r * .5) * math.sin(math.pi * i / 5), (r if i % 2 == 0 else r * .5) * math.cos(math.pi * i / 5)) for i in range(10)][::-1], .22, loc, m, parent, .04)
class Gloom:
    """不安のおばけ"""
    def __init__(s): s.o = empty(); m = M("5A4B8C"); ball(.6, (0, 0, .7), m, s.o, (1, .8, 1.05)); [ball(.24, (q * .36, 0, .2), m, s.o) for q in (-1, 0, 1)]; s.f = Face(s.o, 0, -.5, .75, 1.2, WHITE, False)
    def put(s, loc, t, k=1): s.o.location = loc; s.o.scale = (k,) * 3; s.o.rotation_euler = (0, .12 * math.sin(t * 9), 0); s.f.set(t, True)

BUY, SEL, CN, PC, SF = Person(2), Person(0), Coin(), Parcel(), Safe()
BUY2, SEL2 = Person(2), Person(0)
C10 = [Coin(.52, False) for _ in range(10)]; RAIN = [Coin(.34, False) for _ in range(12)]; ST = [star(.42, HIDE, GO) for _ in range(5)]; GL = [Gloom() for _ in range(3)]
floor(0, "FFF3DC"); A1 = 200; floor(A1, "FFE3DE"); A2 = 400; floor(A2, "DCEBFF"); A4 = 800; floor(A4, "E3E6FF"); A5 = 1000; floor(A5, "D9F5EC")
PD1 = box((2.1, 1.7, .9), (A5 - 1.45, 0, .45), M("AEB9CC"), bevel=.08); PD2 = box((2.1, 1.7, .9), (A5 + 1.45, 0, .45), M("FF5A5F"), bevel=.08)
SHD = empty(); SHP = [(-.85, .75), (0, 1.05), (.85, .75), (.8, -.1), (.5, -.75), (0, -1.15), (-.5, -.75), (-.8, -.1)]
prism(SHP[::-1], .3, (0, 0, 0), M("FFFFFF"), SHD, .06); prism([(x * .84, z * .84) for x, z in SHP][::-1], .36, (0, 0, 0), M("22B573"), SHD, .05); SHF = Face(SHD, 0, -.22, .12, 1.25)
TR = box((6.4, 2.0, 1.5), (A4, .5, .75), M("8C96F5"), bevel=.08)

# ---------- 時間割 ----------
CUT = [s - .12 for s in S]; STOP = .55; HEY = at(0, 1, .05); SCA = at(1, 1, -.05)
LAND = at(2, 1, .05); DEP = at(2, 2); OKT = at(3, 1, .05); PAY = at(3, 2, .05)
TEN = at(4, 1); TAKE = at(4, 2, -.05); ANS = at(5, 2, -.02); NOT = at(5, 1, .75); CLR = at(6, 0, .45); WRK = at(6, 1, .02); BREAK = END - .36
json.dump(dict(cut=CUT, stop=STOP, hey=HEY, sca=SCA, land=LAND, dep=DEP, ok=OKT, pay=PAY, ten=TEN, take=TAKE, ans=ANS, no=NOT, clr=CLR, wrk=WRK, brk=BREAK), open(f"{W}/events.json", "w"))
wob = lambda t, a, k=6: math.exp(-(t - a) * k) * abs(math.cos((t - a) * 16)) if t > a else 0
def arc(a, b, e, h): p = mix(a, b, e); return (p[0], p[1], p[2] + h * math.sin(math.pi * e))
HC = ((0, 0, 2.15), (0, -13.4, 3.7))                                # 冒頭と最後のカメラ
C0, C1 = (-1.0, -1.25, 2.0), (.12, -1.25, 3.05)
def update(t):
    for p in (BUY, SEL, BUY2, SEL2): p.off()
    for o in [CN.o, PC.o, SF.o, SHD] + [c.o for c in C10 + RAIN] + ST + [g.o for g in GL]: o.location = HIDE
    if t < CUT[1]:
        e = cl(t / STOP) ** 1.6; q = t - STOP; sh = .09 * math.exp(-q * 6) * math.sin(q * 60) if q > 0 else 0
        BUY.put((-1.95, 0, 0), t, 2, hands=[(-.6, -.2, .8), (.72, -.4, 1.1 + .25 * e)], k=1.35)
        SEL.put((1.95, 0, 0), t, 0, hands=[(-.68, -.5, 1.05), (.5, -.55, 1.05)], k=1.35, sad=t > HEY)
        x = mix(C0, C1, e); CN.put((x[0] + sh, x[1], x[2] + (.1 * math.sin(q * 5) if q > 0 else 0)), t, 1 + .28 * e, (1 - e) * -6.28 + sh * 2, sad=q > 0, sq=-.22 * math.exp(-q * 7) * math.cos(q * 20) if q > 0 else 0)
        z = .9 * ease(t, STOP, CUT[1] - STOP); return [dict(cam=(HC[0], mix(HC[1], (0, -12.4, 3.6), ease(t, STOP, 1.8))), poly=FULL, bg=("burst",), anc=dict(cn=C1, sel=(1.95, -.6, 2.9), buy=(-1.95, -.6, 2.9)))]
    if t < CUT[2]:
        u, d = split(1, 950, 90); c = t > SCA; j = .05 * math.sin(t * 46) if c else 0; z = .7 * ease(t, CUT[1], .5)
        SEL.put((A1 - 1.15 + j, 0, 0), t, 0, hands=[(.5, -.75, .75), (.9, -.6, .75)], k=1.5, sad=c); PC.put((A1 + .55 + j, -1.1, .55), t, 1.2, .05 * math.sin(t * 8), c)
        a = HC; r = [dict(cam=((A1 - .1, 0, 1.75), (A1 - .1, -11.2 + z, 2.7)), poly=u, bg=("gloom",) if c else ("burst", "FFC7A8", "FF9F7A"), anc=dict(sel=(A1 - 1.1, -.6, 3.0)))]
        # 下のコマは別の場所に同じ部品を置く
        x0 = A1 + 100; BUY.put((x0 + 1.15 - j, 0, 0), t, 2, hands=[(-.9, -.6, .95), (-.5, -.75, .95)], k=1.5, sad=c); CN.put((x0 - .5 - j, -1.1, 1.42 + .05 * math.sin(t * 7)), t, 1.05, .08 * math.sin(t * 8), c)
        r.append(dict(cam=((x0 + .1, 0, 1.62), (x0 + .1, -11.2 + z, 2.4)), poly=d, bg=("gloom", "A79BD6", "5A4B8C") if c else ("burst", "A5DCFF", "7CC6F7"), anc=dict(buy=(x0 + 1.1, -.6, 3.0)))); return r
    if t < CUT[3]:
        q = t - LAND; z = 9 * (1 - cl((t - LAND + .3) / .3) ** 2); w = wob(t, LAND); sh = .14 * math.exp(-q * 6) * math.sin(q * 60) if q > 0 else 0; jp = .7 * abs(math.sin(q * 9)) * math.exp(-q * 5) if q > 0 else 0
        op = ease(t, DEP - .3, .25) * (1 - ease(t, DEP + .62, .18)); e = ease(t, DEP, .55); th = wob(t, DEP + .8)
        BUY.put((A2 - 2.2, .2, jp), t, 2, k=1.2, hands=[(-.6, -.2, .8), (.7, -.4, 1.1)], sad=t < LAND); SEL.put((A2 + 2.2, .2, jp), t, 0, k=1.2, sad=t < LAND)
        SF.put((A2, -.4, z), t, 1.15, op, .22 * w + .12 * th, arm=ease(t, LAND + .2, .25) * (1 - ease(t, DEP + .5, .3)), dial=t * 2 if t < DEP + .8 else (t - DEP) * 9)
        k = .95 * (1 - .35 * ease(t, DEP + .35, .2)); CN.put(HIDE if t > DEP + .66 else arc((A2 - 1.35, -1.15, 1.75), (A2, -.5, 2.5), e, 2.1), t, k, e * 6.28)
        return [dict(cam=((A2, 0, 2.3 + sh), (A2, -13.6 + .9 * ease(t, LAND + .3, 1.2), 3.9)), poly=FULL, bg=("gloom",) if t < LAND - .1 else ("burst",), anc=dict(top=(A2, -.5, 4.2), sf=(A2, -1.2, .2), buy=(A2 - 2.2, 0, 2.9), sel=(A2 + 2.2, 0, 2.9)))]
    if t < CUT[4]:
        e = ease(t, CUT[3] + .12, .85); g = t > OKT; op = ease(t, PAY - .12, .2) * (1 - ease(t, PAY + .75, .2)); p = ease(t, PAY + .08, .6); hp = t > PAY + .62
        BUY.put((A2 - 2.2, .2, .35 * abs(math.sin((t - OKT) * 8)) if g and t < PAY else 0), t, 2, arm=1 if g else None, k=1.2, hands=None if g else [(-.5, -.5, .9), (.6, -.5, .9)])
        SEL.put((A2 + 2.2, .2, .45 * abs(math.sin((t - PAY) * 8)) if hp else 0), t, 0, arm=1 if hp else None, k=1.2); SF.put((A2, -.4, 0), t, 1.15, op, .1 * wob(t, PAY - .1), arm=.9 * op, dial=ease(t, PAY - .5, .4) * 6)
        b = arc((A2 + 2.0, -2.3, 0), (A2 - 1.5, -2.1, 0), e, .0); PC.put((b[0], b[1], .25 * abs(math.sin(e * 15)) * (1 - e)), t, .85, -.12 * math.sin(e * math.pi))
        if p > 0: c = arc((A2, -.5, 2.5), (A2 + 1.75, -1.5, .95), p, 2.6); CN.put((c[0], c[1], c[2] + (.45 * abs(math.sin((t - PAY) * 8)) if hp else 0)), t, .65 + .1 * p, p * 6.28)
        if g:
            for i, s_ in enumerate(ST): v = back(t, OKT + i * .07, .25); s_.location = (A2 + (i - 2) * 1.02, -.6, 4.95 + .1 * math.sin(t * 6 + i)) if t > OKT + i * .07 else HIDE; s_.scale = (max(.01, v),) * 3
        return [dict(cam=((A2, 0, 2.3), (A2, -13.0, 3.9)), poly=FULL, bg=("dots", "BFE9FF", "8ACFF7") if t < OKT else ("burst", "BDF3D4", "84E3AF") if t < PAY else ("burst",), anc=dict(buy=(A2 - 2.2, 0, 2.9), sel=(A2 + 2.2, 0, 3.1), pc=(A2, -2, 1.3), top=(A2, -.5, 4.9)))]
    if t < CUT[5]:
        e = ease(t, TAKE, .5); hp = t > TAKE + .5; SF.put((A4 + 1.45, .3, 1.5), t, 1.15, ease(t, TAKE - .15, .2) * (1 - ease(t, TAKE + .55, .2)), .16 * wob(t, TAKE + .55), arm=1 if hp else 0, dial=t * 3)
        SEL.put((A4 - 1.6, .2, 1.5), t, 0, k=1.35, arm=0)
        for i, c in enumerate(C10):
            v = back(t, CUT[4] + .1 + i * .06, .25); b = (A4 - 2.0 + (i % 5) * 1.0, -1.6, .5 + .98 * (i // 5)); g = i == 9
            if t < CUT[4] + .1 + i * .06: continue
            if g: b = arc(b, (A4 + 1.45, .1, 4.0), e, 1.3); hl = 1 + .25 * abs(math.sin((t - TEN) * 9)) if TEN < t < TAKE else 1; c.put(HIDE if t > TAKE + .48 else b, t, .94 * max(.01, v) * hl * (1 - .2 * e), e * 6.28)
            else: c.put(b, t, .94 * max(.01, v))
        return [dict(cam=((A4, 0, 2.5), (A4, -13.4 + .7 * ease(t, CUT[4], 1.5), 3.7)), poly=FULL, bg=("burst", "C9CEFF", "A3ABFF") if t < TAKE + .5 else ("burst",), anc=dict(sf=(A4 + 1.45, 0, 4.4), sel=(A4 - 1.6, 0, 4.6), c10=(A4 + 2.0, -1.9, 2.0), row=(A4 + .1, -1.9, .1)))]
    if t < CUT[6]:
        n = ease(t, NOT, .3); r_ = back(t, ANS - .1, .35) if t > ANS - .1 else 0; PC.put((A5 - 1.45 - .2 * n, -.1, .9 - 1.0 * n + .7 * math.sin(math.pi * n)), t, 1.3, -.35 * n, t > NOT)
        y = A5 + 1.45 - 1.45 * ease(t, ANS, .3); h = 2.35 + .1 * math.sin(t * 6) + .55 * r_; k = .95 + .75 * r_
        SHD.location = (y, -.6 - .8 * r_, h); SHD.scale = (k,) * 3; SHD.rotation_euler = (0, .07 * math.sin(t * 6), 0); SHF.set(t); PD1.location.z = .45 - 2 * n; PD2.location.z = .45 - 2 * ease(t, ANS, .2)
        return [dict(cam=((A5, 0, 2.2), (A5, -12.8, 3.5)), poly=FULL, bg=("dots", "BDEFE3", "7FD9C6") if t < ANS else ("burst",), anc=dict(pc=(A5 - 1.45, -.6, 2.9), sh=(A5 + 1.45, -.6, 3.9), no=(A5 - 1.45, -.9, 1.6)))]
    # 不安のおばけ → 金庫がはじき飛ばす → コインの雨 → 冒頭の並びへ
    b = ease(t, BREAK, .32); q = t - CLR; f = ease(t, CLR, .4); w = t > WRK; jy = .4 * abs(math.sin((t - WRK) * 8)) * (1 - b) if w else 0
    BUY.put((-1.95, 0, jy), t, 2, k=1.35, arm=1 if q > 0 and b < .5 else None, sad=q < 0, hands=None if q > 0 and b < .5 else [(-.6, -.2, .8), (.72, -.4, 1.1)] if b >= .5 else None)
    SEL.put((1.95, 0, jy), t, 0, k=1.35, arm=1 if q > 0 and b < .5 else None, sad=q < 0, hands=[(-.68, -.5, 1.05), (.5, -.55, 1.05)] if b >= .5 else None)
    SF.put((0, -.7, 11 * b ** 2), t, 1.05, 0, .2 * wob(t, CLR) - .15 * b * (1 - b) * 4, arm=1 if q > 0 else 0, dial=t * 3)
    for i, g in enumerate(GL):
        x = (-1.9, 0, 1.9)[i]
        if f < .99: g.put((x * (1 + 2.4 * f), -.9, 3.55 + (i == 1) * .5 + .12 * math.sin(t * 5 + i) + 4.5 * f), t, 1.15 * (1 - .4 * f))
    if w and b < .6:
        for i, c in enumerate(RAIN): v = (t - WRK) * 1.1 - (i * 5 % 12) / 16; c.put((-2.7 + i * .49, 1.2 + .5 * (i % 2), 6.9 - 6.2 * (v % 1)) if v > 0 else HIDE, t, 1, math.sin(t * 7 + i) * .5)
    if b > .5: CN.put(C0, t, ease(t, BREAK + .16, .16))
    return [dict(cam=HC, poly=FULL, bg=("gloom",) if q < 0 else ("burst",), anc=dict(top=(0, -.7, 4.2)))]
if __name__ == "__main__": run(update)
