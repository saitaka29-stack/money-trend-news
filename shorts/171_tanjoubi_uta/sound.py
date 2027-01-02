# メロディーは1893年の曲。日本では2007年に保護期間が終わったとされる。歌詞は使わない
HB = [(0, 0, .7), (.75, 0, .25), (1, 2, 1), (2, 0, 1), (3, 5, 1), (4, 4, 2)]; HB2 = [(0, 0, .7), (.75, 0, .25), (1, 12, 1), (2, 9, 1), (3, 5, 1), (4, 4, 1), (5, 2, 1)]
box_ = lambda f, d: tone(f, max(.5, d * 1.6), .28, BELL)
def melody(t, m, b, g=.3):
    for k, n, d in m: add(sfx, t + k * b, tone(523.25 * 2 ** (n / 12), .9, .28, BELL), g); add(sfx, t + k * b, tone(261.6 * 2 ** (n / 12), .5, .15, MAR), g * .6)
def s_reji(t, g=.3): s_tick(t, .3); add(sfx, t + .05, tone(2093, 1.1, .3, BELL), g); add(sfx, t + .08, tone(2637, 1.1, .3, BELL), g * .7)
def s_rip(t, g=.45): add(sfx, t, noise(.45, .2, 2) * (1 + .7 * np.sign(np.sin(np.arange(int(.45 * R)) * 60 * 2 * np.pi / R))), g * .5)
def MUSIC(): return beat_bgm([0, 0, 5, 7, 0, 5, 7, 0], [(0, 7, .4), (.5, 4, .4), (1, 7, .4), (1.5, 12, .5), (2.5, 9, .4), (3, 7, .6), (4, 4, .4), (4.5, 7, .4), (5, 9, .4), (5.5, 7, .6), (6.5, 2, .4), (7, 4, .8)], box_, 48, .09, drop=(0, 9))
def sound():
    melody(.02, HB[:5], .26, .3); s_rip(1.0 - .02, .5); s_don(.98, .7)
    s_page(at(0, 1)); s_page(at(0, 2)); s_reji(at(0, 2) + 1.1)
    s_page(at(1)); s_don(at(1) + .5, .5); s_page(at(1, 1)); [s_ok(at(1, 1) + .2 + k * .2, .08) for k in range(5)]
    s_whoosh(at(2) - .1); [s_ok(at(2, 1) + k * .1, .06) for k in range(9)]; s_don(at(2, 1) + .55); s_reji(at(2, 1) + .6, .22)
    s_page(at(3)); s_pop(at(3, 1)); s_page(at(3, 2)); s_don(at(3, 2)); s_ng(at(3, 3), .22)
    s_page(at(4)); s_tada(at(4) + .4, .1); s_page(at(4, 1)); s_thud(at(4, 1) + .3, .9); s_thud(at(4, 1) + .55, .9); s_don(at(4, 2) + .3); s_rip(at(4, 2) + .3)
    s_page(at(5)); s_gaan(at(5)); s_whoosh(at(5, 1)); [s_ok(at(5, 1) + .1 + k * .12, .07) for k in range(8)]; s_don(at(5, 1) + .5)
    s_page(at(6)); [s_tick(at(6) + .2 + k * .25, .25) for k in range(4)]; s_page(at(6, 1)); s_don(at(6, 2) + .05); s_rip(at(6, 2) + .3); melody(END - .72, HB[:3], .24, .28)
