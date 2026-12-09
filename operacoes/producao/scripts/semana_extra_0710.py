"""Quinta 10/12: Raquel Abelin (30 personalizadas) · Sexta 11/12: 50 P7. Produção, montagem e compras só destes itens."""
import sys,os,html,math
sys.path.insert(0,os.path.dirname(__file__))
import fichas
BASE=sys.argv[1]; OUT=sys.argv[2]; os.makedirs(OUT,exist_ok=True)
F=fichas.load(BASE)
SUGO="Molho de tomate natural (sugo)"
SUBN={"Carne moída light ao molho":"carne moída magra","Frango desfiado ao molho":"frango desfiado"}
CAT={"CARBOIDRATOS":["Arroz branco soltinho (método massa)","Penne cozido","Pappardelle cozido","Batata sauté"],
     "PROTEÍNAS":["Carne moída light ao molho","Frango desfiado ao molho","Iscas de alcatra grelhadas","Almôndegas assadas","Iscas de carne para strogonoff"],
     "LEGUMES":["Couve refogada (sem farofa)","Moranga cabotiá refogada em cubos","Cenoura grelhada em palito","Beterraba cozida em cubos"],
     "LEGUMINOSAS E MOLHOS":["Feijão preto caseiro","Lentilha cozida",SUGO,"Molho de strogonoff (carne)"]}
NOME={"Arroz branco soltinho (método massa)":"Arroz branco soltinho","Cenoura grelhada em palito":"Cenoura em cubos (cozida, não grelhada)","Couve refogada (sem farofa)":"Couve refogada (já com +10%)"}
# --- pedido: código -> [(g, ficha, rótulo)]
R={
 "R1":("Arroz com carne moída light, couve e moranga",[(60,"Arroz branco soltinho (método massa)","arroz branco"),(120,"Carne moída light ao molho","carne moída light ao molho de tomate"),(120,"Couve refogada (sem farofa)","couve refogada"),(70,"Moranga cabotiá refogada em cubos","moranga cabotiá em cubos")]),
 "R2":("Penne ao molho de tomate com frango desfiado, moranga e cenoura",[(55,"Penne cozido","penne"),(15,SUGO,"molho de tomate (sobre o penne)"),(120,"Frango desfiado ao molho","frango desfiado"),(70,"Moranga cabotiá refogada em cubos","moranga cabotiá em cubos"),(120,"Cenoura grelhada em palito","cenoura cozida")]),
 "R3":("Arroz com iscas de alcatra grelhadas, feijão e moranga",[(60,"Arroz branco soltinho (método massa)","arroz branco"),(120,"Iscas de alcatra grelhadas","iscas de alcatra grelhadas"),(80,"Feijão preto caseiro","feijão preto"),(120,"Moranga cabotiá refogada em cubos","moranga cabotiá em cubos")]),
 "R7":("Pappardelle ao molho de tomate com almôndegas, beterraba e cenoura",[(45,"Pappardelle cozido","pappardelle"),(15,SUGO,"molho de tomate (sobre a massa)"),(110,"Almôndegas assadas","almôndegas"),(45,"Beterraba cozida em cubos","beterraba em cubos"),(45,"Cenoura grelhada em palito","cenoura cozida")]),
 "R8":("Arroz com carne moída light, feijão, beterraba e cenoura",[(60,"Arroz branco soltinho (método massa)","arroz branco"),(110,"Carne moída light ao molho","carne moída light ao molho de tomate"),(80,"Feijão preto caseiro","feijão preto"),(30,"Beterraba cozida em cubos","beterraba em cubos"),(30,"Cenoura grelhada em palito","cenoura cozida")]),
 "R9":("Arroz com carne moída light, lentilha e moranga",[(60,"Arroz branco soltinho (método massa)","arroz branco"),(110,"Carne moída light ao molho","carne moída light ao molho de tomate"),(80,"Lentilha cozida","lentilha"),(60,"Moranga cabotiá refogada em cubos","moranga cabotiá em cubos")]),
}
P7=[(120,"Arroz branco soltinho (método massa)"),(120,"Iscas de carne para strogonoff"),(80,"Molho de strogonoff (carne)"),(80,"Batata sauté")]
DIAS=[("QUINTA","10/12","30 personalizadas · RAQUEL ABELIN (5 R1 · 5 R2 · 5 R3 · 5 R7 · 5 R8 · 5 R9)",{f:0 for f in []},[]),("SEXTA","11/12","50 P7",{},[])]
def soma(pairs):
    d={}
    for g,f,q in pairs: d[f]=d.get(f,0)+g*q/1000
    return d
