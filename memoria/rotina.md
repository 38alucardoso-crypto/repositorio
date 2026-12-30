# Rotina da FitLab (o que já aprendi)

## Tarefas recorrentes
- Diário: responder clientes no WhatsApp; prospecção com poucas mensagens por dia; 3 a 4 stories entre 9h e 10h (cronograma já pronto); feed às 10h e às 17h.
- Semanal: lista de produção na quarta, valendo a partir da segunda seguinte; pagamento de boletos.
- O que mais toma tempo hoje: criar stories, posts e conteúdo de feed, e mandar mensagens diárias para clientes.

## Produção
- Capacidade: cerca de 150 marmitas por dia, 3 opções de 50 cada.
- Regra de estoque: nunca abaixo de 15 por marmita, com meta de cerca de 50. Se tiver 15 na quarta, provavelmente zera até a segunda, então produz 50.
- Itens menos prioritários com mais de 15 em estoque: produzir 40 a 45. A prioridade vem do relatório de vendas.
- Entrega esperada: lista por dia, cru e cozido, OK da cozinheira, lista de compras e montagem só das personalizadas.
- Lista de compras: carnes em 2 lotes (segunda, para a produção de segunda a quarta; quinta, para a de quinta e sexta); hortifrúti com a perda de limpeza já incluída.

## Preferências
- Listas de compras vão para o Trello, separadas em Carnes / Hortifrúti / Temperos / Restante.

## Base da produção (recebida em 05/12/2026)
- FitLab fica em Santa Maria/RS, com cozinha própria e equipe. As folhas são impressas em A4.
- O João trabalhava no Claude convencional com: planilha *Lista de Estoque e Calculadora* (fatores), *Cardápio Oficial*, *Ficha Técnica rev. 29*, *Fichas Personalizadas* e sistema web de adesivos. Tudo foi consolidado em `operacoes/producao/base/fitlab-base-completa.md`.
- A cada produção ele manda o pedido (dia × código × quantidade, personalizadas, almoço) e quer de volta as folhas prontas.
- Rotina fixa: contagem de adesivos toda sexta; pedido de frango toda quinta; pedido de frango e embalagens também na sexta.

## Ajustes de fator vindos da produção real
- O João informa depois de produzir o que faltou ou sobrou, e cada informação vira ajuste de fator, registrado no §5 da base.
- 07/12/2026 (60 P14 · 50 L2): penne da L2 360 g/kg (36 g por marmita); feijão carioca 233 g/kg; molho branco 1.000 ml/kg.
- Quando a conta der um fator fisicamente impossível (o pronto pesando mais do que os ingredientes que entram), não aplicar direto: apontar que o problema provável é a porção e propor um valor seguro.

### 08/12/2026 · produção de terça (40 L8 · 40 L9 · 40 L7)
Saíram 36 L8, 38 L9 e 40 L7. Sobraram 1,4 kg de purê de moranga, 300 g de teriyaki, 450 g de arroz branco, 1,17 kg de lentilha e 1,5 kg de feijão preto. Faltou o arroz integral à primavera (L8) e o frango ao molho de laranja (L9).
Fatores novos (g cru por kg pronto), valendo para TODAS as marmitas que usam cada preparação:
- Purê de moranga cabotiá (inclusive SG/SL): 1350 → 1133 (L1, L4, L8, P4, M02 e personalizadas)
- Frango teriyaki: 1350 → 1403 (H2, L8, P4, M05)
- Arroz integral à primavera: 337 → 374 (L5, L8)
- Arroz branco soltinho: 390 → 374 (todas com arroz branco)
- Frango ao molho de laranja: 1275 → 1342 (L9)
- Lentilha: 268 → 224 (L5, L9) · rendimento alto, conferir porção de 120 g
- Feijão preto: 412,5 → 314 (todas com feijão preto) · substitui a estimativa de 30/11

