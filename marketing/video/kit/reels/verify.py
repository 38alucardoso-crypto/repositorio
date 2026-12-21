"""Áudio final x bruto (offset por correlação), pico/clip e maiores pausas. uso: verify.py <dir> <nome_base> <wav_bruto_16k|->"""
import sys,wave,numpy as np,json,subprocess
d,name,rawwav=sys.argv[1],sys.argv[2],sys.argv[3]
mp4=f"{d}/{name}.mp4"
subprocess.run(f"ffmpeg -v error -y -i {mp4} -vn -ar 16000 -ac 1 {d}/audio_final.wav",shell=True,check=True)
def ld(p):
    w=wave.open(p);return np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16).astype(float)/32768
a=ld(f"{d}/audio_final.wav");sr=16000
T=json.load(open(f"{d}/timing.json"))
if "segs" not in T:T["segs"]=json.load(open(f"{d}/segs.json"))
print("pico",round(float(np.abs(a).max()),3),"clip",int((np.abs(a)>0.99).sum()))
r=ld(rawwav) if rawwav!="-" else None
if r is not None:
    offs=[]
    for seg in T["segs"]:
        ss,dd,o=seg[:3];t=o
        while t+1.5<=o+dd+0.01:
            x=a[int(t*sr):int((t+1.5)*sr)]
            if x.std()>0.01:
                c=ss+(t-o);lo=int((c-1.0)*sr);y=r[max(lo,0):int((c+2.5)*sr)]
                n=len(x)+len(y);X=np.fft.rfft(x,n);Y=np.fft.rfft(y,n);cc=np.fft.irfft(Y*np.conj(X),n)[:len(y)-len(x)+1]
                k=int(np.argmax(cc));off=(max(lo,0)+k)/sr-c
                corr=cc[k]/(np.linalg.norm(x)*np.linalg.norm(y[k:k+len(x)])+1e-9);offs.append((off*1000,corr))
            t+=1.5
    print("offset ms janelas",len(offs),"min/max",round(min(o for o,_ in offs),1),round(max(o for o,_ in offs),1),"corr min",round(min(c for _,c in offs),3))
h=160;m=len(a)//h;e=20*np.log10(np.sqrt((a[:m*h].reshape(m,h)**2).mean(1))+1e-7);fl=np.percentile(e,10)
v=e>fl+14;iv=[];s=None
for i,f in enumerate(v):
    if f and s is None:s=i
    if not f and s is not None:iv.append([s/100,i/100]);s=None
mg=[]
for A,B in iv:
    if mg and A-mg[-1][1]<0.12:mg[-1][1]=B
    else:mg.append([A,B])
mg=[q for q in mg if q[1]-q[0]>=0.25]
gaps=[(round(p[1],2),round(q[0],2),round(q[0]-p[1],2)) for p,q in zip(mg,mg[1:])]
print("maiores pausas:",sorted(gaps,key=lambda g:-g[2])[:4],"| 1a voz em",round(mg[0][0],2))
