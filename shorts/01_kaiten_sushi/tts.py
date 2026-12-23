"""ナレーションを1文ずつ生成する。 使い方: python3 tts.py 出力フォルダ"""
import base64, json, sys, urllib.request, wave
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

OUT = Path(sys.argv[1])
MODELS = ["gemini-3.1-flash-tts-preview", "gemini-2.5-flash-preview-tts"]  # 3.8系は指示文まで読み上げるため使わない
STYLE = "明るくテンポのよい、YouTubeショートの解説ナレーション。早口ぎみで、はきはきと、親しみやすく読んでください: "
LINES = [
    "回転寿司のマグロ。実は、ほとんど儲かりません。",
    "百円のうち、原価はおよそ七十五円。残りは、たったの二十五円。",
    "じゃあ、なんで出すの？",
    "秘密は、となりのお皿。たまごの原価は、十五円。ツナサラダは、二十円。",
    "マグロ目当てのお客さんが、ほかのお皿も取ると、三皿で、百九十円も残るんです。",
    "これが、粗利ミックス。お客を呼ぶ商品と、利益を出す商品を、分けて考える。",
    "全部で儲けなくて、いいんです。だから今日も流れてくる、",
]

def make(a):
    i, text = a
    body = {"contents": [{"parts": [{"text": STYLE + text}]}],
            "generationConfig": {"responseModalities": ["AUDIO"],
                "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": "Puck"}}}}}
    for m in MODELS:
        try:
            r = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent",
                json.dumps(body).encode(), {"Content-Type": "application/json"})
            d = json.load(urllib.request.urlopen(r, timeout=50))
            p = d["candidates"][0]["content"]["parts"][0]["inlineData"]
            raw = base64.b64decode(p["data"])
            f = OUT / f"n{i}.wav"
            if raw[:4] == b"RIFF":
                f.write_bytes(raw)
            else:
                with wave.open(str(f), "wb") as w:
                    w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000); w.writeframes(raw)
            return f"{i} {m} {p['mimeType']} {wave.open(str(f)).getnframes()/24000:.2f}s"
        except Exception as e:
            err = f"{m}: {e} {getattr(e, 'read', lambda: b'')()[:200]}"
            print(err)
    return f"{i} 失敗"

if __name__ == "__main__":
    with ThreadPoolExecutor(4) as p:
        print(*p.map(make, enumerate(LINES)), sep="\n")
