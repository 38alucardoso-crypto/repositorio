# Adesivos FitLab — 80 x 30 mm (L42 Pro)

Logo e QR Code ficam em `assets/` (`logo.png`, `qrcode.png`).

## Cardápio inteiro
Edite `cardapio.csv` (código;nome;peso em gramas — peso vazio = linha para preencher) e rode:

```bash
python3 gerar_adesivo.py --cardapio cardapio.csv
```

Fabricado e validade saem em branco (com linhas). Para já imprimir as datas, acrescente `--fabricado 05/12/2026` (validade = +90 dias, ajuste com `--validade-dias`).

## Um adesivo só
```bash
python3 gerar_adesivo.py --codigo L1 --nome "Nome da marmita" --peso 350 --fabricado 03/12/2026
```

## Saídas (`saida/`)
- `*_203dpi.png` — resolução nativa da L42 Pro (640 x 240 px), preto e branco puro. Use esta.
- `*_300dpi.png` — versão em alta.
- `todos_os_adesivos.pdf` — um adesivo por página, cada página com 80 x 30 mm.
- `adesivos_203dpi.zip` — todos os PNG de 203 dpi juntos.

## Personalizadas (Fit Club)
Sem QR Code, logo grande à esquerda, "FIT CLUB" no topo, código + ALMOÇO/JANTA. Lista em `personalizadas.csv` (codigo;nome;refeicao).

```bash
python3 gerar_personalizada.py                       # datas em branco
python3 gerar_personalizada.py --codigos R1,R3 --fabricado 10/12/2026
```
