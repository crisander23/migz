# Puts the Episode 3 voice lines in order: python blender3d/ep3_voice.py  ->  ep3/voice/dialog.wav
import wave,numpy as np
L=[('narrator',.05,1.55,.3),('migz',0,4.15,2.2),('lolo',.12,1.48,6.6),('narrator',1.92,3.2,8.3),('narrator',3.5,4.9,11.0),('narrator',5.28,7.1,12.7),('narrator',7.56,8.3,15.2),('narrator',8.66,10.85,16.2),('migz',5.1,8.25,19.0),('narrator',11.28,13.55,23.2),('lolo',2.32,3.68,26.1),('narrator',14.05,15.36,28.0),('lolo',4.46,7.75,33.0),('narrator',15.78,19.04,36.7),('migz',9.05,13.12,42.3),('narrator',19.48,31.0,46.8),('narrator',31.62,39.7,58.8),('migz',13.76,17.22,67.3),('narrator',40.24,49.4,71.2),('lolo',8.54,12.85,81.0),('migz',17.76,20.58,86.4),('migz',21.2,21.85,89.7),('lolo',13.57,16.9,92.4),('migz',22.54,27.46,96.1),('lolo',17.2,18.2,101.5),('lolo',17.2,18.2,102.45)]
# the cinema lobby (8 s) was added at 8.17 s, so every later line moves by 8 s
# the blurry screen got 2 more seconds, so lines after it move by 2 s more
L=[(f,a,b,t+8*(t>8.15)+2*(t>10.9)) for f,a,b,t in L]+[('lolo-malabo',0,3.04,17.7),('lolo-mmff',.1,4.95,8.37),('lolo-mmff',5.38,8.16,13.27)]
sr=48000; T=115.6; o=np.zeros(int(T*sr)); W={}
for f in('lolo','migz','narrator','lolo-mmff','lolo-malabo'):
    w=wave.open(f'ep3/voice/{f}.wav'); x=np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768; v=x[abs(x)>.02]; W[f]=x*(.13/np.sqrt((v**2).mean()))
for f,a,b,t in L:
    s=W[f][int(a*sr):int(b*sr)].copy(); n=int(.012*sr); s[:n]*=np.linspace(0,1,n); s[-n:]*=np.linspace(1,0,n); i=int(t*sr); o[i:i+len(s)]+=s
o=np.tanh(o*1.0)*.95; print('peak',abs(o).max().round(2))
w=wave.open('ep3/voice/dialog.wav','wb'); w.setparams((1,2,sr,0,'NONE','')); w.writeframes((o*32767).astype(np.int16).tobytes()); w.close()
