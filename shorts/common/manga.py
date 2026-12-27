"""漫画の部品：コマ、集中線、吹き出し、描き文字、切り抜きキャラ。direct.py から使う（見本は 04_gacha）。"""
import math, random, sys
import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFont
W = sys.argv[2]; X, Y = 1080, 1920; INK = "#15101A"; PAPER = "#FBF9F4"
_c = {}
def memo(k, f):
    if k not in _c: _c[k] = f()
    return _c[k]
def ease(x): x = max(0, min(1, x)); return 1 - (1 - x) ** 3
def back(x): x = max(0, min(1, x)); return 1 + 2.7 * (x - 1) ** 3 + 1.7 * (x - 1) ** 2
def dela(n): return memo(("f", n), lambda: ImageFont.truetype(f"{W}/../pop.ttf", n))
def art(n): return memo(("a", n), lambda: Image.open(f"{W}/a/{n}.jpg").convert("RGB"))
def cut(n, h):
    """白い背景を外側から消して、高さ h の切り抜きにする"""
    def f():
        im = art(n).copy(); s = im.size; big = Image.new("RGB", (s[0] + 4, s[1] + 4), "white"); big.paste(im, (2, 2))
        ImageDraw.floodfill(big, (0, 0), (0, 255, 1), thresh=60)
        a = np.array(big); m = ~((a[..., 0] == 0) & (a[..., 1] == 255) & (a[..., 2] == 1)); a[~m] = 255
        o = Image.fromarray(np.dstack([a, m * np.uint8(255)])); o = o.crop(o.getbbox() if o.getbbox() else None)
        o = o.crop(o.getchannel("A").getbbox()); return o.resize((round(o.width * h / o.height), h), Image.LANCZOS)
    return memo(("c", n, h), f)
def put(im, o, xy, ang=0, flip=False, sx=1, sy=1):
    """切り抜きを足元中央 xy に置く"""
    if flip: o = o.transpose(Image.FLIP_LEFT_RIGHT)
    if sx != 1 or sy != 1: o = o.resize((max(1, round(o.width * sx)), max(1, round(o.height * sy))))
    if ang: o = o.rotate(ang, Image.BICUBIC, expand=True)
    im.paste(o, (round(xy[0] - o.width / 2), round(xy[1] - o.height)), o)
def focus(w, h, t, col=INK, inner=.62, n=90, c=(.5, .5)):
    """ちらつく集中線（3種類を毎秒8回切り替え）"""
    k = int(t * 8) % 3
    def f():
        r = random.Random(k * 7 + w); L = Image.new("L", (w, h), 0); d = ImageDraw.Draw(L); cx, cy = w * c[0], h * c[1]; R = math.hypot(w, h)
        for i in range(n):
            a = (i + r.random()) / n * math.tau; q = inner * (1 + r.random() * .5); g = r.uniform(.004, .018)
            d.polygon([(cx + math.cos(a) * w * q * .5, cy + math.sin(a) * h * q * .5)] + [(cx + math.cos(a + s * g) * R, cy + math.sin(a + s * g) * R) for s in (-1, 1)], fill=255)
        o = Image.new("RGBA", (w, h), col); o.putalpha(L); return o
    return memo(("l", w, h, k, col, inner, n, c), f)
