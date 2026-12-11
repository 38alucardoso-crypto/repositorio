---
name: reel-estilo-c
description: Monta Reel no Estilo C, kinetic typography com corte de respiro e punch de zoom. Use quando pedirem reel estilo C, kinetic, legenda palavra por palavra, video de marca pessoal ou tese.
allowed-tools: Bash, Read, Write
---

# reel-estilo-c

Receita **madura e validada**. Nao reinvente: parta de um dos dois builds prontos.

```
marketing/video/kit/mvi0082_estiloC/build_v3.py     (plano fechado, mesa)
marketing/video/kit/mvi0084_estiloC/build.py        (plano aberto, sentado)
```

Referencia completa com medidas: `marketing/video/kit/_referencia/estilos/ESTILOS.md`

## A receita

**1. Corte de respiro.** Keep-ranges a partir dos word timestamps do Whisper:
pad de 0.10s antes e 0.18s depois, merge de gaps menores que 0.30s. A funcao `o()`
mapeia tempo da fonte para tempo de saida.

**2. Acao a cada 2.8s no maximo.** Trechos de talking head sao subdivididos em
celulas, cada uma com um punch de zoom diferente da lista `LOOKS = (zoom, dx, dy)`.
Alterne forte entre aberto e fechado para o jump-cut ficar evidente. B-roll entra
nos pontos tematicos.

**3. Legenda kinetic, fiel a referencia.**
- Alinhada a **esquerda**, escalonada e empilhada. **Nunca centralizada.**
- Palavra-chave grande e bold, conectores pequenos.
- Numero vira keyword gigante: `R$ 5 MIL`, `10%`.
- Helvetica Neue: TTC index 1 = Bold, 10 = Medium, 9 = Condensed Black para end card.
- `CY` = posicao vertical do bloco. Cerca de **480** em plano fechado, **820** em
  plano aberto, para nao cobrir o rosto.

**4. End card.** Fundo escuro, titulo vermelho Condensed Black mais script
(SnellRoundhand). **A copy do end card sempre confirma com o João.**

## Outros estilos

- **Estilo A**: talking head + split screen vertical 50/50, b-roll em cima, pessoa embaixo, legenda serif bold branca de 2 a 4 palavras na altura do peito. Premium e calmo.
- **Estilo B**: b-roll pesado de rotina, mix tipografico (serif italico + sans caps bold na mesma frase), inserts graficos.

## Regras

- Acento conferido **no PNG renderizado** da legenda, quadro a quadro.
- Sem trilha de fundo. O João escolhe.
- B-roll real, nunca IA.
- Vai para aprovacao antes de qualquer coisa.
