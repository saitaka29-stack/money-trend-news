"""漫画風のまるい人物（お客さん）と煙"""
from manga import *
WH_, RED, GOLD, NAVY, BROWN = mat("FAFBFF"), mat("FF4D4D"), mat("FFC21A"), mat("22304F"), mat("7A4A2B")
BC = ["FF5A5F", "3AC47D", "FF9F1C", "9B5DE5", "FF7AB6", "17B8C9", "FFD23F", "7BC950", "F2784B", "6C8CFF", "E8508A", "2FBFA0"]
def bean(i, hat=None, col=None):
    """hat: 0帽子 1髪 2リボン 3シルクハット 4おだんご 5毛糸帽 6店主"""
    r = empty(); m = mat(col or BC[i % 12]); d = NAVY if i % 3 else BROWN; k = i % 6 if hat is None else hat
    ball(.47, (0, 0, .6), m, r, (1, .88, 1.28), 32); f = Face(r, 0, -.4, .76, .95)
    for q in (-1, 1): ball(.12, (q * .47, -.08, .5), m, r, seg=16); ball(.13, (q * .2, -.08, .05), NAVY, r, (1, 1.35, .7), 16)
    if k == 0: ball(.4, (0, .03, 1.05), d, r, (1.02, 1, .55)); box((.5, .34, .06), (0, -.38, 1.03), d, r, .03)
    elif k == 1: [ball(.12, (x, -.05, 1.2 + .05 * (x == 0)), d, r, (1, 1, 1.5), 14) for x in (-.15, 0, .15)]
    elif k == 2: [ball(.17, (q * .17, -.1, 1.22), RED, r, (1.1, .6, .8), 14) for q in (-1, 1)]; ball(.08, (0, -.16, 1.22), GOLD, r, seg=12)
    elif k == 3: cyl(.42, .06, (0, 0, 1.08), d, r); cyl(.25, .36, (0, 0, 1.24), d, r); cyl(.265, .08, (0, 0, 1.15), RED, r)
    elif k == 4: ball(.44, (0, .1, .98), d, r, (1.05, .95, .62)); ball(.18, (0, .16, 1.35), d, r)
    elif k == 5: ball(.17, (0, 0, 1.28), WH_, r); cyl(.4, .16, (0, 0, 1.06), RED, r, bevel=.05)
    elif k == 6:                                                           # 店主：エプロン・ひげ・蝶ネクタイ
        ball(.42, (0, -.09, .38), WH_, r, (.9, .82, .85)); [ball(.1, (q * .1, -.4, .33), RED, r, (1.2, .6, .9), 12) for q in (-1, 1)]
        [ball(.1, (q * .1, -.45, .665), BROWN, r, (1.25, .4, .5), 12) for q in (-1, 1)]; cyl(.36, .12, (0, 0, 1.12), WH_, r, bevel=.04); ball(.33, (0, 0, 1.24), WH_, r, (1, 1, .55))
    return r, f
class Puffs:
    def __init__(s, n): s.b = [[ball(.3, HIDE, WH_, seg=16) for _ in range(7)] for _ in range(n)]
    def set(s, k, c, t, a, size=1):
        x = (t - a) / .5
        for j, b in enumerate(s.b[k]):
            if not 0 <= x < .95: b.location = HIDE; continue
            u = j * 2 * math.pi / 7; b.location = Vector(c) + Vector((math.cos(u), 0, math.sin(u))) * (.3 + .8 * x) * size + Vector((0, -.3, .7)); b.scale = (1.35 * (1 - x) * size + .05,) * 3
