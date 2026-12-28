"""コマ割り（05 自分で組み立てた箱）。書き方は 04_price49/pages.py と同じ"""
THEME = ("#59D8F7", "#23AEDD", "#E9FAFF")
def make(T):
    S, D, END, w = T["start"], T["dur"], T["end"], T["words"]
    X, Y = 1080, 1920; FULL = [(0, 0), (X, 0), (X, Y), (0, Y)]; m, g = 22, 11
    def P(shot, poly, bg, at, slam="pop"):
        xs, ys = [p[0] for p in poly], [p[1] for p in poly]
        return dict(shot=shot, poly=poly, bg=bg, at=at, slam=slam, box=(min(xs), min(ys), max(xs), max(ys)))
    def split(l, r):
        return [(m, m), (X - m, m), (X - m, r - g), (m, l - g)], [(m, l + g), (X - m, r + g), (X - m, Y - m), (m, Y - m)]
    k = dict(c0=S[0] + D[0] * w["l0"], p1=S[1] - .12, p2=S[2] - .12, p2b=S[2] + D[2] * w["l2"], p3=S[3] - .12, roll=S[3] + D[3] + .1, hush=S[4] - .42, p4=S[4] - .02,
             win=S[4] + D[4] * w["l4"], p5=S[5] - .12, p5b=S[5] + D[5] * w["l5"], p6=S[6] - .12, shine=S[6] + D[6] * w["l6"], loop=END - .6)
    a, b, c = split(930, 1010), split(1040, 960), split(900, 980)
    def pages(t):
        if t < k["c0"]: return [P("hook", FULL, "focusY", -9)]
        if t < k["p1"]: return [P("love", a[0], "sun", k["c0"]), P("meh", a[1], "tone", k["c0"] + .16, "side")]
        if t < k["p2"]: return [P("lab", FULL, "sunB", -9)]
        if t < k["p3"]: return [P("build", b[0], "focusY", k["p2"])] + ([P("look", b[1], "tone", k["p2b"], "side")] if t >= k["p2b"] else [])
        if t < k["roll"]: return [P("ask", FULL, "tone", -9)]
        if t < k["hush"]: return [P("ask", FULL, "focus", -9)]
        if t < k["p4"]: return [P("hush", FULL, "black", -9)]
        if t < k["p5"]: return [P("result", FULL, "tone" if t < k["win"] else "sun", -9)]
        if t < k["p6"]: return [P("last", c[0], "focus", k["p5"])] + ([P("hug", c[1], "sunB", k["p5b"], "side")] if t >= k["p5b"] else [])
        if t < k["shine"]: return [P("lift", FULL, "focusY", -9)]
        if t < k["loop"]: return [P("shine", FULL, "sun", -9)]
        return [P("hook", FULL, "focusY", -9)]
    return pages, k
