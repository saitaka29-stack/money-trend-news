"""笑ったら課金される劇場：笑いをこらえる客 → 舞台 → 座席の画面が見張る → 笑いが止まらない → 80回で上限 → つまらなければ0円 → 満足とコインがいっしょに増える → また冒頭へ"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from comic_fun import *
class Tablet:
    """座席の背にある見張り役の画面。大きな目が1つ"""
    def __init__(s):
        s.o = empty(); box((1.9, .2, 1.5), (0, 0, 0), M("2A2438"), s.o, .12); s.sc = box((1.66, .24, 1.26), (0, 0, 0), M("C9FFF0"), s.o, .08); ball(.46, (0, -.1, .02), M("FFFFFF"), s.o, (1.15, .3, 1), 28)
        s.p = empty((0, -.2, .02), s.o); ball(.24, (0, 0, 0), M("FF3B3B"), s.p, (1, .4, 1), 24); ball(.12, (0, -.07, 0), M("14110F"), s.p, (1, .4, 1), 16); s.br = box((1.0, .1, .12), (0, -.24, .5), M("2A2438"), s.o, .02)
    def put(s, loc, t, k=1, lx=0, lz=0, turn=0, hit=0): s.o.location = loc; s.o.scale = (k * (1 + hit),) * 3; s.o.rotation_euler = (0, 0, turn); s.p.location = (lx + .03 * math.sin(t * 9), -.2, .02 + lz); s.br.rotation_euler = (0, .18, 0)
def comic():
    """舞台のコメディアン：蝶ネクタイとシルクハット"""
    p = Emo(1); [ball(.13, (q * .13, -.45, .98), M("FFD23F"), p.b, (1.2, .5, .9), 14) for q in (-1, 1)]; cyl(.42, .6, (0, .05, 2.2), M("2A2438"), p.b, .04); cyl(.7, .08, (0, .05, 1.92), M("2A2438"), p.b, .02); cyl(.43, .13, (0, .05, 2.0), M("FF3B3B"), p.b, 0); return p
def mic(): e = empty(); cyl(.05, .5, (0, 0, -.2), M("2A2438"), e, 0, v=12); ball(.14, (0, 0, .12), M("8E99AB"), e, seg=16); return e
A = Emo(0); B_ = Emo(0); CM, CM2 = comic(), comic(); TB, TB2 = Tablet(), Tablet(); MC, MC2 = mic(), mic(); CR = [Emo(i) for i in (3, 2, 4, 7, 5)]; NW = [Emo(i) for i in (2, 9, 5)]; OW = Emo(6, "8338EC")
CO = [coin(1.1) for _ in range(14)]; ST = [cyl(.62, .2, HIDE, M("FFD23F" if i % 2 else "FFB400"), None, .04) for i in range(15)]
STOP = Sign("MAX\n80", .95, 3.5, 2.7, "FF3B3B", "FFFFFF", "FFFFFF"); JOY = [ball(.42, HIDE, M("FF9EC0" if i % 2 else "FF6F9F")) for i in range(9)]; [Face(j, 0, -.36, .06, .85).set(1) for j in JOY]
# 会場
floor(0, "6B2740"); [seat(x, .7, k=1.5) for x in (-3.3, 0, 3.3)]
floor(200, "8A5A34"); box((12, .3, 9), (200, 3.2, 4.4), M("5B2A86"), bevel=0); box((11, 5, .9), (200, 1.2, .45), M("C9814A"), bevel=.05)
for q in (-1, 1): [cyl(.42, 9, (200 + q * (3.2 + .62 * i), 1.4 + .15 * i, 5.0), M("E0364F" if i % 2 else "C4243F"), bevel=0) for i in range(5)]
[cyl(.55, .5, (200 - 3.5 + 1.0 * i, .9, 7.6), M("E0364F" if i % 2 else "C4243F"), bevel=0, rot=(math.pi / 2, 0, 0)) for i in range(8)]
HD = [(ball(.62, (200 + x, y, 0), M(HR[i % 6]), None, (1, 1, .95), 24), x, i) for i, (x, y) in enumerate(((-2.4, -3.6), (-.85, -3.9), (.8, -3.6), (2.4, -3.9)))]
[(ball(.8, (0, 0, -.95), M(CL[(i + 2) % 6]), o, (1, .7, .8), 24)) for o, x, i in HD]
floor(400, "4A2A5E"); seat(398.55, .8, k=1.35); sb = empty((401.35, -.3, 0)); box((2.5, .5, 3.3), (0, .25, 1.65), M("D8324A"), sb, .25); box((2.7, .4, .3), (0, .2, .2), M("7A1F33"), sb, .06)
floor(600, "3A2A55"); seat(600, .7, k=1.7)
floor(800, "6B2740"); [seat(800 + x, .8, k=1.2) for x in (-2.25, 0, 2.25)]
floor(1000, "4A4668"); seat(1000, .7, k=1.5); floor(1200, "FFE7C2")
ga = empty((1201.2, 1.2, 0)); box((4.4, .4, 5.2), (0, .3, 2.6), M("E0364F"), ga, .08); box((2.5, .5, 3.7), (0, .22, 1.85), M("2A1838"), ga, .05); box((4.9, .8, .9), (0, 0, 5.1), M("FFD23F"), ga, .1); [ball(.13, (-2.1 + .6 * i, -.45, 5.1), M("FFFFFF"), ga, seg=12) for i in range(8)]
floor(1400, "FFE9B8")

LOL = tm(0, 3.0, 1.5); PAY = tm(0, 3.5, 2.25); LA = tm(2, 1.15, 1.35); YEN = tm(2, 2.05, 1.68); BR = tm(3, 1.0, 1.25); CAPT = tm(4, 1.62, 1.62); FREE = tm(4, 2.0, 2.05); ZERO = tm(5, .42, 1.15); IN = tm(5, 1.0, 2.0); RES = tm(6, 2.0, 1.3); DROP = END - .3
events(lol=LOL, pay=PAY, la=LA, yen=YEN, br=BR, capt=CAPT, free=FREE, zero=ZERO, go=IN, res=RES, drop=DROP)
FREEH = [(-.62, -.3, 1.0), (.62, -.3, 1.0)]; MOUTH = [(-.28, -.62, 1.02), (.28, -.62, 1.02)]; BELLY = [(-.42, -.5, .7), (.42, -.5, .7)]
def coins(t, t0, src, dst, n=6, gap=.09, up=1.6, d=.55):
    for i in range(n):
        u = (t - t0 - i * gap) / d
        if 0 < u < 1: p = mix(src, dst, u); CO[i].location = (p[0] + .25 * math.sin(i * 2.4), p[1], p[2] + up * math.sin(math.pi * u)); CO[i].rotation_euler = (0, 0, t * 14 + i)
def hook(t):
    j = .035 * math.sin(t * 62); k = 2.35; q = t - LOL; on = LOL <= t < CUT[1]
    if on:
        A.go((0, -.2, .25 * abs(math.sin(q * 13))), t, "laugh", k=k, rot=.09 * math.sin(q * 13), hands=BELLY, sq=bounce(t, LOL, .16)); coins(t, PAY, (.6, -2.2, 2.0), (1.9, -2.6, 5.6), 7, .07)
    else: A.go((j, -.2, .1), t, "hold", k=k, rot=j * .8, hands=MOUTH if (t % 1.5) > .75 else BELLY, sq=.03 * math.sin(t * 31))
    TB.put((1.55, -2.7, 1.0 + .04 * math.sin(t * 5)), t, .8, -.2, .12, .1, .12 * math.exp(-max(0, t - PAY) * 6) if t > PAY and on else 0)
    return [shot(0, 13.0 - 1.0 * (ease(t, 0, LOL) if t < DROP else 0) - (.4 * ease(t, LOL, .15) if on else 0), 2.75 + (shake(t, LOL, .12) if on else 0), 3.3, bg=("burst", "FF7A8A", "E8485E") if on else ("burst",), tb=(1.55, -2.8, 1.75), hd=(0, -1.4, 5.0))]
def update(t):
    hideall(A, B_, CM, CM2, TB, TB2, MC, MC2, OW, STOP, *CR, *NW, *CO, *ST, *JOY)
    if t < CUT[1] or t >= DROP: return hook(t)
    if t < CUT[2]:
        q = t - CUT[1]; CM.go((200 + .5 * math.sin(t * 3), .1, .92), t, "laugh" if (t * 1.6) % 1 > .55 else "", k=1.45, hands=[(-.85, -.2, 1.25 + .5 * abs(math.sin(t * 6))), (.42, -.72, 1.02)]); MC.location = (200 + .5 * math.sin(t * 3) + .5, -1.1, 2.55); MC.scale = (1.5,) * 3; MC.rotation_euler = (.2, -.5, 0)
        for o, x, i in HD: o.location.z = 1.0 + .16 * abs(math.sin(t * 7 + i * 1.3))
        return [shot(200, 14.4 - 1.0 * ease(t, CUT[1], 2), 2.9, 3.6, bg=("dots", "FFD36B", "FFB02E"), cm=(200, -.2, 4.6))]
    if t < CUT[3]:
        g = t > LA; m = "laugh" if g else "hold"; j = .03 * math.sin(t * 60); A.go((398.6 + (0 if g else j), -.35, .3 + (.16 * abs(math.sin((t - LA) * 12)) if g else 0)), t, m if t > CUT[2] + .7 else "", k=1.55, turn=.35, rot=.08 * math.sin(t * 13) if g else 0, hands=BELLY if g else FREEH)
        TB.put((401.3, -.5, 2.3), t, 1.28, -.22, .06, -.12, .14 * math.exp(-(t - YEN) * 6) if t > YEN else 0)
        if g: coins(t, YEN - .15, (399.0, -1.4, 2.2), (401.3, -1.0, 2.4), 6, .1, 1.9)
        return [shot(400, 12.9 - .5 * ease(t, LA, .2), 1.7, 3.2, bg=("speed", "FFD36B", "FFFFFF", "FFB02E") if g else ("dots", "D6C2FF", "A98BEA"), tb=(401.3, -.6, 3.4), me=(398.55, -.6, 3.8))]
    if t < CUT[4]:
        g = t > BR; A.go((600, -.3, .3 + .2 * abs(math.sin(t * 14))), t, "laugh" if not g else "hold", k=1.95, rot=.13 * math.sin(t * 14) if not g else .02 * math.sin(t * 60), hands=BELLY if not g else [(-.52, -.35, 1.7), (.52, -.35, 1.7)], sad=g)
        for i in range(14): u = (t * 1.5 + i / 14) % 1; a = i * 2.4; CO[i].location = (600 + (1 if math.sin(a) > 0 else -1) * (1.3 + 1.7 * u + .5 * abs(math.sin(a))), .2, 2.2 + 4.2 * u); CO[i].rotation_euler = (0, 0, t * 12 + i)
        return [shot(600, 13.0 - .9 * ease(t, BR, .2), 2.6, 3.3, bg=("burst", "FF9B8A", "FF6B5E") if not g else ("gloom",), me=(600, -.6, 4.6))]
    if t < CUT[5]:
        g = t > CAPT; f = t > FREE; m = "laugh" if f else ("" if t < CAPT + 9 else "laugh")
        A.go((800, -.4, .3 + (.3 * abs(math.sin(t * 11)) if f else 0)), t, m, k=1.4, rot=.12 * math.sin(t * 12) if f else 0, hands=BELLY if f else FREEH, arm=0)
        for i, (p, x) in enumerate(zip(CR[:2], (-2.25, 2.25))): p.go((800 + x, -.3, .3 + (.3 * abs(math.sin(t * 11 + i + 1)) if f else 0)), t, "laugh" if f else "", ph=i, k=1.2, rot=.12 * math.sin(t * 12 + i * 2) if f else 0, hands=BELLY if f else None)
        if t > CAPT - .22: e = ease(t, CAPT - .22, .22); STOP.put((800, -.2, 5.35 + 6 * (1 - e)), 1.0, .05 * math.sin(t * 9) * math.exp(-max(0, t - CAPT) * 3))
        return [shot(800, 13.6 - .6 * ease(t, CAPT, .2), 2.75 + shake(t, CAPT, .16), 3.5, bg=("burst", "9BF0C8", "52D9A0") if f else ("dots", "BFE9FF", "6CC3F5") if not g else ("burst",), me=(800, -.5, 3.4), st=(800, -.3, 5.3))]
    if t < CUT[6]:
        e = ease(t, IN - .08, .22); u, d = split(e, 940); B_.go((1000, -.3, .3), t, "flat", k=1.75, hands=[(-.25, -.62, .72), (.25, -.62, .66)])
        r = [shot(1000, 12.4, 2.0 + .75 * e, 3.2, u, ("gloom", "C3CBE3", "8D99C4"), me=(1000, -.5, 4.2))]
        if e > .02:
            for i, p in enumerate(NW): v = ease(t, IN + .02 + i * .1, .6); p.go((1198.1 + 1.45 * i - 3.2 * (1 - v), -1.4 + .1 * i, .3 * abs(math.sin(t * 9 + i))), t, "", k=.98, arm=1 if v > .9 else 0)
            r.append(shot(1200, 12.0, .55, 3.0, d, ("burst", "FFE98A", "FFD23F"), nw=(1199, -1, 2.6)))
        return r
    # 満足（笑顔の玉）とコインがいっしょに積み上がる
    g = cl((t - CUT[6]) / max(.2, RES - CUT[6])); n = 1 + int(7.99 * g)
    for i in range(n): JOY[i].location = (1400 - 1.75, .3, .42 + .56 * i)
    for i in range(min(15, n * 2 - 1)): ST[i].location = (1400 + 1.75 + .05 * math.sin(i * 2), .3, .12 + .28 * i)
    up = t > RES; A.go((1400 - .72 * 0 + 0, -2.0, .4 * abs(math.sin((t - RES) * 9)) if up else 0), t, "laugh", k=1.15, arm=1 if up else 0, hands=None if up else BELLY)
    return [shot(1400, 12.4 - .6 * ease(t, RES, .25), 2.45 + shake(t, RES, .12), 3.5, bg=("burst",) if up else ("dots", "FFE3A6", "FFC861"), a=(1400 - 1.75, 0, .42 + .56 * n), b=(1400 + 1.75, 0, .42 + .56 * n))]
run(update)
