def MUSIC(): return beat_bgm([0, 0, -4, -2], [(0, 7, .4), (.5, 7, .4), (1, 10, .4), (1.5, 7, .9), (3, 5, .4), (3.5, 3, .4), (4, 0, .9), (5.5, 3, .4), (6, 5, .4), (6.5, 7, 1.2)], lambda f, d: whistle(f * 2, d), 45, .10, drop=(8,))
def s_fue(t, d=.5, g=.34): add(sfx, t, whistle(2600, d, .012), g)       # 本当に2600ヘルツ
def sound():
    s_don(.0, .5); s_fue(.03, .5); s_tada(at(0, 1), .12); s_don(at(0, 1), .5)
    s_page(at(1)); s_page(at(1, 1)); s_pop(at(1, 1) + .25, 500); s_ok(at(1, 1) + .55); s_fue(at(1, 1) + 1.15, .3, .14)
    s_page(at(2)); s_fue(at(2) + .1, .7, .16); s_page(at(2, 1)); s_fue(at(2, 1) + .2, .3, .1); s_page(at(2, 2)); s_don(at(2, 2) + 1.0); s_ok(at(2, 2) + 1.1)
    s_page(at(3)); s_fue(at(3) + .55, .65, .26); s_page(at(3, 1)); s_pop(at(3, 1) + .2, 700); s_don(at(3, 2)); s_tada(at(3, 2) + .15, .12)
    s_page(at(4)); [s_pop(at(4, 1) + k * .3, 420 + 120 * (k % 2), .2) for k in range(5)]; s_don(at(4, 2)); s_gaan(at(4, 2))
    s_page(at(5)); s_page(at(5, 1)); [add(sfx, at(5, 1) + .2 + k * .14, tone(f, .12, .2, ((1, 1),)), .13) for k, f in enumerate((700, 900, 1100, 1300, 1500, 1700))]; s_ok(at(5, 1) + 1.3)
    s_page(at(6)); s_page(at(6, 1)); s_slide(at(6, 1) + .7, 2600, 700, .5, .12); s_ng(at(6, 2)); s_don(at(6, 2) + .05); s_don(END - .75, .5); s_fue(END - .7, .5, .3)
