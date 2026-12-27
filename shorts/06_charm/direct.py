# 目印チャーム（漫画）：音楽と効果音
CAP = []
def draw(im, t): pass          # 絵と字幕は scene.js（漫画）で描く
def at(i, f): return S[i] + D[i] * f
MUSIC = ([(60, 64, 67, 72), (62, 66, 69, 74), (57, 60, 64, 69), (62, 65, 69, 72)], [0, 2, None, 3, 2, None, 1, 2], 0)
def sound():
    s_thud(at(0, .6), .7); s_tada(at(0, .6) + .1)
    s_whoosh(S[1] - .1, .4); s_pop(S[1] + .1, 380); s_pop(S[1] + .5, 330); s_whoosh(at(1, .38), .4); s_ok(at(1, .52) + .35, .2); s_pop(at(1, .64), 560)
    s_whoosh(S[2] - .1, .4); s_whoosh(at(2, .22), .5, .7); s_pop(at(2, .44) + .1, 700, .35); [s_pop(at(2, .5) + n * .2, 420 + n * 70) for n in range(3)]
    s_whoosh(S[3] - .1, .4); s_whoosh(at(3, .36), .4); s_pop(at(3, .36) + .15, 480); s_whoosh(at(3, .74), .4); s_ok(at(3, .74) + .1)
    s_whoosh(S[4] - .1, .4); [s_pop(at(4, .08 + n * .08), 380 + n * 60, .3) for n in range(6)]; s_tada(at(4, .56))
    s_whoosh(S[5] - .1, .4); [s_pop(at(5, f), 440 + n * 80, .32) for n, f in enumerate((.05, .5, .68))]; s_ok(at(5, .52))
    s_whoosh(S[6] - .1, .4); [s_pop(at(6, f), 400 + n * 80) for n, f in enumerate((.02, .2, .36))]; s_tada(at(6, .48)); s_whoosh(at(6, .84), .4)
