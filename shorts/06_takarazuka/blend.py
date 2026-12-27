# 描画後に1回だけ実行：python3 blend.py W（幕の裏で場面が替わる瞬間を10コマかけてなじませる）
import sys
from PIL import Image
f = lambda i: f"{sys.argv[1]}/f/{i:04d}.png"
a = Image.open(f(675)).convert("RGB")
for k in range(10):
    x = (k + 1) / 11; x = x * x * (3 - 2 * x)
    Image.blend(a, Image.open(f(676 + k)).convert("RGB"), x).save(f(676 + k))
