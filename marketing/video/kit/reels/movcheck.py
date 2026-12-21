"""Movimento de cada trecho do mp4 final (drone parado = reprovado). uso: movcheck.py <mp4> '[["nome",t0,t1],...]'"""
import sys,subprocess,numpy as np,json
mp4=sys.argv[1];segs=json.loads(sys.argv[2])  # [[nome,t0,t1],...]
raw=subprocess.run(f'ffmpeg -v error -i {mp4} -vf "fps=6,scale=54:96,format=gray" -f rawvideo -',shell=True,capture_output=True).stdout
fr=np.frombuffer(raw,dtype=np.uint8).reshape(-1,96,54).astype(float)
for n,a,b in segs:
    i0,i1=int((a+0.5)*6),int((b-0.5)*6);k=3  # 0,5 s
    d=[np.abs(fr[i]-fr[i-k]).mean() for i in range(i0+k,min(i1,len(fr)))]
    print(f"{n:14s} {a:5.1f}-{b:5.1f}s  movimento (dif. media 0,5 s): min {min(d):5.1f} med {np.mean(d):5.1f} max {max(d):5.1f}")
