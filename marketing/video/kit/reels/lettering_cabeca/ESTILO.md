# Estilo "lettering na cabeça" — padrão de origem do pacote

Aprovado na origem do pacote em 15/10/2026: "ficou bom, mantenha esse padrão para edição dos
meus vídeos". Vale para todo vídeo de fala (pessoa sentada ou em pé falando para a
câmera) que o João mandar editar. Antes de chegar aqui foram 4 versões reprovadas;
cada regra abaixo veio de uma delas.

- Referência original: `referencia/referencia_original.mp4` (Reels de consultor, 11,5 s; só no Mac, porque .mp4 é gitignored).
  Quadros-chave em `referencia/referencia_quadros_chave.jpg` e a escada em
  `referencia/referencia_escada.jpg`.
- Versão aprovada: `referencia/aprovado_v4_folha.jpg` (10 momentos) e
  `referencia/aprovado_v4_escada_movimento.jpg` (escada entrando, a 10 fps).
- Motor: `motor/`. `build.py` traz a base (máscara, transcrição, utilidades) e
  `build3.py` traz o layout, a animação e o roteiro `BLOCKS` do exemplo "carro-chefe".

## Como reprovou (não repetir)

| Versão | O que estava errado |
|---|---|
| v1 | Blocos de 5 a 8 palavras pequenas, texto no topo e nas laterais, cursiva âmbar ilegível. |
| v2 | Fina minúscula, palavra flutuando acima da cabeça, sem ordem fina/bold. |
| v3 | A bold do peito em y=1000 caiu em cima das mãos; a fina longa perdia o miolo atrás da cabeça. |
| v4 | Escada espremida nas persianas e cortada pela cabeça ("bota_", "ter_tiva"). |

O que destravou foi medir a referência a 10 fps, ampliada, e escrever a especificação
em pixels, com o roteiro de blocos fechado. Nunca mande o estilo descrito com adjetivos.

## Gramática

Uma ideia por vez. Todas as palavras da fala aparecem, cada uma entrando no tempo em
que é dita, distribuídas nestas posições. `t` é o topo da cabeça e `hx` o centro dela,
os dois tirados da máscara em cada bloco. O quadro é 1080x1920.

| Peça | Fonte | Onde | Camada |
|---|---|---|---|
| **HEAD** (palavra de cabeça) | Poppins ExtraLight (fina) ou Bold, cap ~205 | Sentada em cima da cabeça: base = t + 0,30·cap. A cabeça esconde só o pé de 1 ou 2 letras, nunca cruza o rosto. Largura ≤ 1000; a fina, ≤ 760. Topo ≥ 40. | atrás |
| **PAR FINO** ("no / fundo") | ExtraLight, cap 100 (88 se precisar) | 2ª linha com a regra da HEAD, 1ª acima com passo 0,78·cap (as linhas encostam). Topo ≥ 16. Se cobrir o miolo, desloca em x para a cabeça cobrir a ponta. | atrás |
| **CHEST** (bold do peito) | Poppins Bold, cap ~225 | Centro em t + 560, sobre a camiseta, entre o queixo e as mãos. Se a mão invadir (detector de pele > 5%), sobe até t + 480. | frente |
| **SMALL** | Poppins Light, 84 px | Logo acima ou abaixo do CHEST, com 24 px de folga. | frente |
| **BELOW** | ExtraLight, cap 110 | Logo abaixo do queixo (t + 430), sob uma HEAD bold. | frente |
| **SCRIPT** | Sacramento 260, branca | Cruza a metade de baixo da HEAD, inclinada 9° subindo, deslocada ~80 px à direita, com sombra escura fina. Só em 4 a 5 palavras por vídeo. | frente |
| **ESCADA** ("ah é / minha / flor") | Bold, com conectoras em ExtraLight; cap 100 a 110 | Começa em t + 410 e desce com passo de 1,0·cap. Alinhada à esquerda em x = hx − 330. No máximo 4 linhas e nunca abaixo de t + 850. Nesses blocos não há HEAD. | frente |
| **GRAY** | Bold (196,204,212) com brilho diagonal | Para exclamação ou pergunta final ("porta", "qual seria?"). | atrás |
| **Contador** | Bold no slot do CHEST | Número que sobe até o valor dito ("90 dias"). Nunca fica atrás da cabeça. | frente |
| **FINAL** | Poppins Light, 66 px | Fecho em legenda pequena no peito, linha a linha. | frente |

