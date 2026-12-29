"""絵コンテ：ページとコマの割り付け（3Dと2Dの両方から読む）"""
def board(T, lang):
    S, D, END = T["start"], T["dur"], T["end"]; ja = lang == "ja"; at = lambda i, a, b: S[i] + D[i] * (a if ja else b)
    c = dict(hit=.40, two=at(0, .22, .42), why=at(0, .52, .66), tryon=at(2, .56, .62), idea=at(3, .42, .36), plug=at(4, .16, .22), talk=at(4, .46, .48),
             one=at(5, .16, .30), out=at(5, .40, .56), see=at(6, .20, .26), day=at(6, .52, .53), loop=END - .5)
    full = (0, 0, 1080, 1920); P = lambda n, at, box, poly, d: dict(name=n, at=at, box=box, poly=poly, dir=d)
    F = lambda n, at, d=(0, 0): P(n, at, full, [(22, 22), (1058, 22), (1058, 1898), (22, 1898)], d)
    lo = lambda n, at, d, y=880: P(n, at, (0, y - 20, 1080, 1920), [(22, y + 110), (1058, y), (1058, 1898), (22, 1898)], d)
    e = [S[i] - .16 for i in range(1, 7)]
    pages = [dict(start=0, end=e[0], panels=[F("holes", 0), lo("why", c["why"], (0, 1), 1000)]),
        dict(start=e[0], end=e[1], panels=[F("home", e[0], (1, 0))]),
        dict(start=e[1], end=e[2], panels=[F("carry", e[1], (-1, 0)), lo("tryon", c["tryon"], (1, 0))]),
        dict(start=e[2], end=e[3], panels=[F("alone", e[2], (0, -1)), lo("idea", c["idea"], (0, 1))]),
        dict(start=e[3], end=e[4], panels=[F("plug", e[3]), lo("talk", c["talk"], (-1, 0), 960)]),
        dict(start=e[4], end=e[5], panels=[F("onej", e[4], (1, 0)), lo("out", c["out"], (0, 1), 800)]),
        dict(start=e[5], end=c["day"], panels=[F("see", e[5], (-1, 0))]),
        dict(start=c["day"], end=c["loop"], panels=[F("day", c["day"])]),
        dict(start=c["loop"], end=END, panels=[F("loop", c["loop"])])]
    return pages, c
