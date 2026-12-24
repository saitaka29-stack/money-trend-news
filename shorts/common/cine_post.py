"""映画風ショートの仕上げ：光のにじみ・突き抜け・粒子・文字・予告編風の音 → MP4
使い方: python3 cine_post.py 動画フォルダ 作業フォルダ 出力.mp4  /  確認用: 最後に --still 秒,秒,..."""
import json, math, subprocess, sys, wave
from functools import lru_cache
from multiprocessing import Pool
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
cv2.setNumThreads(1)
V, W, OUT = sys.argv[1:4]
T = json.load(open(f"{W}/timeline.json")); S, D, END, FPS = T["start"], T["dur"], T["end"], T["fps"]
EV, ANC = json.load(open(f"{W}/events.json")), json.load(open(f"{W}/anchors.json"))
X, Y = 1080, 1920
WH, YE, RE, BL = (255, 255, 255), (255, 208, 74), (255, 70, 80), (120, 180, 255)
cl = lambda x: max(0., min(1., x))
def ease(t, a, d): x = cl((t - a) / d); return x * x * (3 - 2 * x)
def fidx(t): return min(int(t * FPS + 1e-6), T["frames"] - 1)
def anchor(k, t): return ANC[k][fidx(t)]
@lru_cache(None)
def font(n, w=900): f = ImageFont.truetype(f"{W}/N.ttf", n); f.set_variation_by_axes([w]); return f

