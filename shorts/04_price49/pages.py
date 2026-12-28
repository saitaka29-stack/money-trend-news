"""コマ割り。scene.py（3D）と manga_overlay.py（紙面）の両方から使う。
返り値: {box: 紙面上の四角, poly: 切り抜く形, shot: 3Dの場面, bg: 背景, at: 登場時刻}"""
def make(T):
    S, D, END, w = T["start"], T["dur"], T["end"], T["words"]
    X, Y = 1080, 1920; FULL = [(0, 0), (X, 0), (X, Y), (0, Y)]
    def P(shot, poly, bg, at, slam="pop"):
        xs, ys = [p[0] for p in poly], [p[1] for p in poly]
        return dict(shot=shot, poly=poly, bg=bg, at=at, slam=slam, box=(max(0, min(xs)), max(0, min(ys)), min(X, max(xs)), min(Y, max(ys))))
    m, g = 22, 11
    def split(ys):
        """斜めの線で横に割る。ys=[(左の高さ, 右の高さ), ...]"""
        e = [(m, m)] + ys + [(Y - m, Y - m)]; n = len(e) - 1
        return [[(m, e[i][0] + (g if i else 0)), (X - m, e[i][1] + (g if i else 0)), (X - m, e[i + 1][1] - (g if i < n - 1 else 0)), (m, e[i + 1][0] - (g if i < n - 1 else 0))] for i in range(n)]
    k = {}
    k["c0"] = S[0] + D[0] * w["l0"]; k["p1"] = S[1] - .12; k["p1b"] = S[1] + D[1] * w["l1"]
    k["p2"] = [S[2] + v for v in w["l2"]]; k["p2"][0] -= .06
    k["p3"] = S[3] - .15; k["p3b"] = S[3] + D[3] * .33; k["hush"] = S[3] + D[3] + .12
    k["p4"] = S[4] - .02; k["win"] = S[4] + D[4] * w["l4"]; k["p5"] = S[5] - .12; k["p5b"] = S[5] + D[5] * w["l5"]
    k["p6"] = S[6] - .12; k["wall"] = S[6] + D[6] * w["l6"]; k["loop"] = END - .62
    a2, a3, b2 = split([(1010, 930)]), split([(690, 610), (1230, 1310)]), split([(1000, 1100)])
    def pages(t):
        if t < k["c0"]: return [P("hook", FULL, "focusY", -9)]
        if t < k["p1"]: return [P("smug", a2[0], "focusY", k["c0"]), P("gaan", a2[1], "gaan", k["c0"] + .14)]
        if t < k["p2"][0]:
            r = [P("book", a2[0], "tone", k["p1"])]
            return r + ([P("three", a2[1], "focus", k["p1b"])] if t >= k["p1b"] else [])
        if t < k["p3"]: return [P(s, a3[i], b, k["p2"][i], "side") for i, (s, b) in enumerate((("c44", "tone"), ("c49", "focusY"), ("c54", "tone"))) if t >= k["p2"][i]]
        if t < k["hush"]:
            r = [P("front", b2[0], "focus", k["p3"])]
            return r + ([P("side", b2[1], "speed", k["p3b"], "side")] if t >= k["p3b"] else [])
        if t < k["p4"]: return [P("eye", FULL, "black", -9)]
        if t < k["win"]: return [P("dash", FULL, "focusR", -9)]
        if t < k["p5"]: return [P("win", FULL, "sun", -9)]
        if t < k["p6"]:
            r = [P("gaze", a2[0], "tone", k["p5"])]
            return r + ([P("nine", a2[1], "focusY", k["p5b"])] if t >= k["p5b"] else [])
        if t < k["wall"]: return [P("pick", FULL, "tone", -9)]
        if t < k["loop"]: return [P("wall", FULL, "sunB", -9)]
        return [P("hook", FULL, "focusY", -9)]
    return pages, k
