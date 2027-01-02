"""回数制限のないローカル音声。日本語=VOICEVOX（春日部つむぎ）、英語=Kokoro。文ごとに t0.wav〜 を作る。
使い方: python3 tts_local.py lines.json 作業フォルダ ja|en 道具フォルダ   （道具フォルダに vv/ と ko/ を置く。README参照）
VOICEVOXは説明文に「VOICEVOX:春日部つむぎ」のクレジットが必要"""
import glob, json, os, subprocess, sys
L, W, LANG, TOOL = json.load(open(sys.argv[1])), *sys.argv[2:5]
if LANG == "ja":
    from voicevox_core.blocking import Onnxruntime, OpenJtalk, Synthesizer, VoiceModelFile
    s = Synthesizer(Onnxruntime.load_once(filename=glob.glob(f"{TOOL}/vv/**/libvoicevox_onnxruntime.so", recursive=True)[0]), OpenJtalk(glob.glob(f"{TOOL}/vv/open_jtalk_dic*[0-9]")[0]))
    with VoiceModelFile.open(f"{TOOL}/vv/0.vvm") as m: s.load_voice_model(m)
    def say(i, x):
        q = s.create_audio_query(x, 8); q.speed_scale = float(os.environ.get("SPEED", 1.13)); q.intonation_scale = 1.25; q.pause_length_scale = .7
        print(i, q.kana or s.create_audio_query(x, 8))
        open(f"{W}/n{i}.wav", "wb").write(s.synthesis(q, 8))
else:
    import soundfile as sf
    from kokoro_onnx import Kokoro
    k = Kokoro(f"{TOOL}/ko/k.onnx", f"{TOOL}/ko/v.bin")
    def say(i, x): a, r = k.create(x, voice="am_michael", speed=1.05, lang="en-us"); sf.write(f"{W}/n{i}.wav", a, r)
cut = "silenceremove=start_periods=1:start_threshold=-45dB:start_silence="
for i, x in enumerate(L):
    say(i, x)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{W}/n{i}.wav", "-af", f"{cut}0.03,areverse,{cut}0.1,areverse", "-ar", "24000", "-ac", "1", "-c:a", "pcm_s16le", f"{W}/t{i}.wav"], check=True)
