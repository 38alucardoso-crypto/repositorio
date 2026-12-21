---
name: cortar-reels
description: Corta Reels a partir de um video bruto, transcrevendo com Whisper e selecionando os melhores trechos. Use quando pedirem cortar video, gerar Reels de uma gravacao, tirar cortes de uma live ou transformar video longo em conteudo curto.
allowed-tools: Bash, Read, Write
---

# cortar-reels

Pipeline base: transcreve, escolhe trecho, corta, queima legenda.

## Antes de rodar

1. Confirme que o cliente tem **brand kit**. Sem brand kit nao se produz, registra a pendencia.
2. Coloque o bruto em `marketing/video/kit/input/`.
3. Confira a rotacao do arquivo (veja Armadilhas).

## Rodar

```bash
python marketing/video/kit/editor.py marketing/video/kit/input/video.mp4
python marketing/video/kit/editor.py marketing/video/kit/input/video.mp4 --num-clips 5 --max-duration 45
```

Saida em `marketing/video/kit/output/`.

## Criterio de selecao de trecho

- Impacto emocional ou informativo alto
- Narrativamente completo, sem precisar de contexto de fora
- Comeco e fim em quebra natural de fala

## Armadilhas de rotacao (brutos da camera "Brutos 2")

Arquivo pode vir **1920x1080 sem flag de rotacao mas gravado na vertical**.
Nesse caso rotacione na mao antes de editar:

```bash
ffprobe -v error -select_streams v:0 -show_entries stream_side_data=rotation -of csv=p=0 bruto.mp4
ffmpeg -i bruto.mp4 -vf transpose=1 -c:a copy master.mp4   # transpose=1 = CW, direcao certa
```

Sempre crie o `master.mp4` antes de editar. Cuidado: `glob` ordena `ccw` antes de `cw`,
o que ja causou troca de rotulo em teste.

## Criterio de aceite antes de entregar

1. Paleta dentro da marca
2. Tipografia da marca na legenda
3. Logo correto e na versao certa
4. **Acentuacao conferida no quadro renderizado**, nao so no codigo
5. Texto legivel no formato de destino
6. Proporcao correta para o posicionamento
7. Dentro da politica do Meta para o nicho

## Regras

- **Nao coloque trilha de fundo.** O João escolhe a musica depois.
- B-roll tem que ser footage real. IA direto e' reprovada.
- Roteiro aprovado antes de editar. Este agente nao escreve roteiro.
- Todo video vai para aprovacao. Nada sobe direto.