# ---------- 絵 ----------
class Cv:
    """1コマ分の画。base=3D（にじませる）、文字は self.lay に重ねる"""
    def __init__(s, a): s.a = a; s.lay = []
    def text(s, xy, line, size, k=1., col=WH, alpha=1., glow=.8, glowcol=None, sp=.03, w=900, chars=None, blur=0, anchor="m"):
        """[ ]で囲むと強調色。chars=表示する文字数（1文字ずつ出す）"""
        if alpha <= 0 or k <= 0: return
        s.lay.append((xy, line, max(8, round(size * k)), col, alpha, glow, glowcol, sp, w, chars, blur, anchor))
    def line(s, p, q, col=WH, w=3, alpha=1.): s.lay.append(("line", p, q, col, w, alpha))
    def draw(s):
        a = s.a
        if not s.lay: return a
        shp = Image.new("L", (X, Y)); dsh = ImageDraw.Draw(shp); ed = Image.new("L", (X, Y)); ded = ImageDraw.Draw(ed)      # 影と縁取り
        rgb = Image.new("RGB", (X, Y)); m = Image.new("L", (X, Y)); gl = Image.new("RGB", (X, Y)); ds = [ImageDraw.Draw(i) for i in (rgb, m, gl)]
        for L in s.lay:
            if L[0] == "line":
                _, p, q, col, w, al = L; ds[0].line([p, q], fill=col, width=w); ds[1].line([p, q], fill=int(255 * al), width=w); continue
            xy, line, size, col, al, glow, gc, sp, wt, chars, blur, an = L; f = font(size, wt); it = []; c = col
            for ch in line:
                if ch == "[": c = YE
                elif ch == "]": c = col
                else: it.append((ch, c))
            wd = [f.getlength(ch) + size * sp for ch, _ in it]; x = xy[0] - (sum(wd) / 2 if an == "m" else 0)
            for i, ((ch, c), w) in enumerate(zip(it, wd)):
                v = 1. if chars is None else cl(chars - i)
                if v > 0:
                    ap = al * v; p = (x, xy[1]); ds[0].text(p, ch, font=f, fill=c, anchor="lm", stroke_width=2, stroke_fill=c); ds[1].text(p, ch, font=f, fill=int(255 * ap), anchor="lm")
                    dsh.text(p, ch, font=f, fill=int(235 * ap), anchor="lm", stroke_width=max(4, size // 9))
                    if size < 100: ded.text(p, ch, font=f, fill=int(255 * ap), anchor="lm", stroke_width=max(3, size // 11))
                    g = gc or c; ds[2].text(p, ch, font=f, fill=tuple(int(q * glow * ap) for q in g), anchor="lm")
                x += w
        k = cv2.GaussianBlur(cv2.resize(np.asarray(shp), (X // 4, Y // 4), interpolation=cv2.INTER_AREA), (0, 0), 4).astype(np.float32) / 255
        a = a * (1 - .85 * cv2.resize(k, (X, Y))[..., None])
        a = a * (1 - .8 * cv2.GaussianBlur(np.asarray(ed), (0, 0), 1.5).astype(np.float32)[..., None] / 255)
        g = cv2.resize(np.asarray(gl), (X // 4, Y // 4), interpolation=cv2.INTER_AREA).astype(np.float32) / 255
        g = .8 * cv2.GaussianBlur(g, (0, 0), 4) + 1.0 * cv2.GaussianBlur(g, (0, 0), 14); a = a + cv2.resize(g, (X, Y))
        mm = np.asarray(m).astype(np.float32)[..., None] / 255
        return a * (1 - mm) + np.asarray(rgb).astype(np.float32) / 255 * mm
def radial(a, s, c=(540, 960), n=10):
    """中心へ突き抜けるブレ"""
    h = cv2.resize(a, (X // 2, Y // 2), interpolation=cv2.INTER_AREA); o = np.zeros_like(h); cx, cy = c[0] / 2, c[1] / 2
    for i in range(n): z = 1 + s * i / n; o += cv2.warpAffine(h, np.float32([[z, 0, cx * (1 - z)], [0, z, cy * (1 - z)]]), (X // 2, Y // 2), borderMode=cv2.BORDER_REPLICATE)
    return cv2.resize(o / n, (X, Y))
def bloom(a, k=1.):
    h = cv2.resize(a, (X // 4, Y // 4), interpolation=cv2.INTER_AREA); l = h.max(2, keepdims=True); h = h * np.clip((l - .55) / .4, 0, 1)
    return a + k * cv2.resize(.5 * cv2.GaussianBlur(h, (0, 0), 3) + .45 * cv2.GaussianBlur(h, (0, 0), 10) + .5 * cv2.GaussianBlur(h, (0, 0), 32), (X, Y))
yy, xx = np.mgrid[0:Y, 0:X].astype(np.float32); VIG = (1 - .42 * np.clip(np.hypot((xx - 540) / 760, (yy - 960) / 1250) - .35, 0, 1) ** 1.3)[..., None]
def beam(a, top, bot, w0, w1, col, k):
    """照明の光の筋"""
    h = np.zeros((Y // 4, X // 4), np.float32); p = np.array([(top[0] - w0, top[1]), (top[0] + w0, top[1]), (bot[0] + w1, bot[1]), (bot[0] - w1, bot[1])]) / 4
    cv2.fillConvexPoly(h, p.astype(np.int32), 1.); h *= np.clip(1 - (np.arange(Y // 4)[:, None] * 4 - top[1]) / max(1, bot[1] - top[1]) * .8, 0, 1)
    return a + k * cv2.resize(cv2.GaussianBlur(h, (0, 0), 7), (X, Y))[..., None] * np.float32(col)
def shake(a, x, y): return a if abs(x) + abs(y) < .5 else cv2.warpAffine(a, np.float32([[1, 0, x], [0, 1, y]]), (X, Y), borderMode=cv2.BORDER_REPLICATE)

def caption(c, t):
    for i, a, b, y, lines in G["CAP"]:
        s, e = S[i] + D[i] * a, S[i] + D[i] * b
        if s <= t < e:
            n = 0; tot = (t - s) * 26 + 1; al = 1 - ease(t, e - .1, .1)
            for j, l in enumerate(lines): c.text((540, y + (j - (len(lines) - 1) / 2) * 98), l, 72, 1, alpha=al, glow=.35, sp=.02, chars=tot - n, w=800); n += len(l) - l.count("[") * 2

def frame(n):
    t = n / FPS; a = cv2.imread(f"{W}/f/{fidx(t):04d}.png"); a = cv2.resize(a, (X, Y), interpolation=cv2.INTER_CUBIC)[..., ::-1].astype(np.float32) / 255
    a = np.clip(a * 1.12 - .004, 0, None); fx = G["fx"](t)
    for b in fx.get("beams", []): a = beam(a, *b)
    if fx.get("radial"): a = radial(a, fx["radial"])
    a = bloom(a, fx.get("bloom", .75)) * VIG
    if fx.get("ca"): k = fx["ca"]; a = np.dstack([shake(a[..., 0], k, 0), a[..., 1], shake(a[..., 2], -k, 0)])
    c = Cv(a); G["draw"](c, t); caption(c, t); a = c.draw()
    sx, sy = fx.get("shake", (0, 0)); a = shake(a, sx, sy); a = a * fx.get("dim", 1) + fx.get("flash", 0) * np.float32(fx.get("flashcol", (1, 1, 1)))
    a = 1 - np.exp(-np.maximum(a, 0) * 1.0) if 0 else np.where(a > .8, .8 + .2 * np.tanh((a - .8) / .2), a)
    a = a + np.random.default_rng(n).standard_normal((Y // 2, X // 2, 1), np.float32).repeat(2, 0).repeat(2, 1) * .009
    return (np.clip(a, 0, 1) * 255 + .5).astype(np.uint8)

# ---------- 音（すべて自作） ----------
R = 48000; N = int(END * R); rng = np.random.default_rng(1); sfx = np.zeros(N); mus = np.zeros(N)
def add(buf, t, x, g=1.):
    i = max(0, int(t * R)); x = x[:max(0, N - i)]; buf[i:i + len(x)] += x * g
def tt(d): return np.arange(int(d * R)) / R
def nz(d, k=1): x = rng.standard_normal(int(d * R)); return np.convolve(x, np.ones(k) / math.sqrt(k), "same") if k > 1 else x
mid = lambda m: 440 * 2 ** ((m - 69) / 12)
def s_boom(t, g=.9):
    u = tt(2.2); f = 38 + 70 * np.exp(-u * 14); add(sfx, t, np.sin(2 * np.pi * np.cumsum(f) / R) * np.exp(-u / .55) + .35 * nz(2.2, 40) * np.exp(-u / .12), g)
def s_braam(t, root=33, g=.32, d=1.9):
    u = tt(d); x = sum(np.tanh(2.5 * np.sin(2 * np.pi * mid(root + o) * (1 + q) * u)) for o in (0, 7, 12) for q in (-.003, .004)); x = np.convolve(x, np.ones(22) / 22, "same"); add(sfx, t, x * np.minimum(1, u / .05) * np.exp(-u / .75) / 6, g * 2)
def s_rise(t, d=1., g=.35):
    u = tt(d) / d; x = nz(d, 6) * u ** 3 + .5 * np.sin(2 * np.pi * np.cumsum(180 * 6 ** u) / R) * u ** 2; add(sfx, t, x * np.minimum(1, (1 - u) * 30), g)
def s_whoosh(t, d=.5, g=.5): u = tt(d) / d; add(sfx, t, nz(d, 18) * np.sin(np.pi * u) ** 2, g)
def s_heart(t, g=.7): [add(sfx, t + o, np.sin(2 * np.pi * np.cumsum(48 + 30 * np.exp(-tt(.3) * 30)) / R) * np.exp(-tt(.3) / .07), g * k) for o, k in ((0, 1), (.2, .7))]
def s_tick(t, f=2400, g=.12): u = tt(.12); add(sfx, t, np.sin(2 * np.pi * f * u) * np.exp(-u / .018), g)
def s_ting(t, m=88, g=.16): u = tt(1.4); add(sfx, t, sum(a * np.sin(2 * np.pi * mid(m) * h * u) * np.exp(-u / (.4 / h)) for h, a in ((1, 1), (2.76, .5), (5.4, .25))), g)
def s_clank(t, g=.35): u = tt(.5); add(sfx, t, (sum(np.sin(2 * np.pi * f * u) for f in (620, 1130, 1870, 2690)) * .25 + .4 * nz(.5)) * np.exp(-u / .06), g)
def s_sub(a, b, g=.12):
    d = b - a; u = tt(d); add(mus, a, np.sin(2 * np.pi * 43.65 * u) * np.minimum(1, u / .4) * np.minimum(1, (d - u) / .3), g)
def pad(a, b, ch, g=.05, cut=60):
    d = b - a; u = tt(d); x = sum(((u * mid(m) * (1 + q)) % 1 - .5) for m in ch for q in (-.004, 0, .005)); x = np.convolve(np.convolve(x, np.ones(cut) / cut, "same"), np.ones(cut) / cut, "same")
    add(mus, a, x * np.minimum(1, u / .25) * np.minimum(1, (d - u) / .25), g)
def pulse(a, b, notes, step, g=.1, kick=True):
    """走る低音と太鼓"""
    k = 0; t = a
    while t < b - .05:
        u = tt(step * 1.6); m = mid(notes[k % len(notes)]); x = np.tanh(1.8 * np.sin(2 * np.pi * m * u) + .5 * np.sin(4 * np.pi * m * u)) * np.exp(-u / (step * .55)) * np.minimum(1, u / .004); add(mus, t, x, g)
        if kick and k % 4 == 0: v = tt(.35); add(mus, t, np.sin(2 * np.pi * np.cumsum(46 + 110 * np.exp(-v * 32)) / R) * np.exp(-v / .11), g * 3.4)
        if kick and k % 4 == 2: add(mus, t, nz(.12, 2) * np.exp(-tt(.12) / .025), g * .5)
        k += 1; t = a + k * step

G = {k: v for k, v in globals().items() if not k.startswith("__")}
exec(compile(open(f"{V}/direct.py").read(), f"{V}/direct.py", "exec"), G)      # CAP, fx, draw, sound

def mix():
    G["sound"](); voice = np.zeros(N)
    for i, s in enumerate(S):
        w = wave.open(f"{W}/t{i}.wav"); x = np.frombuffer(w.readframes(w.getnframes()), np.int16) / 32768
        x = np.interp(np.arange(int(len(x) * R / w.getframerate())) / R, np.arange(len(x)) / w.getframerate(), x); add(voice, s, x * .13 / np.sqrt(np.mean(x[np.abs(x) > .01] ** 2)))
    k = np.ones(int(.15 * R)) / int(.15 * R); e = np.clip(np.convolve(np.abs(voice), k, "same") * 25, 0, 1); d = np.zeros((N, 2))
    for c, o in ((0, 0), (1, int(.011 * R))):        # 左右を少しずらして広がりを出す
        r = np.zeros(N)
        for q, g in ((.031, .3), (.067, .22), (.113, .16), (.171, .1)): j = int(q * R) + o; r[j:] += sfx[:-j] * g
        d[:, c] = np.tanh((voice * 1.2 + (sfx + r) * .42 * (1 - .6 * e) + mus * .62 * (1 - .65 * e)) * 1.05)
    f = int(.12 * R); d[-f:] *= np.linspace(1, 0, f)[:, None]
    with wave.open(f"{W}/mix.wav", "wb") as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(R); w.writeframes((d * 32000).astype(np.int16).tobytes())

if __name__ == "__main__":
    if "--still" in sys.argv:
        with Pool(4) as P:
            ts = [float(v) for v in sys.argv[-1].split(",")]
            for v, im in zip(ts, P.imap(frame, [round(v * FPS) for v in ts])): Image.fromarray(im).save(f"{W}/still_{v:05.2f}.jpg", quality=88)
        sys.exit()
    mix()
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{X}x{Y}", "-r", str(FPS), "-i", "-", "-i", f"{W}/mix.wav",
        "-c:v", "libx264", "-preset", "medium", "-crf", "22", "-maxrate", "14M", "-bufsize", "20M", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-vf", "scale=out_color_matrix=bt709",
        "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "48000", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-t", str(END), OUT], stdin=subprocess.PIPE)
    with Pool(4) as P:
        for im in P.imap(frame, range(T["frames"]), chunksize=2): p.stdin.write(im.tobytes())
    p.stdin.close(); sys.exit(p.wait())
