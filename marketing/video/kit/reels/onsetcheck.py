"""Legenda x ataque acústico: para cada bloco, a diferença até o ataque de fala mais próximo. uso: onsetcheck.py <wav16k> <timing.json>"""
import sys,json,wave,numpy as np
wavp,tj=sys.argv[1],sys.argv[2]
w=wave.open(wavp);x=np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16).astype(float)/32768;sr=16000
n=len(x);X=np.fft.rfft(x);f=np.fft.rfftfreq(n,1/sr);X[(f<250)|(f>3500)]=0;y=np.abs(np.fft.irfft(X,n))
h=80;m=len(y)//h;e=20*np.log10(np.convolve(y,np.ones(240)/240,mode="same")[:m*h].reshape(m,h).mean(1)+1e-6)  # 5ms
fl=np.percentile(e,10)
# onsets: subida >=7 dB em 60 ms partindo de nivel < fl+14
ons=[];i=12
while i<m-1:
    if e[i]-e[i-12]>=7 and e[i]>fl+14 and e[i-12]<fl+22 and (not ons or i*0.005-ons[-1]>0.12):
        j=i
        while j>0 and e[j-1]<e[j]:j-=1
        ons.append(j*0.005);i+=12
    i+=1
ons=np.array(ons)
caps=json.load(open(tj))["caps"] if isinstance(json.load(open(tj)),dict) and "caps" in json.load(open(tj)) else json.load(open(tj))
res=[]
for c in caps:
    t=c[0];d=ons-t;k=int(np.argmin(np.abs(d)));res.append((t,c[2],d[k]))
    print(f"{t:6.2f} {c[2]:32s} onset acustico mais proximo {ons[k]:6.2f} (dif {-d[k]:+.2f})")
ad=np.array([abs(r[2]) for r in res]);print("blocos:",len(res),"| dentro de 0,15 s:",int((ad<=0.15).sum()),"| dentro de 0,30 s:",int((ad<=0.30).sum()),"| mediana",round(float(np.median(ad)),2),"| max",round(float(ad.max()),2))
