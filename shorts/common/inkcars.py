"""漫画エンジンの追加部品：車（上から・正面）、道路、時計、標識、書類、パソコン、車の音。scene.py の先頭で exec して使う"""
import inksound as _s
_A, _dec, _nz, _band, _cat, _rev, _R = _s.A, _s.dec, _s.nz, _s.band, _s.cat, _s.rev, _s.R
def _honk(f=415, d=.16): t = _A(d); return _band(sum(_s.sq(f * k, t) * a for k, a in ((1, 1), (1.26, .8))), 250, 3200) * np.minimum(1, t / .008) * np.minimum(1, (d - t) / .03) * .42
def _skid(d=.75): t = _A(d); f = 1250 - 420 * (t / d) ** 1.5 + 45 * np.sin(2 * pi * 31 * t); return (np.tanh(2.5 * np.sin(2 * pi * np.cumsum(f) / _R)) * .3 + _band(_nz(d), 1200, 5200) * .5) * np.minimum(1, t / .02) * np.minimum(1, (d - t) / .12)
_s.S.update(honk=_honk, honk2=lambda: _cat((0, _honk()), (.2, _honk()), (.4, _honk(415, .42))), hi=lambda: _honk(554, .13), skid=_skid,
    crash=lambda: _rev(_cat((0, _s.boom_(48, 1.3, .35)), (0, _dec(_band(_nz(.9), 400, 9000), .16) * 1.1), (.05, _dec(sum(np.sin(2 * pi * f * _A(.9)) for f in (930, 1510, 2380, 3710)), .12) * .3)), 1.2, .35),
    clock=lambda: _rev(_cat((0, _dec(_band(_nz(.05), 2200, 9000), .006) * 1.6), (0, _dec(np.sin(2 * pi * 1900 * _A(.1)), .012) * .6)), .7, .35),
    flap=lambda: _dec(_band(_nz(.16), 700, 7000), .035, .006) * 1.3, thud=lambda: _cat((0, _s.boom_(72, .4, .09) * .8), (0, _dec(_band(_nz(.2), 400, 5000), .04))),
    tune=lambda: _rev(_cat(*[(a, _dec(sum(np.sin(2 * pi * 440 * 2 ** ((m - 69) / 12) * h * _A(.5)) / h for h in (1, 2, 3)), .17) * .4) for a, m in ((0, 72), (.17, 76), (.34, 79), (.51, 84), (.76, 81), (.93, 84))]), .8, .3),
    beep=lambda: _dec(np.sin(2 * pi * 1320 * _A(.16)), .09) * .5, error=lambda: _cat((0, _band(_s.sq(196, _A(.15)), 100, 2500) * .4), (.2, _band(_s.sq(147, _A(.32)), 100, 2500) * .4)))
def cartop(c, x, y, k=1, r=0, col=RE, e="normal", t=0):
    """上から見た車。上向きが前"""
    with at(c, x, y, k, r):
        for a in (-1, 1):
            for b in (-92, 88): ink(c, box(a * 78 - 14, b - 30, 28, 60, 8), BK, 4)
        ink(c, svg("M-70,-120 Q-66,-168 0,-172 Q66,-168 70,-120 L76,120 Q72,164 0,166 Q-72,164 -76,120 Z"), col, 9, (-18, 0)); ink(c, svg("M-58,-62 Q0,-92 58,-62 L50,64 L-50,64 Z"), WH, 7); ink(c, svg("M-46,84 L46,84 L54,112 Q0,126 -54,112 Z"), 0xFFCFE9FF, 6)
        for a in (-1, 1): ink(c, oval(a * 48, -148, 15, 11), YE, 5)
        with at(c, 0, 4, .62): eyes(c, e, 0, t)
def carfront(c, x, y, k=1, r=0, col=RE, e="normal", m="smile", t=0, plate=None, pk=1):
    """正面の車（ライト＝目）。plate=ナンバーの文字"""
    with at(c, x, y, k, r):
        for a in (-1, 1): ink(c, box(a * 150 - 34, 90, 68, 92, 14), BK, 6)
        ink(c, svg("M-150,-40 L-112,-170 Q0,-196 112,-170 L150,-40 Z"), col, 10); ink(c, svg("M-122,-46 L-94,-148 Q0,-170 94,-148 L122,-46 Z"), 0xFFCFE9FF, 8); line(c, [(-70, -66), (-34, -140)], 9, WH); line(c, [(-40, -66), (-14, -124)], 7, WH)
        ink(c, svg("M-196,20 Q-190,-50 -140,-54 L140,-54 Q190,-50 196,20 L192,130 Q0,156 -192,130 Z"), col, 11, (-30, -14))
        with at(c, 0, 14, 1.12): 
            for a in (-1, 1): ink(c, oval(a * 112, 0, 40, 40), WH, 7)
            [c.drawCircle(a * 112 + (3 * sin(t * 40) if e == "shock" else 0), 0, 9 if e == "shock" else 22, P(BK)) for a in (-1, 1)]; e != "shock" and [c.drawCircle(a * 112 - 7, -9, 8, P(WH)) for a in (-1, 1)]
            e == "shock" and [line(c, [(a * 78, -50), (a * 146, -40 if a else 0)], 9) for a in (-1, 1)]
        if plate is not None:
            with at(c, 0, 88, pk): ink(c, box(-104, -38, 208, 76, 10), WH, 7); text(c, plate, 0, 2, 54, BK)
        else: 
            with at(c, 0, 24, .9): mouth(c, m, 0, t)
