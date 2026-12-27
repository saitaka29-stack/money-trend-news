"""コマ割りの部品。panels.py から使う（bpyは使わない）"""
import json, sys
_W = sys.argv[1] if sys.argv[0].endswith("scene.py") else sys.argv[2]
T = json.load(open(f"{_W}/timeline.json")); S, D, END = T["start"], T["dur"], T["end"]
def at(i, a): return S[i] + D[i] * a
M = 26; R_ = 1080 - M; B_ = 1920 - M; LOOP = END - .34     # LOOPから最初の絵に戻る
def q(a, b, c, d, sl=0, sr=0): return [(a, b), (c, b + sl), (c, d + sr), (a, d)]
def bbox_(p): xs, ys = zip(*p); return (min(xs), min(ys), max(xs), max(ys))
FULL = q(M, M, R_, B_)
def view(x, z, dist, h=.3, push=0, t0=0):
    """x,z=見る所、dist=距離（見える幅=距離×0.48）、h=カメラの高さの差、push=1秒に寄る量"""
    return lambda t: ((x, 0, z), (x, -(dist - push * max(0, t - t0)), z + h))
def P(id, poly, t0, bg, cam=None, frm=(0, 0), c=(.5, .5), col="W"): return dict(id=id, poly=poly, box=bbox_(poly), t0=t0, bg=bg, cam=cam, frm=frm, c=c, col=col)
