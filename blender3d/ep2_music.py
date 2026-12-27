# Beat and effects for Episode 2: python blender3d/ep2_music.py
src=open('blender3d/music.py',encoding='utf8').read()
src=src.replace('T=57.6;','T=84.5;').replace("g[(t>39.95)&(t<42.0)]=0","g[((t>4.9)&(t<11.75))|((t>29.75)&(t<36.85))|((t>73.35)&(t<74.7))]=0")
a,b=src.split('for a,x,v in [(2.74',1)[0],src[src.index('def save('):]
new='''
def boing(): t=tt(.5); return np.sin(2*np.pi*np.cumsum(180+170*np.sin(2*np.pi*11*t)*np.exp(-t*5)+260*t)/sr)*np.exp(-t*6)
def sad():
    o=np.zeros(int(sr*1.5))
    for i,f in enumerate((294,277,262)): put(o,(lambda t:np.sign(np.sin(2*np.pi*f*(1+.012*np.sin(2*np.pi*6*t))*t))*.25*np.minimum(1,t*40)*np.exp(-t*3))(tt(.6)),i*.34)
    return lp(o,25)
for a,x,v in [(4.86,scratch(),.5),(11.72,whoosh(),.3),(12.95,thud(),.4),(13.85,pop(),.45),(16.32,whoosh(),.3),(17.95,boing(),.35),(18.6,pop(),.5),(18.7,whoosh(),.35),(20.5,whoosh(),.25),(25.6,pop(),.4),(28.0,pop(),.35),(28.3,pop(),.35),(28.65,pop(),.35),(28.85,thud(),.6),(30.7,boing(),.4),(36.85,boing(),.45),(36.95,pop(),.5),(40.6,pop(),.4),(42.5,buzz(),.35),(50.7,thud(),.8),(53.45,whoosh(),.25),(56.4,pop(),.5),(58.85,whoosh(),.25),(60.3,pop(),.4),(62.35,whoosh(),.25),(64.0,pop(),.4),(69.5,pop(),.5),(73.5,whoosh(),.3),(76.0,whoosh(),.25),(80.2,thud(),.5),(83.2,sad(),.32)]: put(s,x,a,v)
for i,a in enumerate((45.85,46.7,47.65)): put(s,tick(880*2**(i*4/12)),a,.25)
for i,f in enumerate((523,659,784)): put(s,tick(f),37.05+.08*i,.2); put(s,tick(f),76.5+.08*i,.2)
'''
b=b.replace('voiceover/beat.wav','ep2/voice/beat.wav').replace('voiceover/sfx.wav','ep2/voice/sfx.wav'); exec(compile(a+new+b,'m','exec'),{})
