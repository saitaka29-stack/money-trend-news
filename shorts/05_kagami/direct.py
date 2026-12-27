# エレベーターの鏡：音だけ（字幕と絵は scene.js）
CAP = []
MUSIC = ([(60, 64, 67, 72), (57, 60, 64, 69), (53, 57, 60, 65), (55, 59, 62, 67)], [0, None, 2, 3, None, 2, 1, None], 3)
def draw(im, t): pass
def at(i, a): return S[i] + D[i] * a
def sound():
    s_ok(.05, .12); s_tick(.45, .2); s_tick(.8, .2); s_thud(at(0, .4), .9); add(sfx, at(0, .4), tone(110, 1.2, .5, ((1, 1), (1.06, .9), (2.1, .4))), .25)
    s_whoosh(S[1] - .2, .4, .3); s_whoosh(at(1, .26) - .15, .4, .3)
    b = at(1, .26); s_ng(b + .25); s_ng(b + .75)
    s_ng(at(2, .2), .2); s_pop(at(2, .33), 500, .3); s_whoosh(at(2, .68) - .2, .5, .35); s_thud(at(2, .68) + .14, 1.1)
    s_whoosh(at(3, .24), .5, .25); s_thud(at(3, .43), .6)
    for q in range(4): s_pop(at(3, .43) + .38 + q * .16, 480 + q * 90, .28)
    s_tada(at(3, .43) + .9, .1); s_whoosh(S[4] - .2, .5, .6); s_tada(at(4, .5), .12)
    s_whoosh(at(5, .28), .35, .6); s_ok(at(5, .28) + .6); s_whoosh(at(5, .66) - .1, .4, .3); s_whoosh(at(5, .66) + .1, .4, 1.3)
    s_whoosh(at(6, .1), .2, .4); s_whoosh(at(6, .44), .4, .5); s_tada(at(6, .44) + .5, .14)
