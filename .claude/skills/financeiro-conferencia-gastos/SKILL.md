---
name: financeiro-conferencia-gastos
description: Use quando o dono da FitLab colar ou anexar as mensagens do grupo de gastos do WhatsApp (texto colado ou conversa exportada em PDF, com comprovantes, fotos e legendas) e pedir para conferir, organizar, lançar ou categorizar os gastos do dia/semana, ou preparar os lançamentos para a planilha da DRE no Google Planilhas. Também dispara com "confere os gastos de hoje", "lança os gastos", "organiza o grupo de gastos".
---

# Conferência diária dos gastos · FitLab

Transforma as mensagens do grupo de gastos do WhatsApp em lançamentos limpos,
categorizados na DRE e prontos para copiar e colar no Google Planilhas.

## Quando usar

- O dono colou mensagens do grupo de gastos ou anexou a conversa exportada em PDF.
- Pedido de "conferir", "lançar", "organizar" ou "categorizar" os gastos de um dia ou período.
- Antes do fechamento da DRE mensal, para revisar os lançamentos do mês.

## Passo a passo

1. **Ler tudo o que veio.** Texto colado, PDF exportado do WhatsApp, fotos de comprovante.
   Cada mensagem exportada costuma ter: data, hora, autor e conteúdo (texto, mídia ou mídia com legenda).
2. **Juntar mídia + legenda (regra principal).** Um comprovante (foto/PDF/mídia) com a mensagem
   logo abaixo explicando o gasto é **um gasto só**. Nunca contar a mídia e a legenda separadas.
   O valor vem do comprovante; a descrição/motivo vem da legenda. Se os dois valores divergirem,
   usar o do comprovante e marcar `CONFERIR`.
3. **Extrair de cada gasto:** data, descrição (o que foi comprado e para quê), favorecido/fornecedor
   (se aparecer), forma de pagamento (Pix, cartão de crédito, débito, boleto Stone, dinheiro), valor.
4. **Categorizar na linha da DRE** usando a tabela de categorias abaixo. Se não der para ter certeza,
   escolher a mais provável e marcar `CONFERIR`, nunca deixar em branco.
5. **Caçar duplicados e furos:**
   - mesmo valor repetido → lançar as duas vezes (regra do dono); só avisar no resumo;
   - comprovante sem legenda → lançar com descrição do comprovante e perguntar o motivo;
   - mensagem sem valor → não lançar, listar como pendência;
   - entradas de dinheiro (recebimentos, estornos) → separar, não misturar com gastos.
6. **Entregar em 3 blocos:**
   - **Lançamentos** em tabela separada por tabulação (cola direto no Google Planilhas), colunas:
     `Data | Descrição | Linha da DRE | Forma de pagamento | Valor | Observação`
     (data dd/mm/aaaa, valor com vírgula decimal, sem "R$").
   - **Resumo do dia/período:** total gasto, total por categoria, total por forma de pagamento.
   - **Pendências:** itens `CONFERIR`, possíveis duplicados e mensagens sem valor, cada um com a pergunta exata.
7. **Aplicar as correções do dono** e, se ele corrigir uma categoria ou regra, propor anotar como regra nova
   na seção "Regras aprendidas".

## Categorias da DRE (linhas da planilha "DRE FITLAB 2026", modelo Marcelo Politi)

Use sempre o nome exato da linha. Só preencha linhas de lançamento; nunca escreva em linhas de subtotal
(Receita de Vendas, Compra de Matéria Prima, Despesas Fixas, Resultado etc.), que são fórmulas.

