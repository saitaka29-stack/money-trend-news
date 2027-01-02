# 効果音の時刻（scene.js の動きに合わせる）。曲はすべて自作。オルゴール＋重いビート。正体が出たところで一気に入る
exec(open(f"{V}/../manga/beat.py").read()); _ = None
beat(132, [33, 33, 29, 28], [[69, _, 72, _, 76, _, 72, _, 69, _, 72, _, 77, _, 76, _], [69, _, 72, _, 76, _, 81, _, 80, _, 76, _, 72, _, 71, _], [65, _, 69, _, 72, _, 69, _, 65, _, 72, _, 77, _, 76, _], [64, _, 68, _, 71, _, 74, _, 76, _, 74, _, 71, _, 68, _]], mbox, kicks=(0, 7, 10), claps=(8,), drop=ph(1, 2) - .06, lg=.26)
ice = lambda t, g=.2: [add(sfx, t + k * .05, tone(f, .6, .12, BELLS), g * (1 - k * .1)) for k, f in enumerate((3136, 2637, 3520, 2093, 2794))]
bell(0, 45, .5); ghostS(.15, 1., 420, .12); [pop(.5 + k * .07, 350, .12) for k in range(3)]; quiet(ph(0, 1) - .1, .2); ice(ph(0, 1) - .1); rise(ph(0, 1) + .55, .6, .35); drop(ph(0, 1) + .55, 1.); ghostS(ph(0, 1) + .55, .8, 900, .18)
ghostS(ph(1) - .1, .8, 560, .2); stampS(ph(1, 0, .6), .9); mute(ph(1, 1) - .15, ph(1, 2) - .06); clank(ph(1, 1) - .1, .4); [tick(ph(1, 1) + .1 + k * .1, .12 + .04 * k, 1300) for k in range(5)]; rise(ph(1, 2) - .06, .4, .25); drop(ph(1, 2) - .06, 1.1); ching(ph(1, 2) + .05, .22)
slide(ph(2) - .13); [pop(ph(2, 1) + k * .07, 500 + 70 * k, .18) for k in range(6)]
t0 = ph(2, 2) - .12
while t0 < ph(2, 3) + .1: add(sfx, t0, nz(.07, .035, 4), .5); t0 += .0714
ghostS(ph(2, 3) - .05, .6, 1100, .12); shimmer(ph(2, 3), .08, 7)
ice(ph(3) - .1); [tick(ph(3, 1) + k * .06, .12, 2200 - 60 * k) for k in range(20)]; quiet(ph(3, 2) - .06, .25); drop(ph(3, 2) - .06, 1.); ice(ph(3, 2))
[tick(ph(4) + k * .065, .15, 1200 + (k % 2) * 300) for k in range(13)]; stampS(ph(4, 1) - .08, .8); [pop(ph(4, 1) + .3 + k * .2, 260 + 50 * (k % 3), .16) for k in range(5)]; slide(ph(4, 2) - .1); shimmer(ph(4, 2), .1, 9); pop(ph(4, 2) + .565, 600)
[tick(ph(5) + k * .03, .14, 900 + 60 * k) for k in range(25)]; rise(ph(5) + .75, .7, .25); stampS(ph(5) + .76, .9); pop(ph(5, 1), 300); pop(ph(5, 1) + .2, 520, .3); quiet(ph(5, 2) - .06, .2); drop(ph(5, 2) - .06, 1.1); [ching(ph(5, 2) + k * .3, .2) for k in range(3)]
scratch(ph(6) - .13, .3); slide(ph(6, 1) - .08); slide(ph(6, 1) + .17); rise(ph(6, 2) - .03, .5, .3); quiet(ph(6, 2) - .03, .18); drop(ph(6, 2) - .03, 1.1); ching(ph(6, 2) + .08, .28)
