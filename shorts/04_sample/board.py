"""絵コンテ：ページとコマの割り付け（3Dと2Dの両方から読む）。box=(左,上,右,下) poly=コマの形"""
def board(T, lang):
    S, D, END = T["start"], T["dur"], T["end"]; ja = lang == "ja"
    c = dict(bite=.38, price=S[0] + (.72 if ja else 1.15), no=S[0] + (2.3 if ja else 3.05),
             name=S[1] + (1.95 if ja else .12), q=S[2] + .02, coin=S[2] + (1.0 if ja else .75),
             p1=S[3], p2=S[3] + (.58 if ja else .92), p3=S[3] + (1.22 if ja else 1.72), gl=S[3] + D[3] * (.62 if ja else .72),
             point=S[4] + (1.15 if ja else 1.85), punch=S[5] + D[5] * (.73 if ja else .45), door=S[5] + D[5] * (.86 if ja else .74),
             stamp=S[6] + (1.42 if ja else 1.08), sell=S[6] + (2.55 if ja else 1.95), loop=END - .55)
    full = (0, 0, 1080, 1920); P = lambda n, at, box, poly, d: dict(name=n, at=at, box=box, poly=poly, dir=d)
    F = lambda n, at, d=(0, 0): P(n, at, full, [(22, 22), (1058, 22), (1058, 1898), (22, 1898)], d)
    e = [S[i] - .16 for i in range(1, 7)]
    pages = [dict(start=0, end=e[0], panels=[F("bite", 0), P("smug", c["no"] - .08, (0, 860, 1080, 1920), [(22, 1010), (1058, 880), (1058, 1898), (22, 1898)], (0, 1))]),
        dict(start=e[0], end=e[1], panels=[F("shop", e[0])]),
        dict(start=e[1], end=e[2], panels=[F("why", e[1], (-1, 0)), P("coin", c["coin"], (0, 840, 1080, 1920), [(22, 1008), (1058, 853), (1058, 1898), (22, 1898)], (1, 0))]),
        dict(start=e[2], end=e[3], panels=[P("size", e[2], (0, 0, 1080, 560), [(22, 22), (1058, 22), (1058, 470), (22, 540)], (-1, 0)), P("top", c["p2"], (0, 470, 1080, 1040), [(22, 563), (1058, 493), (1058, 950), (22, 1020)], (1, 0)), P("shine", c["p3"], (0, 950, 1080, 1920), [(22, 1043), (1058, 973), (1058, 1898), (22, 1898)], (0, 1))]),
        dict(start=e[3], end=e[4], panels=[F("menu", e[3], (-1, 0)), P("point", c["point"], (0, 810, 1080, 1920), [(22, 823), (1058, 953), (1058, 1898), (22, 1898)], (1, 0))]),
        dict(start=e[4], end=e[5], panels=[F("worry", e[4])]),
        dict(start=e[5], end=c["loop"], panels=[F("paper", e[5], (-1, 0)), P("sell", c["sell"], (0, 620, 1080, 1920), [(22, 780), (1058, 645), (1058, 1898), (22, 1898)], (0, 1))]),
        dict(start=c["loop"], end=END, panels=[F("loop", c["loop"])])]
    return pages, c
