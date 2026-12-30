# FitLab · Base completa para o Claude Code

**Gerado em 05/12/2026.** Contém, em um só arquivo: regras da casa, cardápio atual com quantidades e fatores de cocção, ficha técnica completa (rev. 29, 87 preparações), histórico de fatores, modelo das folhas de produção, compras, montagem e adesivos (com exemplos reais da semana de 07/12) e o histórico das marmitas personalizadas.

> Dono: João, FitLab (marmitas fit congeladas, Santa Maria/RS). Idioma: português. Estilo direto e técnico. Prioridade do produto: praticidade, comida saudável, economia, nessa ordem. Sempre anexar os arquivos gerados. Questionar e trazer soluções profissionais.

## Índice
1. Contexto e como trabalhar
2. Regras da casa e regras de ouro
3. Cardápio atual: marmitas, quantidades e fatores
4. Fatores de cocção (tabela das 87 preparações)
5. Histórico de ajustes de fator
6. Ficha técnica completa (rev. 29)
7. Modelo das folhas: produção, compras, montagem, adesivos
8. Como os documentos são gerados (lógica de cálculo)
9. Marmitas personalizadas: catálogo e histórico
10. Estoque, embalagens e pendências

---
## 1. Contexto e como trabalhar (resumo operacional)

Texto abaixo é o resumo de continuidade mantido até 30/11/2026, com os ajustes posteriores (penne P2, semana 07/12) logo depois.


**Atualizado em 30/11/2026.** Cole este texto no início da conversa nova e anexe os arquivos da seção 2.

### 1. Contexto
- **João**, dono da **FitLab** (marmitas fit congeladas, Santa Maria/RS), cozinha própria com equipe.
- Meu papel: montar a **lista de produção**, a **lista de compras**, a **montagem das personalizadas** e a **lista de adesivos** de cada semana, usando o cardápio oficial e as **fichas técnicas com os fatores de cocção**. A equipe imprime em A4.
- Idioma: português. Estilo direto e técnico. Sempre **anexar os arquivos gerados** na mesma mensagem.

### 2. Arquivos que a conversa nova precisa ter
| Arquivo | Para quê |
|---|---|
| **FitLab - Lista de Estoque e Calculadora.xlsx** | Fonte dos fatores: abas *Fatores de cocção*, *Insumo por preparação* (ingredientes por kg pronto) e *Histórico de fatores* |
| **FitLab - Cardapio Oficial.xlsx / .pdf** | As 37 marmitas fixas e suas composições (atualizado em 19/11) |
| **FitLab - Montagem de Marmitas (parede).pdf** | Lista de montagem de parede, 2 páginas, letra 12 |
| **FitLab - Ficha Tecnica de Producao.pdf** (rev. 29, 38 pág.) | Ficha de todas as preparações, regras da casa e regras de ouro. Rev. 29 inclui as mudanças de 17/11, 19/11 e 30/11 |
| **FitLab - Historico de fatores de coccao.pdf** | Ajustes de fator, com data, antes, depois e motivo (a aba da planilha está mais atual) |
| **FitLab - Fatores de coccao COMPLETO (...).pdf** | Fatores de todas as preparações e por marmita |
| **FitLab - Fichas Personalizadas.xlsx** | Pedidos de clientes (separado da ficha oficial) |
| **Sistema web** (artefato "FitLab · Sistema de produção") | Estoque de adesivos, embalagens e sacolas. **A versão publicada ainda tem as composições antigas de L2 e L9 e o teriyaki antigo**; o arquivo atualizado está em fitlab-sistema.html |
Os scripts de cálculo se perdem quando o ambiente reinicia: reconstruir a partir da planilha e do cardápio.

### 3. Cardápio oficial (alterações recentes)
**Mudanças de 17/11/2026**
- **L2** (sem queijo): 100 g penne · 70 g molho branco · 120 g iscas aceboladas · 40 g ervilha · 60 g cenoura.
- **H1:** 120 g nhoque · 120 g carne moída ao sugo · 40 g molho de tomate · 40 g cenoura · 40 g brócolis.
- **H4:** 120 g batata rústica · 120 g tilápia grelhada · 40 g brócolis · 40 g cenoura.
- **P5:** 120 g arroz · 80 g panqueca (2 massas) · 40 g carne moída · 20 g mussarela (queijo assumido como mussarela).
- **P7:** 80 g de molho de strogonoff. **P10:** 100 g molho branco. **P11:** 160 g fusilli · 80 g molho de tomate · 120 g carne moída · 80 g batata sauté.
- **P12:** 300 g purê de batata · 120 g carne moída · 20 g mussarela · 5 g mix de grãos. **M06:** 80 g arroz · 120 g iscas · 80 g molho de strogonoff (280 g).
- **H2** (120 arroz · 120 frango teriyaki · 120 feijão carioca), **L8** (120 arroz integral à primavera · 120 frango teriyaki · 120 purê de moranga) e **L9** (120 arroz · 120 frango ao molho de laranja · 120 lentilha) são receitas fixas.

**Mudanças de 19/11/2026**
- **L2:** o penne e o molho branco levam **manjericão fresco** (provisório: 2 g por marmita; 20 g/kg de penne).
- **L9:** o frango leva **linhaça dourada** misturada (provisório: 2 g por marmita; 16,7 g/kg de frango). O código do frango ao molho de laranja é **L9**, não L8.
- **Na folha de produção, sempre escrever junto da preparação:** "↳ manjericão fresco" sob o penne da L2 e "↳ linhaça dourada" sob o frango ao molho de laranja, com a quantidade do dia. Os dois entram na lista de compras.
- **Frango teriyaki (H2, L8, P4, M05, Edson):** molho novo, **sem shoyu e sem mel**: 100 g açúcar mascavo + 100 ml vinagre + 200 ml água por kg de frango pronto (mantidos alho, azeite, gengibre, amido e gergelim). Rendimento a aferir. O rótulo deixa de ter soja e glúten pelo shoyu.

**Anteriores:** L6 (100 g arroz · 120 g strogonoff de frango · 40 g cenoura · 40 g brócolis) · P2 (160 g penne · 80 g molho de tomate · 120 g frango desfiado) · P6 (160 g espaguete · 80 g molho · 120 g almôndegas) · P8 frango **cremoso** (120 g iscas + 40 g molho branco) · P15 (120 g batata-doce · 120 g carne moída · 120 g feijão preto; 40 g molho só no custo).
- **Mounjaro (G306):** M01 carne moída + purê de batata + 10 g queijo · M02 frango desfiado + purê de moranga · M03 iscas ao molho + purê de batata-doce · M04 carne moída + purê de aipim · M05 frango teriyaki + arroz · M06 strogonoff + arroz · M07 frango grelhado + batata-doce assada.
- Feijão **preto** em tudo, exceto P3 e P14 (**carioca**). Iscas de **paleta**, não alcatra.

### 4. Regras de cálculo e entrega
1. **Fator de cocção rege tudo.** Ajustar sempre a partir de produção real e registrar no *Histórico de fatores* (data, antes, depois, motivo).
2. **Paleta em dois pedidos:** *inteira* e *em iscas*. Compras de carne em **dois lotes**: segunda (seg a qua) e quinta (qui e sex).
3. **Strogonoff (carne e frango): 120 g de carne : 100 g de molho** (54,5% / 45,5%), molho único da casa.
4. Na folha de produção, toda preparação com molho, cebola ou farofa aparece **separada**: total em cima, principal e complemento embaixo (↳).
5. **Panqueca:** contar em unidades (2 massas por marmita). **Couve:** sempre **+10%**.
6. **Penne da L2:** regra própria de **36 g seco por marmita** (1,8 kg para 50 L2), proporcional. Aferido em 07/12/2026.
7. Batata sauté sempre com **batata baby com casca**. Batata farinhenta no purê e no caldo, firme na rústica.
8. **Folha de produção:** uma página por dia, letra grande, 85% a 95% da folha, agrupada em CARBOIDRATOS / PROTEÍNAS / LEGUMES / LEGUMINOSAS E MOLHOS.
9. **Almoço da equipe:** o João passa o menu; usar 600 g pronto de cada item (molho de tomate 300 g quando acompanha massa); somo à produção e escrevo o menu em **caixa grande no rodapé**.
10. Marmita com parte **já pronta no freezer**: abater da produção e escrever no rodapé.
11. Personalizadas **nunca** entram na ficha oficial. Adesivo **genérico** único, sem contagem (sempre "usar N"). Pelo menos 2 legumes por marmita; +10% de carne quando pedido.
12. Quando o pedido não tiver dia, perguntar ou assumir e avisar.

#### 4.1 Fatores ajustados (g de cru por kg pronto)
Frango desfiado 1.078 (+231 g molho) · nhoque **700** · batata-doce assada **1.470** (perde 32%, ajustado em 30/11) · penne **347** (ajustado em 30/11; L2: **360** + 20 g manjericão, aferido em 07/12) · pappardelle 900* · fusilli 391 · lentilha 268 · arroz à primavera 337 · risoto de alho-poró 240 · risoto de moranga 255 · molho branco 1.000 ml de leite (07/12) · galeto 2.000* · frango grelhado **1.875** · feijão preto **412,5** · iscas de strogonoff **1.235** · molho de strogonoff **502 ml** · strogonoff combinado **674** · frango crocante 1.733 · parmegiana 1.677 · strogonoff de frango 764 · strogonoff de carne 780 · couve 1.023 / 1.430 · frango teriyaki 1.350 (molho novo) · frango ao molho de laranja 1.275 (+16,7 g linhaça).
*suspeitos.

### 5. Estoque
- **Adesivos:** zerados no sistema (exceto H2 54 antigos e C3 4). **Embalagens G302 e G306: 0.** Pedir contagem real.
- A cada produção: **dar baixa**; se faltar, informar quanto falta. Sacolas: sem contagem nem regra.

### 6. Clientes personalizados
Gabi · Edson (ED1, ED2, ED2B, ED3B) · **Duda Aguirre** (8/8/7/7) · Maicon Mendes · **Rosa** · Juliana Pivetta · **Clarissa, Angelina e Itaúna** · **Silvia Wolff** · **Raquel Abelin** · Cristina Hollas · Filipe · Marlei · Michel Kovalski · Homero · Vivian e Marcio · lote sem glúten e sem lactose (60).

### 7. Semana de 23/11 (entregue: produção, compras e adesivos)
710 marmitas. Seg: 50 P12, 50 P13, 50 P15. Ter: 50 H6, 50 L4, 50 L5. Qua: 50 L3, 50 H3, 50 H5. Qui: 40 M05, 40 P11, 50 P5. Sex: 30 P6, 50 P7, 50 P14. Almoço: seg escondidinho de frango e queijo; ter iscas de carne com risoto de moranga; qua frango empanado, arroz e feijão preto; qui arroz, frango teriyaki e massa ao molho de tomate; sex strogonoff de carne, arroz e feijão carioca. **Foi calculada com o teriyaki antigo (shoyu/mel) e antes do manjericão/linhaça: refazer se a produção ainda não foi feita.**

#### 7.1 Ajustes de 30/11/2026 (produção real)
- **L7 (50 pedidas, 40 montadas):** faltaram frango grelhado, feijão preto e batata-doce assada. Fatores +25% (assumido faltante de 20%): confirmar pesando o lote.
- **P7 de 23/11:** sobraram 2,4 kg de strogonoff (1 kg de carne + 1,4 kg de molho). Carne 1.430 → 1.235 g/kg e molho 667 → 502 ml de leite/kg. Confirmar quantos g de molho vão de fato na marmita (hoje 80 g).
- **P2 (50 pedidas, rendeu para 65):** penne 451 → 347 g seco/kg. O strogonoff da M06 usa as mesmas fichas da P7 (carne 1.235 / molho 502), então já está corrigido.
- Estoque informado em 28/11 lançado na aba *Estoque atual* (itens não informados = 0). Compras agora descontam o estoque (precisa / tenho / comprar).

### 8. Pendências e perguntas em aberto
1. Confirmar quantidades de manjericão (L2) e linhaça (L9).
2. Aferir rendimento do teriyaki novo; confirmar se amido, gengibre e gergelim continuam.
3. Atualizar o manual para a rev. 29 e publicar o sistema web atualizado.
4. L2: a porção real de penne é ~55 g? M08 e H7: virar códigos fixos? Strogonoff da Silvia, tempero da Rosa, C3 sem ficha, sacolas.
5. Pesar primeiro lote de nhoque, batata-doce assada, pappardelle, galeto, penne e das fichas estimadas.
6. Contagem real de adesivos e embalagens G302/G306.


### Atualizações de 30/11 a 05/12/2026
- **Penne cozido (P2):** 451 → 347 g de penne seco por kg cozido (planejado 50, rendeu 65). A L2 mantém a regra própria de 25 g/marmita (pendente confirmar, pode estar em ~35 g).
- **M06:** usa as mesmas fichas de strogonoff da P7; já herdou carne 1.235 g/kg e molho 502 ml/kg. Pendente: confirmar quantos g de molho vão de fato na P7 e na M06.
- **Semana de 07/12 (500 marmitas):** SEG 60 P14, 50 L2 · TER 40 L8, 40 L9, 40 L7 · QUA 40 H1, 40 P10, 40 P13 (**P13 vai na embalagem nova**, destacada com etiqueta e faixa grande na folha) · QUI 40 P5, 40 L1 · SEX 40 P6, 30 C2. Sem almoço da equipe e sem desconto de estoque nessa semana (contagem não informada). Adesivos com coluna Estoque em branco.
- **Embalagem nova:** ainda não definido qual modelo/código (praticook 500 ml de arte creme ou outro). Perguntar ao João.

### Mudanças de 05/12/2026 (correção da montagem pelo João)
- **H3:** 120 g pappardelle · 60 g molho branco · 120 g frango crocante · 40 g moranga em cubos · 40 g ervilha (380 g). Antes: 110 / 40 / 120 / 50 / 50.
- **P1:** 100 g arroz branco · 120 g feijão preto · 100 g iscas de carne · 30 g couve com farofa (350 g). Antes: feijão 100 g e couve 50 g.
- **P5:** 120 g arroz branco · 2 massas de panqueca (80 g) · **120 g carne moída ao molho** · 20 g mussarela. Antes: 40 g de carne. Arroz e mussarela mantidos (a confirmar).
- **P8:** conferida, sem mudança: 100 g arroz · 120 g iscas de frango · 40 g molho branco por cima do frango · 120 g feijão preto · 30 g couve com farofa.
- L1 a L9, H1 e H2 conferidas pelo João: corretas.
- **Mounjaro (G306), conferidas pelo João:** M01 80 g purê de batata · 120 g carne moída ao molho · **15 g mussarela por cima do purê** (antes 10 g queijo) · M02 80 g purê de moranga cabotiá · 120 g frango desfiado · M03 80 g purê de batata-doce · **120 g iscas de carne + 40 g do molho da própria carne** (160 g da preparação; antes 120 g no total) · M04 80 g purê de aipim · 120 g carne moída · M05 80 g arroz branco · 120 g frango teriyaki · M06 80 g arroz branco · 120 g strogonoff de carne · **60 g molho** (antes 80 g; total 260 g) · M07 80 g batata-doce assada · 120 g frango grelhado.
- **C1:** 300 g caldo (creme) de batata · 80 g carne de panela desfiada (380 g; antes 320 g de caldo). **C2:** 300 g caldo (creme) de moranga · 80 g frango desfiado (380 g; antes 320 g). O caldo leva mais água que o purê. Fator mantido (batata 513, moranga 810) até o João decidir se aplica a regra de "cerca de 20% menos que o purê" (batata 864, moranga 1.080).
- **Ajustes da produção real de 07/12/2026 (60 P14 · 50 L2):** penne da L2 250 → **360 g/kg** (36 g seco por marmita) · feijão carioca 330 → **233 g/kg** · molho branco 1.227 → **1.000 ml/kg**. Ver §5.
- **Ajustes da produção real de 08/12/2026 (40 L8 · 40 L9 · 40 L7 → saíram 36 L8, 38 L9, 40 L7):** purê de moranga (e SG/SL) 1.350 → **1.133** · frango teriyaki 1.350 → **1.403** · arroz integral à primavera 337 → **374** · arroz branco 390 → **374** · frango ao molho de laranja 1.275 → **1.342** · lentilha 268 → **224** · feijão preto 412,5 → **314** (g de cru por kg pronto). Batata-doce assada e frango grelhado da L7 confirmados. Ver §5.
- **Ajustes da produção real de 09/12/2026 (40 H1 · 40 P10 · 40 P13 → saíram 40 H1, 46 P10, 45 P13):** fusilli 391 → **310** · brócolis 1.150 → **1.040** · purê de batata 1.080 → **960** · bechamel 1.000 → **944** (g ou ml de cru por kg pronto). Iscas de paleta 1.430 → **1.138**. Carne moída ao molho e frango desfiado ao molho: fatores mantidos (cru usado foi o da folha; a sobra veio de molho a mais) e nova regra 6b de pesar o molho. Ver §5.
- **10/12/2026:** L2, L4, L5, H6, P1 e P14 passam a levar ~40 g do molho da própria carne por cima (regra 6c). Só lembrete na produção e linha na montagem, sem cálculo.
- **10/12/2026 · massa de panqueca (P5):** receita real 80 massas = 2 kg de farinha + 8 ovos + 3 L de água. Fator 300 → **625 g de farinha por kg** (25 g por massa). Amido e óleo na massa saíram da ficha; sal a confirmar.
- **Ajustes da produção real de 11/12/2026 (40 P6 · 30 C2 · 50 P7 → saíram 40 P6, 25 C2, 36 P7):** batata sauté (e SG/SL) 1.200 → **1.667** g de batata baby por kg · caldo de moranga 810 → **1.303** g de moranga por kg. Ver §5.
- **Ajuste da produção real de 15/12/2026:** carne de panela desfiada 1.500 → **776 g de paleta por kg pronto** (valor medido) (L4, H6, C1, Laura D2). Ver §5.
- Estas mudanças valem sobre o apêndice "cardápio oficial" do fim do §6, que é anterior.

---
## 2. Regras da casa e regras de ouro (da ficha rev. 29)

```
Regras da casa

 1. O fator de cocção rege toda a produção e a compra. Todo ajuste feito a partir de produção real é registrado no Histórico de fatores (data, antes, depois, motivo).
 2. Paleta bovina em dois pedidos ao fornecedor: INTEIRA (carne de panela, picadinho) e EM ISCAS (iscas, aceboladas, ao molho, strogonoff). Alcatra e filé mignon só em
 personalizadas.
 3. Strogonoff de carne e de frango: carne e molho produzidos separados. P7 e M06 levam 80 g de molho para 120 g de carne; na ficha combinada (almoço) a
 proporção é 120 g de carne para 100 g de molho. Ajuste de 30/11/2026: carne 1.235 g e leite 502 ml por kg pronto.
 4. Toda preparação com molho, cebola ou farofa mostra, na produção, a quantidade do principal e a do complemento, para acertar a proporção.
 5. P8 = frango cremoso (120 g de iscas de frango + 40 g de molho branco). P5 = 2 massas de panqueca por marmita, contadas em UNIDADES (50 marmitas = 100
 massas), com 20 g de mussarela.
 6. Molho de tomate produzido: H1 40 g, H2 80 g, P11 80 g. Na P15 os 40 g de molho entram só no custo.
 6b. **Molho da carne moída e do frango desfiado (regra de 09/12/2026):** na panela vai SÓ o molho da linha ↳ da folha (400 g por kg de carne moída pronta; 230 g por kg de frango desfiado pronto), pesado. O molho de tomate da montagem (ex.: 40 g na H1) é outra linha e não entra na panela. Em 09/12 foi molho a mais na carne e no frango e sobraram 3,37 kg de carne moída ao molho e 1,5 kg de frango desfiado: o cru de carne e frango foi o da folha, então os fatores das proteínas ficaram iguais.
 6c. **Molho da própria carne (regra de 10/12/2026):** toda marmita com iscas de carne ou carne desfiada que não leva outro molho recebe cerca de 40 g do molho da própria carne por cima, na montagem: **L2, L4, L5, H6, P1 e P14**. Não se calcula (não entra em fator, compras nem peso do rótulo); na folha de produção vai como lembrete no rodapé do dia ("guardar o molho da carne para ...") e na montagem como "+40 g molho da própria carne". P10 (molho branco), P7/M06 (strogonoff), M03 (já tem 40 g de molho da carne) e C1 (caldo) ficam fora.
 7. Couve (com e sem farofa): sempre +10% na produção.
 8. Penne da L2: regra própria de 36 g de penne seco por marmita (1,8 kg para 50 L2, aferido em 07/12/2026), proporcional, com manjericão fresco misturado ao penne e ao molho branco (2 g
 por marmita, provisório). Pendente: confirmar a porção real.
 9. L9 leva linhaça dourada misturada ao frango ao molho de laranja (2 g por marmita, provisório). Na folha de produção, escrever o manjericão da L2 e a linhaça da L9
 junto da preparação.
10. Feijão preto em todas as marmitas, exceto P3 e P14 (carioca). Iscas de paleta, nunca de alcatra. Batata sauté sempre com batata baby, com casca.
11. Batata farinhenta para purê e caldo; batata firme para a rústica. Fatores ajustados em 30/11/2026 pela L7: batata-doce assada 1.470 g crua por kg (perda de 32%),
 frango grelhado 1.875 g por kg e feijão preto 412,5 g por kg; confirmar pesando o lote.
12. Frango teriyaki (H2, L8, P4, M05): molho novo de 19/11/2026, açúcar mascavo, vinagre e água (100 g + 100 ml + 200 ml por kg), sem shoyu e sem mel.
13. Mounjaro (G306, 200 a 280 g): M01 a M07; a M06 tem 280 g (80 g de molho). Marmitas personalizadas nunca entram nesta ficha: ficam em planilha própria, com
 adesivo genérico único.
14. Personalizadas: pelo menos 2 legumes por marmita; +10% de carne quando o pedido pedir; quantidades por opção definidas pelo cliente.
15. Almoço da equipe: cardápio e quantidade (kg pronto de cada item) somados à produção do dia, com o menu em letras grandes no rodapé da folha.
16. Compras de carne em dois lotes: segunda (segunda a quarta) e quinta (quinta e sexta). Embalagens: G302 (padrão) e G306 (Mounjaro); adesivo por código.
 Compras descontam o estoque informado.
```

```
Regras de ouro do congelamento
 1. Nenhuma preparação vai para a embalagem quente ou morna: espalhar em assadeira rasa, destampada.
 2. Massa e vegetal verde saem da panela direto para a água fria: o choque trava ponto e cor.
 3. Toda preparação sai abaixo do ponto de restaurante: termina de cozinhar no micro-ondas do cliente.
 4. Molhos, strogonoff, feijão, carne moída e risoto saem mais úmidos: engrossam no freezer.
 5. Gordura como película: azeite na massa, óleo de alho no arroz, molho envolvendo a carne desfiada.
 6. Farinha nos molhos e creme de leite nos purês são estabilizantes: não retirar.
 7. Empanados nunca encostam em molho ou purê e só entram na embalagem frios.
 8. Escorrer é etapa: água residual é a causa número um de líquido no fundo da marmita.
 9. Sal atrasa em carne moída, feijão e couve; adianta na água de massas e arroz.
10. Corte e peso padronizados: peça irregular gera a maior parte das variações de ponto.
 Como ler cada ficha: o fator mostra quanto do insumo principal cru entra para 1 kg pronto. Nas receitas com molho, cebola, empanado ou farofa, o peso pronto inclui
 esses ingredientes. Em laranja, o que foi aferido em produção real; em roxo, o que é estimativa.
 Tabela mestre de fatores de cocção
Preparação Insumo principal Cru p/ 1 kg 1 kg cru rende Origem
Proteínas · 28
Almôndegas assadas carne moída crua 1.300 g 0.77 kg padrão
Carne de panela desfiada (paleta) paleta bovina crua 776 g 1.29 kg aferido
Carne moída ao molho de tomate carne moída crua 1.045 g 0.96 kg aferido
Carne moída light ao molho patinho ou coxão-mole moído (magro) 1.300 g 0.77 kg padrão
Filé de frango à parmegiana (bife empanado) filé de peito de frango cru 1.677 g 0.60 kg aferido
Frango ao molho de laranja filé de peito de frango cru 1.342 g 0.75 kg aferido
Frango crocante em cubos (empanado) filé de peito de frango cru 1.733 g 0.58 kg aferido
Frango desfiado ao molho peito de frango cru 735 g 1.36 kg aferido
Frango grelhado em cubos (com salmoura) filé de peito de frango cru 1.563 g 0.64 kg aferido
Frango teriyaki filé de peito de frango cru 1.169 g 0.86 kg aferido
Iscas de alcatra aceboladas alcatra limpa. em iscas 1.250 g 0.80 kg estimado
Iscas de alcatra grelhadas alcatra limpa. em iscas 1.430 g 0.70 kg estimado
Iscas de carne aceboladas paleta bovina limpa 1.250 g 0.80 kg padrão
Iscas de carne ao molho de tomate paleta bovina limpa 1.144 g 0.87 kg padrão
Iscas de carne para strogonoff paleta bovina limpa em iscas 1.482 g 0.67 kg aferido
Iscas de filé mignon grelhadas filé mignon limpo. em iscas 1.330 g 0.75 kg estimado
Iscas de frango aceboladas peito de frango cru 1.250 g 0.80 kg padrão
Iscas de frango para strogonoff peito de frango cru 1.400 g 0.71 kg estimado
Iscas de paleta grelhadas paleta bovina limpa. em iscas 1.373 g 0.73 kg aferido
Iscas de paleta grelhadas com caldo (P10) paleta bovina limpa. em iscas 1.138 g 0.88 kg aferido
Lasanha de carne carne moída crua 800 g 1.25 kg estimado
Lombo suíno grelhado lombo suíno limpo 1.300 g 0.77 kg estimado
Paleta de porco ao molho paleta de porco 1.430 g 0.70 kg estimado
Picadinho de carne paleta bovina limpa 1.430 g 0.70 kg padrão
Salmão grelhado filé de salmão cru 1.400 g 0.71 kg estimado
Sobrecoxa assada na air fryer (galeto) sobrecoxa desossada sem pele 2.000 g 0.50 kg aferido
Strogonoff de carne paleta bovina limpa em iscas 674 g 1.48 kg estimado
Strogonoff de frango peito de frango cru em cubos 764 g 1.31 kg aferido
Tilápia grelhada filé de tilápia cru 1.400 g 0.71 kg padrão
Arroz e grãos · 10
Arroz branco soltinho (método massa) arroz branco cru 276 g 3.62 kg aferido
Arroz integral cozido arroz integral cru 333 g 3.00 kg estimado
Arroz integral à primavera arroz integral cru 281 g 3.56 kg aferido
Feijão carioca caseiro feijão carioca cru 233 g 4.29 kg aferido
Feijão preto caseiro feijão preto cru 281 g 3.56 kg aferido
Grão-de-bico cozido grão-de-bico cru 380 g 2.63 kg estimado
Lentilha cozida lentilha crua 201 g 4.98 kg aferido
Polenta cremosa firme fubá 170 g 5.88 kg estimado
Risoto de alho-poró arroz arbóreo cru 240 g 4.17 kg aferido
Risoto de moranga cabotiá arroz arbóreo cru 255 g 3.92 kg aferido
Massas · 10
Espaguete comum cozido espaguete seco 415 g 2.41 kg padrão
Espaguete integral cozido espaguete integral seco 435 g 2.30 kg padrão
Espaguete sem glúten cozido espaguete sem glúten seco 420 g 2.38 kg estimado
Fusilli cozido fusilli seco 310 g 3.23 kg aferido
Massa de panqueca (com água) farinha de trigo 625 g 1.60 kg aferido
Massa de panqueca sem glúten farinha de arroz 300 g 3.33 kg estimado
Nhoque de batata-doce batata-doce crua descascada 628 g 1.59 kg aferido
Pappardelle cozido pappardelle seco 900 g 1.11 kg aferido
Penne cozido penne seco 347 g 2.88 kg aferido
Penne cozido (L2) penne seco 360 g 2.78 kg aferido
Purês e legumes · 32
Abobrinha refogada abobrinha crua 1.250 g 0.80 kg estimado
Aipim cozido em pedaços mandioca limpa congelada 1.000 g 1.00 kg padrão
Batata rústica assada batata inglesa crua com casca 1.400 g 0.71 kg padrão
Batata sauté batata baby 1.350 g 0.74 kg aferido
Batata sauté (SG/SL) batata baby 1.350 g 0.74 kg aferido
Batata-doce assada batata-doce crua com casca 1.470 g 0.68 kg estimado
Berinjela refogada berinjela crua 1.400 g 0.71 kg estimado
Beterraba cozida em cubos beterraba crua com casca 1.250 g 0.80 kg estimado
Brócolis branqueado brócolis em floretes (já limpo) 1.040 g 0.96 kg aferido
Caldo (creme) de batata inglesa batata inglesa crua descascada 513 g 1.95 kg aferido
Caldo (creme) de moranga cabotiá moranga cabotiá com casca 1.303 g 0.77 kg aferido
Cenoura grelhada em palito cenoura descascada 1.120 g 0.89 kg padrão
Couve refogada (sem farofa) couve-manteiga crua 1.430 g 0.70 kg aferido
Couve refogada com farofa couve-manteiga crua em maço 1.023 g 0.98 kg aferido
Couve-flor branqueada couve-flor em floretes limpos 1.150 g 0.87 kg estimado
Ervilha e milho (in natura congelados) ervilha / milho congelados 1.000 g 1.00 kg padrão
Moranga cabotiá refogada em cubos moranga cabotiá com casca 1.500 g 0.67 kg padrão
Pimentão e cebola grelhados pimentão e cebola crus limpos 1.250 g 0.80 kg padrão
Purê de aipim (SG/SL) mandioca limpa congelada 1.000 g 1.00 kg estimado
Purê de aipim (mandioca) mandioca limpa e congelada 1.000 g 1.00 kg padrão
Purê de batata (SG/SL) batata inglesa crua descascada 1.080 g 0.93 kg estimado
Purê de batata inglesa batata inglesa crua descascada 732 g 1.37 kg aferido
Purê de batata-doce batata-doce crua descascada 1.200 g 0.83 kg padrão
Purê de batata-doce (SG/SL) batata-doce crua descascada 1.200 g 0.83 kg estimado
Purê de mandioquinha (batata-baroa) mandioquinha crua descascada 1.200 g 0.83 kg padrão
Purê de moranga cabotiá moranga cabotiá com casca 1.133 g 0.88 kg aferido
Purê de moranga cabotiá (SG/SL) moranga cabotiá com casca 1.133 g 0.88 kg aferido
Repolho refogado repolho cru 1.400 g 0.71 kg padrão
Repolho roxo refogado repolho roxo cru 1.400 g 0.71 kg estimado
Seleta de legumes mix de legumes 1.000 g 1.00 kg padrão
Tomate e cebola em rodelas tomate + cebola 1.000 g 1.00 kg padrão
Vagem cozida vagem crua 1.000 g 1.00 kg padrão
Molhos e bases · 7
Caldo de legumes caseiro aparas e legumes 500 g 2.00 kg padrão
Farofa da casa farinha de mandioca 700 g 1.43 kg padrão
Molho bechamel (molho branco) leite integral 944 g 1.06 kg aferido
Molho de strogonoff (carne) leite integral 628 ml 1.59 kg aferido
Molho de tomate natural (sugo) tomate maduro 1.400 g 0.71 kg padrão
Molho pesto manjericão fresco 25 g 40.00 kg padrão
Molho teriyaki shoyu 200 g 5.00 kg padrão
Proteínas
Almôndegas assadas
```

---
## 3. Cardápio atual: marmitas, quantidades e fatores

Total de 39 códigos. Gramagem em g por marmita; fator = g de insumo cru por kg de preparação pronta (planilha *Fatores de cocção*). Embalagem G302 = padrão, G306 = Mounjaro (200 a 280 g). Códigos C1/C2 são situacionais (caldos).


### Linha Low Carb (9 códigos)

**L1** · G302 · 355 g de preparações

| Item no rótulo | Preparação (ficha) | g/marmita | Fator (cru g/kg pronto) | Insumo principal |
|---|---|---|---|---|
| 100g espaguete integral ao pesto | Espaguete integral cozido | 100 | 435 | Espaguete integral seco |
| 15g molho pesto | Molho pesto | 15 | 25 | Manjericão fresco |
| 120g sobrecoxa assada | Sobrecoxa assada na air fryer (galeto) | 120 | 2000 | Sobrecoxa desossada sem pele |
| 120g purê de moranga | Purê de moranga cabotiá | 120 | 1133 | Moranga cabotiá com casca |

**L2** · G302 · 390 g de preparações

| Item no rótulo | Preparação (ficha) | g/marmita | Fator (cru g/kg pronto) | Insumo principal |
|---|---|---|---|---|
| 100g penne com manjericão | Penne cozido (L2) | 100 | 360 | Penne seco |
| 70g molho branco com manjericão | Molho bechamel (molho branco) | 70 | 944 | Leite integral |
| 120g iscas de carne aceboladas | Iscas de carne aceboladas | 120 | 1250 | Paleta bovina limpa |
| 40g ervilha | Ervilha e milho (in natura congelados) | 40 | 1000 | Ervilha / milho congelados |
| 60g cenoura | Cenoura grelhada em palito | 60 | 1120 | Cenoura descascada |

**L3** · G302 · 340 g de preparações

| Item no rótulo | Preparação (ficha) | g/marmita | Fator (cru g/kg pronto) | Insumo principal |
|---|---|---|---|---|
|  | Purê de batata-doce | 120 | 1200 | Batata-doce crua descascada |
|  | Frango crocante em cubos (empanado) | 120 | 1733 | Filé de peito de frango cru |
|  | Cenoura grelhada em palito | 50 | 1120 | Cenoura descascada |
|  | Ervilha e milho (in natura congelados) | 50 | 1000 | Ervilha / milho congelados |

Rótulo: 120g purê de batata-doce; 120g frango crocante; 50g cenoura; 50g ervilha; 2g linhaça dourada

**L4** · G302 · 340 g de preparações

| Item no rótulo | Preparação (ficha) | g/marmita | Fator (cru g/kg pronto) | Insumo principal |
|---|---|---|---|---|
| 100g risoto de alho-poró | Risoto de alho-poró | 100 | 240 | Arroz arbóreo cru |
| 120g purê de moranga | Purê de moranga cabotiá | 120 | 1133 | Moranga cabotiá com casca |
| 120g carne de panela desfiada | Carne de panela desfiada (paleta) | 120 | 776 | Paleta bovina crua |

**L5** · G302 · 340 g de preparações

| Item no rótulo | Preparação (ficha) | g/marmita | Fator (cru g/kg pronto) | Insumo principal |
|---|---|---|---|---|
| 100g arroz integral à primavera | Arroz integral à primavera | 100 | 281 | Arroz integral cru |
| 120g iscas de carne | Iscas de paleta grelhadas | 120 | 1373 | Paleta bovina limpa, em iscas |
| 120g lentilha | Lentilha cozida | 120 | 201 | Lentilha crua |

**L6** · G302 · 300 g de preparações

| Item no rótulo | Preparação (ficha) | g/marmita | Fator (cru g/kg pronto) | Insumo principal |
|---|---|---|---|---|
| 100g arroz branco | Arroz branco soltinho (método massa) | 100 | 276 | Arroz branco cru |
| 120g strogonoff de frango | Strogonoff de frango | 120 | 764 | Peito de frango cru em cubos |
| 40g cenoura | Cenoura grelhada em palito | 40 | 1120 | Cenoura descascada |
| 40g brócolis | Brócolis branqueado | 40 | 1040 | Brócolis em floretes (já limpo) |

**L7** · G302 · 340 g de preparações

| Item no rótulo | Preparação (ficha) | g/marmita | Fator (cru g/kg pronto) | Insumo principal |
|---|---|---|---|---|
| 100g batata-doce assada | Batata-doce assada | 100 | 1470 | Batata-doce crua inteira com casca |
| 120g frango grelhado | Frango grelhado em cubos (com salmoura) | 120 | 1563 | Filé de peito de frango cru |
| 120g feijão preto | Feijão preto caseiro | 120 | 281 | Feijão preto cru |

**L8** · G302 · 360 g de preparações

| Item no rótulo | Preparação (ficha) | g/marmita | Fator (cru g/kg pronto) | Insumo principal |
|---|---|---|---|---|
| 120g arroz integral à primavera | Arroz integral à primavera | 120 | 281 | Arroz integral cru |
| 120g frango teriyaki | Frango teriyaki | 120 | 1169 | Filé de peito de frango cru |
| 120g purê de moranga | Purê de moranga cabotiá | 120 | 1133 | Moranga cabotiá com casca |

**L9** · G302 · 360 g de preparações

| Item no rótulo | Preparação (ficha) | g/marmita | Fator (cru g/kg pronto) | Insumo principal |
|---|---|---|---|---|
| 120g arroz branco | Arroz branco soltinho (método massa) | 120 | 276 | Arroz branco cru |
| 120g frango ao molho de laranja com linhaça dourada | Frango ao molho de laranja | 120 | 1342 | Filé de peito de frango cru |
| 120g lentilha | Lentilha cozida | 120 | 201 | Lentilha crua |


### Linha High Carb (6 códigos)

**H1** · G302 · 360 g de preparações

| Item no rótulo | Preparação (ficha) | g/marmita | Fator (cru g/kg pronto) | Insumo principal |
|---|---|---|---|---|
| 120g nhoque de batata-doce | Nhoque de batata-doce | 120 | 628 | Batata-doce crua descascada |
| 120g carne moída ao sugo | Carne moída ao molho de tomate | 120 | 1045 | Carne moída crua |
| 40g molho de tomate | Molho de tomate natural (sugo) | 40 | 1400 | Tomate maduro |
| 40g cenoura | Cenoura grelhada em palito | 40 | 1120 | Cenoura descascada |
| 40g brócolis | Brócolis branqueado | 40 | 1040 | Brócolis em floretes (já limpo) |

**H2** · G302 · 360 g de preparações

| Item no rótulo | Preparação (ficha) | g/marmita | Fator (cru g/kg pronto) | Insumo principal |
|---|---|---|---|---|
| 120g arroz branco | Arroz branco soltinho (método massa) | 120 | 276 | Arroz branco cru |
| 120g frango teriyaki | Frango teriyaki | 120 | 1169 | Filé de peito de frango cru |
| 120g feijão carioca | Feijão carioca caseiro | 120 | 233 | Feijão carioca cru |

**H3** · G302 · 380 g de preparações

| Item no rótulo | Preparação (ficha) | g/marmita | Fator (cru g/kg pronto) | Insumo principal |
|---|---|---|---|---|
| 120g pappardelle | Pappardelle cozido | 120 | 900 | Pappardelle seco |
| 60g molho branco | Molho bechamel (molho branco) | 60 | 944 | Leite integral |
| 120g frango crocante | Frango crocante em cubos (empanado) | 120 | 1733 | Filé de peito de frango cru |
| 40g moranga | Moranga cabotiá refogada em cubos | 40 | 1500 | Moranga cabotiá com casca |
| 40g ervilha | Ervilha e milho (in natura congelados) | 40 | 1000 | Ervilha / milho congelados |