### 09/12/2026 · produção de quarta (40 H1 · 40 P10 · 40 P13)
Saíram 40 H1, 46 P10 e 45 P13. Sobraram 500 g de molho branco, 1,5 kg de frango desfiado ao molho, 920 g de fusilli com brócolis e molho, 510 g de iscas aceboladas e 3,37 kg de carne moída ao molho.
Fatores novos, valendo para TODAS as marmitas:
- Fusilli: 391 → 310 g seco/kg (P10 e outras com fusilli) · conferir porção de 160 g
- Brócolis branqueado: 1150 → 1040 g/kg
- Purê de batata inglesa: 1080 → 960 g/kg (P13, M01 etc.)
- Molho bechamel: 1000 → 944 ml de leite/kg
- Iscas de paleta: 1430 → 1138 g/kg (cru usado foi o da folha)
- Carne moída ao molho e frango desfiado ao molho: fatores mantidos. O João confirmou que o cru foi o da folha; a sobra veio de molho a mais. Regra nova: pesar o molho e pôr na panela só o da linha ↳; o molho de montagem (ex.: 40 g da H1) é separado.

### 10/12/2026 · molho da própria carne
L2, L4, L5, H6, P1 e P14 (iscas de carne ou carne desfiada sem outro molho) levam ~40 g do molho da própria carne por cima. Sem cálculo: só lembrete no rodapé da folha de produção do dia e linha na montagem de parede.

### 10/12/2026 · massa de panqueca
80 massas = 2 kg de farinha + 8 ovos + 3 L de água (por massa: 25 g farinha, 37,5 ml água, 0,1 ovo). Fator 300 → 625 g de farinha por kg pronto.

### 10/12/2026 · estoque mínimo por marmita
Calculado com as vendas de 01/10 a 10/12 (~312 marmitas/semana): mínimo = venda semanal × 1,56 (9 dias + 20%). Tabela em operacoes/producao/estoque-minimo.md. Vai de 32 (P14) a 4-6 (Mounjaro e itens novos). Substitui o "mínimo 15 para todas" só depois do OK do João.

### 10/12/2026 · semana de 14/12 e cliente nova
Pedido da semana de 14/12 gerado com scripts/semana.py (pedido em semanas/2026-12-14/pedido.py): produção por dia com almoço da equipe no rodapé, montagem das personalizadas e compras no Trello (lista '🛒 Compras · semana 14/12'). Laura Aguilar é cliente nova (D1–D4, D2 2x/semana).

### 11/12/2026 · produção de sexta (40 P6 · 30 C2 · 50 P7)
Saíram 40 P6, 25 C2 e 36 P7. Faltou batata sauté para 14 P7; a moranga do caldo precisou de +2 kg (9,78 kg) e mesmo assim saíram 25 C2.
- Batata sauté (e SG/SL): 1200 → 1667 g de batata baby por kg (P7, P11)
- Caldo de moranga: 810 → 1303 g de moranga por kg (C2)
A folha e as compras da semana de 14/12 foram refeitas (P11 de terça usa batata sauté).

### 16/12/2026 · carne de panela desfiada
Terça 15/12: 9 kg de paleta deram 55 L4 + 5 kg de sobra (11,6 kg pronto). Segunda (Laura D2, 1,56 kg pronto) também sobrou, estimado ~1,5 kg. Fator 1500 → 776 g de paleta por kg pronto (valor medido, confirmado pelo João). A desfiada perde pouco porque o molho fica na carne.

### 16/12/2026 · pedido da semana de 21/12 (seg a qua)
Seg 40 H1 · 40 H6 · 40 P7 · 30 P8 · Ter 30 H4 · 30 L1 · 30 M01 · 30 M03 · 50 P9 · Qua 30 M02 · 30 M04 · 30 M06 · 20 P2 · 40 P5. Sem personalizadas.
Almoço da equipe: quando o João escreve "feijão, mas não precisa somar", o feijão fica fora da produção e das compras.
Compras saíram sem desconto de estoque. Lista "🛒 Compras · semana 21/12" no Trello, num lote só (segunda).
Decisão: comprar a paleta toda para as H6 (4,66 kg); a sobra de desfiada não foi descontada.

### 16/12/2026 · produção de quarta (50 L5 · 40 P1 · 15 Rosa)
- Iscas de paleta grelhadas 1138 → 1373 g/kg: faltou isca para 18 P1. Provável causa: desde 10/12 o caldo vira o molho da carne, então a isca escorrida pesa menos. (O fator de 09/12 foi medido antes dessa regra.)
- Lentilha 224 → 201 g/kg (sobraram 760 g). Arroz integral à primavera 374 → 281 g/kg (sobrou 1,636 kg).
- Frango ao molho de laranja (Rosa): sobraram 300 g, mas a folha pedia só 160 g (215 g crus). Fator não mexido; perguntar quanto frango cru foi usado.

