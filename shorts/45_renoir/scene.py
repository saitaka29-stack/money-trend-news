"""ルノアール：値札が落ちるカップ → カップが開いて部屋が出る → ぎゅうぎゅうとゆったり → お茶 → 帰れの合図？ → 安さの戦いの外 → 看板が裏返る"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../common"))
from comic_shop import *
class Tag_:
    """立体の値札"""
    def __init__(s, txt, c="FF4D4D", size=.85, w=3.0): s.o = empty(); box((w, .3, 1.35), (0, 0, 0), M("FFFFFF"), s.o, .12); box((w - .2, .34, 1.15), (0, 0, 0), M(c), s.o, .1); text(txt, size, (0, -.2, 0), M("FFFFFF"), s.o)
    def put(s, loc, k=1, rot=0): s.o.location = loc; s.o.scale = (max(.001, k),) * 3; s.o.rotation_euler = (0, rot, 0)
def room(x, c="F5E3C3", w="E9CFA0"):
    floor(x, c); box((18, .35, .35), (x, 3.05, .3), M("8A4B2A"), bevel=.02)
def frame_(x, z, c): box((1.5, .15, 1.15), (x, 3.0, z), M("8A4B2A"), bevel=.04); box((1.24, .2, .9), (x, 2.98, z), M(c), bevel=.02)

# ---------- 0 ----------
room(0, "E8C79A", "FFE7C2"); C0 = Cup(); T0 = Tag_("高め!"); 
# ---------- 1 カップが開くと部屋 ----------
A1 = 200; floor(A1, "FFF0C9"); C1 = Cup(); B1 = Shock(0); RM = empty(); [setattr(o, "parent", RM) for o in (sofa(0, 0, w=2.6), lamp(-1.75, .2, .85), table(1.75, -.3, .8, .55))]; RP = Shock(3); LID = empty(); cyl(1.03, .16, (0, 0, 0), M("E0483C"), LID, .04); cyl(.88, .06, (0, 0, .09), M("5A2E1A"), LID, 0)
# ---------- 2 ぎゅうぎゅう／ゆったり ----------
A2 = 400; floor(A2, "C9CEDC"); box((18, .3, 9), (A2, 2.4, 4.2), M("B7C0D8"), bevel=0); SQ = [Shock(i) for i in (0, 1, 2, 3)]; box((6.4, .9, .14), (A2, -1.7, .5), M("8E99AB"), bevel=.03); CC = [Cup(c, r) for c, r in (("FFFFFF", "3A86FF"),) * 4]
C2 = 460; room(C2); sofa(C2 - .9, .9, w=3.6); lamp(C2 + 2.1, 1.4, .95); table(C2 + 1.6, -.9, .9, .75); frame_(C2 - 1.6, 4.4, "7FBCF5"); frame_(C2 + .4, 4.6, "FF9DB5"); CP2 = Cup(); RX2 = Shock(3)
# ---------- 3 お茶 ----------
A3 = 600; room(A3, "E8C79A"); TB3 = empty((A3, -1.2, 0)); cyl(3.0, .25, (0, 0, 1.0), M("B5713A"), TB3, .06); cyl(.35, 1.0, (0, 0, .5), M("6B4226"), TB3); C3 = Cup(drink="FFFFFF"); T3 = Tea(); WT = Shock(1); box((.5, .08, .2), (0, -.44, .98), M("FFFFFF"), WT.b, .05)
# ---------- 4 帰れの合図？ ----------
A4 = 800; floor(A4, "A9B2CF"); G4 = Shock(0); T4 = Tea(); B4 = 860; room(B4); G5 = Shock(0); T5 = Tea(); W5 = Shock(1); sofa(B4 - 1.2, .6, w=2.6); lamp(B4 + 2.6, 1.6, .9)
# ---------- 5 安さの戦い ----------
A5 = 1000; floor(A5, "FFD9C9"); K5 = [Cup("FFFFFF", c) for c in ("3A86FF", "2EC4B6", "FFB400")]; TG = [Tag_("安い!", c, .62, 2.1) for c in ("3A86FF", "2EC4B6", "FF7A00")]; PED = empty((A5, 2.0, 0)); cyl(1.9, 4.3, (0, 0, 2.15), M("F5E3C3"), PED, .1); cyl(2.0, .25, (0, 0, 4.3), M("FFD23F"), PED, .05); SF5 = sofa(A5, 2.3, w=2.5, z=4.4); C5 = Cup()
# ---------- 6 看板が裏返る ----------
A6 = 1200; room(A6); FL = Flip("コーヒー", "くつろぎ", .92, 4.4, 1.5, "FFFFFF", "FFD23F", "5A2E1A", "C2261C"); C6 = Cup(); T6 = Tea(); sofa(A6, 1.5, w=4.4); P6 = [Shock(3), Shock(2)]; HT = []
gone(C0, T0, C1, B1, RM, RP, LID, SQ, CC, CP2, RX2, C3, T3, WT, G4, T4, G5, T5, W5, K5, TG, C5, FL, C6, T6, P6)

DROP = .3; TAGT = .95; Q0 = tm(0, 1); OP = tm(1, .62); BIG = tm(2, .5); TEA = tm(3, 1.05); ASK = CUT[4] + .15; NO = tm(4, 1.0); SLOW = tm(4, 2.0); FAR = tm(5, .75); HOLD = tm(6, .55); FLP = tm(6, 1.0); LOOP = END - .3
events(drop=DROP, tagt=TAGT, q0=Q0, op=OP, big=BIG, tea=TEA, ask=ASK, no=NO, slow=SLOW, far=FAR, hold=HOLD, flp=FLP, loop=LOOP)
def hook(t):
    h = 2.6 * (1 - cl(t / DROP) ** 2); y = 7 * (1 - cl((t - TAGT + .25) / .25) ** 2); z = ease(t, Q0, .35)
    C0.put((0, -1.6, h), t, "" if t < TAGT else "sad" if t < Q0 else "shock", 1.65, arm=.2 if t < Q0 else 1, sq=bounce(t, DROP, .25) + bounce(t, TAGT, .25)); C0.steam(t, t < TAGT)
    T0.put((0, -1.6, 3.95 + y + .12 * math.sin(t * 9) * z), 1.15, .06 * math.sin(t * 5)) if t > TAGT - .25 else gone(T0)
    return [shot(0, 14.4 - 1.0 * z, 2.35 + shake(t, DROP, .14) + shake(t, TAGT, .16), 3.7, FULL, ("burst", "FFD27A", "FFB347"), c=(0, -2.6, 3))]
def update(t):
    if t < CUT[1] or t >= LOOP: return hook(t if t < CUT[1] else DROP * .97 * (1 - (END - t) / .3))
    if t < CUT[2]:
        g = back(t, OP + .1, .4) if t > OP + .1 else 0; o = t > OP; C1.put((A1, -1.2, 0), t, "" if not o else "grin" if g < .5 else "", 1.5, arm=.2 + .8 * o, sq=.08 * abs(math.sin(t * 13)) * (not o) + bounce(t, OP, .2)); C1.steam(t, not o)
        if o: p, a = fly(t, OP, (A1, -1.2, 2.9), (4.5, 1, 9), 14, 5); LID.location = p; LID.rotation_euler = (0, a, 0); LID.scale = (1.5,) * 3
        else: gone(LID)
        if g: RM.location = (A1, -.9, 1.35 + 1.6 * g); RM.scale = (max(.001, .95 * g),) * 3; RP.go((A1 - .1, -1.15, 1.35 + 1.6 * g + .72), t, "", sit=True, arm=1, k=.8)
        else: gone(RM, RP)
        B1.go((A1 - 2.35, -2.3, 0), t, "shock" if o else "", arm=.8 if o else 0, k=.95)
        return [shot(A1, 14.2, 2.75 + shake(t, OP, .14), 3.9, FULL, ("dots", "FFE3A6", "FFC861") if not o else ("burst",), b=(A1 - 2.35, -2.3, 2.4), c=(A1, -2.7, 1))]
    if t < CUT[3]:
        e = ease(t, BIG - .05, .22); u, d = split(e, 880); r = []
        if e < .999 or True:
            for i, p in enumerate(SQ): p.go((A2 + (i - 1.5) * 1.12 + .05 * math.sin(t * 23 + i), -.6, 0), t, "flat" if i % 2 else "hold", ph=i, k=1.05); CC[i].put((A2 + (i - 1.5) * 1.4, -1.8, .55), t, "sad", .36, ph=i); CC[i].steam(t, False)
            r.append(shot(A2, 11.2, 1.7 + .5 * e, 3.0, u, ("gloom",), a=(A2, -.6, 3.2)))
        if e > .02:
            RX2.go((C2 - .9, .1, .72 + .04 * math.sin(t * 3)), t, "", sit=True, arm=1 if t < BIG + 1.1 else .15, k=1.2); CP2.put((C2 + 1.6, -.9, .98), t, "", .62, bob=0); CP2.steam(t); r.append(shot(C2, 14.6, 1.7, 3.3, d, ("dots", "FFF1D0", "FFD894"), p=(C2 - .9, 0, 3.6)))
        return r
    if t < CUT[4]:
        g = ease(t, TEA - .1, .45); hap = t > TEA + .35; C3.put((A3 - 1.15, -1.5, 1.13), t, "sad" if not hap else "", 1.15, arm=1 if hap else 0); C3.steam(t, False)
        T3.put((A3 + 1.3 + 3.6 * (1 - g), -1.6, 1.13), t, "", 1.2, sq=bounce(t, TEA + .35, .14)); WT.go((A3 + 1.45 + 3.6 * (1 - g) , .75, 1.65), t, "", ph=1, k=1.35)
        return [shot(A3, 13.0, 2.4, 3.9, FULL, ("dots", "FFF1D0", "FFD894"), c=(A3 - 1.15, -2, 3.4), t=(A3 + 1.3, -2, 3.5), w=(A3 + 1.45, .7, 4.5))]
    if t < CUT[5]:
        if t < NO - .05:
            G4.go((A4 - 1.45, -.8, 0), t, "shock", arm=.8, k=1.45); T4.put((A4 + 1.4, -1.2, 0), t, "grin", 1.5); return [shot(A4, 12.6 - .8 * ease(t, CUT[4], 1.2), 2.0, 3.3, FULL, ("gloom",), g=(A4 - 1.3, -1, 3.4), t=(A4 + 1.55, -1.5, 2.6))]
        s = ease(t, SLOW, .3); G5.go((B4 - 1.2, -.3, .7), t, "" if s > .4 else "shock", sit=True, arm=.9 * s, k=1.15); W5.go((B4 + 1.6, -1.3, 0), t, "", ph=1, hands=[(-.62, -.5, 1.0 + .12 * math.sin(t * 8)), (.62, -.5, 1.0 + .12 * math.sin(t * 8 + 2))] if s > .5 else [(-.75, -.5, 1.5), (.75, -.5, 1.5)], k=1.3); T5.put((B4 + .1, -2.5, 0), t, "", .85, arm=s)
        return [shot(B4, 13.4, 2.1, 3.5, FULL, ("dots", "FFF1D0", "FFD894"), w=(B4 + 1.6, -1.3, 3.3), g=(B4 - 1.2, -.3, 3.6))]
    if t < CUT[6]:
        f = ease(t, FAR, .6); PED.location = (A5, 2.0, -7 * (1 - f)); SF5.location = (A5, 2.3, 4.4 - 7 * (1 - f))
        for i, (k, g) in enumerate(zip(K5, TG)):
            x = A5 + (i - 1) * 2.15 + .22 * math.sin(t * 15 + i * 2); z = .3 * abs(math.sin(t * 9 + i)); k.put((x, -2.4, z), t, "grin" if i != 1 else "shock", .78, arm=1, ph=i, rot=.12 * math.sin(t * 15 + i * 2)); k.steam(t, False); g.put((x, -2.5, z + 2.05), .82, .1 * math.sin(t * 11 + i))
        C5.put((A5, 1.4, 4.95 - 7 * (1 - f) + .05 * math.sin(t * 3)), t, "", .95, bob=0, arm=.1); C5.steam(t)
        return [shot(A5, 14.4 + 1.6 * f, 1.5 + 1.75 * f, 3.3 + 1.0 * f, FULL, ("burst", "FFB59E", "FF9478") if t < FAR else ("dots", "D5F7FF", "8FDDF0"), c=(A5, .8, 7.4))]
    u = ease(t, FLP - .05, .45); hp = u > .6; FL.put((A6, -.6, 4.75), u, 1.12, .03 * math.sin(t * 6)); C6.put((A6, -2.2, .3 * abs(math.sin(t * 7)) * hp), t, "sad" if u < .4 else "", 1.2, arm=1 if u > .2 else .1); C6.steam(t, hp)
    for i, p in enumerate(P6): e = back(t, FLP + .3 + .18 * i, .35) if t > FLP + .3 + .18 * i else 0; p.go((A6 + (-1.95, 1.95)[i], -.5, -3 + 3 * min(1.1, e)), t, "", ph=i, arm=1, k=1.1) if e else gone(p)
    return [shot(A6, 14.2 + .4 * u, 2.6, 3.8, FULL, ("burst",), s=(A6, -.8, 5.6))]
run(update)