| Grupo da DRE | Linha (nome exato) | Exemplos FitLab |
|---|---|---|
| CMV · Matéria prima | Carnes | patinho, carne moída, suína |
| CMV · Matéria prima | Aves | frango, peito, sobrecoxa |
| CMV · Matéria prima | Frutos do Mar | tilápia, salmão, camarão |
| CMV · Matéria prima | Hortifruti | legumes, verduras, frutas, ovos |
| CMV · Matéria prima | Congelados | vegetais congelados, polpas |
| CMV · Matéria prima | Secos | arroz, feijão, grãos, temperos, azeite |
| CMV · Matéria prima | Laticíneos e Frios | queijo, requeijão, iogurte |
| CMV · Matéria prima | Padaria | pães, wraps, tortilhas |
| CMV · Embalagens | Embalagens | marmiteiras, tampas, rótulos/etiquetas da marmita |
| CMV · Embalagens | Sacolas | sacolas, bolsas térmicas de entrega |
| CMV · Bebidas | Aguas e Refrigerantes | bebidas para revenda |
| CMO eventual | CMO Eventual / Diaristas | diária de ajudante na produção |
| Entregas | Entregadores Terceirizados DP | motoboy, Lalamove, Uber Flash |
| Tarifas | Cartão de Crédito e Débido | taxa da maquininha Stone |
| Tarifas | Aplicativos ifood | comissão/mensalidade iFood |
| Impostos | Simples Nacional | DAS |
| Ocupação | Aluguel do estabelecimento · IPTU · Outros impostos e taxas | aluguel da cozinha |
| Utilidades | Conta de Luz · Conta de Água · Telefone / Celular · Conta de Gás | botijão/gás da cozinha → Conta de Gás |
| Administrativas | Sistema Gerencial/CRM · Internet · Assinaturas / Aplicativos · Materiais de Limpeza · Despesas de Locomoção / Fretes · Despesas com veículos · Material de Escritório · Alvará / Taxas · Embalagens e Descartáveis geral · Compras de utensílios e equipamentos | luvas, toucas e descartáveis da cozinha → Embalagens e Descartáveis geral |
| Marketing | Tráfego pago · aplicativos mkt · Divulgação/Bonificação com Retorno/Testes | anúncios Meta/Google, marmitas enviadas a influenciadores |
| Manutenção | Predial/Corretiva · Máquinas / Equipamentos / Utensílios · Preventiva | conserto de freezer, seladora |
| Terceirizados | Contabilidade · Dedetização · Coleta de Lixo · Consultoria / Mentoria Externa · Assessoria Nutricional | nutricionista do cardápio |
| Diaristas | CMO Eventual / Diaristas | Ivone, Sandra (semanal, extras, adiantamentos) |
| Pessoal | Salários · Vale-Transporte · INSS · FGTS · Férias · 13º salário · Refeições internas · Uniformes/Fardamentos · Prolabore] Sócio Administrador | folha da equipe |
| Retirada | Pró-Labore | retirada do dono e gastos pessoais pagos pela empresa |
| Financeiras | Custos Financeiros/Tarifas/Anuidade STONE | tarifa de boleto/Pix Stone, anuidade |
| Fora do lucro | Equipamentos/Utensílios de cozinha ou Salão · Equipamentos eletrônicos · Ampliação/obras/melhorias · Empréstimos bancários · Parcelamento de impostos | freezer novo, reforma, parcela de empréstimo |

Linhas que a FitLab não usa (salão, bandas, couvert, franquia, serviço 10%, bebidas alcoólicas): não lançar nada nelas.

### Fechamento do mês
Além dos lançamentos, quando pedirem o fechamento, entregue a **soma por linha da DRE**, na ordem da planilha,
para digitar na coluna do mês (jan = D, fev = G, mar = J, abr = M, mai = P, jun = S, jul = V, ago = Y,
set = AB, out = AE, nov = AH, dez = AK). As colunas de % e de totais são fórmulas: não tocar.

## Regras aprendidas

