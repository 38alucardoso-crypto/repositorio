"""Semana completa: produção por dia (rodapé com almoço da equipe e lembretes), montagem das personalizadas e compras.
Uso: python3 semana.py BASE OUTDIR pedido.py   (pedido.py define DIAS)"""
import sys,os,html,math,re,json,runpy
sys.path.insert(0,os.path.dirname(__file__))
import fichas, personalizada as PZ
BASE,OUT,PED=sys.argv[1],sys.argv[2],sys.argv[3]; os.makedirs(OUT,exist_ok=True)
F=fichas.load(BASE)
F["Milho (congelado)"]=[("Milho em grão congelado",1000.0,"g")]; F["Ervilha (congelada)"]=[("Ervilha congelada",1000.0,"g")]
PZ.F=F
SRC=open(BASE).read()
DIAS=runpy.run_path(PED)["DIAS"]
SUGO="Molho de tomate natural (sugo)"; FAROFA="Farofa da casa"
# ---------- cardápio §3
sec=SRC[SRC.index("## 3. Cardápio atual"):SRC.index("## 4. Fatores de cocção")]
MENU={};EXTRA={};cur=None
for l in sec.split("\n"):
    m=re.match(r"\*\*(\w+)\*\* · G\d+",l)
    if m: cur=m.group(1); MENU[cur]=[]; EXTRA[cur]=[]; continue
    if cur and l.startswith("| ") and not l.startswith("| Item") and not l.startswith("|---"):
        c=[x.strip() for x in l.strip("|").split("|")]
        MENU[cur].append((float(c[2]),c[1]))
    if cur and l.startswith("Rótulo:"):
        for it in l[7:].split(";"):
            m2=re.match(r"\s*(\d+)\s*g\s*(.*)",it)
            if m2 and re.search(r"mussarela|linhaça|mix de grãos",m2.group(2)): EXTRA[cur].append((float(m2.group(1)),m2.group(2).strip()))
EXTRA.setdefault("L9",[]); 
if not any("linhaça" in n for _,n in EXTRA["L9"]): EXTRA["L9"].append((2,"linhaça dourada"))
SO_CUSTO={("P15",SUGO)}  # regra 6: molho da P15 só no custo
MOLHO_CARNE={"L2","L4","L5","H6","P1","P14"}
# ---------- categoria das fichas (§6)
s6=SRC[SRC.index("## 6. Ficha técnica completa"):SRC.index("## 7. Modelo das folhas")]
CATF={};sub=None
for l in s6.split("\n"):
    if l.startswith("### "): sub=l[4:].strip()
    if l.startswith("#### "): CATF[l[5:].strip()]=sub
def cat(f):
    if f in("Milho (congelado)","Ervilha (congelada)"): return "LEGUMES"
    c=CATF.get(f,"")
    if re.search(r"feijão|lentilha|grão-de-bico",f,re.I) or c=="Molhos e bases": return "LEGUMINOSAS E MOLHOS"
    if c=="Proteínas": return "PROTEÍNAS"
    if c in("Arroz e grãos","Massas"): return "CARBOIDRATOS"
    if re.search(r"purê|batata|aipim|caldo|polenta",f,re.I): return "CARBOIDRATOS"
    return "LEGUMES"
NOME={"Arroz branco soltinho (método massa)":"Arroz branco soltinho","Couve refogada com farofa":"Couve com farofa (já com +10%)","Ervilha e milho (in natura congelados)":"Ervilha (congelada)","Milho (congelado)":"Milho (congelado)"}
# ---------- soma por dia
def dia_prod(d):
    prod={};ext={};mont=[]
    for q,cod in d["menu"]:
        for g,f in MENU[cod]:
            if (cod,f) in SO_CUSTO: continue
            prod[f]=prod.get(f,0)+g*q/1000
        for g,n in EXTRA.get(cod,[]): ext[n]=ext.get(n,0)+g*q
    for key in d.get("pers",[]):
        for cod,q,_,its in PZ.CLI[key]["itens"]:
            for g,p,_ in its:
                f=PZ.P[p][0]
                if p in("Milho (congelado)","Ervilha (congelada)"): f=p
                if f is None: ext["mussarela"]=ext.get("mussarela",0)+g*q; continue
                prod[f]=prod.get(f,0)+g*q/1000
    for g,f in d["almoco"]: prod[f]=prod.get(f,0)+g/1000
    for f in list(prod):
        if "Couve" in f: prod[f]*=1.10
    return prod,ext
