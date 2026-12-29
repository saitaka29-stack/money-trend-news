"""絵コンテ：ページとコマの割り付け（3Dと2Dの両方から読む）"""
def board(T, lang):
    S, D, END = T["start"], T["dur"], T["end"]; ja = lang == "ja"; at = lambda i, a, b: S[i] + D[i] * (a if ja else b)
    c = dict(hit=.42, q=at(0, .30, .62), boy=at(0, .47, .80), limit=at(1, .22, .50), one=at(2, .52, .42), tired=S[3] + .12, ran=S[4] + .1, run=at(4, .50, .60), zero=S[5] - .34,
             keep=at(5, .36, .27), thrill=at(5, .56, .52), flip=at(6, .30, .40), last=at(6, .52, .58), loop=END - .5)
    full = (0, 0, 1080, 1920); P = lambda n, at, box, poly, d: dict(name=n, at=at, box=box, poly=poly, dir=d)
    F = lambda n, at, d=(0, 0): P(n, at, full, [(22, 22), (1058, 22), (1058, 1898), (22, 1898)], d)
    lo = lambda n, at, d, y=880: P(n, at, (0, y - 20, 1080, 1920), [(22, y + 110), (1058, y), (1058, 1898), (22, 1898)], d)
    e = [S[i] - .16 for i in range(1, 7)]
    pages = [dict(start=0, end=e[0], panels=[F("rush", 0), lo("boy", c["boy"], (0, 1), 960)]),
        dict(start=e[0], end=e[1], panels=[F("cab", e[0], (1, 0))]),
        dict(start=e[1], end=e[2], panels=[F("one", e[1], (0, -1))]),
        dict(start=e[2], end=e[3], panels=[F("many", e[2]), lo("tired", c["tired"], (1, 0))]),
        dict(start=e[3], end=c["zero"], panels=[F("few", e[3]), lo("run", c["ran"], (-1, 0))]),
        dict(start=c["zero"], end=c["zero"] + .18, panels=[F("solo", c["zero"])]),
        dict(start=c["zero"] + .18, end=e[5], panels=[F("maker", c["zero"] + .18, (-1, 0)), lo("thrill", c["thrill"], (0, 1))]),
        dict(start=e[5], end=c["last"], panels=[F("weak", e[5], (1, 0))]),
        dict(start=c["last"], end=c["loop"], panels=[F("last", c["last"])]),
        dict(start=c["loop"], end=END, panels=[F("loop", c["loop"])])]
    return pages, c
def alive(t, T, c):
    """残っている敵の数（55→1）"""
    a, z = T["start"][4] - .1, c["zero"] - .25; x = max(0, min(1, (t - a) / (z - a))); return max(1, round(55 * (1 - x) ** 1.7))
