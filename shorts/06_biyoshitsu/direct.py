# 美容室：効果音とBGM（字幕と絵は scene.js）
CAP = []
MUSIC = ([(60, 64, 67, 71), (57, 60, 64, 67), (62, 65, 69, 72), (55, 59, 62, 65)], [0, None, 2, 3, None, 1, 2, None], 2)
def draw(im, t): pass
def sound():
    at = lambda i, f: S[i] + D[i] * f
    s_thud(.02, .5); c = at(0, .48); s_whoosh(c - .1, .5); s_whoosh(c + .2, .4)
    for k in range(5): s_pop(c + .5 + k * .16, 400 + k * 70, .3)
    s_thud(c + 1.25, .7)
    for k in range(14): s_pop(S[1] - .1 + k * .09, 380 + k * 40, .14)
    s_ok(S[1] + 1.3); c = at(1, .66); s_whoosh(c - .1, .5); s_pop(c + .1, 520, .35); s_pop(c + .25, 640, .35)
    for k in range(4): s_tick(S[2] + .05 + k * .2, .45); s_tick(S[2] + .1 + k * .2, .3)
    c = at(2, .57); s_whoosh(c - .05, .7, .7); s_tada(c + .15, .1)
    for k in range(10): s_pop(S[3] + .1 + k * .045, 380 + k * 45, .18)
    c = at(3, .45); s_whoosh(c, .4); s_ok(c + .3)
    s_whoosh(S[4] - .15, .4); c, d = at(4, .3), at(4, .74)
    for k in range(3): s_whoosh(c + k * (d - c) / 3.4 - .05, .35, .3); s_ok(c + k * (d - c) / 3.4 + .12, .12)
    s_tada(d + .05, .13); s_whoosh(S[5] - .15, .5); s_ng(S[5] + .05, .25)
    c = at(5, .45); s_thud(c + .1, .7)
    for k in range(4): s_thud(c + .3 + k * .13, .6)
    s_whoosh(S[6] - .15, .5); s_pop(S[6] + .2, 420, .3); c = at(6, .62); s_whoosh(c - .1, .5); s_tada(c + .15); s_thud(at(6, 1) + .12, .5)