**H4** · G302 · 320 g de preparações

| Item no rótulo | Preparação (ficha) | g/marmita | Fator (cru g/kg pronto) | Insumo principal |
|---|---|---|---|---|
| 120g batata rústica | Batata rústica assada | 120 | 1400 | Batata inglesa crua com casca |
| 120g tilápia grelhada | Tilápia grelhada | 120 | 1400 | Filé de tilápia cru |
| 40g brócolis | Brócolis branqueado | 40 | 1040 | Brócolis em floretes (já limpo) |
| 40g cenoura | Cenoura grelhada em palito | 40 | 1120 | Cenoura descascada |

**H5** · G302 · 390 g de preparações

| Item no rótulo | Preparação (ficha) | g/marmita | Fator (cru g/kg pronto) | Insumo principal |
|---|---|---|---|---|
|  | Arroz branco soltinho (método massa) | 120 | 276 | Arroz branco cru |
|  | Filé de frango à parmegiana (bife empanado) | 120 | 1677 | Filé de peito de frango cru |
|  | Molho de tomate natural (sugo) | 30 | 1400 | Tomate maduro |
|  | Feijão preto caseiro | 120 | 281 | Feijão preto cru |

Rótulo: 120g arroz branco; 120g frango à parmegiana; 30g molho de tomate; 20g mussarela; 120g feijão preto

**H6** · G302 · 330 g de preparações

| Item no rótulo | Preparação (ficha) | g/marmita | Fator (cru g/kg pronto) | Insumo principal |
|---|---|---|---|---|
| 180g risoto de moranga | Risoto de moranga cabotiá | 180 | 255 | Arroz arbóreo cru |
| 150g carne de panela desfiada | Carne de panela desfiada (paleta) | 150 | 776 | Paleta bovina crua |


### Linha Pratze (15 códigos)

**P1** · G302 · 350 g de preparações

| Item no rótulo | Preparação (ficha) | g/marmita | Fator (cru g/kg pronto) | Insumo principal |
|---|---|---|---|---|
| 100g arroz branco | Arroz branco soltinho (método massa) | 100 | 276 | Arroz branco cru |
| 120g feijão preto | Feijão preto caseiro | 120 | 281 | Feijão preto cru |
| 100g iscas de carne | Iscas de paleta grelhadas | 100 | 1373 | Paleta bovina limpa, em iscas |
| 30g couve com farofa | Couve refogada com farofa | 30 | 1023 | Couve-manteiga crua em maço |

**P2** · G302 · 360 g de preparações

| Item no rótulo | Preparação (ficha) | g/marmita | Fator (cru g/kg pronto) | Insumo principal |
|---|---|---|---|---|
| 160g penne | Penne cozido | 160 | 347 | Penne seco |
| 80g molho de tomate | Molho de tomate natural (sugo) | 80 | 1400 | Tomate maduro |
| 120g frango desfiado | Frango desfiado ao molho | 120 | 735 | Peito de frango cru |

**P3** · G302 · 360 g de preparações

| Item no rótulo | Preparação (ficha) | g/marmita | Fator (cru g/kg pronto) | Insumo principal |
|---|---|---|---|---|
| 120g arroz branco | Arroz branco soltinho (método massa) | 120 | 276 | Arroz branco cru |
| 120g iscas de frango aceboladas | Iscas de frango aceboladas | 120 | 1250 | Peito de frango cru |
| 120g feijão carioca | Feijão carioca caseiro | 120 | 233 | Feijão carioca cru |

**P4** · G302 · 340 g de preparações

| Item no rótulo | Preparação (ficha) | g/marmita | Fator (cru g/kg pronto) | Insumo principal |
|---|---|---|---|---|
| 120g batata-doce assada | Batata-doce assada | 120 | 1470 | Batata-doce crua inteira com casca |
| 120g frango teriyaki | Frango teriyaki | 120 | 1169 | Filé de peito de frango cru |
| 100g purê de moranga | Purê de moranga cabotiá | 100 | 1133 | Moranga cabotiá com casca |

**P5** · G302 · 320 g de preparações

| Item no rótulo | Preparação (ficha) | g/marmita | Fator (cru g/kg pronto) | Insumo principal |
|---|---|---|---|---|
|  | Arroz branco soltinho (método massa) | 120 | 276 | Arroz branco cru |
|  | Massa de panqueca (com água) | 80 | 625 | Farinha de trigo |
|  | Carne moída ao molho de tomate | 120 | 1045 | Carne moída crua |

Rótulo: 120g arroz branco; 80g panqueca (2 massas por marmita); 120g carne moída ao molho; 20g mussarela

**P6** · G302 · 360 g de preparações

| Item no rótulo | Preparação (ficha) | g/marmita | Fator (cru g/kg pronto) | Insumo principal |
|---|---|---|---|---|
| 160g espaguete | Espaguete comum cozido | 160 | 415 | Espaguete seco |
| 80g molho de tomate | Molho de tomate natural (sugo) | 80 | 1400 | Tomate maduro |
| 120g almôndegas | Almôndegas assadas | 120 | 1300 | Carne moída crua |

**P7** · G302 · 400 g de preparações

| Item no rótulo | Preparação (ficha) | g/marmita | Fator (cru g/kg pronto) | Insumo principal |
|---|---|---|---|---|
| 120g arroz branco | Arroz branco soltinho (método massa) | 120 | 276 | Arroz branco cru |
| 120g iscas de carne (strogonoff) | Iscas de carne para strogonoff | 120 | 1482 | Paleta bovina limpa, em iscas |
| 80g molho de strogonoff | Molho de strogonoff (carne) | 80 | 628 | Leite integral |
| 80g batata sauté | Batata sauté | 80 | 1350 | Batata baby |

**P8** · G302 · 410 g de preparações

| Item no rótulo | Preparação (ficha) | g/marmita | Fator (cru g/kg pronto) | Insumo principal |
|---|---|---|---|---|
| 100g arroz branco | Arroz branco soltinho (método massa) | 100 | 276 | Arroz branco cru |
| 120g iscas de frango (frango cremoso) | Frango grelhado em cubos (com salmoura) | 120 | 1563 | Filé de peito de frango cru |
| 40g molho branco (frango cremoso) | Molho bechamel (molho branco) | 40 | 944 | Leite integral |
| 120g feijão preto | Feijão preto caseiro | 120 | 281 | Feijão preto cru |
| 30g couve com farofa | Couve refogada com farofa | 30 | 1023 | Couve-manteiga crua em maço |

**P9** · G302 · 360 g de preparações

| Item no rótulo | Preparação (ficha) | g/marmita | Fator (cru g/kg pronto) | Insumo principal |
|---|---|---|---|---|
| 120g arroz branco | Arroz branco soltinho (método massa) | 120 | 276 | Arroz branco cru |
| 120g carne moída light | Carne moída light ao molho | 120 | 1300 | Patinho ou coxão-mole moído (magro) |
| 120g feijão preto | Feijão preto caseiro | 120 | 281 | Feijão preto cru |

**P10** · G302 · 420 g de preparações

| Item no rótulo | Preparação (ficha) | g/marmita | Fator (cru g/kg pronto) | Insumo principal |
|---|---|---|---|---|
| 160g fusilli | Fusilli cozido | 160 | 310 | Fusilli seco |
| 100g molho branco | Molho bechamel (molho branco) | 100 | 944 | Leite integral |
| 120g iscas de carne | Iscas de paleta grelhadas com caldo (P10) | 120 | 1138 | Paleta bovina limpa, em iscas |
| 40g brócolis | Brócolis branqueado | 40 | 1040 | Brócolis em floretes (já limpo) |

**P11** · G302 · 440 g de preparações

| Item no rótulo | Preparação (ficha) | g/marmita | Fator (cru g/kg pronto) | Insumo principal |
|---|---|---|---|---|
| 160g fusilli | Fusilli cozido | 160 | 310 | Fusilli seco |
| 80g molho de tomate | Molho de tomate natural (sugo) | 80 | 1400 | Tomate maduro |
| 120g carne moída | Carne moída ao molho de tomate | 120 | 1045 | Carne moída crua |
| 80g batata sauté | Batata sauté | 80 | 1350 | Batata baby |

**P12** · G302 · 420 g de preparações

| Item no rótulo | Preparação (ficha) | g/marmita | Fator (cru g/kg pronto) | Insumo principal |
|---|---|---|---|---|
|  | Purê de batata inglesa | 300 | 732 | Batata inglesa crua descascada |
|  | Carne moída ao molho de tomate | 120 | 1045 | Carne moída crua |

Rótulo: 300g purê de batata; 120g carne moída; 20g mussarela; 5g mix de grãos e sementes

**P13** · G302 · 420 g de preparações

| Item no rótulo | Preparação (ficha) | g/marmita | Fator (cru g/kg pronto) | Insumo principal |
|---|---|---|---|---|
|  | Purê de batata inglesa | 300 | 732 | Batata inglesa crua descascada |
|  | Frango desfiado ao molho | 120 | 735 | Peito de frango cru |

Rótulo: 300g purê de batata; 120g frango desfiado; 20g mussarela

**P14** · G302 · 360 g de preparações

| Item no rótulo | Preparação (ficha) | g/marmita | Fator (cru g/kg pronto) | Insumo principal |
|---|---|---|---|---|
| 120g arroz branco | Arroz branco soltinho (método massa) | 120 | 276 | Arroz branco cru |
| 120g iscas de carne aceboladas | Iscas de carne aceboladas | 120 | 1250 | Paleta bovina limpa |
| 120g feijão carioca | Feijão carioca caseiro | 120 | 233 | Feijão carioca cru |

**P15** · G302 · 360 g de preparações

| Item no rótulo | Preparação (ficha) | g/marmita | Fator (cru g/kg pronto) | Insumo principal |
|---|---|---|---|---|
|  | Batata-doce assada | 120 | 1470 | Batata-doce crua inteira com casca |
|  | Carne moída ao molho de tomate | 120 | 1045 | Carne moída crua |
|  | Feijão preto caseiro | 120 | 281 | Feijão preto cru |

Rótulo: 120g batata-doce assada; 120g carne moída; 40g molho de tomate; 120g feijão preto


### Linha Mounjaro (7 códigos)

**M01** · G306 · 200 g de preparações

| Item no rótulo | Preparação (ficha) | g/marmita | Fator (cru g/kg pronto) | Insumo principal |
|---|---|---|---|---|
|  | Purê de batata inglesa | 80 | 732 | Batata inglesa crua descascada |
|  | Carne moída ao molho de tomate | 120 | 1045 | Carne moída crua |

Rótulo: 80g purê de batata; 120g carne moída ao molho; 15g mussarela

**M02** · G306 · 200 g de preparações

| Item no rótulo | Preparação (ficha) | g/marmita | Fator (cru g/kg pronto) | Insumo principal |
|---|---|---|---|---|
| 80g purê de moranga cabotiá | Purê de moranga cabotiá | 80 | 1133 | Moranga cabotiá com casca |
| 120g frango desfiado | Frango desfiado ao molho | 120 | 735 | Peito de frango cru |

**M03** · G306 · 240 g de preparações

| Item no rótulo | Preparação (ficha) | g/marmita | Fator (cru g/kg pronto) | Insumo principal |
|---|---|---|---|---|
| 80g purê de batata-doce | Purê de batata-doce | 80 | 1200 | Batata-doce crua descascada |
| 120g iscas de carne + 40g molho da carne | Iscas de carne ao molho de tomate | 160 | 1144 | Paleta bovina limpa |

**M04** · G306 · 200 g de preparações

| Item no rótulo | Preparação (ficha) | g/marmita | Fator (cru g/kg pronto) | Insumo principal |
|---|---|---|---|---|
| 80g purê de aipim | Purê de aipim (mandioca) | 80 | 1000 | Mandioca limpa e congelada |
| 120g carne moída ao molho | Carne moída ao molho de tomate | 120 | 1045 | Carne moída crua |

**M05** · G306 · 200 g de preparações

| Item no rótulo | Preparação (ficha) | g/marmita | Fator (cru g/kg pronto) | Insumo principal |
|---|---|---|---|---|
| 80g arroz branco | Arroz branco soltinho (método massa) | 80 | 276 | Arroz branco cru |
| 120g iscas de frango teriyaki | Frango teriyaki | 120 | 1169 | Filé de peito de frango cru |

**M06** · G306 · 260 g de preparações

| Item no rótulo | Preparação (ficha) | g/marmita | Fator (cru g/kg pronto) | Insumo principal |
|---|---|---|---|---|
| 80g arroz branco | Arroz branco soltinho (método massa) | 80 | 276 | Arroz branco cru |
| 120g iscas de carne (strogonoff) | Iscas de carne para strogonoff | 120 | 1482 | Paleta bovina limpa, em iscas |
| 60g molho de strogonoff | Molho de strogonoff (carne) | 60 | 628 | Leite integral |

**M07** · G306 · 200 g de preparações

| Item no rótulo | Preparação (ficha) | g/marmita | Fator (cru g/kg pronto) | Insumo principal |
|---|---|---|---|---|
| 80g batata-doce assada | Batata-doce assada | 80 | 1470 | Batata-doce crua inteira com casca |
| 120g frango grelhado | Frango grelhado em cubos (com salmoura) | 120 | 1563 | Filé de peito de frango cru |


### Linha Avulsas (2 códigos)

**C1** · G302 · 380 g de preparações

| Item no rótulo | Preparação (ficha) | g/marmita | Fator (cru g/kg pronto) | Insumo principal |
|---|---|---|---|---|
| 300g caldo de batata | Caldo (creme) de batata inglesa | 300 | 513 | Batata inglesa crua descascada |
| 80g carne de panela desfiada | Carne de panela desfiada (paleta) | 80 | 776 | Paleta bovina crua |

**C2** · G302 · 380 g de preparações

| Item no rótulo | Preparação (ficha) | g/marmita | Fator (cru g/kg pronto) | Insumo principal |
|---|---|---|---|---|
| 300g caldo de moranga | Caldo (creme) de moranga cabotiá | 300 | 1303 | Moranga cabotiá com casca |
| 80g frango desfiado | Frango desfiado ao molho | 80 | 735 | Peito de frango cru |

---
## 4. Fatores de cocção (87 preparações)

| Preparação | Categoria | Insumo principal | Cru g/kg pronto | Observação | Origem |
|---|---|---|---|---|---|
| Espaguete integral cozido | Massas | Espaguete integral seco | 435 | 435 g cru → 1 kg cozido · FR 2,30 | FitLab |
| Penne cozido | Massas | Penne seco | 347 | 347 g de penne seco por kg cozido · 1 kg seco rende 2,88 kg · ajustado em 30/11/2026 (P2: planejado para 50, rendeu para 65) | Aferido em produção real (30/11/2026) |
| Fusilli cozido | Massas | Fusilli seco | 310 | 310 g cru por kg pronto · aferido em produção real (09/12/2026): 40 P10 planejadas: saíram 46 e sobraram 700 g de fusilli (rendeu 8,06 kg com 2,502 kg seco). Conferir a porção de 160 g. · antes: 391 g cru por kg pronto · rende 2.56 kg por kg cru · aferido em produção real: 40 P10 pedidas, rendeu para 46 (semana 27/10/2026)| FitLab (aferido em produção real, 10/2026) |
| Pappardelle cozido | Massas | Pappardelle seco | 900 | 900 g cru por kg pronto · rende 1.11 kg por kg cru · aferido em produção real: 40 H3 pedidas, rendeu para 20 (semana 27/10/2026) | FitLab (aferido em produção real, 10/2026) |
| Espaguete comum cozido | Massas | Espaguete seco | 415 | 400–430 g cru → 1 kg cozido · FR 2,40 (padrão de compra: 415 g) | FitLab |
| Nhoque de batata-doce | Massas | Batata-doce crua descascada | 628 | 628 g cru por kg pronto · aferido em produção real (21/12/2026): 40 H1: batata-doce exata da folha (3,36 kg), 500 g a menos de farinha e rendeu 550 g a mais (5,35 kg) · antes: 700 g de batata-doce por kg de nhoque · receita +66,7% · aferido em produção real: lote para 40 H1 rendeu 24 (11/2026)| FitLab (aferido em produção real, 11/2026) |
| Massa de panqueca (com água) | Massas | Farinha de trigo | 625 | 625 g cru por kg pronto · aferido em produção real (10/12/2026): Receita real da casa: 80 massas = 2 kg de farinha + 8 ovos + 3 L de água (25 g de farinha, 37,5 ml de água e 0,1 ovo por massa de ~40 g). · antes: Rendimento ≈ 1 kg de massa pronta · cada disco pesa 40–50 g| FitLab |
| Arroz branco soltinho (método massa) | Arroz e grãos | Arroz branco cru | 276 | 276 g cru por kg pronto · aferido em produção real (18/12/2026): sexta (Duda DU2/DU3 + almoço): sobraram ~800 g (842 g crus renderam 3,05 kg) · antes: 374 g cru por kg pronto · aferido em produção real (08/12/2026): 40 L9: saíram 38 e sobraram 450 g (rendeu 5,01 kg). · antes: 390 g cru → 1 kg cozido · FR 2,56| FitLab |
| Arroz integral à primavera | Arroz e grãos | Arroz integral cru | 281 | 281 g cru por kg pronto · aferido em produção real (16/12/2026): 50 L5: sobraram 1,636 kg (1,865 kg crus renderam 6,64 kg) · antes: 374 g cru por kg pronto · aferido em produção real (08/12/2026): 40 L8: rendeu só para 36 (foi o que travou a L8). · antes: 337 g de arroz integral cru por kg pronto · receita +34,6% · aferido em produção real: lote para 35 L5 rendeu 26 (10/2026)| FitLab (aferido em produção real, 10/2026) |
| Risoto de alho-poró | Arroz e grãos | Arroz arbóreo cru | 240 | 240 g cru → 1 kg cozido · FR 4.17 · aferido em produção real: 1,2 kg crus renderam 5 kg — pedido 40 L4, deu para 50 (09/2026) | FitLab (aferido em produção real, 09/2026) |
| Risoto de moranga cabotiá | Arroz e grãos | Arroz arbóreo cru | 255 | 255 g de arroz arbóreo por kg pronto · receita −27,3% · aferido em produção real: lote para 40 H6 rendeu 55 (semana 27/10/2026) | FitLab (aferido em produção real, 10/2026) |
| Feijão carioca caseiro | Arroz e grãos | Feijão carioca cru | 233 | 233 g cru → 1 kg cozido · FR 4,29 · aferido em 07/12/2026 (60 P14: sobraram 3 kg) | FitLab (aferido em produção real, 12/2026) |
| Feijão preto caseiro | Arroz e grãos | Feijão preto cru | 281 | 281 g cru por kg pronto · aferido em produção real (18/12/2026): sexta (40 P15 + Duda DU2/DU3 + almoço): sobraram ~800 g (2,135 kg crus renderam 7,6 kg) · antes: 314 g cru por kg pronto · aferido em produção real (08/12/2026): 40 L7: saíram 40 e sobrou 1,5 kg (rendeu 6,3 kg). Substitui a suposição de +25% de 30/11. · antes: 412,5 g cru → 1 kg cozido · FR 2,42 · ajustado em 30/11/2026 (L7: faltaram 10 de 50 marmitas)| Aferido em produção real (30/11/2026), valor estimado a confirmar com pesagem |
| Lentilha cozida | Arroz e grãos | Lentilha crua | 201 | 201 g cru por kg pronto · aferido em produção real (16/12/2026): 50 L5 + almoço: sobraram 760 g (1,456 kg crus renderam 7,26 kg) · antes: 224 g cru por kg pronto · aferido em produção real (08/12/2026): 40 L9: saíram 38 e sobrou 1,17 kg (rendeu 5,73 kg). Rendimento alto (4,5×): conferir a porção de 120 g. · antes: 268 g crua → 1 kg cozida · FR 3.73 · aferido em produção real: 1,743 kg cru renderam 6,5 kg (09/2026)| FitLab (aferido em produção real, 09/2026) |
| Sobrecoxa assada na air fryer (galeto) | Proteínas | Sobrecoxa desossada sem pele | 2000 | 2000 g cru por kg pronto · rende 0.50 kg por kg cru · aferido em produção real: 40 L1 pedidas, faltou para 10 (rendeu 30) (semana 27/10/2026) | FitLab (aferido em produção real, 10/2026) |
| Iscas de paleta grelhadas | Proteínas | Paleta bovina limpa, em iscas | 1373 | 1.373 g cru por kg pronto · aferido em produção real (16/12/2026): 50 L5 + 40 P1 + almoço: faltou isca para 18 P1 (1,8 kg). 11,949 kg de paleta renderam 8,70 kg. Desde 10/12 o caldo sai como molho da carne (40 g por marmita), então a isca escorrida pesa menos · antes: 1.138 g cru por kg pronto · aferido em produção real (09/12/2026): 46 P10 + 510 g de sobra (400 g de isca + 100 g de cebola) = 6,03 kg com 6,864 kg de paleta (cru usado = o da folha, confirmado pelo João). · antes: 1,43 kg crua e limpa → 1 kg grelhada · FC 0,70| FitLab |
| Iscas de paleta grelhadas com caldo (P10) | Proteínas | Paleta bovina limpa, em iscas | 1138 | 1.138 g cru por kg pronto · separada em 18/12/2026 a pedido do João: na P10 o caldo fica na carne (sem molho da carne), então rende mais que a isca escorrida (L5, P1: 1.373) · aferido em 09/12/2026: 46 P10 + 510 g de sobra |
| Frango crocante em cubos (empanado) | Proteínas | Filé de peito de frango cru | 1733 | 1733 g cru por kg pronto · rende 0.58 kg por kg cru · aferido em produção real: 40 H3 pedidas, rendeu para 30 (semana 27/10/2026) | FitLab (aferido em produção real, 10/2026) |
| Filé de frango à parmegiana (bife empanado) | Proteínas | Filé de peito de frango cru | 1677 | 1677 g cru por kg pronto · rende 0.60 kg por kg cru · aferido em produção real: 40 H5 pedidas, rendeu para 31 (semana 27/10/2026) | FitLab (aferido em produção real, 10/2026) |
| Carne de panela desfiada (paleta) | Proteínas | Paleta bovina crua | 776 | 776 g cru por kg pronto · aferido em produção real (16/12/2026): Ajuste fino a pedido do João: usar o valor medido em 15/12 (776 g/kg), sem folga. · antes: 800 g cru por kg pronto · aferido em produção real (16/12/2026): Terça 15/12: 9 kg de paleta renderam 55 L4 (6,6 kg) + 5 kg de sobra = 11,6 kg (medido: 776 g/kg; adotado 800 com pequena folga). A carne perde pouco porque o molho de cozimento fica na carne. Segunda também sobrou (Laura D2). · antes: 1,5 kg crua → 1 kg desfiada · FC 0,67| FitLab |
| Carne moída ao molho de tomate | Proteínas | Carne moída crua | 1045 | 1.045 g cru por kg pronto · aferido em produção real (18/12/2026): sexta (40 P15 + Duda DU1): sobraram ~700 g (6,833 kg de carne crua renderam 6,54 kg com molho) · antes: 1,3 kg crua → 1 kg pronta com molho · FC 0,77 · AJUSTE 09/2026: quantidades reduzidas em 10% por sobra em produção real| FitLab (ajustado em produção real, 09/2026) |
| Carne moída light ao molho | Proteínas | Patinho ou coxão-mole moído (magro) | 1300 | 1,3 kg crua → 1 kg pronta · FC 0,77 | Padrão (versão magra da receita da L8) |
| Strogonoff de frango | Proteínas | Peito de frango cru em cubos | 764 | 764 g de peito cru por kg pronto · proporção 120 g de carne : 100 g de molho (54,5% / 45,5%) · definido em 11/2026 | FitLab (proporção definida pela operação, 11/2026) |
| Strogonoff de carne | Proteínas | Paleta bovina limpa, em iscas | 674 | 674 g de paleta cru por kg pronto · proporção 120 g de carne : 100 g de molho · ajustado em 30/11/2026 | Aferido em produção real (30/11/2026), valor estimado a confirmar com pesagem |
| Frango grelhado em cubos (com salmoura) | Proteínas | Filé de peito de frango cru | 1563 | 1.563 g cru por kg pronto · aferido em produção real (30/12/2026): 30/12 (Cafeteria Moca): 9,375 kg de filé renderam ~6 kg; pedido era 5 kg, sobrou 1 kg. · antes: 1,875 kg cru → 1 kg grelhado · FC 0,53 · ajustado em 30/11/2026 (L7: faltaram 10 de 50 marmitas)| Aferido em produção real (30/11/2026), valor estimado a confirmar com pesagem |
| Frango teriyaki | Proteínas | Filé de peito de frango cru | 1169 | 1.169 g cru por kg pronto · aferido em produção real (30/12/2026): 30/12 (Cafeteria Moca): 7,015 kg de filé renderam ~6 kg; pedido era 5 kg, sobrou 1 kg. · antes: 1.403 g cru por kg pronto · aferido em produção real (08/12/2026): 40 L8: rendeu 4,62 kg (36 L8 + 300 g de sobra); para 40 faltariam 180 g. · antes: 1,35 kg cru → 1 kg pronto · molho novo (19/11/2026): 100 g açúcar mascavo + 100 ml vinagre + 200 ml água por kg de frango pronto, sem shoyu e sem mel · rendimento a aferir| Padrão (base FitLab da L7 + glace teriyaki proposto) |
| Frango desfiado ao molho | Proteínas | Peito de frango cru | 735 | 735 g cru por kg pronto · aferido em produção real (30/12/2026): 50 P13 pedidas: saíram 45 e sobraram ~3,4 kg de frango desfiado com molho (8,8 kg de mistura com 6,468 kg de peito). Frango e molho reduzidos juntos. · antes: 1,078 kg de peito cru → 770 g desfiado + 230 g de molho = 1 kg pronto · proporção da casa: 1 kg de frango para 300 g de molho| FitLab (rendimento corrigido em produção real, 09/2026) |
| Tilápia grelhada | Proteínas | Filé de tilápia cru | 1400 | 1,4 kg crua → 1 kg grelhada · FC 0,71 | FitLab |
| Almôndegas assadas | Proteínas | Carne moída crua | 1300 | 1,3 kg de carne moída crua → 1 kg de almôndegas assadas · FC 0,77 | FitLab |
| Purê de moranga cabotiá | Purês e legumes | Moranga cabotiá com casca | 1133 | 1.133 g cru por kg pronto · aferido em produção real (08/12/2026): 40 L8: saíram 36 e sobrou 1,4 kg (rendeu 5,72 kg com 6,48 kg de moranga). · antes: 1,5 kg com casca → 1 kg de purê · FC 0,67 (fator de limpeza + cocção) · AJUSTE 09/2026: quantidades reduzidas em 10% por sobra em produção real| FitLab (ajustado em produção real, 09/2026) |
| Moranga cabotiá refogada em cubos | Purês e legumes | Moranga cabotiá com casca | 1500 | 1,5 kg com casca → 1 kg refogada · FC 0,67 | Padrão (mesma base de rendimento do purê) |
| Purê de batata-doce | Purês e legumes | Batata-doce crua descascada | 1200 | 1,2 kg descascada → 1 kg de purê · FC 0,83 | FitLab |
| Batata-doce assada | Purês e legumes | Batata-doce crua inteira com casca | 1470 | 1470 g de batata-doce com casca por kg assada · perda de 32% · ajustado em 30/11/2026 (L7: faltaram 10 de 50 marmitas) | Aferido em produção real (30/11/2026), valor estimado a confirmar com pesagem |
| Purê de batata inglesa | Purês e legumes | Batata inglesa crua descascada | 732 | 732 g cru por kg pronto · aferido em produção real (30/12/2026): 30/12: 50 P13 pedidas, faltou purê para 5 (9,885 kg de batata renderam 13,5 kg). · antes: 659 g cru por kg pronto · aferido em produção real (18/12/2026): sexta (Duda DU4): sobraram ~800 g (1,68 kg de batata renderam 2,55 kg) · antes: 960 g cru por kg pronto · aferido em produção real (09/12/2026): 40 P13 planejadas: saíram 45, sem sobra de purê (rendeu 13,5 kg com 12,96 kg de batata). · antes: 1,2 kg descascada → 1 kg de batata cozida · FC 0,83 · AJUSTE 09/2026: quantidades reduzidas em 10% por sobra em produção real| FitLab (ajustado em produção real, 09/2026) |
| Purê de aipim (mandioca) | Purês e legumes | Mandioca limpa e congelada | 1000 | 1 kg limpa e congelada → 1 kg de purê · FC 1,00 | FitLab |
| Batata rústica assada | Purês e legumes | Batata inglesa crua com casca | 1400 | 1,4 kg crua com casca → 1 kg assada · FC 0,71 | FitLab |
| Batata sauté | Purês e legumes | Batata baby | 1350 | 1.350 g cru por kg pronto · aferido em produção real (21/12/2026): 40 P7: 3,3 kg de batata baby crua renderam ~3,1 kg (39 P7, ~1.060 g/kg); em 11/12 tinha dado 1.667. Meio-termo com folga escolhido pelo João · antes: 1.667 g cru por kg pronto · aferido em produção real (11/12/2026): 50 P7 planejadas: a batata sauté rendeu só para 36 (faltou para 14). 4,8 kg de batata baby renderam 2,88 kg. · antes: 1,2 kg de batata baby → 1 kg pronta · FC 0,83 · usada com casca, sem perda de descasque| FitLab |
| Cenoura grelhada em palito | Purês e legumes | Cenoura descascada | 1120 | 1,120 kg descascada → 1 kg grelhada · FC 0,89 | FitLab |
| Vagem cozida | Purês e legumes | Vagem crua | 1000 | 500 g crua → 500 g cozida · FC 1,00 | FitLab (tempo: padrão técnico) |
| Brócolis branqueado | Purês e legumes | Brócolis em floretes (já limpo) | 1040 | 1.040 g cru por kg pronto · aferido em produção real (09/12/2026): Quarta 09/12: 40 H1 + 46 P10 e sobraram 100 g (rendeu 3,54 kg com 3,68 kg de floretes). · antes: 1,15 kg de floretes limpos → 1 kg branqueado · FC 0,87 · do maço inteiro: 1,38 kg brutos (FCorr 1,20)| FitLab (fator de correção 1,20 informado pela operação) |
| Ervilha e milho (in natura congelados) | Purês e legumes | Ervilha / milho congelados | 1000 | 1 kg → 1 kg · FC 1,00 (usados como vêm da embalagem) | FitLab |
| Seleta de legumes | Purês e legumes | Mix de legumes | 1000 | Mistura proporcional: 250 g de cada componente por kg | FitLab |
| Repolho refogado | Purês e legumes | Repolho cru | 1400 | 1,4 kg cru → 1 kg refogado · FC 0,71 | FitLab |
| Couve refogada com farofa | Purês e legumes | Couve-manteiga crua em maço | 1023 | 1,3 kg de couve crua → 1 kg refogada · FC 0,77 · + 400 g de farofa por kg de couve refogada → produto final 1,4 kg · AJUSTE 10/2026: quantidades aumentadas em 10% (faltava em produção real) | FitLab (ajustado em produção real, 10/2026) |
| Pimentão e cebola grelhados | Purês e legumes | Pimentão e cebola crus limpos | 1250 | 1,25 kg limpos → 1 kg grelhados · FC 0,80 | Padrão (fator não informado — validar em bancada) |
| Molho bechamel (molho branco) | Molhos e bases | Leite integral | 944 | 944 g cru por kg pronto · aferido em produção real (09/12/2026): 46 P10 + 600 g de sobra (500 g + 100 g no fusilli) = 5,2 kg com 4,908 L de leite (folha impressa com o fator antigo). Confirma a redução de 07/12. · antes: Voltou a 1.000 ml/kg em 07/12/2026: sobraram 2,3 L em 50 L2 · antes: +22,7% por falta de molho para 10 L2 (13/10/2026)| FitLab (aferido em produção real, 10/2026) |
| Molho pesto | Molhos e bases | Manjericão fresco | 25 | 1 xícara de manjericão + 1/2 xícara de óleo + 5 dentes de alho ≈ 160 g de molho | FitLab |
| Molho de tomate natural (sugo) | Molhos e bases | Tomate maduro | 1400 | 1,4 kg de tomate maduro → 1 kg de molho · FC 0,71 | Padrão (base usada em várias marmitas — receita a validar) |
| Caldo de legumes caseiro | Molhos e bases | Aparas e legumes | 500 | ≈ 500 g de legumes para 1,2 L de água → ≈ 1 L de caldo | Padrão (base dos risotos — receita a validar) |
| Farofa da casa | Molhos e bases | Farinha de mandioca | 700 | 700 g de farinha de mandioca → 1 kg de farofa | Padrão (usada na couve — receita a validar) |
| Molho teriyaki | Molhos e bases | Açúcar mascavo | 270 | Molho novo 19/11/2026 (sem shoyu e sem mel), para 2,7 kg de frango | Padrão (receita proposta — a validar) |
| Iscas de carne aceboladas | Proteínas | Paleta bovina limpa | 1250 | 1,25 kg de paleta crua + 250 g de cebola → 1 kg pronto | Padrão (derivada das iscas da L2) |
| Iscas de frango aceboladas | Proteínas | Peito de frango cru | 1250 | 1,25 kg de peito cru + 250 g de cebola → 1 kg pronto | Padrão (ficha nova — a validar) |
| Picadinho de carne | Proteínas | Paleta bovina limpa | 1430 | 1,43 kg crua e limpa → 1 kg pronto · FC 0,70 | Padrão (mesmo fator das iscas de paleta) |
| Purê de mandioquinha (batata-baroa) | Purês e legumes | Mandioquinha crua descascada | 1200 | 1,2 kg descascada → 1 kg de purê · FC 0,83 | Padrão (ficha nova — a validar) |
| Iscas de carne ao molho de tomate | Proteínas | Paleta bovina limpa | 1144 | 800 g de iscas grelhadas + 200 g de molho sugo = 1 kg · paleta crua 1,144 kg (FC 0,70) | Padrão (derivada das iscas da L2 + molho sugo da casa) |
| Couve refogada (sem farofa) | Purês e legumes | Couve-manteiga crua | 1430 | 1,3 kg crua → 1 kg refogada · FC 0,77 · AJUSTE 10/2026: quantidades aumentadas em 10% (faltava em produção real) | FitLab (ajustado em produção real, 10/2026) |
| Aipim cozido em pedaços | Purês e legumes | Mandioca limpa congelada | 1000 | 1 kg limpa congelada → 1 kg cozida · FC 1,00 | Padrão (derivada da ficha do purê de aipim) |
| Caldo (creme) de moranga cabotiá | Purês e legumes | Moranga cabotiá com casca | 1303 | 1.303 g cru por kg pronto · aferido em produção real (11/12/2026): 30 C2 planejadas: com 7,78 kg de moranga + 2 kg de complemento (9,78 kg) saíram só 25 C2 (7,5 kg de caldo). O fator antigo pedia moranga de menos. · antes: 900 g com casca + 400 ml de água → 1 kg de creme (sem alho-poró) · AJUSTE 09/2026: quantidades reduzidas em 10% por sobra em produção real| FitLab (ajustado em produção real, 09/2026) |
| Caldo (creme) de batata inglesa | Purês e legumes | Batata inglesa crua descascada | 513 | 570 g descascada + 285 ml de água → 1 kg de creme (sem alho-poró) · AJUSTE 09/2026: quantidades reduzidas em 10% por sobra em produção real | FitLab (ajustado em produção real, 09/2026) |
| Tomate e cebola em rodelas | Purês e legumes | Tomate + cebola | 1000 | cru, sobre o filé · FC 1,00 | Padrão (gramagem arbitrada — a validar) |
| Iscas de carne para strogonoff | Proteínas | Paleta bovina limpa, em iscas | 1482 | 1.482 g cru por kg pronto · aferido em produção real (21/12/2026): 40 P7 + 20 M06: faltou para 9 M06 + 1 P7 (carne e molho acabaram juntos); 8,892 kg de paleta renderam ~6,0 kg · antes: 1,235 kg de paleta em iscas → 1 kg pronto · FC 0,81 · ajustado em 30/11/2026 (P7: sobraram 1 kg de carne)| Aferido em produção real (30/11/2026), valor estimado a confirmar com pesagem |
| Molho de strogonoff (carne) | Molhos e bases | Leite integral | 628 | 628 g cru por kg pronto · aferido em produção real (21/12/2026): 40 P7 + 20 M06: faltou junto com a carne; o João prefere sobrar molho a faltar, por isso +25% (o medido foi +16%) · antes: Molho do strogonoff de carne · 502 ml de leite por kg · ajustado em 30/11/2026 (P7: sobraram 1,4 kg de molho)| Aferido em produção real (30/11/2026), valor estimado a confirmar com pesagem |
| Penne cozido (L2) | Massas | Penne seco | 360 | 360 g de penne seco por kg · regra da L2: 1,8 kg de penne seco para 50 L2 (36 g por marmita, aferido em 07/12/2026), proporcional a qualquer quantidade · definido pela operação (11/2026) | FitLab (definido pela operação, 11/2026) |
| Abobrinha refogada | Purês e legumes | Abobrinha crua | 1250 | 1250 g de abobrinha crua por kg pronto · ficha criada em produção personalizada/semanal (11/2026) · estimado, ainda não aferido | FitLab (estimado, 11/2026) |
| Berinjela refogada | Purês e legumes | Berinjela crua | 1400 | 1400 g de berinjela crua por kg pronto · ficha criada em produção personalizada/semanal (11/2026) · estimado, ainda não aferido | FitLab (estimado, 11/2026) |
| Repolho roxo refogado | Purês e legumes | Repolho roxo cru | 1400 | 1400 g de repolho roxo cru por kg pronto · ficha criada em produção personalizada/semanal (11/2026) · estimado, ainda não aferido | FitLab (estimado, 11/2026) |
| Beterraba cozida em cubos | Purês e legumes | Beterraba crua com casca | 1250 | 1250 g de beterraba crua com casca por kg pronto · ficha criada em produção personalizada/semanal (11/2026) · estimado, ainda não aferido | FitLab (estimado, 11/2026) |
| Couve-flor branqueada | Purês e legumes | Couve-flor em floretes limpos | 1150 | 1150 g de couve-flor em floretes limpos por kg pronto · ficha criada em produção personalizada/semanal (11/2026) · estimado, ainda não aferido | FitLab (estimado, 11/2026) |
| Salmão grelhado | Proteínas | Filé de salmão cru | 1400 | 1400 g de filé de salmão cru por kg pronto · ficha criada em produção personalizada/semanal (11/2026) · estimado, ainda não aferido | FitLab (estimado, 11/2026) |
| Iscas de alcatra grelhadas | Proteínas | Alcatra limpa, em iscas | 1430 | 1430 g de alcatra limpa, em iscas por kg pronto · ficha criada em produção personalizada/semanal (11/2026) · estimado, ainda não aferido | FitLab (estimado, 11/2026) |
| Iscas de alcatra aceboladas | Proteínas | Alcatra limpa, em iscas | 1250 | 1250 g de alcatra limpa, em iscas por kg pronto · ficha criada em produção personalizada/semanal (11/2026) · estimado, ainda não aferido | FitLab (estimado, 11/2026) |
| Iscas de filé mignon grelhadas | Proteínas | Filé mignon limpo, em iscas | 1330 | 1330 g de filé mignon limpo, em iscas por kg pronto · ficha criada em produção personalizada/semanal (11/2026) · estimado, ainda não aferido | FitLab (estimado, 11/2026) |
| Lasanha de carne | Proteínas | Carne moída crua | 800 | 800 g de carne moída crua por kg pronto · ficha criada em produção personalizada/semanal (11/2026) · estimado, ainda não aferido | FitLab (estimado, 11/2026) |
| Paleta de porco ao molho | Proteínas | Paleta de porco | 1430 | 1430 g de paleta de porco por kg pronto · ficha criada em produção personalizada/semanal (11/2026) · estimado, ainda não aferido | FitLab (estimado, 11/2026) |
| Lombo suíno grelhado | Proteínas | Lombo suíno limpo | 1300 | 1300 g de lombo suíno limpo por kg pronto · ficha criada em produção personalizada/semanal (11/2026) · estimado, ainda não aferido | FitLab (estimado, 11/2026) |
| Frango ao molho de laranja | Proteínas | Filé de peito de frango cru | 1342 | 1.342 g cru por kg pronto · aferido em produção real (08/12/2026): 40 L9: rendeu só para 38 (foi o que travou a L9). · antes: 1275 g de filé de peito de frango cru por kg pronto · ficha criada em produção personalizada/semanal (11/2026) · estimado, ainda não aferido| FitLab (estimado, 11/2026) |
| Iscas de frango para strogonoff | Proteínas | Peito de frango cru | 1400 | 1400 g de peito de frango cru por kg pronto · ficha criada em produção personalizada/semanal (11/2026) · estimado, ainda não aferido | FitLab (estimado, 11/2026) |
| Polenta cremosa firme | Arroz e grãos | Fubá | 170 | 170 g de fubá por kg pronto · ficha criada em produção personalizada/semanal (11/2026) · estimado, ainda não aferido | FitLab (estimado, 11/2026) |
| Arroz integral cozido | Arroz e grãos | Arroz integral cru | 333 | 333 g de arroz integral cru por kg pronto · ficha criada em produção personalizada/semanal (11/2026) · estimado, ainda não aferido | FitLab (estimado, 11/2026) |
| Grão-de-bico cozido | Arroz e grãos | Grão-de-bico cru | 380 | 380 g de grão-de-bico cru por kg pronto · ficha criada em produção personalizada/semanal (11/2026) · estimado, ainda não aferido | FitLab (estimado, 11/2026) |
| Espaguete sem glúten cozido | Massas | Espaguete sem glúten seco | 420 | 420 g de espaguete sem glúten seco por kg pronto · ficha criada em produção personalizada/semanal (11/2026) · estimado, ainda não aferido | FitLab (estimado, 11/2026) |
| Massa de panqueca sem glúten | Massas | Farinha de arroz | 300 | 300 g de farinha de arroz por kg pronto · ficha criada em produção personalizada/semanal (11/2026) · estimado, ainda não aferido | FitLab (estimado, 11/2026) |
| Purê de aipim (SG/SL) | Purês e legumes | Mandioca limpa congelada | 1000 | 1000 g de mandioca limpa congelada por kg pronto · ficha criada em produção personalizada/semanal (11/2026) · estimado, ainda não aferido | FitLab (estimado, 11/2026) |
| Purê de batata (SG/SL) | Purês e legumes | Batata inglesa crua descascada | 1080 | 1080 g de batata inglesa crua descascada por kg pronto · ficha criada em produção personalizada/semanal (11/2026) · estimado, ainda não aferido | FitLab (estimado, 11/2026) |
| Purê de moranga cabotiá (SG/SL) | Purês e legumes | Moranga cabotiá com casca | 1133 | 1.133 g cru por kg pronto · aferido em produção real (08/12/2026): Mesmo ajuste do purê de moranga comum (L8 de 08/12). · antes: 1350 g de moranga cabotiá com casca por kg pronto · ficha criada em produção personalizada/semanal (11/2026) · estimado, ainda não aferido| FitLab (estimado, 11/2026) |
| Purê de batata-doce (SG/SL) | Purês e legumes | Batata-doce crua descascada | 1200 | 1200 g de batata-doce crua descascada por kg pronto · ficha criada em produção personalizada/semanal (11/2026) · estimado, ainda não aferido | FitLab (estimado, 11/2026) |
| Batata sauté (SG/SL) | Purês e legumes | Batata baby | 1350 | 1.350 g cru por kg pronto · aferido em produção real (21/12/2026): 40 P7: 3,3 kg de batata baby crua renderam ~3,1 kg (39 P7, ~1.060 g/kg); em 11/12 tinha dado 1.667. Meio-termo com folga escolhido pelo João · antes: 1.667 g cru por kg pronto · aferido em produção real (11/12/2026): Mesmo ajuste da batata sauté comum (P7 de 11/12). · antes: 1200 g de batata baby por kg pronto · ficha criada em produção personalizada/semanal (11/2026) · estimado, ainda não aferido| FitLab (estimado, 11/2026) |

