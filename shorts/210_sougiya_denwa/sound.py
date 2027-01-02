# 曲も効果音もすべて自作。カウベルの速いビート。発明の直前で無音にして、一気に落とす
exec(open(f"{V}/../manga/beat.py").read()); _ = None
INV = ph(4, 1) - .1; LAST = ph(6, 1) - .1; ANG = ph(3, 1) - .05
beat(134, [33, 33, 29, 31], [[69, _, _, 69, _, _, 72, _, 69, _, 67, _, 64, _, 67, _], [69, _, _, 69, _, _, 76, _, 74, _, 72, _, 69, _, 72, _], [65, _, _, 65, _, _, 69, _, 72, _, 69, _, 65, _, 69, _], [67, _, _, 67, _, _, 71, _, 74, _, 76, _, 74, _, 71, _]], cow, kicks=(0, 3, 6, 10, 13), claps=(4, 12), drop=ph(1) - .13, lg=.17)
def ring(t, d=.7, g=.16):   # 昔の電話のベル（2つの鐘を細かく打つ）
    n = int(d * R); x = np.arange(n) / R; h = (np.sign(np.sin(2 * np.pi * 11 * x)) + 1) / 2; a = sum(np.sin(2 * np.pi * f * x) * k for f, k in ((1480, 1), (2960, .4), (4310, .2))); b = sum(np.sin(2 * np.pi * f * x) * k for f, k in ((1760, 1), (3520, .4), (5120, .2)))
    add(sfx, t, (a * h + b * (1 - h)) * (.55 + .45 * np.exp(-((x * 22) % 1) * 2.5)) * np.minimum(1, np.minimum(x / .005, (d - x) / .12)), g)
drop(0, .7); whoosh(ph(0, 1) - .15, .3); mute(ph(0, 1) - .1, ph(1) - .2); [bell(ph(0, 1) + .55 + k * .5, 45, .1) for k in (0, 1)]
slide(ph(1) - .13); [tick(ph(1, 1) - .1 + k * .12, .15, 1500) for k in range(5)]; clank(ph(1, 1) + .65, .45); stampS(ph(1, 1) + .65, .5)
boing(ph(2, 1) - .02, 130, .3); whoosh(ph(2, 2) - .05, .4); ring(ph(2, 2) + .45, 1.0, .1); stampS(ph(2, 3) - .05, .7)
drop(ph(3) - .13, .8); rise(ANG, .7, .2); mute(ANG - .06, ANG + .5); ding(ANG + .5, .35); pop(ANG + .5, 700, .3)
mute(ph(4) - .25, INV); heart(ph(4) - .1, .9); rise(INV, .3, .3); drop(INV, 1.25); stampS(INV, 1.1); ching(INV + .1, .25); stampS(INV + .5, .6)
slide(ph(5) - .13); stampS(ph(5) + .82, .9); drop(ph(5, 1) - .08, .7); [tick(ph(5, 2) - .08 + k * .083, .2, 1000 + 130 * (k % 5)) for k in range(17)]; ring(ph(5, 2) + .5, .7, .08); drop(ph(5, 3) - .05, .9); cheer(ph(5, 3), 1.3, .3)
pop(ph(6) - .12, 300, .2); stampS(ph(6) + .45, .4); mute(LAST - .28, LAST); drop(LAST, 1.1); ring(LAST + .1, .75, .13); ring(LAST + 1.05, .7, .15); cheer(LAST + .2, END - LAST - .3, .18)
