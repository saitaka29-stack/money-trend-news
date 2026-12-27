# 漫画の文字まわり。direct.py の先頭で exec(open(V + "/../common/manga_fx.py").read(), globals()) して使う
import random as _rd
INK, RED = (20, 14, 24), "#E8213B"
_r = {}
def rfont(n): return _r.setdefault(n, ImageFont.truetype(f"{W}/Reggae.ttf", n))
def rich(d, xy, line, f, col=INK, hi=RED):
    seg, cur, c = [], "", col
    for ch in line + "]":
        if ch in "[]":
            if cur: seg.append((cur, c))
            cur = ""; c = hi if ch == "[" else col
        else: cur += ch
    x = xy[0] - sum(f.getlength(p) for p, _ in seg) / 2
    for p, c in seg: d.text((x, xy[1]), p, font=f, fill=c, anchor="lm"); x += f.getlength(p)
def plain(s): return s.replace("[", "").replace("]", "")
def nar(im, y, lines, k=1, size=74):
    """ナレーションの四角い枠"""
    f = font(size); w = max(f.getlength(plain(l)) for l in lines) / 2 + 40; h = len(lines) * size * .62 + 26; w, h = w * k, h * k; d = ImageDraw.Draw(im)
    d.rectangle((540 - w + 12, y - h + 14, 540 + w + 12, y + h + 14), fill=INK); d.rectangle((540 - w, y - h, 540 + w, y + h), fill="white", outline=INK, width=9)
    if k > .84:
        for j, l in enumerate(lines): rich(d, (540, y + (j - (len(lines) - 1) / 2) * size * 1.22), l, f)
def don(im, xy, s, size, k=1, rot=-8, col=YE, t=0, jit=0):
    """描き文字（ドン！など）"""
    if k <= .05: return
    size = max(10, int(size * k)); f = rfont(size); w, h = int(f.getlength(s) + size * .8), int(size * 1.8); L = Image.new("RGBA", (w, h)); d = ImageDraw.Draw(L)
    d.text((w / 2, h / 2), s, font=f, fill="white", stroke_width=int(size * .17), stroke_fill="white", anchor="mm")
    d.text((w / 2, h / 2), s, font=f, fill=INK, stroke_width=int(size * .1), stroke_fill=INK, anchor="mm"); d.text((w / 2, h / 2), s, font=f, fill=col, anchor="mm")
    g = _rd.Random(int(t * 12)); L = L.rotate(rot + (g.uniform(-2, 2) if jit else 0), Image.BICUBIC, expand=True)
    hw = L.width / 2 - size * .3; xy = (max(20 + hw, min(1060 - hw, xy[0])), xy[1])                 # 画面からはみ出さない
    im.paste(L, (int(xy[0] - L.width / 2 + g.uniform(-jit, jit)), int(xy[1] - L.height / 2 + g.uniform(-jit, jit))), L)
def bubble(im, xy, lines, size, k=1, tail=None, burst=False, fill="white", hi=RED):
    """吹き出し。burst=ギザギザ、tail=しっぽの先"""
    if k <= .05: return
    f = font(max(8, int(size * k))); w = (max(f.getlength(plain(l)) for l in lines) / 2 + size * .85 * k) * (1.12 if burst else 1.08); h = (len(lines) * size * .62 + size * .62) * k * 1.2; x, y = xy
    if burst: pts = [(x + w * (1.0 if i % 2 else 1.24) * math.cos(i * math.pi / 16), y + h * (1.0 if i % 2 else 1.32) * math.sin(i * math.pi / 16)) for i in range(32)]
    else: pts = [(x + w * math.copysign(abs(math.cos(a)) ** .8, math.cos(a)), y + h * math.copysign(abs(math.sin(a)) ** .8, math.sin(a))) for a in (i * math.pi / 36 for i in range(72))]
    x0, y0, x1, y1 = 0, 0, 1080, 1920; S2 = 2; L = Image.new("L", (1080, 1920)); d = ImageDraw.Draw(im); T3 = []
    if tail:
        a = math.atan2(tail[1] - y, tail[0] - x); T3 = [(x + w * .5 * math.cos(a) + 34 * k * math.cos(a + 1.57), y + h * .6 * math.sin(a) + 34 * k * math.sin(a + 1.57)), (x + w * .5 * math.cos(a) - 34 * k * math.cos(a + 1.57), y + h * .6 * math.sin(a) - 34 * k * math.sin(a + 1.57)), tail]
        d.line(T3 + T3[:2], fill=INK, width=18, joint="curve")
    d.line(pts + pts[:2], fill=INK, width=18, joint="curve"); d.polygon(pts, fill=fill)
    if T3: d.polygon(T3, fill=fill)
    if k > .6:
        for j, l in enumerate(lines): rich(d, (x, y + (j - (len(lines) - 1) / 2) * size * 1.2 * k), l, f, hi=hi)
def title(im, y, s, size, k=1, rot=-3, col=WH, bg=None): don(im, (540, y), s, size, k, rot, col)
def note(im, y, s, size=34):
    f = font(size); w = f.getlength(s) / 2 + 16; d = ImageDraw.Draw(im); d.rectangle((540 - w, y - size * .75, 540 + w, y + size * .75), fill="white", outline=INK, width=4); d.text((540, y), s, font=f, fill=INK, anchor="mm")
NAR = []                                        # (文番号, 開始割合, 終了割合, 高さ, [行])
def narrate(im, t):
    for i, a, b, y, lines in NAR:
        s, e = S[i] + D[i] * a, S[i] + D[i] * b
        if s <= t < e: nar(im, y, lines, .85 + .15 * pop(t, s, .15))
CAP = []
