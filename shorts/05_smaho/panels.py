"""コマ割り：スマホとAIの部品の取り合い"""
import os
os.environ["ACCENT"] = "35C8F5"
from layout import *
WHO = at(0, .52); P2 = S[1] - .12; MEM = at(1, .33); P3 = S[2] - .12; EAT = at(2, .57); P4 = S[3] - .12; LACK = at(3, .59)
P5 = S[4] - .12; HALF = at(4, .38); P6 = S[5] - .12; FEW = at(5, .36); UPP = at(5, .68); P7 = S[6] - .12; TUG = at(6, .38)
HK, IN, DC, FA, BAR, X3, WAR = 0, 60, 120, 180, 240, 300, 360
def panels(t):
    if t >= LOOP: return [P("hook", FULL, 0, "focus", view(HK, 2.1, 14, .4), c=(.5, .5))]
    if t < P2:
        L = [P("hook", FULL, 0, "focus", view(HK, 2.1, 14, .4, .2), c=(.5, .5))]
        if t >= WHO: L.append(P("eye", q(M, 1010, R_, B_, -170, 0), WHO, "focus", view(HK + 20, 3.0, 8.6, -.8, .3, WHO), (-1100, 0), (.5, .4), "Y"))
        return L
    if t < P3: return [P("mem", FULL, P2, "burst", view(IN, 1.9, 15, .3, .3, P2), (0, 1900), (.5, .5))]
    if t < EAT: return [P("dc0", FULL, P3, "tone", view(DC, 2.0, 14, .6, .4, P3), (1100, 0))]
    if t < P4: return [P("dc", q(M, M, R_, 700, 0, 120), P3, "tone", view(DC, 1.9, 14.5, .6)), P("eat", q(M, 726, R_, B_, 120, 0), EAT, "focus", view(DC + 20, 1.6, 12.4, .2, .4, EAT), (0, 1200), (.5, .45), "Y")]
    if t < LACK: return [P("fa0", FULL, P4, "speed", view(FA, 1.7, 16.4, .5, .2, P4), (-1100, 0))]
    if t < P5: return [P("fa", q(M, M, R_, 830, 0, -120), P4, "speed", view(FA, 2.1, 16.2, .5)), P("lack", q(M, 856, R_, B_, -120, 0), LACK, "tone", view(FA + 20, .9, 10.4, .4), (0, 1200))]
    if t < P6: return [P("bar", FULL, P5, "tone", view(BAR, 1.95, 14, .7, .2, P5), (0, 1900))]
    if t < P7:
        a, b = view(X3, 1.35, 14.4, .3), view(X3 + 20, .9, 12, .3)
        if t < FEW: return [P("w0", FULL, P6, "focus", view(X3, 1.2, 14.4, .3), (1100, 0), col="Y")]
        L = [P("w1", q(M, M, R_, 620, 0, 90), P6, "speed", a, col="Y")]
        if t < UPP: return L + [P("f0", q(M, 646, R_, B_, 90, 0), FEW, "tone", b, (-1100, 0))]
        return L + [P("f1", q(M, 646, R_, 1130, 90, -90), FEW, "tone", b), P("up", q(M, 1156, R_, B_, -90, 0), UPP, "burst", view(X3 + 40, .2, 10.5, -.4), (1100, 0), (.5, .4))]
    return [P("war", FULL, P7, "focus", view(WAR, 1.9, 17.6, .3, .35, P7), (0, 0), (.5, .5), "Y")]
