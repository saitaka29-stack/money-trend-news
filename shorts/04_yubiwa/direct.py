# 婚約指輪：音だけ（字幕と絵は scene.js）
CAP = []
MUSIC = ([(57, 60, 64, 69), (53, 57, 60, 65), (50, 53, 57, 62), (52, 56, 59, 64)], [0, None, 2, None, 3, None, 2, 1], 0)   # 短調であやしく
def draw(im, t): pass
def at(i, a): return S[i] + D[i] * a
def sound():
    s_ok(.05, .12); s_thud(at(0, .54), .7); s_tada(at(0, .54) + .05, .1)
    s_whoosh(S[1] - .2, .4, .3); s_ng(at(1, .2)); s_whoosh(at(1, .4) - .15, .4, .3); s_ng(at(1, .74))
    s_whoosh(S[2] + .1, .9, .7); add(sfx, S[2] + .14, noise(.6, .3, 2), .25); s_thud(S[2] + 1.3, .5)
    s_thud(at(2, .56), .6); s_tada(at(2, .56) + .1, .12)
    for q in range(20): s_tick(S[3] - .1 + q * .025, .08)
    s_pop(at(3, .74), 480, .35)
    for q in range(11): s_pop(at(4, .05) + D[4] * .5 * (q + 1) / 12, 420 + q * 45, .2)
    s_tada(at(4, .57), .12)
    for q in range(3): s_pop(S[5] + q * .12, 320 + q * 50, .25)
    s_whoosh(at(5, .36), .8, .5); s_thud(at(5, .36) + .42, .45)
    for q in (.5, 1.05, 1.55): s_pop(S[6] - .16 + q, 380 + q * 160, .3)
    s_thud(at(6, .43), .8); s_whoosh(at(6, .68), .4, .5); s_thud(at(6, .68) + .7, .7); s_ok(END - .55, .12)
