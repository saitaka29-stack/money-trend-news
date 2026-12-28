import numpy as np,json,glob,os,wave,onnxruntime as ort
v={os.path.basename(f)[:-4]:np.fromfile(f,np.float32).reshape(-1,1,256) for f in glob.glob("pk/node_modules/kokoro-js/voices/am_*.bin")}
np.savez("voices.npz",**v); os.replace("voices.npz","voices.bin")
from kokoro_onnx import Kokoro
k=Kokoro.from_session(ort.InferenceSession("kokoro.onnx"),"voices.bin")
L=json.load(open("en.json")); full=[]
for i,l in enumerate(L):
    l=l.replace("131 billion dollars","one hundred thirty-one billion dollars").replace("69","sixty-nine").replace("Only 11","Only eleven")
    a,sr=k.create(l,voice="am_puck",speed=1.06,lang="en-us")
    ix=np.where(abs(a)>.012)[0]; a=a[max(0,ix[0]-600):ix[-1]+1800]
    print(i,sr,len(a)/sr)
    with wave.open(f"EN/t{i}.wav","wb") as w: w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes((np.clip(a,-1,1)*32000).astype(np.int16).tobytes())
    full.append(np.r_[a,np.zeros(sr//2)])
a=np.concatenate(full)
with wave.open("en.wav","wb") as w: w.setnchannels(1);w.setsampwidth(2);w.setframerate(24000);w.writeframes((np.clip(a,-1,1)*32000).astype(np.int16).tobytes())