- Mídia (comprovante) com mensagem anexada logo abaixo = **um gasto só**.
- Pagamentos de boleto saem pela Stone: forma de pagamento "Boleto Stone".
- Tarifa cobrada pela Stone (boleto, Pix, anuidade) vai em "Custos Financeiros/Tarifas/Anuidade STONE", não junto do gasto.
- Gás de cozinha (botijão ou encanado) vai em "Conta de Gás" (a linha "Gás para aquecedores/Panela Paella" não se aplica).
- Combustível/gasolina é sempre uso administrativo → "Despesas com veículos (comb., manut., IPVA, outros)".
- Pagamento de fatura de cartão de crédito (Pix para cartão, "pagar cartão", Nubank, Bradesco) **não entra**: as compras no crédito já foram lançadas uma a uma na data da compra.
- **Agendados:** boleto/Pix marcado "para novembro", "a pagar em dezembro", "agendado" entra no mês do pagamento. No fechamento de um mês, sempre varrer o mês anterior atrás de agendamentos para o mês atual; "boleto dezembro" fica para dezembro.
- **Repetição é real:** se o mesmo valor aparece duas vezes, mantém as duas (o dono paga mais de uma vez). Não tratar como duplicado.
- **Foto sem valor não é lançada:** quando a legenda só diz o que é e o valor está na imagem, o dono repete o valor depois (ex.: lista no último dia do mês). Lança-se só a mensagem com valor.
- **Ivone e Sandra são diaristas** (semanal, hora extra, adiantamento, "extra") → "CMO Eventual / Diaristas". Não usar "Salários".
- **Gasto pessoal pago com dinheiro da empresa** (pessoal, custo pessoal, Limpanome etc.) → "Pró-Labore" (Retirada dos Sócios).
- Imposto (Simples) entra no mês em que é pago, não no mês de competência.
- Informação dada de boca que já está no grupo não é somada de novo.
- A conversa inteira exportada com mídia passa de 300 MB: o caminho padrão é exportar **sem mídia** (.txt) ou colar só as mensagens do dia; por isso o valor precisa estar escrito na legenda.

## Exemplo real

Entrada (trecho de conversa exportada):
```
29/11/2026 09:12 - Dono: IMG-20261129-WA0003.jpg (arquivo anexado)
29/11/2026 09:12 - Dono: Frango 30kg fornecedor X, pix
29/11/2026 11:40 - Dono: Marmiteiras 500 un 389,90 cartão
29/11/2026 15:05 - Dono: IMG-20261129-WA0007.jpg (arquivo anexado)
```
(comprovante WA0003: Pix R$ 642,00 · comprovante WA0007: boleto R$ 210,35, Cia de Gás)

Saída:
```
Data	Descrição	Linha da DRE	Forma de pagamento	Valor	Observação
29/11/2026	Frango 30kg – fornecedor X	Aves	Pix	642,00	mídia + legenda = 1 lançamento
29/11/2026	Marmiteiras 500 un	Embalagens	Cartão de crédito	389,90
29/11/2026	Cia de Gás – boleto	Conta de Gás	Boleto Stone	210,35	CONFERIR: comprovante sem legenda
```
Resumo: total R$ 1.242,25 · Aves 642,00 · Embalagens 389,90 · Conta de Gás 210,35.
Pendência: "O boleto de R$ 210,35 da Cia de Gás é o gás da cozinha deste mês?"

## O que nunca fazer

- Nunca contar comprovante e legenda como dois gastos.
- Nunca inventar valor, data ou forma de pagamento: se não está escrito nem no comprovante, vira pendência.
- Nunca descartar um valor repetido: o dono confirmou que repetição é pagamento real.
- Nunca misturar recebimentos com gastos.
- Nunca pagar, agendar ou mexer em conta bancária: a skill só organiza.

## Versão 1.0: o que ela ainda não faz

1. **Ainda depende de você:** você precisa exportar a conversa e colar/anexar aqui, e confirmar as pendências e categorias marcadas como CONFERIR.
2. **Não conecta em nada:** não lê o WhatsApp sozinha (não existe acesso oficial a grupo do WhatsApp pessoal), não escreve na DRE e não confere com o extrato da Stone, então a entrega é copia e cola.
3. **Onde ainda erra:** comprovante borrado ou cortado, legenda vaga ("pagamento do João") e gasto que cabe em duas linhas da DRE (ex.: descartável da cozinha × embalagem da marmita). Esses casos vão como CONFERIR.

Skill 1.0 · método Expert Integrado
