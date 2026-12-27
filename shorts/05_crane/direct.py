# クレーンゲーム：効果音とBGM（字幕と絵は scene.js）
CAP = []
MUSIC = ([(60, 64, 67, 72), (57, 60, 64, 69), (62, 65, 69, 74), (55, 59, 62, 67)], [0, 2, None, 3, 2, None, 1, 2], 4)
def draw(im, t): pass
def sound():
    at = lambda i, f: S[i] + D[i] * f
    s_tada(.03, .12); s_whoosh(at(0, .48) - .15, .5); s_thud(at(0, .48) + .1); s_ok(at(0, .48) + .25)
    s_whoosh(S[1] - .15, .4); s_pop(S[1] + .05, 420, .35); s_pop(S[1] + .4, 340, .35); s_thud(at(1, .46), .7)
    s_whoosh(S[2] - .15, .4); s_whoosh(S[2] + .05, .3, .5); s_ng(S[2] + .7); c = at(2, .3) + .5
    for k in range(12): s_tick(c + k * .075, .35); s_pop(c + k * .075, 500 + k * 40, .1)
    s_thud(c + .85, .9); s_ng(c + .9, .3)
    for k in range(10): s_pop(S[3] + .1 + k * .05, 380 + k * 45, .18)
    s_whoosh(at(3, .3), .5)
    for k in range(4): s_pop(at(3, .3) + .6 + k * .12, 420 + k * 60, .22)
    s_whoosh(S[4] - .15, .4); s_pop(S[4], 420, .3); c = at(4, .3)
    for k in range(5): s_ok(c + .6 + k * .26, .14)
    s_tada(c + 1.75, .12); s_whoosh(S[5] - .15, .4); s_ok(S[5] + .1); s_whoosh(S[5] + .3, .4); s_pop(S[5] + .75, 520, .3)
    s_whoosh(S[6] - .15, .5, .7)
    for k, f in enumerate((300, 640, 300)): s_pop(S[6] + .3 + k * .15, f, .3)
    s_whoosh(at(6, .65), .5); s_tada(at(6, .65) + .4); s_thud(at(6, 1) + .12, .5)
