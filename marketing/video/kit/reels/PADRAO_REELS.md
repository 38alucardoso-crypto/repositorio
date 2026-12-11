# Padrão de Reels com fala (vale para todo cliente)

Regra de origem do pacote, 09/10/2026: toda edição passa pelo HyperFrames, segue a
dinâmica dos últimos vídeos aprovados (apoio a cada ~4 s, para não ficar
maçante), não deixa entrar som de fora e mantém legenda e som em sincronia.
Cada item abaixo é uma reprovação real; o porquê está entre parênteses.

**Exemplo resolvido:** não veio no pacote importado (era material de cliente da origem). O primeiro reel da FitLab feito com este kit vira o exemplo daqui.

## O kit (`marketing/video/kit/reels/`)

| Arquivo | Para quê |
|---|---|
| `reel_lib.py` | `build(spec, root, dl)`: corte + cor no ffmpeg, legenda/assinatura/encerramento no HyperFrames. `render(root, nome)` devolve o comando de render (rodar em segundo plano). |
| `quem_fala.py` | Tabela de quem fala em cada trecho de voz de um bruto, pela boca (Vision). |
| `estab.py` | Tremor e movimento de um trecho; as 3 janelas mais estáveis do clip. |
| `movcheck.py` | Movimento de cada trecho do mp4 final (drone parado). |
| `onsetcheck.py`, `verify.py`, `silalign.py` | Legenda x ataque acústico; áudio final x bruto; alinhamento por sílaba. |
| `conferir_reel.py` | **A trava de entrega.** Tabela de aprovado/reprovado; sai != 0 se reprovar. |

Marca vem do `spec["marca"]` (fonte, família, logo, cor do encerramento,
arroba, assinatura), lida de `clientes/<slug>/marca.md` ou `DESIGN.md`. Nunca
reaproveite a marca de outro cliente. Temporários em `REEL_TMP` (padrão
`video/_temp/reels`). Python: `marketing/video/kit/.venv-reels/bin/python`, ou um
python3 com numpy e Pillow.

## 1. Acabamento sempre no HyperFrames

- O corte, a escolha de take e o enquadramento são feitos no ffmpeg. Legenda, assinatura e encerramento saem no HyperFrames (`reel_lib.write_html`), nunca em PNG sobreposto. (O PNG fez a v2 da Refazenda sair só com a 1ª legenda.)
- Render com `--workers 1` no Mac e `HYPERFRAMES_SKIP_SKILLS=1`, em segundo plano. (Multi-worker grava cada frame em disco e caiu no frame 489. Shell que termina mata o render.)
- Cada versão tem a sua pasta. (Duas composições na mesma pasta quebram o `lint`.)

## 2. Ritmo: apoio a cada ~4 s, ligado à fala

- A cada ~4 s entra um apoio (b-roll do próprio material). Nenhum trecho fica mais de 6,5 s sem troca. (Take único é maçante.)
- Apoio dura 2,5 a 4 s, com fusão curta (`xf` 0,3 a 0,4). Nunca um apoio relâmpago de ~1 s, e nunca apoio empilhado em cima de apoio. (R05 v4: "corta a tela".)
- Vídeo emotivo pede apoio longo, de 3 a 4 s, mostrando o laço.
- O apoio casa com a frase dita naquele momento, e a sequência de apoios é coerente entre si. Na dúvida, fica o rosto de quem fala. (R03: "desconexo".)
- O apoio sai do trecho estável do meio do clip (`estab.py`), nunca do começo, que treme até a câmera assentar.
- Drone só em movimento real (órbita, subida, recuo), mostrando o prédio do cliente o tempo todo. Drone parado ou estrada sem o prédio é reprovado.
- Cada vídeo de um lote usa takes próprios: não repita o mesmo apoio em vários vídeos.
- Ação que é a ideia da cena aparece inteira, e objeto de continuidade (a xícara na mão) não some entre takes.
- A abertura pode segurar o rosto até ~6 s. Depois disso, o ritmo de ~4 s.

