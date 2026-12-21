# Estilos de Edição — Referências (analisadas 12/06/2026)

Origem: `~/Downloads/referencias de videos/` → copiadas para esta pasta com nomes descritivos.
Análise feita frame a frame (contact sheets + frames full-res) + detecção de cena FFmpeg.

---

## Estilo A — Talking head + split screen editorial
Arquivo: `ref_A_talkinghead_splitscreen.mp4` (720x1280, 24fps, 2min23)

**Estrutura**
- Base: talking head sentada, ambiente aconchegante (luz quente, plantas, desfoque de fundo).
- B-roll entra de dois jeitos:
  1. **Tela cheia**: clipes UGC/lifestyle relacionados à fala, alguns em card com borda arredondada sobre fundo branco (estilo "print de vídeo").
  2. **Split screen vertical ~50/50**: b-roll na metade de cima, talking head na metade de baixo, ambos rodando ao mesmo tempo. A legenda fica no terço de baixo da metade superior (sobre o b-roll).
- Ritmo de corte: ~3,5s por cena na média (41 cortes em 143s), acelera nos blocos de b-roll e segura mais nos momentos de fala importante.

**Legendas**
- Fonte: **serif bold** (estilo editorial — tipo Georgia Bold / Butler / PP Editorial New).
- Cor: branca, sem caixa, sombra suave.
- Poucas palavras por vez (2 a 4), uma linha só, frase quebrada acompanhando a fala.
- Posição: centro horizontal, na altura do peito da pessoa (≈62% da altura) — nunca colada na borda de baixo.
- Sem highlight de palavra, sem animação chamativa: aparece e troca, estilo limpo.

**Sensação geral**: editorial, premium, calmo. Bom para clientes de saúde, arquitetura, imobiliário de padrão alto.

---

## Estilo B — Documentário rápido com b-roll pesado e tipografia mista
Arquivo: `ref_B_docu_broll_kinetic.mp4` (720x1280, 30fps, 1min44)

**Estrutura**
- Quase 100% b-roll de rotina (academia, cozinha, rua, produto) — o "narrador" aparece pouco.
- Inserts gráficos no meio: prints de estudo científico com trechos grifados (highlight azul), polaroids com nome, fundo de papel texturizado com rabiscos/ícones, número gigante ocupando a tela ("66 dias").
- Cortes secos no ritmo da narração: cena nova a cada 2–4s.
- Branded: o produto (pote, garrafa) aparece integrado à rotina, não como anúncio.

**Legendas / tipografia (a alma do estilo)**
- Mix tipográfico na MESMA frase: serif itálico para conectores + **sans bold CAIXA ALTA** para a palavra de ênfase, com tamanhos diferentes ("quanto mais *complexo* o comportamento **MAIOR** o tempo **NECESSÁRIO**").
- Palavras-chave podem ganhar sublinhado grosso branco.
- Cor: branca com sombra forte, sem caixa.
- Posição varia com a composição: canto inferior esquerdo sobre b-roll escuro, central nos cards gráficos.
- Frases curtas sincronizadas com a narração (estilo "uma ideia por cena").

**Sensação geral**: dinâmico, científico-aspiracional. Bom para fitness, suplemento, método, infoproduto.

---

## Estilo C — Kinetic typography cinematográfico
Arquivo: `ref_C_kinetic_cinema.mp4` (720x1280, 30fps, 36s)

**Estrutura**
- Talking head em close (enquadramento fechado, quase rosto inteiro) intercalado com b-roll de FILME (cenas cinematográficas relacionadas à metáfora da fala) — proporção ~50/50.
- Ritmo rápido: corte a cada ~2,8s.
- End card final: fundo escuro, título em vermelho condensado ("CONTINUE APRENDENDO") + script branco + logo do canal.

**Legendas / tipografia (a alma do estilo)**
- **Kinetic word-by-word**: palavras aparecem uma a uma, empilhadas em arranjo assimétrico; a palavra-chave vem GIGANTE bold, conectores pequenos ao lado/abaixo.
- Sobre o talking head: o bloco de texto fica na TESTA/boné (terço superior), pequeno e discreto quando a fala é corrida ("fantástico,"), grande quando é a tese ("Os JOVENS ESTÃO cada vez mais SOLITÁRIOS").
- Sobre o b-roll: números enormes ("19%") + palavras menores hierarquizadas, centralizado no terço superior.
- Fonte: sans neo-grotesca (estilo Helvetica Now / Inter), branca, pesos variados na mesma composição.
- Animação: fade/scale rápido por palavra, texto às vezes persiste e acumula.

**Sensação geral**: ensaio/опinião com autoridade, alto retention. Bom para marca pessoal, educação, conteúdo de tese.

---

## Estilo D — Picinini: hook em caixa branca + caps word-by-word (analisado 08/07/2026)
Referências: instagram.com/p/DXx26DSEaPU (talking head, 65s) e /p/DXfBeRogJJs (corte de podcast, 25s), ambos @brunopicinini. Cópias em `marketing/video/kit/_temp/` na época; re-baixar com `yt-dlp --cookies-from-browser chrome` usando URL no formato **/reel/** (o formato /p/ falha com "empty media response").

**Estrutura**
- Talking head contínuo com punch-in jump cuts alternados por frase (~2-4s por nível, dois níveis de zoom ~9% de diferença).
- B-roll raríssimo e pontual (1 insert a cada 20-30s): colagem de fotos, print de tela. Sem b-roll também funciona.
- Sem música aparente; sem end card no formato curto.

**Legendas (a alma do estilo — duas camadas simultâneas)**
1. **Hook box**: caixa BRANCA arredondada (uma por linha de texto), texto PRETO bold sans, 2 linhas curtas resumindo a tese. Persiste os primeiros ~7-8s enquanto a legenda word-by-word roda abaixo. Posição: peito (~66%) no talking head, terço superior no corte de podcast.
2. **Word-by-word**: CAIXA ALTA, sans bold (Montserrat ExtraBold funciona), branca com sombra suave, 1-3 palavras por vez, sem caixa, sem highlight de cor, centrada a ~77% da altura.

**Implementação pronta**: `build_picinini_20260708.py` (crop por segmento + concat + overlays PIL com enable between). Primeiro uso: reel Mini Ads (vídeo com legenda antiga queimada — removida com punch-in base 1.33x cortando o terço inferior).

**Sensação geral**: direto, autoridade casual, formato "conselho de especialista". Bom para oferta/educação em nicho profissional.

---

## Implementação (pipeline)
- Cortes e montagem: FFmpeg (timeline por concat/filter_complex).
- Split screen do Estilo A: `vstack` com crop central de cada fonte para 720x640.
- Legendas A e B: render frame a frame com PIL (mesma técnica dos reels Scala 447) ou ASS estilizado; kinetic do Estilo C: frames PIL com timing palavra-a-palavra vindo do Whisper (word timestamps).
- B-roll: acervo do cliente > stock (Magnific) > IA. Mapear trecho da transcrição → tema → clipe.
- Acentos PT-BR sempre verificados no PNG renderizado (armadilha conhecida).
