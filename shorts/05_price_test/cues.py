c2, c3, c4, c5, c6 = a(2, .6 if EN else .55), a(3, .5 if EN else .62), a(4, .62), a(5, .55 if EN else .52), a(6, .45 if EN else .5)
CUE = [("shock", .05, .13), ("pop", .25, 600), ("whoosh", S[1] - .05), ("roll", S[1] + .15, .5, .1), ("slam", a(1, .5)), *[("pop", S[2] + k * .12, 400 + 50 * k, .22) for k in range(5)], ("whoosh", c2), ("slam", c2 + .15, .8),
    ("slam", S[3], .5), *[("pop", S[3] + .62 * k, 420 + 90 * (k % 3), .22) for k in range(1, 5)], ("ding", S[3] + .5), ("ding", S[3] + .8), ("shock", S[3] + 1.1, .08), ("slam", c3, .5),
    ("whoosh", S[4]), ("ding", c4), ("pop", c4, 700), ("pop", S[5] + .1, 300), ("pop", S[5] + .4, 340), ("pop", S[5] + .7, 380), ("slam", c5, 1.), ("whoosh", S[6]), ("slam", c6, .5), ("tada", c6 + .4), ("page", END - .32)]
MUSIC = ([(60, 63, 67, 70), (56, 60, 63, 68), (58, 62, 65, 70), (55, 59, 62, 67)], [0, None, 2, 1, None, 3, 2, None], 2)