def embutido(f,kg):
    return sum(v for n,v,u in F[f] if "Molho de tomate natural" in n)*kg/1000 if f!=SUGO else 0
def fk(x,u="g"):
    if u=="un": return f"{math.ceil(x)} un"
    return (f"{x/1000:.3f}".replace(".",",")+(" kg" if u=="g" else " L")) if x>=1000 else f"{round(x)} {u}"
def br(x): return f"{x:.2f}".replace(".",",")
CRU={"Iscas de carne ao molho de tomate":"iscas de paleta","Carne moída light ao molho":"carne moída magra","Iscas de carne para strogonoff":"paleta em iscas","Strogonoff de carne":"paleta em iscas","Frango desfiado ao molho":"peito de frango","Carne moída ao molho de tomate":"carne moída","Frango teriyaki":"filé de peito de frango","Frango crocante em cubos (empanado)":"filé de peito de frango","Filé de frango à parmegiana (bife empanado)":"filé de peito de frango","Frango grelhado em cubos (com salmoura)":"filé de peito de frango","Iscas de frango aceboladas":"peito de frango","Ervilha e milho (in natura congelados)":"ervilha/milho congelado","Batata-doce assada":"batata-doce com casca","Couve refogada com farofa":"couve-manteiga","Penne cozido (L2)":"penne"}
def curto(n): return re.sub(r"\b(crua?|seco|limpa?|com casca|já descascada|descascada|em cubos.*|em rodelas|em floretes.*|cortada.*|fatiado fino|e congelada|maduro|já limpos)\b","",n.split("(")[0].lower()).replace(" ,","").strip(" ,")
ROWS_ALM=lambda d:" · ".join(f"{g} g {n}" for g,n in d["almoco_txt"])
# molhos que saem logo abaixo da proteína (pedido do João, 21/12/2026): strogonoff e frango cremoso
ANEXO={"P7":{"Molho de strogonoff (carne)":("Iscas de carne para strogonoff","molho de strogonoff")},
       "M06":{"Molho de strogonoff (carne)":("Iscas de carne para strogonoff","molho de strogonoff")},
       "P8":{"Molho bechamel (molho branco)":("Frango grelhado em cubos (com salmoura)","molho cremoso da P8 (receita do molho branco)")}}
# fichas que já vêm com o molho: mostrar carne e molho separados (120 g de carne : 100 g de molho)
COMB={"Strogonoff de carne":("paleta em iscas",120/220,"molho de strogonoff"),"Strogonoff de frango":("peito de frango",120/220,"molho de strogonoff")}
def anexos(d):
    an={}
    for q,cod in d["menu"]:
        for g,f in MENU[cod]:
            if f in ANEXO.get(cod,{}):
                pr,lab=ANEXO[cod][f]; k=(pr,f,lab); an[k]=an.get(k,0)+g*q/1000
    return an
