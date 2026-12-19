import numpy as np, soundfile as sf, sys
sr=44100; dur=float(sys.argv[1])
n=int(sr*dur); t=np.arange(n)/sr
def hz(m): return 440*2**((m-69)/12)
chords=[[57,60,64,69],[53,57,60,65],[48,52,55,60],[55,59,62,67]]  # Am F C G
L=8.0; out=np.zeros(n)
k=0; start=0.0
while start<dur:
    c=chords[k%4]; s=int(start*sr); e=min(n,int((start+L+2)*sr)); tt=t[s:e]-start
    env=np.minimum(1,tt/2.0)*np.clip((L+2-tt)/2.0,0,1)
    for m in c:
        f=hz(m-12)
        out[s:e]+=env*(np.sin(2*np.pi*f*tt)+0.5*np.sin(2*np.pi*f*1.003*tt)+0.15*np.sin(2*np.pi*2*f*tt))
    f=hz(c[0]-24); out[s:e]+=0.6*env*np.sin(2*np.pi*f*tt)
    start+=L; k+=1
# soft plucks (arpeggio) every half second
for i in range(int(dur*2)):
    c=chords[int(i/2/L)%4]; m=c[i%4]+12; s=int(i*0.5*sr); e=min(n,s+int(1.2*sr)); tt=t[s:e]-i*0.5
    out[s:e]+=0.25*np.exp(-tt*4)*np.sin(2*np.pi*hz(m)*tt)
out/=np.max(np.abs(out)); out*=0.5
fade=np.minimum(1,t/3)*np.minimum(1,(dur-t)/4); out*=fade
sf.write("music.wav",np.stack([out,out],1).astype(np.float32),sr)
