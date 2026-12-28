"""Geminiの無料枠がないときの声（Kokoro、Apache 2.0）。モデルを置いたフォルダで実行: python3 kokoro_tts.py en|ja
準備: pip install kokoro-onnx soundfile pyopenjtalk jaconv mojimoji addict regex ; pip install --ignore-requires-python --no-deps misaki==0.9.4
モデル: github.com/thewh1teagle/kokoro-onnx の releases/model-files-v1.0（kokoro-v1.0.onnx, voices-v1.0.bin）"""
import json,sys,soundfile as sf,numpy as np
from kokoro_onnx import Kokoro
k=Kokoro("kokoro-v1.0.onnx","voices-v1.0.bin")
import os
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+"/"
def clean(p):
    p=p.split('_')[0].split('^')[0].rstrip('-j') if any(c in p for c in '_^') else p
    for a,b in (('ᶃ','ɡʲ'),('ᶄ','kʲ'),('ᶉ','ɾʲ'),('ᶀ','bʲ'),('ᶆ','mʲ'),('ᶈ','pʲ'),('ᶇ','ɲ'),('g','ɡ')): p=p.replace(a,b)
    return p
def go(d,f,v,lang,sp,g=None,fix=()):
    L=json.load(open(R+f))
    for i,l in enumerate(L):
        for a,b in fix:l=l.replace(a,b)
        if g: 
            p,_=g(l); p=clean(p); print(p); x,sr=k.create(p,voice=v,speed=sp,is_phonemes=True)
        else: x,sr=k.create(l,voice=v,speed=sp,lang=lang)
        ix=np.where(abs(x)>.01)[0]; x=x[max(0,ix[0]-700):ix[-1]+2500]
        sf.write(f"{d}/t{i}.wav",x,24000,subtype="PCM_16"); print(d,i,round(len(x)/24000,2))
w=sys.argv[1]
if w!="ja":
    fix=[("U.S.","U S")]
    go("4en","04_genzei_neage/lines_en.json","am_michael","en-us",1.12,None,fix+[("108 yen","one hundred eight yen"),("111 yen","one hundred eleven yen")])
    go("5en","05_price_test/lines_en.json","am_michael","en-us",1.08,None,fix)
if w!="en":
    from misaki import ja
    go("5ja","05_price_test/lines_ja.json","jm_kumo","ja",1.08,ja.JAG2P(version="pyopenjtalk"),[("およそ23%","およそ、二十三パーセント")])