def folha(d):
    prod,ext=dia_prod(d)
    emb={f:embutido(f,kg) for f,kg in prod.items()}; emb={f:v for f,v in emb.items() if v}
    if emb: prod[SUGO]=prod.get(SUGO,0)+sum(emb.values())
    an=anexos(d); prod_v=dict(prod)
    for (pr,mf,lab),kg in an.items(): prod_v[mf]=prod_v.get(mf,0)-kg
    rows=""
    for ct in ["CARBOIDRATOS","PROTEÍNAS","LEGUMES","LEGUMINOSAS E MOLHOS"]:
        sb=""
        for f in sorted(prod_v,key=lambda x:-prod_v[x]):
            if cat(f)!=ct or prod_v[f]<0.005: continue
            kg=prod_v[f]; n,v,u=F[f][0]; cru=f"{fk(v*kg,u)} {CRU.get(f,curto(n))}"
            nm=html.escape(NOME.get(f,f))
            if f in COMB:
                cn,r,ml=COMB[f]; lt=next((vv for nn,vv,uu in F[f] if "Leite" in nn),0)
                sb+=f"<tr><td>{nm}</td><td class=k>{br(kg)} kg</td><td class=c>↓ separado</td><td class=ok></td></tr>"
                sb+=f"<tr class=sb><td>↳ carne pronta ({cn})</td><td class=k>{br(kg*r)} kg</td><td class=c>{fk(v*kg,u)} {cn}</td><td class=ok>☐</td></tr>"
                sb+=f"<tr class=sb><td>↳ {ml}</td><td class=k>{br(kg*(1-r))} kg</td><td class=c>{fk(lt*kg,'ml')} leite integral</td><td class=ok>☐</td></tr>"
                continue
            if f in emb:
                sb+=f"<tr><td>{nm}</td><td class=k>{br(kg)} kg</td><td class=c>↓ separado</td><td class=ok></td></tr>"
                sb+=f"<tr class=sb><td>↳ {CRU.get(f,curto(n))} pronta</td><td class=k>{br(kg-emb[f])} kg</td><td class=c>{cru}</td><td class=ok>☐</td></tr>"
                sb+=f"<tr class=sb><td>↳ molho de tomate ⚠ pesar: só este vai na panela</td><td class=k>{br(emb[f])} kg</td><td class=c>vem do molho de tomate</td><td class=ok></td></tr>"
            else:
                obs=f"<div class=obs>inclui {br(sum(emb.values()))} kg que vão na panela da carne/frango</div>" if f==SUGO and emb else ""
                sb+=f"<tr><td>{nm}{obs}</td><td class=k>{br(kg)} kg</td><td class=c>{cru}</td><td class=ok>☐</td></tr>"
            for (pr,mf,lab),mk in an.items():
                if pr!=f: continue
                mn,mv,mu=F[mf][0]
                sb+=f"<tr class=sb><td>↳ {html.escape(lab)} · fazer à parte</td><td class=k>{br(mk)} kg</td><td class=c>{fk(mv*mk,mu)} {curto(mn)}</td><td class=ok>☐</td></tr>"
        if ct=="LEGUMINOSAS E MOLHOS":
            for n,g in ext.items(): sb+=f"<tr><td>{html.escape(n.capitalize())} · montagem</td><td class=k>{fk(g)}</td><td class=c>—</td><td class=ok>☐</td></tr>"
        if sb: rows+=f"<tr class=cat><td colspan=4>{ct}</td></tr>"+sb
    tot=sum(q for q,_ in d["menu"])+sum(sum(q for _,q,_,_ in PZ.CLI[k]["itens"]) for k in d.get("pers",[]))
    faixa=" · ".join(f"{q} {c}" for q,c in d["menu"])+"".join(f" · {sum(q for _,q,_,_ in PZ.CLI[k]['itens'])} {PZ.CLI[k]['nome']}" for k in d.get("pers",[]))
    lemb=[]
    mc=[c for _,c in d["menu"] if c in MOLHO_CARNE]
    if mc: lemb.append(f"⚠ <b>Guardar o molho da carne para {', '.join(mc)}</b> · cerca de 40 g por marmita, por cima da carne")
    if emb: lemb.append("⚠ Carne moída / frango desfiado: <b>pesar o molho</b> · só o da linha ↳ vai na panela")
    if any("Couve" in f for f in prod): lemb.append("Couve já está com +10%")
    if d.get("pers"): lemb.append("Personalizadas: legumes <b>cozidos, não grelhados</b> · adesivo genérico · G302 · montagem em folha separada")
    lemb+=d.get("obs",[])
    rod=(f"<div class=alm><b>🍽 ALMOÇO DA EQUIPE:</b> {html.escape(ROWS_ALM(d))} <span class=sm>(já somado na produção acima)</span></div>" if d.get("almoco_txt") else "")+"".join(f"<div class=lb>{x}</div>" for x in lemb)
    # listas extras (ex.: Cafeteria Moca): outra lista na mesma página, fora das marmitas, mas somada nas compras
    exh=""; prod_c=dict(prod)
    for ex in d.get("extra",[]):
        lin=""
        for g,f,lab in ex["itens"]:
            kg=g/1000; n,v,u=F[f][0]; prod_c[f]=prod_c.get(f,0)+kg
            lin+=f"<tr><td>{html.escape(lab)}</td><td class=k>{br(kg)} kg</td><td class=c>{fk(v*kg,u)} {CRU.get(f,curto(n))}</td><td class=ok>☐</td></tr>"
        exh+=f"<div class=exh>☕ {html.escape(ex['titulo'])}</div><div class=exs>{html.escape(ex.get('obs',''))}</div><table class=ext><colgroup><col class=a><col class=b><col class=c><col class=d></colgroup><tr class=th><td>Preparação</td><td>Produzir (pronto)</td><td>Insumo cru</td><td>OK</td></tr>{lin}</table>"
    return f"<section><div class=hd><span>{d['dia']} · {d['data']}</span><span>{tot} marmitas</span></div><div class=fx>{html.escape(faixa)}</div><table><colgroup><col class=a><col class=b><col class=c><col class=d></colgroup><tr class=th><td>Preparação</td><td>Produzir (pronto)</td><td>Insumo cru</td><td>OK</td></tr>{rows}</table><div class=rod>{rod}</div>{exh}</section>",prod_c,emb
