# 目印チャーム：効果音とBGM（絵と字幕は scene.js。common/overlay.py から読み込まれる）
CAP = []
MUSIC = ([(60, 64, 67, 72), (57, 60, 64, 69), (65, 69, 72, 77), (67, 71, 74, 79)], [0, 2, None, 3, 1, None, 2, 3], 2)
def draw(im, t): pass
def at(i, k): return S[i] + D[i] * k
def sound():
    s_thud(.02, .5); s_pop(at(0, .52), 600, .35)
    s_whoosh(S[1] - .15, .4, .3); s_tada(S[1] + .25); s_whoosh(at(1, .52) - .15, .4, .3); s_ng(at(1, .52) + .1, .18)
    s_thud(S[2] + .12, .5); s_pop(S[2] + .7, 300); s_thud(at(2, .58), .5); s_ok(at(2, .58), .24)
    s_whoosh(S[3] - .1, .4, .3); s_pop(S[3] + .15, 500); s_whoosh(at(3, .5) - .05, .4, .3); s_ng(at(3, .5) + .25, .24)
    s_thud(S[4] + .28, .6); s_tada(S[4] + .3, .16)
    for k, f in ((.36, 420), (.56, 500), (.8, 580)): s_whoosh(at(4, k) - .05, .4, .25); s_thud(at(4, k) + .12, .3); s_pop(at(4, k) + .16, f, .3)
    t = at(5, .1)
    while t < at(5, .6): s_tick(t, .16); t += .06
    s_thud(at(5, .62), .8); s_tada(at(5, .62) + .03, .2)
    s_whoosh(S[6] - .1, .4, .3); s_pop(S[6] + .35, 440, .35); s_whoosh(at(6, .26), .4, .3)
    for k in range(3): s_pop(at(6, .26) + .1 + k * .13, 480 + k * 90, .3)
    s_thud(at(6, .6), .6); s_ok(at(6, .6) + .05, .2); s_whoosh(END - .72, .35, .3)
