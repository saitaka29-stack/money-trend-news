MUSIC = ([[0, 5, 7, 12], [0, 3, 7, 12], [3, 7, 10, 15], [5, 8, 12, 15]], [0, 2, None, 3, 2, None, 1, None], 62)   # 和風の音階
def sound():
    for t in (.05, .45, .85): s_whoosh(t, .5, .35)
    s_don(.02, .6); [s_ok(at(0, 2) + k * .22, .07) for k in range(4)]
    s_page(at(1)); s_pop(at(1, 1)); s_pop(at(1, 1) + .35, 520); s_don(at(1, 2) - .05)
    s_page(at(2)); s_run(at(2) + .2, at(3) - .3); s_slide(at(2, 2), 600, 260, .5, .14)
    s_page(at(3)); [s_pop(at(3, 1) + k * .22, 420 + 90 * k) for k in range(3)]; s_whoosh(at(3, 2) - .1, .8, .4); s_whoosh(at(3, 2) + .3, .6, .35)
    s_page(at(3, 3)); s_tada(at(3, 3) + .3, .1); [s_ok(at(3, 3) + 1.15 + k * .25, .1) for k in range(4)]
    s_whoosh(at(4, 1) - .4, .35, .5); s_don(at(4, 2) + .48, .3); s_pop(at(4, 2) + .95, 600)
    s_ng(at(5)); s_don(at(5) + .05, .5); s_page(at(5, 1)); [s_tick(at(5, 1) + .3 + k * .2, .16) for k in range(6)]
    s_page(at(6)); s_page(at(6, 1)); [s_ok(at(6, 1) + k * .09, .05) for k in range(8)]; s_slide(at(6, 1) + .8, 700, 250, .45, .12); s_don(END - .75, .5)