CSS=PZ.CSS+"td{padding:1px 7px;font-size:14px}.rod{margin-top:6px}.sb td{font-size:12.5px}.hd{font-size:22px;padding:5px 12px}.fx{font-size:15px;padding:4px 12px;margin-bottom:3px}.cat td{font-size:13px;padding:2px 8px}.ok{font-size:16px;line-height:1}.obs{font-size:11px}.alm{font-size:16px;padding:4px 0 6px;border-bottom:1px dashed #e65100;margin-bottom:4px}.lb{font-size:14px;padding:2px 0}.sm{font-size:12px;color:#666}.rod{padding:6px 12px}.exh{margin-top:12px;background:#4e342e;color:#fff;font-size:18px;font-weight:700;padding:5px 12px}.exs{font-size:13px;padding:3px 12px;color:#4e342e}"
doc=lambda b:f"<!DOCTYPE html><html><head><meta charset=utf-8><style>{CSS}</style></head><body>{b}</body></html>"
pags=[];PRODS=[]
for d in DIAS:
    h,prod,emb=folha(d); pags.append(h); PRODS.append((d,prod,emb))
open(f"{OUT}/producao.html","w").write(doc("".join(pags)))
# montagem personalizadas
mont=""
for d in DIAS:
    for key in d.get("pers",[]):
        c=PZ.CLI[key]; tot=sum(q for _,q,_,_ in c["itens"]); faixa=" · ".join(f"{q} {cod}" for cod,q,_,_ in c["itens"])
        cards="".join(f'<div class=mt><div class=mh><span>{cod} · {c["nome"].split()[0].title()}</span><span>{q} un · {sum(g for g,_,_ in its)} g · G302</span></div><div class=md>{html.escape(t)}</div><table>'+"".join(f'<tr><td class=g>{g} g</td><td>{html.escape(l)}</td><td class=ok>☐</td></tr>' for g,_,l in its)+'</table></div>' for cod,q,t,its in c["itens"])
        mont+=f'<section><h1>{d["dia"]} {d["data"]} · MONTAGEM · {c["nome"]}</h1><div class=sub>{tot} marmitas · {faixa} · adesivo genérico · G302 · montar tudo frio</div>{cards}<div class=rod>{c["obs"]}</div></section>'
open(f"{OUT}/montagem-personalizadas.html","w").write(doc(mont))
# ---------- compras
def expand(f,kg,acc):
    for n,v,u in F[f]:
        q=v*kg
        if "Molho de tomate natural" in n and f!=SUGO: continue  # vem pela produção de sugo
        if "Farofa pronta" in n: expand(FAROFA,q/1000,acc); continue
        if re.match(r"(SALMOURA — |MOLHO — )?água|caldo de legumes",n,re.I): continue
        acc[(n,u)]=acc.get((n,u),0)+q
