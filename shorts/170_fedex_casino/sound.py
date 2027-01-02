# 効果音の時刻（scene.js の動きに合わせる）。曲はすべて自作。カウベルのきいた重いビート
exec(open(f"{V}/../manga/beat.py").read()); _ = None
beat(126, [29, 29, 25, 27], [[65, _, _, 65, _, _, 68, _, 72, _, 70, _, 68, _, _, _], [65, _, _, 65, _, _, 68, _, 63, _, _, 65, _, _, 60, _], [61, _, _, 61, _, _, 65, _, 68, _, 67, _, 65, _, _, _], [63, _, _, 63, _, _, 67, _, 70, _, 68, _, 67, _, 63, _]], cow, drop=ph(0, 2) - .1, lg=.2)
drop(0, .7); ching(ph(0, 1) - .05); rise(ph(0, 2) - .1, .5); quiet(ph(0, 2) - .1, .25); drop(ph(0, 2) - .1); stampS(ph(0, 3) - .05, .8)
whoosh(ph(1) - .13, .6, .9); slide(ph(1) + .1); pop(ph(1, 1)); whoosh(ph(1, 1) + .4, .35, 1.)
stampS(ph(2, 0, .35) + .12, 1.); wah(ph(2, 0, .35) + .3, (55, 54, 53), .1, .13); slide(ph(2, 1) - .1); slide(ph(2, 1) + .02); quiet(ph(2, 2), .22); stampS(ph(2, 2), 1.)
bell(ph(3), 53, .35); shimmer(ph(3) + .05, .07, 7); slide(ph(3, 1) - .1); slide(ph(3, 1)); [heart(ph(3, 1) + d, .8) for d in (.3, .75, 1.2)]
mute(ph(4) - .3, ph(4, 1) - .02); [tick(ph(4) + k * .12, .2 + .05 * k, 1100) for k in range(4)]; whoosh(ph(4, 1) - .2, .4, .18); drop(ph(4, 1) - .02, 1.1); [ching(ph(4, 1) + .1 + k * .28, .28) for k in range(4)]; [tick(ph(4, 1) + .1 + k * .05, .1, 2400 + 60 * k) for k in range(16)]
whoosh(ph(4, 2) - .15, .6, .8); pop(ph(4, 2) + .1, 500); scratch(ph(4, 3) - .1, .3); pop(ph(4, 3) + .15, 320)
mute(ph(5) - .12, ph(5, 1)); scratch(ph(5) - .12, .5); stampS(ph(5, 1), 1.); slide(ph(5, 2) - .1); quiet(ph(5, 3), .2); stampS(ph(5, 3), 1.1); wah(ph(5, 3) + .15, (53, 52, 51), .1, .14)
slide(ph(6) - .13); slide(ph(6)); pop(ph(6, 1)); stampS(ph(6, 1) + .3, .6); quiet(ph(6, 2), .25); drop(ph(6, 2) - .02, 1.1); stampS(ph(6, 2) + .13, .9)
