# Amazonとスーパー：効果音とBGM（絵と字幕は scene.js）
CAP = []
MUSIC = ([(57, 60, 64, 69), (65, 69, 72, 77), (60, 64, 67, 72), (55, 59, 62, 67)], [0, None, 1, 2, 3, None, 2, 1], 3)
def draw(im, t): pass
def at(i, k): return S[i] + D[i] * k
def sound():
    s_thud(.02, .5); s_pop(.35, 520, .3); s_thud(at(0, .5), .7); s_ng(at(0, .5) + .05, .22)
    s_whoosh(S[1] - .15, .4, .3); s_tada(S[1] + .15, .13); s_whoosh(at(1, .62) - .15, .4, .3); s_thud(at(1, .62), .7)
    for k in range(3): s_pop(S[2] + .15 + k * .18, 420 + k * 80, .3)
    t = at(2, .5)
    while t < S[3] - .3: s_ok(t, .11); t += .42
    s_whoosh(S[3] - .1, .4, .3); s_thud(S[3] + .35, .4); s_whoosh(at(3, .3), .6, .7); s_pop(at(3, .3) + .2, 460, .3); s_whoosh(at(3, .62) - .05, .4, .3); s_tada(at(3, .62) + .1, .15)
    s_thud(S[4], .5); s_whoosh(at(4, .3), .4, .4); s_thud(at(4, .3) + .35, .8); s_ok(at(4, .3) + .45, .18)
    t = S[5] + .15
    while t < S[5] + .62: s_tick(t, .4); t += .045
    s_thud(S[5] + .65, .95); s_ng(S[5] + 1.05, .2)
    s_whoosh(S[6] - .1, .4, .3); s_pop(at(6, .2) + .1, 340, .35); s_whoosh(at(6, .48) - .05, .4, .3)
    for k in range(4): s_pop(at(6, .5) + k * .2, 380 + k * 60, .2)
    s_tada(at(6, .7), .2); s_whoosh(END - .8, .35, .3)