MAP=[(r"óleo para fritura","RESTO","Óleo para fritura",1),(r"couve-manteiga","HORTI","Couve-manteiga",1),(r"couve-flor","HORTI","Couve-flor (floretes)",1.25),(r"óleo|azeite.*óleo|óleo.*azeite","RESTO","Óleo de soja",1),(r"azeite","RESTO","Azeite",1),(r"creme de leite","RESTO","Creme de leite",1),(r"manteiga|margarina","RESTO","Manteiga / margarina",1),
 (r"patinho|coxão","CARNES","Carne moída magra (patinho ou coxão-mole)",1),(r"sobrecoxa","CARNES","Sobrecoxa desossada sem pele",1),(r"carne moída","CARNES","Carne moída",1),(r"paleta bovina em cubos grandes","CARNES","Paleta para carne desfiada (peça, cortar em cubos grandes)",1),(r"paleta","CARNES","Paleta em iscas",1),(r"peito de frango|filé de peito","CARNES","Peito de frango (filé)",1),(r"tilápia","CARNES","Filé de tilápia",1),(r"salmão","CARNES","Filé de salmão",1),
 (r"alho-poró","HORTI","Alho-poró",1.3),(r"cebola","HORTI","Cebola",1.11),(r"\balho\b","HORTI","Alho",1.18),(r"tomate maduro","HORTI","Tomate maduro",1.03),(r"moranga","HORTI","Moranga cabotiá (com casca)",1),(r"cenoura","HORTI","Cenoura",1.18),(r"beterraba","HORTI","Beterraba",1),(r"batata baby","HORTI","Batata baby",1),(r"batata-doce","HORTI","Batata-doce",1),(r"batata inglesa crua com casca","HORTI","Batata inglesa",1),(r"batata inglesa","HORTI","Batata inglesa",1.18),(r"brócolis","HORTI","Brócolis (floretes)",1.6),(r"repolho","HORTI","Repolho",1.1),(r"salsinha","HORTI","Salsinha",1),(r"manjericão fresco","HORTI","Manjericão fresco",1),(r"gengibre","HORTI","Gengibre",1.1),(r"suco de laranja","HORTI","Laranja (suco)",1),(r"mandioca","RESTO","Mandioca limpa congelada",1),
 (r"ervilha ou milho|ervilha","RESTO","Ervilha congelada",1),(r"milho em grão","RESTO","Milho congelado",1),
 (r"leite","RESTO","Leite integral",1),(r"\bovos?\b","RESTO","Ovos",1),(r"arroz branco","RESTO","Arroz branco",1),(r"arroz integral","RESTO","Arroz integral",1),(r"arroz arbóreo","RESTO","Arroz arbóreo",1),(r"fusilli","RESTO","Fusilli",1),(r"pappardelle","RESTO","Pappardelle",1),(r"penne","RESTO","Penne",1),(r"espaguete integral","RESTO","Espaguete integral",1),(r"feijão preto","RESTO","Feijão preto",1),(r"feijão carioca","RESTO","Feijão carioca",1),(r"lentilha","RESTO","Lentilha",1),(r"grão-de-bico","RESTO","Grão-de-bico",1),(r"farinha panko","RESTO","Farinha panko",1),(r"farinha de trigo|farinha para polvilhar","RESTO","Farinha de trigo",1),(r"farinha de mandioca","RESTO","Farinha de mandioca",1),(r"amido","RESTO","Amido de milho",1),(r"extrato de tomate","RESTO","Extrato de tomate",1),(r"mostarda","RESTO","Mostarda amarela",1),(r"açúcar mascavo","RESTO","Açúcar mascavo",1),(r"açúcar","RESTO","Açúcar",1),(r"mel\b","RESTO","Mel",1),(r"vinagre","RESTO","Vinagre",1),(r"vinho","RESTO","Vinho branco seco",1),(r"mussarela","RESTO","Mussarela",1),(r"linhaça","RESTO","Linhaça dourada",1),(r"mix de grãos","RESTO","Mix de grãos e sementes",1),
 (r"sal grosso","TEMP","Sal grosso",1),(r"\bsal\b","TEMP","Sal",1),(r"páprica defumada","TEMP","Páprica defumada",1),(r"páprica","TEMP","Páprica doce",1),(r"pimenta","TEMP","Pimenta-do-reino",1),(r"noz-moscada","TEMP","Noz-moscada",1),(r"louro","TEMP","Folha de louro",1),(r"bacon","TEMP","Bacon em pó",1),(r"lemon pepper","TEMP","Lemon pepper",1),(r"orégano|manjericão ou orégano","TEMP","Orégano",1),(r"canela","TEMP","Canela em pó",1),(r"shoyu","TEMP","Shoyu",1),(r"gergelim","TEMP","Gergelim",1)]
def classif(n):
    for rx,ct,nm,lf in MAP:
        if re.search(rx,n,re.I): return ct,nm,lf
    return "RESTO",n,1
def compras(prods_dias):
    acc={}
    for d,prod,emb in prods_dias:
        a={}
        for f,kg in prod.items(): expand(f,kg,a)
        _,ext=dia_prod(d)
        for n,g in ext.items(): a[(n,"g")]=a.get((n,"g"),0)+g
        for (n,u),q in a.items():
            ct,nm,lf=classif(n)
            if re.search(r"ovo",n,re.I) and u=="g": q,u=q/50,"un"
            k=(ct,nm,u,d["lote"] if ct=="CARNES" else 0)
            acc[k]=acc.get(k,0)+q*lf
    return acc
