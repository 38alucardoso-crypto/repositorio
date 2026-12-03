# Adesivos FitLab — 80 x 30 mm (L42 Pro)

1. Coloque a logo em `assets/logo.png` e o QR Code em `assets/qrcode.png` (fundo branco ou transparente).
2. Rode:

```bash
python3 gerar_adesivo.py --nome "Nome da marmita" --fabricado 03/12/2026 --validade-dias 90
```

3. Na pasta `saida/` saem:
   - `*_203dpi.png`: resolução nativa da L42 Pro (640 x 240 px, preto e branco puro). Use esta para importar no software da impressora.
   - `*_300dpi.png`: versão em alta para outros programas.
   - `*.pdf`: página exatamente 80 x 30 mm.

Sem os arquivos de logo/QR, o gerador desenha espaços reservados.
