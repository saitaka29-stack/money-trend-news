"""コマ割り：値上げしても選ばれるお弁当"""
import os
os.environ["ACCENT"] = "FF8A3D"
from layout import *
YRS = at(0, .53); WHY = at(0, .85); P2 = S[1] - .12; STAIR = at(1, .52); P3 = S[2] - .12; BUTA = at(2, .33); HAKO = at(2, .58); P4 = S[3] - .12; AWAY = at(3, .33)
P5 = S[4] - .12; KORE = at(4, .38); P6 = S[5] - .12; POWER = at(5, .55); P7 = S[6] - .12; RIYU = at(6, .275); JUN = at(6, .64)
HK, ST, RI, KY, KO, PD, OR = 0, 60, 120, 180, 240, 300, 360
def panels(t):
    if t >= LOOP: return [P("hook", FULL, 0, "focus", view(HK, 1.7, 13.4, .5))]
    if t < P2: return [P("hook", FULL, 0, "focus", view(HK, 1.7, 13.4, .5, .3))]
    if t < STAIR: return [P("name", FULL, P2, "burst", view(HK + 20, 1.5, 13.6, .4, .5, P2), (1100, 0))]
    if t < P3: return [P("step", FULL, STAIR, "tone", view(ST, 2.3, 15.6, .9, .2, STAIR), (0, 1900))]
    if t < P4:
        return [P("hota", q(M, M, R_, 560, 0, 90), P3, "speed", view(RI, 1.15, 13, .3), (-1100, 0), col="Y"), P("buta", q(M, 586, R_, 1120, 90, -90), P3 + .1, "tone", view(RI + 20, 1.35, 13, .3), (1100, 0)), P("hako", q(M, 1146, R_, B_, -90, 0), P3 + .2, "speed", view(RI + 40, .35, 13, .3), (-1100, 0), col="Y")]
    if t < P5: return [P("away", FULL, P4, "tone", view(KY, 1.7, 16.4, .5, .2, P4), (1100, 0))]
    if t < KORE: return [P("rival", FULL, P5, "speed", view(KO, 1.3, 15.2, .8, .3, P5), (0, 1900))]
    if t < P6: return [P("kore", FULL, KORE, "focus", view(KO + 20, 1.9, 13.6, .3, .4, KORE), (0, 0), (.5, .52), "Y")]
    if t < P7: return [P("pod", FULL, P6, "burst", view(PD, 2.3, 15.8, -.6, .5, P6), (0, 1900), (.5, .5))]
    return [P("o1", q(M, M, R_, 860, 0, 110), P7, "focus" if t >= RIYU else "tone", view(OR, 1.75, 13, .3), (-1100, 0), (.5, .5), "Y" if t >= RIYU else "W"), P("o2", q(M, 886, R_, B_, 110, 0), P7 + .1, "burst" if t >= JUN else "tone", view(OR + 20, .35, 12.5, .3), (1100, 0), (.5, .35))]