---
## 5. Histórico de ajustes de fator

| Preparação | Quando | Antes | Depois | Motivo / medição | Fator atual |
|---|---|---|---|---|---|
| Frango desfiado ao molho | set/2026 | 1.400 g peito/kg | 1.078 g peito/kg (+231 g de molho) | Sobraram 3 kg. O molho passou a contar dentro do peso: 770 g de frango + 230 g de molho = 1 kg. | 1078 |
| Nhoque de batata-doce | set/2026 | — | 420 g batata-doce/kg | Lote para 35 rendeu 48; receita recalibrada para 1:1 de batata-doce e farinha. | 700 |
| Caldo (creme) de batata inglesa | set/2026 | — | 570 g batata/kg | Lote para 35 rendeu 43. | 513 |
| Purês e caldos (moranga, batata, caldos) | set/2026 | 100% | 90% (−10%) | Estavam sobrando. Tudo reduzido em 10%, inclusive manteiga, creme de leite, sal e água. | — |
| Carne moída ao molho de tomate | set/2026 | 1.300 g carne/kg | 1.170 g carne/kg (−10%) | Sobrava carne. Reduzida só a carne; molho, cebola e temperos mantidos. | 1170 |
| Penne cozido | set/2026 | 450 g seco/kg | 685 g seco/kg | Lote para 35 L2 deu massa para 23. Depois revertido: o problema parecia ser porcionamento. | 451 |
| Lentilha cozida | out/2026 | 415 g crua/kg | 268 g crua/kg | 1,743 kg crus renderam 6,5 kg. | 268 |
| Carne de panela desfiada (paleta) | 16/12/2026 | 1500 g cru/kg | 776 g cru/kg (-48%) | Terça 15/12: 9 kg de paleta renderam 55 L4 (6,6 kg) + 5 kg de sobra = 11,6 kg (medido: 776 g/kg; adotado 800 com pequena folga). A carne perde pouco porque o molho de cozimento fica na carne. Segunda também sobrou (Laura D2). | 800 |
| Batata sauté | 11/12/2026 | 1200 g cru/kg | 1667 g cru/kg (+39%) | 50 P7 planejadas: a batata sauté rendeu só para 36 (faltou para 14). 4,8 kg de batata baby renderam 2,88 kg. | 1667 |
| Batata sauté (SG/SL) | 11/12/2026 | 1200 g cru/kg | 1667 g cru/kg (+39%) | Mesmo ajuste da batata sauté comum (P7 de 11/12). | 1667 |
| Caldo (creme) de moranga cabotiá | 11/12/2026 | 810 g cru/kg | 1303 g cru/kg (+61%) | 30 C2 planejadas: com 7,78 kg de moranga + 2 kg de complemento (9,78 kg) saíram só 25 C2 (7,5 kg de caldo). O fator antigo pedia moranga de menos. | 1303 |
| Massa de panqueca (com água) | 10/12/2026 | 300 g farinha/kg | 625 g farinha/kg | Receita real da casa: 80 massas = 2 kg de farinha + 8 ovos + 3 L de água (25 g de farinha, 37,5 ml de água e 0,1 ovo por massa de ~40 g). | 625 |
| Iscas de paleta grelhadas | 09/12/2026 | 1430 g cru/kg | 1138 g cru/kg (-20%) | 46 P10 + 510 g de sobra (400 g de isca + 100 g de cebola) = 6,03 kg com 6,864 kg de paleta (cru usado = o da folha, confirmado pelo João). | 1138 |
| Iscas de paleta grelhadas com caldo (P10) | 18/12/2026 | (ficha única 1373) | 1138 g cru/kg | Ficha separada: P10 mantém o caldo na carne e volta ao fator medido em 09/12. L5 e P1 seguem 1373. | 1138 |
| Purê de batata inglesa | 30/12/2026 | 659 g cru/kg | 732 g cru/kg (+11%) | 50 P13 pedidas: faltou purê para 5 (9,885 kg de batata renderam 13,5 kg). | 732 |
| Frango teriyaki | 30/12/2026 | 1403 g cru/kg | 1169 g cru/kg (-17%) | Cafeteria Moca: 7,015 kg de filé renderam ~6 kg; pedido 5 kg, sobrou 1 kg. | 1169 |
| Frango grelhado em cubos (com salmoura) | 30/12/2026 | 1875 g cru/kg | 1563 g cru/kg (-17%) | Cafeteria Moca: 9,375 kg de filé renderam ~6 kg; pedido 5 kg, sobrou 1 kg. | 1563 |
| Frango desfiado ao molho | 30/12/2026 | 1078 g peito/kg (+231 g de molho) | 735 g peito/kg (+158 g de molho) (-32%) | 50 P13 pedidas: saíram 45 e sobraram ~3,4 kg de frango com molho (8,8 kg de mistura com 6,468 kg de peito). Frango e molho reduzidos juntos (opção B do João). | 735 |
| Fusilli cozido | 09/12/2026 | 391 g cru/kg | 310 g cru/kg (-21%) | 40 P10 planejadas: saíram 46 e sobraram 700 g de fusilli (rendeu 8,06 kg com 2,502 kg seco). Conferir a porção de 160 g. | 310 |
| Brócolis branqueado | 09/12/2026 | 1150 g cru/kg | 1040 g cru/kg (-10%) | Quarta 09/12: 40 H1 + 46 P10 e sobraram 100 g (rendeu 3,54 kg com 3,68 kg de floretes). | 1040 |
| Purê de batata inglesa | 09/12/2026 | 1080 g cru/kg | 960 g cru/kg (-11%) | 40 P13 planejadas: saíram 45, sem sobra de purê (rendeu 13,5 kg com 12,96 kg de batata). | 960 |
| Molho bechamel (molho branco) | 09/12/2026 | 1000 g cru/kg | 944 g cru/kg (-6%) | 46 P10 + 600 g de sobra (500 g + 100 g no fusilli) = 5,2 kg com 4,908 L de leite (folha impressa com o fator antigo). Confirma a redução de 07/12. | 944 |
| Purê de moranga cabotiá | 08/12/2026 | 1350 g cru/kg | 1133 g cru/kg (-16%) | 40 L8: saíram 36 e sobrou 1,4 kg (rendeu 5,72 kg com 6,48 kg de moranga). | 1133 |
| Purê de moranga cabotiá (SG/SL) | 08/12/2026 | 1350 g cru/kg | 1133 g cru/kg (-16%) | Mesmo ajuste do purê de moranga comum (L8 de 08/12). | 1133 |
| Frango teriyaki | 08/12/2026 | 1350 g cru/kg | 1403 g cru/kg (+4%) | 40 L8: rendeu 4,62 kg (36 L8 + 300 g de sobra); para 40 faltariam 180 g. | 1403 |
| Arroz integral à primavera | 08/12/2026 | 337 g cru/kg | 374 g cru/kg (+11%) | 40 L8: rendeu só para 36 (foi o que travou a L8). | 374 |
| Arroz branco soltinho (método massa) | 08/12/2026 | 390 g cru/kg | 374 g cru/kg (-4%) | 40 L9: saíram 38 e sobraram 450 g (rendeu 5,01 kg). | 374 |
| Frango ao molho de laranja | 08/12/2026 | 1275 g cru/kg | 1342 g cru/kg (+5%) | 40 L9: rendeu só para 38 (foi o que travou a L9). | 1342 |
| Lentilha cozida | 08/12/2026 | 268 g cru/kg | 224 g cru/kg (-16%) | 40 L9: saíram 38 e sobrou 1,17 kg (rendeu 5,73 kg). Rendimento alto (4,5×): conferir a porção de 120 g. | 224 |
| Feijão preto caseiro | 08/12/2026 | 412.5 g cru/kg | 314 g cru/kg (-24%) | 40 L7: saíram 40 e sobrou 1,5 kg (rendeu 6,3 kg). Substitui a suposição de +25% de 30/11. | 314 |
| Penne cozido (L2) | 07/12/2026 | 250 g seco/kg | 360 g seco/kg (+44%) | 50 L2 precisaram de 1,8 kg de penne cru (36 g por marmita). | 360 |
| Feijão carioca caseiro | 07/12/2026 | 330 g cru/kg | 233 g cru/kg (−29%) | 60 P14: 2,376 kg crus e sobraram 3 kg prontos (rendeu 10,2 kg). Confirmar a porção. | 233 |
| Molho bechamel (molho branco) | 07/12/2026 | 1.227 ml leite/kg | 1.000 ml leite/kg (−18,5%) | 50 L2: sobraram 2,3 L. A conta direta (740) é fisicamente impossível; provável porção menor que 70 g. Voltou ao valor de antes de out/2026. | 1000 |
| Penne cozido | out/2026 | 685 g seco/kg | 451 g seco/kg | Lote de 3,97 kg secos rendeu 8,8 kg para 50 L2 e sobraram 3 kg. Voltou ao padrão de massa. | 451 |
| Molho bechamel (molho branco) | out/2026 | 1.000 ml leite/kg | 1.227 ml leite/kg (+22,7%) | Faltou molho para 10 das 50 L2. Todos os ingredientes proporcionais. | 1000 |
| Risoto de alho-poró | out/2026 | 300 g arbóreo/kg | 240 g arbóreo/kg | Lote para 40 L4 rendeu 50. | 240 |
| Arroz integral à primavera | out/2026 | 250 g arroz/kg | 337 g arroz/kg (+34,6%) | Lote para 35 L5 rendeu 26. Legumes proporcionais. | 337 |
| Couve refogada com e sem farofa | out/2026 | 930 g / 1.300 g couve/kg | 1.023 g / 1.430 g couve/kg (+10%) | Pedido da operação: subir 10% sempre que houver couve. | — |
| Sobrecoxa assada na air fryer (galeto) | out/2026 | 1.500 g/kg | 2.000 g/kg | Lote para 40 L1 faltou para 10. Perda de 50% é alta: conferir tempo de forno e porção. | 2000 |
| Pappardelle cozido | out/2026 | 450 g seco/kg | 900 g seco/kg | Lote para 40 H3 rendeu 20. Suspeito: massa seca não rende só 1,1×; provável porcionamento. | 900 |
| Frango crocante em cubos (empanado) | out/2026 | 1.300 g peito/kg | 1.733 g peito/kg | Lote para 40 H3 rendeu 30. | 1733 |
| Filé de frango à parmegiana (bife empanado) | out/2026 | 1.300 g peito/kg | 1.677 g peito/kg | Lote para 40 H5 rendeu 31. | 1677 |
| Fusilli cozido | out/2026 | 450 g seco/kg | 391 g seco/kg | Lote para 40 P10 rendeu 46. | 391 |
| Risoto de moranga cabotiá | out/2026 | 350 g arbóreo/kg | 255 g arbóreo/kg (−27,3%) | Lote para 40 H6 rendeu 55. | 255 |
| Batata-doce assada | nov/2026 | 1.500 g/kg | 2.727 g/kg | Lote para 40 P4 rendeu 22. | 1176 |
| Batata-doce assada | nov/2026 | 2.727 g/kg | 1.176 g/kg | Definido pela operação: a batata-doce perde só 15%. Desfaz o ajuste anterior. | 1176 |
| Strogonoff de frango | nov/2026 | 1.330 g peito/kg | 764 g peito/kg | Proporção travada em 120 g de carne : 100 g de molho (54,5% / 45,5%). | 764 |
| Strogonoff de carne | nov/2026 | 570 g paleta/kg | 780 g paleta/kg | Mesma proporção de 120 g de carne : 100 g de molho. | 780 |
| Penne cozido (L2) — regra própria da L2 | nov/2026 | 451 g seco/kg | 250 g seco/kg | 1 kg de penne seco para 40 L2 (25 g por marmita), proporcional. Pendente: conferir a porção real. | 250 |
| Nhoque de batata-doce | nov/2026 | 420 g batata-doce/kg | 700 g batata-doce/kg (+66,7%) | Lote para 40 H1 rendeu 24. | 700 |
| Regra: todo ajuste de fator entra aqui (data, antes, depois, motivo) no mesmo momento em que muda a ficha, a planilha e o sistema. Datas aproximadas ao mês. |  |  |  |  |  |
| Penne cozido (L2) — manjericão | nov/2026 | sem manjericão | 20 g manjericão/kg (≈2 g por L2) | L2 passa a levar manjericão misturado ao penne e ao molho branco. Quantidade provisória, a confirmar. | 250 |
| Frango ao molho de laranja — linhaça | nov/2026 | sem linhaça | 16,7 g linhaça dourada/kg (≈2 g por L9) | L9 passa a levar linhaça dourada junto ao frango. Quantidade provisória (igual à da L3), a confirmar. | 1275 |
| Frango teriyaki — molho novo | nov/2026 | shoyu 90 ml + mascavo 55 g + mel 18 g + água 45 ml por kg | mascavo 100 g + vinagre 100 ml + água 200 ml por kg (sem shoyu e sem mel) | Receita mudou em 19/11/2026. Mantidos alho, azeite, gengibre, amido e gergelim. Rendimento do frango a aferir na produção; rótulo deixa de ter soja e glúten pelo shoyu (conferir demais ingredientes). | 1350 |
| Frango grelhado em cubos (com salmoura) | 30/11/2026 | 1.500 g cru/kg | 1.875 g cru/kg | L7: pedidas 50, montadas 40 (faltou frango). Assumido faltante de 20%; confirmar pesando o lote. |  |
| Feijão preto caseiro | 30/11/2026 | 330 g cru/kg | 412,5 g cru/kg | L7: pedidas 50, montadas 40 (faltou feijão). Assumido faltante de 20%; confirmar pesando o lote. |  |
| Batata-doce assada | 30/11/2026 | 1.176 g cru/kg | 1.470 g cru/kg | L7: pedidas 50, montadas 40 (faltou batata-doce). Assumido faltante de 20%; confirmar pesando o lote. |  |
| Iscas de carne para strogonoff | 30/11/2026 | 1.430 g cru/kg | 1.235 g cru/kg | P7 de 23/11: sobrou 1 kg de carne pronta sobre 6,33 kg planejados. |  |
| Molho de strogonoff (carne) | 30/11/2026 | 667 ml leite/kg | 502 ml leite/kg | P7 de 23/11: sobraram 1,4 kg de molho sobre 4,27 kg planejados. |  |
| Strogonoff de carne | 30/11/2026 | 780 g cru/kg | 674 g cru/kg | Mesmo ajuste da carne e do molho do P7, aplicado à ficha combinada (almoço). |  |
| Penne cozido | 30/11/2026 | 451 g seco/kg | 347 g seco/kg | P2: planejado para 50 marmitas, rendeu para 65 (+30%). A regra própria da L2 (250 g/kg) não muda. |  |

---
## 6. Ficha técnica completa (rev. 29)

Quantidades por 1 kg de preparação pronta (a ficha original traz também 2 kg e 3 kg: multiplicar). Fator em g de cru por kg pronto.


### Proteínas

#### Almôndegas assadas

**Fator: 1.300 g de carne moída crua por 1 kg pronto · 1 kg cru rende 0.77 kg · perde 23%**

| Ingrediente | 1 kg pronto |
|---|---|
| Carne moída | 1,300 kg |
| Cebola média ralada | 100 g |
| Alho bem amassado (3 dentes) | 9g |
| Ovos inteiros | 2 un |
| Farelo de aveia ou farinha de rosca (1/2 xícara) | 60 g |
| Sal | 16 g |
| Pimenta-do-reino | 2g |
| Cheiro-verde picado | 15 g |
| Azeite para untar a assadeira | 15 ml |

**Tempos:** Forno: 200–220 °C por 10–12 minutos

1. Misturar a carne moída com a cebola ralada, o alho, os ovos, o farelo de aveia ou farinha de rosca, sal, pimenta e cheiro-verde. A cebola ralada solta água e ajuda a manter a carne úmida; os ovos dão liga e retêm umidade no congelador; o farelo prende os sucos da carne.
2. Modelar: fazer bolinhas do tamanho de uma bola de golfe, de 40 a 50 g cada. A receita rende por volta de 20 a 25 almôndegas por quilo de carne crua.
3. Aquecer o forno: ligar em temperatura alta (200 °C a 220 °C). O forno precisa estar bem quente para selar a carne rápido.
4. Untar a assadeira com um fio de azeite ou usar papel-manteiga.
5. Tempo reduzido: arrumar as bolinhas sem encostar umas nas outras e assar por apenas 10 a 12 minutos.
6. O ponto: retirar do forno assim que dourarem por fora. Elas ainda estarão levemente úmidas por dentro.

**Observações:** Não deixar passar do ponto. Almôndega totalmente assada resseca no freezer — ela termina de cozinhar no reaquecimento. Padronizar o peso em 40–50 g garante cocção uniforme e porcionamento previsível (2 a 3 unidades por marmita). Forno frio não sela. Esperar a temperatura estabilizar antes de enfornar.

#### Carne de panela desfiada (paleta)

**Fator: 776 g de paleta bovina crua por 1 kg pronto · 1 kg cru rende 1.29 kg**

| Ingrediente | 1 kg pronto |
|---|---|
| Paleta bovina em cubos grandes | 0,776 kg |
| Cebola picada (2 unidades) | 104 g |
| Alho amassado (8 dentes) | 12,4 g |
| Páprica | 7,8 g |
| Sal | 10,4 g |
| Extrato de tomate | 31 g |
| Água quente | 207 ml |
| Óleo para selar | 10,4 ml |

**Tempos:** Selagem: 2 etapas, fogo alto Panela de pressão: 40–45 minutos após pegar pressão Redução do molho: até reduzir pela metade

1. Selagem (muito importante): temperar os cubos de carne. Aquecer a panela de pressão com um fio de óleo em fogo alto e dourar a carne em duas etapas — colocando tudo junto ela solta água e não sela. Retirar a carne dourada e reservar.
2. Base de sabor: na mesma panela, aproveitando o fundinho queimado da carne, abaixar o fogo e refogar a cebola e o alho até dourarem. Adicionar a páprica e o extrato de tomate, mexendo por 1 minuto.
3. Cozimento na pressão: devolver a carne à panela e despejar os 400 ml de água quente, sem cobrir totalmente a carne. Tampar e, quando começar a chiar, abaixar o fogo e contar 40 a 45 minutos.
4. Desfiamento: desligar o fogo e deixar a pressão sair sozinha. Abrir a panela — a carne deve estar desmanchando. Retirar os pedaços e desfiar em uma bacia.
5. Redução do molho: ligar o fogo médio e deixar o líquido restante ferver destampado até reduzir pela metade e virar um molho encorpado.
6. Finalização: misturar a carne desfiada de volta a esse molho. Cada fibra precisa ficar envolta no caldo — é isso que mantém a carne suculenta depois de congelada.

**Observações:** Paleta inteira , pedida separada das iscas ao fornecedor. Sem selagem não há sabor. A crosta escura no fundo da panela é a base de todo o molho. Não cobrir a carne de água. Água demais dilui o molho e obriga a uma redução longa demais. Nunca congelar a carne desfiada seca. Carne sem molho vira palha no reaquecimento. Deixar a pressão sair sozinha. Abrir com jato de água resseca a fibra bruscamente.

**Histórico de ajustes:**
- 16/12/2026: 800 → 776 g/kg (-3%) · Ajuste fino a pedido do João: usar o valor medido em 15/12 (776 g/kg), sem folga. Todos os ingredientes proporcionais.
- 16/12/2026: 1.500 → 800 g/kg (-47%) · Terça 15/12: 9 kg de paleta renderam 55 L4 (6,6 kg) + 5 kg de sobra = 11,6 kg (medido: 776 g/kg; adotado 800 com pequena folga). A carne perde pouco porque o molho de cozimento fica na carne. Segunda também sobrou (Laura D2). Todos os ingredientes proporcionais.

#### Carne moída ao molho de tomate

**Fator: 1.045 g de carne moída crua por 1 kg pronto · 1 kg cru rende 0.96 kg**

| Ingrediente | 1 kg pronto |
|---|---|
| Carne moída crua | 1,045 kg |
| Cebola picada | 89,3 g |
| Alho amassado | 13,4 g |
| Páprica | 10,7 g |
| Sal | 14,3 g |
| Pimenta-do-reino | 1,8 g |
| Azeite | 13,4 ml |
| Molho de tomate natural (ver ficha de molho sugo) | 400 g |

**Tempos:** Selagem: até toda a carne mudar de cor Refogado dos temperos: 2 minutos Apuro com molho: 5–7 minutos em fogo mínimo, tampado

1. Aquecer uma panela grande com o azeite em fogo bem alto. A panela precisa estar bem quente para selar a carne rapidamente e não deixar que ela solte toda a água de uma vez — o que a deixaria seca e borrachuda.
2. Adicionar a carne moída crua. Não colocar sal ainda — o sal desidrata a carne e faz com que ela junte água.
3. Mexer e separar os pedaços com colher de pau ou batedor de arame até que toda a carne mude de cor, de vermelha para marrom.
4. Assim que a carne estiver soltinha, abrir um espaço no meio da panela e adicionar cebola, alho e páprica. Refogar ali no centro por 2 minutos e depois misturar tudo à carne.
5. Só agora adicionar sal e pimenta-do-reino. Mexer bem por mais 3 minutos até os temperos pegarem na carne.
6. Despejar o molho de tomate natural reservado direto na panela. Misturar bem, abaixar o fogo ao mínimo e tampar.
7. Deixar apurar por apenas 5 a 7 minutos, para a carne absorver o sabor do tomate sem secar.
8. Desligar. A consistência final deve ser de carne bem molhada, envolta em molho espesso e aveludado.

**Observações:** Divisão na folha de produção: 60% carne · 40% molho de tomate Ajuste de 09/2026: carne crua reduzida em 10% (1,17 kg por kg pronto). Molho e temperos mantidos. Sal só depois da selagem. Essa é a diferença entre carne suculenta e carne borrachuda. Panela fria = carne cozida na própria água. Esperar a panela esquentar de verdade antes de jogar a carne. Apuro curto, de 5 a 7 minutos. Molho reduzido demais racha e separa a água no descongelamento. A carne tem que sair molhada. Ela seca no freezer.

**Histórico de ajustes:**
- 18/12/2026: 1.170 → 1.045 g/kg (-11%) · sexta (40 P15 + Duda DU1): sobraram ~700 g (6,833 kg de carne crua renderam 6,54 kg com molho) Todos os ingredientes proporcionais.
- set/2026: 1.300 g carne/kg → 1.170 g carne/kg (−10%) · Sobrava carne. Reduzida só a carne; molho, cebola e temperos mantidos.

#### Carne moída light ao molho

**Fator: 1.300 g de patinho ou coxão-mole moído (magro) por 1 kg pronto · 1 kg cru rende 0.77 kg · perde 23%**

| Ingrediente | 1 kg pronto |
|---|---|
| Patinho ou coxão-mole moído, magro | 1,300 kg |
| Cebola picada | 100 g |
| Alho amassado | 15 g |
| Páprica | 12 g |
| Sal | 15 g |
| Pimenta-do-reino | 2g |
| Azeite (reduzido) | 8 ml |
| Molho de tomate natural | 350 g |
| Salsinha picada | 10 g |

**Tempos:** Selagem: até mudar de cor Apuro com molho: 5–7 minutos tampado

1. Mesmo processo da carne moída tradicional, com corte magro e menos gordura de fritura.
2. Aquecer muito bem a panela com pouquíssimo azeite e selar a carne sem sal até mudar de cor por completo.
3. Abrir espaço no centro, refogar cebola, alho e páprica por 2 minutos e misturar.
4. Temperar com sal e pimenta e refogar mais 3 minutos.
5. Acrescentar o molho de tomate natural, tampar e apurar em fogo mínimo por 5 a 7 minutos.
6. Finalizar com salsinha fora do fogo.

**Observações:** Divisão na folha de produção: 65% carne · 35% molho de tomate Carne magra tem margem de erro menor. Sem a gordura para proteger a fibra, 2 minutos a mais de fogo já ressecam o lote. Compensar a gordura com umidade de molho , não com óleo: um pouco mais de molho de tomate mantém a suculência sem subir a caloria. Esta é uma adaptação técnica da carne moída da L8 para posicionamento light — validar o corte e o percentual de gordura com o fornecedor.

#### Filé de frango à parmegiana (bife empanado)

**Fator: 1.677 g de filé de peito de frango cru por 1 kg pronto · 1 kg cru rende 0.60 kg · perde 40%**

| Ingrediente | 1 kg pronto |
|---|---|
| Filé de peito de frango cortado em bifes | 1,677 kg |
| Alho triturado | 25,8 g |
| Sal | 21,9 g |
| Páprica | 16,8 g |
| Vinagre (15 ml por kg de frango cru) | 25,8 ml |
| Ovos inteiros batidos | 5.161 un |
| Farinha panko | 451,6 g |
| Óleo para fritura | 2,581 L |

**Tempos:** Marinada: mínimo 2 horas Fritura: 170–180 °C até dourar

1. Cortar o peito de frango em bifes de espessura uniforme (2 a 2,5 cm), abrindo os mais grossos.
2. Temperar com alho, sal, páprica e vinagre (15 ml por quilo de frango cru) e marinar por no mínimo 2 horas.
3. Passar pelo ovo batido e depois pela farinha panko, pressionando bem em toda a superfície do bife.
4. Fritar sempre em temperatura ambiente, nunca congelado, até dourar por igual.
5. Escorrer em grade e esfriar completamente antes de montar.

**Observações:** Bife de espessura desigual frita desigual. Padronizar a espessura é o que garante o mesmo ponto no lote inteiro. Molho e queijo, quando houver, vão sobre o bife só na montagem final , nunca antes do resfriamento — senão o empanado encharca. Não empilhar bifes quentes. O vapor entre as peças descola o panko. Registro: 1677 g cru por kg pronto · rende 0.60 kg por kg cru · aferido em produção real: 40 H5 pedidas, rendeu para 31 (semana 27/10/2026)

**Histórico de ajustes:**
- out/2026: 1.300 g peito/kg → 1.677 g peito/kg · Lote para 40 H5 rendeu 31.

#### Frango ao molho de laranja

**Fator: 1.342 g de filé de peito de frango cru por 1 kg pronto · 1 kg cru rende 0.75 kg**

| Ingrediente | 1 kg pronto |
|---|---|
| Filé de peito de frango em cubos | 1,342 kg |
| Alho amassado | 15,8 g |
| Sal | 14,7 g |
| Azeite | 21,1 ml |
| Suco de laranja | 316 ml |
| Mel | 26,3 g |
| Shoyu | 15,8 ml |
| Amido de milho | 7,4 g |
| Gengibre ralado | 4,2 g |
| Linhaça dourada (misturar junto ao frango, L9) | 17,6 g |

**Tempos:** Grelha 4–5 min · molho 3–4 min

1. Salmoura, escorrer bem e temperar com alho, sal e azeite.
2. Grelhar em fogo alto, em levas, até dourar.
3. Molho: reduzir suco de laranja, mel, shoyu e gengibre 3 a 4 minutos; engrossar com amido dissolvido em água fria.
4. Envolver o frango no molho fora do fogo.
5. Misturar a linhaça dourada ao frango (L9: 2 g por marmita, quantidade provisória).

**Observações:** O molho caramela e endurece ao gelar: tirar do fogo antes do ponto. Ficha ainda não validada em bancada. Registro: 1275 g de filé de peito de frango cru por kg pronto + 16,7 g de linhaça dourada por kg (L9) · estimado, ainda não aferido

**Histórico de ajustes:**
- 08/12/2026: 1.275 → 1.342 g/kg (+5%) · 40 L9: rendeu só para 38 (foi o que travou a L9). Todos os ingredientes proporcionais.
- 19/11/2026: L9 passa a levar linhaça dourada junto ao frango. Escrever na folha de produção.

#### Frango crocante em cubos (empanado)

**Fator: 1.733 g de filé de peito de frango cru por 1 kg pronto · 1 kg cru rende 0.58 kg · perde 42%**

| Ingrediente | 1 kg pronto |
|---|---|
| Filé de peito de frango em cubos de ≈ 6 × 6 cm | 1,733 kg |
| Alho triturado | 26,7 g |
| Sal | 22,7 g |
| Páprica | 17,3 g |
| Vinagre (15 ml por kg de frango cru) | 26,7 ml |
| Ovos inteiros batidos (clara e gema juntas) | 5.333 un |
| Farinha panko | 426,7 g |
| Óleo para fritura | 2,667 L |

**Tempos:** Marinada: mínimo 2 horas Fritura: 170–180 °C até dourar (≈ 4–5 min)

1. Cortar o filé de peito em cubos de aproximadamente 6 × 6 cm.
2. Temperar com alho, sal, páprica e vinagre, na proporção de 15 ml (1 colher de sopa) de vinagre para cada quilo de frango cortado.
3. Deixar marinando por no mínimo 2 horas.
4. Passar os cubos pelo ovo batido (clara e gema juntas) e em seguida na farinha panko, pressionando para fixar.
5. Fritar em temperatura ambiente — nunca com nenhuma parte congelada — até atingir um dourado uniforme.
6. Escorrer sobre grade (não sobre papel, que amolece a crosta) e esfriar antes de porcionar.

**Observações:** Nunca fritar com o frango parcial ou totalmente congelado. A água interna vira vapor, estoura a crosta e o empanado descola. Marinada mínima de 2 horas — abaixo disso o tempero fica só na superfície. Escorrer em grade, nunca em papel-toalha dentro de recipiente fechado. Vapor preso destrói a crocância. Esfriar completamente antes de embalar. Empanado embalado morno amolece de forma irreversível. Registro: 1733 g cru por kg pronto · rende 0.58 kg por kg cru · aferido em produção real: 40 H3 pedidas, rendeu para 30 (semana 27/10/2026)

**Histórico de ajustes:**
- out/2026: 1.300 g peito/kg → 1.733 g peito/kg · Lote para 40 H3 rendeu 30.

#### Frango desfiado ao molho

**Fator: 735 g de peito de frango cru por 1 kg pronto · 1 kg cru rende 1.36 kg**

| Ingrediente | 1 kg pronto |
|---|---|
| Peito de frango em cubos grandes e uniformes | 0,735 kg |
| Água para cobrir | 0,627 L |
| Sal para o cozimento | 9,5 g |
| Azeite | 10,2 ml |
| Cebola picada | 42,3 g |
| Alho amassado | 6,1 g |
| Molho de tomate natural (ver ficha de molho sugo) | 158 g |

**Tempos:** Panela de pressão: 15–20 minutos após pegar pressão Refogado final: 3–4 minutos

1. Cortar os filés de peito em cubos grandes e uniformes — isso ajuda a cozinhar por igual e facilita o desfiamento.
2. Colocar o frango na panela de pressão, cobrir com água e adicionar o sal. Levar ao fogo alto e, assim que pegar pressão, abaixar o fogo e contar 15 a 20 minutos.
3. O truque: abrir a panela, retirar quase todo o caldo e guardá-lo em uma caneca (será usado depois). Deixar apenas um fundinho de caldo com o frango.
4. Desfiar à mão ou com desfiador. Nunca usar o mixer.
5. Em outra panela grande, aquecer o azeite e refogar a cebola e o alho até começarem a dourar.
6. Adicionar o molho de tomate natural e mexer por 1 minuto em fogo baixo, para fritar os temperos e liberar os aromas.
7. Despejar o frango desfiado nessa panela e misturar muito bem para pegar a cor e o sabor do refogado. Usar o caldo reservado para acertar a umidade.

**Observações:** Divisão na folha de produção: 77% frango · 23% molho de tomate (1 kg de frango : 300 g de molho) Rendimento corrigido em 09/2026: 1 kg pronto = 770 g de frango + 230 g de molho. A proporção da casa é 1 kg de frango para 300 g de molho. A proporção da casa é 1 kg de frango desfiado para 300 g de molho de tomate. O peso da ficha é do produto FINAL, já com molho — é esse o peso que vai para a balança de porcionamento. Nunca desfiar frango no mixer. O mixer transforma a fibra em pasta e a textura não volta no reaquecimento. Guardar o caldo do cozimento. É ele que devolve umidade ao frango no final e evita que o produto congele seco. Cubos grandes e uniformes cozinham por igual; pedaços pequenos ressecam antes de os grandes ficarem prontos.

**Histórico de ajustes:**
- 30/12/2026: 1.078 → 735 g/kg (-32%) · 50 P13 pedidas: saíram 45 e sobraram ~3,4 kg de frango desfiado com molho (8,8 kg de mistura com 6,468 kg de peito). Frango e molho reduzidos juntos. Todos os ingredientes proporcionais.
- set/2026: 1.400 g peito/kg → 1.078 g peito/kg (+231 g de molho) · Sobraram 3 kg. O molho passou a contar dentro do peso: 770 g de frango + 230 g de molho = 1 kg.

#### Frango grelhado em cubos (com salmoura)

**Fator: 1.563 g de filé de peito de frango cru por 1 kg pronto · 1 kg cru rende 0.64 kg**

| Ingrediente | 1 kg pronto |
|---|---|
| Filé de peito de frango em cubos | 1,563 kg |
| SALMOURA — Água em temperatura ambiente ou fria | 1,567 L |
| SALMOURA — Sal refinado | 46,8 g |
| SALMOURA — Açúcar | 22,9 g |
| Páprica | 15,7 g |
| Alho triturado | 22,9 g |
| Vinagre | 22,9 ml |
| Azeite para a marinada | 31,3 ml |

