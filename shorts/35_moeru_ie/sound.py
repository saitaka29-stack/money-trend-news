# 効果音の時刻（scene.js の動きに合わせる）。曲はすべて自作
dark([(52, 59, 64, 67), (48, 60, 64, 67), (45, 60, 64, 69), (47, 59, 63, 66)], 80)
def fire(a, b, g=.3):   # 炎のゴーッという音と、はぜる音
    n = int((b - a) * R); x = np.arange(n) / R; add(sfx, a, low(rng.standard_normal(n), 35) * 5 * (.8 + .2 * np.sin(2 * np.pi * 1.7 * x)) * np.minimum(1, x / .1) * np.minimum(1, (b - a - x) / .15), g * .6)
    for t in np.cumsum(rng.exponential(.13, int((b - a) * 8))): add(sfx, a + t, nz(.05, .006, 2), g * rng.uniform(.5, 1.4)) if a + t < b else None
def coinS(t, g=.2, f=2100): add(sfx, t, tone(f, .45, .09, ((1, 1), (2.7, .5))), g); add(sfx, t + .06, tone(f * 1.33, .5, .1, ((1, 1), (2.7, .5))), g)
fire(0, ph(1) - .13, .45); boom(0, .6); pop(ph(0, 1) + .1, 300, .35); coinS(ph(0, 1) + .25)
bell(ph(1) - .1, 52, .35); slide(ph(1, 1) - .12); coinS(ph(1, 1) + .1); coinS(ph(1, 1) + .4)
fire(ph(2) - .13, ph(3, 2) - .1, .4); [bell(ph(2) + k * .22, 71 if k % 2 else 74, .14) for k in range(4)]; tick(ph(2, 1), .3, 900); tick(ph(2, 2), .3, 900); stampS(ph(2, 3) + .05, .9); stampS(ph(2, 3) + .27, .8)
boom(ph(3) - .1, .6); heart(ph(3, 1)); heart(ph(3, 1) + .6)
for k in range(8): add(sfx, ph(3, 2) + k * .11, tone(mid(76 - 2 * k), .4, .1, PIANO), .4)
coinS(ph(3, 2, 1) - .35, .2); fire(ph(3, 2) - .1, ph(4) - .15, .2)
[add(sfx, ph(4) - .1 + k * .09, nz(.1, .025, 7), .3 + .02 * k) for k in range(16)]; boom(ph(4) + 1.25, .7); [clank(ph(4, 2) + .1 + k * .4, .22) for k in range(4)]
[pop(ph(5) + .1 + k * .14, 260 + 25 * k, .2) for k in range(13)]; stampS(ph(5, 2) - .02, .7); coinS(ph(5, 2) + .25)
fire(ph(6) - .13, ph(6, 2) - .12, .4); heart(ph(6) + .1); tick(ph(6, 1), .35, 500); boom(ph(6, 1), .4)
slide(ph(6, 2) - .12); fire(ph(6, 2), END - .2, .15); stampS(ph(6, 3) - .05, .8); bell(ph(6, 4), 64, .25)
