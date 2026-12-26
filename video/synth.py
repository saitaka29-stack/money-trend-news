"""音の部品（すべて合成・素材なし）。はみ出した余韻は先頭へ回し、ループでつながる"""
import json,wave,numpy as np
SR=48000; rng=np.random.default_rng(1)
T=lambda d:np.arange(int(d*SR))/SR
hz=lambda n:440*2**(n/12)
class Mix:
    def __init__(s,total): s.N=int(round(total*SR)); s.b=np.zeros((s.N,2))
    def add(s,x,at,g=1,pan=0):
        i=(int(at*SR)+np.arange(len(x)))%s.N
        np.add.at(s.b[:,0],i,x*g*(1-max(0,pan))); np.add.at(s.b[:,1],i,x*g*(1+min(0,pan)))
    def save(s,p):
        m=np.tanh(s.b*1.25); m/=abs(m).max()/.89
        w=wave.open(p,'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((m*32767).astype('<i2').tobytes()); w.close()
def coin(f,d=.7):
    x=T(d); return sum(a*np.sin(2*np.pi*f*m*x)*np.exp(-x*k) for m,a,k in[(1,1,7),(2.01,.5,10),(2.76,.45,14),(5.4,.25,24)])*np.minimum(1,x*900)
def boom(d=1.1,f=46): x=T(d); return np.sin(2*np.pi*(f*x+4.5*(1-np.exp(-x*22))))*np.exp(-x*4.2)
def lp(x,k): return np.convolve(x,np.ones(k)/k,'same')
def noise(d): return rng.standard_normal(int(d*SR))
def whoosh(d,k=16,peak=.7):
    n=lp(noise(d),k); u=np.linspace(0,1,len(n)); return n*np.where(u<peak,(u/peak)**2,((1-u)/(1-peak))**1.5)
def tick(f=2400): x=T(.03); return np.sin(2*np.pi*f*x)*np.exp(-x*220)
def pluck(n,d=.35): x=T(d); f=hz(n); return (np.sin(2*np.pi*f*x)+.35*np.sin(4*np.pi*f*x)+.15*np.sin(6*np.pi*f*x))*np.exp(-x*9)*np.minimum(1,x*400)
def bass(n,d=.22): x=T(d); f=hz(n); return (np.sin(2*np.pi*f*x)+.3*np.sin(4*np.pi*f*x))*np.exp(-x*9)*np.minimum(1,x*300)
def hat(): return (lambda n:n-lp(n,4))(noise(.05))*np.exp(-T(.05)*90)
def kick(): x=T(.2); return np.sin(2*np.pi*(52*x+2.2*(1-np.exp(-x*40))))*np.exp(-x*16)
