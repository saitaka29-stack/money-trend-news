"""音だけをAIに聴かせて、何の音に聞こえるかを確かめる。 使い方: python3 listen.py 音声.mp3 ["質問"]"""
import base64, json, sys, urllib.request
q = sys.argv[2] if len(sys.argv) > 2 else "声はまだ入っていない動画の音だけのトラックです。時間順に、何の音・どんな曲に聞こえるかを秒つきで率直に書き、不快な音、割れ、音量の不釣り合い、不自然な無音があれば指摘してください。"
b = {"contents": [{"parts": [{"inlineData": {"mimeType": "audio/mp3", "data": base64.b64encode(open(sys.argv[1], "rb").read()).decode()}}, {"text": q}]}]}
for m in ("gemini-flash-latest", "gemini-3.5-flash", "gemini-2.5-flash", "gemini-flash-lite-latest"):
    try:
        r = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent", json.dumps(b).encode(), {"Content-Type": "application/json", "x-goog-api-key": "dummy"})
        print("##", sys.argv[1], m, "\n" + json.load(urllib.request.urlopen(r, timeout=90))["candidates"][0]["content"]["parts"][-1]["text"]); break
    except Exception as e: print(m, e)