### 18/12/2026 · produção de sexta (40 L2 · 40 P15 · 30 Duda)
- Sobras: arroz ~800 g, purê de batata ~800 g, carne moída ~700 g. Ajustado para todas as produções: arroz branco 374 → 276 g/kg; purê de batata 960 → 659 g/kg; carne moída ao molho 1170 → 1045 g de carne/kg (o molho segue 400 g/kg).
- Feijão preto também sobrou ~800 g (confirmado): 314 → 281 g/kg.
- Frango grelhado de 600 g na folha de sexta era o almoço da equipe.
- Semana 21/12 refeita. No Trello, arroz, creme de leite, manteiga, óleo, cebola, páprica e sal grosso já estavam marcados como comprados.

### 18/12/2026 · iscas grelhadas em duas fichas
- "Iscas de paleta grelhadas" (escorrida, o caldo vira molho da carne): L5, P1 → 1373 g/kg.
- "Iscas de paleta grelhadas com caldo (P10)": P10 → 1138 g/kg (o caldo fica na carne).
- Regra do João: isca sozinha rende menos que strogonoff/acebolada/ao molho; cada uma tem fator próprio.
- DU3 da Duda também passou para a ficha com caldo (1138), por decisão do João.

### 21/12/2026 · produção de segunda (40 H1 · 40 H6 · 40 P7 · 30 P8 · 20 M06)
- Nhoque de batata-doce 700 → 628 g/kg: batata-doce exata, 500 g a menos de farinha, rendeu 550 g a mais. Farinha agora 430 g por kg pronto (antes 583).
- Folha nova: o molho de strogonoff (P7, M06) e o molho cremoso da P8 saem logo abaixo da proteína, "fazer à parte"; as fichas combinadas (strogonoff de carne/frango) aparecem separadas em carne + molho (120:100). O molho branco não aparece mais solto para a P8.
- Faltou strogonoff para 9 M06 + 1 P7 (perguntar se foi a carne, o molho ou os dois). Batata sauté: fizeram 3,3 kg (folha pedia 3,2 kg pronto) e faltou para 1 P7 (perguntar a batata crua usada).
- Strogonoff (resposta do João): carne e molho acabaram juntos, e ele prefere mais molho. Iscas para strogonoff 1235 → 1482 g/kg (+20%); molho de strogonoff 502 → 628 ml de leite/kg (+25%). Vale para P7 e M06.
- Batata sauté (e SG/SL) 1667 → 1350 g/kg: 3,3 kg crus renderam ~3,1 kg (39 P7); meio-termo com 11/12, escolhido pelo João. Conferir na próxima P7/P11.

### 29/12/2026 · produção de quarta 30/12
- 50 P13 · 40 L6 · 20 M06 · 20 M07, sem almoço da equipe.
- Pedido à parte da **Cafeteria Moca**: 5 kg de frango teriyaki e 5 kg de frango grelhado, prontos. Fica numa lista própria embaixo da folha do dia (`"extra"` no pedido.py), somada nas compras e sem adesivo.
- Estoque informado pelo João descontado das compras ("feijão 3 kg" somado ao feijão preto). Ketchup, pappardelle, penne, espaguete, arbóreo e feijão carioca não entram nessa produção.
- Adesivos: nova folha `adesivos.pdf` gerada pelo semana.py (estoque de adesivos não informado → imprimir tudo).

### 30/12/2026 · produção de quarta (50 P13 · 40 L6 · 20 M06 · 20 M07 + Moca)
- P13: saíram 45 (faltou purê para 5). Purê de batata inglesa 659 → **732** g/kg.
- Moca: sobrou 1 kg de cada. Frango teriyaki 1403 → **1169** g/kg; frango grelhado 1875 → **1563** g/kg (vale para todas as marmitas que usam essas fichas).
- Frango desfiado ao molho: sobraram ~3,4 kg de mistura. João escolheu reduzir frango e molho juntos: 1078 → **735** g de peito/kg e molho 231 → **158** g/kg (50 P13 = 4,41 kg de peito + 0,95 kg de molho).
