---
name: reel-lettering-cabeca
description: Edita vídeo de fala no estilo "lettering na cabeça" (palavra sentada em cima da cabeça, bold no peito, escada, par fino, cursiva e contador, com o texto passando atrás da pessoa). Use quando pedirem para editar um vídeo de fala do João (FitLab), lettering dinâmico, texto atrás da cabeça ou "igual à referência do consultor".
allowed-tools: Bash, Read, Write, Edit
---

# reel-lettering-cabeca

Padrão de origem do pacote importado (aprovado em 15/10/2026). Na FitLab, vale para os vídeos de fala do João até ele aprovar um padrão próprio.

1. Leia `marketing/video/kit/reels/lettering_cabeca/ESTILO.md` inteiro. A gramática, as
   medidas, a animação, o pipeline e as reprovações estão lá.
2. (FitLab) As imagens de referência não vieram no pacote importado: use a descrição do `ESTILO.md` e peça ao João um quadro de referência antes de
   escrever qualquer bloco.
3. Copie `motor/` para uma pasta de trabalho e siga o pipeline do ESTILO.md:
   rotação, corte, quadros, máscara (Vision), whisper no trecho cortado, roteiro de
   `BLOCKS`, prévia e render.
4. Mostre a folha de prévia antes de renderizar o vídeo inteiro.

O que não se faz: descrever o estilo com adjetivos e deixar o layout por conta de quem
renderiza. Toda posição sai das medidas do ESTILO.md.

Requisitos: macOS (Vision e swiftc), ffmpeg, whisper-cli com `ggml-small.bin`,
Python 3 com Pillow e numpy.