dia_q=soma([(g,f,5) for c,(_,its) in R.items() for g,f,_ in its])
dia_s=soma([(g,f,50) for g,f in P7])
if "Couve refogada (sem farofa)" in dia_q: dia_q["Couve refogada (sem farofa)"]*=1.10
def expand(prep,kg):
    """-> (insumos dict, kg de sugo embutido)"""
    ins={}; sugo=0
    for n,v,u in F[prep]:
        if "Molho de tomate natural" in n and prep!=SUGO: sugo+=v*kg/1000; continue
        if n.lower().startswith("água"): continue
        ins[(n,u)]=ins.get((n,u),0)+v*kg
    return ins,sugo
import re
def curto(n):
    n=n.split('(')[0].split(',')[0].strip().lower()
    return re.sub(r'\s+(crua?|seco|limpa?|com casca|descascada|inteira|em floretes.*)$','',re.sub(r'\s+(crua?|seco|limpa?|com casca|descascada)\b','',n)).strip()
def br(x): return f'{x:.2f}'.replace('.',',')
def fmt_kg(x,u="g"):
    if u=="un": return f"{math.ceil(x)} un"
    big="kg" if u=="g" else "L"; small=u
    return (f"{x/1000:.3f}".replace(".",",")+" "+big) if x>=1000 else f"{round(x)} {small}"
def folha(dia,data,faixa,prod):
    # molho de tomate embutido vira produção própria
    emb={}
    for p,kg in list(prod.items()):
        if p!=SUGO:
            _,sg=expand(p,kg)
            if sg: emb[p]=sg
    if emb: prod[SUGO]=prod.get(SUGO,0)+sum(emb.values())
    tot=0; rows=""
    for cat,ps in CAT.items():
        sub=""
        for p in ps:
            if p not in prod: continue
            kg=prod[p]; ins,_=expand(p,kg); main=F[p][0]
            cru=fmt_kg(main[1]*kg,main[2])
            if p in emb:
                sub+=f'<tr><td>{html.escape(NOME.get(p,p))}</td><td class=k>{br(kg)} kg</td><td class=c>↓ separado</td><td class=ok></td></tr>'
                sub+=f'<tr class=sb><td>↳ {SUBN.get(p,main[0])}</td><td class=k>{br(kg-emb[p])} kg</td><td class=c>{cru}</td><td class=ok>☐</td></tr>'
                sub+=f'<tr class=sb><td>↳ molho de tomate</td><td class=k>{br(emb[p])} kg</td><td class=c>vem do molho de tomate abaixo</td><td class=ok></td></tr>'
            else:
                extra=""
                if p==SUGO and emb: extra=f'<div class=obs>inclui {br(sum(emb.values()))} kg que vão na carne moída e no frango desfiado</div>'
                sub+=f'<tr><td>{html.escape(NOME.get(p,p))}{extra}</td><td class=k>{br(kg)} kg</td><td class=c>{cru} {html.escape(curto(main[0]))}</td><td class=ok>☐</td></tr>'
        if sub: rows+=f'<tr class=cat><td colspan=4>{cat}</td></tr>'+sub
    return f'<section><div class=hd><span>{dia} · {data}</span><span>{faixa.split(" ")[0]} marmitas</span></div><div class=fx>{html.escape(faixa)}</div><table><colgroup><col class=a><col class=b><col class=c><col class=d></colgroup><tr class=th><td>Preparação</td><td>Produzir (pronto)</td><td>Insumo cru</td><td>OK</td></tr>{rows}</table><div class=rod>{ROD[dia]}</div></section>'
ROD={"QUINTA":"Personalizada da Raquel: legumes <b>cozidos, não grelhados</b> · iscas de <b>alcatra</b> (só em personalizada) · montar tudo frio · adesivo genérico · embalagem G302.<br>Couve já está com +10%. Pappardelle: fator ainda suspeito, pesar o lote.",
     "SEXTA":"P7: carne e molho de strogonoff <b>produzidos separados</b> (120 g de carne + 80 g de molho por marmita) · batata sauté com <b>batata baby com casca</b>."}
