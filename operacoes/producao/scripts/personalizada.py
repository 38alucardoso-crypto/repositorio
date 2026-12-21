"""Gera produção + montagem (A4) de pedidos personalizados. Uso: python3 personalizada.py BASE OUTDIR"""
import sys,os,html,math,re
sys.path.insert(0,os.path.dirname(__file__)); import fichas
SUGO="Molho de tomate natural (sugo)"
# nome na folha -> (ficha, categoria)
P={
 "Arroz branco soltinho":("Arroz branco soltinho (método massa)","CARBOIDRATOS"),
 "Arroz integral cozido":("Arroz integral cozido","CARBOIDRATOS"),
 "Fusilli cozido":("Fusilli cozido","CARBOIDRATOS"),
 "Espaguete integral cozido":("Espaguete integral cozido","CARBOIDRATOS"),
 "Purê de batata inglesa":("Purê de batata inglesa","CARBOIDRATOS"),
 "Purê de batata-doce":("Purê de batata-doce","CARBOIDRATOS"),
 "Purê de moranga cabotiá":("Purê de moranga cabotiá","CARBOIDRATOS"),
 "Batata-doce assada":("Batata-doce assada","CARBOIDRATOS"),
 "Batata rústica assada":("Batata rústica assada","CARBOIDRATOS"),
 "Aipim cozido em pedaços":("Aipim cozido em pedaços","CARBOIDRATOS"),
 "Iscas de paleta grelhadas":("Iscas de paleta grelhadas","PROTEÍNAS"),
 "Iscas de paleta grelhadas com caldo (P10)":("Iscas de paleta grelhadas com caldo (P10)","PROTEÍNAS"),
 "Iscas de carne aceboladas":("Iscas de carne aceboladas","PROTEÍNAS"),
 "Carne de panela desfiada":("Carne de panela desfiada (paleta)","PROTEÍNAS"),
 "Couve-flor branqueada":("Couve-flor branqueada","LEGUMES"),
 "Grão-de-bico cozido":("Grão-de-bico cozido","LEGUMINOSAS E MOLHOS"),
 "Strogonoff de frango":("Strogonoff de frango","PROTEÍNAS"),
 "Carne moída ao molho de tomate":("Carne moída ao molho de tomate","PROTEÍNAS"),
 "Frango desfiado ao molho":("Frango desfiado ao molho","PROTEÍNAS"),
 "Frango grelhado (torradinho)":("Frango grelhado em cubos (com salmoura)","PROTEÍNAS"),
 "Bife de frango grelhado":("Frango grelhado em cubos (com salmoura)","PROTEÍNAS"),
 "Frango ao molho de laranja":("Frango ao molho de laranja","PROTEÍNAS"),
 "Frango teriyaki":("Frango teriyaki","PROTEÍNAS"),
 "Tilápia grelhada":("Tilápia grelhada","PROTEÍNAS"),
 "Salmão grelhado":("Salmão grelhado","PROTEÍNAS"),
 "Brócolis branqueado":("Brócolis branqueado","LEGUMES"),
 "Cenoura em cubos (cozida)":("Cenoura grelhada em palito","LEGUMES"),
 "Beterraba cozida em cubos":("Beterraba cozida em cubos","LEGUMES"),
 "Repolho refogado":("Repolho refogado","LEGUMES"),
 "Moranga cabotiá em cubos":("Moranga cabotiá refogada em cubos","LEGUMES"),
 "Milho (congelado)":("Ervilha e milho (in natura congelados)","LEGUMES"),
 "Ervilha (congelada)":("Ervilha e milho (in natura congelados)","LEGUMES"),
 "Tomate e cebola em rodelas":("Tomate e cebola em rodelas","LEGUMES"),
 "Feijão preto caseiro":("Feijão preto caseiro","LEGUMINOSAS E MOLHOS"),
 "Lentilha cozida":("Lentilha cozida","LEGUMINOSAS E MOLHOS"),
 "Molho bechamel (molho branco)":("Molho bechamel (molho branco)","LEGUMINOSAS E MOLHOS"),
 "Molho de tomate (sugo)":(SUGO,"LEGUMINOSAS E MOLHOS"),
 "Mussarela · montagem":(None,"LEGUMINOSAS E MOLHOS"),
}
CLI={
"laura":{"nome":"LAURA AGUILAR","ref":"cardápio Fit Club · D2 2x por semana","obs":"Montar tudo frio · adesivo genérico · embalagem G302 · legumes cozidos, não grelhados · <b>100 g de legumes = 50 g brócolis + 50 g cenoura</b> (o cardápio não especifica).",
 "itens":[
 ("D1",6,"130 g de iscas de carne aceboladas com arroz branco, ervilha e legumes",[(130,"Iscas de carne aceboladas","iscas de carne aceboladas"),(60,"Arroz branco soltinho","arroz branco"),(40,"Ervilha (congelada)","ervilha"),(50,"Brócolis branqueado","brócolis"),(50,"Cenoura em cubos (cozida)","cenoura")]),
 ("D2",12,"Purê de moranga com brócolis, couve-flor e carne desfiada (2x por semana)",[(100,"Purê de moranga cabotiá","purê de moranga"),(50,"Brócolis branqueado","brócolis"),(50,"Couve-flor branqueada","couve-flor"),(130,"Carne de panela desfiada","carne desfiada")]),
 ("D3",6,"Frango grelhado com batata-doce, ervilha e legumes",[(130,"Bife de frango grelhado","frango grelhado"),(80,"Batata-doce assada","batata-doce"),(40,"Ervilha (congelada)","ervilha"),(50,"Brócolis branqueado","brócolis"),(50,"Cenoura em cubos (cozida)","cenoura")]),
 ("D4",6,"Carne moída com arroz branco, grão-de-bico e legumes",[(130,"Carne moída ao molho de tomate","carne moída ao molho"),(60,"Arroz branco soltinho","arroz branco"),(80,"Grão-de-bico cozido","grão-de-bico"),(50,"Brócolis branqueado","brócolis"),(50,"Cenoura em cubos (cozida)","cenoura")])]},
"duda":{"nome":"DUDA AGUIRRE","ref":"pedido de 16/11 com trocas de 10/12","obs":"Montar tudo frio · adesivo genérico · embalagem G302 · legumes cozidos, não grelhados · DU4: frango no fundo, purê por cima e mussarela sobre o purê.",
 "itens":[
 ("DU1",8,"Fusilli ao molho branco com carne moída, brócolis e cenoura",[(90,"Fusilli cozido","fusilli"),(20,"Molho bechamel (molho branco)","molho branco (sobre a massa)"),(130,"Carne moída ao molho de tomate","carne moída ao molho de tomate"),(50,"Brócolis branqueado","brócolis"),(50,"Cenoura em cubos (cozida)","cenoura")]),
 ("DU2",8,"Arroz com strogonoff de frango, feijão, repolho e milho",[(110,"Arroz branco soltinho","arroz branco"),(130,"Strogonoff de frango","strogonoff de frango"),(100,"Feijão preto caseiro","feijão preto"),(50,"Repolho refogado","repolho refogado"),(50,"Milho (congelado)","milho")]),
 ("DU3",7,"Arroz com iscas de carne, feijão, cenoura e repolho",[(110,"Arroz branco soltinho","arroz branco"),(130,"Iscas de paleta grelhadas com caldo (P10)","iscas de carne grelhadas (com o caldo)"),(100,"Feijão preto caseiro","feijão preto"),(50,"Cenoura em cubos (cozida)","cenoura"),(50,"Repolho refogado","repolho refogado")]),
 ("DU4",7,"Escondidinho de frango desfiado com purê de batata, brócolis e milho",[(130,"Frango desfiado ao molho","frango desfiado (fundo)"),(250,"Purê de batata inglesa","purê de batata (cobertura)"),(20,"Mussarela · montagem","mussarela (sobre o purê)"),(50,"Brócolis branqueado","brócolis"),(50,"Milho (congelado)","milho")])]},
"rosa":{"nome":"ROSA","ref":"último pedido: montagem de 26/11/2026","obs":"Rosa: <b>mais sal em todas as preparações</b> · frango <b>torradinho</b> (grelhar mais tempo do primeiro lado) · peixe = filé de tilápia · montar tudo frio · adesivo genérico · G302.",
 "itens":[
 ("RO1",5,"Purê de batata-doce com filé de frango grelhado, tomate e cebola, cenoura e beterraba",[(90,"Purê de batata-doce","purê de batata-doce"),(100,"Frango grelhado (torradinho)","filé de frango grelhado (torradinho)"),(40,"Tomate e cebola em rodelas","tomate e cebola em rodelas (sobre o frango)"),(60,"Cenoura em cubos (cozida)","cenoura"),(60,"Beterraba cozida em cubos","beterraba")]),
 ("RO2",2,"Batata-doce assada com frango ao molho de laranja, beterraba e brócolis",[(100,"Batata-doce assada","batata-doce assada"),(80,"Frango ao molho de laranja","frango ao molho de laranja (com linhaça)"),(60,"Beterraba cozida em cubos","beterraba"),(60,"Brócolis branqueado","brócolis")]),
 ("RO3",5,"Aipim com filé de tilápia grelhado, brócolis e cenoura",[(150,"Aipim cozido em pedaços","aipim"),(100,"Tilápia grelhada","filé de tilápia grelhado"),(60,"Brócolis branqueado","brócolis"),(60,"Cenoura em cubos (cozida)","cenoura")]),
 ("RO4",3,"Purê de moranga com filé de frango grelhado, cenoura e brócolis",[(200,"Purê de moranga cabotiá","purê de moranga"),(100,"Frango grelhado (torradinho)","filé de frango grelhado (torradinho)"),(60,"Cenoura em cubos (cozida)","cenoura"),(60,"Brócolis branqueado","brócolis")])]},
"juliana":{"nome":"JULIANA PIVETTA","ref":"último pedido: 30 marmitas (18 almoços + 12 jantares)","obs":"Montar tudo frio · adesivo genérico · G302 · 2 tipos de legume por marmita · molho vermelho por cima da massa (JU2) e do frango (JU5).",
 "itens":[
 ("JU1",6,"ALMOÇO · Arroz integral com frango teriyaki, feijão preto e legumes",[(80,"Arroz integral cozido","arroz integral"),(100,"Frango teriyaki","frango teriyaki"),(100,"Feijão preto caseiro","feijão preto"),(50,"Cenoura em cubos (cozida)","cenoura"),(50,"Ervilha (congelada)","ervilha")]),
 ("JU2",4,"ALMOÇO · Espaguete integral ao molho vermelho com frango desfiado, feijão e legumes",[(80,"Espaguete integral cozido","espaguete integral"),(20,"Molho de tomate (sugo)","molho vermelho (sobre a massa)"),(100,"Frango desfiado ao molho","frango desfiado"),(80,"Feijão preto caseiro","feijão preto"),(30,"Ervilha (congelada)","ervilha"),(40,"Moranga cabotiá em cubos","moranga cabotiá em cubos"),(30,"Milho (congelado)","milho")]),
 ("JU3",6,"ALMOÇO · Batata rústica com salmão grelhado, lentilha e legumes",[(100,"Batata rústica assada","batata rústica"),(100,"Salmão grelhado","salmão grelhado"),(80,"Lentilha cozida","lentilha"),(50,"Ervilha (congelada)","ervilha"),(50,"Beterraba cozida em cubos","beterraba")]),
 ("JU4",8,"JANTAR · Tilápia grelhada com legumes",[(100,"Tilápia grelhada","tilápia grelhada"),(70,"Moranga cabotiá em cubos","moranga cabotiá em cubos"),(70,"Milho (congelado)","milho")]),
 ("JU5",6,"JANTAR · Bife de frango ao molho vermelho com legumes",[(80,"Bife de frango grelhado","bife de frango grelhado"),(20,"Molho de tomate (sugo)","molho vermelho (sobre o frango)"),(70,"Cenoura em cubos (cozida)","cenoura"),(70,"Beterraba cozida em cubos","beterraba")])]},
}
CRU={"Batata-doce assada":"batata-doce com casca","Aipim cozido em pedaços":"mandioca limpa congelada","Milho (congelado)":"milho congelado","Ervilha (congelada)":"ervilha congelada","Frango desfiado ao molho":"peito de frango","Frango grelhado (torradinho)":"filé de peito de frango","Bife de frango grelhado":"filé de peito de frango"}
SUBN={"Frango desfiado ao molho":"frango desfiado","Carne moída ao molho de tomate":"carne moída"}
def main(BASE,OUT,keys=None):
    global F
    os.makedirs(OUT,exist_ok=True); F=fichas.load(BASE)
    for key in (keys or CLI): gera(key,CLI[key],OUT)
