---
name: operacoes-lista-producao
description: Gera as folhas da semana de produção da FitLab (folha de produção por dia, lista de compras, montagem das personalizadas e lista de adesivos) a partir do pedido que o João manda (dias × códigos × quantidades, personalizadas, almoço da equipe, estoque). Use sempre que ele pedir "produção da semana", "lista de produção", "fichas da produção", "lista de compras da produção", "montagem", "adesivos", mandar códigos com quantidades (ex.: "SEG 60 P14, 50 L2") ou colar estoque e vendas de marmitas.
---

# Folhas da semana de produção · FitLab

Uma tarefa, um resultado: o João manda o pedido da semana e recebe, prontas para imprimir em A4, as folhas de **produção**, **compras**, **montagem** e **adesivos**, mais os **adesivos prontos para imprimir** de cada dia, já com a data de fabricação.

## Quando usar

- Toda vez que o João mandar a produção da semana (normalmente na quarta, valendo a partir da segunda).
- Quando ele pedir só uma das folhas. Calcule a semana inteira e entregue a folha pedida.
- Quando ele mandar estoque e vendas em vez do pedido. Nesse caso, primeiro **sugira o pedido** (passo 2) e espere o OK antes de gerar as folhas.

## Fonte única

**`operacoes/producao/base/fitlab-base-completa.md`**. Leia as seções relevantes **antes de calcular**:
- **§1:** contexto, mudanças recentes e pendências
- **§2:** regras da casa
- **§3:** cardápio (39 códigos, gramagem e fator)
- **§4–5:** fatores de cocção e o histórico deles
- **§6:** fichas técnicas (insumos por kg pronto)
- **§7:** modelos das folhas, com exemplos reais
- **§8:** lógica de cálculo
- **§9:** personalizadas (catálogo e histórico)
- **§10:** estoque e embalagens

O arquivo é grande. Procure pelo código ou pelo nome da preparação em vez de ler tudo.

## O que pedir ao João (se não vier)

1. **Pedido por dia:** código e quantidade (ex.: `SEG 60 P14 · 50 L2`).
2. **Personalizadas:** cliente, códigos e quantidades. Se o pedido já existe no §9, reaproveite a composição.
3. **Almoço da equipe** do dia, se houver.
4. **Estoque:** de insumos (para descontar nas compras), de adesivos e embalagens, e partes já prontas no freezer.

Se faltar o dia de alguma personalizada, assuma um dia e **avise**.

## Passo a passo

1. **Ler a base:** §1 (mudanças recentes e pendências), §2 (regras da casa) e as fichas dos códigos pedidos.
2. **Sugerir o pedido** (só quando vier estoque e vendas em vez do pedido):
   - Mínimo de 15 em estoque e meta de cerca de 50.
   - Estoque projetado na segunda = estoque de hoje − venda/dia × 5. Se o projetado ficar abaixo de 15, o item entra.
   - Quantidade: 50 para os que mais vendem, 40 a 45 para o resto.
   - Capacidade: cerca de 150 marmitas por dia, 3 opções.
3. **Calcular por dia:**
   - kg pronto de cada preparação = g por marmita × quantidade, somando os códigos que usam a mesma preparação.
   - Insumo cru = kg pronto × fator (§3/§4), expandido em insumos pelas fichas do §6.
   - Aplique as regras especiais: couve +10%; P5 em unidades (2 massas por marmita); penne da L2 com 25 g seco por marmita; strogonoff com carne e molho separados; teriyaki novo (sem shoyu e sem mel); manjericão da L2 e linhaça da L9 numa linha "adicionar"; extras de montagem (mussarela, linhaça, mix de grãos); feijão preto em tudo, exceto P3 e P14 (carioca); iscas de paleta, nunca de alcatra.
   - Some o almoço da equipe: 600 g pronto de cada item, ou 300 g de molho de tomate quando ele acompanha massa.
   - Abata o que já estiver pronto no freezer.
4. **Folha de produção:** uma página por dia, como no modelo do §7.1.
   - Cabeçalho com o dia e o total de marmitas, e uma faixa com `qtd + código`.
   - Tabela **Preparação · Produzir (kg pronto) · Insumo cru · OK**, agrupada em CARBOIDRATOS / PROTEÍNAS / LEGUMES / LEGUMINOSAS E MOLHOS.
   - Preparação com molho, cebola ou farofa mostra o total e, embaixo, as partes (↳).
   - Molho da própria carne: se o dia tiver L2, L4, L5, H6, P1 ou P14, escreva no RODAPÉ da folha do dia, em destaque: "⚠ Guardar o molho da carne para [códigos do dia] · cerca de 40 g por marmita". Não calcular nem pôr em compras. Na montagem, linha "+40 g molho da própria carne ★ por cima da carne".
   - Na carne moída ao molho e no frango desfiado ao molho, escreva na folha "⚠ pesar o molho: só o desta linha vai na panela" (molho a mais gerou sobra em 09/12).
   - Rodapé: observações, almoço em caixa grande e avisos em faixa laranja.
   - A coluna **OK** é o espaço da cozinheira.
5. **Lista de compras** (§7.2):
   - Carnes em **2 lotes**: o da segunda cobre de segunda a quarta; o da quinta cobre quinta e sexta.
   - Hortifrúti já com a perda de limpeza.
   - Seções: congelados e laticínios; secos, temperos e demais.
   - Colunas **precisa / tenho / comprar** quando vier estoque. Sem estoque, diga isso no topo da lista.