CSS="""@page{size:A4;margin:9mm}body{font-family:DejaVu Sans,Arial,sans-serif;margin:0;color:#111}section{page-break-after:always}section:last-child{page-break-after:auto}
.hd{background:#1b4b44;color:#fff;font-size:30px;font-weight:bold;padding:8px 14px;display:flex;justify-content:space-between}.fx{background:#e8efe9;font-size:19px;font-weight:bold;padding:6px 14px;margin-bottom:6px}
table{width:100%;border-collapse:collapse;table-layout:fixed}col.a{width:41%}col.b{width:15%}col.c{width:37%}col.d{width:7%}td{font-size:17px;padding:4px 8px;border-bottom:1px solid #bbb;vertical-align:top}.th td{font-size:13px;font-weight:bold;background:#ddd}
.cat td{background:#56723f;color:#fff;font-weight:bold;font-size:16px;padding:4px 8px}.k{text-align:right;white-space:nowrap;font-weight:bold}.c{text-align:right;white-space:nowrap}.ok{width:50px;text-align:center;font-size:26px}
.sb td{font-size:15px;color:#333;padding-left:28px}.obs{font-size:13px;color:#b35a00}.rod{margin-top:12px;border:3px solid #e65100;padding:8px 12px;font-size:16px}
.mt{border:2.5px solid #1b4b44;border-radius:6px;padding:6px 10px;margin-bottom:9px;break-inside:avoid}.mh{display:flex;justify-content:space-between;font-size:24px;font-weight:bold;color:#1b4b44}.md{font-size:14px;color:#444;margin-bottom:3px}.mt td{font-size:18px;padding:3px 6px}.g{width:80px;text-align:right;font-weight:bold}
h1{background:#1b4b44;color:#fff;font-size:24px;padding:8px 14px;margin:0 0 4px}.sub{font-size:15px;margin:0 0 10px;padding:4px 14px;background:#e8efe9;font-weight:bold}
h2{background:#56723f;color:#fff;font-size:16px;padding:4px 10px;margin:12px 0 4px}.cp td{font-size:16px;padding:4px 8px}.cp .q{text-align:right;font-weight:bold;white-space:nowrap;width:130px}"""
def doc(body): return f'<!DOCTYPE html><html><head><meta charset=utf-8><style>{CSS}</style></head><body>{body}</body></html>'
open(f"{OUT}/producao.html","w").write(doc(folha("QUINTA","10/12",DIAS[0][2],dict(dia_q))+folha("SEXTA","11/12","50 P7",dict(dia_s))))
# --- montagem Raquel
cards="".join(f'<div class=mt><div class=mh><span>{c} · Raquel</span><span>5 un · {sum(g for g,_,_ in its)} g · G302</span></div><div class=md>{html.escape(t)}</div><table>'+"".join(f'<tr><td class=g>{g} g</td><td>{html.escape(l)}</td><td class=ok>☐</td></tr>' for g,_,l in its)+'</table></div>' for c,(t,its) in R.items())
open(f"{OUT}/montagem-raquel.html","w").write(doc(f'<h1>QUINTA 10/12 · MONTAGEM · RAQUEL ABELIN</h1><div class=sub>30 marmitas (5 de cada) · adesivo genérico · embalagem G302 · montar tudo frio · legumes cozidos, não grelhados</div>{cards}'))
# --- compras
LIMPEZA={"cebola":1.11,"alho":1.18,"cenoura":1.18,"tomate":1.03}
MAP=[("couve","HORTI","Couve-manteiga"),("óleo","OLEO","Óleo"),("azeite","OLEO","Azeite"),("creme de leite","LAT","Creme de leite"),("manteiga","LAT","Manteiga / margarina"),("margarina","LAT","Manteiga / margarina"),("patinho","CARNES","Carne moída magra (patinho ou coxão-mole)"),("carne moída","CARNES","Carne moída"),("peito de frango","CARNES","Peito de frango"),("alcatra","CARNES","Alcatra limpa em iscas"),("paleta","CARNES","Paleta bovina em iscas"),
 ("cebola","HORTI","Cebola"),("alho","HORTI","Alho"),("tomate maduro","HORTI","Tomate maduro"),("couve","HORTI","Couve-manteiga"),("moranga","HORTI","Moranga cabotiá (com casca)"),("cenoura","HORTI","Cenoura"),("beterraba","HORTI","Beterraba (com casca)"),("batata baby","HORTI","Batata baby"),("salsinha","HORTI","Salsinha"),("cheiro-verde","HORTI","Salsinha"),("manjericão","HORTI","Manjericão"),
 ("leite","LAT","Leite integral"),("creme de leite","LAT","Creme de leite"),("manteiga","LAT","Manteiga / margarina"),("margarina","LAT","Manteiga / margarina"),("ovos","LAT","Ovos"),
 ("arroz branco","SECOS","Arroz branco"),("penne","SECOS","Penne"),("pappardelle","SECOS","Pappardelle"),("feijão preto","SECOS","Feijão preto"),("lentilha","SECOS","Lentilha"),("farinha de trigo","SECOS","Farinha de trigo"),("farelo de aveia","SECOS","Farinha de rosca ou farelo de aveia"),("extrato de tomate","SECOS","Extrato de tomate"),("mostarda","SECOS","Mostarda amarela"),
 ("azeite","OLEO","Azeite"),("óleo","OLEO","Óleo"),("açúcar","SECOS","Açúcar"),
 ("sal grosso","TEMP","Sal grosso"),("sal","TEMP","Sal"),("páprica","TEMP","Páprica"),("pimenta","TEMP","Pimenta-do-reino"),("noz-moscada","TEMP","Noz-moscada"),("louro","TEMP","Folha de louro"),("bacon","TEMP","Bacon em pó")]
