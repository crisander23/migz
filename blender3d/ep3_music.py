# Beat and effects for Episode 3: python blender3d/ep3_music.py
src=open('blender3d/music.py',encoding='utf8').read()
src=src.replace('T=57.6;','T=115.6;').replace("g[(t>39.95)&(t<42.0)]=0","g[((t>16.20)&(t<20.95))|((t>39.50)&(t<46.55))|((t>50.10)&(t<52.35))|((t>90.80)&(t<96.30))|((t>99.50)&(t<100.90))]=0")
a,b=src.split('for a,x,v in [(2.74',1)[0],src[src.index('def save('):]
new='''
def boing(): t=tt(.5); return np.sin(2*np.pi*np.cumsum(180+170*np.sin(2*np.pi*11*t)*np.exp(-t*5)+260*t)/sr)*np.exp(-t*6)
def sad():
    o=np.zeros(int(sr*1.5))
    for i,f in enumerate((294,277,262)): put(o,(lambda t:np.sign(np.sin(2*np.pi*f*(1+.012*np.sin(2*np.pi*6*t))*t))*.25*np.minimum(1,t*40)*np.exp(-t*3))(tt(.6)),i*.34)
    return lp(o,25)
def sh(a): return a+8*(a>8.15)+2*(a>10.9)   # everything after the added cinema lobby
for a,x,v in [(.15,pop(),.4),(2.05,whoosh(),.25),(6.4,whoosh(),.3),(6.7,pop(),.5),(8.1,whoosh(),.3),(8.45,pop(),.45),(11.1,pop(),.45),(12.45,whoosh(),.3),(12.8,buzz(),.35),(14.85,whoosh(),.25),(16.3,buzz(),.35),(17.2,whoosh(),.3),(18.7,sad(),.28),(22.85,whoosh(),.35),(23.25,thud(),.5),(24.3,pop(),.45),(25.2,pop(),.45),(27.6,boing(),.35),(28.1,pop(),.4),(30.2,pop(),.25),(30.8,pop(),.25),(31.4,pop(),.25),(32.0,pop(),.25),(36.5,boing(),.5),(38.9,pop(),.5),(40.5,boing(),.35),(41.2,boing(),.35),(46.5,whoosh(),.3),(48.8,thud(),.5),(55.8,thud(),.6),(58.5,whoosh(),.25),(59.3,pop(),.35),(64.2,whoosh(),.25),(65.4,thud(),.85),(67.0,whoosh(),.25),(69.0,pop(),.4),(70.9,whoosh(),.25),(76.8,whoosh(),.25),(89.6,thud(),.6),(92.1,whoosh(),.3),(96.2,sad(),.25),(99.6,thud(),.5),(103.45,whoosh(),.55)]: put(s,x,sh(a),v)
for a,x,v in [(8.6,pop(),.3),(13.4,thud(),.45),(16.1,whoosh(),.3)]: put(s,x,a,v)
for i,a in enumerate((51.85,52.65,53.7,54.6)): put(s,tick(880*2**(i*3/12)),sh(a),.25)
for i in range(12): put(s,tick(1500),39.5+i*3.05/12,.16)
for i in range(8): put(s,tick(1100 if i%2 else 900),86.95+.48*i,.13)
for i,f in enumerate((523,659,784)): put(s,tick(f),.2+.08*i,.2); put(s,tick(f),100.45+.08*i,.2)
'''
b=b.replace('voiceover/beat.wav','ep3/voice/beat.wav').replace('voiceover/sfx.wav','ep3/voice/sfx.wav'); exec(compile(a+new+b,'m','exec'),{})