Cor: tudo branco (246,244,240); a fina a 90% e a bold a 94%. Sem âmbar e sem sombra na
fina nem na bold.

**Ritmo:** nenhum bloco repete o layout do anterior. Alterne HEAD+CHEST, PAR+CHEST,
ESCADA, HEAD bold+SCRIPT, GRAY e contador.

## Animação

- **CHEST:** punch de escala 1,15 → 0,97 → 1,0 em 7 quadros, com motion blur vertical.
- **HEAD bold:** desce 40 px com blur vertical, em 5 quadros.
- **HEAD fina:** revela letra a letra, 1 quadro por letra.
- **SMALL:** sobe 20 px com fade, em 5 quadros.
- **ESCADA:** cada linha desliza 90 px com motion blur horizontal (24 → 0 px), em 5 quadros.
- **SCRIPT:** wipe da esquerda para a direita, em 10 quadros.
- **Permanência:** o bloco faz zoom lento de 100 → 103%.
- **Saída:** desfoque com 2 "fantasmas" a ±12 px e 30%, em 6 quadros, sobrepondo 3
  quadros à entrada do próximo. Se a pausa da fala passa de 0,7 s, o bloco sai 0,4 s
  depois da última palavra.

## Pipeline

1. **Pasta de trabalho.** Em `REEL_TMP` (`video/_temp/reels/<nome>`), copie `motor/`
   inteiro, com as fontes.
2. **Rotação e corte.** Bruto deitado vai para `transpose=1` (confira num quadro). Corte
   no respiro, sem claquete nem "fica na playlist" (veja `PADRAO_REELS.md` §3). Grave o
   áudio do trecho como `cut.m4a`.
3. **Quadros.** Extraia em `fr/f_00001.jpg…`, a 1080x1920 e 30 fps.
4. **Máscara da pessoa.**
   `swiftc -sdk $(xcrun --show-sdk-path) seg.swift -o seg && ./seg fr mk`
   Usa o Vision e é grátis. Em 15/10 só compilou apontando o SDK 15.5.
5. **Transcrição.** `whisper-cli -m ~/.cache/whisper/ggml-small.bin -l pt -ml 1 -ojf`
   no `cut.wav`, salvo como `tc.json`. Rode no trecho JÁ cortado: no bruto inteiro, as
   primeiras palavras grudam.
6. **Roteiro de blocos.** Escreva os `BLOCKS` no `build3.py`, no formato do exemplo:
   `(PEÇA, texto, estilo, tempo)`. É o passo que decide o resultado: siga a gramática e
   use palavras curtas no topo.
7. **Prévia.** `LC_T0=<início do corte> python3 build3.py prev folha.png <tempos…>`.
   `python3 build3.py info` mostra a cobertura da cabeça e da mão por bloco.
8. **Render.** `python3 build3.py all saida.mp4`.

## Antes de entregar

- Folha com 1 quadro de cada layout. Confira:
  - nenhuma palavra de cabeça com o miolo comido;
  - a bold do peito fora da mão;
  - a escada legível.
- Acentuação conferida no quadro renderizado.
- O PNG sobreposto e o Pillow no lugar do HyperFrames são exceção aprovada para este
  estilo: a camada atrás da pessoa precisa da máscara quadro a quadro. Todo o resto do
  `PADRAO_REELS.md` continua valendo: voz de fora, corte no respiro, sem trilha e
  entrega com link público.

## Limite do material

O estilo rende mais com a pessoa pequena no quadro e fundo escuro e liso, como na
referência. Com a pessoa ocupando a tela (o caso de 15/10), a palavra fina longa perde
o miolo e a escada precisa descer para a camiseta. Gravação nova pede plano aberto,
pessoa no centro e fundo escuro.