def tone(w, h, col, bg, p=22, r=6):
    def f():
        im = Image.new("RGB", (w, h), bg); d = ImageDraw.Draw(im)
        for j in range(h // p + 2):
            for i in range(w // p + 2): x, y = i * p + (j % 2) * p / 2, j * p; d.ellipse((x - r, y - r, x + r, y + r), fill=col)
        return im
    return memo(("t", w, h, col, bg, p, r), f)
def panel(im, t, a, box, src, z=(1.02, 1.12), c=(.5, .5), c2=None, enter="U", tilt=(0, 0), shake=0, lines=None, dur=None, fx=None):
    """コマ1つ。a=出る時刻 box=(左,上,右,下) src=絵の名前か関数(w,h,t) z=寄りの始めと終わり c=絵の注目点 tilt=上辺・下辺の傾き(px)"""
    if t < a: return
    x0, y0, x1, y1 = box; m = max(abs(v) for v in tilt); w, h = x1 - x0, y1 - y0 + 2 * m; u = t - a; k = min(1, u / (dur or 4))
    if callable(src): p = src(w, h, u)
    else:
        s = art(src); zz = z[0] + (z[1] - z[0]) * k; q = max(w / s.width, h / s.height) * zz; c2 = c2 or c
        cw, ch = w / q, h / q; cx, cy = ((c[i] + (c2[i] - c[i]) * ease(k)) * s.size[i] for i in (0, 1))
        if shake and u < .5: b = shake * (1 - u / .5) / q; cx += b * math.sin(u * 90); cy += b * math.cos(u * 77)
        cx = max(cw / 2, min(s.width - cw / 2, cx)); cy = max(ch / 2, min(s.height - ch / 2, cy))
        p = s.resize((w, h), Image.BICUBIC, (cx - cw / 2, cy - ch / 2, cx + cw / 2, cy + ch / 2))
    if lines: f = focus(w, h, t, **(lines if isinstance(lines, dict) else {})); p = p.copy(); p.paste(f, (0, 0), f)
    if fx: p = p.copy(); fx(p, u)
    pts = [(0, m + tilt[0]), (w, m - tilt[0]), (w, h - m - tilt[1]), (0, h - m + tilt[1])]
    def mk(): M = Image.new("L", (w * 2, h * 2), 0); ImageDraw.Draw(M).polygon([(x * 2, y * 2) for x, y in pts], fill=255); return M.resize((w, h), Image.LANCZOS)
    M = memo(("m", w, h, tilt), mk); e = 1 - ease(u / .2); dx, dy = {"L": (-X, 0), "R": (X, 0), "U": (0, Y), "D": (0, -Y), "0": (0, 0)}[enter]
    ox, oy = round(x0 + dx * e), round(y0 - m + dy * e)
    im.paste(p, (ox, oy), M); q = [(x + ox, y + oy) for x, y in pts]; ImageDraw.Draw(im).line(q + q[:2], fill=INK, width=11, joint="curve")
    if u < .12 and enter == "0": im.paste(Image.blend(im, Image.new("RGB", im.size, "white"), 1 - u / .12))
def sfx_text(im, t, a, b, xy, s, size, col="#E8202A", ang=8, wob=4, edge="white"):
    """描き文字（飛び出して、細かく震える）"""
    if not a <= t < b: return
    k = back((t - a) / .18)
    if k < .05: return
    def f():
        F = dela(size); w = F.getlength(s); o = Image.new("RGBA", (int(w + size), int(size * 1.9))); d = ImageDraw.Draw(o); c = (o.width / 2, o.height / 2)
        d.text(c, s, font=F, fill=INK, anchor="mm", stroke_width=size // 6, stroke_fill=INK)
        d.text(c, s, font=F, fill=edge, anchor="mm", stroke_width=size // 10, stroke_fill=edge); d.text(c, s, font=F, fill=col, anchor="mm"); return o
    o = memo(("s", s, size, col, edge), f); r = ang + (wob * math.sin(int(t * 10) * 2.4) if wob else 0)
    o = o.resize((max(1, round(o.width * k)), max(1, round(o.height * k))), Image.BICUBIC).rotate(r, Image.BICUBIC, expand=True)
    x = max(o.width / 2 - size * .3, min(X - o.width / 2 + size * .3, xy[0])); im.paste(o, (round(x - o.width / 2), round(xy[1] - o.height / 2)), o)
def bubble(im, t, a, b, xy, cols, size=58, tail=(0, 160), burst=False, dark=False):
    """縦書きの吹き出し。cols=右から左へ並ぶ行 tail=しっぽの先（中心からの差）"""
    if not a <= t < b: return
    k = back((t - a) / .18)
    if k < .05: return
    fg, bg = (("white", INK) if dark else (INK, "white"))
    def f():
        n = max(len(c) for c in cols); rx = len(cols) * size * .75 + size * .75; ry = n * size * .58 + size * .95; S = 2; pad = 190; w, h = int(2 * (rx + pad)), int(2 * (ry + pad)); o = Image.new("RGBA", (w * S, h * S)); d = ImageDraw.Draw(o); cx, cy = w * S / 2, h * S / 2
        r = random.Random(len(cols) * 9 + n)
        def shape(g):
            if burst: pts = [(cx + math.cos(i / 36 * math.tau) * (rx + g) * S * (1.32 + .12 * r.random() if i % 2 else 1.02), cy + math.sin(i / 36 * math.tau) * (ry + g) * S * (1.25 + .1 * r.random() if i % 2 else 1.02)) for i in range(36)]; return pts
            return [(cx + math.cos(i / 90 * math.tau) * (rx + g) * S, cy + math.sin(i / 90 * math.tau) * (ry + g) * S) for i in range(90)]
        L = math.hypot(*tail) or 1; nx, ny = -tail[1] / L * 26 * S, tail[0] / L * 26 * S
        tl = [(cx + tail[0] * S * .3 + nx, cy + tail[1] * S * .3 + ny), (cx + tail[0] * S, cy + tail[1] * S), (cx + tail[0] * S * .3 - nx, cy + tail[1] * S * .3 - ny)]
        P = shape(0); d.line(P + P[:2], fill=INK, width=14 * S, joint="curve")
        if not burst: d.line(tl + tl[:2], fill=INK, width=14 * S, joint="curve")
        d.polygon(P, fill=bg)
        if not burst: d.polygon(tl, fill=bg)
        F = dela(size * S)
        for j, c in enumerate(cols):
            x = cx + ((len(cols) - 1) / 2 - j) * size * 1.3 * S
            for i, ch in enumerate(c):
                y = cy + (i - (n - 1) / 2) * size * 1.14 * S
                if ch in "ー…〜": q = Image.new("RGBA", (size * 2 * S,) * 2); ImageDraw.Draw(q).text((size * S, size * S), ch, font=F, fill=fg, anchor="mm"); q = q.rotate(-90); o.paste(q, (int(x - size * S), int(y - size * S)), q)
                elif ch in "、。": d.text((x + size * .62 * S, y - size * .62 * S), ch, font=F, fill=fg, anchor="mm")
                elif ch == "‼": d.text((x, y), "!!", font=dela(int(size * S * .9)), fill=fg, anchor="mm")
                elif ch == "⁉": d.text((x, y), "!?", font=dela(int(size * S * .9)), fill=fg, anchor="mm")
                else: d.text((x, y), ch, font=F, fill=fg, anchor="mm")
        return o.resize((w, h), Image.LANCZOS)
    o = memo(("b", tuple(cols), size, tail, burst, dark), f); o = o.resize((max(1, round(o.width * k)), max(1, round(o.height * k))), Image.BICUBIC)
    y = xy[1] + 5 * math.sin(t * 3); im.paste(o, (round(xy[0] - o.width / 2), round(y - o.height / 2)), o)
def band(im, t, rows, bg, fg="white", box=(24, 24, 1056, 350), hot="#FFE03A"):
    """題名の帯。rows=[(文字, 大きさ, 目立たせるか)]"""
    d = ImageDraw.Draw(im); d.rectangle(box, fill=bg, outline=INK, width=11); f = focus(box[2] - box[0] - 12, box[3] - box[1] - 12, t, INK, .95, 60); im.paste(f, (box[0] + 6, box[1] + 6), f)
    H = sum(r[1] for r in rows) + 26 * (len(rows) - 1); y = (box[1] + box[3] - H) / 2
    for s, n, h in rows:
        k = 1 + (.025 * math.sin(t * 7) if h else 0); F = dela(int(n * k)); d.text((540, y + n / 2), s, font=F, fill=hot if h else fg, anchor="mm", stroke_width=n // 9, stroke_fill=INK); y += n + 26
def spark(im, t, pts, col="white"):
    """きらきら"""
    d = ImageDraw.Draw(im)
    for i, (x, y, r) in enumerate(pts):
        q = r * abs(math.sin(t * 3.2 + i * 1.7)); s = q * .2
        d.polygon([(x, y - q), (x + s, y - s), (x + q, y), (x + s, y + s), (x, y + q), (x - s, y + s), (x - q, y), (x - s, y - s)], fill=col, outline=INK, width=3)
def note(im, s, y=1860, size=30):
    ImageDraw.Draw(im).text((540, y), s, font=ImageFont.truetype(f"{W}/../MPLUSRounded1c-Black.ttf", size), fill="white", anchor="mm", stroke_width=6, stroke_fill=INK)
def strip(col=INK, line="#3A3342", inner=1.0, n=70):
    """字幕を置くための帯コマ"""
    def f(w, h, u): im = Image.new("RGB", (w, h), col); g = focus(w, h, u, line, inner, n); im.paste(g, (0, 0), g); return im
    return f
def wait_box(im, t, a, y, col, line):
    """次のコマが出るまで、下半分を集中線の帯でふさぐ（白く空けない）"""
    panel(im, t, a, (24, y, 1056, 1896), strip(col, line, .7, 120), enter="U")
def play(im, t, pages):
    """pages=[(開始時刻, 描く関数)]。新しいページのコマが入り終わるまで、前のページを下に残す"""
    i = max([k for k, p in enumerate(pages) if p[0] <= t] or [0])
    if i and t < pages[i][0] + .22: pages[i - 1][1](im, pages[i][0] - .001)
    pages[i][1](im, t)
