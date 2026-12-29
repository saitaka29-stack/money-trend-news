"""使い回す人のキャラ。i で服・肌・髪が変わる。hat=True で制服と帽子"""
from kit import *
RED, GOLD, NAVY = mat("FF3B4E", .5), mat("FFCB2E", .5), mat("23305E", .6)
SKIN = [mat("FFD3A8", .6), mat("F2B98A", .6), mat("C98B5E", .6)]
CLO = [mat(c, .6) for c in ("FF6B6B", "2EC4B6", "FFD166", "9B5DE5", "F15BB5", "43AA8B", "F9844A", "4D96FF", "B5E48C", "FF8FAB")]
HAIR = [mat(c, .7) for c in ("3A2A25", "6B4423", "1F1F2E", "B5651D")]
class Person:
    def __init__(s, i, hat=False):
        s.r = empty(HIDE); s.b = b = empty((0, 0, 0), s.r); c = NAVY if hat else CLO[i % 10]; sk = SKIN[i % 3]; h = HAIR[i % 4]
        ball(.46, (0, 0, .58), c, b, (1, .82, 1.12)); ball(.47, (0, 0, 1.4), sk, b, seg=32)
        ball(.5, (0, .08, 1.52), h, b, (1.02, .96, .92), 32)
        if i % 3 == 1:
            for q in (-1, 1): ball(.2, (q * .52, .1, 1.5), h, b)
        if i % 3 == 2: ball(.22, (0, .1, 2.05), h, b)
        if hat: cyl(.34, .2, (0, 0, 1.98), NAVY, b, .05); cyl(.36, .06, (0, 0, 1.9), GOLD, b, .02); box((.4, .12, .16), (0, -.36, .92), RED, b, .05)
        s.f = Face(b, 0, -.44, 1.36, 1.05, cheeks=False)
        for q in (-1, 1): ball(.075, (q * .31, -.335, 1.27), PINK, b, (1, .25, .6)).rotation_euler = (.2, 0, q * .75)
        s.feet = [ball(.15, (q * .2, -.05, .1), NAVY, s.r, (1, 1.4, .7)) for q in (-1, 1)]
        s.h = [ball(.13, (q * .5, -.12, .72), sk, b) for q in (-1, 1)]
    def put(s, p, t=0, sad=False, k=1, rz=0, walk=0, tilt=0, ph=0, sq=0):
        s.r.location = p; s.r.scale = (k * (1 + sq), k * (1 + sq), k * (1 - sq)); s.b.rotation_euler = (0, tilt + .08 * math.sin(t * 12) * walk, rz); s.b.location.z = abs(math.sin(t * 12)) * .14 * walk
        for i, f in enumerate(s.feet): f.location.z = .1 + .14 * max(0, math.sin(t * 12 + i * math.pi)) * walk
        s.f.set(t, sad, ph)
    def hands(s, l=(0, 0, 0), r=(0, 0, 0)):
        for h, q, d in zip(s.h, (-1, 1), (l, r)): h.location = (q * .5 + d[0], -.12 + d[1], .72 + d[2])