**Tempos:** Salmoura: 20–30 minutos Marinada: 15 minutos Grelha: 3–4 min do primeiro lado + 2–3 min do segundo Descanso: 5 minutos

1. Salmoura (técnica antiborrachudo): dissolver 2 colheres de sopa rasas de sal (30 g) e 1 colher de sopa rasa de açúcar (15 g) em 1 litro de água para cada quilo de frango. O açúcar não adoça — ele serve para ajudar a dourar a bordinha na frigideira.
2. Deixar o frango na salmoura, escorrer muito bem e só então temperar.
3. Marinada: misturar o frango com páprica, alho, vinagre e azeite. Deixar descansar por 15 minutos.
4. Fogo alto: aquecer bem uma frigideira antiaderente de fundo grosso. Não precisa colocar mais óleo se já usou azeite na marinada.
5. O tempo: grelhar por 3 a 4 minutos do primeiro lado sem mexer, para criar crosta dourada. Virar e grelhar por mais 2 a 3 minutos.
6. O descanso (crucial para suculência): retirar da frigideira e deixar descansando antes de porcionar.

**Observações:** Na P8 vira frango cremoso: 120 g de iscas de frango grelhado + 40 g de molho branco, porcionados juntos. A salmoura é o que impede o frango de ficar borrachudo depois de congelado. Não pular esta etapa. Escorrer muito bem depois da salmoura , senão o frango cozinha na própria água em vez de grelhar. Não mexer nos primeiros 3–4 minutos. Mexer impede a formação da crosta. Descanso obrigatório antes de porcionar. Cortar/porcionar na hora faz perder todo o suco. Registro: 1875 g de filé de peito de frango cru por kg grelhado · ajustado em 30/11/2026 pela L7 (estimado, confirmar pesando)

**Histórico de ajustes:**
- 30/12/2026: 1.875 → 1.563 g/kg (-17%) · 30/12 (Cafeteria Moca): 9,375 kg de filé renderam ~6 kg; pedido era 5 kg, sobrou 1 kg. Todos os ingredientes proporcionais.
- 30/11/2026: fator +25% · L7 de 30/11: pedidas 50, montadas 40 (faltou frango grelhado). Receita proporcional a 1,875 kg de filé por kg pronto. Assumido faltante de 20%;
- confirmar pesando o lote.

#### Frango teriyaki

**Fator: 1.169 g de filé de peito de frango cru por 1 kg pronto · 1 kg cru rende 0.86 kg**

| Ingrediente | 1 kg pronto |
|---|---|
| Filé de peito de frango em cubos | 1,169 kg |
| SALMOURA — Água | 1,169 L |
| SALMOURA — Sal refinado | 34,7 g |
| SALMOURA — Açúcar | 17,3 g |
| Alho triturado | 17,3 g |
| Azeite | 21,7 ml |
| MOLHO — Açúcar mascavo | 86,7 g |
| MOLHO — Vinagre | 86,7 ml |
| MOLHO — Água | 173 ml |
| MOLHO — Gengibre ralado | 4,3 g |
| MOLHO — Amido de milho | 4,3 g |
| MOLHO — Gergelim para finalizar | 6,9 g |

**Tempos:** Salmoura: 20–30 minutos Grelha: 3–4 min + 2–3 min Redução do molho: 3–4 minutos até velar a colher

1. Preparar o frango exatamente como o frango grelhado da L7: salmoura, escorrer bem, temperar com alho e azeite e grelhar em fogo alto (3 a 4 minutos de um lado sem mexer, 2 a 3 do outro). Deixar descansar.
2. Molho teriyaki (receita nova de 19/11/2026, sem shoyu e sem mel): levar ao fogo o açúcar mascavo, o vinagre, a água e o gengibre. Ferver brandamente por 3 a 4 minutos.
3. Dissolver o amido em um pouco de água fria e incorporar, mexendo até o molho velar a colher.
4. Envolver o frango grelhado no molho ainda morno, na proporção de 150 g de molho por quilo de frango.
5. Espalhar em assadeira rasa, esfriar rapidamente e finalizar com gergelim no momento da montagem.

**Observações:** Divisão na folha de produção: 90% frango · 10% molho teriyaki O molho teriyaki caramela rápido. Reduzir demais transforma o glace em caramelo duro depois de gelado. Envolver o frango fora do fogo , só com o calor residual — molho fervendo sobre o frango grelhado resseca a carne. Esta preparação é uma proposta técnica construída sobre a base de frango grelhado da L7. A receita do molho deve ser validada em bancada e o rendimento travado antes de entrar na produção. Registro: molho novo de 19/11/2026 (açúcar mascavo, vinagre e água, sem shoyu e sem mel) · rendimento a aferir em produção

**Histórico de ajustes:**
- 30/12/2026: 1.403 → 1.169 g/kg (-17%) · 30/12 (Cafeteria Moca): 7,015 kg de filé renderam ~6 kg; pedido era 5 kg, sobrou 1 kg. Todos os ingredientes proporcionais.
- 08/12/2026: 1.350 → 1.403 g/kg (+4%) · 40 L8: rendeu 4,62 kg (36 L8 + 300 g de sobra); para 40 faltariam 180 g. Todos os ingredientes proporcionais.
- 19/11/2026: molho passa a ser açúcar mascavo, vinagre e água, sem shoyu e sem mel (100 g de mascavo + 100 ml de vinagre + 200 ml de água por kg de frango).
- Rendimento a aferir. O rótulo deixa de ter soja e glúten pelo shoyu.

#### Iscas de alcatra aceboladas

**Fator: 1.250 g de alcatra limpa. em iscas por 1 kg pronto · 1 kg cru rende 0.80 kg · perde 20%**

| Ingrediente | 1 kg pronto |
|---|---|
| Alcatra limpa, em iscas | 1,250 kg |
| Cebola em rodelas ou meia-lua | 250 g |
| Alho amassado | 12 g |
| Sal | 17 g |
| Azeite | 20 ml |

**Tempos:** Grelha 3–4 min · acebolado 2–3 min

1. Temperar com alho e sal.
2. Grelhar as iscas em levas até formar crosta e retirar.
3. Dourar a cebola em rodelas no mesmo fundo, devolver a carne e envolver por 1 minuto.

**Observações:** A cebola entra depois da carne selada. Alcatra não vai à pressão. Registro: 1250 g de alcatra limpa, em iscas por kg pronto · ficha criada em produção personalizada/semanal (11/2026) · estimado, ainda não aferido

#### Iscas de alcatra grelhadas

**Fator: 1.430 g de alcatra limpa. em iscas por 1 kg pronto · 1 kg cru rende 0.70 kg · perde 30%**

| Ingrediente | 1 kg pronto |
|---|---|
| Alcatra limpa, em iscas | 1,430 kg |
| Alho amassado | 15 g |
| Sal | 19 g |
| Páprica | 10 g |
| Azeite | 25 ml |

**Tempos:** Grelha 3–4 min em fogo alto, em levas

1. Temperar as iscas com alho, sal e páprica.
2. Grelhar em frigideira bem quente, em levas, sem mexer nos primeiros minutos.
3. Resfriar em assadeira rasa.

**Observações:** Alcatra é magra e NÃO vai à pressão: só grelha rápida. Fator 1,43 kg cru por quilo, estimado. Registro: 1430 g de alcatra limpa, em iscas por kg pronto · ficha criada em produção personalizada/semanal (11/2026) · estimado, ainda não aferido

#### Iscas de carne aceboladas

**Fator: 1.250 g de paleta bovina limpa por 1 kg pronto · 1 kg cru rende 0.80 kg · perde 20%**

| Ingrediente | 1 kg pronto |
|---|---|
| Paleta bovina limpa, em iscas | 1,250 kg |
| Cebola em rodelas ou meia-lua | 250 g |
| Alho amassado | 12 g |
| Sal | 17 g |
| Azeite | 20 ml |

**Tempos:** Panela de pressão: 15 minutos após pegar pressão Grelha e acebolado: 3–4 minutos em fogo alto

1. Cozinhar as iscas temperadas na pressão por 15 minutos, como na ficha da L2. Escorrer e reservar o caldo.
2. Aquecer bem a frigideira com azeite e grelhar as iscas em levas, só para pegar cor.
3. Retirar a carne e, na mesma frigideira, dourar a cebola em rodelas até ficar translúcida e levemente caramelizada.
4. Devolver a carne, envolver com a cebola por 1 minuto e usar um pouco do caldo reservado para dar umidade.
5. Espalhar em assadeira rasa e resfriar rapidamente.

**Observações:** Divisão na folha de produção: 87,5% iscas · 12,5% cebola A cebola entra depois da carne selada. Junto, ela solta água e a carne cozinha em vez de dourar. Cebola em rodelas, não picada — é o corte que dá a identidade visual do prato. A carne vai levemente úmida com o caldo do cozimento. Isca acebolada seca vira palha no reaquecimento.

#### Iscas de carne ao molho de tomate

**Fator: 1.144 g de paleta bovina limpa por 1 kg pronto · 1 kg cru rende 0.87 kg · perde 13%**

| Ingrediente | 1 kg pronto |
|---|---|
| Paleta bovina limpa, em iscas | 1,144 kg |
| Molho de tomate natural (ver ficha de sugo) | 200 g |
| Cebola em pedaços | 68 g |
| Alho amassado | 12 g |
| Sal | 15 g |
| Azeite para grelhar | 16 ml |

**Tempos:** Panela de pressão: 15 minutos após pegar pressão Grelha: 2–3 minutos em fogo alto Apuro no molho: 3–4 minutos

1. Cozinhar as iscas temperadas na pressão por 15 minutos, como na ficha da L2. Escorrer e reservar o caldo.
2. Grelhar as iscas em levas, em frigideira bem quente, só para pegar cor.
3. Juntar o molho de tomate natural e apurar por 3 a 4 minutos, envolvendo a carne.
4. Acertar a umidade com o caldo reservado e espalhar em assadeira rasa para resfriar rápido.

**Observações:** A carne entra no molho já grelhada. Cozinhar a isca dentro do molho desde o início deixa a fibra cinza e sem crosta. O molho tem que envolver cada isca , mas sem encharcar — 200 g de sugo por quilo é o ponto. Diferente do picadinho: aqui o corte é isca (tira), não cubo.

#### Iscas de carne para strogonoff

**Fator: 1.482 g de paleta bovina limpa em iscas por 1 kg pronto · 1 kg cru rende 0.67 kg**

| Ingrediente | 1 kg pronto |
|---|---|
| Paleta bovina limpa, em iscas | 1,482 kg |
| Óleo ou gordura | 20,8 ml |
| Alho triturado | 10,3 g |
| Sal | 14,5 g |

**Tempos:** Grelha em levas ou pressão 15 min

1. Temperar as iscas de paleta com sal, alho e um fio de óleo.
2. Selar em fogo alto, em levas, ou cozinhar na pressão por 15 minutos.
3. Resfriar sem molho: o molho é preparado e porcionado à parte.

**Observações:** Carne e molho de strogonoff são PRODUZIDOS SEPARADOS: 120 g de carne para 100 g de molho. Paleta em iscas, comprada já cortada. Ajuste estimado de 30/11/2026: confirmar com a próxima produção (pesar o que sobrar).

**Histórico de ajustes:**
- 21/12/2026: 1.235 → 1.482 g/kg (+20%) · 40 P7 + 20 M06: faltou para 9 M06 + 1 P7 (carne e molho acabaram juntos); 8,892 kg de paleta renderam ~6,0 kg Todos os ingredientes proporcionais.
- 30/11/2026: receita reduzida em 14% · P7 de 23/11: sobraram 1 kg de carne pronta (planejados 6,33 kg).

#### Iscas de filé mignon grelhadas

**Fator: 1.330 g de filé mignon limpo. em iscas por 1 kg pronto · 1 kg cru rende 0.75 kg · perde 25%**

| Ingrediente | 1 kg pronto |
|---|---|
| Filé mignon limpo, em iscas | 1,330 kg |
| Sal | 16 g |
| Alho amassado | 12 g |
| Azeite | 20 ml |

**Tempos:** Grelha 2–3 min em fogo alto, em levas

1. Temperar as iscas com sal e alho.
2. Grelhar em levas pequenas, só até dourar.
3. Retirar ainda rosado por dentro e resfriar.

**Observações:** Filé mignon não vai à pressão: resseca. Fator 1,33 kg cru por quilo, estimado. Registro: 1330 g de filé mignon limpo, em iscas por kg pronto · ficha criada em produção personalizada/semanal (11/2026) · estimado, ainda não aferido

#### Iscas de frango aceboladas

**Fator: 1.250 g de peito de frango cru por 1 kg pronto · 1 kg cru rende 0.80 kg · perde 20%**

| Ingrediente | 1 kg pronto |
|---|---|
| Filé de peito de frango em iscas | 1,250 kg |
| Cebola em rodelas ou meia-lua | 250 g |
| Alho amassado | 15 g |
| Sal | 16 g |
| Páprica | 10 g |
| Vinagre | 19 ml |
| Azeite | 25 ml |

**Tempos:** Marinada: 15–20 minutos Grelha: 3–4 minutos em fogo alto, em levas Acebolado: 2–3 minutos

1. Cortar o peito em iscas de espessura uniforme e temperar com alho, sal, páprica e vinagre. Marinar de 15 a 20 minutos.
2. Aquecer bem a frigideira e grelhar as iscas em levas, sem mexer nos primeiros minutos, até formarem crosta dourada.
3. Retirar o frango e dourar a cebola em rodelas na mesma frigideira, aproveitando o fundo.
4. Devolver o frango, envolver com a cebola por 1 minuto e desligar.
5. Espalhar em assadeira rasa e resfriar rapidamente.

**Observações:** Divisão na folha de produção: 87,5% iscas · 12,5% cebola Frango em isca resseca mais rápido que em cubo. Grelhar em fogo alto e por pouco tempo é o que preserva a suculência. Frigideira cheia solta água e a carne cozinha. Trabalhar em levas pequenas. A cebola não pode queimar — cebola escura amarga o lote inteiro depois de congelado.

#### Iscas de frango para strogonoff

**Fator: 1.400 g de peito de frango cru por 1 kg pronto · 1 kg cru rende 0.71 kg · perde 29%**

| Ingrediente | 1 kg pronto |
|---|---|
| Peito de frango cru em cubos | 1,400 kg |
| Óleo ou gordura | 20 ml |
| Alho triturado | 10 g |
| Sal | 14 g |

**Tempos:** Grelha 3–4 min em levas

1. Cortar o peito em iscas, temperar com sal, alho e óleo.
2. Selar em levas em fogo alto.
3. Resfriar sem molho: o molho é feito à parte.

**Observações:** Usada na Mounjaro de strogonoff de frango (M08). Fator 1,4 kg cru por quilo, estimado. Registro: 1400 g de peito de frango cru por kg pronto · ficha criada em produção personalizada/semanal (11/2026) · estimado, ainda não aferido

#### Iscas de paleta grelhadas

**Fator: 1.373 g de paleta bovina limpa. em iscas por 1 kg pronto · 1 kg cru rende 0.73 kg**

| Ingrediente | 1 kg pronto |
|---|---|
| Paleta bovina limpa, cortada em iscas | 1,373 kg |
| Cebola em pedaços | 81,6 g |
| Alho amassado | 14,4 g |
| Sal | 18,2 g |
| Azeite para grelhar | 19,2 ml |

**Tempos:** Panela de pressão: 15 minutos após pegar pressão Grelha final: 2–3 minutos em fogo alto, só para pegar cor

#### Iscas de paleta grelhadas com caldo (P10)

**Fator: 1.138 g de paleta bovina limpa. em iscas por 1 kg pronto · 1 kg cru rende 0.88 kg**

Mesma receita das iscas grelhadas, mas **o caldo do cozimento fica na carne** (a P10 vai com molho branco e não leva o molho da carne). Por isso rende mais que a isca escorrida de L5 e P1. Fator aferido em 09/12/2026: 46 P10 + 510 g de sobra.

| Ingrediente | 1 kg pronto |
|---|---|
| Paleta bovina limpa, cortada em iscas | 1,138 kg |
| Cebola em pedaços | 67,6 g |
| Alho amassado | 11,9 g |
| Sal | 15,1 g |
| Azeite para grelhar | 15,9 ml |

**Tempos:** Panela de pressão: 15 minutos após pegar pressão Grelha final: 2–3 minutos em fogo alto, só para pegar cor

1. Colocar as iscas na panela de pressão com cebola, alho e sal e cozinhar por 15 minutos após pegar pressão.
2. Escorrer as iscas, reservando o caldo (ele pode ser aproveitado em molhos).
3. Aquecer bem a frigideira com azeite em temperatura alta.
4. Grelhar as iscas em levas pequenas, apenas para pegar cor — não é para cozinhar de novo.
5. Retirar e espalhar em assadeira para esfriar rapidamente.

**Observações:** Paleta comprada já em iscas, já limpa. Perda de 30% aferida em produção real (FC 0,70). Grelhar em levas. Frigideira cheia solta água, a carne cozinha em vez de dourar e fica cinza. A grelha final é só cor e sabor. A carne já está cozida da pressão; excesso de frigideira resseca a fibra. Padronização de fator: a operação já registrou 1,4 kg e 1,43 kg para o mesmo corte. Este manual adota 1,43 kg → 1 kg (FC 0,70) para todas as marmitas com iscas. A paleta é comprada já limpa. O peso da lista de compras é o peso de entrada — não há fator de correção a aplicar sobre ele.

**Histórico de ajustes:**
- 16/12/2026: 1.138 → 1.373 g/kg (+21%) · 50 L5 + 40 P1 + almoço: faltou isca para 18 P1 (1,8 kg). 11,949 kg de paleta renderam 8,70 kg. Desde 10/12 o caldo sai como molho da carne (40 g por marmita), então a isca escorrida pesa menos Todos os ingredientes proporcionais.
- 09/12/2026: 1.430 → 1.138 g/kg (-20%) · 46 P10 + 510 g de sobra (400 g de isca + 100 g de cebola) = 6,03 kg com 6,864 kg de paleta (cru usado = o da folha, confirmado pelo João). Todos os ingredientes proporcionais.

#### Lasanha de carne

**Fator: 800 g de carne moída crua por 1 kg pronto · 1 kg cru rende 1.25 kg · ganha 25%**

| Ingrediente | 1 kg pronto |
|---|---|
| Carne moída crua | 800 g |
| Massa de lasanha seca | 180 g |
| Leite integral | 250 ml |
| Farinha de trigo | 10 g |
| Manteiga | 15 g |
| Molho de tomate natural (ver ficha de sugo) | 200 g |
| Mussarela | 100 g |
| Cebola picada | 60 g |
| Alho amassado | 10 g |
| Sal | 12 g |

**Tempos:** Forno 180 °C por 20–25 min

1. Preparar a carne moída ao molho de tomate e o molho branco.
2. Cozinhar a massa al dente e dar choque térmico.
3. Montar camadas: molho, massa, carne, molho branco, repetir e finalizar com mussarela.
4. Assar até gratinar levemente, esfriar completamente e cortar em porções de 150 g.

**Observações:** Ficha proposta, a validar em bancada. Cortar só depois de totalmente fria. Registro: 800 g de carne moída crua por kg pronto · ficha criada em produção personalizada/semanal (11/2026) · estimado, ainda não aferido

#### Lombo suíno grelhado

**Fator: 1.300 g de lombo suíno limpo por 1 kg pronto · 1 kg cru rende 0.77 kg · perde 23%**

| Ingrediente | 1 kg pronto |
|---|---|
| Lombo suíno limpo, em bifes ou cubos | 1,300 kg |
| Sal | 17 g |
| Alho amassado | 15 g |
| Páprica | 10 g |
| Azeite | 25 ml |

**Tempos:** Grelha 4–5 min de cada lado

1. Cortar em bifes, temperar com sal, alho e páprica.
2. Grelhar em fogo alto até dourar.
3. Resfriar em assadeira rasa.

**Observações:** Lombo ressecca fácil: retirar assim que firmar. Registro: 1300 g de lombo suíno limpo por kg pronto · ficha criada em produção personalizada/semanal (11/2026) · estimado, ainda não aferido

#### Paleta de porco ao molho

**Fator: 1.430 g de paleta de porco por 1 kg pronto · 1 kg cru rende 0.70 kg · perde 30%**

| Ingrediente | 1 kg pronto |
|---|---|
| Paleta de porco | 1,430 kg |
| Cebola picada | 100 g |
| Alho amassado | 15 g |
| Páprica | 10 g |
| Extrato de tomate | 40 g |
| Sal | 19 g |
| Azeite | 20 ml |

**Tempos:** Selagem + pressão 35–40 min

1. Cortar a paleta de porco em cubos e temperar com sal, alho e páprica.
2. Selar em duas etapas em fogo alto.
3. Refogar cebola e extrato de tomate, devolver a carne com água quente até a metade.
4. Pressão por 35 a 40 minutos e reduzir o molho.

**Observações:** Fator 1,43 kg cru por quilo, estimado. Registro: 1430 g de paleta de porco por kg pronto · ficha criada em produção personalizada/semanal (11/2026) · estimado, ainda não aferido

#### Picadinho de carne

**Fator: 1.430 g de paleta bovina limpa por 1 kg pronto · 1 kg cru rende 0.70 kg · perde 30%**

| Ingrediente | 1 kg pronto |
|---|---|
| Paleta bovina limpa, em cubos pequenos | 1,430 kg |
| Cebola picada | 100 g |
| Alho amassado | 15 g |
| Páprica | 12 g |
| Sal | 19 g |
| Extrato de tomate | 40 g |
| Azeite | 20 ml |
| Água quente | 300 ml |

**Tempos:** Pressão 25–30 min

1. Cortar a paleta inteira em cubos de 1,5 a 2 cm.
2. Selar em levas em fogo alto.
3. Cozinhar na pressão com cebola, alho, sal e um pouco de água por 25 a 30 minutos.
4. Reduzir o molho, se necessário.

**Observações:** Usa paleta INTEIRA (não em iscas). Fator 1,43 kg cru por quilo pronto (perde 30%).

#### Salmão grelhado

**Fator: 1.400 g de filé de salmão cru por 1 kg pronto · 1 kg cru rende 0.71 kg · perde 29%**

| Ingrediente | 1 kg pronto |
|---|---|
| Filé de salmão | 1,400 kg |
| Sal | 17 g |
| Alho amassado | 12 g |
| Lemon pepper | 14 g |
| Azeite | 25 ml |

**Tempos:** 1º lado 3–4 min · 2º lado 2 min

1. Temperar com alho, lemon pepper e sal.
2. Frigideira bem quente com um fio de azeite.
3. Não mexer por 3 a 4 minutos; virar uma vez e grelhar mais 2 minutos.
4. Retirar e resfriar em assadeira rasa.

**Observações:** Fator 1,4 kg de filé cru por quilo, igual ao da tilápia: estimado, ainda não medido. Resfriar isolado, para não passar aroma. Registro: 1400 g de filé de salmão cru por kg pronto · ficha criada em produção personalizada/semanal (11/2026) · estimado, ainda não aferido

#### Sobrecoxa assada na air fryer (galeto)

**Fator: 2.000 g de sobrecoxa desossada sem pele por 1 kg pronto · 1 kg cru rende 0.50 kg · perde 50%**

| Ingrediente | 1 kg pronto |
|---|---|
| Sobrecoxa desossada, sem pele | 2,000 kg |
| Sal (1,3% do peso cru) | 26,7 g |
| Alho triturado | 29,3 g |
| Páprica defumada | 20 g |
| Vinagre (15 ml por kg de carne crua) | 29,3 ml |

**Tempos:** Air fryer: 25 minutos a 180–200 °C Descanso: 5 minutos antes de porcionar

1. Retirar toda a pele das sobrecoxas e conferir se restaram ossos ou cartilagens.
2. Temperar com sal, alho, páprica defumada e o vinagre na proporção de 15 ml (1 colher de sopa) para cada quilo de sobrecoxa crua.
3. Distribuir na air fryer sem sobrepor as peças.
4. Assar por 25 minutos a 180–200 °C.
5. Deixar descansar 5 minutos antes de porcionar, para os sucos se redistribuírem.

**Observações:** Pesar sempre sem pele. O fator 1,5 kg → 1 kg só vale para a peça já limpa. Cesto sobrecarregado cozinha no vapor em vez de assar — melhor duas fornadas do que uma cheia demais. O vinagre é técnico, não é sabor: ele quebra a fibra e evita que a sobrecoxa fique borrachuda depois do congelamento. Registro: 2000 g cru por kg pronto · rende 0.50 kg por kg cru · aferido em produção real: 40 L1 pedidas, faltou para 10 (rendeu 30) (semana 27/10/2026)

**Histórico de ajustes:**
- out/2026: 1.500 g/kg → 2.000 g/kg · Lote para 40 L1 faltou para 10. Perda de 50% é alta: conferir tempo de forno e porção.

#### Strogonoff de carne

**Fator: 674 g de paleta bovina limpa em iscas por 1 kg pronto · 1 kg cru rende 1.48 kg · ganha 48%**

| Ingrediente | 1 kg pronto |
|---|---|
| Paleta bovina limpa, em iscas | 673,7 g |
| Óleo ou gordura | 15,3 ml |
| Alho triturado | 11,4 g |
| Sal | 11,7 g |
| Leite integral | 228,4 ml |
| Farinha de trigo | 8,6 g |
| Creme de leite UHT | 57,2 g |
| Extrato de tomate | 22,9 g |
| Mostarda amarela comum | 11,3 g |
| Cebola picada bem miúda | 34,2 g |

**Tempos:** Selagem da paleta em levas · molho 3 min após engrossar

1. Selar as iscas de paleta temperadas em fogo alto, em levas, só até dourarem (ou pressão por 15 minutos). Reservar com o suco.
2. Na mesma panela, refogar cebola e alho no óleo e acrescentar o extrato de tomate e a mostarda, mexendo por 1 minuto.
3. Dissolver a farinha de trigo no leite frio e despejar mexendo, em fogo médio, até abrir fervura e engrossar. Cozinhar 3 minutos.
4. Incorporar o creme de leite, devolver a carne com o suco, acertar o sal e desligar.
5. Espalhar em assadeira rasa para resfriamento rápido.

**Observações:** Divisão na folha de produção: 54,5% carne · 45,5% molho de strogonoff (120 g : 100 g) Proporção da casa: 120 g de carne para 100 g de molho (54,5% / 45,5%). Molho único, igual ao da P7 e da M06. Paleta em iscas, comprada já cortada. Na P7 e na M06 a carne e o molho são produzidos separados. Ajuste estimado de 30/11/2026: confirmar com a próxima produção (pesar o que sobrar). Registro: 674 g de paleta cru por kg pronto · proporção 120 g de carne : 100 g de molho (54,5% / 45,5%) · ajustado em 30/11/2026

**Histórico de ajustes:**
- nov/2026: 570 g paleta/kg → 780 g paleta/kg · Mesma proporção de 120 g de carne : 100 g de molho.
- 30/11/2026: 780 g → 674 g de paleta por kg pronto · mesmo ajuste de carne e molho do P7, aplicado à ficha combinada (almoço).

#### Strogonoff de frango

**Fator: 764 g de peito de frango cru em cubos por 1 kg pronto · 1 kg cru rende 1.31 kg · ganha 31%**

| Ingrediente | 1 kg pronto |
|---|---|
| Peito de frango cru em cubos | 763,64 g |
| Óleo ou gordura | 17,73 ml |
| Alho triturado | 13,18 g |
| Sal | 13,55 g |
| Leite integral | 303,18 ml |
| Farinha de trigo | 11,36 g |
| Creme de leite UHT | 75,91 g |
| Extrato de tomate | 30,45 g |
| Mostarda amarela comum | 15 g |
| Cebola picada bem miúda | 45,45 g |
| Sal | 15 g |

**Tempos:** Selagem do frango em levas · molho 3 min após engrossar

1. Selar os cubos de frango temperados em fogo alto, em levas, só até dourarem. Reservar com o suco liberado.
2. Na mesma panela, refogar cebola e alho no óleo e acrescentar o extrato de tomate e a mostarda, mexendo por 1 minuto.
3. Dissolver a farinha de trigo no leite frio e despejar mexendo, em fogo médio, até abrir fervura e engrossar. Cozinhar 3 minutos.
4. Incorporar o creme de leite, devolver o frango com o suco, acertar o sal e desligar.
5. Espalhar em assadeira rasa para resfriamento rápido.

**Observações:** Divisão na folha de produção: 54,5% frango · 45,5% molho de strogonoff (120 g : 100 g) Proporção da casa: 120 g de carne para 100 g de molho (54,5% / 45,5%). Molho único, igual ao da P7 e da M06. Engrossa no freezer: o molho sai mais fluido do que o ponto de servir. Fator 764 g de peito por kg de strogonoff; rendimento do frango estimado em 0,71. Registro: 764 g de peito cru por kg pronto · proporção 120 g de carne : 100 g de molho (54,5% / 45,5%) · definido em 11/2026

**Histórico de ajustes:**
- nov/2026: 1.330 g peito/kg → 764 g peito/kg · Proporção travada em 120 g de carne : 100 g de molho (54,5% / 45,5%).

#### Tilápia grelhada

**Fator: 1.400 g de filé de tilápia cru por 1 kg pronto · 1 kg cru rende 0.71 kg · perde 29%**

| Ingrediente | 1 kg pronto |
|---|---|
| Filé de tilápia | 1,400 kg |
| Alho triturado | 14 g |
| Páprica | 11 g |
| Lemon pepper | 14 g |
| Sal | 17 g |
| Azeite ou manteiga para a frigideira | 25 ml |

**Tempos:** 1º lado 3–4 min · 2º lado 2 min

1. Temperar o filé com sal, alho e um fio de azeite.
2. Aquecer bem a frigideira antiaderente.
3. Grelhar sem mexer por 3 a 4 minutos, virar uma única vez e grelhar mais 2 minutos.
4. Retirar e resfriar em assadeira rasa, sem empilhar.

**Observações:** Filé mexido na frigideira desmancha: virar uma vez só. Fator padrão: 1,4 kg de filé cru por quilo grelhado (perde 29%).


### Arroz e grãos

#### Arroz branco soltinho (método massa)

**Fator: 276 g de arroz branco cru por 1 kg pronto · 1 kg cru rende 3.62 kg**

| Ingrediente | 1 kg pronto |
|---|---|
| Arroz branco cru | 276 g |
| Água para cozimento | 2,831 L |
| Sal grosso para a água | 10,6 g |
| Alho amassado (4 dentes) | 8,5 g |
| Óleo ou azeite para o alho | 21,3 ml |

**Tempos:** Cozimento: até o grão ficar al dente (≈ 10–12 min) Lavagem em água fria: imediata

1. Ferver 3,5 a 4 litros de água com o sal — o arroz precisa boiar livremente na panela, como se fosse espaguete. A água deve ficar salgada como água de macarrão, porque o grão absorve o sal de fora para dentro.
2. Cozinhar o arroz solto na água fervente até o ponto al dente.
3. Escorrer em escorredor grande de macarrão.
4. Lavar imediatamente em água corrente fria para parar o cozimento e tirar o excesso de amido.
5. Em uma panelinha à parte, dourar o alho amassado no óleo. Deixar esse óleo esfriar um pouco.
6. Despejar o óleo de alho sobre o arroz frio e escorrido. Misturar delicadamente com um garfo.
7. Ajustar o sal se necessário.

**Observações:** A gordura temperada cria uma película em cada grão — é isso que garante arroz brilhante, saboroso e totalmente solto mesmo depois de congelado. Misturar com garfo, nunca com colher. Colher quebra o grão e o arroz empapa. Não pular a lavagem em água fria. O amido superficial é o que gruda os grãos no freezer.

**Histórico de ajustes:**
- 18/12/2026: 374 → 276 g/kg (-26%) · sexta (Duda DU2/DU3 + almoço): sobraram ~800 g (842 g crus renderam 3,05 kg) Todos os ingredientes proporcionais.
- 08/12/2026: 390 → 374 g/kg (-4%) · 40 L9: saíram 38 e sobraram 450 g (rendeu 5,01 kg). Todos os ingredientes proporcionais.

#### Arroz integral cozido

**Fator: 333 g de arroz integral cru por 1 kg pronto · 1 kg cru rende 3.00 kg · ganha 200%**

| Ingrediente | 1 kg pronto |
|---|---|
| Arroz integral cru | 333 g |
| Sal grosso para a água | 15 g |
| Alho amassado | 10 g |
| Azeite | 20 ml |

**Tempos:** Cozimento 35–40 min

1. Cozinhar em água salgada abundante até al dente.
2. Escorrer e lavar em água fria.
3. Regar com o óleo de alho e soltar com garfo.

**Observações:** Sai firme: amolece no reaquecimento. Registro: 333 g de arroz integral cru por kg pronto · ficha criada em produção personalizada/semanal (11/2026) · estimado, ainda não aferido

#### Arroz integral à primavera

**Fator: 281 g de arroz integral cru por 1 kg pronto · 1 kg cru rende 3.56 kg**

| Ingrediente | 1 kg pronto |
|---|---|
| Arroz integral cru | 280 g |
| Água | 2,805 L |
| Sal grosso | 28,1 g |
| Cenoura em cubos pequenos | 95,4 g |
| Brócolis em floretes pequenos | 95,4 g |
| Milho em grão (in natura congelado) | 90,2 g |
| Alho amassado | 11,3 g |
| Azeite | 22,5 ml |

**Tempos:** Cozimento do arroz integral: 35–40 minutos Branqueamento dos legumes: 2–3 min + choque em água gelada

1. Cozinhar o arroz integral em água salgada abundante até ficar al dente (35 a 40 minutos).
2. Escorrer e lavar em água corrente fria para interromper o cozimento.
3. Cortar cenoura e brócolis em cubos/floretes pequenos e uniformes e branquear por 2 a 3 minutos, seguidos de choque em água gelada.
4. Dourar o alho no azeite, deixar amornar e regar sobre o arroz frio.
5. Misturar delicadamente o arroz com os legumes escorridos e o milho, mantendo a proporção de 750 g de arroz para 250 g de legumes.

**Observações:** Os legumes entram frios e escorridos. Legume morno solta água e o arroz azeda o ponto no freezer. Cortes pequenos e uniformes garantem que a marmita reaqueça por igual. O arroz integral tem que sair firme. Ele amolece no reaquecimento. Registro: 337 g de arroz integral cru por kg pronto · receita +34,6% · aferido em produção real: lote para 35 L5 rendeu 26 (10/2026)

**Histórico de ajustes:**
- 16/12/2026: 374 → 281 g/kg (-25%) · 50 L5: sobraram 1,636 kg (1,865 kg crus renderam 6,64 kg) Todos os ingredientes proporcionais.
- 08/12/2026: 337 → 374 g/kg (+11%) · 40 L8: rendeu só para 36 (foi o que travou a L8). Todos os ingredientes proporcionais.
- out/2026: 250 g arroz/kg → 337 g arroz/kg (+34,6%) · Lote para 35 L5 rendeu 26. Legumes proporcionais.

#### Feijão carioca caseiro

**Fator: 233 g de feijão carioca cru por 1 kg pronto · 1 kg cru rende 4.29 kg · ganha 329%**

| Ingrediente | 1 kg pronto |
|---|---|
| Feijão carioca cru | 233 g |
| Água para cozimento | 1,165 L |
| Folha de louro | 1 un |
| Pó de bacon | 12,7 g |
| Alho amassado (2 dentes) | 6,4 g |
| Cebola picada fina | 35,3 g |
| Azeite ou óleo | 10,6 ml |
| Sal | 8,5 g |

**Tempos:** Panela de pressão: 20–25 minutos após pegar pressão Apuro final: 10 minutos em fogo meio-aberto

1. Cozimento: colocar o feijão na panela de pressão com a folha de louro e água limpa (cerca de 4 dedos acima dos grãos). Cozinhar por 20 a 25 minutos após pegar pressão.
2. Tempero: em outra panela, aquecer o óleo e dourar a cebola e o alho.
3. Pó de bacon: misturar direto nesse refogado por apenas 30 segundos em fogo baixo, só para liberar o aroma, sem queimar.
4. Engrossar com caldo: despejar duas conchas do feijão cozido com caldo na panela do tempero. Amassar um pouco dos grãos com as costas da concha — isso dá consistência aveludada ao caldo.
5. Juntar tudo: devolver a mistura à panela principal e deixar ferver em fogo meio-aberto por 10 minutos para o sabor apurar.
6. Provar e ajustar o sal.

**Observações:** O feijão da marmita tem que sair mais líquido que o feijão de casa. Ele engrossa no congelamento e reidrata no reaquecimento. Pó de bacon queimado amarga o lote inteiro. 30 segundos em fogo baixo, cronometrados. Sal só no final. Sal no início da pressão endurece a casca do grão.

**Histórico de ajustes:**
- 07/12/2026: 330 g cru/kg → 233 g cru/kg (−29%) · 60 P14: 2,376 kg crus (7,2 kg previstos) e sobraram 3 kg prontos, ou seja, rendeu 10,2 kg. Todos os ingredientes proporcionais. Rendimento alto para feijão (4,3×): confirmar a porção de 120 g na próxima produção.

#### Feijão preto caseiro

**Fator: 281 g de feijão preto cru por 1 kg pronto · 1 kg cru rende 3.56 kg**

| Ingrediente | 1 kg pronto |
|---|---|
| Feijão preto cru | 281 g |
| Água para cozimento | 1,492 L |
| Folha de louro | 0,9 un |
| Pó de bacon | 15,3 g |
| Alho amassado (3 dentes) | 7,6 g |
| Cebola picada fina (1/2 média) | 42,6 g |
| Azeite ou óleo | 12,8 ml |
| Sal | 10,2 g |

**Tempos:** Panela de pressão: 25–30 minutos após pegar pressão Apuro final: 10 minutos em fogo meio-aberto

1. Processo idêntico ao feijão carioca, com dois ajustes: o grão preto pede 5 minutos a mais de pressão e um pouco mais de água.
2. Cozinhar na pressão com louro por 25 a 30 minutos após pegar pressão.
3. Dourar cebola e alho no óleo, acrescentar o pó de bacon por 30 segundos em fogo baixo.
4. Levar duas conchas de feijão com caldo para o refogado, amassar parte dos grãos e devolver à panela principal.
5. Apurar 10 minutos em fogo meio-aberto e ajustar o sal.

**Observações:** O feijão preto solta mais amido e escurece o caldo — ele engrossa mais que o carioca no freezer, então deixar visivelmente mais ralo. Não misturar lotes de preto e carioca no mesmo resfriamento — a cor migra. Registro: 412,5 g de feijão preto cru por kg cozido · ajustado em 30/11/2026 pela L7 (estimado, confirmar pesando)

