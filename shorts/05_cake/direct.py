# イオンの飾りなしケーキ（漫画）：音楽と効果音
CAP = []
def draw(im, t): pass          # 絵と字幕は scene.js（漫画）で描く
def at(i, f): return S[i] + D[i] * f
MUSIC = ([(60, 64, 67, 71), (65, 69, 72, 76), (62, 65, 69, 72), (55, 59, 62, 65)], [0, None, 2, None, 3, 2, 1, None], 4)
def sound():
    s_pop(at(0, .5), 520, .35); s_ok(at(0, .62))
    s_whoosh(S[1] - .1, .4); [s_pop(S[1] + .3 + n * .3, 360 + n * 55, .25) for n in range(6)]; s_pop(at(1, .4), 600); s_ng(at(1, .72))
    s_whoosh(S[2] - .1, .4); s_whoosh(at(2, .4), .6, .5); s_thud(at(2, .64)); s_tada(at(2, .64) + .05)
    s_whoosh(S[3] - .1, .3); s_pop(at(3, .18), 700, .4); s_whoosh(at(3, .2), .4); s_whoosh(at(3, .5), .5, .5); s_thud(at(3, .5) + .45, .4)
    s_whoosh(S[4] - .1, .4); [s_tick(S[4] + .2 + n / 6, .16) for n in range(9)]; s_whoosh(at(4, .5), .4); s_ok(at(4, .58))
    s_whoosh(S[5] - .1, .4); [s_pop(at(5, f) + .2, 420 + n * 60, .3) for n, f in enumerate((.1, .25, .4, .55, .68))]; s_tada(at(5, .68) + .3)
    s_whoosh(S[6] - .1, .4); s_whoosh(at(6, .47), .4); s_ok(at(6, .52)); s_whoosh(at(6, .86), .4)
