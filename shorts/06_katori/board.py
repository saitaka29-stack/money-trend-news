"""絵コンテ：ページとコマの割り付け（3Dと2Dの両方から読む）"""
def board(T, lang):
    S, D, END = T["start"], T["dur"], T["end"]; ja = lang == "ja"; at = lambda i, a, b: S[i] + D[i] * (a if ja else b)
    c = dict(hit=.42, q=at(0, .26, .30), coil=at(0, .52, .56), burn=at(1, .40, .48), swarm=at(1, .62, .66), snap=at(2, .46, .44), fall=at(2, .62, .62),
             snake=at(3, .43, .60), curl=S[4] + .05, done=at(4, .36, .42), push=at(4, .62, .66), clock=at(5, .52, .56), flee=at(5, .60, .64), change=at(6, .24, .30), sleep=at(6, .49, .50), morn=at(6, .80, .80), loop=END - .5)
    full = (0, 0, 1080, 1920); P = lambda n, at, box, poly, d: dict(name=n, at=at, box=box, poly=poly, dir=d)
    F = lambda n, at, d=(0, 0): P(n, at, full, [(22, 22), (1058, 22), (1058, 1898), (22, 1898)], d)
    lo = lambda n, at, d, y=880: P(n, at, (0, y - 20, 1080, 1920), [(22, y + 110), (1058, y), (1058, 1898), (22, 1898)], d)
    e = [S[i] - .16 for i in range(1, 7)]
    pages = [dict(start=0, end=e[0], panels=[F("stick", 0), lo("coilp", c["coil"], (0, 1), 960)]),
        dict(start=e[0], end=e[1], panels=[F("burn", e[0], (1, 0)), lo("swarm", c["swarm"], (-1, 0))]),
        dict(start=e[1], end=e[2], panels=[F("snap", e[1], (-1, 0)), lo("fall", c["fall"], (1, 0))]),
        dict(start=e[2], end=e[3], panels=[F("wife", e[2], (0, -1)), lo("snake", c["snake"], (0, 1))]),
        dict(start=e[3], end=e[4], panels=[F("curl", e[3])]),
        dict(start=e[4], end=e[5], panels=[F("hours", e[4], (1, 0)), lo("flee", c["flee"], (0, 1), 960)]),
        dict(start=e[5], end=c["sleep"], panels=[F("change", e[5], (-1, 0))]),
        dict(start=c["sleep"], end=c["loop"], panels=[F("sleep", c["sleep"])]),
        dict(start=c["loop"], end=END, panels=[F("loop", c["loop"])])]
    return pages, c
