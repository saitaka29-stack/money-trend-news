"""効果音とBGMを合成（素材なし＝著作権フリー）。1日ごとに音程が上がる"""
import json,wave,numpy as np
SR=48000; tl=json.load(open('timeline.json')); st=[];t=tl['hook']
for d in tl['days']: st.append(t); t+=d
END=t; N=int(round((END+tl['outro'])*SR)); L=np.zeros(N); R=np.zeros(N); rng=np.random.default_rng(1)
def add(x,at,g=1,pan=0):
    i=int(at*SR); idx=(i+np.arange(len(x)))%N       # はみ出した余韻は先頭へ＝ループでつながる
    np.add.at(L,idx,x*g*(1-max(0,pan))); np.add.at(R,idx,x*g*(1+min(0,pan)))
T=lambda d:np.arange(int(d*SR))/SR
def coin(f,d=.7):
    x=T(d); return sum(a*np.sin(2*np.pi*f*m*x)*np.exp(-x*k) for m,a,k in[(1,1,7),(2.01,.5,10),(2.76,.45,14),(5.4,.25,24)])*np.minimum(1,x*900)
def boom(d=1.1,f=48): x=T(d); return np.sin(2*np.pi*(f*x+26*(1-np.exp(-x*22))/6))*np.exp(-x*4.2)
def noise(d): return rng.standard_normal(int(d*SR))
def lp(x,k): return np.convolve(x,np.ones(k)/k,'same')
def whoosh(d,k=14): n=lp(noise(d),k); e=np.linspace(0,1,len(n))**2.5; e[-int(.02*SR):]*=np.linspace(1,0,int(.02*SR)); return n*e
def thud(): x=T(.12); return np.sin(2*np.pi*150*x)*np.exp(-x*40)+lp(noise(.12),5)*np.exp(-x*70)*.5
penta=[0,2,4,7,9]; hz=lambda n:440*2**(n/12)
note=lambda i:hz(penta[i%5]+12*(i//5)-12)
def chord(ns,d):
    x=T(d); y=sum(np.sin(2*np.pi*hz(n)*x)+.3*np.sin(4*np.pi*hz(n)*x+.5) for n in ns); return y*np.minimum(1,x/.01)*np.exp(-x*1.6)
# フック
add(boom(),.0,.55); add(coin(hz(7)),.0,.16); add(thud(),.9,.5); add(coin(hz(0)),.9,.14); add(thud(),1.5,.5); add(coin(hz(12)),1.5,.2)
add(whoosh(.45),tl['hook']-.45,1.0)
for i,s in enumerate(st):
    d=i+1; big=d in tl['big']
    f=note(min(i,24)) if i<25 else note(24)*2**((i-24)/12)
    hit=s+(.17 if 1<d<8 else 0)
    add(coin(min(f,3400)),hit,.24*(1 if i<15 else .75),pan=.25*(-1)**i); add(thud(),hit,.45)
    if big: add(boom(1.3,44),s,.75); add(chord([-12,-5,0,4,7] if d not in(10,15) else [-12,-9,-5],1.6),s,.05)
    if big: add(whoosh(.35,22),s-.35,.9)
# 10日目・15日目は「まだこれだけ」の間、21日目は逆転
for k,n in enumerate([0,4,7,12,16]): add(coin(hz(n)),st[20]+.08*k,.16)
for k,n in enumerate([0,4,7,12,16,19,24]): add(coin(hz(n),1.2),st[29]+.09*k,.16)
# 低いパルス：後半ほど細かく
t=tl['hook']
while t<st[29]:
    x=T(.22); p=(t-tl['hook'])/(st[29]-tl['hook']); add(np.sin(2*np.pi*55*x)*np.exp(-x*16),t,.16+.2*p); add(lp(noise(.04),2)*np.exp(-T(.04)*120),t+.1,.05+.1*p); t+=.40-.2*p
# 上昇音（16日目→30日目）
x=T(st[29]-st[15]); u=x/x[-1]; ph=2*np.pi*np.cumsum(110*2**(2*u))/SR
add((np.sin(ph)+.4*np.sin(2.005*ph))*u**2,st[15],.07)
add(whoosh(tl['outro']-.1,30),END+.05,1.2)
m=np.stack([L,R],1); m=np.tanh(m*1.25); m/=abs(m).max()/.89
w=wave.open('audio.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((m*32767).astype('<i2').tobytes()); print(N/SR)
