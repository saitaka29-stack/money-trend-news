# 文房具店：効果音とBGM（字幕と絵は scene.js）
CAP = []
MUSIC = ([(57, 60, 64, 69), (62, 65, 69, 74), (55, 59, 62, 67), (60, 64, 67, 72)], [0, None, 2, None, 3, 2, None, 1], 3)
def draw(im, t): pass
def sound():
    at = lambda i, f: S[i] + D[i] * f
    s_thud(.02, .5); s_whoosh(.3, .3, 1.2); s_whoosh(at(0, .5) - .15, .5); s_thud(at(0, .5) + .1); s_ok(at(0, .5) + .3)
    s_tick(S[1] + .1, .4); s_tick(S[1] + .6, .4); s_whoosh(at(1, .36), .5); s_ok(at(1, .36) + .1); s_whoosh(at(1, .36) + .2, .4, .3)
    for k in (0, .16, .32): s_pop(at(1, .6) + k, 700 + 300 * (k > .1), .3)
    s_whoosh(S[2] - .15, .5); s_ng(S[2]); s_whoosh(S[2] + .25, .4); s_pop(S[2] + .7, 300, .2)
    s_thud(S[3] + .05, .9); c = at(3, .36); s_whoosh(c - .1, .6)
    for k in range(9): s_thud(c + .6 + k * .22, .5)
    s_whoosh(S[4] - .15, .6, .9)
    for f in (.22, .37): s_pop(at(4, f), 480, .35)
    c = at(4, .64)
    for k in range(7): s_pop(c + .15 + k * .17, 400 + k * 50, .22)
    for k in range(5): s_ok(c + .75 + k * .2, .1)
    s_ng(S[5], .18); c = at(5, .42); s_whoosh(c, .5, .7)
    for k in range(4): s_ok(c + .5 + k * .45, .1)
    s_thud(S[6], .5); s_whoosh(at(6, .5) - .1, .5); s_tada(at(6, .5) + .1); s_thud(at(6, 1) + .12, .5)
