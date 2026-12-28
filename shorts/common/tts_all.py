"""台本全体を1回の呼び出しで読ませる（回数制限の節約）。 使い方: python3 tts_all.py lines.json 出力.wav モデル名"""
import base64, json, sys, urllib.request, wave
L, OUT, M = json.load(open(sys.argv[1])), sys.argv[2], sys.argv[3]
text = "\n\n".join(L)
if "3.8" not in M:                                                       # 指示文は台本と同じ言語にする（日本語で指示すると英語の台本を訳して読んでしまう）
    text = ("Read this in English as a bright, fast-paced explainer narration, with a one-second pause between paragraphs:\n\n" if text.isascii() else "明るくテンポのよい解説ナレーションで、段落の間は1秒あけて読んでください:\n\n") + text
body = {"contents": [{"parts": [{"text": text}]}], "generationConfig": {"responseModalities": ["AUDIO"], "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": "Puck"}}}}}
try:
    r = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{M}:generateContent", json.dumps(body).encode(), {"Content-Type": "application/json"})
    raw = base64.b64decode(json.load(urllib.request.urlopen(r, timeout=100))["candidates"][0]["content"]["parts"][0]["inlineData"]["data"])
except Exception as e: sys.exit(f"{M} {e} {getattr(e, 'read', lambda: b'')().decode()[:900]}")
if raw[:4] == b"RIFF": open(OUT, "wb").write(raw)
else:
    with wave.open(OUT, "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000); w.writeframes(raw)