def br(x): return f'{x:.2f}'.replace('.',',')
def fk(x,u="g"):
    if u=="un": return f"{math.ceil(x)} un"
    return (f"{x/1000:.3f}".replace(".",",")+(" kg" if u=="g" else " L")) if x>=1000 else f"{round(x)} {u}"
def curto(n): return re.sub(r'\b(cru|crua|seco|limpa?|com casca|descascada|já descascada|em cubos|em rodelas|em floretes.*|cortada.*|fatiado fino|e congelada|maduro|ou milho in natura congelados|in natura congelados)\b','',n.split('(')[0].lower()).replace(' ,','').strip(' ,')
CSS=open(os.path.join(os.path.dirname(__file__),"semana_extra_0710.py")).read().split('CSS="""')[1].split('"""')[0]+"td{padding:3px 8px;font-size:16px}.sb td{font-size:14px}.hd{font-size:26px;padding:6px 14px}"
def gera(key,c,OUT):
    tot=sum(q for _,q,_,_ in c["itens"])
    prod={}
    for cod,q,_,its in c["itens"]:
        for g,p,_ in its: prod[p]=prod.get(p,0)+g*q/1000
    emb={}
    for p,kg in prod.items():
        fi=P[p][0]
        if fi and fi!=SUGO:
            sg=sum(v for n,v,u in F[fi] if "Molho de tomate natural" in n)*kg/1000
            if sg: emb[p]=sg
    if emb: prod["Molho de tomate (sugo)"]=prod.get("Molho de tomate (sugo)",0)+sum(emb.values())
    rows=""
    for cat in ["CARBOIDRATOS","PROTEÍNAS","LEGUMES","LEGUMINOSAS E MOLHOS"]:
        sub=""
        for p,(fi,ct) in P.items():
            if ct!=cat or p not in prod: continue
            kg=prod[p]
            if fi is None:
                sub+=f'<tr><td>{p}</td><td class=k>{round(kg*1000)} g</td><td class=c>—</td><td class=ok>☐</td></tr>'; continue
            n,v,u=F[fi][0]; nm=CRU.get(p,curto(n)); cru=f"{fk(v*kg,u)} {nm}"
            if fi=="Tomate e cebola em rodelas": cru=f"{fk(F[fi][0][1]*kg)} tomate + {fk(F[fi][1][1]*kg)} cebola"
            if p in emb:
                sub+=f'<tr><td>{p}</td><td class=k>{br(kg)} kg</td><td class=c>↓ separado</td><td class=ok></td></tr>'
                sub+=f'<tr class=sb><td>↳ {SUBN.get(p,curto(n))} pronta</td><td class=k>{br(kg-emb[p])} kg</td><td class=c>{cru}</td><td class=ok>☐</td></tr>'
                sub+=f'<tr class=sb><td>↳ molho de tomate ⚠ pesar: só este vai na panela</td><td class=k>{br(emb[p])} kg</td><td class=c>vem do molho abaixo</td><td class=ok></td></tr>'
            else:
                extra=f'<div class=obs>inclui {br(sum(emb.values()))} kg que vão na panela da carne/frango</div>' if p=="Molho de tomate (sugo)" and emb else ""
                sub+=f'<tr><td>{p}{extra}</td><td class=k>{br(kg)} kg</td><td class=c>{cru}</td><td class=ok>☐</td></tr>'
        if sub: rows+=f'<tr class=cat><td colspan=4>{cat}</td></tr>'+sub
    faixa=" · ".join(f"{q} {cod}" for cod,q,_,_ in c["itens"])
    pg1=f'<section><div class=hd><span>{c["nome"]} · PRODUÇÃO</span><span>{tot} marmitas</span></div><div class=fx>{faixa} · {c["ref"]}</div><table><colgroup><col class=a><col class=b><col class=c><col class=d></colgroup><tr class=th><td>Preparação</td><td>Produzir (pronto)</td><td>Insumo cru</td><td>OK</td></tr>{rows}</table><div class=rod>{c["obs"]}</div></section>'
    cards="".join(f'<div class=mt><div class=mh><span>{cod} · {c["nome"].split()[0].title()}</span><span>{q} un · {sum(g for g,_,_ in its)} g · G302</span></div><div class=md>{html.escape(t)}</div><table>'+"".join(f'<tr><td class=g>{g} g</td><td>{html.escape(l)}</td><td class=ok>☐</td></tr>' for g,_,l in its)+'</table></div>' for cod,q,t,its in c["itens"])
    pg2=f'<section><h1>{c["nome"]} · MONTAGEM</h1><div class=sub>{tot} marmitas · {faixa} · adesivo genérico · embalagem G302 · montar tudo frio</div>{cards}</section>'
    open(f"{OUT}/{key}.html","w").write(f'<!DOCTYPE html><html><head><meta charset=utf-8><style>{CSS}</style></head><body>{pg1}{pg2}</body></html>')

if __name__=="__main__": main(sys.argv[1],sys.argv[2])
