"""漫画風の登場人物と小物。どれも (置き場所, 体, 顔...) を返す"""
from toon import *
def pig():
    o = empty(); b = empty((0, 0, 0), o); ball(1.25, (0, 0, 1.45), WHT, b, (1.1, 1.05, .95), 40)
    for x in (-.62, .62):
        kit.cyl(.27, .6, (x, -.35, .32), WHT, b, .06); prism([(-.3, 0), (.3, 0), (0, .55)], .2, (x * 1.15, -.5, 2.38), WHT, b, .06).rotation_euler = (0, x * .5, 0)
    kit.cyl(.42, .34, (0, -1.36, 1.38), GRAY, b, .06, (math.pi / 2, 0, 0))
    for x in (-.15, .15): ball(.085, (x, -1.55, 1.4), FLAT, b, (.8, .4, 1.3), 14)
    return o, b, MFace(b, 0, -1.2, 1.78, 1.25, .42, False)
def hands(b, r=.27): return [ball(r, (0, 0, 0), WHT, b, (1, .9, 1)) for _ in (0, 1)]
def arms(h, a, b): h[0].location, h[1].location = a, b
class Tag:
    """値札。words を切り替えて見せる"""
    def __init__(s, words, w=2.3, size=.62):
        s.o = empty(); h = .52; prism([(-w / 2, -h), (w / 2, -h), (w / 2, h), (-w / 2, h), (-w / 2 - .5, 0)], .16, (0, 0, 0), GOLD, s.o, .02)
        ball(.1, (-w / 2 - .12, -.08, 0), PAPER, s.o, (1, .4, 1)); s.t = [text(x, size, (.05, -.1, 0), FLAT, s.o) for x in words]
    def show(s, k):
        for i, t in enumerate(s.t): t.scale = (1,) * 3 if i == k else (.0001,) * 3
def person(body=GRAY):
    """お客さん。丸い頭に前髪、色つきの服と両手"""
    o = empty(); b = empty((0, 0, 0), o); kit.cyl(.5, .95, (0, 0, .85), body, b, .16); box((.3, .1, .3), (0, -.5, 1.12), PAPER, b)
    ball(.66, (0, -.02, 1.92), WHT, b, seg=32); ball(.68, (0, .16, 2.12), DARK, b, (1.04, .95, .82), 32)
    for x in (-.36, -.12, .12, .36): prism([(-.17, 0), (0, -.34), (.17, 0)], .12, (x, -.5, 2.42), DARK, b, .02).rotation_euler = (-.45, 0, 0)
    for x in (-.66, .66): ball(.17, (x, -.2, .95), WHT, b, seg=18)
    ft = [box((.32, .5, .24), (x, -.1, .13), DARK, b) for x in (-.25, .25)]; return o, b, MFace(b, 0, -.68, 1.84, .95, .25), ft
def squash(b, h): b.location.z = max(0, h); s = max(0, -h); b.scale = (1 + s * .6, 1, 1 - s)
def bounce(t, w=1.0, a=.22): x = (t / w) % 1; return a * math.sin(math.pi * x / .72) if x < .72 else -.09 * math.sin(math.pi * (x - .72) / .28)
def put(o, x, y, z, k=1, rz=0, ry=0): o.location = (x, y, z); o.scale = (max(.0001, k),) * 3; o.rotation_euler = (0, ry, rz)
