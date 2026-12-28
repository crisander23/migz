# Puts the Fresh Grad voice lines in order: python blender3d/ep4_voice.py -> ep4/voice/dialog.wav and ep4/times.json (lip movement and shot lengths)
import wave,json,numpy as np
N,M='narrator','migz'
# shot: length, [(voice, from, to, place in the shot)]
P={'e00':(1.3,[(N,0,.78,.15)]),'e01':(3.2,[(M,.10,.68,.35),(M,.83,2.68,1.1)]),
'e02':(4.0,[(M,2.88,4.27,.15),(M,4.35,6.0,2.15)]),'e03':(4.0,[(N,1.32,3.16,.1),(M,6.16,6.97,2.15),(N,3.33,4.12,3.1)]),
'e04':(1.6,[]),'e05':(6.5,[(N,4.58,6.29,.2),(N,6.64,10.88,2.05)]),'e06':(3.1,[(N,11.14,13.83,.25)]),
'e07':(2.4,[]),'e08':(2.8,[(N,14.06,15.08,.15),(N,15.18,16.52,1.25)]),'e09':(3.8,[]),
'e10':(5.5,[(N,16.73,18.16,.5),(M,7.29,7.74,2.4),(M,7.95,8.86,3.0),(M,9.1,10.14,4.1)]),'e11':(4.5,[(N,18.39,19.34,.2),(N,19.54,20.52,1.35)]),
'e12':(2.7,[(N,20.71,22.12,.15),(N,22.25,23.1,1.7)]),'e13':(7.8,[(N,23.35,26.94,.1),(N,27.23,29.36,3.9),(N,29.53,30.92,6.2)]),'e14':(2.4,[]),
'e15':(4.1,[(N,31.07,32.84,.3),(N,33.1,34.68,2.3)]),'e16':(3.6,[(M,10.4,13.72,.15)]),'e17':(2.9,[(M,13.78,16.42,.1)]),'e18':(3.2,[(M,16.64,19.28,.15)]),
'e19':(3.1,[(N,34.94,36.4,1.3)]),'e20':(3.6,[(N,36.88,37.98,1.2)]),'e21':(7.6,[(M,19.54,22.02,.2),(M,22.26,24.92,2.9),(M,25.24,25.92,6.05)])}
sr=48000; T=sum(v[0] for v in P.values()); o=np.zeros(int(round(T,3)*sr)); W={}
for f in(N,M):
    w=wave.open(f'ep4/voice/{f}.wav'); x=np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768; v=x[abs(x)>.02]; W[f]=x*(.13/np.sqrt((v**2).mean()))
t0=0; J={}
for k,(d,L) in P.items():
    for f,a,b,t in L:
        s=W[f][int(a*sr):int(b*sr)].copy(); n=int(.012*sr); s[:n]*=np.linspace(0,1,n); s[-n:]*=np.linspace(1,0,n); i=int((t0+t)*sr); o[i:i+len(s)]+=s
    J[k]=[d,[[t,round(t+b-a,2)] for f,a,b,t in L]]; print(k,round(t0,2),end=' '); t0+=d
json.dump(J,open('ep4/times.json','w')); o=np.tanh(o)*.95; print('\nlength',round(T,2),'peak',abs(o).max().round(2))
w=wave.open('ep4/voice/dialog.wav','wb'); w.setparams((1,2,sr,0,'NONE','')); w.writeframes((o*32767).astype(np.int16).tobytes()); w.close()
