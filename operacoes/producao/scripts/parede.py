import re,sys,html
src,out=sys.argv[1],sys.argv[2]
s=open(src).read()
sec=s[s.index("## 3. Cardápio atual"):s.index("## 4. Fatores de cocção")]
linhas=[];cur=None
for l in sec.split("\n"):
    m=re.match(r"### Linha (.+?) \(",l)
    if m: linhas.append([m.group(1),[]]); continue
    m=re.match(r"\*\*(\w+)\*\* · (G\d+)",l)
    if m: cur={"cod":m.group(1),"emb":m.group(2),"itens":[],"rot":None,"lin":linhas[-1][0]}; linhas[-1][1].append(cur); continue
    if cur and l.startswith("| ") and not l.startswith("| Item"):
        c=[x.strip() for x in l.strip("|").split("|")]
        if c[0].startswith("---"): continue
        cur["itens"].append(c[0] or (c[2]+"g "+c[1].lower()))
    if cur and l.startswith("Rótulo:"): cur["rot"]=[x.strip() for x in l[7:].split(";")]
def fmt(it):
    m=re.match(r"(\d+)\s*g\s*(.*)",it); return (int(m.group(1)),m.group(2))
# ajustes de montagem (o que a equipe precisa ver)
fix={
 "L9":lambda its:[("120","arroz branco"),("120","frango ao molho de laranja"),("2","linhaça ★ misturar no frango"),("120","lentilha")],
 "L3":lambda its:[(g,"linhaça ★ por cima" if "linhaça" in n else n) for g,n in its],
 "M03":lambda its:[("80","purê de batata-doce"),("120","iscas de carne"),("40","molho da própria carne ★")],
 "M01":lambda its:[(g,"mussarela ★ por cima do purê" if "mussarela" in n else n) for g,n in its],
 "P5":lambda its:[(g,"panqueca = 2 massas" if "panqueca" in n else n) for g,n in its],
}
# carne sem molho junto: leva o próprio molho da carne (~40 g, não entra no cálculo) · regra de 10/12/2026
MOLHO_CARNE={"L2","L4","L5","H6","P1","P14"}
notes={
 "L1":"pesto por cima do espaguete",
 "L2":"manjericão já vai misturado no penne e no molho",
 "L3":"frango crocante frio, sem encostar no purê",
 "H3":"molho branco: metade embaixo, metade em cima do pappardelle · frango crocante frio, sem encostar no molho",
 "H5":"molho de tomate e mussarela por cima do bife, só com ele frio",
 "P5":"2 massas de panqueca por marmita",
 "P8":"molho branco por cima do frango",
 "P12":"mussarela e mix de grãos por cima do purê",
 "P13":"mussarela por cima",
 "M01":"mussarela por cima do purê",
 "M06":"60 g de molho de strogonoff (não 80)",
}
cores={"Low Carb":"#2e7d32","High Carb":"#c62828","Pratze":"#1b4b44","Mounjaro":"#6a1b9a","Avulsas":"#8d6e00"}
by={n:cs for n,cs in linhas}
pr=by["Pratze"]; by["Pratze (P1 a P8)"]=pr[:8]; by["Pratze (P9 a P15)"]=pr[8:]
by["Mounjaro e caldos"]=by["Mounjaro"]+by["Avulsas"]; cores["Mounjaro e caldos"]=cores["Mounjaro"]
cores["Pratze (P1 a P8)"]=cores["Pratze (P9 a P15)"]=cores["Pratze"]
order=[["Low Carb"],["High Carb"],["Pratze (P1 a P8)"],["Pratze (P9 a P15)"],["Mounjaro e caldos"]]
pages=[]
for grp in order:
    body=""
    for n in grp:
        cards=""
        for c in by[n]:
            its=[fmt(i) for i in (c["rot"] or c["itens"])]
            its=[(str(g),t) for g,t in its]
            if c["cod"] in fix: its=fix[c["cod"]](its)
            tot=sum(int(g) for g,_ in its if g.isdigit())
            totx=""
            if c["cod"] in MOLHO_CARNE:
                its=its+[("+40","molho da própria carne ★ por cima da carne")]; totx='<small> + molho</small>'

            rows="".join(f'<tr><td class="g">{g} g</td><td>{html.escape(t).replace("★","<b class=st>★</b>")}</td></tr>' for g,t in its)
            nt=f'<div class="n">⚠ {notes[c["cod"]]}</div>' if c["cod"] in notes else ""
            cards+=f'<div class="card" style="--c:{cores[c['lin']]}"><div class="h"><span class="cod">{c["cod"]}</span><span class="tot">{tot} g{totx}</span></div><div class="emb">{c["emb"]}</div><table>{rows}</table>{nt}</div>'
        body+=f'<div class="lin" style="background:{cores[n]}">{n.upper()}</div><div class="grid">{cards}</div>'
    pages.append(f'<section><div class="top"><span>MONTAGEM DE MARMITAS</span><span class="sub">atualizada em 10/12/2026 · montar tudo frio · conferir o peso total na balança</span></div>{body}</section>')
doc=f'''<!DOCTYPE html><html><head><meta charset="utf-8"><style>
@page{{size:A4 landscape;margin:7mm}}
body{{font-family:DejaVu Sans,Arial,sans-serif;margin:0;color:#111}}
section{{page-break-after:always}}
section:last-child{{page-break-after:auto}}
.top{{display:flex;justify-content:space-between;align-items:baseline;border-bottom:3px solid #1b4b44;padding-bottom:2px;margin-bottom:4px}}
.top span{{font-size:20px;font-weight:bold;color:#1b4b44}} .top .sub{{font-size:12px;font-weight:normal;color:#333}}
.lin{{color:#fff;font-weight:bold;font-size:18px;padding:3px 10px;margin:4px 0}}
.grid{{display:grid;grid-template-columns:repeat(5,1fr);gap:8px;align-items:start}}
.card{{border:2.5px solid var(--c);border-radius:6px;padding:4px 7px;break-inside:avoid}}
.h{{display:flex;justify-content:space-between;align-items:center;background:var(--c);color:#fff;margin:-4px -7px 2px;padding:2px 8px;border-radius:3px 3px 0 0}}
.tot small{{font-size:13px}} .cod{{font-size:32px;font-weight:bold;line-height:1.1}} .tot{{font-size:24px;font-weight:bold}}
.emb{{font-size:11px;color:#555;text-align:right;margin-bottom:2px}}
table{{border-collapse:collapse;width:100%}} td{{font-size:16.5px;padding:1px 2px;vertical-align:top;line-height:1.2;border-bottom:1px dotted #bbb}}
td.g{{width:64px;font-weight:bold;text-align:right;white-space:nowrap;font-size:18px}}
.st{{color:#e65100}}
.n{{margin-top:3px;font-size:13px;font-weight:bold;color:#fff;background:#e65100;padding:2px 5px;border-radius:3px}}
</style></head><body>{"".join(pages)}</body></html>'''
open(out,'w').write(doc)