**Histórico de ajustes:**
- 18/12/2026: 314 → 281 g/kg (-11%) · sexta (40 P15 + Duda DU2/DU3 + almoço): sobraram ~800 g (2,135 kg crus renderam 7,6 kg) Todos os ingredientes proporcionais.
- 08/12/2026: 412,5 → 314 g/kg (-24%) · 40 L7: saíram 40 e sobrou 1,5 kg (rendeu 6,3 kg). Substitui a suposição de +25% de 30/11. Todos os ingredientes proporcionais.
- 30/11/2026: fator +25% · L7 de 30/11: pedidas 50, montadas 40 (faltou feijão preto). Receita proporcional a 412,5 g de feijão cru por kg pronto. Assumido faltante de 20%;
- confirmar pesando o lote.

#### Grão-de-bico cozido

**Fator: 380 g de grão-de-bico cru por 1 kg pronto · 1 kg cru rende 2.63 kg · ganha 163%**

| Ingrediente | 1 kg pronto |
|---|---|
| Grão-de-bico cru | 380 g |
| Cebola picada | 50 g |
| Alho amassado | 10 g |
| Azeite | 15 ml |
| Sal | 10 g |

**Tempos:** Demolho 8–12 h · pressão 20–25 min

1. Deixar de molho por 8 a 12 horas e descartar a água.
2. Cozinhar na pressão com louro e água limpa por 20 a 25 minutos, SEM sal.
3. Refogar cebola e alho no azeite e envolver o grão por 2 minutos.
4. Temperar com sal só neste momento e esfriar.

**Observações:** Sal durante o cozimento endurece a casca. Fator 380 g cru por quilo, estimado. Registro: 380 g de grão-de-bico cru por kg pronto · ficha criada em produção personalizada/semanal (11/2026) · estimado, ainda não aferido

#### Lentilha cozida

**Fator: 201 g de lentilha crua por 1 kg pronto · 1 kg cru rende 4.98 kg**

| Ingrediente | 1 kg pronto |
|---|---|
| Lentilha crua | 201 g |
| Água para cozimento | 0,728 L |
| Folha de louro | 0,7 un |
| Cebola picada fina | 37,5 g |
| Alho amassado | 7,5 g |
| Azeite | 11,2 ml |
| Sal | 7,5 g |

**Tempos:** Demolho: 1–2 horas (opcional, acelera e uniformiza) Cozimento: 15–20 minutos em água fervente, sem pressão

1. Lavar a lentilha em água corrente e descartar grãos quebrados.
2. Cozinhar em água fervente com o louro, sem sal , por 15 a 20 minutos, até o grão ficar macio mas inteiro.
3. Escorrer, reservando um pouco do líquido de cozimento.
4. Refogar cebola e alho no azeite, devolver a lentilha escorrida e envolver por 2 minutos.
5. Ajustar o sal só neste momento e acrescentar um pouco do líquido reservado se precisar de umidade.

**Observações:** Fator aferido em produção real (09/2026): 1,743 kg crus renderam 6,5 kg. Ficha ajustada para 268 g por kg. Se o grão estiver desmanchando, reduzir o tempo de cozimento. Sal durante o cozimento endurece a casca da lentilha — só temperar no final. Grão inteiro, nunca papa. Lentilha passada do ponto vira purê no reaquecimento. Este é um fator informado pela operação (FR 2,3) com verificação de bancada recomendada: 415 g × 2,4 = 1 kg. Conferir em uma produção real e travar o número. Registro: 268 g crua → 1 kg cozida · FR 3.73 · aferido em produção real: 1,743 kg cru renderam 6,5 kg (09/2026)

**Histórico de ajustes:**
- 16/12/2026: 224 → 201 g/kg (-10%) · 50 L5 + almoço: sobraram 760 g (1,456 kg crus renderam 7,26 kg) Todos os ingredientes proporcionais.
- 08/12/2026: 268 → 224 g/kg (-16%) · 40 L9: saíram 38 e sobrou 1,17 kg (rendeu 5,73 kg). Rendimento alto (4,5×): conferir a porção de 120 g. Todos os ingredientes proporcionais.
- out/2026: 415 g crua/kg → 268 g crua/kg · 1,743 kg crus renderam 6,5 kg.

#### Polenta cremosa firme

**Fator: 170 g de fubá por 1 kg pronto · 1 kg cru rende 5.88 kg · ganha 488%**

| Ingrediente | 1 kg pronto |
|---|---|
| Fubá | 170 g |
| Sal | 10 g |
| Manteiga ou margarina | 20 g |
| Azeite | 10 ml |

**Tempos:** Cozimento 30–40 min mexendo, fogo baixo

1. Ferver a água com sal.
2. Despejar o fubá em chuva, mexendo sem parar.
3. Cozinhar em fogo baixo, mexendo, até desgrudar do fundo.
4. Finalizar com manteiga e azeite fora do fogo.

**Observações:** Engrossa muito ao esfriar: porcionar ainda mole. Registro: 170 g de fubá por kg pronto · ficha criada em produção personalizada/semanal (11/2026) · estimado, ainda não aferido

#### Risoto de alho-poró

**Fator: 240 g de arroz arbóreo cru por 1 kg pronto · 1 kg cru rende 4.17 kg · ganha 317%**

| Ingrediente | 1 kg pronto |
|---|---|
| Arroz arbóreo cru | 240 g |
| Alho-poró fatiado fino | 96 g |
| Cebola picada | 56 g |
| Vinho branco seco | 80 ml |
| Creme de leite | 80 g |
| Manteiga ou margarina | 16 g |
| Caldo de legumes fervente | 1,2 L |
| Sal | 8g |

**Tempos:** Refogado base: 3–4 minutos Tostatura do grão: 2 minutos Cozimento cronometrado: exatamente 10 minutos a partir da primeira concha de caldo

1. Refogado base: levar panela de fundo grosso ao fogo médio, derreter a manteiga e refogar a cebola e o alho-poró por 3 a 4 minutos, até ficarem bem macios e transparentes, sem queimar.
2. Tostatura (selagem do grão): adicionar o arroz arbóreo direto na panela, sem lavar, e mexer constantemente por 2 minutos. O calor sela a parte externa do grão e impede que ele quebre ou desmanche depois de congelado.
3. Deglaçagem: despejar o vinho branco seco e mexer até o líquido evaporar quase por completo e o fundo da panela ficar limpo. O álcool vai embora e permanece só a acidez que dá sabor.
4. Cozimento curto: fogo médio-alto, adicionar o caldo fervente duas conchas por vez, mexendo com frequência e repondo quando secar. Cronometrar exatamente 10 minutos a partir da primeira concha e desligar o fogo. O arroz ainda estará duro no centro.
5. Emulsão de segurança (fogo desligado): adicionar o creme de leite e mexer vigorosamente por 30 segundos. O risoto deve parecer uma sopa bem cremosa, com bastante caldo livre — o arroz vai absorver esse líquido no congelamento e no reaquecimento.
6. Choque térmico: despejar imediatamente em assadeira grande de metal, espalhando em camada fina. Para acelerar, apoiar a assadeira sobre bacia com gelo ou levar à geladeira destampado por 15 minutos até esfriar completamente.

**Observações:** Fator aferido em produção real (09/2026): 1,2 kg de arbóreo renderam 5 kg — pedido 40 L4, deu 50. Ficha ajustada para 240 g por kg. Nunca deixar o risoto esfriar na panela nem embalar quente. O calor residual cozinha o arroz e estraga o ponto definitivamente. 10 minutos cronometrados, não 18. Este risoto termina de cozinhar no prato do cliente. Se o risoto sair no ponto certo de restaurante, ele está errado para congelamento — tem que sair mais líquido do que o normal. Registro: 240 g cru → 1 kg cozido · FR 4.17 · aferido em produção real: 1,2 kg crus renderam 5 kg — pedido 40 L4, deu para 50 (09/2026)

**Histórico de ajustes:**
- out/2026: 300 g arbóreo/kg → 240 g arbóreo/kg · Lote para 40 L4 rendeu 50.

#### Risoto de moranga cabotiá

**Fator: 255 g de arroz arbóreo cru por 1 kg pronto · 1 kg cru rende 3.92 kg · ganha 292%**

| Ingrediente | 1 kg pronto |
|---|---|
| Arroz arbóreo cru | 254,5 g |
| Moranga cabotiá sem casca em cubos pequenos | 254,5 g |
| Cebola bem picadinha (2 médias) | 101,8 g |
| Vinho branco seco | 87,3 ml |
| Manteiga bem gelada | 58,2 g |
| Creme de leite | 145,5 g |
| Caldo de legumes caseiro quente | 0,873 L |
| Azeite | 14,5 ml |
| Sal | 7,3 g |

**Tempos:** Refogado inicial: 2 minutos Cozimento cronometrado: 12–13 minutos (em vez dos 18 tradicionais)

1. Refogado inicial: aquecer um fio de azeite e dourar a cebola. Juntar o arroz arbóreo cru e refogar por 2 minutos em fogo médio, mexendo sempre, até os grãos ficarem bem quentes.
2. Deglaçagem: despejar o vinho branco seco e mexer até evaporar completamente.
3. Cocção reduzida: adicionar o caldo de legumes quente uma concha por vez, mexendo constantemente. Tempo total desta etapa: apenas 12 a 13 minutos. O grão deve terminar ainda bem firme (molto al dente). Os cubos de moranga entram na metade do processo, para não desmancharem por completo.
4. Manteiga e creme de leite: desligar o fogo, adicionar a manteiga gelada e o creme de leite e misturar vigorosamente de baixo para cima. O risoto deve ficar mais úmido e líquido do que o normal, porque vai secar no freezer.
5. Resfriamento rápido: espalhar imediatamente em assadeira grande e rasa e esfriar o mais rápido possível para interromper o cozimento residual.

**Observações:** A manteiga tem que estar gelada e entrar com o fogo desligado. É o choque térmico que emulsiona o risoto e dá o brilho. Parte da moranga desmancha e vira cor/cremosidade; parte fica em cubo. É o resultado esperado. Não sobrepor camadas na assadeira de resfriamento — o centro continua cozinhando. Registro: 255 g de arroz arbóreo por kg pronto · receita −27,3% · aferido em produção real: lote para 40 H6 rendeu 55 (semana 27/10/2026)

**Histórico de ajustes:**
- out/2026: 350 g arbóreo/kg → 255 g arbóreo/kg (−27,3%) · Lote para 40 H6 rendeu 55.


### Massas

#### Espaguete comum cozido

**Fator: 415 g de espaguete seco por 1 kg pronto · 1 kg cru rende 2.41 kg · ganha 141%**

| Ingrediente | 1 kg pronto |
|---|---|
| Espaguete seco | 415 g |
| Água (1 L para cada 100 g) | 4L |
| Sal grosso | 40 g |
| Azeite de oliva (pós-choque) | 20 ml |

**Tempos:** Fervura: metade do tempo indicado no pacote Choque térmico: imediato

1. Ferver a água com o sal grosso.
2. Colocar o espaguete inteiro, sem quebrar os fios, e cronometrar metade do tempo do pacote.
3. Escorrer e levar imediatamente à água corrente fria — o choque paralisa o cozimento.
4. Escorrer muito bem a massa gelada.
5. Transferir para um recipiente e regar com um fio generoso de azeite, misturando para lubrificar todos os fios.

**Observações:** Não quebrar os fios — quebra a apresentação da marmita. Metade do tempo do pacote, não mais. A massa termina de cozinhar no micro-ondas do cliente.

#### Espaguete integral cozido

**Fator: 435 g de espaguete integral seco por 1 kg pronto · 1 kg cru rende 2.30 kg · ganha 130%**

| Ingrediente | 1 kg pronto |
|---|---|
| Espaguete integral seco | 435 g |
| Água | 4,5 L |
| Sal grosso (10 g/L de água) | 45 g |
| Azeite de oliva (pós-choque) | 15 ml |

**Tempos:** Fervura: 6 minutos exatos Choque térmico: imediato, até esfriar por completo

1. Levar a água ao fogo com o sal grosso e esperar fervura plena antes de colocar a massa.
2. Cozinhar por 6 minutos cronometrados. A massa sai firme — ela termina o cozimento no reaquecimento do cliente.
3. Escorrer e passar imediatamente por água corrente fria (choque térmico) até a massa ficar totalmente fria ao toque.
4. Escorrer muito bem o excesso de água.
5. Regar com o fio de azeite e misturar com as mãos ou pegador até que todos os fios fiquem lubrificados.

**Observações:** Choque térmico é obrigatório e imediato. Sem ele, o calor residual continua cozinhando a massa e ela desanda no congelador. Massa sem azeite vira bloco único no freezer. O fio de azeite não é opcional. Nunca embalar a massa morna. Vapor preso vira cristal de gelo e encharca a marmita.

#### Espaguete sem glúten cozido

**Fator: 420 g de espaguete sem glúten seco por 1 kg pronto · 1 kg cru rende 2.38 kg · ganha 138%**

| Ingrediente | 1 kg pronto |
|---|---|
| Espaguete sem glúten seco | 420 g |
| Sal grosso | 40 g |
| Azeite | 20 ml |

**Tempos:** Fervura: tempo da embalagem − 1 min

1. Ferver água abundante com sal grosso em panela EXCLUSIVA.
2. Cozinhar 1 minuto a menos que o tempo da embalagem.
3. Escorrer, dar choque térmico e untar com azeite.

**Observações:** CONTAMINAÇÃO CRUZADA: panela, escorredor e pegador exclusivos. Passa do ponto muito rápido. Registro: 420 g de espaguete sem glúten seco por kg pronto · ficha criada em produção personalizada/semanal (11/2026) · estimado, ainda não aferido

#### Fusilli cozido

**Fator: 310 g de fusilli seco por 1 kg pronto · 1 kg cru rende 3.23 kg**

| Ingrediente | 1 kg pronto |
|---|---|
| Fusilli seco | 310 g |
| Água | 3,102 L |
| Sal grosso (10 g/L de água) | 31 g |
| Azeite de oliva (pós-choque) | 10,3 ml |

**Tempos:** Fervura: 6 minutos exatos Choque térmico: imediato

1. Processo idêntico ao penne: fervura em água salgada por 6 minutos.
2. Escorrer, choque térmico em água corrente fria até esfriar totalmente.
3. Escorrer bem e untar com azeite.

**Observações:** O fusilli tem espirais que retêm água. Escorrer com mais atenção que o penne, sacudindo o escorredor. Mesmo rendimento e tempo do penne — pode ser produzido no mesmo turno e na mesma panela. Registro: 391 g cru por kg pronto · rende 2.56 kg por kg cru · aferido em produção real: 40 P10 pedidas, rendeu para 46 (semana 27/10/2026)

**Histórico de ajustes:**
- 09/12/2026: 391 → 310 g/kg (-21%) · 40 P10 planejadas: saíram 46 e sobraram 700 g de fusilli (rendeu 8,06 kg com 2,502 kg seco). Conferir a porção de 160 g. Todos os ingredientes proporcionais.
- out/2026: 450 g seco/kg → 391 g seco/kg · Lote para 40 P10 rendeu 46.

#### Massa de panqueca (com água)

**Fator: 625 g de farinha de trigo por 1 kg pronto · 80 massas = 2 kg de farinha + 8 ovos + 3 L de água (receita real da casa, 10/12/2026)**

| Ingrediente | 1 kg pronto (25 massas) | Por massa (~40 g) | 80 massas |
|---|---|---|---|
| Farinha de trigo | 625 g | 25 g | 2 kg |
| Água em temperatura ambiente | 937,5 ml | 37,5 ml | 3 L |
| Ovos inteiros | 2,5 un | 0,1 un | 8 un |
| Sal | 12 g | 0,5 g | 40 g (a confirmar) |
| Óleo para untar a frigideira | a gosto | — | — |

**Tempos:** Descanso da massa: 15–20 minutos Cada disco na frigideira: ≈ 1 min por lado

1. Bater farinha, água, ovos e sal no liquidificador até a massa ficar completamente lisa (80 massas: 2 kg de farinha, 3 L de água, 8 ovos).
2. Deixar a massa descansar de 15 a 20 minutos antes de usar — isso hidrata a farinha e elimina bolhas.
3. Untar levemente a frigideira antiaderente e fazer discos de 40 a 50 g cada.
4. Empilhar os discos separados por papel-manteiga e deixar esfriar completamente antes do recheio.

**Observações:** Na P5, contar em UNIDADES, não em peso: 2 massas de panqueca por marmita — 50 marmitas = 100 massas. Cada massa pesa cerca de 40 g. Os ovos são estruturais nesta receita. Como não há leite, são eles que seguram a massa no descongelamento. Nunca rechear a panqueca quente. O vapor preso encharca o disco e ele rasga no reaquecimento.

**Histórico de ajustes:**
- 10/12/2026: 300 → 625 g/kg (+108%) · Receita real da casa: 80 massas = 2 kg de farinha + 8 ovos + 3 L de água (25 g de farinha, 37,5 ml de água e 0,1 ovo por massa de ~40 g). Todos os ingredientes proporcionais.

#### Massa de panqueca sem glúten

**Fator: 300 g de farinha de arroz por 1 kg pronto · 1 kg cru rende 3.33 kg · ganha 233%**

| Ingrediente | 1 kg pronto |
|---|---|
| Farinha de arroz | 300 g |
| Ovos inteiros | 4 un |
| Amido de milho | 20 g |
| Óleo ou azeite | 50 ml |
| Sal | 6g |

**Tempos:** Descanso 15 min · ≈ 1 min por lado

1. Bater água, ovos, farinha de arroz, amido, óleo e sal até ficar liso.
2. Descansar 15 minutos.
3. Fazer discos de 40 g em frigideira antiaderente levemente untada.

**Observações:** Farinha de arroz no lugar da de trigo: massa mais frágil, virar com espátula larga. Contar em UNIDADES: 2 massas por marmita. Registro: 300 g de farinha de arroz por kg pronto · ficha criada em produção personalizada/semanal (11/2026) · estimado, ainda não aferido

#### Nhoque de batata-doce

**Fator: 628 g de batata-doce crua descascada por 1 kg pronto · 1 kg cru rende 1.59 kg**

| Ingrediente | 1 kg pronto |
|---|---|
| Batata-doce crua descascada (rende 350 g cozida) | 628 g |
| Farinha de trigo | 430 g |
| Ovo inteiro | 52,3 g |
| Sal | 10,5 g |
| Farinha para polvilhar a bancada | 43,3 g |
| Azeite (pós-choque) | 16,4 ml |

**Tempos:** Cozimento da batata-doce: até ficar bem macia Cocção do nhoque: só até subir à superfície (≈ 1–2 min)

1. Cozinhar a batata-doce descascada, escorrer e deixar esfriar completamente. Bater no mixer até virar purê liso.
2. Misturar a batata fria com a farinha, o ovo e o sal até formar massa homogênea que solte das mãos.
3. Dividir a massa, fazer rolinhos compridos em bancada enfarinhada e cortar em cubinhos.
4. Levar ao fogo uma panela com água suficiente para cobrir os nhoques. Só colocar os nhoques com a água em fervura plena.
5. Deixar ferver até que subam à superfície. Retirar com cuidado usando escumadeira.
6. Jogar imediatamente em recipiente com água fria e enxaguar.
7. Transferir para outro recipiente, regar com fio de azeite e conferir que estão totalmente frios antes de porcionar.

**Observações:** Rendimento aferido em 09/2026: a receita anterior gerava 37% de excesso. Proporção 1:1 de batata-doce cozida e farinha. Registro: 700 g de batata-doce por kg de nhoque · receita +66,7% · aferido em produção real: lote para 40 H1 rendeu 24 (11/2026)

**Histórico de ajustes:**
- 21/12/2026: 700 → 628 g/kg (-10%) · 40 H1: batata-doce exata da folha (3,36 kg), 500 g a menos de farinha e rendeu 550 g a mais (5,35 kg) Todos os ingredientes proporcionais.
- set/2026: — → 420 g batata-doce/kg · Lote para 35 rendeu 48; receita recalibrada para 1:1 de batata-doce e farinha.
- nov/2026: 420 g batata-doce/kg → 700 g batata-doce/kg (+66,7%) · Lote para 40 H1 rendeu 24.

#### Pappardelle cozido

**Fator: 900 g de pappardelle seco por 1 kg pronto · 1 kg cru rende 1.11 kg · ganha 11%**

| Ingrediente | 1 kg pronto |
|---|---|
| Pappardelle seco | 900 g |
| Água (1 L para cada 100 g de massa) | 9L |
| Sal grosso | 90 g |
| Azeite de oliva (pós-choque) | 40 ml |

**Tempos:** Fervura: metade do tempo da embalagem (≈ 4 min para massa seca) Choque térmico: imediato, em água corrente

1. Usar bastante água — 1 litro para cada 100 g de massa — e salgar quando começar a ferver.
2. Jogar o pappardelle e cronometrar metade do tempo indicado na embalagem.
3. Escorrer imediatamente e passar em água corrente até esfriar. Isso interrompe o cozimento na hora.
4. Escorrer de novo, transferir para uma travessa e regar com um bom fio de azeite.
5. Misturar delicadamente com as mãos para que todas as tiras fiquem untadas.

**Observações:** Massa larga gruda com muito mais facilidade. Untar tira por tira, sem pressa. Se não fizer o choque, o calor residual continua cozinhando e a massa desanda no congelador. Na montagem, o pappardelle vai sempre entre duas camadas de molho (embaixo e em cima). Registro: 900 g cru por kg pronto · rende 1.11 kg por kg cru · aferido em produção real: 40 H3 pedidas, rendeu para 20 (semana 27/10/2026)

**Histórico de ajustes:**
- out/2026: 450 g seco/kg → 900 g seco/kg · Lote para 40 H3 rendeu 20. Suspeito: massa seca não rende só 1,1×; provável porcionamento.

#### Penne cozido

**Fator: 347 g de penne seco por 1 kg pronto · 1 kg cru rende 2.88 kg · ganha 188%**

| Ingrediente | 1 kg pronto |
|---|---|
| Penne seco | 346,9 g |
| Água | 3,47 L |
| Sal grosso (10 g/L de água) | 34,7 g |
| Azeite de oliva (pós-choque) | 11,5 ml |

**Tempos:** Fervura: 6 minutos exatos Choque térmico: imediato

1. Ferver a água com sal grosso.
2. Cozinhar o penne por 6 minutos cronometrados.
3. Escorrer e dar choque térmico em água corrente fria imediatamente.
4. Escorrer bem e untar com o fio de azeite, misturando delicadamente.

**Observações:** Fator aferido em 13/10/2026: 3,97 kg de penne seco renderam 8,8 kg cozidos (50 L2 + almoço, sobraram 3 kg). Ficha ajustada para 451 g por kg — volta ao padrão de massa. O ajuste anterior, de 685 g, foi descartado. 6 minutos é o teto. Penne passado do ponto desmancha no reaquecimento. Escorrer a água do choque por completo antes de untar — água residual vira gelo dentro da marmita. Registro: 347 g de penne seco por kg cozido (1 kg seco rende 2,88 kg) · ajustado em 30/11/2026 pela P2 (estimado, confirmar pesando)

**Histórico de ajustes:**
- set/2026: 450 g seco/kg → 685 g seco/kg · Lote para 35 L2 deu massa para 23. Depois revertido: o problema parecia ser porcionamento.
- out/2026: 685 g seco/kg → 451 g seco/kg · Lote de 3,97 kg secos rendeu 8,8 kg para 50 L2 e sobraram 3 kg. Voltou ao padrão de massa.
- 30/11/2026: 451 g → 347 g de penne seco por kg cozido (−23%) · P2: planejado para 50 marmitas, rendeu para 65. A regra própria da L2 (250 g/kg) não muda.

#### Penne cozido (L2)

**Fator: 360 g de penne seco por 1 kg pronto · 1 kg cru rende 2.78 kg · ganha 178%**

| Ingrediente | 1 kg pronto |
|---|---|
| Penne seco | 360 g |
| Água | 3,6 L |
| Sal grosso (10 g/L de água) | 36 g |
| Azeite de oliva (pós-choque) | 12 ml |
| Manjericão fresco picado (misturar no penne e no molho branco da L2) | 20 g |

**Tempos:** 6 min cronometrados

1. Ferver a água com sal grosso.
2. Cozinhar 6 minutos, escorrer e dar choque térmico.
3. Untar com azeite e esfriar.
4. Misturar o manjericão fresco picado ao penne e ao molho branco da L2 (2 g por marmita, quantidade provisória).

**Observações:** REGRA PRÓPRIA DA L2: 36 g de penne seco por marmita (1,8 kg para 50 L2), proporcional a qualquer quantidade. Aferido na produção de 07/12/2026; 1 kg seco rende cerca de 2,2 kg cozidos. Registro: 250 g de penne seco por kg + 20 g de manjericão fresco por kg · regra da L2: 1 kg de penne seco para 40 L2 (25 g por marmita) · manjericão incluído em 19/11/2026

**Histórico de ajustes:**
- nov/2026: 451 g seco/kg → 250 g seco/kg · 1 kg de penne seco para 40 L2 (25 g por marmita), proporcional. Pendente: conferir a porção real.
- 07/12/2026: 250 g seco/kg → 360 g seco/kg (+44%) · Para 50 L2 foram precisos 1,8 kg de penne cru (a ficha previa 1,25 kg). Água, sal e azeite proporcionais; manjericão mantido em 2 g por marmita.
- 19/11/2026: L2 passa a levar manjericão fresco no penne e no molho branco. Escrever na folha de produção.


### Purês e legumes

#### Abobrinha refogada

**Fator: 1.250 g de abobrinha crua por 1 kg pronto · 1 kg cru rende 0.80 kg · perde 20%**

| Ingrediente | 1 kg pronto |
|---|---|
| Abobrinha crua | 1,250 kg |
| Alho amassado | 10 g |
| Azeite | 20 ml |
| Sal | 10 g |

**Tempos:** Refogado 2–3 min em fogo alto

1. Cortar a abobrinha em meia-lua, com casca.
2. Refogar em fogo alto com azeite e alho, 2 a 3 minutos.
3. Sal só no final e espalhar em assadeira fria.

**Observações:** Abobrinha solta muita água: fogo alto e pouco tempo. Fator 1,25 kg cru por quilo, estimado. Registro: 1250 g de abobrinha crua por kg pronto · ficha criada em produção personalizada/semanal (11/2026) · estimado, ainda não aferido

#### Aipim cozido em pedaços

**Fator: 1.000 g de mandioca limpa congelada por 1 kg pronto · 1 kg cru rende 1.00 kg · ganha 0%**

| Ingrediente | 1 kg pronto |
|---|---|
| Mandioca limpa e congelada | 1,000 kg |
| Sal | 12 g |
| Azeite (finalização) | 15 ml |

**Tempos:** Panela de pressão 15–20 min

1. Cozinhar a mandioca com água e sal até macia, mas inteira.
2. Escorrer e tirar o fio central de todos os pedaços, ainda quente.
3. Regar com azeite e esfriar em assadeira.

**Observações:** Tirar a fibra de 100% dos pedaços. Aqui a mandioca fica em pedaços, não vira purê.

#### Batata rústica assada

**Fator: 1.400 g de batata inglesa crua com casca por 1 kg pronto · 1 kg cru rende 0.71 kg · perde 29%**

| Ingrediente | 1 kg pronto |
|---|---|
| Batata inglesa crua com casca | 1,400 kg |
| Páprica defumada | 12 g |
| Lemon pepper | 12 g |
| Azeite | 45 ml |
| Sal | 12 g |

**Tempos:** Forno 200 °C por 35–40 min, virando na metade

1. Lavar a batata e cortar em gomos com casca, de tamanho uniforme.
2. Temperar com azeite, sal, alho e páprica.
3. Assar em assadeira sem sobrepor, virando na metade do tempo.
4. Resfriar em camada fina.

**Observações:** Usar batata firme (ágata ou monalisa), nunca a farinhenta. Gomo irregular assa desigual: cortar todos do mesmo tamanho.

#### Batata sauté

**Fator: 1.350 g de batata baby por 1 kg pronto · 1 kg cru rende 0.74 kg**

| Ingrediente | 1 kg pronto |
|---|---|
| Batata baby (inteira ou em metades, com casca) | 1,350 kg |
| Óleo de soja ou algodão | 22,5 ml |
| Margarina com sal ou manteiga | 22,5 g |
| Sal | 11,3 g |
| Salsinha fresca picada | 16,8 g |

**Tempos:** Fervura: até ficar al dente, ainda firme Salteado: 3–5 minutos até dourar

1. Cortar a batata descascada em cubos ou rodelas médios e uniformes.
2. Ferver em água com sal apenas até ficar al dente — a batata precisa sair firme, porque ainda vai à frigideira.
3. Escorrer e deixar secar bem, para não espirrar na gordura.
4. Aquecer a frigideira com o óleo e a margarina juntos — o óleo evita que a manteiga queime.
5. Saltear até dourar por fora, mexendo pouco para não quebrar os cubos.
6. Finalizar com salsinha fresca fora do fogo e ajustar o sal.

**Observações:** Sempre feita com batata baby , usada com casca. Não substituir por batata inglesa comum. A batata sauté da casa é sempre feita com batata baby , usada com casca. Não substituir por batata inglesa comum — o corte, o ponto e o visual do prato mudam. A batata perde 15 a 20% do peso no processo: retém água na fervura, mas perde bastante umidade ao dourar na frigideira. Batata cozida demais desmancha na frigideira. O ponto da fervura é firme. Óleo + manteiga juntos: a manteiga sozinha queima antes de a batata dourar.

**Histórico de ajustes:**
- 21/12/2026: 1.667 → 1.350 g/kg (-19%) · 40 P7: 3,3 kg de batata baby crua renderam ~3,1 kg (39 P7, ~1.060 g/kg); em 11/12 tinha dado 1.667. Meio-termo com folga escolhido pelo João Todos os ingredientes proporcionais.
- 11/12/2026: 1.200 → 1.667 g/kg (+39%) · 50 P7 planejadas: a batata sauté rendeu só para 36 (faltou para 14). 4,8 kg de batata baby renderam 2,88 kg. Todos os ingredientes proporcionais.

#### Batata sauté (SG/SL)

**Fator: 1.350 g de batata baby por 1 kg pronto · 1 kg cru rende 0.74 kg**

| Ingrediente | 1 kg pronto |
|---|---|
| Batata baby | 1,350 kg |
| Azeite | 45 ml |
| Sal | 11,3 g |
| Salsinha | 16,8 g |

**Tempos:** Forno ou frigideira até dourar

1. Lavar a batata baby e deixar com casca.
2. Temperar com azeite, sal e salsinha.
3. Dourar em forno quente ou frigideira, sem margarina.

**Observações:** VERSÃO SEM LÁCTEOS: só azeite. Dourado vem mais devagar sem a margarina. Registro: 1200 g de batata baby por kg pronto · ficha criada em produção personalizada/semanal (11/2026) · estimado, ainda não aferido

**Histórico de ajustes:**
- 21/12/2026: 1.667 → 1.350 g/kg (-19%) · 40 P7: 3,3 kg de batata baby crua renderam ~3,1 kg (39 P7, ~1.060 g/kg); em 11/12 tinha dado 1.667. Meio-termo com folga escolhido pelo João Todos os ingredientes proporcionais.
- 11/12/2026: 1.200 → 1.667 g/kg (+39%) · Mesmo ajuste da batata sauté comum (P7 de 11/12). Todos os ingredientes proporcionais.

#### Batata-doce assada

**Fator: 1.470 g de batata-doce crua com casca por 1 kg pronto · 1 kg cru rende 0.68 kg · perde 32%**

| Ingrediente | 1 kg pronto |
|---|---|
| Batata-doce crua, inteira e com casca | 1,470 kg |

**Tempos:** Forno: ≈ 50 minutos a 200 °C

1. Lavar bem as batatas e assá-las inteiras e com casca, sem cortar.
2. Forno a 200 °C por cerca de 50 minutos, até ficarem macias ao espetar.
3. Deixar amornar, cortar em rodelas ou pedaços no padrão da marmita e resfriar completamente.

**Observações:** Assar inteira e com casca concentra o açúcar natural e evita perda de umidade — é o que dá o sabor da preparação. Cortar só depois de assada. Batata cortada antes resseca e escurece nas bordas. Padronizar o calibre das batatas na compra: peças de tamanhos muito diferentes não assam no mesmo tempo. Registro: 1470 g de batata-doce com casca por kg assada · perda de 32% (1 kg cru rende 0,68 kg) · ajustado em 30/11/2026 pela L7 (estimado, confirmar pesando)

**Histórico de ajustes:**
- nov/2026: 1.500 g/kg → 2.727 g/kg · Lote para 40 P4 rendeu 22.
- nov/2026: 2.727 g/kg → 1.176 g/kg · Definido pela operação: a batata-doce perde só 15%. Desfaz o ajuste anterior.
- 30/11/2026: fator +25% · L7 de 30/11: pedidas 50, montadas 40 (faltou batata-doce assada). Perda passa de 15% para 32%. Assumido faltante de 20%; confirmar pesando o
- lote.

#### Berinjela refogada

**Fator: 1.400 g de berinjela crua por 1 kg pronto · 1 kg cru rende 0.71 kg · perde 29%**

| Ingrediente | 1 kg pronto |
|---|---|
| Berinjela crua | 1,400 kg |
| Alho amassado | 10 g |
| Azeite | 30 ml |
| Sal | 10 g |
| Orégano | 2g |

**Tempos:** Refogado 4–5 min em fogo alto, em levas

1. Cortar a berinjela em cubos médios, com casca.
2. Refogar em frigideira bem quente com azeite e alho, em levas, até dourar por fora.
3. Temperar com sal e orégano no final e espalhar em assadeira fria.

**Observações:** Absorve muito óleo: frigideira bem quente e levas pequenas. Fator 1,4 kg cru por quilo, estimado. Registro: 1400 g de berinjela crua por kg pronto · ficha criada em produção personalizada/semanal (11/2026) · estimado, ainda não aferido

#### Beterraba cozida em cubos

**Fator: 1.250 g de beterraba crua com casca por 1 kg pronto · 1 kg cru rende 0.80 kg · perde 20%**

| Ingrediente | 1 kg pronto |
|---|---|
| Beterraba crua com casca | 1,250 kg |
| Sal | 8g |
| Azeite | 12 ml |

**Tempos:** Cozimento 30–40 min com casca

1. Cozinhar a beterraba inteira e com casca até macia.
2. Descascar ainda morna.
3. Cortar em cubos, temperar com sal e azeite e esfriar.

**Observações:** Cozinhar com casca preserva a cor. A beterraba tinge: cortar por último, em tábua separada. Registro: 1250 g de beterraba crua com casca por kg pronto · ficha criada em produção personalizada/semanal (11/2026) · estimado, ainda não aferido

#### Brócolis branqueado

**Fator: 1.040 g de brócolis em floretes (já limpo) por 1 kg pronto · 1 kg cru rende 0.96 kg**

| Ingrediente | 1 kg pronto |
|---|---|
| Brócolis em floretes já limpos | 1,040 kg |
| Sal para a água | 9 g |
| Azeite | 9 ml |
| Alho amassado (opcional) | 7,2 g |

**Tempos:** Branqueamento: 2–3 minutos Choque em água gelada: imediato

1. Separar os floretes em tamanho uniforme, mantendo um pedaço curto de talo.
2. Branquear em água fervente bem salgada por 2 a 3 minutos, até o verde ficar vivo e o talo al dente.
3. Dar choque imediato em água com gelo.
4. Escorrer muito bem e regar com fio de azeite (e alho, se a marmita pedir refogado).

**Observações:** Brócolis é o vegetal que mais entrega ponto errado na marmita. Passou de 3 minutos, amarela e amolece. O choque térmico é o que trava a cor. Sem gelo, o verde vira oliva no congelamento. Fator de correção travado em 1,20: para cada quilo de florete limpo, comprar 1,2 kg de brócolis bruto. Número informado pela operação.

**Histórico de ajustes:**
- 09/12/2026: 1.150 → 1.040 g/kg (-10%) · Quarta 09/12: 40 H1 + 46 P10 e sobraram 100 g (rendeu 3,54 kg com 3,68 kg de floretes). Todos os ingredientes proporcionais.

#### Caldo (creme) de batata inglesa

**Fator: 513 g de batata inglesa crua descascada por 1 kg pronto · 1 kg cru rende 1.95 kg · ganha 95%**

| Ingrediente | 1 kg pronto |
|---|---|
| Batata inglesa crua já descascada | 513 g |
| Água (ou caldo pronto, sem alho-poró) | 256,5 ml |
| Cebola picada | 36,9 g |
| Alho amassado | 7,2 g |
| Azeite | 10,8 ml |
| Creme de leite | 36,9 g |
| Sal | 9g |

**Tempos:** Cozimento até desmanchar · mixer

1. Refogar cebola e alho no azeite.
2. Cozinhar a batata com a água até desmanchar.
3. Bater, acertar o sal e incorporar o creme de leite com o fogo desligado.
4. Esfriar em assadeira rasa.

**Observações:** O creme de leite estabiliza no congelamento: não retirar. Lote para 35 rendeu 43; fichas recalibradas em set/2026.

**Histórico de ajustes:**
- set/2026: — → 570 g batata/kg · Lote para 35 rendeu 43.
- set/2026: 100% → 90% (−10%) · Estavam sobrando. Tudo reduzido em 10%, inclusive manteiga, creme de leite, sal e água.

#### Caldo (creme) de moranga cabotiá

**Fator: 1.303 g de moranga cabotiá com casca por 1 kg pronto · 1 kg cru rende 0.77 kg**

| Ingrediente | 1 kg pronto |
|---|---|
| Moranga cabotiá com casca | 1303 g |
| Água (ou caldo pronto, sem alho-poró) | 579 ml |
| Cebola picada | 72,4 g |
| Alho amassado | 14,5 g |
| Azeite | 21,7 ml |
| Sal | 17,4 g |
| Noz-moscada | 1,4 g |

**Tempos:** Cozimento ≈ 20 min · mixer

1. Refogar cebola e alho no azeite.
2. Cozinhar a moranga com a água até desmanchar.
3. Bater no mixer, temperar com sal e noz-moscada e esfriar em assadeira rasa.

**Observações:** Sai mais ralo que o ponto de servir: engrossa no freezer. Nunca embalar quente. Redução de 10% aplicada em set/2026.

**Histórico de ajustes:**
- 11/12/2026: 810 → 1.303 g/kg (+61%) · 30 C2 planejadas: com 7,78 kg de moranga + 2 kg de complemento (9,78 kg) saíram só 25 C2 (7,5 kg de caldo). O fator antigo pedia moranga de menos. Todos os ingredientes proporcionais.
- set/2026: 100% → 90% (−10%) · Estavam sobrando. Tudo reduzido em 10%, inclusive manteiga, creme de leite, sal e água.

#### Cenoura grelhada em palito

**Fator: 1.120 g de cenoura descascada por 1 kg pronto · 1 kg cru rende 0.89 kg · perde 11%**

| Ingrediente | 1 kg pronto |
|---|---|
| Cenoura descascada | 1,120 kg |
| Azeite | 15 ml |
| Sal | 8g |