def compras(prods):
    tot={}
    for prod in prods:
        prod=dict(prod); sug=0
        for p,kg in list(prod.items()):
            ins,sg=expand(p,kg); sug+=sg
            for (n,u),v in ins.items(): tot[(n,u)]=tot.get((n,u),0)+v
        if sug:
            ins,_=expand(SUGO,sug)
            for (n,u),v in ins.items(): tot[(n,u)]=tot.get((n,u),0)+v
    out={}
    for (n,u),v in tot.items():
        low=n.lower()
        for k,sec,nome in MAP:
            if k in low:
                if sec=="OLEO": sec="SECOS"
                f=next((LIMPEZA[x] for x in LIMPEZA if low.startswith(x) or (x=="tomate" and "tomate maduro" in low)),1)
                uu='g' if nome.startswith('Manteiga') else u
                out[(sec,nome,uu)]=out.get((sec,nome,uu),0)+v*f; break
        else: out[("SECOS",n,u)]=out.get(("SECOS",n,u),0)+v
    return out
c=compras([dia_q,dia_s])
SEC=[("CARNES","CARNES · LOTE 2 — comprar quinta (quinta e sexta)"),("HORTI","HORTIFRÚTI (já com a perda de limpeza)"),("LAT","LATICÍNIOS, OVOS E CONGELADOS"),("SECOS","SECOS E DEMAIS"),("TEMP","TEMPEROS")]
body='<h1>LISTA DE COMPRAS · Raquel (quinta) + 50 P7 (sexta)</h1><div class=sub>Somente o que é preciso para estes dois pedidos · sem desconto de estoque (não informado) · pesos de insumo limpo</div>'
for k,t in SEC:
    its=sorted([(n,u,v) for (s,n,u),v in c.items() if s==k],key=lambda x:-x[2] if x[1]!="un" else 0)
    if its: body+=f'<h2>{t}</h2><table class=cp>'+"".join(f'<tr><td>{html.escape(n)}</td><td class=q>{fmt_kg(v,u)}</td><td class=ok>☐</td></tr>' for n,u,v in its)+'</table>'
open(f"{OUT}/compras.html","w").write(doc(body))
import json; json.dump({"quinta":dia_q,"sexta":dia_s,"compras":{f"{s}|{n}|{u}":v for (s,n,u),v in c.items()}},open(f"{OUT}/dados.json","w"),ensure_ascii=False,indent=1)
