import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')); from synth import *
D=os.path.dirname(os.path.abspath(__file__)); tl=json.load(open(D+'/timeline.json')); m=Mix(tl['total'])
h,z=tl['hook'],tl['zoomEnd']
m.add(boom(),0,.7); [m.add(coin(hz(n+12),.9),.06*k,.16) for k,n in enumerate([0,4,7,12])]
m.add(boom(.5),1.2,.4)
t=h                                                         # 枚数が増えるほど速い刻み＋心音
while t<z: p=(t-h)/(z-h); m.add(tick(1500+1700*p),t,.16+.08*p,.3*np.sin(t*5)); t+=.16-.105*p
t=h
while t<z: p=(t-h)/(z-h); m.add(kick(),t,.7); m.add(kick(),t+.16,.35); t+=.8-.35*p
x=T(z-h); u=x/x[-1]; ph=2*np.pi*np.cumsum(82*2**(2.6*u))/SR
m.add((np.sin(ph)+.5*np.sin(1.003*ph)+.3*np.sin(1.5*ph))*u**1.8*np.minimum(1,(1-u)*60),h,.10); m.add(whoosh(1.1,14,.92),z-1,1.1)
m.add(boom(1.6,40),z,1.0)
for k in range(4): m.add(kick(),tl['still']+k*.32,.45); m.add(tick(900),tl['still']+k*.32,.3)
for k,n in enumerate([0,7,12,16,19,24]): m.add(coin(hz(n+7),1.2),tl['find']+.05*k,.17)
m.add(boom(1.0),tl['find'],.6)
m.add(boom(1.8,38),tl['years'],1.0)
for n in(-24,-21,-17,-12): m.add(np.sin(2*np.pi*hz(n)*T(2.6))*np.exp(-T(2.6)*1.4)*np.minimum(1,T(2.6)*60),tl['years'],.12)
m.add(whoosh(tl['total']-tl['back'],20,.88),tl['back'],1.4); m.save(D+'/audio.wav')