**Tempos:** Frigideira: 2–3 minutos, só para grelhar levemente

1. Descascar e cortar a cenoura em palitos uniformes.
2. Aquecer a frigideira com um fio de azeite.
3. Passar os palitos rapidamente para dar uma leve grelhada, cerca de 2 a 3 minutos.
4. Temperar com sal e espalhar em assadeira para esfriar.

**Observações:** Este é o preparo-padrão de cenoura para todas as marmitas do cardápio. Dois a três minutos, não mais. A cenoura precisa sair crocante — ela amolece no reaquecimento. Palitos uniformes garantem que o lote inteiro fique no mesmo ponto.

#### Couve refogada (sem farofa)

**Fator: 1.430 g de couve-manteiga crua por 1 kg pronto · 1 kg cru rende 0.70 kg · perde 30%**

| Ingrediente | 1 kg pronto |
|---|---|
| Couve-manteiga crua | 1,430 kg |
| Azeite ou manteiga | 30,8 ml |
| Alho amassado | 15,4 g |
| Sal (só no final) | 12,1 g |

**Tempos:** Refogado 1–2 min no máximo

1. Cortar a couve fina.
2. Refogar em fogo alto com azeite e alho por 1 a 2 minutos.
3. Espalhar em assadeira fria e salgar só no fim.

**Observações:** Sal no início faz a couve soltar água. Receita +10% (ajuste de out/2026).

**Histórico de ajustes:**
- out/2026: 930 g / 1.300 g couve/kg → 1.023 g / 1.430 g couve/kg (+10%) · Pedido da operação: subir 10% sempre que houver couve.

#### Couve refogada com farofa

**Fator: 1.023 g de couve-manteiga crua em maço por 1 kg pronto · 1 kg cru rende 0.98 kg · perde 2%**

| Ingrediente | 1 kg pronto |
|---|---|
| Couve-manteiga crua (em maço) | 1,023 kg |
| Farofa pronta (ver ficha própria) | 314,6 g |
| Azeite ou manteiga | 22 ml |
| Alho amassado | 11 g |
| Sal (só no final) | 8,8 g |

**Tempos:** Refogado: 1–2 minutos no máximo

1. Lavar, secar e cortar a couve bem fina.
2. O 'susto' no fogo (1 a 2 minutos): aquecer bem a frigideira com azeite ou manteiga e alho. Jogar a couve e mexer constantemente por apenas 1 a 2 minutos no máximo. Ela deve apenas murchar levemente e ganhar uma cor verde bem viva. Desligar o fogo imediatamente.
3. Cortar o calor: retirar a couve da panela quente e espalhá-la em prato ou assadeira fria. Se ficar na panela, o calor residual continua cozinhando o vegetal.
4. Cuidado com o sal: adicionar o sal somente no final do refogado.
5. Incorporar a farofa ao final da preparação, na proporção de 400 g de farofa para cada quilo de couve refogada.

**Observações:** Divisão na folha de produção: 69% couve · 31% farofa Ajuste de 10/2026: quantidades aumentadas em 10% — a produção estava saindo curta. Sal no início faz a couve soltar muita água e acumular líquido no fundo da marmita congelada. Sal só no fim. Um a dois minutos de fogo, e olho no relógio. Couve passada do ponto escurece e fica amarga. Atenção ao fator desta preparação: o rendimento final considera couve refogada já com a farofa incorporada . Por isso, para 1 kg de produto pronto usam-se 930 g de couve crua + 286 g de farofa (e não 1,3 kg de couve).

**Histórico de ajustes:**
- out/2026: 930 g / 1.300 g couve/kg → 1.023 g / 1.430 g couve/kg (+10%) · Pedido da operação: subir 10% sempre que houver couve.

#### Couve-flor branqueada

**Fator: 1.150 g de couve-flor em floretes limpos por 1 kg pronto · 1 kg cru rende 0.87 kg · perde 13%**

| Ingrediente | 1 kg pronto |
|---|---|
| Couve-flor em floretes limpos | 1,150 kg |
| Sal para a água | 10 g |
| Azeite | 10 ml |

**Tempos:** Branqueamento 2–3 min · choque em água gelada

1. Separar floretes uniformes.
2. Branquear 2 a 3 minutos em água salgada.
3. Choque imediato em água com gelo e escorrer muito bem.

**Observações:** Passou de 3 minutos, esfarela. Escorrer a fundo: retém água entre os floretes. Registro: 1150 g de couve-flor em floretes limpos por kg pronto · ficha criada em produção personalizada/semanal (11/2026) · estimado, ainda não aferido

#### Ervilha e milho (in natura congelados)

**Fator: 1.000 g de ervilha / milho congelados por 1 kg pronto · 1 kg cru rende 1.00 kg · ganha 0%**

| Ingrediente | 1 kg pronto |
|---|---|
| Ervilha ou milho in natura congelados | 1,000 kg |

**Tempos:** Sem cocção adicional: usar direto da embalagem

1. A ervilha e o milho são usados como vêm no pacote in natura congelado, sem cocção adicional.
2. Porcionar direto na marmita, ainda gelados.

**Observações:** Não descongelar antes de porcionar. Descongelar e recongelar cria cristais de gelo e amolece o grão. FC 1,00: o cálculo de compra é direto — 1 kg comprado é 1 kg porcionado.

#### Moranga cabotiá refogada em cubos

**Fator: 1.500 g de moranga cabotiá com casca por 1 kg pronto · 1 kg cru rende 0.67 kg · perde 33%**

| Ingrediente | 1 kg pronto |
|---|---|
| Moranga cabotiá com casca | 1,500 kg |
| Manteiga ou azeite | 25 ml |
| Alho amassado | 10 g |
| Noz-moscada | 1g |
| Sal | 12 g |

**Tempos:** Cozimento em cubos: 8–10 minutos, até macia mas inteira Refogado: 2–3 minutos

1. Descascar e cortar a moranga em cubos médios e uniformes.
2. Cozinhar em água fervente por 8 a 10 minutos, até ficar macia mas ainda inteira. Escorrer bem.
3. Refogar rapidamente com alho na manteiga ou azeite, por 2 a 3 minutos, temperando com sal e noz-moscada.
4. Espalhar em assadeira e esfriar rápido para não continuar cozinhando.

**Observações:** Cubos passados do ponto viram purê na marmita. Cozinhar até macia, nunca até desmanchar. Refogado é acabamento, não cocção. A moranga já sai cozida da água. Verificar com a produção qual versão vai em cada marmita (L8 e H3 pedem 'moranga'): purê ou cubos refogados. Este manual mantém as duas fichas com o mesmo fator de rendimento.

#### Pimentão e cebola grelhados

**Fator: 1.250 g de pimentão e cebola crus limpos por 1 kg pronto · 1 kg cru rende 0.80 kg · perde 20%**

| Ingrediente | 1 kg pronto |
|---|---|
| Cebola em cubos | 625 g |
| Pimentão em cubos | 625 g |
| Óleo | 20 ml |
| Sal | 10 g |

**Tempos:** Chapa ou frigideira bem quente, 3–4 min

1. Cortar pimentão e cebola em tiras.
2. Grelhar em fogo alto, em levas, até dourar nas pontas.
3. Salgar no final e resfriar em assadeira.

**Observações:** Não cozinhar até amolecer: termina no reaquecimento.

#### Purê de aipim (SG/SL)

**Fator: 1.000 g de mandioca limpa congelada por 1 kg pronto · 1 kg cru rende 1.00 kg · ganha 0%**

| Ingrediente | 1 kg pronto |
|---|---|
| Mandioca limpa e congelada | 1,000 kg |
| Azeite | 40 ml |
| Alho amassado | 10 g |
| Sal | 12 g |

**Tempos:** Pressão 15–20 min

1. Cozinhar o ingrediente principal até desmanchar.
2. Escorrer bem e amassar.
3. Bater com azeite, alho e um pouco da água do cozimento até cremoso; esfriar em assadeira rasa.

**Observações:** VERSÃO SEM LÁCTEOS: azeite no lugar de manteiga, leite e creme de leite. Utensílios separados da produção comum. Registro: 1000 g de mandioca limpa congelada por kg pronto · ficha criada em produção personalizada/semanal (11/2026) · estimado, ainda não aferido

#### Purê de aipim (mandioca)

**Fator: 1.000 g de mandioca limpa e congelada por 1 kg pronto · 1 kg cru rende 1.00 kg · ganha 0%**

| Ingrediente | 1 kg pronto |
|---|---|
| Mandioca limpa e congelada | 1,000 kg |
| Creme de leite | 50 g |
| Margarina ou manteiga | 40 g |
| Leite morno | 150 ml |
| Alho amassado | 10 g |
| Sal | 12 g |

**Tempos:** Panela de pressão: 15–20 minutos após pegar pressão

1. Cozinhar a mandioca na panela de pressão com água e uma pitada de sal até ficar bem macia, quase desmanchando — cerca de 15 a 20 minutos após pegar pressão.
2. Limpeza rápida: escorrer a água e, ainda bem quente, retirar o fio central rígido (fibra) de todos os pedaços. Com ela morna, passar no processador.
3. Refogado base: em uma panela em fogo baixo, derreter a manteiga e adicionar o alho.
4. Finalização: adicionar a mandioca espremida, o leite morno e o creme de leite. Mexer vigorosamente em fogo baixo até virar uma massa homogênea, brilhante e que desgrude levemente do fundo da panela.

**Observações:** Retirar o fio central de todos os pedaços, sem exceção. Uma fibra que passe estraga a experiência da marmita inteira. Leite morno, nunca gelado. Leite frio no purê quente empelota a massa. Resfriamento obrigatório: nunca tampar ou congelar o purê quente. Isso gera vapor, que vira cristais de gelo e deixa o purê aguado ao descongelar. Deixar esfriar completamente em temperatura ambiente.

#### Purê de batata (SG/SL)

**Fator: 1.080 g de batata inglesa crua descascada por 1 kg pronto · 1 kg cru rende 0.93 kg · perde 7%**

| Ingrediente | 1 kg pronto |
|---|---|
| Batata inglesa crua já descascada | 1,080 kg |
| Azeite | 45 ml |
| Alho amassado | 7g |
| Sal | 11 g |

**Tempos:** Cozimento até desmanchar

1. Cozinhar o ingrediente principal até desmanchar.
2. Escorrer bem e amassar.
3. Bater com azeite, alho e um pouco da água do cozimento até cremoso; esfriar em assadeira rasa.

**Observações:** VERSÃO SEM LÁCTEOS: azeite no lugar de manteiga, leite e creme de leite. Utensílios separados da produção comum. Registro: 1080 g de batata inglesa crua descascada por kg pronto · ficha criada em produção personalizada/semanal (11/2026) · estimado, ainda não aferido

#### Purê de batata inglesa

**Fator: 732 g de batata inglesa crua descascada por 1 kg pronto · 1 kg cru rende 1.37 kg**

| Ingrediente | 1 kg pronto |
|---|---|
| Batata inglesa crua já descascada | 0,732 kg |
| Manteiga gelada | 36,5 g |
| Creme de leite UHT | 61 g |
| Sal | 7,3 g |
| Alho amassado | 4,9 g |

**Tempos:** Cozimento: até a batata desmanchar ao espetar

1. Cozinhar a batata descascada em água com sal até ficar bem macia.
2. Escorrer completamente e, ainda quente na panela com o fogo desligado, adicionar a manteiga gelada e passar pelo espremedor.
3. Adicionar o creme de leite e continuar batendo bem. O creme de leite industrializado (de caixinha ou lata) contém estabilizantes naturais que ajudam a manter a textura unida mesmo após o congelamento.
4. Passar no mixer até obter textura cremosa e lisa. Temperar com sal e alho.
5. Espalhar em assadeira rasa e esfriar completamente antes de porcionar.

**Observações:** Ajuste de 09/2026: quantidades reduzidas em 10% por sobra em produção real. O creme de leite não é sabor, é estabilizante. É ele que impede o purê de separar água no descongelamento — não retirar da receita. Manteiga gelada na batata quente cria a emulsão correta; manteiga derretida deixa o purê oleoso. Escorrer a batata a fundo. Água residual é a causa número um de purê aguado depois do freezer.

**Histórico de ajustes:**
- 30/12/2026: 659 → 732 g/kg (+11%) · 30/12: 50 P13 pedidas, faltou purê para 5 (9,885 kg de batata renderam 13,5 kg). Todos os ingredientes proporcionais.
- 18/12/2026: 960 → 659 g/kg (-31%) · sexta (Duda DU4): sobraram ~800 g (1,68 kg de batata renderam 2,55 kg) Todos os ingredientes proporcionais.
- 09/12/2026: 1.080 → 960 g/kg (-11%) · 40 P13 planejadas: saíram 45, sem sobra de purê (rendeu 13,5 kg com 12,96 kg de batata). Todos os ingredientes proporcionais.
- set/2026: 100% → 90% (−10%) · Estavam sobrando. Tudo reduzido em 10%, inclusive manteiga, creme de leite, sal e água.

#### Purê de batata-doce

**Fator: 1.200 g de batata-doce crua descascada por 1 kg pronto · 1 kg cru rende 0.83 kg · perde 17%**

| Ingrediente | 1 kg pronto |
|---|---|
| Batata-doce crua já descascada | 1,200 kg |
| Leite | 40 ml |
| Sal | 12 g |
| Alho amassado | 8g |
| Canela em pó | 1g |

**Tempos:** Cozimento: ≈ 40 minutos, até ficar bem macia

1. Cozinhar a batata-doce descascada por cerca de 40 minutos, até ficar bem macia.
2. Escorrer completamente.
3. Levar ao mixer com o leite, sal, alho e uma pitada de canela, batendo até obter um purê bem liso.
4. Espalhar em assadeira rasa e esfriar por completo antes de porcionar.

**Observações:** A canela é uma pitada, não um sabor dominante — 1 g por quilo é o teto. Purê tem que sair liso. Grumos de batata-doce endurecem no congelamento. Resfriar completamente destampado antes de embalar.

#### Purê de batata-doce (SG/SL)

**Fator: 1.200 g de batata-doce crua descascada por 1 kg pronto · 1 kg cru rende 0.83 kg · perde 17%**

| Ingrediente | 1 kg pronto |
|---|---|
| Batata-doce crua descascada | 1,200 kg |
| Azeite | 20 ml |
| Alho amassado | 8g |
| Sal | 12 g |

**Tempos:** Cozimento até macia

1. Cozinhar o ingrediente principal até desmanchar.
2. Escorrer bem e amassar.
3. Bater com azeite, alho e um pouco da água do cozimento até cremoso; esfriar em assadeira rasa.

**Observações:** VERSÃO SEM LÁCTEOS: azeite no lugar de manteiga, leite e creme de leite. Utensílios separados da produção comum. Registro: 1200 g de batata-doce crua descascada por kg pronto · ficha criada em produção personalizada/semanal (11/2026) · estimado, ainda não aferido

#### Purê de mandioquinha (batata-baroa)

**Fator: 1.200 g de mandioquinha crua descascada por 1 kg pronto · 1 kg cru rende 0.83 kg · perde 17%**

| Ingrediente | 1 kg pronto |
|---|---|
| Mandioquinha crua descascada | 1,200 kg |
| Leite morno | 80 ml |
| Manteiga | 40 g |
| Sal | 12 g |
| Alho amassado | 8g |

**Tempos:** Cozimento até desmanchar

1. Cozinhar a mandioquinha descascada em água com sal até desmanchar.
2. Escorrer e amassar ainda quente.
3. Incorporar manteiga e leite até cremoso e esfriar.

**Observações:** Fator 1,2 kg cru por quilo (perde 17%), ainda não medido.

#### Purê de moranga cabotiá

**Fator: 1.133 g de moranga cabotiá com casca por 1 kg pronto · 1 kg cru rende 0.88 kg**

| Ingrediente | 1 kg pronto |
|---|---|
| Moranga cabotiá com casca | 1,133 kg |
| Manteiga | 30,2 g |
| Noz-moscada | 0,8 g |
| Sal | 9,1 g |
| Alho amassado | 6 g |

**Tempos:** Cozimento: ≈ 20 minutos na água já fervendo, até ficar macia

1. Cortar a moranga em pedaços e cozinhar na água já fervendo até ficar macia, cerca de 20 minutos.
2. Escorrer muito bem — moranga retém bastante água.
3. Bater no mixer com a manteiga, uma pitada de noz-moscada, o sal e o alho até obter purê liso.
4. Espalhar em assadeira rasa para esfriar completamente antes de porcionar.

**Observações:** Ajuste de 09/2026: quantidades reduzidas em 10% por sobra em produção real. Escorrer a moranga a fundo antes de bater. Purê aguado vira poça no fundo da marmita depois de descongelado. Nunca embalar o purê quente. O vapor vira cristais de gelo e o purê descongela aguado. O fator 1,5 kg → 1 kg já inclui casca e sementes. Pesar a moranga inteira na entrada.

**Histórico de ajustes:**
- 08/12/2026: 1.350 → 1.133 g/kg (-16%) · 40 L8: saíram 36 e sobrou 1,4 kg (rendeu 5,72 kg com 6,48 kg de moranga). Todos os ingredientes proporcionais.
- set/2026: 100% → 90% (−10%) · Estavam sobrando. Tudo reduzido em 10%, inclusive manteiga, creme de leite, sal e água.

#### Purê de moranga cabotiá (SG/SL)

**Fator: 1.133 g de moranga cabotiá com casca por 1 kg pronto · 1 kg cru rende 0.88 kg**

| Ingrediente | 1 kg pronto |
|---|---|
| Moranga cabotiá com casca | 1,133 kg |
| Azeite | 30,2 ml |
| Alho amassado | 5,9 g |
| Sal | 9,2 g |

**Tempos:** Cozimento até macia

1. Cozinhar o ingrediente principal até desmanchar.
2. Escorrer bem e amassar.
3. Bater com azeite, alho e um pouco da água do cozimento até cremoso; esfriar em assadeira rasa.

**Observações:** VERSÃO SEM LÁCTEOS: azeite no lugar de manteiga, leite e creme de leite. Utensílios separados da produção comum. Registro: 1350 g de moranga cabotiá com casca por kg pronto · ficha criada em produção personalizada/semanal (11/2026) · estimado, ainda não aferido

**Histórico de ajustes:**
- 08/12/2026: 1.350 → 1.133 g/kg (-16%) · Mesmo ajuste do purê de moranga comum (L8 de 08/12). Todos os ingredientes proporcionais.
- set/2026: 100% → 90% (−10%) · Estavam sobrando. Tudo reduzido em 10%, inclusive manteiga, creme de leite, sal e água.

#### Repolho refogado

**Fator: 1.400 g de repolho cru por 1 kg pronto · 1 kg cru rende 0.71 kg · perde 29%**

| Ingrediente | 1 kg pronto |
|---|---|
| Repolho cru fatiado fino | 1,400 kg |
| Lemon pepper | 12 g |
| Azeite | 20 ml |

**Tempos:** Refogado 2–3 min em fogo alto

1. Fatiar o repolho fino e uniforme.
2. Refogar em fogo alto com azeite, 2 a 3 minutos, só até murchar.
3. Salgar no final e espalhar em assadeira fria.

**Observações:** Repolho solta muita água: fogo alto e pouco tempo.

#### Repolho roxo refogado

**Fator: 1.400 g de repolho roxo cru por 1 kg pronto · 1 kg cru rende 0.71 kg · perde 29%**

| Ingrediente | 1 kg pronto |
|---|---|
| Repolho roxo cru fatiado fino | 1,400 kg |
| Lemon pepper | 12 g |
| Azeite | 20 ml |

**Tempos:** Refogado 2–3 min em fogo bem alto

1. Fatiar o repolho roxo fino e uniforme.
2. Refogar em fogo bem alto 2 a 3 minutos, só até murchar.
3. Temperar com lemon pepper e espalhar em assadeira fria.

**Observações:** Solta pigmento: porcionar separado de purês claros. Fator 1,4 kg cru por quilo pronto, herdado do repolho comum. Registro: 1400 g de repolho roxo cru por kg pronto · ficha criada em produção personalizada/semanal (11/2026) · estimado, ainda não aferido

#### Seleta de legumes

**Fator: 1.000 g de mix de legumes por 1 kg pronto · 1 kg cru rende 1.00 kg · ganha 0%**

| Ingrediente | 1 kg pronto |
|---|---|
| Ervilha in natura congelada | 250 g |
| Milho in natura congelado | 250 g |
| Vagem cozida (ver ficha própria) | 250 g |
| Cenoura grelhada em cubos (ver ficha própria) | 250 g |

**Tempos:** Sem cocção adicional: montagem por mistura dos componentes já prontos

1. Usar milho e ervilha in natura, já comprados prontos e congelados.
2. Preparar a vagem e a cenoura conforme as fichas próprias (cenoura em cubos para esta aplicação).
3. Fazer a mistura proporcional dos quatro componentes, 250 g de cada por quilo de seleta.
4. Manter tudo frio durante a mistura.

**Observações:** Todos os componentes entram frios e escorridos. Um único componente morno aquece o conjunto e gera condensação. Padronizar o corte da cenoura em cubos do mesmo tamanho da ervilha e do milho, para a seleta ter aparência uniforme.

#### Tomate e cebola em rodelas

**Fator: 1.000 g de tomate + cebola por 1 kg pronto · 1 kg cru rende 1.00 kg · ganha 0%**

| Ingrediente | 1 kg pronto |
|---|---|
| Tomate maduro em rodelas | 625 g |
| Cebola em rodelas | 375 g |
| Azeite | 15 ml |
| Sal | 6g |
| Orégano | 3g |

**Tempos:** Sem cocção — cortado cru na montagem

1. Cortar tomate e cebola em rodelas finas e uniformes.
2. Temperar com azeite, sal e orégano na hora da montagem.

**Observações:** Cortar no dia da montagem: rodela cortada antes solta água. Tirar o miolo aquoso do tomate.

#### Vagem cozida

**Fator: 1.000 g de vagem crua por 1 kg pronto · 1 kg cru rende 1.00 kg · ganha 0%**

| Ingrediente | 1 kg pronto |
|---|---|
| Vagem crua, sem as pontas, cortada em 3 cm | 1,000 kg |
| Sal para a água | 10 g |
| Azeite | 10 ml |

**Tempos:** Branqueamento 4–5 min · choque em água gelada

1. Tirar as pontas e cortar em pedaços de 3 cm.
2. Branquear em água fervente salgada por 4 a 5 minutos.
3. Choque térmico imediato e escorrer muito bem.

**Observações:** Passou do ponto, escurece e amolece no congelamento.


### Molhos e bases

#### Caldo de legumes caseiro

**Fator: 500 g de aparas e legumes por 1 kg pronto · 1 kg cru rende 2.00 kg · ganha 100%**

| Ingrediente | 1 kg pronto |
|---|---|
| Cebola com casca | 150 g |
| Cenoura | 150 g |
| Talos de salsão / aparas de alho-poró | 150 g |
| Alho | 20 g |
| Água | 1,2 L |
| Folha de louro | 1 un |
| Sal | 8g |

**Tempos:** Fervura branda: 35–45 minutos

1. Levar todos os ingredientes à água fria e aquecer até fervura branda.
2. Cozinhar destampado por 35 a 45 minutos, sem deixar ferver forte.
3. Coar e manter quente — o caldo do risoto precisa entrar fervente na panela.
4. O que sobrar pode ser resfriado rapidamente e congelado em porções.

**Observações:** O caldo entra sempre fervente no risoto. Caldo frio derruba a temperatura da panela e o arroz solta amido errado. Não ferver forte. Fervura violenta turva o caldo e concentra amargor. Ficha proposta: os risotos do cardápio pedem caldo de legumes sem ficha própria. Padronizar esta receita e produzi-la junto com o mise en place da semana.

#### Farofa da casa

**Fator: 700 g de farinha de mandioca por 1 kg pronto · 1 kg cru rende 1.43 kg · ganha 43%**

| Ingrediente | 1 kg pronto |
|---|---|
| Farinha de mandioca | 700 g |
| Manteiga ou margarina | 150 g |
| Cebola picada bem fina | 100 g |
| Alho amassado | 20 g |
| Sal | 10 g |

**Tempos:** Refogado: 3–4 minutos Tosta da farinha: 5–7 minutos em fogo baixo

1. Derreter a manteiga e refogar cebola e alho até dourarem.
2. Adicionar a farinha de mandioca aos poucos, mexendo sempre, e tostar em fogo baixo por 5 a 7 minutos.
3. Temperar com sal e esfriar completamente antes de misturar à couve.

**Observações:** A farofa entra fria e no final da preparação da couve. Farofa quente sobre a couve continua cozinhando o vegetal. Tostar em fogo baixo. Fogo alto queima a farinha e amarga o lote. Ficha proposta: validar a receita da farofa da casa e travar o rendimento.

#### Molho bechamel (molho branco)

**Fator: 944 g de leite integral por 1 kg pronto · 1 kg cru rende 1.06 kg**

| Ingrediente | 1 kg pronto |
|---|---|
| Leite integral | 0,944 L |
| Farinha de trigo | 37,8 g |
| Manteiga ou margarina | 56,6 g |
| Noz-moscada | 0,9 g |
| Sal | 9,4 g |

**Tempos:** Cozimento do roux: 2 minutos Molho: até engrossar + 3 minutos

1. Derreter a manteiga em fogo baixo e incorporar a farinha de trigo, mexendo por 2 minutos para cozinhar o roux sem dourar.
2. Adicionar o leite aos poucos, mexendo sem parar com fouet para não empelotar.
3. Cozinhar em fogo médio até engrossar e deixar mais 3 minutos para sumir o gosto de farinha crua.
4. Temperar com sal e uma pitada de noz-moscada.
5. Espalhar em recipiente raso e esfriar rapidamente, com filme em contato para não criar película.

**Observações:** Ajuste de 13/10/2026: receita aumentada em 22,7% — faltou molho para 10 L2. O molho reduz mais do que a ficha previa. Molho branco de marmita congelada tem que sair mais ralo que o convencional — ele engrossa muito no freezer. A farinha é o estabilizador que impede o molho de talhar no degelo. Não reduzir a quantidade. Filme plástico em contato com a superfície durante o resfriamento evita a formação de nata. Registro: Receita +22,7% · aferido em produção real: faltou molho para 10 L2 (13/10/2026)

**Histórico de ajustes:**
- 09/12/2026: 1.000 → 944 g/kg (-6%) · 46 P10 + 600 g de sobra (500 g + 100 g no fusilli) = 5,2 kg com 4,908 L de leite (folha impressa com o fator antigo). Confirma a redução de 07/12. Todos os ingredientes proporcionais.
- out/2026: 1.000 ml leite/kg → 1.227 ml leite/kg (+22,7%) · Faltou molho para 10 das 50 L2. Todos os ingredientes proporcionais.
- 07/12/2026: 1.227 ml leite/kg → 1.000 ml leite/kg (−18,5%) · 50 L2: 4,295 L de leite e sobraram 2,3 L de molho. A conta direta daria 740 ml/kg, abaixo do peso dos próprios ingredientes (o molho não pode pesar mais do que leva), então a sobra indica porção menor que 70 g. Fator voltou ao valor de antes de out/2026; conferir a concha de 70 g na L2.

#### Molho de strogonoff (carne)

**Fator: 628 ml de leite integral por 1 kg pronto · 1 kg cru rende 1.59 kg**

| Ingrediente | 1 kg pronto |
|---|---|
| Leite integral | 629 ml |
| Farinha de trigo | 23,5 g |
| Creme de leite UHT | 157 g |
| Extrato de tomate | 63,2 g |
| Mostarda amarela comum | 31,1 g |
| Cebola picada bem miúda | 94,2 g |
| Alho triturado | 16 g |
| Óleo ou gordura | 14,1 ml |
| Sal | 12,3 g |

**Tempos:** Cozimento 8–10 min mexendo

1. Refogar cebola e alho no óleo.
2. Acrescentar a farinha, depois o leite aos poucos, mexendo.
3. Juntar extrato de tomate, mostarda e creme de leite; cozinhar até encorpar.
4. Acertar o sal e esfriar em assadeira rasa.

**Observações:** Molho único da casa, usado nos dois strogonoffs (carne e frango). Engrossa no freezer: sair mais fluido. Ajuste estimado de 30/11/2026: confirmar com a próxima produção (pesar o que sobrar).

**Histórico de ajustes:**
- 21/12/2026: 502 → 628 g/kg (+25%) · 40 P7 + 20 M06: faltou junto com a carne; o João prefere sobrar molho a faltar, por isso +25% (o medido foi +16%) Todos os ingredientes proporcionais.
- 30/11/2026: receita reduzida em 25% · P7 de 23/11: sobraram 1,4 kg de molho (planejados 4,27 kg).

#### Molho de tomate natural (sugo)

**Fator: 1.400 g de tomate maduro por 1 kg pronto · 1 kg cru rende 0.71 kg · perde 29%**

| Ingrediente | 1 kg pronto |
|---|---|
| Tomate maduro | 1,400 kg |
| Cebola picada | 80 g |
| Alho amassado | 15 g |
| Azeite | 25 ml |
| Sal | 12 g |
| Açúcar (corrige a acidez) | 5g |
| Manjericão ou orégano | 5g |

**Tempos:** Refogado: 3–4 minutos Cozimento: 25–35 minutos em fogo baixo

1. Escaldar os tomates, retirar a pele e as sementes e picar.
2. Refogar cebola e alho no azeite até ficarem macios.
3. Acrescentar o tomate, o sal e o açúcar e cozinhar em fogo baixo por 25 a 35 minutos, até encorpar.
4. Bater ou amassar conforme a textura desejada e finalizar com as ervas fora do fogo.

**Observações:** Este molho é base de várias preparações do cardápio (carne moída, frango desfiado, fusilli ao sugo). Padronizá-lo em um único lote semanal reduz variação de sabor entre as marmitas. O açúcar corrige acidez, não adoça. 5 g por quilo é o teto. Receita proposta: a operação referencia 'molho de tomate natural reservado' sem ficha própria. Validar esta versão em bancada e travá-la como padrão da casa.

#### Molho pesto

**Fator: 25 g de manjericão fresco por 1 kg pronto · 1 kg cru rende 40.00 kg · ganha 3900%**

| Ingrediente | 1 kg pronto |
|---|---|
| Manjericão fresco (1 xícara) | 25 g |
| Óleo (1/2 xícara) | 120 ml |
| Alho (5 dentes) | 15 g |
| Sal | 3g |

**Tempos:** Sem cocção: bater no mixer até homogeneizar

1. Bater todos os ingredientes no mixer até obter um molho homogêneo e verde-vivo.
2. Manter refrigerado e usar frio na montagem.

**Observações:** Não aquecer o pesto. Calor oxida o manjericão e o molho escurece. Bater em pulsos curtos. Mixer contínuo aquece o molho por atrito e amarga o manjericão. Rendimento a confirmar em bancada: a operação informa a receita em xícaras; sugere-se travar o rendimento em gramas por lote e o consumo por marmita (referência de montagem: ≈ 15 g por marmita, metade embaixo e metade sobre a massa).

#### Molho teriyaki

**Fator: 200 g de shoyu por 1 kg pronto · 1 kg cru rende 5.00 kg · ganha 400%**

| Ingrediente | 1 kg pronto |
|---|---|
| Shoyu | 200 ml |
| Açúcar mascavo | 120 g |
| Mel | 40 g |
| Água | 100 ml |
| Gengibre ralado | 10 g |
| Alho amassado | 10 g |
| Amido de milho | 10 g |

**Tempos:** Redução: 3–4 minutos até velar a colher

1. Levar ao fogo shoyu, açúcar mascavo, mel, água, gengibre e alho.
2. Ferver brandamente por 3 a 4 minutos.
3. Dissolver o amido em água fria e incorporar, mexendo até o molho velar a colher.
4. Esfriar antes de envolver o frango.

**Observações:** O molho engrossa muito ao esfriar. Retirar do fogo antes do ponto que parece certo. Shoyu já é salgado: não adicionar sal ao frango que vai receber teriyaki além do da salmoura. Receita proposta, a validar em bancada antes de entrar na produção. Apêndice · cardápio oficial (37 marmitas) Código Linha Composição Total Emb. L1 Low Carb 100g espaguete integral ao pesto · 15g molho pesto · 120g sobrecoxa assada · 120g purê de moranga 355 g G302 L2 Low Carb 100g penne · 70g molho branco · 120g iscas de carne aceboladas · 40g ervilha · 60g cenoura · 15g queijo ralado 405 g G302 L3 Low Carb 120g purê de batata-doce · 120g frango crocante · 50g cenoura · 50g ervilha · 2g linhaça dourada 342 g G302 L4 Low Carb 100g risoto de alho-poró · 120g purê de moranga · 120g carne de panela desfiada 340 g G302 L5 Low Carb 100g arroz integral à primavera · 120g iscas de carne · 120g lentilha 340 g G302 L6 Low Carb 100g arroz branco · 120g strogonoff de frango · 40g cenoura · 40g brócolis 300 g G302 L7 Low Carb 100g batata-doce assada · 120g frango grelhado · 120g feijão preto 340 g G302 L8 Low Carb 120g arroz integral à primavera · 120g frango teriyaki · 120g purê de moranga 360 g G302 L9 Low Carb 120g arroz branco · 120g frango ao molho de laranja · 120g lentilha 360 g G302 H1 High Carb 150g nhoque de batata-doce · 120g carne moída ao sugo · 40g molho de tomate · 50g cenoura · 50g brócolis 410 g G302 H2 High Carb 120g arroz branco · 120g frango teriyaki · 120g feijão carioca 360 g G302 H3 High Carb 110g pappardelle · 40g molho branco · 120g frango crocante · 50g moranga · 50g ervilha 370 g G302 H4 High Carb 150g purê de batata-doce · 120g carne moída · 80g molho de tomate · 60g cenoura 410 g G302 H5 High Carb 120g arroz branco · 120g frango à parmegiana · 30g molho de tomate · 20g mussarela · 120g feijão preto 410 g G302 H6 High Carb 180g risoto de moranga · 150g carne de panela desfiada 330 g G302 P1 Pratze 100g arroz branco · 100g feijão preto · 100g iscas de carne · 50g couve com farofa 350 g G302 P2 Pratze 160g penne · 80g molho de tomate · 120g frango desfiado 360 g G302 P3 Pratze 120g arroz branco · 120g iscas de frango aceboladas · 120g feijão carioca 360 g G302 P4 Pratze 120g batata-doce assada · 120g frango teriyaki · 100g purê de moranga 340 g G302 P5 Pratze 120g arroz branco · 80g panqueca (2 massas por marmita) · 40g carne moída ao molho 240 g G302 P6 Pratze 160g espaguete · 80g molho de tomate · 120g almôndegas 360 g G302 P7 Pratze 120g arroz branco · 120g iscas de carne (strogonoff) · 100g molho de strogonoff · 80g batata sauté 420 g G302 P8 Pratze 100g arroz branco · 120g iscas de frango (frango cremoso) · 40g molho branco (frango cremoso) · 120g feijão preto · 30g couve com farofa 410 g G302 P9 Pratze 120g arroz branco · 120g carne moída light · 120g feijão preto 360 g G302 P10 Pratze 160g fusilli · 130g molho branco · 120g iscas de carne · 40g brócolis 450 g G302 P11 Pratze 110g fusilli · 40g molho de tomate · 120g carne moída · 80g batata sauté 350 g G302 P12 Pratze 200g purê de batata · 120g carne moída · 15g mussarela · 5g mix de grãos e sementes 340 g G302 P13 Pratze 300g purê de batata · 120g frango desfiado · 20g mussarela 440 g G302 P14 Pratze 120g arroz branco · 120g iscas de carne aceboladas · 120g feijão carioca 360 g G302 P15 Pratze 120g batata-doce assada · 120g carne moída · 40g molho de tomate · 120g feijão preto 400 g G302 M01 Mounjaro 80g purê de batata · 120g carne moída ao molho · 10g queijo 210 g G306 M02 Mounjaro 80g purê de abóbora cabotiá · 120g frango desfiado 200 g G306 M03 Mounjaro 80g purê de batata-doce · 120g iscas de carne ao molho 200 g G306 M04 Mounjaro 80g purê de aipim · 120g carne moída ao molho 200 g G306 M05 Mounjaro 80g arroz branco · 120g iscas de frango teriyaki 200 g G306 M06 Mounjaro 80g arroz branco · 120g iscas de carne (strogonoff) · 25g molho de strogonoff 225 g G306 M07 Mounjaro 80g batata-doce assada · 120g frango grelhado 200 g G306 Cardápio oficial · composição de cada marmita (atualizado em 30/11/2026) Cód.   Linha      Composição                                                                                                                      Total   Emb. Low L1                100g espaguete integral ao pesto · 15g molho pesto · 120g sobrecoxa assada · 120g purê de moranga                               355 g   G302 Carb Low L2                100g penne com manjericão · 70g molho branco com manjericão · 120g iscas de carne aceboladas · 40g ervilha · 60g cenoura        390 g   G302 Carb Low L3                120g purê de batata-doce · 120g frango crocante · 50g cenoura · 50g ervilha · 2g linhaça dourada                                342 g   G302 Carb Low L4                100g risoto de alho-poró · 120g purê de moranga · 120g carne de panela desfiada                                                 340 g   G302 Carb Low L5                100g arroz integral à primavera · 120g iscas de carne · 120g lentilha                                                           340 g   G302 Carb Low L6                100g arroz branco · 120g strogonoff de frango · 40g cenoura · 40g brócolis                                                      300 g   G302 Carb Low L7                100g batata-doce assada · 120g frango grelhado · 120g feijão preto                                                              340 g   G302 Carb Low L8                120g arroz integral à primavera · 120g frango teriyaki · 120g purê de moranga                                                   360 g   G302 Carb Low L9                120g arroz branco · 120g frango ao molho de laranja com linhaça dourada · 120g lentilha                                         360 g   G302 Carb High H1                120g nhoque de batata-doce · 120g carne moída ao sugo · 40g molho de tomate · 40g cenoura · 40g brócolis                        360 g   G302 Carb High H2                120g arroz branco · 120g frango teriyaki · 120g feijão carioca                                                                  360 g   G302 Carb High H3                110g pappardelle · 40g molho branco · 120g frango crocante · 50g moranga · 50g ervilha                                          370 g   G302 Carb High H4                120g batata rústica · 120g tilápia grelhada · 40g brócolis · 40g cenoura                                                        320 g   G302 Carb High H5                120g arroz branco · 120g frango à parmegiana · 30g molho de tomate · 20g mussarela · 120g feijão preto                          410 g   G302 Carb High H6                180g risoto de moranga · 150g carne de panela desfiada                                                                          330 g   G302 Carb P1     Pratze     100g arroz branco · 100g feijão preto · 100g iscas de carne · 50g couve com farofa                                              350 g   G302 P2     Pratze     160g penne · 80g molho de tomate · 120g frango desfiado                                                                         360 g   G302 P3     Pratze     120g arroz branco · 120g iscas de frango aceboladas · 120g feijão carioca                                                       360 g   G302 P4     Pratze     120g batata-doce assada · 120g frango teriyaki · 100g purê de moranga                                                           340 g   G302 P5     Pratze     120g arroz branco · 80g panqueca (2 massas por marmita) · 40g carne moída ao molho · 20g mussarela                              260 g   G302 P6     Pratze     160g espaguete · 80g molho de tomate · 120g almôndegas                                                                          360 g   G302 P7     Pratze     120g arroz branco · 120g iscas de carne (strogonoff) · 80g molho de strogonoff · 80g batata sauté                               400 g   G302 100g arroz branco · 120g iscas de frango (frango cremoso) · 40g molho branco (frango cremoso) · 120g feijão preto · 30g couve P8     Pratze                                                                                                                                     410 g   G302 com farofa P9     Pratze     120g arroz branco · 120g carne moída light · 120g feijão preto                                                                  360 g   G302 P10    Pratze     160g fusilli · 100g molho branco · 120g iscas de carne · 40g brócolis                                                           420 g   G302 P11    Pratze     160g fusilli · 80g molho de tomate · 120g carne moída · 80g batata sauté                                                        440 g   G302 P12    Pratze     300g purê de batata · 120g carne moída · 20g mussarela · 5g mix de grãos e sementes                                             445 g   G302 P13    Pratze     300g purê de batata · 120g frango desfiado · 20g mussarela                                                                      440 g   G302 P14    Pratze     120g arroz branco · 120g iscas de carne aceboladas · 120g feijão carioca                                                        360 g   G302 P15    Pratze     120g batata-doce assada · 120g carne moída · 40g molho de tomate · 120g feijão preto                                            400 g   G302 M01    Mounjaro   80g purê de batata · 120g carne moída ao molho · 10g queijo                                                                     210 g   G306 M02    Mounjaro   80g purê de abóbora cabotiá · 120g frango desfiado                                                                              200 g   G306 M03    Mounjaro   80g purê de batata-doce · 120g iscas de carne ao molho                                                                          200 g   G306 M04    Mounjaro   80g purê de aipim · 120g carne moída ao molho                                                                                   200 g   G306 M05    Mounjaro   80g arroz branco · 120g iscas de frango teriyaki                                                                                200 g   G306 M06    Mounjaro   80g arroz branco · 120g iscas de carne (strogonoff) · 80g molho de strogonoff                                                   280 g   G306 M07    Mounjaro   80g batata-doce assada · 120g frango grelhado                                                                                   200 g   G306

