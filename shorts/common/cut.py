"""python3 cut.py in.wav outdir tempo a-b[+c-d] ...  文ごとに切り、文中の長い間を詰める"""
import subprocess,sys,wave,numpy as np
src,out,tp=sys.argv[1:4]
for i,s in enumerate(sys.argv[4:]):
    a,b=s.split('-')
    subprocess.run(["ffmpeg","-y","-loglevel","error","-ss",a,"-to",b,"-i",src,"-af",f"atempo={tp}","-ar","24000","-ac","1",f"{out}/r{i}.wav"],check=True)
    w=wave.open(f"{out}/r{i}.wav"); x=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(float)
    n=240; e=np.array([np.sqrt(np.mean(x[k:k+n]**2)) for k in range(0,len(x)-n,n)]); q=e<np.percentile(e,95)*.035
    v=np.where(~q)[0]; lo,hi=max(0,v[0]-3),min(len(q),v[-1]+10); keep=[];run=0
    M=26  # 文中の間は最大0.26秒
    k=lo
    while k<hi:
        if q[k]:
            j=k
            while j<hi and q[j]: j+=1
            L=j-k
            keep+= list(range(k,j)) if L<=M else list(range(k,k+M//2))+list(range(j-M//2,j)); k=j
        else: keep.append(k); k+=1
    # 継ぎ目は無音なので短いフェードだけ
    y=np.concatenate([x[k*n:(k+1)*n] for k in keep]); f=120; y[:f]*=np.linspace(0,1,f); y[-f:]*=np.linspace(1,0,f)
    with wave.open(f"{out}/t{i}.wav","wb") as w: w.setnchannels(1);w.setsampwidth(2);w.setframerate(24000);w.writeframes(y.astype(np.int16).tobytes())
