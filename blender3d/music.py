import numpy as np, wave, sys
sr=44100; T=57.6; N=int(sr*T); rg=np.random.default_rng(4)
def put(b,x,t,g=1):
    i=int(t*sr); 
    if i<len(b): n=min(len(x),len(b)-i); b[i:i+n]+=x[:n]*g
def tt(d): return np.arange(int(sr*d))/sr
def lp(x,k): 
    w=np.hanning(k); return np.convolve(x,w/w.sum(),'same')
def kick(): t=tt(.32); return np.sin(2*np.pi*(48*t+ 9*(1-np.exp(-t*28))))*np.exp(-t*11)
def snare(): t=tt(.22); return .55*lp(rg.normal(size=len(t)),5)*2*np.exp(-t*19)+.4*np.sin(2*np.pi*185*t)*np.exp(-t*24)
def hat(d=.05): t=tt(d); n=rg.normal(size=len(t)); return (n-lp(n,9))*np.exp(-t*70)
def ep(f,d): t=tt(d); return (np.sin(2*np.pi*f*t+.9*np.exp(-t*4)*np.sin(2*np.pi*2*f*t))+.25*np.sin(2*np.pi*f*1.003*t))*np.exp(-t*1.5)*np.minimum(1,t*90)
def bass(f,d): t=tt(d); return np.tanh(1.5*np.sin(2*np.pi*f*t))*np.exp(-t*1.8)*np.minimum(1,t*120)
m=np.zeros(N); beat=1/1.1; h=lambda n:440*2**((n-69)/12)
ch=[([57,60,64,67],33),([53,57,60,64],29),([50,57,60,65],38),([52,56,59,62],28)]
for bar in range(int(T/(beat*4))+1):
    t0=bar*beat*4; c,b=ch[bar%4]
    for off in (0,1.5): 
        for i,n in enumerate(c): put(m,ep(h(n),2.2),t0+off*beat+.012*i,.075)
    for off,g in ((0,.34),(1.5,.22),(2.5,.26)): put(m,bass(h(b),.75),t0+off*beat,g)
    for off in (0,1.25,2.5): put(m,kick(),t0+off*beat,.6)
    for off in (1,3): put(m,snare(),t0+off*beat,.34)
    for k in range(16): put(m,hat(),t0+k*beat/4+(.02 if k%2 else 0),.09 if k%2 else .14)
g=np.ones(N); t=np.arange(N)/sr; g[(t>39.95)&(t<42.0)]=0; g*=np.minimum(1,t/.05)*np.clip((T-t)/1.2,0,1)
g=lp(g,1500); m*=g
s=np.zeros(N)
def thud(): t=tt(.35); return np.sin(2*np.pi*70*t)*np.exp(-t*14)+.4*lp(rg.normal(size=len(t)),7)*np.exp(-t*45)
def pop(): t=tt(.3); return .7*np.sin(2*np.pi*(300*t+500*t*t))*np.exp(-t*30)+.5*lp(rg.normal(size=len(t)),4)*np.exp(-t*16)
def tick(f): t=tt(.16); return np.sin(2*np.pi*f*t)*np.exp(-t*28)
def whoosh(d=.45): t=tt(d); return lp(rg.normal(size=len(t)),14)*np.sin(np.pi*t/d)**2*2.4
def buzz(): t=tt(.38); return np.sign(np.sin(2*np.pi*118*t))*np.exp(-t*4)*.4
def scratch(): t=tt(.38); f=900*np.abs(np.sin(2*np.pi*3.2*t))+120; return np.sin(2*np.pi*np.cumsum(f)/sr)*lp(1+.8*rg.normal(size=len(t)),3)*np.sin(np.pi*t/.38)*.6
for a,x,v in [(2.74,pop(),.5),(5.86,whoosh(),.35),(18.14,thud(),.9),(20.24,thud(),.7),(20.28,pop(),.5),(26.45,thud(),.6),(29.12,whoosh(.7),.45),(30.62,pop(),.6),(30.75,whoosh(),.35),(39.9,scratch(),.45),(45.5,buzz(),.38),(54.8,whoosh(),.3)]: put(s,x,a,v)
for i,a in enumerate((43.45,43.8,44.15,44.5,44.85)): put(s,tick(880*2**(i*2/12)),a,.22)
for i,f in enumerate((523,659,784,1046)): put(s,tick(f)+0,20.34+.08*i,.25)
def save(p,x,pk):
    x=x/np.abs(x).max()*pk; w=wave.open(p,'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((x*32767).astype('<i2').tobytes()); w.close()
save('voiceover/beat.wav',m,.8); save('voiceover/sfx.wav',s,.75); print('ok')
