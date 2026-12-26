import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')); from synth import *
D=os.path.dirname(os.path.abspath(__file__)); tl=json.load(open(D+'/timeline.json')); m=Mix(tl['total'])
st=[s['t'] for s in tl['st']]; root=[0,0,5,7,9,5,7,0,-4]   # 時代ごとのコード
for b in range(int(tl['total']/.5)):                       # 120BPM。1拍＝コイン1枚
    t=b*.5; i=sum(t>=s-.01 for s in st); r=root[i] if t<tl['back'] else 0; third=4 if r not in(9,) else 3
    m.add(kick(),t,.5); m.add(hat(),t+.25,.16,.2)
    m.add(bass(r-36+(12 if r<0 else 0)),t,.34); m.add(bass(r-24),t+.25,.16)
    m.add(coin(hz(12+[0,4,7,12][b%4]+r%12-(12 if r%12>6 else 0)),.45),t,.12,.2*(-1)**b)
    m.add(pluck(r-12+[0,third,7,third][b%4]),t+.25,.09,-.3)
for i,s in enumerate(st):
    m.add(whoosh(.75),s-.05,.95); m.add(boom(1.0),s+.45,.7 if i>=6 else .45)
    for k,n in enumerate([0,4,7,12]): m.add(coin(hz(n+12+(0 if i<6 else 5)),.8),s+.45+.05*k,.12)
m.add(whoosh(1.5,22,.6),tl['back'],1.2); m.save(D+'/audio.wav')
