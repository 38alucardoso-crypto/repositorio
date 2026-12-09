"""Lê as fichas técnicas (§6) da base FitLab: ingredientes por 1 kg pronto."""
import re
UN={"g":1,"kg":1000,"ml":1,"l":1000,"un":1}
def num(x): return float(x.replace(".","").replace(",",".")) if re.search(r",\d",x) or not re.search(r"\.\d{3}",x) else float(x.replace(".",""))
def parse_qty(q):
    q=q.strip()
    m=re.match(r"([\d.,]+)\s*(kg|g|ml|L|l|un)\b",q)
    if not m: return None
    v=float(m.group(1).replace(",",".")) if "," in m.group(1) else float(m.group(1))
    u=m.group(2).lower()
    base="ml" if u in("ml","l") else ("un" if u=="un" else "g")
    return v*UN[u],base
def load(path):
    s=open(path).read(); sec=s[s.index("## 6. Ficha técnica completa"):s.index("## 7. Modelo das folhas")]
    fichas={}
    for blk in re.split(r"\n#### ",sec)[1:]:
        name=blk.split("\n",1)[0].strip()
        rows=[]
        for l in blk.split("\n"):
            if l.startswith("| ") and "Ingrediente" not in l and not l.startswith("|---"):
                c=[x.strip() for x in l.strip("|").split("|")]
                if len(c)>=2:
                    pq=parse_qty(c[1])
                    if pq: rows.append((c[0],pq[0],pq[1]))
        fichas[name]=rows
    return fichas
