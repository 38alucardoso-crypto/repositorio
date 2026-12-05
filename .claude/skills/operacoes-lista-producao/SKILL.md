---
name: operacoes-lista-producao
description: Monta a lista semanal de produção de marmitas da FitLab (feita na quarta, vale a partir da segunda seguinte) a partir do estoque de marmitas e do relatório de vendas do sistema de gestão. Use sempre que o usuário pedir "lista de produção", "o que produzir semana que vem", "planejamento da produção", "lista de compras da produção", "plano de cocção" ou colar estoque/relatório de vendas de marmitas.
---

# Lista semanal de produção · FitLab

Uma tarefa, um resultado: a partir do estoque e das vendas, entregar a lista de produção da próxima semana pronta para a cozinha, com quantidades cru/cozido, espaço para o OK da cozinheira, lista de compras e lista de montagem das personalizadas.

## Quando usar

- Toda **quarta-feira**, para planejar a produção que começa na **segunda-feira seguinte**.
- Quando o usuário colar o estoque de marmitas ou o relatório de vendas e perguntar o que produzir.
- Quando pedir só uma parte (ex.: "só a lista de compras"): faça a lista inteira por dentro e entregue a parte pedida.

## O que pedir (e onde está o que já é fixo)

**Fixo (já salvo, não pedir de novo):**
- Cardápio da linha com códigos → `operacoes/producao/base/cardapio.md`
- Fichas técnicas (ingredientes e gramagem por porção) → `operacoes/producao/base/fichas-tecnicas.md`
- Plano de cocção (como a cozinha organiza o dia) → `operacoes/producao/base/plano-coccao.md`

Leia esses três arquivos antes de calcular. Se uma ficha estiver faltando, siga em frente e marque o item como **"ficha pendente"**.

**Da semana (pedir se não vier):**
1. **Estoque atual de marmitas**, por item (vem do sistema de gestão).
2. **Relatório de vendas** por item (ideal: últimos 7 dias, ou a curva de mais vendidos).
3. *(Opcional)* **Estoque de insumos**: é lançado à mão pelo usuário. Se não vier, a lista de compras sai como "necessidade total" e eu aviso isso.
4. *(Se houver)* **Marmitas personalizadas** da semana: cliente, composição e quantidade.

## Passo a passo

1. **Projetar o estoque até a segunda.** Para cada marmita:
   - venda média por dia = vendas dos últimos 7 dias ÷ 7
   - estoque projetado na segunda = estoque de hoje − (venda média por dia × dias até a segunda). De quarta para segunda são 5 dias.
   - Se o projetado der negativo, considere 0.
2. **Classificar a prioridade** pelo relatório de vendas: o terço que mais vende é **A**, o terço do meio é **B** e o terço que menos vende é **C**.
3. **Decidir o que entra na produção** (regra da FitLab: estoque nunca abaixo de 15, meta de cerca de 50 por item):
   - estoque de hoje **abaixo de 15** → entra, sempre;
   - estoque projetado na segunda **abaixo de 15** → entra (é o caso de "hoje tem 15, mas segunda já acabou");
   - estoque projetado **acima de 15** → não entra, a não ser que falte item para completar o dia (veja o passo 5).
4. **Definir a quantidade** de cada item que entra:
   - **A**: 50
   - **B**: 45
   - **C**: 40
   - Se o projetado na segunda ainda tiver unidades, a quantidade pode cair até o necessário para chegar a cerca de 50. Mínimo de 40 por item.
5. **Distribuir nos dias de produção.** A capacidade é de **cerca de 150 marmitas por dia, com 3 opções por dia** (cerca de 50 de cada).
   - Os itens A vão primeiro, a partir de segunda.
   - Feche cada dia com 3 opções. Se faltar a terceira, puxe o item com o menor estoque projetado entre os que ficaram de fora.
   - Nunca passe de 150 por dia sem avisar.
6. **Calcular insumos (cru → cozido).** Para cada item, use a ficha técnica: gramagem por porção × quantidade.
   - A ficha diz o peso **cozido** por porção. Converta para **cru** pelo fator de cocção da ficha.
   - Se a ficha não tiver o fator, use a tabela de referência abaixo e marque **"(fator estimado: conferir)"**.
   - Some os insumos repetidos do mesmo dia (ex.: frango de duas marmitas = uma panela só).
7. **Lista de compras.** Junte os insumos da semana inteira e desconte o estoque de insumos, se ele vier.
   - Arredonde para a embalagem de mercado (kg inteiro ou pacote).
   - Separe por seção: açougue, hortifrúti, mercearia, laticínios.
