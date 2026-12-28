"""確認用：still を並べた一覧を作る。 使い方: python3 sheet.py 動画フォルダ 作業フォルダ 言語 間隔秒 [開始秒 終了秒]"""
import json, subprocess, sys, os, glob
from PIL import Image
V, W, L, G = sys.argv[1:4] + [float(sys.argv[4])]; E = json.load(open(f"{W}/timeline.json"))["end"]; a, b = (float(sys.argv[5]), float(sys.argv[6])) if len(sys.argv) > 6 else (0, E)
ts = []; t = a
while t < b - .04: ts.append(round(t, 2)); t += G
[os.remove(f) for f in glob.glob(f"{W}/still_*.jpg")]
ps = [subprocess.Popen([sys.executable, os.path.dirname(os.path.abspath(__file__)) + "/manga.py", V, W, L, "--still", ",".join(map(str, ts[i::4]))]) for i in range(4) if ts[i::4]]; [p.wait() for p in ps]
F = sorted(glob.glob(f"{W}/still_*.jpg")); c = 8; w, h = 240, 427; im = Image.new("RGB", (c * w, -(-len(F) // c) * h))
for i, f in enumerate(F): im.paste(Image.open(f).resize((w, h)), (i % c * w, i // c * h))
im.save(f"{W}/sheet.jpg", quality=85); print(len(F), im.size)
