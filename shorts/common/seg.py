"""all.wav を7文に切り、句の時刻を測る（文字数から位置を推定＋無音の長さ）。 python3 seg.py W 速さ"""
import json,re,subprocess,sys,wave,numpy as np,pykakasi
W,K=sys.argv[1],sys.argv[2];R=24000;kk=pykakasi.kakasi()
subprocess.run(["ffmpeg","-y","-loglevel","error","-i",f"{W}/all.wav","-af",f"atempo={K}","-ar",str(R),"-ac","1",f"{W}/fast.wav"],check=True)
w=wave.open(f"{W}/fast.wav");x=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(float)
h=R//100;v=np.array([np.sqrt(np.mean((x[k:k+h]/32768)**2)) for k in range(0,len(x)-h,h)]);q=v<max(.008,.06*np.percentile(v,90))
L=json.load(open(f"{W}/lines.json"));JA=any("ぁ"<=c<="ん" for c in L[0])
SP={"1億3613万円":"いちおくさんぜんろっぴゃくじゅうさんまんえん","1億4000万円":"いちおくよんせんまんえん","5000万円":"ごせんまんえん","5億円":"ごおくえん","4軒":"よんけん","1軒":"いっけん","23区":"にじゅうさんく","もう1つ":"もうひとつ","1つ":"ひとつ","1部屋":"ひとへや","2026年10月":"にせんにじゅうろくねんじゅうがつ","1980年":"せんきゅうひゃくはちじゅうねん","3200万ドル":"さんぜんにひゃくまんどる","1908年":"せんきゅうひゃくはちねん","1万円":"いちまんえん","200円":"にひゃくえん","9800円":"きゅうせんはっぴゃくえん","4000円":"よんせんえん","Temu":"てむ","12年":"じゅうにねん","2%":"にぱーせんと","1万2000トン":"いちまんにせんとん","1941年":"せんきゅうひゃくよんじゅういちねん","2024年":"にせんにじゅうよねん","45トン":"よんじゅうごとん","250倍":"にひゃくごじゅうばい"}
SE={"1941":"nineteen fortyone","12,000":"twelve thousand","2024":"twenty twentyfour","45":"fortyfive","250":"two hundred and fifty"}
def wt(s):
    for a,b in sorted((SP if JA else SE).items(),key=lambda z:-len(z[0])):s=s.replace(a,b)
    return len(re.sub(r"[^ぁ-んー]","","".join(z["hira"] for z in kk.convert(s)))) if JA else len(re.sub(r"[^A-Za-z]","",s))
def gaps(a,b,m=3):
    g=[];s=None
    for k in range(a,b):
        if q[k] and s is None:s=k
        if not q[k] and s is not None:
            if k-s>=m:g.append((s,k))
            s=None
    return g
on=np.where(~q)[0];A,B=int(on[0]),int(on[-1])+1
def fit(a,b,ws,g,lam):
    """ws の比になるように、隙間 g から len(ws)-1 個を選ぶ"""
    n=len(ws)
    if n==1:return []
    if len(g)<n-1:return None
    quiet=sum(z[1]-z[0] for z in g);sp=(b-a-quiet)/sum(ws);cum=lambda p:p-a-sum(min(z[1],p)-z[0] for z in g if z[0]<p)
    best={(-1,0):(0,[])}
    for i in range(1,n):
        nb={}
        for j,z in enumerate(g):
            for (k,_),(c,pa) in best.items():
                if k<j:
                    d=cum(z[0])-(cum(g[k][1]) if k>=0 else 0);e=ws[i-1]*sp;cc=c+((d-e)/(e*.25+8))**2-lam*min(z[1]-z[0],60)/10
                    if (j,i) not in nb or cc<nb[(j,i)][0]:nb[(j,i)]=(cc,pa+[z])
        best=nb
    o=None
    for (k,_),(c,pa) in best.items():
        d=cum(b)-cum(g[k][1]);e=ws[-1]*sp;cc=c+((d-e)/(e*.25+8))**2
        if o is None or cc<o[0]:o=(cc,pa)
    return o[1]
top=fit(A,B,[wt(s) for s in L],gaps(A,B,12),.5);print(W,"文の間",[z[1]-z[0] for z in top])
E=[A]+[z[1] for z in top];F=[z[0] for z in top]+[B];P=[]
for i,(a,b,s) in enumerate(zip(E,F,L)):
    parts=[p for p in re.split(r"[、。?？]|,(?!\d)|\.(?!\d)",s) if p.strip()];n=len(parts);ws=[wt(p) for p in parts];cuts=[]
    for j in range(1,n):                       # 推定位置の近くで一番よい切れ目。隙間がなければ一番静かな所
        e=a+(b-a)*sum(ws[:j])/sum(ws);lo=cuts[-1][1]+8 if cuts else a+8;c=[z for z in gaps(a,b,4) if z[0]>=lo and abs((z[0]+z[1])/2-e)<45]
        if c:cuts.append(max(c,key=lambda z:min(z[1]-z[0],40)-abs((z[0]+z[1])/2-e)*.6))
        else:l=max(lo,int(e)-10);k=l+int(np.argmin(v[l:max(l+1,int(e)+10)]));cuts.append((k,k))
    st=[a]+[z[1] for z in cuts];en=[z[0] for z in cuts]+[b];ps=[];out=[];t=0
    for j,(c,d) in enumerate(zip(st,en)):
        cl,cr=j>0 and cuts[j-1][0]==cuts[j-1][1],j<n-1 and cuts[j][0]==cuts[j][1]
        y=x[max(0,c*h-(0 if cl else int(.03*R))):min(len(x),d*h+(0 if cr else int(.05*R)))].copy();m=int(.01*R)
        if not cl:y[:m]*=np.linspace(0,1,m)
        if not cr:y[-m:]*=np.linspace(1,0,m)
        ps.append([round(t,3),round(t+len(y)/R,3)]);out.append(y);t+=len(y)/R
        if j<n-1 and not cr:out.append(np.zeros(int(.09*R)));t+=.09
    y=np.concatenate(out);P.append(ps);print(" ",i,round(len(y)/R,2),"速さ%.1f"%(sum(ws)/(len(y)/R)),[(round(f-e,2),p[:9],(z[1]-z[0]) if z else "") for (e,f),p,z in zip(ps,parts,cuts+[None])])
    with wave.open(f"{W}/t{i}.wav","wb") as o:o.setnchannels(1);o.setsampwidth(2);o.setframerate(R);o.writeframes(y.astype(np.int16).tobytes())
json.dump(P,open(f"{W}/phrases.json","w"))
