---
name: animar-foto
description: Anima uma foto parada e vira video curto (Reels, stories, anuncio) usando o Kling 2.5 pela conta Magnific. Use quando pedirem animar foto, dar movimento numa imagem, reels animado a partir de uma foto, foto que se mexe, ou transformar imagem em video.
allowed-tools: Bash, Read, Write
---

# animar-foto

Regra de origem do pacote (16/09/2026): **pedido de animar foto se faz com o Kling 2.5 pela
conta Magnific**, mandando a foto como primeiro quadro. Não é exceção da regra de
b-roll: o b-roll continua tendo que ser footage real, e aqui a imagem É real, do
cliente. O que a IA faz é dar movimento a ela, não inventar cena.

Em 15/09/2026 o Felipe pediu um Reels animado de uma foto do Crematório Pet e nada
saiu. Dois motivos, e o segundo é este arquivo: o `registrar_tarefa.py` recusou o
slug do cliente, e **não existia em lugar nenhum a noção de animar foto** — a ficha
do cargo de vídeo só dizia "não uso b-roll de IA", então o agente não tinha o que
fazer com o pedido nem que estivesse desbloqueado.

## O caminho

1. **Tenha a foto num arquivo local.** Anexo do Discord já está no storage do hub
   (`post-files/discord/<slug>/<ano-mês>/`); baixe pela URL antes de começar.
2. **Confirme o texto e os elementos com quem pediu** antes de gastar crédito.
   Chamada, logo e marca d'água entram DEPOIS, na montagem, não no prompt do Kling.
   Frase com erro de digitação se confirma, nunca se adivinha.
3. **Suba a foto para o Magnific.** Tudo passa pela ponte
   `_shared/scripts/magnific_mcp.py`, a mesma do design-agent: ela usa o plano que
   a conta de origem já pagava e renova o token sozinha. A API REST do Magnific cobraria
   crédito à parte, então não use REST. A ponte funciona nas duas máquinas: na VPS
   lê `~/.claude/.credentials.json`, no Mac lê o Keychain (lá o arquivo não existe,
   e até 16/09/2026 ela morria com "não consegui ler as credenciais" justamente na
   máquina que faz vídeo).

   ```
   python3 ~/agents/_shared/scripts/magnific_mcp.py --ferramenta creations_upload_image \
     --args '{"url":"<URL pública da foto>"}'
   ```

   Arquivo local sem URL pública: `creations_request_upload`, depois `PUT` no
   endereço que voltar, depois `creations_finalize_upload`. Guarde o `identifier`.
4. **Meça o custo** antes de gerar e diga o número no canal:

   ```
   python3 ~/agents/_shared/scripts/magnific_mcp.py --ferramenta simulate_cost \
     --args '{"tool":"video_generate","arguments":{...os mesmos de baixo...}}'
   ```
5. **Gere:**

   ```
   python3 ~/agents/_shared/scripts/magnific_mcp.py --ferramenta video_generate --args '{
     "slug":"kling-25",
     "keyframes":{"start":{"type":"image","url":"<identifier da foto>"}},
     "duration":5, "resolution":"1080p", "aspectRatio":"9:16",
     "prompt":"<o movimento, em uma frase>"}'
   ```

   O `slug` se copia verbatim do `video_models_list`; confira antes, o catálogo muda.
6. **Espere** com `creations_wait` (o Kling leva perto de 10 minutos, e o teto por
   chamada é 25 segundos: chame de novo até terminar) e baixe a URL do resultado.
7. **Monte a peça** com ffmpeg: chamada, logo e marca d'água por cima do vídeo, na
   marca do cliente (`clientes/<slug>/padrao.md` e `marca.md`).
8. **Deixe em aprovação**, como qualquer vídeo. Não publica.

## O prompt do Kling

Movimento sutil ganha do espetacular em peça de cliente. Descreva o que se mexe e
o que fica parado:

- "leve movimento de câmera aproximando, o cachorro pisca e respira, fundo estável"
- "vento suave nas folhas, a pessoa vira levemente o rosto para a câmera"

Não peça corte, troca de cena, texto na tela nem logo: texto e marca entram no
ffmpeg, onde você controla fonte, cor e posição. Kling escrevendo letra devolve
letra torta.

## Limites que o catálogo impõe (confira sempre com `video_models_list`)

- Kling 2.5: 5 ou 10 segundos, 720p ou 1080p, proporções 1:1, 16:9 e 9:16.
- Em **720p o primeiro quadro é obrigatório e o último quadro é proibido**.
- `supportsReferences: false`: personagem e produto de referência não existem aqui.
  Precisa disso? Use um modelo que suporte, e diga que trocou e por quê.
- A proporção segue o primeiro quadro quando ele existe. Foto 4:5 não vira 9:16 sem
  perder assunto: estenda o fundo antes em vez de recortar.

## Nicho delicado

Crematório, saúde e luto não levam movimento alegre nem zoom dramático. Movimento
mínimo, respeitoso, sem sorriso inventado no animal nem na pessoa.

## Antes de entregar

1. Abra o MP4 renderizado e assista até o fim. Deformação de rosto, mão e pata é o
   defeito mais comum do modelo, e não aparece no primeiro quadro.
2. Confira que a chamada está escrita como quem pediu escreveu, com acento.
3. Logo na versão certa do cliente, nunca a de outro.
