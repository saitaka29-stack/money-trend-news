# 鳥貴族（漫画）：音楽と効果音（common/overlay.py から読み込まれる）
CAP = []
def draw(im, t): pass          # 絵と字幕は scene.js（漫画）で描く
def at(i, f): return S[i] + D[i] * f
MUSIC = ([(60, 64, 67, 72), (57, 60, 64, 69), (65, 69, 72, 77), (55, 59, 62, 67)], [0, 2, 3, 2, 1, 2, 3, None], 2)
def sound():
    s_thud(at(0, .62), .7); s_tada(at(0, .62) + .1)
    s_whoosh(S[1] - .1, .4); s_pop(at(1, .25)); s_whoosh(at(1, .5), .4); s_ng(at(1, .6))
    s_whoosh(S[2] - .1, .4); s_pop(at(2, .12), 520); s_whoosh(at(2, .48), .4); s_pop(at(2, .55), 460); s_pop(at(2, .65), 540); s_ok(at(2, .72))
    s_whoosh(S[3] - .1, .4); s_pop(at(3, .14), 500); s_whoosh(at(3, .5) - .22, .5, .4); s_thud(at(3, .5) + .18); s_tada(at(3, .5) + .3)
    s_whoosh(S[4] - .1, .4); s_whoosh(at(4, .4), .4)
    for k in range(18): s_tick(at(4, .5) + k * .06, .12)
    s_thud(at(4, .5) + 1.05, .7); s_tada(at(4, .5) + 1.1)
    s_whoosh(S[5] - .1, .4); s_pop(at(5, .08))
    for k in range(7): s_thud(at(5, .47) + k * .05 + .15, .16)
    s_thud(at(5, .84), .9); s_whoosh(at(5, .84), .6, .7)
    s_whoosh(S[6] - .1, .4); s_pop(at(6, .4), 440); s_pop(at(6, .52), 500); s_ok(at(6, .58)); s_whoosh(at(6, .79), .4)
