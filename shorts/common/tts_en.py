"""英語の台本を Cloudflare Workers AI の Aura-2 で1文ずつ音声にする（t0.wav…）。
使い方: python3 tts_en.py lines.json 作業フォルダ [声] [速さ]   環境変数 CLOUDFLARE_ACCOUNT_ID が必要"""
import json, os, subprocess, sys, urllib.request, wave
L, W = json.load(open(sys.argv[1])), sys.argv[2]
VOICE = sys.argv[3] if len(sys.argv) > 3 else "apollo"; TEMPO = sys.argv[4] if len(sys.argv) > 4 else "1.08"
U = f"https://api.cloudflare.com/client/v4/accounts/{os.environ['CLOUDFLARE_ACCOUNT_ID']}/ai/run/@cf/deepgram/aura-2-en"
cut = "silenceremove=start_periods=1:start_threshold=-42dB:start_silence="
for i, s in enumerate(L):
    q = json.dumps(dict(text=s, speaker=VOICE, encoding="linear16", container="wav", sample_rate=24000)).encode()
    r = urllib.request.Request(U, q, {"Content-Type": "application/json", "User-Agent": "curl/8"})
    open(f"{W}/n{i}.wav", "wb").write(urllib.request.urlopen(r, timeout=60).read())
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{W}/n{i}.wav", "-af", f"{cut}0.03,areverse,{cut}0.12,areverse,atempo={TEMPO}", "-ar", "24000", "-ac", "1", f"{W}/t{i}.wav"], check=True)
    print(i, round(wave.open(f"{W}/t{i}.wav").getnframes() / 24000, 2))
