"""漫画ショートの書き出し。使い方: INKFONT=フォントのフォルダ python3 inkrender.py 動画フォルダ 作業フォルダ 出力.mp4
確認: 出力の代わりに --sheet 秒,秒,...（並べた1枚を W/sheet.png に出す）"""
import json, multiprocessing as mp, subprocess, sys
import numpy as np
V, WD, OUT = sys.argv[1:4]
import inkmanga as M
skia = M.skia; FPS = 24
T = json.load(open(f"{WD}/timeline.json")); PH = json.load(open(f"{WD}/phrases.json")); END = T["end"]
def p(i, j=0): return T["start"][i] + PH[i][j][0]
G = {k: v for k, v in vars(M).items() if not k.startswith("__")}; G.update(p=p, END=END, SI=T["start"]); exec(compile(open(f"{V}/scene.py").read(), f"{V}/scene.py", "exec"), G)
SH, CAP = G["SHOTS"], G["CAPS"]
def frame(n):
    t = n / FPS; s = skia.Surface(M.W, M.H); c = s.getCanvas(); c.clear(M.WH); i = max(k for k, q in enumerate(SH) if q[0] <= t + 1e-6); a, fn = SH[i][:2]; u = t - a
    k = 1 + .09 * max(0, 1 - u / .13) if i else 1; c.save(); c.translate(540, 960); c.scale(k, k); c.translate(-540, -960); fn(c, u, t); c.restore()
    if i and u < .042: c.drawColor(0xB0FFFFFF)
    q = M.P(M.WH, 36); q.setStrokeJoin(skia.Paint.kMiter_Join); c.drawRect(M.R0, q); q = M.P(M.BK, 9); q.setStrokeJoin(skia.Paint.kMiter_Join); c.drawRect(skia.Rect(20, 20, M.W - 20, M.H - 20), q)   # 漫画のページ枠
    for j, (b, l) in enumerate(CAP):
        if b <= t + 1e-6 < (CAP[j + 1][0] if j + 1 < len(CAP) else 1e9) and l: M.caption(c, l, t, b)
    return s.toarray(colorType=skia.ColorType.kRGBA_8888_ColorType)[..., :3]
def raw(n): return frame(n).tobytes()
if __name__ == "__main__":
    if OUT == "--sheet":
        from PIL import Image
        ts = [float(x) for x in sys.argv[4].split(",")]; w = 360; cols = 6; rows = -(-len(ts) // cols); im = Image.new("RGB", (w * cols, 640 * rows))
        with mp.Pool(4) as q:
            for k, a in enumerate(q.map(frame, [round(x * FPS) for x in ts])): im.paste(Image.fromarray(a).resize((w, 640)), (k % cols * w, k // cols * 640))
        im.save(f"{WD}/sheet.png"); sys.exit()
    import inksound; inksound.mix(WD, G["MUSIC"], G["SFX"])
    if OUT == "--sound": sys.exit()
    f = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1080x1920", "-r", "24", "-i", "-", "-i", f"{WD}/mix.wav", "-af", "loudnorm=I=-14:TP=-1.2:LRA=9", "-ar", "48000", "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-shortest", OUT], stdin=subprocess.PIPE)
    with mp.Pool(4) as q:
        for b in q.imap(raw, range(round(END * FPS)), 4): f.stdin.write(b)
    f.stdin.close(); sys.exit(f.wait())
