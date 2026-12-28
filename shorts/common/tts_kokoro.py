"""手元の音声AI（Kokoro）で7文を読む。使い方: python3 tts_kokoro.py en|ja lines.json 出力フォルダ [声] [速さ]
作業フォルダに kokoro.onnx（npm kokoro-q8-shards の part0〜5 を連結）と pk/node_modules/kokoro-js/voices が必要"""
import numpy as np,json,glob,os,sys,wave,onnxruntime as ort
from kokoro_onnx import Kokoro
la,src,O=sys.argv[1:4]; voice=sys.argv[4] if len(sys.argv)>4 else {"en":"am_puck","ja":"jm_kumo"}[la]; sp=float(sys.argv[5]) if len(sys.argv)>5 else 1.06
np.savez(f"{O}/v.npz",**{voice:np.fromfile(f"pk/node_modules/kokoro-js/voices/{voice}.bin",np.float32).reshape(-1,1,256)})
k=Kokoro.from_session(ort.InferenceSession("kokoro.onnx"),f"{O}/v.npz")
if la=="ja":
    import types; sys.modules.setdefault("fugashi",types.SimpleNamespace(Tagger=None))  # pyopenjtalk版では使わない
    from misaki import ja; g=ja.JAG2P(version='pyopenjtalk')
def fix(p):  # 後ろ半分は高低の記号なので捨て、モデルにない記号を置きかえる
    p=p[:len(p)//2]
    for a,b in {"g":"ɡ","ᶄ":"kj","ᶃ":"ɡj","ᶉ":"rj","ᶆ":"mj","ᶈ":"pj","ᶀ":"bj","ᶂ":"hj","ƫ":"tj","ᶁ":"dj"}.items(): p=p.replace(a,b)
    print(p); return p
for i,l in enumerate(json.load(open(src))):
    if la=="ja": ph=fix(g(l)[0]); a,sr=k.create(ph,voice=voice,speed=sp,is_phonemes=True)
    else: a,sr=k.create(l,voice=voice,speed=sp,lang="en-us")
    ix=np.where(abs(a)>.012)[0]; a=a[max(0,ix[0]-600):ix[-1]+1800]
    print(i,round(len(a)/sr,2))
    with wave.open(f"{O}/t{i}.wav","wb") as w: w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((np.clip(a,-1,1)*32000).astype(np.int16).tobytes())