ACC=compras(PRODS)
for (ct,nm,u,l),g in runpy.run_path(PED).get("AJUSTE_COMPRAS",{}).items(): ACC[(ct,nm,u,l)]=ACC.get((ct,nm,u,l),0)+g
TEM=runpy.run_path(PED).get("ESTOQUE",{})  # nome de compra -> quantidade em g/ml/un
for k in list(ACC):
    if k[1] in TEM: ACC[k]=ACC[k]-TEM[k[1]]
ACC={k:v for k,v in ACC.items() if v>0}
def fq(q,u):
    if u=="un": return f"{math.ceil(q)} un"
    if u=="ml": return f"{q/1000:.1f} L".replace(".",",") if q>=1000 else f"{math.ceil(q/50)*50:.0f} ml"
    return f"{q/1000:.2f} kg".replace(".",",") if q>=1000 else f"{math.ceil(q/10)*10:.0f} g"
out={"carnes_lote1":[],"carnes_lote2":[],"horti":[],"temperos":[],"restante":[]}
for (ct,nm,u,l),q in sorted(ACC.items(),key=lambda x:(x[0][0],-x[1])):
    item=f"{nm} — {fq(q,u)}"
    if nm=="Óleo para fritura": item=f"Óleo para fritura — conferir o tacho (a ficha soma {fq(q,u)}, mas o óleo é reaproveitado)"
    if ct=="CARNES": out["carnes_lote1" if l==1 else "carnes_lote2"].append(item)
    else: out={"HORTI":"horti","TEMP":"temperos","RESTO":"restante"}[ct] and out; out[{"HORTI":"horti","TEMP":"temperos","RESTO":"restante"}[ct]].append(item)
json.dump(out,open(f"{OUT}/compras.json","w"),ensure_ascii=False,indent=1)
md="# Compras\n"+"".join(f"\n## {k}\n"+"".join(f"- {i}\n" for i in v) for k,v in out.items())
open(f"{OUT}/compras.md","w").write(md); print(md)

# ---------- adesivos (1 por marmita do cardápio; personalizadas usam o genérico; extras não levam adesivo)
NOM=runpy.run_path(PED).get("NOMES",{}); EST_AD=runpy.run_path(PED).get("ESTOQUE_ADESIVOS",{})
ad=""
for d in DIAS:
    lin=""
    for q,cod in d["menu"]:
        e=EST_AD.get(cod); imp=(max(q-e,0) if e is not None else q)
        lin+=f"<tr><td><b>{cod}</b></td><td>{html.escape(NOM.get(cod,''))}</td><td class=k>{q}</td><td class=k>{'' if e is None else e}</td><td class=k><b>{imp}</b></td><td class=ok>☐</td></tr>"
    for key in d.get("pers",[]):
        t=sum(q for _,q,_,_ in PZ.CLI[key]["itens"]); lin+=f"<tr><td>—</td><td>Adesivo genérico · {html.escape(PZ.CLI[key]['nome'])}</td><td class=k>{t}</td><td class=k></td><td class=k>usar {t}</td><td class=ok>☐</td></tr>"
    tot=sum(q for q,_ in d["menu"])
    nota="Estoque de adesivos não informado: a coluna Imprimir considera estoque zero. Conferir antes de imprimir." if not EST_AD else ""
    if d.get("extra"): nota+=" Os pedidos da "+", ".join(x["titulo"] for x in d["extra"])+" vão a granel e não levam adesivo de marmita."
    ad+=f"<section><div class=hd><span>ADESIVOS · {d['dia']} · {d['data']}</span><span>{tot} marmitas</span></div><table><colgroup><col style='width:9%'><col style='width:51%'><col style='width:10%'><col style='width:10%'><col style='width:12%'><col style='width:8%'></colgroup><tr class=th><td>Código</td><td>Marmita</td><td>Precisa</td><td>Estoque</td><td>Imprimir</td><td>OK</td></tr>{lin}</table><div class=rod><div class=lb>{nota}</div></div></section>"
open(f"{OUT}/adesivos.html","w").write(doc(ad))
