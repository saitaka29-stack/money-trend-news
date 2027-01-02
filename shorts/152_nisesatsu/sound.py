MUSIC = ([[0, 3, 7, 10], [5, 8, 12, 15], [3, 7, 10, 14], [7, 11, 14, 17]], [0, None, 1, 2, None, 1, 3, None], 57)   # あやしい感じの短調
def sound():
    s_don(.02, .6); s_press(.5, 3, .4); s_ng(at(0, 1), .2); s_ok(at(0, 2) + .3)
    s_page(at(1)); [s_ok(at(1) + .5 + k * .25, .08) for k in range(2)]; s_don(at(1, 1) + .68, .6)
    s_page(at(2)); s_slide(at(2, 1), 250, 420, .5, .14); s_tada(at(2, 2), .1); s_don(at(2, 2) + .48)
    s_page(at(3)); s_pop(at(3) + .3); s_ok(at(3, 1)); s_press(at(3, 2) - .05, 6, .3)
    s_page(at(4)); s_ng(at(4) + .5); s_whoosh(at(4, 1) - .25, .3, .5); s_gaan(at(4, 2), .3); s_don(at(4, 2))
    s_page(at(5)); s_ok(at(5, 1)); s_don(at(5, 1) + .75, .6); s_clang(at(5, 2) + .08); s_don(at(5, 2) + .08)
    s_page(at(6)); s_ng(at(6) + .45); s_page(at(6, 1)); s_tada(at(6, 1) + .45); s_don(END - .75, .5)
