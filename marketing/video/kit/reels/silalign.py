"""Alinhamento palavra a palavra por silabas x picos de energia, dentro de intervalos de voz conhecidos.
Entrada: wav 16k mono, lista de (a,z,texto) em tempo do wav. Saida: [(palavra, inicio, fim)] (inicio = ataque da 1a silaba)."""
import re,unicodedata,wave,numpy as np
def load(p):
    w=wave.open(p);return np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16).astype(float)/32768,w.getframerate()
def envelope(x,sr,hop=0.005):
    n=len(x);X=np.fft.rfft(x);f=np.fft.rfftfreq(n,1/sr)
    X[(f<250)|(f>3500)]=0;y=np.fft.irfft(X,n)
    r=np.abs(y);k=int(0.03*sr);r=np.convolve(r,np.ones(k)/k,mode="same")
    h=int(hop*sr);m=len(r)//h
    return 20*np.log10(r[:m*h].reshape(m,h).mean(1)+1e-6),hop
V="aeiouáàâãéêíóôõúü"
def sylls(w):
    w=w.lower();w=re.sub(r"[^a-záàâãéêíóôõúüç]","",w)
    w=re.sub(r"qu(?=[ei])","q",w);w=re.sub(r"gu(?=[ei])","g",w)
    w=re.sub(r"(ão|ãe|õe|ai|ei|oi|ui|au|eu|ou|iu)","A",w)  # ditongos
    w=re.sub(r"[aeiouáàâãéêíóôõúü]{2}",lambda m:"AA",w)
    return max(1,len(re.findall(r"[aeiouáàâãéêíóôõúüA]",w)) - w.count("AA"))
def align(x,sr,ivs,hop=0.005):
    e,hop=envelope(x,sr,hop);e=e-np.percentile(e,5)
    out=[]
    for a,z,text in ivs:
        words=text.split();S=[];wi=[]
        for i,wd in enumerate(words):
            for _ in range(sylls(wd)):S.append(i)
        ia,iz=int(max(0,a-0.15)/hop),int((z+0.15)/hop);seg=e[ia:iz]
        # picos
        pk=[]
        for i in range(2,len(seg)-2):
            if seg[i]>=seg[i-1] and seg[i]>seg[i+1] and seg[i]>8:
                lo=min(seg[max(0,i-14):i].min() if i>0 else seg[i],seg[i+1:i+15].min() if i+1<len(seg) else seg[i])
                if seg[i]-lo>=1.5:pk.append(i)
        # fundir picos a <60ms (fica o maior)
        mp=[]
        for i in pk:
            if mp and (i-mp[-1])*hop<0.06:
                if seg[i]>seg[mp[-1]]:mp[-1]=i
            else:mp.append(i)
        P=np.array(mp)*hop+max(0,a-0.15) if mp else np.array([])
        nS,nP=len(S),len(P)
        if nP==0:
            continue
        tavg=min(0.4,max(0.14,(z-a-0.2)/max(nS,1)))
        INF=1e9;D=np.full((nS+1,nP+1),INF);B=np.zeros((nS+1,nP+1),dtype=int);D[0,0]=0
        for j in range(1,nP+1):D[0,j]=0.0
        def trans(i,jp,j):
            g=P[j-1]-P[jp-1];same=S[i-1]==S[i-2] if i>=2 else True
            if g<0.07:return 3
            tgt=tavg*(0.9 if same else 1.15)
            return abs(g-tgt)*(2.0 if g<0.5 else 0.6)
        for i in range(1,nS+1):
            for j in range(i if False else 1,nP+1):
                best=INF;bj=0
                # veio de (i-1, jp) com jp<j, pulando j-jp-1 picos (custo 0.35 cada)
                for jp in range(max(1 if i>1 else 0,j-8),j):
                    if i==1:
                        c=(abs(P[j-1]-(a+0.08))*3.0) if jp==0 else INF
                    else:
                        c=D[i-1,jp]+trans(i,jp,j)+0.35*(j-jp-1)
                    if c<best:best=c;bj=jp
                D[i,j]=best+0.0;B[i,j]=bj
        # fim: picos extras no fim custam 0.25
        jf=int(np.argmin([D[nS,j]+abs(P[j-1]-(z-0.1))*3.0 for j in range(1,nP+1)]))+1
        J=[0]*(nS+1);j=jf
        for i in range(nS,0,-1):J[i]=j;j=B[i,j]
        T=[P[J[i]-1] for i in range(1,nS+1)]
        for i,wd in enumerate(words):
            idx=[k for k,s in enumerate(S) if s==i]
            st=T[idx[0]]-0.07;en=T[idx[-1]]+0.12
            out.append((wd,round(float(st),3),round(float(en),3)))
    return out
