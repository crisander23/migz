# Puts the Episode 2 voice lines in order: python blender3d/ep2_voice.py  ->  ep2/voice/dialog.wav
import wave,numpy as np
L=[('opening',0,4.95,0),('migz',0,1.80,4.95),('narrator',7.30,9.10,7.15),('migz',2.58,4.68,9.35),('migz',5.62,9.98,12.0),('narrator',9.70,10.08,16.45),('migz',10.32,10.80,17.35),('narrator',10.64,13.82,18.6),('narrator',14.30,16.30,22.5),('migz',11.38,13.09,24.75),('narrator',16.83,17.78,26.7),('migz',13.63,15.42,27.9),('narrator',18.24,20.48,31.0),('migz',15.88,17.30,35.2),('migz',17.70,22.26,38.5),('narrator',20.99,30.98,43.4),('migz',22.66,27.22,53.65),('narrator',31.46,39.72,58.6),('migz',27.51,31.14,67.1),('migz',31.45,33.32,71.3),('migz',33.86,34.52,73.7),('narrator',40.08,42.42,76.2),('migz',35.00,39.28,78.9)]
sr=48000; T=84.5; o=np.zeros(int(T*sr)); W={}
for f in('opening','migz','narrator'):
    w=wave.open(f'ep2/voice/{f}.wav'); x=np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768; v=x[abs(x)>.02]; W[f]=x*(.13/np.sqrt((v**2).mean()))
for f,a,b,t in L:
    s=W[f][int(a*sr):int(b*sr)].copy(); n=int(.012*sr); s[:n]*=np.linspace(0,1,n); s[-n:]*=np.linspace(1,0,n); i=int(t*sr); o[i:i+len(s)]+=s
o=np.tanh(o*1.0)*.95; print('peak',abs(o).max().round(2))
w=wave.open('ep2/voice/dialog.wav','wb'); w.setparams((1,2,sr,0,'NONE','')); w.writeframes((o*32767).astype(np.int16).tobytes()); w.close()
