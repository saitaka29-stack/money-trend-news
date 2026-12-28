"""切り分けた声を文字起こしして台本と見比べる。 使い方: python3 check_voice.py フォルダ（t0〜t6.wav）"""
import base64, json, subprocess, sys, urllib.request
from concurrent.futures import ThreadPoolExecutor
P = sys.argv[1]
parts = [{"text": "Each audio clip below is numbered. Transcribe each clip verbatim in its own language, one line per clip, exactly what is audible, including repeated or cut-off words."}]
for i in range(7): parts += [{"text": f"clip {i}"}, {"inlineData": {"mimeType": "audio/wav", "data": base64.b64encode(open(f"{P}/t{i}.wav", "rb").read()).decode()}}]
for m in ("gemini-3.7-flash", "gemini-3.6-flash", "gemini-3.5-flash-lite", "gemini-3.1-flash-lite", "gemini-3-flash-preview", "gemini-3.8-flash"):
    try:
        r = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent", json.dumps({"contents": [{"parts": parts}]}).encode(), {"Content-Type": "application/json"})
        print(P, m); print(json.load(urllib.request.urlopen(r, timeout=90))["candidates"][0]["content"]["parts"][-1]["text"]); break
    except Exception as e: print(m, e)
