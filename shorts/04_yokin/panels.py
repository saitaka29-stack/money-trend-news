"""コマ割り。3D（scene.py）と2D（direct.py）の両方が読む。bpyは使わない"""
import json, math, sys
_W = sys.argv[1] if sys.argv[0].endswith("scene.py") else sys.argv[2]
T = json.load(open(f"{_W}/timeline.json")); S, D, END = T["start"], T["dur"], T["end"]
at = lambda i, a: S[i] + D[i] * a
# 切り替えの時刻（声に合わせる）
ASK = at(0, .66); P2 = S[1] - .12; UP = at(1, .55); P3 = S[2] - .12; NEW = at(2, .38); OLD = at(2, .62); P4 = S[3] - .12
HOU = at(3, .47); COM = at(3, .72); P5 = S[4] - .12; GAP = at(4, .6); P6 = S[5] - .12; P7 = S[6] - .12; EQ = at(6, .52); LOOP = END - .34
M = 26; R_ = 1080 - M; B_ = 1920 - M
def q(a, b, c, d, sl=0, sr=0): return [(a, b), (c, b + sl), (c, d + sr), (a, d)]
def bbox_(p): xs, ys = zip(*p); return (min(xs), min(ys), max(xs), max(ys))
def cam(x, z, dist, h=.3, side=0, push=0, t0=0, cz=None):
    """x,z=見る所、dist=距離、h=カメラの高さの差、push=1秒に寄る量"""
    def f(t):
        d = dist - push * max(0, t - t0); return ((x, 0, z), (x + side, -d, z + h))
    return f
FULL = q(M, M, R_, B_)
def P(id, poly, t0, bg, cam=None, frm=(0, 0), c=(.5, .5), col="W"): return dict(id=id, poly=poly, box=bbox_(poly), t0=t0, bg=bg, cam=cam, frm=frm, c=c, col=col)
PIG, BOJ, TRI, FLOW, GRAPH, MAG, DUO = 0, 60, 120, 180, 240, 300, 360     # 場面ごとの置き場所(x)
def panels(t):
    if t >= LOOP: return [P("pig", FULL, 0, "focus", cam(PIG, 1.75, 13.6, .8), c=(.5, .52))]
    if t < P2:
        L = [P("pig", FULL, 0, "focus", cam(PIG, 1.75, 13.6, .8, push=.25), c=(.5, .52))]
        if t >= ASK: L.append(P("ask", q(M, 1090, R_, B_, -150, 0), ASK, "tone", cam(TRI, 1.1, 9.5, .4), (1100, 0), col="Y"))
        return L
    if t < P3: return [P("boj", q(M, M, R_, 1130, 0, 130), P2, "burst", cam(BOJ, 2.55, 12.6, -.9, push=.25, t0=P2), (0, -1200), (.5, .55)), P("rate", q(M, 1156, R_, B_, 130, 0), P2 + .05, "tone", None, (0, 900))]
    if t < OLD:
        w = (R_ - M - 40) / 3; L = []
        for i in range(3):
            x = M + i * (w + 20); L.append(P(f"b{i}", q(x, M, x + w, 1080, 0, 0), P3 + i * .16, ("tone", "speed", "tone")[i], cam(TRI + 20 * i, 1.75, 9.4, .3), (0, -1100 if i % 2 == 0 else 1900), col="YWY"[i]))
        return L + [P("rate", q(M, 1106, R_, B_, 0, 0), P3 + .08, "focus", None, (0, 900), (.5, .4))]
    if t < P4: return [P("old", FULL, OLD, "burst", cam(TRI, 1.75, 12.5, -1.0, push=.6, t0=OLD), (0, 0), (.5, .5))]
    if t < P5:
        if t < HOU: return [P("in0", FULL, P4, "tone", cam(FLOW, 1.2, 14.4, .4, push=.4, t0=P4), (-1100, 0))]
        L = [P("in", q(M, M, R_, 640, 0, 90), P4, "tone", cam(FLOW, 1.0, 14, .4))]     # 下のコマは、次のコマが重なるまで下まで見せる
        L.append(P("hou" if t >= COM else "hou0", q(M, 666, R_, 1210 if t >= COM else B_, 90, -90 if t >= COM else 0), HOU, "speed", cam(FLOW + 20, 1.25, 13.4, .3) if t >= COM else cam(FLOW + 20, 1.1, 12, .3), (1100, 0), col="Y"))
        if t >= COM: L.append(P("com", q(M, 1236, R_, B_, -90, 0), COM, "tone", cam(FLOW + 40, .3, 13.4, .3), (-1100, 0)))
        return L
    if t < P6: return [P("gap", FULL, P5, "tone", cam(GRAPH, 1.75, 13.6, 1.0, push=.3, t0=P5), (0, 1900), col="W")]
    if t < P7: return [P("mag", FULL, P6, "focus", cam(MAG, 1.75, 13.8, .4, push=.4, t0=P6), (0, 0), (.5, .56), col="Y")]
    return [P("duo", FULL, P7, "burst", cam(DUO, 1.5, 17.2, .6, push=.3, t0=P7), (0, 0), (.5, .55))]
