# full-length beat + effects for the extended cut; the original scenes keep their own effects, just shifted
import re
src=open('blender3d/music.py',encoding='utf8').read()
FA,FB,FC=349/24,349/24,284/24; tA,tB,tC=563/24,1135/24,1247/24
def sh(t): return t+(FA if t>=tA else 0)+(FB if t>=tB else 0)+(FC if t>=tC else 0)
A0=tA; B0=tB+FA; C0=tC+FA+FB
src=src.replace('T=57.6;',f'T={57.584+FA+FB+FC};').replace('(t>39.95)&(t<42.0)',f'(t>{sh(39.95)})&(t<{sh(42.0)})|(t>{A0+12.25})&(t<{A0+FA-.05})')
src=re.sub(r"for a,x,v in \[(.*?)\]: put\(s,x,a,v\)",lambda m:"for a,x,v in ["+m.group(1)+"]: put(s,x,sh(a),v)",src)
src=src.replace("put(s,tick(880*2**(i*2/12)),a,.22)","put(s,tick(880*2**(i*2/12)),sh(a),.22)")
new=f'''
A0,B0,C0={A0},{B0},{C0}
def boing(): t=tt(.5); return np.sin(2*np.pi*np.cumsum(180+170*np.sin(2*np.pi*11*t)*np.exp(-t*5)+260*t)/sr)*np.exp(-t*6)
def sad(): 
    o=np.zeros(int(sr*1.5))
    for i,f in enumerate((294,277,262)): put(o,(lambda t:np.sign(np.sin(2*np.pi*f*(1+.012*np.sin(2*np.pi*6*t))*t))*.25*np.minimum(1,t*40)*np.exp(-t*3))(tt(.6)),i*.34)
    return lp(o,25)
for a,x,v in [(A0-.02,whoosh(),.35),(A0+1.3,thud(),.6),(A0+4.2,pop(),.4),(A0+5.08,pop(),.4),(A0+6.65,whoosh(),.3),(A0+8.0,whoosh(),.3),(A0+10.32,thud(),.5),(A0+10.36,pop(),.5),(A0+12.2,scratch(),.35),(A0+12.75,sad(),.38),(B0+1.5,thud(),1.3),(B0+3.95,pop(),.4),(B0+5.0,pop(),.4),(B0+6.9,whoosh(),.3),(B0+8.25,boing(),.5),(B0+12.55,pop(),.45),(B0+13.8,thud(),.5),(C0+.9,whoosh(),.25),(C0+1.2,pop(),.4),(C0+5.1,whoosh(),.25),(C0+6.55,pop(),.4),(C0+9.0,tick(1046),.3),(C0+9.12,tick(1318),.3)]: put(s,x,a,v)
'''
src=src.replace("def save(",new+"def save(",1).replace("beat.wav","beat2.wav").replace("sfx.wav","sfx2.wav")
exec(compile(src,'m','exec'),{'sh':sh})
print(round(A0,3),round(B0,3),round(C0,3),round(57.584+FA+FB+FC,3))
