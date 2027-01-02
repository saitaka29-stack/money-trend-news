MUSIC = ([[0, 4, 7, 9], [5, 9, 12, 14], [2, 5, 9, 12], [7, 11, 14, 17]], [0, None, 2, 1, None, 3, 2, None], 60)
def sound():
    h = at(0, 2) + 1.1; s_don(.02, .6); s_slide(h - .02, 300, 1500, .25); s_ng(h + .15)
    s_page(at(1)); s_page(at(1, 1)); s_ok(at(1, 2)); s_page(at(2)); s_don(at(2, 2) + .02); s_laugh(at(2, 2) + .9, 6, .12)
    s_page(at(3)); s_page(at(3, 1) + .3); s_crack(at(3, 2)); s_tada(at(3, 2) + .5, .1)
    s_laugh(at(4) + .75, 4, .12); s_whoosh(at(4, 2) - .15, .6, .6); s_thud(at(4, 2) + .3); s_gaan(at(4, 3) - .05); s_don(at(4, 3) + .5)
    s_page(at(5)); s_shut(at(5) + .4); s_page(at(5, 1)); s_don(at(5, 1) + .48); s_page(at(5, 2)); s_slide(at(5, 3), 500, 900, .35)
    s_page(at(6)); s_pop(at(6) + .3); s_page(at(6, 1)); s_slide(at(6, 1) + .7, 700, 300, .5, .14); s_don(END - .75, .5)