## 3. Zero interferência externa

- Toda voz usada vem de uma janela em que a boca de quem fala se mexe no quadro. Rode `quem_fala.py` em cada bruto de fala e use só linhas `QUEM FALA`. `OUTRA VOZ` ou `AMBIGUO` ficam de fora. (R05: o videomaker ditava a frase antes; a transcrição batia com o roteiro e não denunciava.)
- Frase repetida duas vezes seguidas: a primeira costuma ser o ditado.
- Rode o `quem_fala.py` no bruto ORIGINAL, nunca em proxy: as medidas são de 540x960 tirado do 4K, e com o proxy de 854x480 as janelas boas do R05 saíram `AMBIGUO`.
- Varra as pontas e o meio de cada trecho atrás de "foi", "pode ir", claquete, risada e barulho de fora (carro, porta, outra conversa). Corte no respiro antes disso. (R02 v1 abria com o "foi" do câmera.)
- Corte de áudio sempre com `afade` de ~20 ms e ganho único por pessoa, nunca `loudnorm` por trecho.
- Não coloque trilha de fundo. O João escolhe a música depois.

## 4. Legenda contínua e em sincronia com o som

- O tempo vem dos offsets do `whisper-cli -ojf` no trecho JÁ cortado, com snap nos ataques reais de fala (`reel_lib.build` faz isso). Nunca reescale tempos linearmente. (VD1 do Coren: "legenda não bate com a fala".)
- A legenda é contínua do início ao fim da fala, por cima do take base E do apoio. Ela só sai quando a próxima entra. (R02 v1: sumia no b-roll.)
- O texto da legenda é o texto certo do roteiro e da fala, com acento conferido no quadro renderizado.
- Ênfase vai na tipografia, dentro da própria legenda, nunca em tarja colorida de template. ("Parece IA".)
- Sobre b-roll claro (céu, canavial), use corpo maior e sombra forte.

## 5. Imagem

- 9:16, 1080x1920, 30 fps, H.264 + AAC.
- Cor viva: correção em todo Reel (`GRADE`), com mais saturação, contraste e um pouco de calor, e pele natural. Câmera e iPhone ficam iguais (iPhone HLG passa pelo `hlg.vf`).
- Câmera deitada (sem metadado de rotação) leva `transpose`.

## 6. Conferência obrigatória antes de entregar

```
marketing/video/kit/.venv-reels/bin/python marketing/video/kit/reels/conferir_reel.py <final.mp4> \
    --timing <root>/timing.json --quem-fala <bruto1>_quem_fala.json [<bruto2>_quem_fala.json ...]
```

Ela cobre:
- formato;
- ritmo de apoio;
- sincronia legenda x fala, com o whisper no áudio FINAL;
- legenda contínua;
- voz solta sem legenda;
- quem fala;
- volume: entre -17 e -13 LUFS, pico ≤ -1 dBTP, sem clip.

**Reprovou, não entrega.** Conserte e rode de novo. A tabela vai junto na
mensagem de entrega. Confira também 3 quadros dentro de cada apoio, olhando a
imagem.

## 7. Entrega com link PÚBLICO (09/10/2026)

O vídeo pronto se entrega com link público, **nunca** com link do Drive do
espelho. Esse link é privado: a equipe da MDois caiu em "solicitar acesso".

```
python3 ~/agents/_shared/scripts/entregar_video.py --cliente-slug <slug> --arquivo <mp4> --so-link
```

- Com `--so-link`, o script devolve o link do storage público do hub.
- Sem `--so-link`, e com `DISCORD_BOT_TOKEN`, ele também posta no canal, com uma prévia de até 10 MB.
- **Copie o link da saída, nunca digite.** (Um ID digitado à mão saiu errado.)
- Para mandar ao cliente aprovar, o caminho é o `hub_arte.py --tipo-midia reels`.
