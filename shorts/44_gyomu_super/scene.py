"""業務スーパー：巨大な牛乳パック → 中から水ようかん → 牛乳の工場 → 新しい機械はいらない → 日持ち → 見た目のわけ → 同じ機械から次々"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from comic_shop import *
def pudding(): return Jelly("FFD66B", "FFE9A8", "9A4A1C")
def annin(): return Jelly("FFFDF4", "FFFFFF", None)
class Cow(Thing):
    def __init__(s):
        w, k = M("FFFFFF"), M("2A2438"); s.base(.85, w, hz=.75, r=.17, fx=.38); b = s.b; ball(.9, (0, 0, .95), w, b, (1, .8, 1.05), 32); ball(.3, (.5, -.5, 1.35), k, b, (1, .5, 1.1), 20); ball(.24, (-.6, -.42, .7), k, b, (.8, .5, 1), 20); ball(.42, (0, -.62, .72), M("FFB3C1"), b, (1.2, .5, .75), 24)
        for q in (-1, 1): ball(.2, (q * .85, 0, 1.7), k, b, (1.4, .5, .8), 16); cone(.12, .02, .4, (q * .42, 0, 2.0), M("F2C26B"), b, 14, 0)
        s.f = SFace(b, 0, -.75, 1.25, 1.3)

# ---------- 0 巨大パック ----------
floor(0, "E3F6E8")
for z in (1.7, 3.5, 5.3): box((9.5, 1.2, .16), (0, 2.6, z), M("FFFFFF"), bevel=.02)
box((9.5, .2, 7), (0, 3.3, 3.5), M("9FD9B5"), bevel=0)
for i in range(24): c = ("FF7A59", "FFD23F", "3A86FF", "2EC4B6", "FF7BAC")[i * 7 % 5]; box((.75, .8, (.9, 1.15, .75)[i % 3]), (-3.7 + 1.05 * (i % 8), 2.4, (1.78, 3.58, 0)[i // 8] + (.9, 1.15, .75)[i % 3] / 2), M(c), bevel=.05)
P0 = Pack(label="牛乳?")
# ---------- 1 水ようかん登場 ----------
A1 = 200; floor(A1, "FFF3DC"); P1 = Pack(label="牛乳?"); Y1 = Jelly(); B1 = Shock(0)
# ---------- 2 牛乳の工場 ----------
A2 = 400; floor(A2, "DCEBF5"); F2 = Filler(); belt(A2); PK = [Pack() for _ in range(4)]; COW = Cow()
C2 = 460; floor(C2, "FFE9C7"); F2b = Filler(); belt(C2); PK2 = [Pack("C2413B") for _ in range(4)]; YK2 = [Jelly() for _ in range(4)]
# ---------- 3 新しい機械はいらない ----------
A3 = 600; floor(A3, "FFF0C9"); F3 = Filler("FF8A3D", True); F4 = Filler()
# ---------- 4 日持ち ----------
A4 = 800; floor(A4, "E3F0FF"); M4 = Pack("3A86FF", "牛乳"); Y4 = Jelly(); CLK = empty(); cyl(1.05, .3, (0, 0, 0), M("2A2438"), CLK, .05, (math.pi / 2, 0, 0)); cyl(.92, .36, (0, 0, 0), M("FFFFFF"), CLK, .03, (math.pi / 2, 0, 0)); HA = empty((0, -.22, 0), CLK); box((.09, .06, .8), (0, 0, .36), M("FF3B3B"), HA, .02); HB = empty((0, -.22, 0), CLK); box((.12, .06, .5), (0, 0, .22), M("2A2438"), HB, .02)
BIN = empty(); cone(.62, .8, 1.3, (0, 0, .7), M("7C879B"), BIN, 32, .04); BL_ = cyl(.86, .14, (0, 0, 1.42), M("5B6780"), BIN, .03); BF = SFace(BIN, 0, -.74, .8, 1.2)
# ---------- 5 見た目のわけ ----------
A5 = 1000; floor(A5, "D9F5EC"); P5 = Pack(label="ようかん"); Y5 = Jelly(); B5 = Shock(3); BULB = empty(); ball(.5, (0, 0, .3), M("FFE03A"), BULB, seg=28); cyl(.24, .35, (0, 0, -.28), M("8E99AB"), BULB, .04)
# ---------- 6 同じ機械から次々 ----------
A6 = 1200; floor(A6, "E3F6E8"); F6 = Filler(); belt(A6); ZO = [Pack("3A86FF"), Jelly(), annin(), pudding(), Pack("3A86FF"), Jelly(), annin(), pudding()]; RA = Rain(12)
gone(P0, P1, Y1, B1, F2, PK, COW, F2b, PK2, YK2, F3, F4, M4, Y4, CLK, BIN, P5, Y5, B5, BULB, F6, ZO)

DROP = .3; Q0 = tm(0, 1); H0 = tm(0, 2); OP = tm(1, 1.75); YO = tm(1, 3.0); SAME = tm(2, 1.0); OUT = tm(3, .5); LONG = tm(4, .55); BINT = tm(4, 1.0); IDEA = tm(5, 1.0); USE = tm(6, 1.0); LAST = tm(6, 2.0); LOOP = END - .3
events(drop=DROP, q0=Q0, h0=H0, op=OP, yo=YO, same=SAME, out=OUT, long=LONG, bint=BINT, idea=IDEA, use=USE, last=LAST, loop=LOOP)
def hook(t):
    h = 2.6 * (1 - cl(t / DROP) ** 2); z = ease(t, H0, .35); g = z * .05 * math.sin(t * 30)
    P0.put((0, -1.6, h), t, "" if t < Q0 else "grin" if t > H0 else "", 1.42, arm=.2 + .8 * z, sq=bounce(t, DROP, .28), rot=g)
    return [shot(0, 14.4 - 2.0 * z, 2.2 + shake(t, DROP, .18), 3.6, FULL, ("dots",), p=(0, -2.8, 2.0))]
def line_(t, x0, packs, t0, sp=2.5, tops=None, y=-.1):
    """ベルトの上を右へ流れ、ノズルの下で一瞬止まる。返り値=ノズルの下がり具合"""
    u = max(0, t - t0) * 1.55; n = int(u); f = u - n; mv = (n + ease(f, .4, .6)) * sp; dip = math.sin(math.pi * cl(f / .4))
    for i, p in enumerate(packs):
        x = (i * sp + mv + 5) % (len(packs) * sp) - 5; x += 0; p.put((x0 + x, y - .25, .86), t, "", .62, ph=i, bob=0)
        if tops: tops[i].put((x0 + x, y - .25, .86 + (.85 if x > .2 else -9)), t, "", .62, ph=i, arm=1); p.lid(0); p.r.location.z = 2.22 if x <= .2 else -60
    return dip
def update(t):
    if t < CUT[1] or t >= LOOP: return hook(t if t < CUT[1] else DROP * .97 * (1 - (END - t) / .3))
    if t < CUT[2]:
        op = cl((t - OP) / .5); yo = back(t, YO, .4) if t > YO else 0; hz = 2.4 * yo; P1.lid(op); sq = .1 * abs(math.sin(t * 13)) * (t < OP) + bounce(t, OP, .2)
        P1.put((A1 - .5, -.6, 0), t, "" if t < OP else "shock" if t < YO + .6 else "", 1.35, arm=.3, sq=sq); Y1.put((A1 - .5, -.6, .35 + hz), t, "shock" if t < YO else "", 1.12, arm=1 if t > YO else 0, sq=bounce(t, YO + .3, .15)) if t > OP else gone(Y1)
        B1.go((A1 + 2.05, -1.6, 0), t, "shock" if t > OP else "", arm=.9 if t > YO else 0, k=1.0)
        return [shot(A1, 13.6, 2.5 + shake(t, YO, .15), 3.7, FULL, ("dots", "FFE3A6", "FFC861") if t < YO else ("burst",), y=(A1 - .5, -1.2, 3.9), b=(A1 + 2.05, -1.8, 2.6))]
    if t < CUT[3]:
        e = ease(t, SAME - .05, .22); u, d = split(e, 880); dip = line_(t, A2, PK, CUT[2] - 1); F2.put((A2, 0, 0), t, "", 1, dip, .05 * dip); COW.put((A2 - 1.95, -2.3, 0), t, "", .95, arm=.5 + .5 * math.sin(t * 5))
        r = [shot(A2, 14.4 - .7 * ease(t, CUT[2], 1.5) * (1 - e) + .9 * e, 2.7 + 1.1 * e, 3.8 + .4 * e, u, ("dots",), m=(A2, -.5, 5.6), c=(A2 - 1.95, -2.3, 2.3))]
        if e > .02: dip = line_(t, C2, PK2, CUT[2] - 1, tops=YK2); F2b.put((C2, 0, 0), t, "grin", 1, dip, .06 * dip); r.append(shot(C2, 16.2, 1.75, 3.6, d, ("burst",), m=(C2, -.5, 5.6)))
        return r
    if t < CUT[4]:
        p, a = fly(t, OUT, (A3 + .0, .6, 0), (7.5, 2, 9), 14, 4); g = back(t, OUT + .1, .35) if t > OUT + .1 else 0; F3.put(p if t >= OUT else (A3, .6, 5 * (1 - cl((t - CUT[3]) / .22) ** 2)), t, "grin" if t < OUT else "shock", .92, sq=bounce(t, CUT[3] + .22, .14), rot=a)
        F4.put((A3 - 7 + 7 * g, 0, .3 * abs(math.sin(t * 7)) * g), t, "", .95, dip=abs(math.sin(t * 7))) if g else gone(F4)
        return [shot(A3, 13.9, 2.7 + shake(t, CUT[3] + .22, .14), 3.8, FULL, ("dots", "FFE3A6", "FFC861") if t < OUT else ("burst",), n=(A3, -.5, 5.7))]
    if t < CUT[5]:
        l = ease(t, LONG, .3); b = back(t, BINT, .35) if t > BINT else 0; M4.put((A4 - 1.65, -.8, 0), t, "sad" if l > .3 else "", 1.12, sq=.14 * l, rot=-.05 * l); Y4.put((A4 + 1.6, -.8, .4 * abs(math.sin(t * 6)) * l), t, "", 1.25, arm=l)
        CLK.location = (A4, .8, 5.0); CLK.scale = (1.15,) * 3; HA.rotation_euler = (0, t * 9, 0); HB.rotation_euler = (0, t * 1.4, 0)
        if b: BIN.location = (A4 - .05, -2.9, -3 + 3 * b); BF.set(t, "sad"); BL_.location.z = 1.42 + .2 * abs(math.sin(t * 6))
        else: gone(BIN)
        return [shot(A4, 14.4, 2.45, 3.8, FULL, ("dots", "BFE0FF", "7FBCF5"), m=(A4 - 1.65, -1, 3.4), y=(A4 + 1.6, -1, 2.9), c=(A4, .5, 6.3), b=(A4, -3, 2.0))]
    if t < CUT[6]:
        g = back(t, IDEA, .35) if t > IDEA else 0; P5.put((A5 + .95, -.5, 0), t, "", 1.4, rot=.05 * math.sin(t * 6), arm=.3 + .7 * min(1, g)); P5.lid(0); B5.go((A5 - 1.75, -1.6, .35 * abs(math.sin(t * 7)) * min(1, g)), t, "" if g else "flat", arm=1 if g else 0, k=1.15)
        BULB.location = (A5 - 1.75, -1.4, 3.6 + .08 * math.sin(t * 9)) if g else HIDE; BULB.scale = (max(.001, g),) * 3
        return [shot(A5, 13.4, 2.3, 3.6, FULL, ("dots", "BFEFE2", "7FDCC6") if not g else ("burst", "A5F0E0", "5AD6C0"), p=(A5 + .95, -1, 4.4), b=(A5 - 1.75, -1.6, 4.5))]
    # 1つの機械から次々に出てくる
    dip = line_(t, A6, ZO, CUT[6] - 2, 1.9); F6.put((A6, 0, .25 * abs(math.sin((t - LAST) * 7)) if t > LAST else 0), t, "", 1, dip, .06 * dip); RA.fall(A6, t, LAST, 9) if t > LAST else RA.off()
    return [shot(A6, 14.4 - .8 * ease(t, CUT[6], 2), 2.65, 3.8, FULL, ("dots",) if t < USE else ("burst",), m=(A6, -.5, 5.7))]
run(update)
