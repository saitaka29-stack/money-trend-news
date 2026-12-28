# 06 終わらないスクロール（漫画版）：音だけ
CAP = []; JA = W.rstrip("/").endswith("JA")
MUSIC = ([(62, 65, 69, 74), (55, 59, 62, 67), (60, 64, 67, 72), (57, 60, 64, 69)], [0, 1, 2, 3, None, 3, 2, 1], 0)
def draw(im, t): pass
def sound():
    q = lambda i, a, b: S[i] + D[i] * (a if JA else b)
    for s in S[1:]: s_whoosh(s - .22, .45, .4); s_thud(s + .02, .3)
    s_whoosh(END - .3, .5, .35)
    for k in range(int(S[1] / .59)): s_pop(.05 + k * .59, 520, .14)
    s_pop(q(1, .3, .3), 420, .25); s_ng(q(1, .6, .6), .25)
    for k in range(int((D[2] - .3) * 9)): s_pop(S[2] + .2 + k / 9, 420 + k * 18, .13)
    for k in range(int(D[3] * 4)): s_ok(S[3] + .4 + k / 4, .06)
    s_tada(q(3, .58, .6))
    s_ng(q(4, .3, .35), .25); s_thud(q(4, .72, .74), 1.3); s_thud(q(4, .72, .74) + .14, .6)
    s_ng(q(5, .25, .25), .3); s_thud(S[5] + .3, .6)
    for k in range(8): s_tick(S[6] + .1 + k * .1, .15)
    s_thud(q(6, .38, .5), .8); s_pop(q(6, .38, .5), 300, .3); s_tada(S[6] + D[6] - .85)
