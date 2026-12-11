---
name: reels-com-fala
description: Monta Reel com fala para cliente no padrão da FitLab (HyperFrames no acabamento, apoio a cada ~4 s ligado à fala, nenhuma voz de fora, legenda contínua em sincronia) e confere antes de entregar. Use quando pedirem Reels de cliente a partir de gravação com fala.
allowed-tools: Bash, Read, Write, Edit
---

# reels-com-fala

1. Leia `marketing/video/kit/reels/PADRAO_REELS.md`. Cada regra é uma reprovação real.
2. Monte com o kit `marketing/video/kit/reels/reel_lib.py`, pela função `build(spec, root, dl)`.
3. Rode `reels/quem_fala.py` no bruto ORIGINAL e use só os trechos `QUEM FALA`.
4. Só entregue com `reels/conferir_reel.py` aprovado. Se ele reprovar, não entrega.
5. Sem trilha de fundo. Acentuação conferida no quadro renderizado.

Vídeo de fala do próprio João usa o lettering de `reel-lettering-cabeca` no lugar
da legenda do HyperFrames.
