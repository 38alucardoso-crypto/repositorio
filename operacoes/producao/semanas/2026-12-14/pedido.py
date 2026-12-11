A="Arroz branco soltinho (método massa)"
DIAS=[
 {"dia":"SEGUNDA","data":"14/12","lote":1,"menu":[(40,"H2"),(40,"P4"),(40,"P3")],"pers":["laura"],
  "almoco":[(600,"Frango teriyaki"),(600,A),(500,"Feijão carioca caseiro")],
  "almoco_txt":[(600,"frango teriyaki"),(600,"arroz branco"),(500,"feijão carioca")]},
 {"dia":"TERÇA","data":"15/12","lote":1,"menu":[(50,"L4"),(40,"P11"),(40,"P12")],"pers":["juliana"],
  "almoco":[(600,"Carne moída ao molho de tomate"),(600,"Fusilli cozido"),(300,"Molho de tomate natural (sugo)")],
  "almoco_txt":[(600,"carne moída"),(600,"fusilli"),(300,"molho de tomate (sobre o fusilli)")]},
 {"dia":"QUARTA","data":"16/12","lote":1,"menu":[(50,"L5"),(40,"P1")],"pers":["rosa"],
  "almoco":[(600,A),(500,"Iscas de paleta grelhadas"),(500,"Lentilha cozida")],
  "almoco_txt":[(600,"arroz branco"),(500,"iscas de carne"),(500,"lentilha")]},
 {"dia":"QUINTA","data":"17/12","lote":2,"menu":[(40,"H5"),(40,"H3"),(40,"L3")],"pers":[],
  "almoco":[(600,"Frango crocante em cubos (empanado)"),(600,A),(600,"Feijão preto caseiro")],
  "almoco_txt":[(600,"frango crocante"),(600,"arroz branco"),(600,"feijão preto")]},
 {"dia":"SEXTA","data":"18/12","lote":2,"menu":[(40,"L2"),(40,"P15")],"pers":["duda"],
  "almoco":[(600,A),(600,"Frango grelhado em cubos (com salmoura)"),(500,"Feijão preto caseiro")],
  "almoco_txt":[(600,"arroz branco"),(600,"frango grelhado"),(500,"feijão preto")],
  "obs":["L2: manjericão já vai misturado no penne e no molho branco"]},
]

# pedido do João em 11/12: +500 g na paleta da carne desfiada
AJUSTE_COMPRAS={("CARNES","Paleta para carne desfiada (peça, cortar em cubos grandes)","g",1):500}
# estoque informado em 11/12 (abatido das compras)
ESTOQUE={"Mussarela":500,"Manteiga / margarina":1000,"Vinagre":5000,"Feijão carioca":400,"Açúcar mascavo":1000,"Arroz integral":1000,"Pappardelle":600,"Fusilli":1500,"Leite integral":4000,"Farinha panko":1000,"Lentilha":800,"Feijão preto":2500}