---
## 7. Modelo das folhas: produção, compras, montagem, adesivos

Tudo é impresso em A4 pela equipe. Exemplos reais abaixo (semana de 07/12/2026), extraídos dos PDFs entregues.

### 7.1 Folha de produção (uma página por dia)
- Cabeçalho verde (#1b4b44) com o dia e o total de marmitas; faixa com `quantidade + código` (ex.: `40 H1 · 40 P10 · 40 P13`).
- Tabela: **Preparação · Produzir (kg pronto) · Insumo cru · OK**. Letra o maior possível (ocupa 85% a 95% da folha), agrupada em CARBOIDRATOS / PROTEÍNAS / LEGUMES / LEGUMINOSAS E MOLHOS.
- Preparação com molho, cebola ou farofa mostra o total e, embaixo, as partes (↳ carne + ↳ molho de tomate, ↳ iscas + ↳ cebola refogada, ↳ frango + ↳ molho).
- Manjericão (L2) e linhaça (L9) aparecem como linha extra sob penne e frango ao molho de laranja ("adicionar").
- Ingredientes de montagem (mussarela, queijo ralado, linhaça, mix de grãos) entram como linha "· montagem".
- Rodapé: observações do dia (ex.: P5 = 2 massas por marmita), **almoço da equipe** em caixa grande (600 g pronto de cada item, já somado) e avisos em faixa laranja grande (ex.: "P13 VAI NA EMBALAGEM NOVA"). Etiqueta laranja ao lado do código quando pedido.
- Marmita com parte já pronta no freezer: abater da produção e escrever no rodapé.

Exemplo (produção de 07/12):

```
SEGUNDA                                                110 marmitas

60 P14 · 50 L2

Preparação                   Produzir    Insumo cru             OK
CARBOIDRATOS
Arroz branco soltinho
                              7.20 kg             2,808 kg
(método massa)
Penne cozido (L2)             5.00 kg             1,250 kg
 ↳ manjericão fresco —
misturar no penne e no       adicionar                 100 g
molho branco
PROTEÍNAS

Iscas de carne
                             13.20 kg          ↓ separado
aceboladas
 ↳ iscas de carne            11.55 kg            16,500 kg
 ↳ cebola refogada             1.65 kg    3,300 kg cebola
LEGUMES
Cenoura grelhada em
                              3.00 kg             3,360 kg
palito
Ervilha e milho (in natura
                              2.00 kg             2,000 kg
congelados)
LEGUMINOSAS E MOLHOS
Feijão carioca caseiro        7.20 kg             2,376 kg
Molho bechamel (molho
                              3.50 kg                 4,295 L
branco)
TERÇA                                                 120 marmitas

40 L8 · 40 L9 · 40 L7

Preparação                 Produzir    Insumo cru              OK
CARBOIDRATOS

Arroz integral à
                             4.80 kg                1,618 kg
primavera
Purê de moranga cabotiá      4.80 kg                6,480 kg
Arroz branco soltinho
                             4.80 kg                1,872 kg
(método massa)
Batata-doce assada           4.00 kg                5,880 kg
PROTEÍNAS
Frango teriyaki              4.80 kg         ↓ separado
 ↳ frango                    4.32 kg                6,480 kg
                                          480 g mascavo
 ↳ molho teriyaki            0.48 kg      480 ml vinagre
                                            960 ml água
Frango ao molho de
                             4.80 kg                6,120 kg
laranja
 ↳ linhaça dourada —
                           adicionar                    80 g
misturar junto ao frango
Frango grelhado em
                             4.80 kg                9,000 kg
cubos (com salmoura)
LEGUMINOSAS E MOLHOS
Lentilha cozida              4.80 kg                1,286 kg
Feijão preto caseiro         4.80 kg                1,980 kg
QUARTA                                                      120 marmitas

40 H1 · 40 P10 · 40 P13 EMBALAGEM NOVA

Preparação                     Produzir      Insumo cru               OK
CARBOIDRATOS

Purê de batata inglesa           12.00 kg                 12,960 kg
Fusilli cozido                    6.40 kg                  2,502 kg
Nhoque de batata-doce             4.80 kg                  3,360 kg
PROTEÍNAS
Carne moída ao molho de
                                  4.80 kg            ↓ separado
tomate
 ↳ carne moída                     2.88 kg                 5,616 kg
 ↳ molho de tomate (sugo)          1.92 kg       2,688 kg tomate
Iscas de paleta grelhadas         4.80 kg                  6,864 kg
Frango desfiado ao molho          4.80 kg            ↓ separado
 ↳ frango desfiado                 3.70 kg                 5,174 kg
 ↳ molho de tomate (sugo)          1.10 kg       1,552 kg tomate
LEGUMES

Brócolis branqueado               3.20 kg                  3,680 kg
Cenoura grelhada em palito        1.60 kg                  1,792 kg
LEGUMINOSAS E MOLHOS

Molho bechamel (molho
                                  4.00 kg                   4,908 L
branco)
Molho de tomate natural
                                  1.60 kg                  2,240 kg
(sugo)
Mussarela · montagem              0.80 kg                        —

        ⚠ P13 (40 un.) VAI NA EMBALAGEM NOVA ⚠
QUINTA                                                     80 marmitas

40 P5 · 40 L1

Preparação                        Produzir   Insumo cru           OK

CARBOIDRATOS
Arroz branco soltinho
                                  4.80 kg            1,872 kg
(método massa)
Purê de moranga
                                  4.80 kg            6,480 kg
cabotiá
Espaguete integral
                                  4.00 kg            1,740 kg
cozido
Massa de panqueca
                                  80 massas               960 g
(com água)
PROTEÍNAS
Sobrecoxa assada na
                                  4.80 kg            9,600 kg
air fryer (galeto)
Carne moída ao
                                  1.60 kg        ↓ separado
molho de tomate
 ↳ carne moída                     0.96 kg            1,872 kg
 ↳ molho de tomate
                                   0.64 kg     896 g tomate
(sugo)
LEGUMINOSAS E MOLHOS
Molho pesto                       0.60 kg                  15 g
Mussarela · montagem              0.80 kg                    —
P5: 40 unidades = 80 massas de panqueca.
SEXTA                                        70 marmitas

40 P6 · 30 C2

Preparação           Produzir   Insumo cru         OK

CARBOIDRATOS

Caldo (creme) de
                     9.60 kg            7,776 kg
moranga cabotiá

Espaguete comum
                     6.40 kg            2,656 kg
cozido
PROTEÍNAS

Almôndegas assadas 4.80 kg              6,240 kg

Frango desfiado ao
                     2.40 kg       ↓ separado
molho

 ↳ frango desfiado   1.85 kg            2,587 kg

 ↳ molho de tomate
(sugo)               0.55 kg      776 g tomate

LEGUMINOSAS E MOLHOS

Molho de tomate
                     3.20 kg            4,480 kg
natural (sugo)
```

### 7.2 Lista de compras
- Carnes em **dois lotes**: lote 1 (compra na segunda, cobre seg a qua) e lote 2 (compra na quinta, cobre qui e sex). Paleta em dois pedidos: inteira e em iscas.
- Depois: HORTIFRÚTI (já com perda de limpeza), CONGELADOS E LATICÍNIOS, SECOS/TEMPEROS/DEMAIS. Colunas Item · Comprar · ✓.
- Quando o João informa o estoque: colunas **Precisa · Tenho · COMPRAR**, só o que falta, e o estoque é lançado na aba *Estoque atual* (itens não informados = 0).
- Pesos de insumo limpo; paleta bovina é comprada já limpa (sem fator de correção). Fatores de limpeza: cebola 1,11 · alho 1,18 · cenoura 1,18 · batata inglesa 1,18 · batata-doce descascada 1,20 · batata-doce com casca 1,03 · brócolis 1,20 · repolho 1,15 · couve-flor 1,55 · vagem 1,05 · alho-poró 1,45 · tomate 1,03.

Exemplo (compras de 07/12, sem estoque):

```
LISTA DE COMPRAS                                          SEMANA 07/12

CARNES · LOTE 1 — comprar segunda (segunda a quarta)
Item                                                     Comprar   ✓

Peito de frango                                        26,774 kg

Paleta em iscas                                        23,364 kg

Carne moída                                             5,616 kg

CARNES · LOTE 2 — comprar quinta (quinta e sexta)
Item                                                     Comprar   ✓

Sobrecoxa sem pele                                      9,600 kg

Carne moída                                             8,112 kg

Peito de frango                                         2,587 kg

HORTIFRÚTI (já com a perda de limpeza)
Item                                                     Comprar   ✓

Moranga cabotiá                                        20,736 kg

Batata inglesa descascada                              15,293 kg

Tomate maduro                                          13,011 kg

Cebola                                                  8,134 kg

Batata-doce para assar                                  6,056 kg

Cenoura                                                 6,727 kg

Brócolis (peso de florete limpo)                        5,075 kg

Batata-doce para purê                                   4,032 kg

Alho                                                    2,029 kg

Salsinha                                                    72 g

Gengibre                                                    43 g

Manjericão                                                  15 g

CONGELADOS E LATICÍNIOS
Item                                                     Comprar   ✓

Leite integral                                           9,203 L

Ervilha / milho                                         2,517 kg

Mussarela                                               1,600 kg

Manteiga / margarina                                    1,546 kg

Creme de leite                                          1,080 kg
SECOS, TEMPEROS E DEMAIS
Item                                                            Comprar   ✓

Arroz branco                                                   6,552 kg

Farinha de trigo                                               4,360 kg

Espaguete                                                      2,656 kg

Fusilli                                                        2,504 kg

Feijão carioca                                                 2,376 kg

Azeite                                                          2,288 L

Sal                                                            2,110 kg

Feijão preto                                                   1,980 kg

Espaguete integral                                             1,740 kg

Arroz integral                                                 1,615 kg

Suco de laranja                                                 1,440 L

Lentilha                                                       1,286 kg

Sal grosso                                                     1,257 kg

Penne                                                          1,250 kg

Vinagre                                                         753 ml

Óleo                                                            736 ml

Açúcar mascavo                                                   480 g

Farinha de rosca                                                 288 g

Açúcar                                                           273 g

Bacon em pó                                                      238 g

Páprica doce                                                     167 g

Amido de milho                                                   122 g

Mel                                                             120 ml

Manjericão fresco                                                100 g

Páprica defumada                                                  96 g

Linhaça dourada                                                   80 g

Shoyu                                                            72 ml

Orégano                                                           45 g

Gergelim                                                          38 g

Ovos                                                             28 un

Noz-moscada                                                       26 g

Pimenta-do-reino                                                  22 g

Folha de louro                                                   18 un

Pesos de insumo limpo; hortifrúti já com a perda de limpeza.
```

### 7.3 Lista de montagem
- **Montagem de parede (cardápio fixo):** 2 páginas, letra 12, com a quantidade de cada alimento para encher cada marmita (arquivo *FitLab - Montagem de Marmitas (parede).pdf*).
- **Montagem das personalizadas:** uma folha por cliente. Cabeçalho `DIA · MONTAGEM · CLIENTE`, linha `N marmitas · adesivo genérico · embalagem G302 · montar tudo frio`, e um bloco por código: `CÓDIGO · N un · peso g` seguido de `gramas + item`. Legumes sempre cozidos, não grelhados. Mounjaro usa G306.

Exemplo (montagem de 30/11: Silvia, Clarissa, Angelina, Itaúna):

```
CL1 · Clarissa · 2 un · 90 g arroz branco + 121 g carne moída ao molho + 100 g purê de moranga + 80 g feijão preto
CL2 · Clarissa · 3 un · 90 g arroz branco + 121 g strogonoff de carne + 50 g vagem + 50 g cenoura + 80 g feijão preto
CL3 · Clarissa · 2 un · 90 g arroz branco + 121 g iscas de carne aceboladas + 50 g milho + 50 g repolho refogado + 80 g feijão preto
CL4 · Clarissa · 3 un · 90 g arroz branco + 121 g almôndegas + 50 g couve-flor + 50 g beterraba + 80 g feijão preto
AN1 · Angelina · 2 un · 120 g arroz branco + 121 g carne moída ao molho + 20 g milho + 20 g cenoura + 120 g feijão preto
AN2 · Angelina · 3 un · 120 g arroz branco + 150 g lasanha de carne + 20 g milho + 20 g beterraba + 120 g feijão preto
AN3 · Angelina · 2 un · 120 g arroz branco + 121 g iscas de carne aceboladas + 40 g beterraba + 120 g feijão preto
AN4 · Angelina · 3 un · 120 g arroz branco + 121 g almôndegas + 20 g cenoura + 20 g beterraba + 120 g feijão preto
S1 · Silvia · 4 un · 120 g strogonoff de carne + 60 g abobrinha + 60 g moranga em cubos
S2 · Silvia · 3 un · 120 g iscas de carne aceboladas + 60 g couve-flor + 60 g berinjela
S3 · Silvia · 3 un · 120 g carne moída ao molho de tomate + 80 g brócolis + 40 g molho branco (sobre o brócolis)
S4 · Silvia · 4 un · 120 g iscas de frango teriyaki + 60 g brócolis + 60 g moranga em cubos
S5 · Silvia · 3 un · 120 g iscas de frango grelhado + 60 g abobrinha + 60 g couve-flor
S6 · Silvia · 3 un · 100 g iscas de frango grelhado + 20 g molho de tomate (sobre o frango) + 60 g berinjela + 60 g brócolis
IT1 · Itaúna · 2 un · 230 g batata-doce assada + 176 g carne moída ao molho + 150 g feijão preto + 14 g cenoura + 14 g beterraba + 13 g couve + 13 g purê de moranga + 13 g repolho + 13 g vagem
IT2 · Itaúna · 3 un · 150 g arroz branco + 176 g strogonoff de carne + 150 g feijão preto + 14 g cenoura + 14 g beterraba + 13 g couve + 13 g purê de moranga + 13 g repolho + 13 g vagem
IT3 · Itaúna · 2 un · 230 g batata-doce assada + 165 g iscas de carne aceboladas + 150 g feijão preto + 14 g cenoura + 14 g beterraba + 13 g couve + 13 g purê de moranga + 13 g repolho + 13 g vagem
IT4 · Itaúna · 3 un · 150 g arroz branco + 176 g almôndegas + 150 g feijão preto + 14 g cenoura + 14 g beterraba + 13 g couve + 13 g purê de moranga + 13 g repolho + 13 g vagem
```
Cada linha vira, na folha impressa, um bloco `CÓDIGO · N un · peso g` com uma linha por item (`gramas  item`).

### 7.4 Lista de adesivos
Tabela Código · Marmita · Dia · Precisa · Estoque · Imprimir. Imprimir = Precisa − Estoque. Personalizadas usam o adesivo genérico (sem contagem: "usar N"). Códigos com estoque antigo conhecido: H2 (54 antigos) e C3 (4).

---
## 8. Como os documentos são gerados (lógica de cálculo)

- **Fonte de dados:** planilha *FitLab - Lista de Estoque e Calculadora.xlsx*: aba *Fatores de cocção* (preparação, categoria, insumo principal, cru g/kg, fator, origem), aba *Insumo por preparação* (todos os insumos por kg pronto) e aba *Histórico de fatores*. Cardápio em *FitLab - Cardapio Oficial.xlsx* e no sistema web (DADOS.marmitas).
- **Cálculo:** para cada pedido (código × quantidade) soma-se, por preparação, `gramas por marmita × quantidade` = kg pronto. Cada preparação expande para insumos via *Insumo por preparação* (proporcional ao fator). Somam-se insumos por dia e por semana.
- **Extras de montagem** (fora das preparações): L3 linhaça 2 g; H5, P5, P13 mussarela 20 g; P12 mussarela 20 g + mix de grãos 5 g; M01 mussarela 15 g; L2 manjericão e L9 linhaça (ver ficha).
- **Regras especiais:** P5 conta 2 massas por marmita (unidades). Couve +10%. L2 usa penne próprio (36 g seco/marmita). Strogonoff: 120 g de carne : 100 g de molho (P7/M06 usam 80 g de molho no rótulo). Feijão preto em tudo, exceto P3 e P14 (carioca).
- **Geração dos PDFs:** HTML + wkhtmltopdf (A4), um módulo de semana por pedido (lista de dias com códigos e quantidades, almoço, rodapés, etiquetas e avisos), um script de produção, um de compras (com e sem desconto de estoque) e um de adesivos. Os scripts se perdem quando o ambiente reinicia: reconstruir a partir da planilha e deste documento.
- **Ao corrigir um fator:** atualizar *Fatores de cocção* (cru e g/10 kg) e as linhas da preparação em *Insumo por preparação*, registrar em *Histórico de fatores*, atualizar a ficha técnica e o Resumo, recalcular os insumos das marmitas no sistema web.

---
## 9. Marmitas personalizadas: catálogo e histórico

Personalizadas **nunca** entram na ficha oficial nem na planilha do cardápio. Adesivo genérico único, embalagem G302, pelo menos 2 legumes por marmita, +10% de carne quando o pedido pede. Quando um pedido repete, a composição já está registrada abaixo e na planilha *FitLab - Fichas Personalizadas.xlsx*.

### 9.1 Catálogo de composições (planilha Fichas Personalizadas)


**C1** · Personalizada avulsa · Caldo de batata com carne de panela desfiada · porção total 400 g

- 320 g Caldo (creme) de batata inglesa
- 80 g Carne de panela desfiada (paleta)

**C2** · Personalizada avulsa · Caldo de moranga com frango desfiado · porção total 400 g

- 320 g Caldo (creme) de moranga cabotiá
- 80 g Frango desfiado ao molho

**G1A** · Gabi · Arroz, carne moída light, feijão preto e legumes · porção total 375 g

- 75 g Arroz branco soltinho (método massa)
- 100 g Carne moída light ao molho
- 120 g Feijão preto caseiro
- 40 g Brócolis branqueado
- 40 g Cenoura grelhada em palito

**G2A** · Gabi · Nhoque à bolonhesa com legumes · porção total 280 g

- 120 g Nhoque de batata-doce
- 80 g Carne moída ao molho de tomate
- 40 g Couve-flor branqueada
- 40 g Beterraba cozida em cubos

**G3A** · Gabi · Purê de moranga com iscas de frango grelhadas e legumes · porção total 375 g

- 215 g Purê de moranga cabotiá
- 80 g Frango grelhado em cubos (com salmoura)
- 40 g Couve refogada (sem farofa)
- 40 g Brócolis branqueado

**G4J** · Gabi · Nhoque com iscas de carne ao molho e legumes · porção total 300 g

- 120 g Nhoque de batata-doce
- 80 g Iscas de paleta grelhadas
- 20 g Molho de tomate natural (sugo)
- 40 g Cenoura grelhada em palito
- 40 g Couve-flor branqueada

**G5J** · Gabi · Arroz, iscas de frango aceboladas, feijão preto e legumes · porção total 355 g

- 75 g Arroz branco soltinho (método massa)
- 80 g Iscas de frango aceboladas
- 120 g Feijão preto caseiro
- 40 g Beterraba cozida em cubos
- 40 g Couve refogada (sem farofa)

**G6J** · Gabi · Purê de batata-doce com iscas de carne aceboladas e legumes · porção total 270 g

- 90 g Purê de batata-doce
- 100 g Iscas de carne aceboladas
- 40 g Brócolis branqueado
- 40 g Couve-flor branqueada

**ED1** · Edson · Carne moída ao molho com arroz, feijão preto e legumes · porção total 370 g

- 100 g Arroz branco soltinho (método massa)
- 200 g Carne moída ao molho de tomate
- 70 g Feijão preto caseiro

**ED2** · Edson · Frango teriyaki com batata-doce, feijão preto e legumes · porção total 370 g

- 100 g Batata-doce assada
- 200 g Frango teriyaki
- 70 g Feijão preto caseiro

**ED3** · Edson · Strogonoff de carne com arroz, feijão preto e legumes · porção total 370 g

- 100 g Arroz branco soltinho (método massa)
- 200 g Strogonoff de carne
- 70 g Feijão preto caseiro

**ED4** · Edson · Nhoque à bolonhesa com legumes · porção total 300 g

- 100 g Nhoque de batata-doce
- 200 g Carne moída ao molho de tomate

**ED5** · Edson · Penne ao molho branco com carne moída light e legumes · porção total 300 g

- 80 g Penne cozido
- 20 g Molho bechamel (molho branco)
- 200 g Carne moída light ao molho

**ED6** · Edson · Strogonoff de frango com arroz, feijão preto e legumes · porção total 370 g

- 100 g Arroz branco soltinho (método massa)
- 200 g Strogonoff de frango
- 70 g Feijão preto caseiro

**DU1** · Duda Aguirre · Fusilli ao molho branco com iscas de carne e legumes · porção total 340 g

- 90 g Fusilli cozido
- 20 g Molho bechamel (molho branco)
- 130 g Iscas de paleta grelhadas
- 50 g Brócolis branqueado
- 50 g Cenoura grelhada em palito

**DU2** · Duda Aguirre · Strogonoff de frango com arroz e legumes · porção total 340 g

- 110 g Arroz branco soltinho (método massa)
- 130 g Strogonoff de frango
- 50 g Repolho refogado
- 50 g Couve refogada (sem farofa)

**DU3** · Duda Aguirre · Carne moída ao molho com arroz e legumes · porção total 340 g

- 110 g Arroz branco soltinho (método massa)
- 130 g Carne moída ao molho de tomate
- 50 g Cenoura grelhada em palito
- 50 g Repolho refogado

**DU4** · Duda Aguirre · Escondidinho de frango com mussarela e legumes · porção total 480 g

- 250 g Purê de batata inglesa
- 130 g Frango desfiado ao molho
- 50 g Brócolis branqueado
- 50 g Couve refogada (sem farofa)

**MA1** · Maicon Mendes · Arroz, carne moída e feijão com seleta · porção total 400 g

- 100 g Arroz branco soltinho (método massa)
- 150 g Carne moída ao molho de tomate
- 100 g Feijão preto caseiro
- 50 g Seleta de legumes

**MA2** · Maicon Mendes · Espaguete ao alho e óleo com carne moída e feijão · porção total 350 g

- 100 g Espaguete comum cozido
- 150 g Carne moída ao molho de tomate
- 100 g Feijão preto caseiro

**MA3** · Maicon Mendes · Espaguete ao molho de tomate com carne moída light e feijão · porção total 400 g

- 80 g Espaguete comum cozido
- 20 g Molho de tomate natural (sugo)
- 150 g Carne moída light ao molho
- 100 g Feijão preto caseiro
- 50 g Seleta de legumes

**MA4** · Maicon Mendes · Arroz, carne moída light e feijão com seleta · porção total 400 g

- 100 g Arroz branco soltinho (método massa)
- 150 g Carne moída light ao molho
- 100 g Feijão preto caseiro
- 50 g Seleta de legumes

**RO1** · Rosa · Batata rústica com filé de frango grelhado e legumes · porção total 370 g

- 90 g Batata rústica assada
- 120 g Frango grelhado em cubos (com salmoura)
- 40 g Tomate e cebola em rodelas
- 60 g Cenoura grelhada em palito
- 60 g Beterraba cozida em cubos

**RO2** · Rosa · Batata-doce com filé de frango ao molho de laranja e legumes · porção total 300 g

- 100 g Batata-doce assada
- 80 g Frango ao molho de laranja
- 60 g Ervilha e milho (in natura congelados)
- 60 g Purê de moranga cabotiá

**RO3** · Rosa · Aipim cozido com filé de peixe e brócolis com cenoura · porção total 370 g

- 150 g Aipim cozido em pedaços
- 100 g Tilápia grelhada
- 60 g Brócolis branqueado
- 60 g Cenoura grelhada em palito

**RO4** · Rosa · Purê de moranga com filé de frango grelhado e legumes · porção total 420 g

- 200 g Purê de moranga cabotiá
- 100 g Frango grelhado em cubos (com salmoura)
- 60 g Cenoura grelhada em palito
- 60 g Ervilha e milho (in natura congelados)

**RO5** · Rosa · Purê de moranga com frango desfiado ao molho e legumes · porção total 420 g

- 200 g Purê de moranga cabotiá
- 100 g Frango desfiado ao molho
- 60 g Beterraba cozida em cubos
- 60 g Purê de moranga cabotiá

### 9.2 Preparações situacionais (só existem em pedido personalizado)


**Caldo (creme) de batata inglesa** · principal: Batata inglesa crua descascada · cru 513 g por kg pronto
- Batata inglesa crua já descascada: 513 g por kg
- Água (ou caldo pronto, sem alho-poró): 256.5 ml por kg
- Cebola picada: 36.9 g por kg
- Alho amassado: 7.2 g por kg
- Azeite: 10.8 ml por kg
- Creme de leite: 36.9 g por kg
- Sal: 9 g por kg

**Caldo (creme) de moranga cabotiá** · principal: Moranga cabotiá com casca · cru 1303 g por kg pronto
- Moranga cabotiá com casca: 1303.0 g por kg
- Água (ou caldo pronto, sem alho-poró): 579.1 ml por kg
- Cebola picada: 72.4 g por kg
- Alho amassado: 14.5 g por kg
- Azeite: 21.7 ml por kg
- Sal: 17.4 g por kg
- Noz-moscada: 1.4 g por kg

**Couve refogada (sem farofa)** · principal: Couve-manteiga crua · cru 1300 g por kg pronto
- Couve-manteiga crua: 1300 g por kg
- Azeite ou manteiga: 28 ml por kg
- Alho amassado: 14 g por kg
- Sal (só no final): 11 g por kg

**Aipim cozido em pedaços** · principal: Mandioca limpa congelada · cru 1000 g por kg pronto
- Mandioca limpa e congelada: 1000 g por kg
- Sal: 12 g por kg
- Azeite (finalização): 15 ml por kg

**Tomate e cebola em rodelas** · principal: Tomate + cebola · cru 1000 g por kg pronto
- Tomate maduro em rodelas: 625 g por kg
- Cebola em rodelas: 375 g por kg
- Azeite: 15 ml por kg
- Sal: 6 g por kg
- Orégano: 3 g por kg

**Beterraba cozida em cubos** · principal: Beterraba crua com casca · cru 1250 g por kg pronto
- Beterraba crua com casca: 1250 g por kg
- Sal: 8 g por kg
- Azeite: 12 ml por kg

**Couve-flor branqueada** · principal: Couve-flor em floretes limpos · cru 1150 g por kg pronto
- Couve-flor em floretes limpos: 1150 g por kg
- Sal para a água: 10 g por kg
- Azeite: 10 ml por kg
- Alho amassado: 8 g por kg

**Frango ao molho de laranja** · principal: Filé de peito de frango cru · cru 1342 g por kg pronto
- Filé de peito de frango em cubos: 1342.0 g por kg
- Alho amassado: 15.8 g por kg
- Sal: 14.7 g por kg
- Azeite: 21.1 ml por kg
- Suco de laranja: 315.8 ml por kg
- Mel: 26.3 g por kg
- Shoyu: 15.8 ml por kg
- Amido de milho: 7.4 g por kg
- Gengibre ralado: 4.2 g por kg

### 9.3 Histórico de pedidos (extraído dos PDFs já entregues)

Datas exatas só onde conhecidas. Arquivos sem data foram gerados em set/out/nov de 2026. Cada bloco traz os códigos, quantidades e a montagem (gramas por item).


#### Cristina Hollas · 30 marmitas (5 de cada, CR1 a CR6)

Pedido 26/11/2026 (opção 4 do orçamento; frango trocado por carne moída com molho de tomates).

Cabeçalho do PDF: CRISTINA HOLLAS · PRODUÇÃO E MONTAGEM · 30 marmitas · 5 de cada · 5 CR1 · 5 CR2 · 5 CR3 · 5 CR4 · 5 CR5 · 5 CR6

```
CR1 · ALMOÇO                                    5 unidades · 320 g
Arroz integral à primavera com carne moída e feijão preto
100 g arroz integral à primavera
120 g carne moída ao molho de tomate
100 g feijão preto
CR3 · ALMOÇO                                    5 unidades · 320 g
Arroz integral à primavera com iscas de carne aceboladas e lentilha
100 g arroz integral à primavera
120 g iscas de carne aceboladas
100 g lentilha
CR5 · ALMOÇO                                    5 unidades · 320 g
Purê de batata-doce com almôndegas e lentilha
100 g purê de batata-doce
120 g almôndegas
100 g lentilha

  CR2 · ALMOÇO                                   5 unidades · 320 g
  Arroz integral à primavera com frango ao molho de tomates e feijão
  preto
  100 g arroz integral à primavera
  100 g frango grelhado
  20 g     molho de tomate (sobre o frango)
  100 g feijão preto
  CR4 · ALMOÇO                                   5 unidades · 320 g
  Batata-doce assada com carne moída ao molho de tomates e feijão
  preto
  100 g batata-doce assada
  120 g carne moída ao molho de tomate
  100 g feijão preto
  CR6 · ALMOÇO                                   5 unidades · 320 g
  Purê de batata-doce com frango teriyaki e lentilha
  100 g purê de batata-doce
  120 g iscas de frango teriyaki
  100 g lentilha
(embalagem G302 · adesivo genérico de personalizada · montar tudo frio)
```

#### Rosa · 15 marmitas (RO1 a RO5)

Rosa: mais sal em todas as preparações, frango torradinho (grelhar mais tempo do primeiro lado), peixe = filé de tilápia. Pedido de 26/11/2026: RO1 5 · RO2 2/3 · RO3 5/2 · RO4 3/2. Tempero dela ainda não informado.

Cabeçalho do PDF: ROSA · PRODUÇÃO E MONTAGEM · 15 marmitas · 5 RO1 · 3 RO2 · 2 RO3 · 2 RO4 · 3 RO5

```
RO1 · ALMOÇO                                   5 unidades · 350 g
Batata sauté com filé de frango grelhado, tomate e cebola, cenoura e
beterraba
90 g     batata sauté
100 g filé de frango grelhado (torradinho)
40 g     tomate e cebola em rodelas (sobre o frango)
60 g     cenoura
60 g     beterraba
RO3 · ALMOÇO                                   2 unidades · 300 g
Batata-doce assada com frango ao molho de laranja, beterraba e
brócolis
100 g batata-doce assada
80 g     filé de frango ao molho de laranja
60 g     beterraba
60 g     brócolis

  RO2 · ALMOÇO                                   3 unidades · 300 g
  Batata-doce assada com frango ao molho de laranja e lentilha
  100 g batata-doce assada
  80 g     filé de frango ao molho de laranja
  120 g lentilha
  RO4 · ALMOÇO                                   2 unidades · 370 g
  Aipim cozido com filé de peixe grelhado, brócolis e cenoura
  150 g aipim cozido
  100 g filé de peixe grelhado
  60 g     brócolis
  60 g     cenoura

RO5 · ALMOÇO                                  3 unidades · 420 g
Purê de moranga com filé de frango grelhado, cenoura e brócolis
200 g purê de moranga
100 g filé de frango grelhado (torradinho)
60 g     cenoura
60 g     brócolis
(embalagem G302 · adesivo genérico de personalizada · montar tudo frio)
```

#### Cristina e Rosa · montagem 26/11/2026

Cabeçalho do PDF: CRISTINA HOLLAS · MONTAGEM · CRISTINA · 30 marmitas · adesivo genérico · embalagem G302 · montar tudo frio

```
CR1 · Cristina
  100 g         arroz integral à primavera
  120 g         carne moída ao molho de tom
  100 g         feijão preto
  CR2 · Cristina
  100 g         arroz integral à primavera
  120 g         frango ao molho de tomate
  100 g         feijão preto
  CR3 · Cristina
  100 g         arroz integral à primavera
  120 g         iscas de carne aceboladas
  100 g         lentilha
  CR4 · Cristina
  100 g         batata-doce assada
  120 g         carne moída ao molho de tom
  100 g         feijão preto
  CR5 · Cristina
  100 g         purê de batata-doce
  120 g         almôndegas
  100 g         lentilha
  CR6 · Cristina
  100 g         purê de batata-doce
  120 g         frango teriyaki
  100 g         lentilha

                5 un · 320 g · G302
mate
                5 un · 320 g · G302
                5 un · 320 g · G302
                5 un · 320 g · G302
mate
                5 un · 320 g · G302
                5 un · 320 g · G302

  RO1 · Rosa
  90 g          purê de batata-doce
  100 g         filé de frango grelhado
  20 g          tomate em rodelas
  20 g          cebola em rodelas
  60 g          cenoura
  60 g          beterraba
  RO2 · Rosa
  100 g         batata-doce assada
  80 g          frango ao molho de laranja (c
  60 g          beterraba
  60 g          brócolis
  RO3 · Rosa
  150 g         aipim assado
  100 g         filé de peixe (tilápia) grelhad
  60 g          brócolis
  60 g          cenoura
  RO4 · Rosa
  200 g         purê de moranga
  100 g         filé de frango grelhado
  60 g          cenoura
  60 g          brócolis

ar tudo frio
               5 un · 350 g · G302
               2 un · 300 g · G302
com linhaça)
               5 un · 370 g · G302
do
               3 un · 420 g · G302
(embalagem G302 · adesivo genérico de personalizada · montar tudo frio)
```

#### Silvia, Clarissa, Angelina e Itaúna · montagem 30/11/2026

Segunda 30/11: 10 Clarissa (CL1 2, CL2 3, CL3 2, CL4 3) · 10 Angelina (AN1 2, AN2 3, AN3 2, AN4 3) · 10 Itaúna (IT1 2, IT2 3, IT3 2, IT4 3, legumes 14/14/13/13/13/13) · 20 Silvia Wolff (S1 4, S2 3, S3 3, S4 4, S5 3, S6 3). Carne +10%.

Cabeçalho do PDF: SEGUNDA · PERSONALIZADAS · MONTAGEM · CLARISSA · 10 marmitas · adesivo genérico · embalagem G302 · montar tudo frio

```
CL1 · Clarissa
  90 g          arroz branco
  121 g         carne moída ao molho
  100 g         purê de moranga
  80 g          feijão preto
  CL2 · Clarissa
  90 g          arroz branco
  121 g         strogonoff de carne
  50 g          vagem
  50 g          cenoura
  80 g          feijão preto
  CL3 · Clarissa
  90 g          arroz branco
  121 g         iscas de carne aceboladas
  50 g          milho
  50 g          repolho refogado
  80 g          feijão preto
  CL4 · Clarissa
  90 g          arroz branco
  121 g         almôndegas
  50 g          couve-flor
  50 g          beterraba
  80 g          feijão preto

               2 un · 391 g · G302
               3 un · 391 g · G302
               2 un · 391 g · G302
               3 un · 391 g · G302

  AN1 · Angelina
  120 g         arroz branco
  121 g         carne moída ao molho
  20 g          milho
  20 g          cenoura
  120 g         feijão preto
  AN2 · Angelina
  120 g         arroz branco
  150 g         lasanha de carne
  20 g          milho
  20 g          beterraba
  120 g         feijão preto
  AN3 · Angelina
  120 g         arroz branco
  121 g         iscas de carne aceboladas
  40 g          beterraba
  120 g         feijão preto
  AN4 · Angelina
  120 g         arroz branco
  121 g         almôndegas
  20 g          cenoura
  20 g          beterraba
  120 g         feijão preto

ar tudo frio
               2 un · 401 g · G302
               3 un · 430 g · G302
               2 un · 401 g · G302
               3 un · 401 g · G302

  IT1 · Itaúna
  230 g         batata-doce assada
  176 g         carne moída ao molho
  150 g         feijão preto
  80 g     legumes: 14 g cenoura + 14
  purê de moranga + 13 g repolho + 13 g
  IT2 · Itaúna
  150 g         arroz branco
  176 g         strogonoff de carne
  150 g         feijão preto
  80 g     legumes: 14 g cenoura + 14
  purê de moranga + 13 g repolho + 13 g
  IT3 · Itaúna
  230 g         batata-doce assada
  165 g         iscas de carne aceboladas
  150 g         feijão preto
  80 g     legumes: 14 g cenoura + 14
  purê de moranga + 13 g repolho + 13 g
  IT4 · Itaúna
  150 g         arroz branco
  176 g         almôndegas
  150 g         feijão preto
  80 g     legumes: 14 g cenoura + 14
  purê de moranga + 13 g repolho + 13 g

ar tudo frio
                      2 un · 636 g · G302
g beterraba + 13 g couve + 13 g
g vagem
                      3 un · 556 g · G302
g beterraba + 13 g couve + 13 g
g vagem
                      2 un · 625 g · G302
g beterraba + 13 g couve + 13 g
g vagem
                      3 un · 556 g · G302
g beterraba + 13 g couve + 13 g
g vagem

  S1 · Silvia
  120 g         strogonoff de carne
  60 g          abobrinha
  60 g          moranga em cubos
  S2 · Silvia
  120 g         iscas de carne aceboladas
  60 g          couve-flor
  60 g          berinjela
  S3 · Silvia
  120 g         carne moída ao molho de tom
  80 g          brócolis
  40 g          molho branco (sobre o bróco
  S4 · Silvia
  120 g         iscas de frango teriyaki
  60 g          brócolis
  60 g          moranga em cubos
  S5 · Silvia
  120 g         iscas de frango grelhado
  60 g          abobrinha
  60 g          couve-flor
  S6 · Silvia
  100 g         iscas de frango grelhado
  20 g          molho de tomate (sobre o fra
  60 g          berinjela
  60 g          brócolis

ar tudo frio
                4 un · 240 g · G302
                3 un · 240 g · G302
                3 un · 240 g · G302
mate
olis)
                4 un · 240 g · G302
                3 un · 240 g · G302
                3 un · 240 g · G302
ango)
(embalagem G302 · adesivo genérico de personalizada · montar tudo frio)
```

#### Silvia Wolff · 20 marmitas

Dúvida aberta: strogonoff da Silvia (S1).

Cabeçalho do PDF: SILVIA WOLFF · PRODUÇÃO E MONTAGEM · 20 marmitas · 4 S1 · 3 S2 · 3 S3 · 4 S4 · 3 S5 · 3 S6

```
S1 · ALMOÇO                                   4 unidades · 240 g
Strogonoff de carne com abobrinha e moranga
120 g strogonoff de carne
60 g     abobrinha
60 g     moranga em cubos
S3 · ALMOÇO                                   3 unidades · 240 g
Carne moída com brócolis ao molho branco
120 g carne moída ao molho de tomate
80 g     brócolis
40 g     molho branco (sobre o brócolis)
S5 · ALMOÇO                                   3 unidades · 240 g
Iscas de frango grelhado com abobrinha e couve-flor
120 g iscas de frango grelhado
60 g     abobrinha
60 g     couve-flor

  S2 · ALMOÇO                                       3 unidades · 240 g
  Iscas de carne aceboladas com couve-flor e berinjela
  120 g iscas de carne aceboladas
  60 g     couve-flor
  60 g     berinjela
  S4 · ALMOÇO                                       4 unidades · 240 g
  Iscas de frango teriyaki com brócolis e moranga
  120 g iscas de frango teriyaki
  60 g     brócolis
  60 g     moranga em cubos
  S6 · ALMOÇO                                       3 unidades · 240 g
  Iscas de frango ao molho de tomates com berinjela e brócolis
  100 g iscas de frango grelhado
  20 g     molho de tomate (sobre o frango)
  60 g     berinjela
  60 g     brócolis
(embalagem G302 · adesivo genérico de personalizada · montar tudo frio)
```

#### Raquel Abelin · 30 marmitas (R1, R2, R3, R7, R8, R9, 5 de cada)

R1 trocada: couve refogada no lugar da abobrinha (120 g). Legumes da Raquel: couve, moranga, cenoura e beterraba. Usa iscas de alcatra.

Cabeçalho do PDF: RAQUEL ABELIN · 30 marmitas · 5 R1 · 5 R2 · 5 R3 · 5 R7 · 5 R8 · 5 R9

```
R1 · Raquel
60 g    arroz branco
120 g   carne moída light ao mo
120 g   couve refogada
70 g    moranga cabotiá em cub
R2 · Raquel
55 g    penne
15 g    molho de tomate (sobre
120 g   frango desfiado
70 g    moranga cabotiá em cub
120 g   cenoura
R3 · Raquel
60 g    arroz branco
120 g   iscas de alcatra grelhada
80 g    feijão preto
120 g   moranga cabotiá em cub
R7 · Raquel
45 g    pappardelle
15 g    molho de tomate (sobre
110 g   almôndegas
45 g    beterraba em cubos
45 g    cenoura

                 5 un · 370 g · G302
olho de tomate
bos
                 5 un · 380 g · G302
e o penne)
bos
                 5 un · 380 g · G302
as
bos
                 5 un · 260 g · G302
e a massa)

  R8 · Raquel
  60 g        arroz branco
  110 g       carne moída light ao mo
  80 g        feijão preto
  30 g        beterraba em cubos
  30 g        cenoura
  R9 · Raquel
  60 g        arroz branco
  110 g       carne moída light ao mo
  80 g        lentilha
  60 g        moranga cabotiá em cub
Montar tudo frio · adesivo genérico · embalagem

                 5 un · 310 g · G302
olho de tomate
                 5 un · 310 g · G302
olho de tomate
bos
m G302.
(embalagem G302 · adesivo genérico de personalizada · montar tudo frio)
```

#### Laura Aguilar · 30 marmitas (D1 6, D2 12, D3 6, D4 6) · cliente nova em 14/12/2026

Cardápio Fit Club (personalizado). D2 é 2x por semana, por isso 12 un (distribuição assumida: a confirmar). "100 g de legumes" = 50 g brócolis + 50 g cenoura cozida (assumido).
- D1: 130 g iscas de carne aceboladas · 60 g arroz branco · 40 g ervilha · 100 g legumes (330 g)
- D2: 100 g purê de moranga · 50 g brócolis · 50 g couve-flor · 130 g carne desfiada (330 g)
- D3: 130 g frango grelhado · 80 g batata-doce · 40 g ervilha · 100 g legumes (350 g)
- D4: 130 g carne moída · 60 g arroz branco · 80 g grão-de-bico · 100 g legumes (370 g)

#### Duda Aguirre · 30 marmitas (DU1 8, DU2 8, DU3 7, DU4 7)

**Atualização de 10/12/2026 (vale para os próximos pedidos):** DU1 = 90 g fusilli · 20 g molho branco · **130 g carne moída ao molho** · 50 g brócolis · 50 g cenoura (340 g). DU2 = 110 g arroz · 130 g strogonoff de frango · **100 g feijão preto** · 50 g repolho · 50 g milho (440 g). DU3 = 110 g arroz · **130 g iscas de carne grelhadas** · **100 g feijão preto** · 50 g cenoura · 50 g repolho (440 g). DU4 sem mudança.

Semana de 16/11/2026.

**Atualização de 18/12/2026:** as iscas da DU3 usam a ficha **Iscas de paleta grelhadas com caldo (P10)** (1.138 g/kg): sem molho da carne, o caldo fica na isca.

Cabeçalho do PDF: DUDA AGUIRRE · 30 marmitas · 8 DU1 · 8 DU2 · 7 DU3 · 7 DU4

```
DU1 · Duda
  90 g          fusilli
  20 g          molho branco (sobre a massa
  130 g         iscas de carne grelhadas
  50 g          brócolis
  50 g          cenoura
  DU2 · Duda
  110 g         arroz branco
  130 g         strogonoff de frango
  50 g          repolho refogado
  50 g          milho
  DU3 · Duda
  110 g         arroz branco
  130 g         carne moída ao molho de tom
  50 g          cenoura
  50 g          repolho refogado
  DU4 · Duda
  250 g         purê de batata (cobertura)
  130 g         frango desfiado (fundo)
  50 g          brócolis
  50 g          milho
  20 g          mussarela (sobre o purê)

                8 un · 340 g · G302
 a)
                8 un · 340 g · G302
                7 un · 340 g · G302
 mate
                7 un · 500 g · G302
(embalagem G302 · adesivo genérico de personalizada · montar tudo frio)
```

#### Edson Cardoso · 20 marmitas

Cabeçalho do PDF: EDSON CARDOSO · 20 marmitas · 5 ED1 · 5 ED2 · 5 ED2B · 5 ED3B

```
ED1 · Edson
  100 g         arroz branco
  200 g         carne moída ao molho de tom
  70 g          feijão preto
  50 g          brócolis
  50 g          abobrinha refogada
  ED2 · Edson
  100 g         batata-doce assada
  200 g         frango teriyaki
  70 g          feijão preto
  50 g          purê de moranga
  50 g          couve refogada
  ED2B · Edson
  100 g         arroz branco
  200 g         frango teriyaki
  70 g          feijão preto
  50 g          purê de moranga
  50 g          couve refogada
  ED3B · Edson
  100 g         arroz branco
  200 g         carne de panela desfiada
  70 g          feijão preto
  50 g          brócolis
  50 g          abobrinha refogada

               5 un · 470 g · G302
mate
               5 un · 470 g · G302
               5 un · 470 g · G302
               5 un · 470 g · G302
(embalagem G302 · adesivo genérico de personalizada · montar tudo frio)
```

#### Filipe · 30 marmitas (F1, F4, F5, B2, B4, B5, 5 de cada)

Cabeçalho do PDF: FILIPE · PRODUÇÃO E MONTAGEM · 30 marmitas · 5 de cada · 5 F1 · 5 F4 · 5 F5 · 5 B2 · 5 B4 · 5 B5

```
F1 · ALMOÇO                                   5 unidades · 450 g
Arroz branco com frango grelhado ao molho de tomates, feijão,
cenoura e brócolis
100 g arroz branco
125 g peito de frango grelhado
25 g     molho de tomate (sobre o frango)
100 g feijão preto
50 g     cenoura cozida
50 g     brócolis cozido

F4 · ALMOÇO                                    5 unidades · 510 g
Batata-doce assada com frango teriyaki, feijão, couve-flor e cenoura
160 g batata-doce assada
150 g frango teriyaki
100 g feijão preto
50 g     couve-flor cozida
50 g     cenoura cozida

F5 · ALMOÇO                                   5 unidades · 500 g
Batatas rústicas com salmão grelhado, couve-flor e beterraba
250 g batata rústica
150 g salmão grelhado
50 g     couve-flor cozida
50 g     beterraba cozida
B4 · ALMOÇO                                   5 unidades · 530 g
Purê de batatas com carne moída light e legumes
280 g purê de batata
150 g carne moída light ao molho
50 g     cenoura cozida
50 g     brócolis cozido

  B2 · ALMOÇO                                     5 unidades · 450 g
  Arroz branco com iscas de alcatra aceboladas, feijão, brócolis e
  beterraba
  100 g arroz branco
  150 g iscas de alcatra aceboladas
  100 g feijão preto
  50 g     brócolis cozido
  50 g     beterraba cozida
  B5 · ALMOÇO                                     5 unidades · 390 g
  Spaghetti ao molho sugo com almôndegas, cenoura e beterraba
  115 g espaguete
  25 g     molho sugo (sobre a massa)
  150 g almôndegas
  50 g     cenoura cozida
  50 g     beterraba cozida
(embalagem G302 · adesivo genérico de personalizada · montar tudo frio)
```

#### Guilherme Rodrigues · 60 marmitas

Cabeçalho do PDF: GUILHERME RODRIGUES · 60 marmitas · 30 almoços + 30 jantas · 10 de cada opção · Montagem por código

```
(embalagem G302 · adesivo genérico de personalizada · montar tudo frio)
```

#### Juliana Pivetta · 15 marmitas

Cabeçalho do PDF: JULIANA PIVETTA · 15 marmitas · 3 JU1 · 2 JU2 · 3 JU3 · 4 JU4 · 3 JU5

```
JU1 · Juliana
80 g    arroz integral
100 g   frango teriyaki
100 g   feijão preto
50 g    cenoura
50 g    ervilha
JU2 · Juliana
80 g    espaguete integral
20 g    molho vermelho (sobre
100 g   frango desfiado
80 g    feijão preto
30 g    ervilha
40 g    moranga em cubos
30 g    milho
JU3 · Juliana
100 g   batata rústica
100 g   salmão grelhado
80 g    lentilha
50 g    ervilha
50 g    beterraba

           3 un · 380 g · G302
           2 un · 380 g · G302
a massa)
           3 un · 380 g · G302

 JU4 · Juliana
 100 g        tilápia grelhada
 70 g         moranga em cubos
 70 g         milho
 JU5 · Juliana
 80 g         bife de frango grelhado
 20 g         molho vermelho (sobre
 70 g         cenoura
 70 g         beterraba
Montar com todos os componentes já frios. Pers
G302.

                       4 un · 240 g · G302
                       3 un · 240 g · G302
o frango)
sonalizadas: adesivo genérico · embalagem

  JULIANA PIVETTA · FICHAS TÉCNICAS DO DIA
Ervilha e milho (in natura congelados)                0.70 kg
INGREDIENTES (para 0.70 kg): Ervilha ou milho in natura congelados 700 g
TEMPOS: Sem cocção adicional: usar direto da embalagem
1. A ervilha e o milho são usados como vêm no pacote in natura congelado, sem cocção adici
2. Porcionar direto na marmita, ainda gelados.
   Não descongelar antes de porcionar. Descongelar e recongelar cria cristais de gelo e amol
Feijão preto caseiro         0.46 kg
INGREDIENTES (para 0.46 kg): Feijão preto cru 152 g · Água para cozimento 805 ml · Folha de
média) 23 g · Azeite ou óleo 7 ml · Sal 6 g
TEMPOS: Panela de pressão: 25–30 minutos após pegar pressão Apuro final: 10 minutos em fo
1. Processo idêntico ao feijão carioca, com dois ajustes: o grão preto pede 5 minutos a mais d
2. Cozinhar na pressão com louro por 25 a 30 minutos após pegar pressão.
3. Dourar cebola e alho no óleo, acrescentar o pó de bacon por 30 segundos em fogo baixo.
4. Levar duas conchas de feijão com caldo para o refogado, amassar parte dos grãos e devolv
5. Apurar 10 minutos em fogo meio-aberto e ajustar o sal.
   O feijão preto solta mais amido e escurece o caldo — ele engrossa mais que o carioca no fr
   mesmo resfriamento — a cor migra.
Tilápia grelhada        0.40 kg
INGREDIENTES (para 0.40 kg): Filé de tilápia 560 g · Alho triturado 6 g · Páprica 4 g · Lemon p
TEMPOS: —
Moranga cabotiá refogada em cubos                   0.36 kg
INGREDIENTES (para 0.36 kg): Moranga cabotiá com casca 540 g · Manteiga ou azeite 9 ml · A
TEMPOS: Cozimento em cubos: 8–10 minutos, até macia mas inteira Refogado: 2–3 minutos
1. Descascar e cortar a moranga em cubos médios e uniformes.
2. Cozinhar em água fervente por 8 a 10 minutos, até ficar macia mas ainda inteira. Escorrer
3. Refogar rapidamente com alho na manteiga ou azeite, por 2 a 3 minutos, temperando com
4. Espalhar em assadeira e esfriar rápido para não continuar cozinhando.
   Cubos passados do ponto viram purê na marmita. Cozinhar até macia, nunca até desmanc
   produção qual versão vai em cada marmita (L8 e H3 pedem 'moranga'): purê ou cubos refo
Cenoura grelhada em palito              0.36 kg
INGREDIENTES (para 0.36 kg): Cenoura descascada 403 g · Azeite 5 ml · Sal 3 g
TEMPOS: Frigideira: 2–3 minutos, só para grelhar levemente
1. Descascar e cortar a cenoura em palitos uniformes.
2. Aquecer a frigideira com um fio de azeite.
3. Passar os palitos rapidamente para dar uma leve grelhada, cerca de 2 a 3 minutos.
4. Temperar com sal e espalhar em assadeira para esfriar.
   Este é o preparo-padrão de cenoura para todas as marmitas do cardápio. Dois a três minut
   uniformes garantem que o lote inteiro fique no mesmo ponto.
Beterraba cozida em cubos              0.36 kg
INGREDIENTES (para 0.36 kg): Beterraba crua com casca 450 g · Sal 3 g · Azeite 4 ml
TEMPOS: Cozimento: 30–40 min com casca
1. Cozinhar inteira e com casca até macia.
2. Descascar morna, cortar em cubos, temperar com sal e azeite.
   Cozinhar com casca preserva a cor.
   A beterraba tinge: cortar por último, em tábua separada.
Frango teriyaki        0.30 kg
INGREDIENTES (para 0.30 kg): Filé de peito de frango em cubos 405 g · SALMOURA — Água 40
Azeite 8 ml · MOLHO — Shoyu 27 ml · MOLHO — Açúcar mascavo 16 g · MOLHO — Mel 5 g · M
MOLHO — Gergelim para finalizar 2 g
TEMPOS: Salmoura: 20–30 minutos Grelha: 3–4 min + 2–3 min Redução do molho: 3–4 minuto
1. Preparar o frango exatamente como o frango grelhado da L7: salmoura, escorrer bem, tem
   3 do outro). Deixar descansar.
2. Molho teriyaki: levar ao fogo shoyu, açúcar mascavo, mel, água e gengibre. Ferver branda
3. Dissolver o amido em um pouco de água fria e incorporar, mexendo até o molho velar a co
4. Envolver o frango grelhado no molho ainda morno, na proporção de 150 g de molho por qu
5. Espalhar em assadeira rasa, esfriar rapidamente e finalizar com gergelim no momento da
   O molho teriyaki caramela rápido. Reduzir demais transforma o glace em caramelo duro de
   sobre o frango grelhado resseca a carne. Esta preparação é uma proposta técnica construí
   bancada e o rendimento travado antes de entrar na produção.
Batata rústica assada           0.30 kg
INGREDIENTES (para 0.30 kg): Batata inglesa crua com casca 420 g · Páprica defumada 4 g ·
TEMPOS: —
Salmão grelhado          0.30 kg
INGREDIENTES (para 0.30 kg): Filé de salmão 420 g · Sal 5 g · Alho amassado 4 g · Lemon pe
TEMPOS: 1º lado 3–4 min · 2º lado 2 min
1. Temperar com alho, lemon pepper e sal.
2. Frigideira bem quente com fio de azeite.
3. Não mexer por 3 a 4 min; virar uma vez, mais 2 min.
4. Retirar e resfriar em assadeira rasa.
   Fator 1,4 kg cru por quilo, igual ao da tilápia — ainda não medido.
   Resfriar isolado, para não passar aroma.
Arroz integral cozido          0.24 kg
INGREDIENTES (para 0.24 kg): Arroz integral cru 80 g · Sal grosso para a água 4 g · Alho amas
TEMPOS: Cozimento: 35–40 min
1. Cozinhar em água salgada abundante até al dente.
2. Escorrer e lavar em água fria.
3. Regar com o óleo de alho e soltar com garfo.
   Sai firme: amolece no reaquecimento.

 ional.
lece o grão. FC 1,00: o cálculo de compra é direto — 1 kg comprado é 1 kg porcionado.
 e louro 0 un · Pó de bacon 8 g · Alho amassado (3 dentes) 4 g · Cebola picada fina (1/2
ogo meio-aberto
de pressão e um pouco mais de água.
 ver à panela principal.
 reezer, então deixar visivelmente mais ralo. Não misturar lotes de preto e carioca no
pepper 6 g · Sal 7 g · Azeite ou manteiga para a frigideira 10 ml
 Alho amassado 4 g · Noz-moscada 0 g · Sal 4 g
r bem.
m sal e noz-moscada.
char. Refogado é acabamento, não cocção. A moranga já sai cozida da água. Verificar com a
 ogados. Este manual mantém as duas fichas com o mesmo fator de rendimento.
 tos, não mais. A cenoura precisa sair crocante — ela amolece no reaquecimento. Palitos
05 ml · SALMOURA — Sal refinado 12 g · SALMOURA — Açúcar 6 g · Alho triturado 6 g ·
MOLHO — Água 14 ml · MOLHO — Gengibre ralado 2 g · MOLHO — Amido de milho 2 g ·
os até velar a colher
mperar com alho e azeite e grelhar em fogo alto (3 a 4 minutos de um lado sem mexer, 2 a
amente por 3 a 4 minutos.
olher.
 uilo de frango.
 montagem.
 epois de gelado. Envolver o frango fora do fogo , só com o calor residual — molho fervendo
 ída sobre a base de frango grelhado da L7. A receita do molho deve ser validada em
 Lemon pepper 4 g · Azeite 14 ml · Sal 4 g
epper 4 g · Azeite 8 ml
 ssado 2 g · Azeite 5 ml

Lentilha cozida        0.24 kg
INGREDIENTES (para 0.24 kg): Lentilha crua 64 g · Água para cozimento 233 ml · Folha de lou
TEMPOS: Demolho: 1–2 horas (opcional, acelera e uniformiza) Cozimento: 15–20 minutos em á
1. Lavar a lentilha em água corrente e descartar grãos quebrados.
2. Cozinhar em água fervente com o louro, sem sal , por 15 a 20 minutos, até o grão ficar ma
3. Escorrer, reservando um pouco do líquido de cozimento.
4. Refogar cebola e alho no azeite, devolver a lentilha escorrida e envolver por 2 minutos.
5. Ajustar o sal só neste momento e acrescentar um pouco do líquido reservado se precisar d
   Fator aferido em produção real (09/2026): 1,743 kg crus renderam 6,5 kg. Ficha ajustada p
   durante o cozimento endurece a casca da lentilha — só temperar no final. Grão inteiro, nun
   informado pela operação (FR 2,3) com verificação de bancada recomendada: 415 g × 2,4 =
Frango grelhado em cubos (com salmoura)                     0.24 kg
INGREDIENTES (para 0.24 kg): Filé de peito de frango em cubos 360 g · SALMOURA — Água em
Açúcar 5 g · Páprica 4 g · Alho triturado 5 g · Vinagre 5 ml · Azeite para a marinada 7 ml
TEMPOS: Salmoura: 20–30 minutos Marinada: 15 minutos Grelha: 3–4 min do primeiro lado + 2
1. Salmoura (técnica antiborrachudo): dissolver 2 colheres de sopa rasas de sal (30 g) e 1 col
   não adoça — ele serve para ajudar a dourar a bordinha na frigideira.
2. Deixar o frango na salmoura, escorrer muito bem e só então temperar.
3. Marinada: misturar o frango com páprica, alho, vinagre e azeite. Deixar descansar por 15 m
4. Fogo alto: aquecer bem uma frigideira antiaderente de fundo grosso. Não precisa colocar m
5. O tempo: grelhar por 3 a 4 minutos do primeiro lado sem mexer, para criar crosta dourada
6. O descanso (crucial para suculência): retirar da frigideira e deixar descansando antes de p
   Na P8 vira frango cremoso: 120 g de iscas de frango grelhado + 40 g de molho branco, po
   congelado. Não pular esta etapa. Escorrer muito bem depois da salmoura , senão o frango
   impede a formação da crosta. Descanso obrigatório antes de porcionar. Cortar/porcionar n
Frango desfiado ao molho             0.20 kg
INGREDIENTES (para 0.20 kg): Peito de frango em cubos grandes e uniformes 216 g · Água pa
amassado 2 g · Molho de tomate natural (ver ficha de molho sugo) 46 g
TEMPOS: Panela de pressão: 15–20 minutos após pegar pressão Refogado final: 3–4 minutos
1. Cortar os filés de peito em cubos grandes e uniformes — isso ajuda a cozinhar por igual e f
2. Colocar o frango na panela de pressão, cobrir com água e adicionar o sal. Levar ao fogo alt
3. O truque: abrir a panela, retirar quase todo o caldo e guardá-lo em uma caneca (será usad
4. Desfiar à mão ou com desfiador. Nunca usar o mixer.
5. Em outra panela grande, aquecer o azeite e refogar a cebola e o alho até começarem a do
6. Adicionar o molho de tomate natural e mexer por 1 minuto em fogo baixo, para fritar os te
7. Despejar o frango desfiado nessa panela e misturar muito bem para pegar a cor e o sabor
   Rendimento corrigido em 09/2026: 1 kg pronto = 770 g de frango + 230 g de molho. A pro
   frango desfiado para 300 g de molho de tomate. O peso da ficha é do produto FINAL, já co
   no mixer. O mixer transforma a fibra em pasta e a textura não volta no reaquecimento. Gu
   produto congele seco. Cubos grandes e uniformes cozinham por igual; pedaços pequenos r
Espaguete integral cozido            0.16 kg
INGREDIENTES (para 0.16 kg): Espaguete integral seco 70 g · Água 720 ml · Sal grosso (10 g/
TEMPOS: Fervura: 6 minutos exatos Choque térmico: imediato, até esfriar por completo
1. Levar a água ao fogo com o sal grosso e esperar fervura plena antes de colocar a massa.
2. Cozinhar por 6 minutos cronometrados. A massa sai firme — ela termina o cozimento no re
3. Escorrer e passar imediatamente por água corrente fria (choque térmico) até a massa fica
4. Escorrer muito bem o excesso de água.
5. Regar com o fio de azeite e misturar com as mãos ou pegador até que todos os fios fiquem
   Choque térmico é obrigatório e imediato. Sem ele, o calor residual continua cozinhando a m
   azeite não é opcional. Nunca embalar a massa morna. Vapor preso vira cristal de gelo e en
Molho de tomate natural (sugo)               0.10 kg
INGREDIENTES (para 0.10 kg): Tomate maduro 140 g · Cebola picada 8 g · Alho amassado 2 g
TEMPOS: Refogado: 3–4 minutos Cozimento: 25–35 minutos em fogo baixo
1. Escaldar os tomates, retirar a pele e as sementes e picar.
2. Refogar cebola e alho no azeite até ficarem macios.
3. Acrescentar o tomate, o sal e o açúcar e cozinhar em fogo baixo por 25 a 35 minutos, até e
4. Bater ou amassar conforme a textura desejada e finalizar com as ervas fora do fogo.
   Este molho é base de várias preparações do cardápio (carne moída, frango desfiado, fusilli
   marmitas. O açúcar corrige acidez, não adoça. 5 g por quilo é o teto. Receita proposta: a o
   versão em bancada e travá-la como padrão da casa.

uro 0 un · Cebola picada fina 12 g · Alho amassado 2 g · Azeite 4 ml · Sal 2 g
água fervente, sem pressão
acio mas inteiro.
de umidade.
para 268 g por kg. Se o grão estiver desmanchando, reduzir o tempo de cozimento. Sal
 nca papa. Lentilha passada do ponto vira purê no reaquecimento. Este é um fator
 = 1 kg. Conferir em uma produção real e travar o número. Proteínas
 m temperatura ambiente ou fria 360 ml · SALMOURA — Sal refinado 11 g · SALMOURA —
 2–3 min do segundo Descanso: 5 minutos
 lher de sopa rasa de açúcar (15 g) em 1 litro de água para cada quilo de frango. O açúcar
 minutos.
 mais óleo se já usou azeite na marinada.
a. Virar e grelhar por mais 2 a 3 minutos.
porcionar.
orcionados juntos. A salmoura é o que impede o frango de ficar borrachudo depois de
o cozinha na própria água em vez de grelhar. Não mexer nos primeiros 3–4 minutos. Mexer
na hora faz perder todo o suco.
ara cobrir 184 ml · Sal para o cozimento 3 g · Azeite 3 ml · Cebola picada 12 g · Alho
 facilita o desfiamento.
 to e, assim que pegar pressão, abaixar o fogo e contar 15 a 20 minutos.
do depois). Deixar apenas um fundinho de caldo com o frango.
ourar.
emperos e liberar os aromas.
 do refogado. Usar o caldo reservado para acertar a umidade.
oporção da casa é 1 kg de frango para 300 g de molho. A proporção da casa é 1 kg de
om molho — é esse o peso que vai para a balança de porcionamento. Nunca desfiar frango
uardar o caldo do cozimento. É ele que devolve umidade ao frango no final e evita que o
 ressecam antes de os grandes ficarem prontos.
/L de água) 7 g · Azeite de oliva (pós-choque) 2 ml
 eaquecimento do cliente.
ar totalmente fria ao toque.
m lubrificados.
massa e ela desanda no congelador. Massa sem azeite vira bloco único no freezer. O fio de
ncharca a marmita.
g · Azeite 2 ml · Sal 1 g · Açúcar (corrige a acidez) 0 g · Manjericão ou orégano 0 g
 encorpar.
 i ao sugo). Padronizá-lo em um único lote semanal reduz variação de sabor entre as
operação referencia 'molho de tomate natural reservado' sem ficha própria. Validar esta
(embalagem G302 · adesivo genérico de personalizada · montar tudo frio)
```

#### Juliana Pivetta · 30 marmitas

Cabeçalho do PDF: JULIANA PIVETTA · 30 marmitas · 6 JU1 · 4 JU2 · 6 JU3 · 8 JU4 · 6 JU5

```
(embalagem G302 · adesivo genérico de personalizada · montar tudo frio)
```

#### Juliana Pivetta · montagem 30 marmitas

Cabeçalho do PDF: JULIANA PIVETTA · MONTAGEM · 30 marmitas · 18 almoços + 12 jantares · embalagem G302 · adesivo genérico · 2 tipos de legume por marmita · montar

```
30 marmitas · 18 almoços + 12 jantares · embalagem G302 · a
tudo frio
  JU1 · Juliana
  ALMOÇO · Arroz integral com frango teriyaki, feijão preto e legum
  80 g           arroz integral
  100 g          frango teriyaki
  100 g          feijão preto
  50 g           cenoura
  50 g           ervilha
  JU2 · Juliana
  ALMOÇO · Espaguete integral ao molho vermelho com frango de
  80 g           espaguete integral
  20 g           molho vermelho (sobre a massa)
  100 g          frango desfiado
  80 g           feijão preto
  30 g           ervilha
  40 g           moranga cabotiá em cubos
  30 g           milho
  JU3 · Juliana
  ALMOÇO · Batata rústica com salmão grelhado, lentilha e legume
  100 g          batata rústica
  100 g          salmão grelhado
  80 g           lentilha
  50 g           ervilha
  50 g           beterraba
  JU4 · Juliana
  JANTAR · Tilápia grelhada com legumes
  100 g          tilápia grelhada
  70 g           moranga cabotiá em cubos
  70 g           milho
  JU5 · Juliana
  JANTAR · Bife de frango ao molho vermelho com legumes
  80 g           bife de frango grelhado
  20 g           molho vermelho (sobre o frango)
  70 g           cenoura
  70 g           beterraba

                                    6 un · 380 g · G302
mes
                                    4 un · 380 g · G302
esfiado, feijão e legumes
                                    6 un · 380 g · G302
es
                                    8 un · 240 g · G302
                                    6 un · 240 g · G302
(embalagem G302 · adesivo genérico de personalizada · montar tudo frio)
```

#### Michel Kovalski · 20 marmitas

Cabeçalho do PDF: MICHEL KOVALSKI · PERSONALIZADA · 20 marmitas · 10 almoços + 10 jantas · Montagem por código

```
(embalagem G302 · adesivo genérico de personalizada · montar tudo frio)
```

#### Marlei · montagem de terça

Cabeçalho do PDF: MARLEI · MONTAGEM · TERÇA · MAR1 · ALMOÇO · 4 unidades · 250 g

```
MAR1 · ALMOÇO
  Strogonoff de carne com cenoura e couve
  130 g      strogonoff de carne
  60 g       cenoura
  60 g       couve refogada
  MAR2 · ALMOÇO
  Iscas de carne aceboladas com purê de moranga e repolho roxo
  130 g      iscas de carne aceboladas
  60 g       purê de moranga
  60 g       repolho roxo refogado
  MAR3 · ALMOÇO
  Carne moída com brócolis ao molho branco
  130 g      carne moída ao molho de tomate
  80 g       brócolis
  40 g       molho branco (sobre o brócolis)
  MAR4 · ALMOÇO
  Iscas de frango teriyaki com brócolis e abobrinha
  130 g      iscas de frango teriyaki
  60 g       brócolis
  60 g       abobrinha
  MAR5 · ALMOÇO
  Iscas de frango grelhado com cenoura e repolho refogado
  130 g      iscas de frango grelhado
  60 g       cenoura
  60 g       repolho refogado
  MAR6 · ALMOÇO
  Iscas de frango ao molho de tomates com purê de moranga e bró
  110 g      iscas de frango grelhado
  20 g       molho de tomate (sobre o frango)
  60 g       purê de moranga
  60 g       brócolis

                               4 unidades · 250 g
                               3 unidades · 250 g
                               4 unidades · 250 g
                               3 unidades · 250 g
                               3 unidades · 250 g
                               3 unidades · 250 g
ócolis
dos os componentes já frios.
(embalagem G302 · adesivo genérico de personalizada · montar tudo frio)
```

#### Lote sem glúten e sem lactose · 60 marmitas

Shoyu do teriyaki antigo tinha glúten e soja; o teriyaki novo (mascavo, vinagre, água) não tem.

Cabeçalho do PDF: SEM GLÚTEN / SEM LACTOSE · PERSONALIZADA · 60 marmitas · 30 almoços + 30 jantas · ATENÇÃO — PRODUÇÃO SEM GLÚTEN E SEM LACTOSE. Panelas, escorredor, tábuas e utensílios exclusivos. Não reaproveitar água de cozimento de massa

```
(embalagem G302 · adesivo genérico de personalizada · montar tudo frio)
```

#### Personalizadas · montagem de quinta e sexta

Cabeçalho do PDF: QUINTA · MONTAGEM · SILVIA WOLFF · 20 marmitas · 10 de carne + 10 de frango · embalagem G302 · adesivo genérico · 2 legumes por marmita

```
20 marmitas · 10 de carne + 10 de frango · embalagem G302 ·
  S1 · Silvia
  Strogonoff de carne com abobrinha e moranga
  120 g          strogonoff de carne
  60 g           abobrinha
  60 g           moranga cabotiá em cubos
  S2 · Silvia
  Iscas de carne aceboladas com couve-flor e berinjela
  120 g          iscas de carne aceboladas
  60 g           couve-flor
  60 g           berinjela
  S3 · Silvia
  Carne moída com brócolis ao molho branco
  120 g          carne moída ao molho de tomate
  80 g           brócolis
  40 g           molho branco (sobre o brócolis)
  S4 · Silvia
  Iscas de frango teriyaki com brócolis e moranga
  120 g          iscas de frango teriyaki
  60 g           brócolis
  60 g           moranga cabotiá em cubos
  S5 · Silvia
  Iscas de frango grelhado com abobrinha e couve-flor
  120 g          iscas de frango grelhado
  60 g           abobrinha
  60 g           couve-flor
  S6 · Silvia
  Iscas de frango ao molho de tomates com berinjela e brócolis
  100 g          iscas de frango grelhado
  20 g           molho de tomate (sobre o frango)
  60 g           berinjela
  60 g           brócolis

                                    4 un · 240 g · G302
                                    3 un · 240 g · G302
                                    3 un · 240 g · G302
                                    4 un · 240 g · G302
                                    3 un · 240 g · G302
                                    3 un · 240 g · G302

30 marmitas · 5 de cada · embalagem G302 · adesivo genérico
  R1 · Raquel
  Arroz com carne moída light, couve e moranga
  60 g           arroz branco
  120 g          carne moída light ao molho de tomate
  120 g          couve refogada
  70 g           moranga cabotiá em cubos
  R2 · Raquel
  Penne ao molho de tomates com frango desfiado, moranga e cen
  55 g           penne
  15 g           molho de tomate (sobre o penne)
  120 g          frango desfiado
  70 g           moranga cabotiá em cubos
  120 g          cenoura
  R3 · Raquel
  Arroz com iscas de alcatra grelhadas, feijão e moranga
  60 g           arroz branco
  120 g          iscas de alcatra grelhadas
  80 g           feijão preto
  120 g          moranga cabotiá em cubos
  R7 · Raquel
  Pappardelle ao molho de tomates com almôndegas, beterraba e
  45 g           pappardelle
  15 g           molho de tomate (sobre a massa)
  110 g          almôndegas
  45 g           beterraba em cubos
  45 g           cenoura
  R8 · Raquel
  Arroz com carne moída light, feijão, beterraba e cenoura
  60 g           arroz branco
  110 g          carne moída light ao molho de tomate
  80 g           feijão preto
  30 g           beterraba em cubos
  30 g           cenoura
  R9 · Raquel
  Arroz com carne moída light, lentilha e moranga
  60 g           arroz branco
  110 g          carne moída light ao molho de tomate
  80 g           lentilha
  60 g           moranga cabotiá em cubos

UEL ABELIN
o · R1 com couve no lugar da abobrinha
                                     5 un · 370 g · G302
                                     5 un · 380 g · G302
 noura
                                     5 un · 380 g · G302
                                     5 un · 260 g · G302
e cenoura
                                     5 un · 310 g · G302
                                     5 un · 310 g · G302

  FRANGO
25 marmitas · embalagem G306 · sem adesivo próprio (código
  M08 · Mounjaro
  Mounjaro · strogonoff de frango com arroz
  80 g           arroz branco
  120 g          iscas de frango (strogonoff)
  25 g           molho de strogonoff

JARO STROGONOFF DE
novo)
              25 un · 225 g · G306
(embalagem G302 · adesivo genérico de personalizada · montar tudo frio)
```

Outros clientes registrados sem PDF no ambiente: Gabi (G1A a G6J, no catálogo acima), Maicon Mendes (MA1 a MA4), Homero, Vivian e Marcio. Clarissa, Angelina e Itaúna só têm a montagem de 30/11.

---
## 10. Estoque, embalagens e pendências

- Embalagens: **G302** (padrão) e **G306** (Mounjaro, exclusiva). Contagem real ainda não informada; o sistema web zerou os dois.
- Adesivos: cardápio fixo por código (zerados no sistema, exceto H2 54 antigos e C3 4); personalizadas usam o genérico.
- Contagem de adesivos é toda sexta-feira (lembrete no calendário do João). Pedido de frango e embalagens é recorrente na sexta; pedir frango toda quinta.
- Estoque de insumos de 28/11 (lançado em *Estoque atual*): páprica defumada 750 g, bacon em pó 600 g, lemon pepper 2 kg, sal 4,5 kg, açúcar mascavo 1,5 kg, açúcar 2 kg, penne 1,5 kg, arroz 2 kg, feijão preto 3 kg, vinagre 1,5 L, óleo 900 ml, leite 2 L, creme de leite 600 g, carne moída 3,4 kg, batata-doce com casca 2 kg, cebola 6 kg, ervilha/milho 2 kg. Também informado e não lançado em itens: canela 150 g, papanelli 800 g, espaguete integral 1 kg, parafuso 1,5 kg, lentilha 400 g, panko 2 kg. Esse estoque já foi consumido pela semana de 30/11.
- Sistema web (artefato "FitLab · Sistema de produção"): versão publicada ainda com composições antigas de L2/L9 e teriyaki. O arquivo atualizado é `fitlab-sistema.html` (publicar quando a rede permitir).
- **Pendências:** quantidades de manjericão (L2) e linhaça (L9); aferir rendimento do teriyaki novo e se amido/gengibre/gergelim ficam; L7 pesar o lote real; P7/M06 gramas reais de molho; L2 porção real de penne; embalagem nova (qual); M08/H7 como códigos fixos?; tempero da Rosa; C3 sem ficha; sacolas; ficha técnica no projeto precisa ser substituída pela rev. 29; atualizar o manual.
