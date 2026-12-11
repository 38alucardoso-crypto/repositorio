import sys,subprocess,numpy as np,json,os
"""Tremor e movimento de um trecho de bruto, e as 3 janelas mais estáveis do clip.
Apoio sai do trecho estável do meio, nunca do começo do bruto (a câmera treme até assentar).
uso: estab.py <pasta_dos_brutos> '[["MVI_1.MP4", ss, dur], ...]'
"""
BRUTOS = "."
def shifts(clip):
    global BRUTOS
    rot="transpose=2," if clip.upper().startswith("MVI") else ""
    raw=subprocess.run(f'ffmpeg -v error -i {BRUTOS}/{clip} -vf "fps=30,{rot}scale=108:192,format=gray" -f rawvideo -',shell=True,capture_output=True).stdout
    w,h=108,192;n=len(raw)//(w*h);fr=np.frombuffer(raw,dtype=np.uint8)[:n*w*h].reshape(n,h,w).astype(np.float32)
    win=np.outer(np.hanning(h),np.hanning(w));out=[(0.0,0.0)];F=[np.fft.fft2((f-f.mean())*win) for f in fr]
    for i in range(1,n):
        r=F[i-1]*np.conj(F[i]);r/=np.abs(r)+1e-6;cc=np.fft.ifft2(r).real
        y,x=np.unravel_index(np.argmax(cc),cc.shape)
        if y>h//2:y-=h
        if x>w//2:x-=w
        out.append((x,y))
    return np.array(out,dtype=np.float32)
def jit(sh,k=15):
    p=np.cumsum(sh,0);sm=np.stack([np.convolve(p[:,j],np.ones(k)/k,mode="same") for j in range(2)],1)
    return np.linalg.norm(p-sm,axis=1)
def best(clip,L,sh=None,skip=1.0):
    sh=shifts(clip) if sh is None else sh;j=jit(sh);sp=np.linalg.norm(sh,axis=1);n=len(sh);res=[]
    for s in range(int(skip*30),n-int(L*30),int(0.25*30)):
        sl=slice(s,s+int(L*30));res.append((float(j[sl].mean()),float(sp[sl].mean()),s/30))
    res.sort();return res[:3],sh
if __name__=="__main__":
    BRUTOS=sys.argv[1];jobs=json.loads(sys.argv[2]);out=[]
    for clip,ss,L in jobs:
        sh=shifts(clip);j=jit(sh);sp=np.linalg.norm(sh,axis=1)
        a=int(ss*30);sl=slice(a,a+int(L*30))
        b,_=best(clip,L,sh)
        print(f"{clip:14s} janela usada {ss:5.1f}-{ss+L:5.1f}: tremor {j[sl].mean():.2f} mov {sp[sl].mean():.2f} | melhores: "+" ".join(f"{s:.2f}s(trem {t:.2f},mov {m:.2f})" for t,m,s in b),flush=True)
