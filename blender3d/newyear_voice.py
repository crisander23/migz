# Puts the New Year voice lines in order: python blender3d/newyear_voice.py -> newyear/voice/dialog.wav and newyear/times.json (lip movement and shot lengths)
import wave,json,numpy as np
N,M='narrator','migz'
# shot: length, [(voice, from, to, place in the shot)], cues the scene uses (empty = the lines themselves)
P={'n00':(2.6,[(N,0,.52,.45),(N,.70,1.93,1.08)],0),
'n01':(2.5,[(M,.10,2.22,.15)],0),
'n02':(1.4,[(N,2.09,3.05,.15)],0),
'n03':(2.2,[(N,3.22,3.86,.1),(N,3.99,4.56,.8),(N,4.72,5.38,1.45)],0),
'n04':(2.6,[(M,2.42,3.0,.2),(M,3.1,4.56,.95)],0),
'n05':(5.4,[(N,5.57,6.24,1.4),(N,6.35,7.98,2.3)],0),
'n06':(5.2,[(M,4.64,5.79,.2),(M,5.82,9.3,1.5)],0),
'n07':(6.0,[(N,8.21,9.14,.15),(N,9.30,11.52,1.2),(N,11.77,13.99,3.6)],[[3.6,4.8],[5.0,5.8]]),
'n08':(7.3,[(N,14.33,15.42,.1),(N,15.6,18.07,1.3),(N,18.4,20.43,3.95),(N,20.59,21.63,6.1)],[[1.3,3.75],[3.95,5.95],[6.1,7.1]]),
'n09':(4.9,[(N,21.85,22.92,.15),(N,23.05,23.92,1.3),(N,24.31,26.54,2.5)],[[.15,2.15],[2.5,4.7]]),
'n10':(3.3,[(N,26.67,27.64,.15),(N,27.79,29.74,1.2)],0),
'n11':(3.4,[(N,30.05,32.36,.1),(N,32.46,33.27,2.5)],0),
'n12':(4.0,[(N,33.35,35.12,.1)],[[.9,1.8]]),
'n13':(5.0,[(M,9.45,11.8,.2),(M,12.32,13.02,3.2)],0)}
sr=48000; T=sum(v[0] for v in P.values()); o=np.zeros(int(T*sr)); W={}
for f in(N,M):
    w=wave.open(f'newyear/voice/{f}.wav'); x=np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768; v=x[abs(x)>.02]; W[f]=x*(.13/np.sqrt((v**2).mean()))
t0=0; J={}
for k,(d,L,c) in P.items():
    for f,a,b,t in L:
        s=W[f][int(a*sr):int(b*sr)].copy(); n=int(.012*sr); s[:n]*=np.linspace(0,1,n); s[-n:]*=np.linspace(1,0,n); i=int((t0+t)*sr); o[i:i+len(s)]+=s
    J[k]=[d,c or [[t,round(t+b-a,2)] for f,a,b,t in L]]; print(k,round(t0,2)); t0+=d
json.dump(J,open('newyear/times.json','w')); o=np.tanh(o)*.95; print('length',round(T,2),'peak',abs(o).max().round(2))
w=wave.open('newyear/voice/dialog.wav','wb'); w.setparams((1,2,sr,0,'NONE','')); w.writeframes((o*32767).astype(np.int16).tobytes()); w.close()
