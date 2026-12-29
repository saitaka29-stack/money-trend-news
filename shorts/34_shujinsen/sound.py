# 効果音の時刻（scene.js の動きに合わせる）。曲はすべて自作
dark([(45, 57, 60, 64), (41, 57, 60, 65), (43, 55, 60, 64), (40, 56, 59, 64)], 74)
def surf(a, b, g=.22): n = int((b - a) * R); x = np.arange(n) / R; add(sfx, a, low(rng.standard_normal(n), 60) * 6 * (.55 + .45 * np.sin(2 * np.pi * x / 2.6)) * np.minimum(1, x / .3) * np.minimum(1, (b - a - x) / .3), g)
def coinS(t, g=.2, f=2100): add(sfx, t, tone(f, .45, .09, ((1, 1), (2.7, .5))), g); add(sfx, t + .06, tone(f * 1.33, .5, .1, ((1, 1), (2.7, .5))), g)
surf(0, ph(2) - .1, .3); clank(.05, .25); clank(.8, .15); mute(ph(0, 2), ph(0, 2) + .7); boom(ph(0, 2) + .15, 1); clank(ph(0, 2) + .3, .35)
bell(ph(1) - .1, 57, .3); slide(ph(1, 1) - .12); whoosh(ph(1, 2) - .1, .25, 1.4)
coinS(ph(2) + .05); coinS(ph(2) + .45); b = ph(2, 1) - .1
[coinS(b + k * .36, .13, 1900 + 40 * k) for k in range(int((ph(3) - .25 - b) / .36))]; stampS(ph(2, 3), .7)
slide(ph(3) - .1); surf(ph(3), ph(4) - .1, .3); boom(ph(3) + .4, .6); coinS(ph(3, 1) - .1); coinS(ph(3, 1) + .02); tick(ph(3, 1) + .25, .3, 500)
for k in range(14): add(sfx, ph(3, 3) - .1 + k * .07, tone(mid(64 - k), .5, .12, PIANO), .35)
mute(ph(3, 3) + .8, ph(4) - .15); heart(ph(3, 4) + .1); heart(ph(3, 4) + .75, .45)
whoosh(ph(4) - .15, .35); pop(ph(4, 1) + .15, 380, .35); stampS(ph(4, 2) - .1, .6); [coinS(ph(4, 3) - .05 + k * .1, .2, 2000 + 200 * k) for k in range(3)]
surf(ph(5) - .1, ph(6) - .15, .3); [bell(ph(5) - .1 + k * .16, m, .14) for k, m in enumerate((60, 64, 67, 72))]; whoosh(ph(5, 1) + .25, .3)
coinS(ph(6) - .1, .25); [add(sfx, ph(6, 1) - .1 + k * .17, nz(.1, .025, 6), .35) for k in range(7)]
boom(ph(6, 2) - .1, .6); clank(ph(6, 2) + .1, .25); [bell(ph(6, 3) - .05 + k * .1, m, .18) for k, m in enumerate((57, 64, 69))]
