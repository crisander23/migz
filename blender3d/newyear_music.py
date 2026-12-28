# Beat and effects for the New Year special: python blender3d/newyear_music.py
import json
J=json.load(open('newyear/times.json')); ST={}; t_=0
for k,v in J.items(): ST[k]=t_; t_+=v[0]
src=open('blender3d/music.py',encoding='utf8').read(); e0=ST['n13']+3.2; h0=ST['n05']
src=src.replace('T=57.6;',f'T={t_:.2f};').replace("g[(t>39.95)&(t<42.0)]=0",f"g[((t>{h0+.1})&(t<{h0+5.35}))|((t>{ST['n12']+1.75})&(t<{ST['n12']+3.7}))|(t>{e0-.25})]=0").replace("np.clip((T-t)/1.2,0,1)","np.clip((T-t)/.3,0,1)")
a,b=src.split('for a,x,v in [(2.74',1)[0],src[src.index('def save('):]
new='''
def boom(d=1.1): t=tt(d); n=lp(rg.normal(size=len(t)),60)*3; return (np.sin(2*np.pi*(55*t+6*(1-np.exp(-t*20))))*.8+n)*np.exp(-t*5)
def crackle(d=.9):
    t=tt(d); x=np.zeros(len(t))
    for i in rg.integers(0,len(t)-400,70): x[i:i+400]+=rg.normal(size=400)*np.exp(-np.arange(400)/60)*rg.uniform(.2,1)
    return x*np.exp(-t*2.2)*.5
def whistle(d=.7): t=tt(d); return np.sin(2*np.pi*np.cumsum(900+900*t/d)/sr)*np.sin(np.pi*t/d)*.35
def toot(d=.55): t=tt(d); f=310+18*np.sin(2*np.pi*7*t); p=2*np.pi*np.cumsum(f)/sr; return np.tanh(2.5*(np.sin(p)+.5*np.sin(2*p)+.35*np.sin(3*p)))*np.minimum(1,t*30)*np.minimum(1,(d-t)*18)*.5
def clang(): t=tt(.35); return sum(np.sin(2*np.pi*f*t)*g for f,g in((620,1),(1370,.7),(2210,.5),(3320,.3)))*np.exp(-t*13)*.45
def squeal(d=1.5): t=tt(d); f=1150+900*np.minimum(1,t/.35)+45*np.sin(2*np.pi*6.5*t); p=2*np.pi*np.cumsum(f)/sr; return (np.sin(p)+.3*np.sin(2*p))*np.minimum(1,t*9)*np.minimum(1,(d-t)*8)*.5
def bark(): t=tt(.16); f=520-900*t; return np.tanh(3*np.sin(2*np.pi*np.cumsum(f)/sr)*(1+.6*lp(rg.normal(size=len(t)),6)))*np.sin(np.pi*t/.16)*.6
def cricket(): t=tt(.5); return np.sin(2*np.pi*4300*t)*(np.sin(2*np.pi*26*t)>0)*np.sin(np.pi*t/.5)*.3
Z=lambda k,x: ST[k]+x
E=[('n00',0,whoosh(),.4),('n00',.5,thud(),.5),('n01',.55,whoosh(.3),.25),('n02',0,pop(),.45),('n04',0,whoosh(.3),.2),('n05',.45,whoosh(.6),.35),('n05',1.05,thud(),.5),('n05',4.25,whoosh(.25),.2),('n05',4.55,pop(),.4),('n06',0,whoosh(.3),.2),('n07',0,whoosh(),.3),('n07',4.45,thud(),.8),('n07',4.95,pop(),.5),('n08',.1,pop(),.4),('n08',3.95,pop(),.5),('n08',6.05,thud(),.55),('n09',0,whoosh(),.25),('n09',2.6,whoosh(.3),.3),('n09',3.0,buzz(),.2),('n10',0,whoosh(),.25),('n12',1.88,squeal(),.42),('n12',2.65,tick(1046),.4),('n12',2.75,tick(1318),.4),('n13',0,whoosh(),.3),('n13',3.05,thud(),.7)]
for k,x,w_,v in E: put(s,w_,Z(k,x),v)
for i,x in enumerate((.1,.8,1.45)): put(s,thud(),Z('n03',x),.55); put(s,tick(880*2**(-i*2/12)),Z('n03',x),.3)
for i in range(8): put(s,tick(700*2**(i*2/12)),Z('n07',1.45+.4*i),.14)
for x in (2.2,2.9,3.6): put(s,cricket(),Z('n05',x-.4 if x<2.5 else x+1.1-.4*(x>3)),.12)
for x in (.15,.8,1.5): put(s,toot(),Z('n11',x),.22)
for i in range(5): put(s,clang(),Z('n11',2.42+.18*i),.38)
for x in (2.15,2.35,2.62,2.8,3.05): put(s,bark(),Z('n12',x),.45)
for i in range(4): put(s,pop(),Z('n10',.35+.6*i),.2)
for k,x,v in (('n00',.05,.16),('n00',1.9,.16),('n01',2.2,.12),('n02',.5,.3),('n02',1.0,.3),('n04',2.35,.14),('n06',4.9,.12),('n11',3.2,.14),('n13',.6,.12),('n13',2.5,.25),('n13',4.15,.55),('n13',4.5,.45)): put(s,boom(),Z(k,x),v); put(s,crackle(),Z(k,x+.12),v*.6)
put(s,whistle(),Z('n13',3.6),.2)
'''
b=b.replace('voiceover/beat.wav','newyear/voice/beat.wav').replace('voiceover/sfx.wav','newyear/voice/sfx.wav'); exec(compile(a+new+b,'m','exec'),{'ST':ST})