8. **Lista de montagem.** Só para as **personalizadas**, com cliente, composição, gramagem de cada componente e quantidade. As marmitas da linha não precisam.
9. **Entregar no formato abaixo.**

### Tabela de referência de fatores de cocção (usar só se a ficha não tiver)

| Insumo | Cru → cozido |
|---|---|
| Arroz branco / integral | 1 kg cru ≈ 2,5 kg cozido |
| Massa (penne, espaguete) | 1 kg cru ≈ 2,2 kg cozido |
| Feijão / lentilha | 1 kg cru ≈ 2,3 kg cozido |
| Peito de frango / filé | 1 kg cru ≈ 0,70 kg cozido |
| Carne bovina (alcatra, carne de panela, moída) | 1 kg cru ≈ 0,65 kg cozido |
| Tilápia | 1 kg cru ≈ 0,80 kg cozido |
| Batata, batata-doce, moranga | 1 kg cru (descascado) ≈ 0,95 kg cozido |
| Legumes (mix) | 1 kg cru ≈ 0,85 kg cozido |

### Formato da entrega

```
LISTA DE PRODUÇÃO · semana de [seg dd/mm] a [sex dd/mm]
Base: estoque de [data] · vendas de [período]

1) DECISÃO (por que cada item entrou)
Cód | Marmita | Estoque hoje | Venda/dia | Projetado seg | Prior. | Produzir

2) PRODUÇÃO POR DIA (para a cozinha)
SEGUNDA dd/mm (total: 150)
[ ] Cód · Marmita · 50 un
    Insumo | Por porção (cozido) | Total cozido | Total CRU
[ ] ...
OK da cozinheira: ________  Horário: ____

3) LISTA DE COMPRAS (semana)
Seção | Insumo | Necessário | Em estoque | Comprar

4) LISTA DE MONTAGEM (só personalizadas)
Cliente | Composição | Gramagem | Qtd | [ ] Montado

5) AVISOS
- fichas pendentes, fatores estimados, dias acima de 150, dados que faltaram
```

## Exemplo real

Entrada (quarta 25/11, estoque do sistema e vendas de 7 dias):

| Cód | Marmita | Estoque | Vendas 7d |
|---|---|---|---|
| H5 | Filé de frango à parmegiana, arroz e legumes | 12 | 42 |
| P2 | Penne ao sugo com frango desfiado | 15 | 35 |
| L5 | Arroz integral à primavera, iscas de alcatra e lentilha | 28 | 21 |
| C2 | Caldo de moranga com frango desfiado | 31 | 7 |

Raciocínio:
- **H5**: 12 em estoque (abaixo de 15), vende 6 por dia, projetado na segunda = 0. Prioridade A → **50**.
- **P2**: 15 em estoque, vende 5 por dia, projetado na segunda = 0 (é o caso de "tem 15 hoje, mas segunda já acabou"). Prioridade A → **50**.
- **L5**: 28 em estoque, vende 3 por dia, projetado na segunda = 13 (abaixo de 15). Prioridade B → **45**.
- **C2**: 31 em estoque, vende 1 por dia, projetado na segunda = 26. **Não entra.**

Saída: **segunda = H5 50 + P2 50 + L5 45 = 145**. Sobram 5 vagas no dia, então aviso: "dá para subir L5 para 50 ou encaixar outro item".

## O que nunca fazer

- **Nunca inventar** estoque, vendas ou gramagem. Se faltar o dado, peça. Se faltar a ficha, marque "ficha pendente".
- Nunca deixar item com projetado abaixo de 15 fora da lista sem avisar.
- Nunca passar de 150 marmitas ou de 3 opções por dia sem avisar.
- Nunca fazer lista de montagem para marmita da linha: só para as personalizadas.
- Nunca entregar a lista de compras como se já tivesse descontado o estoque de insumos quando ele não veio.
- Nunca apresentar fator de cocção estimado como se fosse da ficha.

## Versão 1.0: o que ela ainda não faz

1. **Ainda depende de você:** você precisa colar o estoque, as vendas e o estoque de insumos (lançado à mão) toda quarta. Os pesos e fatores de cocção só ficam precisos depois que as fichas técnicas forem preenchidas em `operacoes/producao/base/fichas-tecnicas.md`.
2. **Não conecta em nada:** não puxa dados do sistema de gestão, não lança a produção no estoque e não manda a lista para a cozinheira. O OK dela é marcado no papel ou na mensagem.
3. **Onde ainda erra:** a projeção usa a média dos últimos 7 dias. Semanas atípicas (feriado, promoção, cliente grande) fogem dessa média. Os fatores de cocção da tabela de referência são aproximados e podem errar de 5% a 15% até serem trocados pelos da sua cozinha.

Skill 1.0 · método Expert Integrado
