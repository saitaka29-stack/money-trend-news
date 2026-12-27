"""漫画の絵を Cloudflare Workers AI でまとめて描く（4枚ずつ並行）。すでにある絵は飛ばす。
使い方: python3 draw.py 動画フォルダ 作業フォルダ [名前 ...]   名前を付けるとその絵だけ描き直す
art.json: {"style": 共通の画風, "refs": {人物名: 説明}, "art": {絵の名前: [横, 縦, 種, [人物名], 場面]}}"""
import base64, json, os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
V, W, ONLY = sys.argv[1], sys.argv[2], sys.argv[3:]
A = json.load(open(f"{V}/art.json")); O = f"{W}/a"; os.makedirs(O, exist_ok=True)
URL = f"https://api.cloudflare.com/client/v4/accounts/{os.environ['CLOUDFLARE_ACCOUNT_ID']}/ai/run/@cf/black-forest-labs/flux-2-klein-4b"
def draw(name, w, h, seed, refs, prompt):
    out = f"{O}/{name}.jpg"
    if os.path.exists(out) and name not in ONLY: return
    a = ["curl", "-s", "-m", "110", "-X", "POST", URL]
    for k, v in (("prompt", prompt), ("width", w), ("height", h), ("seed", seed)): a += ["--form-string", f"{k}={v}"]
    for i, r in enumerate(refs):      # 参照画像は512px以内
        s = f"{O}/_{r}.png"
        if not os.path.exists(s): im = Image.open(f"{O}/{r}.jpg"); im.thumbnail((500, 500)); im.save(s)
        a += ["-F", f"input_image_{i}=@{s}"]
    e = ""
    for _ in range(3):
        x = subprocess.run(a, capture_output=True, text=True).stdout
        try: d = json.loads(x)
        except ValueError: e = x[:150]; continue
        if (d.get("result") or {}).get("image"): open(out, "wb").write(base64.b64decode(d["result"]["image"])); return print(name, "ok", flush=True)
        e = str(d.get("errors"))[:200]
    print(name, "失敗", e, flush=True)
ISO = " Full body, centered, isolated on a completely plain flat white background, no shadow, no text, no letters."
END = " Full bleed illustration, no panel border, no frame. No text, no letters, no speech bubbles, no logos."
with ThreadPoolExecutor(4) as p: list(p.map(lambda k: draw(k, 768, 1024, A["refs"][k][0], [], A["style"] + ". " + A["refs"][k][1] + ISO), A["refs"]))
with ThreadPoolExecutor(4) as p:
    def one(k):
        w, h, s, r, t = A["art"][k]
        who = (" Same character design as the reference image" + ("s" if len(r) > 1 else "") + ".") if r else ""
        draw(k, w, h, s, r, A["style"] + ". " + t + who + (ISO if k.startswith("cut_") else END))
    list(p.map(one, A["art"]))