6. **Montagem das personalizadas** (§7.3): uma folha por cliente, no formato `CÓDIGO · N un · peso g` com uma linha por item.
   - Adesivo genérico e embalagem G302 (G306 para Mounjaro).
   - Pelo menos 2 legumes por marmita. +10% de carne quando o pedido pedir.
   - O cardápio fixo **não** tem lista de montagem nova: vale a montagem de parede.
7. **Adesivos** (§7.4): Código · Marmita · Dia · Precisa · Estoque · Imprimir.
   - **Além da lista, gere os adesivos prontos (80 x 30 mm, L42 Pro)** de cada código do cardápio fixo, com a data de fabricação do dia em que ele é produzido e validade de 90 dias. Um PDF por código, por dia:
     ```bash
     python3 adesivos/gerar_adesivo.py --codigos P5,L1 --fabricado 10/12/2026 \
         --saida operacoes/producao/semanas/AAAA-MM-DD/adesivos/quinta-10-12
     ```
   - Saem `CÓDIGO_fab_DD-MM-AAAA.pdf` (para imprimir) e os PNG de 203 dpi (para o BarTender).
   - Nome e peso vêm de `adesivos/cardapio.csv`. Código novo ou peso alterado: atualize esse arquivo junto com o §3 da base.
   - Personalizadas não entram: usam o adesivo genérico.
   - **Anexe os PDFs dos adesivos na mesma resposta**, separados por dia, e diga a quantidade de cada um (a do pedido).
8. **Gerar os arquivos:**
   - HTML em A4 convertido para PDF (Playwright/Chromium), em `operacoes/producao/semanas/AAAA-MM-DD/`.
   - Nomes: `producao.pdf`, `compras.pdf`, `montagem.pdf`, `adesivos.pdf`.
   - **Anexe os PDFs na mesma resposta.**
   - Se o João pedir, passe a lista de compras para o Trello (quadro "01 - Fit Lab.", cartões Carnes / Hortifrúti / Temperos / Restante).
9. **Avisos no final:** fatores estimados (§4 "estimado"), pendências do §1 que afetam a semana, dias acima de 150, estoque que não veio.
10. **Aprender:** toda correção do João (fator, gramagem, regra) vira atualização na base:
    - mude o arquivo `fitlab-base-completa.md`;
    - registre no §5 com data, antes, depois e motivo;
    - anote em `memoria/rotina.md`;
    - faça commit no repositório padrão.

## Exemplo real

Pedido da segunda, 07/12: `60 P14 · 50 L2` (110 marmitas). Trecho da folha que saiu:

```
SEGUNDA                                        110 marmitas
60 P14 · 50 L2
Preparação                     Produzir   Insumo cru      OK
CARBOIDRATOS
Arroz branco soltinho          7,20 kg    2,808 kg arroz  [ ]
Penne cozido (L2)              5,00 kg    1,250 kg penne  [ ]
 ↳ manjericão fresco           adicionar  100 g           [ ]
PROTEÍNAS
Iscas de carne aceboladas     13,20 kg    ↓ separado
 ↳ iscas de carne             11,55 kg    16,500 kg paleta [ ]
 ↳ cebola refogada             1,65 kg    3,300 kg cebola  [ ]
LEGUMES
Cenoura grelhada em palito     3,00 kg    3,360 kg        [ ]
Ervilha e milho                2,00 kg    2,000 kg        [ ]
LEGUMINOSAS E MOLHOS
Feijão carioca caseiro         7,20 kg    2,376 kg        [ ]
Molho bechamel                 3,50 kg    4,295 L leite   [ ]
```

Conta de conferência: 50 L2 × 100 g de penne = 5,00 kg pronto. Pela regra própria da L2 (25 g seco por marmita), isso dá 1,250 kg de penne seco, mais 2 g de manjericão por marmita = 100 g.

## O que nunca fazer

- **Nunca inventar** fator, gramagem ou composição. Se um código ou preparação não está na base, pergunte.
- Nunca usar a composição antiga de L2 ou L9, nem o teriyaki com shoyu e mel.
- Nunca colocar personalizada na ficha oficial ou no cardápio. Personalizada usa adesivo genérico e não entra na contagem.
- Nunca entregar compras como "descontadas" sem o estoque informado.
- Nunca usar iscas de alcatra no cardápio fixo (é paleta). Nunca usar feijão carioca fora da P3 e da P14.
- Nunca passar de 150 marmitas por dia sem avisar.
- Nunca entregar só o texto: os PDFs vão anexados.

## Versão 1.0: o que ela ainda não faz

1. **Ainda depende de você:** o pedido da semana, o estoque de insumos (lançado à mão), a contagem de adesivos e embalagens, e a pesagem dos lotes para confirmar os fatores marcados como "estimado".
2. **Não conecta em nada:** não puxa estoque nem vendas do sistema de gestão, não lê a planilha *Lista de Estoque e Calculadora* (usa a cópia em `fitlab-base-completa.md`) e não dá baixa de estoque nem de adesivos. O OK da cozinheira é marcado no papel.
3. **Onde ainda erra:** nos fatores estimados (galeto, pappardelle, teriyaki novo, L7 e as fichas roxas) e nas pendências em aberto (porção real de penne da L2, gramas de molho da P7/M06, quantidades de manjericão e linhaça). A sugestão de pedido usa média de 7 dias e falha em semanas atípicas.

Skill 1.1 · método Expert Integrado (1.1: adesivos prontos por dia de produção)
