# Beat and effects for Fresh Grad: python blender3d/ep4_music.py
import json
J=json.load(open('ep4/times.json')); ST={}; t_=0
for k,v in J.items(): ST[k]=t_; t_+=v[0]
nm=open('blender3d/newyear_music.py',encoding='utf8').read(); snd=nm[nm.index('def boom('):nm.index('Z=lambda')]   # same sound makers as the New Year special
mute=[('e00',0,1.3),('e01',0,3.2),('e02',1.55,2.6),('e08',2.5,9),('e09',0,3.8),('e10',0,5.5),('e11',0,4.5),('e19',0,1.9),('e20',.95,3.6),('e21',5.75,9)]
src=open('blender3d/music.py',encoding='utf8').read()
src=src.replace('T=57.6;',f'T={t_:.2f};').replace("g[(t>39.95)&(t<42.0)]=0","g["+"|".join(f"((t>{ST[k]+a:.2f})&(t<{ST[k]+b:.2f}))" for k,a,b in mute)+"]=0").replace("np.clip((T-t)/1.2,0,1)","np.clip((T-t)/.3,0,1)")
a,b=src.split('for a,x,v in [(2.74',1)[0],src[src.index('def save('):]
new=snd+'''
def key(f,d=1.8): t=tt(d); return (np.sin(2*np.pi*f*t)+.35*np.sin(4*np.pi*f*t)*np.exp(-t*4))*np.exp(-t*2.2)*np.minimum(1,t*120)
def growl(d=1.15): t=tt(d); f=62+26*np.sin(2*np.pi*2.3*t)+12*np.sin(2*np.pi*7*t); return np.tanh(3*np.sin(2*np.pi*np.cumsum(f)/sr)*(1+.7*lp(rg.normal(size=len(t)),220)*12))*np.sin(np.pi*t/d)**.5*.6
def clink(): t=tt(.22); return sum(np.sin(2*np.pi*f*t)*g for f,g in((2650,1),(4120,.6),(6300,.3)))*np.exp(-t*26)*.4
def ring(): t=tt(.9); return np.sign(np.sin(2*np.pi*(880+180*(np.sin(2*np.pi*22*t)>0))*t))*.16*(np.sin(2*np.pi*1.1*t)>-.2)
def bite(): t=tt(.13); return lp(rg.normal(size=len(t)),3)*np.exp(-t*30)
def snore(): t=tt(1.0); return lp(rg.normal(size=len(t)),40)*4*np.sin(np.pi*t)**2*(1+.6*np.sign(np.sin(2*np.pi*34*t)))*.5
def boing(): t=tt(.5); return np.sin(2*np.pi*np.cumsum(180+170*np.sin(2*np.pi*11*t)*np.exp(-t*5)+260*t)/sr)*np.exp(-t*6)
Z=lambda k,x: ST[k]+x
E=[('e00',.13,thud(),1.0),('e00',.14,boom(.5),.5),('e01',2.95,cricket(),.14),('e02',0,whoosh(),.25),('e02',1.6,whoosh(.3),.4),('e02',1.88,thud(),.75),('e03',0,whoosh(.3),.2),('e03',3.1,thud(),.6),('e04',0,whoosh(1.0),.5),('e04',.45,whoosh(.6),.4),('e04',.85,boing(),.5),('e05',.02,thud(),.55),('e05',3.12,thud(),.6),('e05',5.7,ring(),.22),('e06',0,pop(),.3),('e07',0,whoosh(),.4),('e07',.3,toot(),.18),('e07',1.0,toot(),.18),('e08',0,whoosh(.3),.2),('e08',2.62,scratch(),.5),('e09',.6,cricket(),.16),('e09',1.5,cricket(),.16),('e10',.4,whoosh(.4),.12),('e11',2.65,growl(),.95),('e12',0,whoosh(),.25),('e12',1.65,pop(),.6),('e13',3.88,whoosh(.3),.3),('e13',6.18,thud(),.6),('e14',0,whoosh(.3),.2),('e15',.35,thud(),.4),('e16',0,whoosh(),.35),('e17',0,pop(),.45),('e17',1.35,whoosh(.3),.3),('e18',0,whoosh(),.3),('e18',.1,snore(),.35),('e18',1.3,snore(),.28),('e19',.95,thud(),.35),('e20',0,whoosh(.3),.3),('e20',.28,pop(),.5),('e20',1.02,scratch(),.4),('e20',2.6,pop(),.45),('e21',0,whoosh(),.3),('e21',1.0,pop(),.5),('e21',5.95,thud(),.7),('e21',6.7,crackle(),.35),('e21',6.8,boom(),.45)]
for k,x,w_,v in E: put(s,w_,Z(k,x),v)
for x in (2.95,3.2,3.45): put(s,bite(),Z('e09',x),.8)
for i in range(9): put(s,clink(),Z('e10',.5+.13*i),.16)
for i in range(13): put(s,clink(),Z('e11',2.7+.085*i),.2)
for i in range(22): put(s,clink(),Z('e12',.55+.085*i),.2)
for x in (.25,1.05,1.6,2.55): put(s,pop(),Z('e13',x),.45); put(s,tick(1046),Z('e13',x+.05),.2)
for i in range(4): put(s,clink(),Z('e14',.3+.5*i),.25)
for i in range(5): put(s,tick(660*2**(i*2/12)),Z('e17',1.38+.07*i),.2)
for i in range(18): put(s,bite(),Z('e18',.1+.085*i),.22)
for i,f in enumerate((523,659,784,1046)): put(s,tick(f),Z('e12',1.72+.08*i),.22); put(s,tick(f),Z('e19',2.5+.08*i),.22); put(s,tick(f),Z('e21',1.05+.08*i),.2)
# soft piano for the scene with Nanay
for i,(x,f) in enumerate(((0,262),(.55,330),(1.1,392),(1.65,494),(2.2,440),(2.75,330),(3.3,349),(3.85,440),(4.4,523),(4.95,440),(5.5,392),(6.05,330),(6.6,294),(7.15,349),(7.6,392))): put(s,key(f),Z('e10',x),.15); (i%4==0) and put(s,key(f/2,2.6),Z('e10',x),.13)
'''
b=b.replace('voiceover/beat.wav','ep4/voice/beat.wav').replace('voiceover/sfx.wav','ep4/voice/sfx.wav'); exec(compile(a+new+b,'m','exec'),{'ST':ST})