def topcity(c, t, v=0.):
    """道の外側の屋根と木"""
    c.drawColor(0xFFDDF0CF)
    for s in (0, 1):
        for i in range(6):
            y = (i * 420 + t * v + s * 190) % 2520 - 300; x = 30 if s == 0 else 870; ink(c, box(x - 60, y, 220, 230, 6), [WH, GY, 0xFFFFC9A0][(i + s) % 3], 8, (-34, 0)); line(c, [(x - 60, y + 115), (x + 160, y + 115)], 6); g = blob([(x + 50 + 52 * cos(q), y + 320 + 52 * sin(q) * (1 if int(q * 3) % 2 else .8)) for q in np.arange(0, 6.2, .7)]); ink(c, g, 0xFF6CC46A, 7)
COLS = [RE, YE, TE, OR, 0xFF4C98F0, WH]
def road2(c, t, k=0., v=0., lanes=540, e="normal", n=5, z=1., night=False, half=None, mv=0.):
    """上から見た道。k=0 左側通行、1 右側通行。half=番号ごとに k を返す関数"""
    topcity(c, t, v); ink(c, box(200, -60, 680, 2100), 0xFFE7E4EC, 12)
    for i in range(12): c.drawRect(skia.Rect(530, (i * 200 + t * v) % 2400 - 250, 550, (i * 200 + t * v) % 2400 - 130), P(BK))
    for i in range(n):
        for s in (0, 1):
            q = half(i, s) if half else k; x0, x1 = (375, 705) if s == 0 else (705, 375); y = 190 + i * 430 + (215 if s else 0) + (-mv if s == 0 else mv) * t; y = (y + 250) % (n * 430) - 250; d = sin(q * pi)
            cartop(c, mix(x0, x1, q), y, .98 * z, (0 if s == 0 else 180) + 26 * d, COLS[(i * 2 + s * 3) % 6], e, t + i)
            if 0 < q < 1:
                for a in (-50, 50): line(c, [(x0 + a, y + (130 if s == 0 else -130)), (mix(x0, x1, q) + a, y + (100 if s == 0 else -100))], 9)
    if night: c.drawPaint(P(0xFF14123A, 0, .62))
def clock(c, x, y, r, h, m, face_=WH, t=0):
    ink(c, oval(x, y, r), face_, 20); 
    for i in range(12): a = i * pi / 6; line(c, [(x + r * .84 * sin(a), y - r * .84 * cos(a)), (x + r * .74 * sin(a), y - r * .74 * cos(a))], 16 if i % 3 == 0 else 8)
    a = (h + m / 60) * pi / 6; line(c, [(x, y), (x + r * .46 * sin(a), y - r * .46 * cos(a))], 30); a = m * pi / 30; line(c, [(x, y), (x + r * .68 * sin(a), y - r * .68 * cos(a))], 18, RE); c.drawCircle(x, y, 20, P(BK))
def arrow(c, x, y, k=1, d=1, col=WH, w=14):
    with at(c, x, y, k): ink(c, poly([(-170 * d, -55), (20 * d, -55), (20 * d, -135), (190 * d, 0), (20 * d, 135), (20 * d, 55), (-170 * d, 55)]), col, w)
def note8(c, x, y, k=1, r=0, col=BK):
    with at(c, x, y, k, r): c.drawPath(oval(-34, 40, 26, 19), P(WH, 14)); line(c, [(-12, 38), (-12, -60), (52, -76), (52, 22)], 24, WH); c.drawPath(oval(-34, 40, 26, 19), P(col)); c.drawPath(oval(30, 24, 26, 19), P(col)); line(c, [(-12, 38), (-12, -60), (52, -76), (52, 22)], 11, col); line(c, [(-12, -48), (52, -64)], 18, col)
def bill(c, x, y, k=1, r=0, head="罰金", no="", col=WH):
    """違反の紙"""
    with at(c, x, y, k, r):
        ink(c, box(-120, -160, 240, 320, 6), col, 8, (-14, -10)); c.drawRect(skia.Rect(-104, -144, 104, -66), P(RE)); text(c, head, 0, -104, 62, WH); text(c, "番号", -66, -34, 34, BK, f="M"); ink(c, box(-26, -60, 130, 52, 4), 0xFFFFF2B8 if not no else WH, 5); no and text(c, no, 39, -33, 38, BK)
        for i in range(4): line(c, [(-98, 24 + i * 32), (98 - 50 * (i == 3), 24 + i * 32)], 6)
def pile(c, y, h, seed=3, n=60, w=1180, k=.8, t=0):
    """書類の山。h=高さ"""
    g = rnd(seed, n)
    for i in range(n):
        u = i / n; x = 540 + g.uniform(-.5, .5) * w * (1 - .75 * u); q = y - h * u + 420 * ((x - 540) / 600) ** 2 * u; bill(c, x, q, k * g.uniform(.85, 1.15), g.uniform(-50, 50))
def pc(c, x, y, k=1, t=0, e="normal", m="smile", scr=0xFF1E6B52, draw=None):
    """顔のあるパソコン"""
    with at(c, x, y, k):
        ink(c, poly([(-60, 190), (60, 190), (90, 260), (-90, 260)]), GY, 9); ink(c, box(-270, -210, 540, 410, 34), GY, 12, (-30, -18)); ink(c, box(-230, -172, 460, 320, 24), scr, 9)
        if draw: c.save(); c.clipPath(box(-230, -172, 460, 320, 24)); draw(c); c.restore()
        else:
            ink(c, oval(0, 0, 170, 128), WH, 0)
            with at(c, 0, -20, 1.2): eyes(c, e, 0, t); mouth(c, m, 0, t, True)
