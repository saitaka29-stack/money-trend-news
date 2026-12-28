# 05 わざと止める会社（漫画版）：音だけ
CAP = []; JA = W.rstrip("/").endswith("JA")
MUSIC = ([(57, 60, 64, 69), (53, 57, 60, 65), (60, 64, 67, 72), (55, 59, 62, 67)], [0, None, 2, 1, 3, None, 2, 1], 0)
def draw(im, t): pass
def sound():
    q = lambda i, a, b: S[i] + D[i] * (a if JA else b)
    for s in S[1:]: s_whoosh(s - .22, .45, .4); s_thud(s + .02, .3)
    s_whoosh(END - .3, .5, .35)
    p = q(0, .36, .3); s_whoosh(p - .1, .4, .25); s_thud(p + .1, 1.); add(sfx, p + .15, tone(330, .8, .3) * np.linspace(1, .2, int(.8 * R)), .15)
    for a, b in ((.12, .15), (.42, .62)): s_ng(q(1, a, b) + (.45 if a < .2 else .25), .3)
    s_thud(S[2] + .55, 1.); s_ng(S[2] + .6, .25)
    for k in range(6): s_tick(S[3] + .6 + k * .4, .18)
    s_ng(q(3, .55, .6), .25)
    c = q(4, .62, .42); s_whoosh(c - .1, .5, .25); s_thud(c + .12, 1.2); s_pop(c + .5, 260, .3)
    s_pop(q(5, .06, .1), 420, .3); s_whoosh(q(5, .4, .6) - .15, .5, .3); s_thud(q(5, .4, .6) + .16, 1.2)
    s_tada(S[6] + .1); s_tada(S[6] + D[6] - .9)
