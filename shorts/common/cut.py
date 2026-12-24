"""all.wav を文ごとに切り、文中の長い間を詰めて t0.wav〜t6.wav にする。
使い方: python3 cut.py 作業フォルダ 間の上限秒 速さ 切れ目の秒,…(6個)   例: python3 cut.py W .3 1.1 5.2,9.4,14.2,20.1,27.6,33.1"""
import sys,wave,subprocess,numpy as np
W,CAP,SP=sys.argv[1],float(sys.argv[2]),sys.argv[3]; cuts=[float(x) for x in sys.argv[4].split(",")]
w=wave.open(f"{W}/all.wav"); R=w.getframerate(); x=np.frombuffer(w.readframes(w.getnframes()),np.int16).reshape(-1,w.getnchannels())[:,0]
def keep(seg):
    h=R//100; n=len(seg)//h; r=np.sqrt((seg[:n*h].reshape(n,h).astype(float)**2).mean(1)); on=r>170
    idx=np.where(on)[0]; a=max(0,idx[0]-4); b=min(n,idx[-1]+12); out=[]; i=a
    while i<b:
        j=i
        while j<b and on[j]==on[i]: j+=1
        if not on[i] and (j-i)*.01>CAP and j<b:
            k=int(CAP*50); out+=[seg[i*h:(i+k)*h],seg[(j-k)*h:j*h]]
        else: out.append(seg[i*h:j*h])
        i=j
    y=np.concatenate(out).astype(float); f=R//100; y[:f]*=np.linspace(0,1,f); y[-f:]*=np.linspace(1,0,f); return y.astype(np.int16)
b=[0]+cuts+[len(x)/R]
for i in range(7):
    y=keep(x[int(b[i]*R):int(b[i+1]*R)])
    with wave.open(f"{W}/c{i}.wav","wb") as o: o.setnchannels(1);o.setsampwidth(2);o.setframerate(R);o.writeframes(y.tobytes())
    subprocess.run(["ffmpeg","-y","-loglevel","error","-i",f"{W}/c{i}.wav","-af",f"atempo={SP}","-ar","24000","-ac","1",f"{W}/t{i}.wav"],check=True)
