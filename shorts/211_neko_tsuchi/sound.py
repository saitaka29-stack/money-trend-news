# 曲も効果音もすべて自作。はずむビートに、猫の「ニャ」を合わせる。金額が出る瞬間に落とす
exec(open(f"{V}/../manga/beat.py").read()); _ = None
LAST = ph(6, 1) - .08; BIG = ph(5, 2) - .06; SUCK = ph(4, 2) + .55; NO = ph(0, 1) + .35
def meow(t, f=620, d=.38, g=.17):
    n = int(d * R); u = np.arange(n) / n; q = f * (.82 + .5 * np.sin(np.pi * u ** .7)); p = 2 * np.pi * np.cumsum(q) / R; br = .4 + .6 * np.sin(np.pi * u)
    add(sfx, t, (np.sin(p) + .6 * br * np.sin(2 * p) + .45 * br * np.sin(3 * p) + .2 * br * np.sin(4 * p)) * np.sin(np.pi * u) ** .6, g)
def cluck(t, g=.18): [add(sfx, t + d, low(saw(f, l), 6) * env(len(saw(f, l)), .06), g) for d, f, l in ((0, 520, .09), (.11, 560, .09), (.24, 840, .22))]
beat(126, [36, 33, 29, 31], [[72, _, 76, _, 79, _, _, 76, _, 79, _, 84, _, _, 79, _], [72, _, 76, _, 81, _, _, 76, _, 81, _, 84, _, _, 81, _], [72, _, 77, _, 81, _, _, 77, _, 81, _, 84, _, 86, 84, _], [74, _, 79, _, 83, _, _, 79, _, 83, _, 86, _, 88, 86, _]], pluck, kicks=(0, 4, 8, 12), claps=(4, 12), drop=ph(1) - .13, lg=.3, swing=.18)
drop(0, .6); meow(.35, 700, .32, .12); cluck(ph(0, 1)); mute(NO - .05, NO + .35); boing(NO, 150, .4); cluck(NO + .25, .12); stampS(NO + .45, .8)
drop(ph(1) - .13, .7); [add(sfx, ph(1, 1) - .1 + k * .13, tone(2300 + 200 * (k % 2), .5, .16, BELLS), .16) for k in range(4)]; whoosh(ph(1, 1) - .1, .3)
stampS(ph(2) - .1, .6); meow(ph(2, 0, .5), 480, .5, .13)
[whoosh(ph(3) + k * .4, .25, .5) for k in range(3)]; [pop(ph(3, 1) - .07 + k * .056, 260 + 30 * (k % 6), .16) for k in range(20)]; stampS(ph(3, 1) + .9, .7); wah(ph(3, 1) + 1.0, (58, 57, 56), .09, .16)
rise(ph(4) + .47, .45, .18); ding(ph(4) + .47, .25); stampS(ph(4, 1) + .27, .9); quiet(SUCK, .3); drop(SUCK, .9); boing(SUCK + .02, 260, .3); shimmer(SUCK + .2, .08, 6)
[meow(ph(5) - .05 + k * .17, f, .28, .13) for k, f in enumerate((620, 760, 540, 900, 700)) if k in (0, 4)]; cheer(ph(5, 0, 1), .25, .15); drop(ph(5, 1) - .08, .8); rise(BIG, .35, .2)
[tick(BIG + k * .05, .15, 1100 + 45 * k) for k in range(30)]; quiet(BIG + 1.5, .22); drop(BIG + 1.5, 1.2); ching(BIG + 1.52, .35); coinS(BIG + 1.7, .2); coinS(BIG + 1.95, .2, 2500); cheer(BIG + 1.6, 1.6, .25)
wah(ph(6) - .05, (57, 55), .12, .22); quiet(LAST, .25); boom(LAST, .35); level(LAST, ph(6, 1, 1), .45); drop(ph(6, 1, 1) + .03, .9); ching(ph(6, 1, 1) + .05, .3); meow(LAST + 1.4, 820, .42, .2)
