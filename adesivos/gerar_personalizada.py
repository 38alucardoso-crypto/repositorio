#!/usr/bin/env python3
"""Adesivos 80 x 30 mm das marmitas PERSONALIZADAS (Fit Club), sem QR Code.

Uso:
  python3 gerar_personalizada.py --lista personalizadas.csv --saida saida/personalizadas \
      [--fabricado 10/12/2026] [--validade-dias 90]
CSV: codigo;nome;refeicao   (refeicao = ALMOÇO ou JANTA)
"""
import argparse, csv, datetime, os
from PIL import Image, ImageDraw
from gerar_adesivo import font, wrap, load_bw, FONT_BOLD, FONT_REG, FONT_BLACK, W_MM, H_MM, slug


def render(codigo, nome, refeicao, fab, val, logo, dpi, titulo="FIT CLUB"):
    mm = lambda v: round(v * dpi / 25.4)
    W, H = mm(W_MM), mm(H_MM)
    im = Image.new("1", (W, H), 1)
    d = ImageDraw.Draw(im)
    m = mm(2)
    lw = max(1, mm(0.25))

    # logo grande à esquerda (mesma área do QR Code no adesivo do cardápio)
    box = mm(25)
    lg = load_bw(logo, box, H - 2 * m)
    im.paste(lg, (m + (box - lg.width) // 2, (H - lg.height) // 2))
    div_x = m + box + mm(1.8)
    d.line([div_x, m, div_x, H - m], fill=0, width=lw)
    x0 = div_x + mm(1.8)
    tw = W - m - x0

    # FIT CLUB grande no topo
    for sz in (5.2, 4.8, 4.4, 4.0, 3.6):
        fc = font(FONT_BLACK, mm(sz))
        bb = d.textbbox((0, 0), titulo, font=fc)
        if bb[2] - bb[0] <= tw:
            break
    d.text((x0 + (tw - (bb[2] - bb[0])) / 2 - bb[0], m - bb[1]), titulo, font=fc, fill=0)
    y_top = m + (bb[3] - bb[1]) + mm(1.2)

    # código + refeição (faixa preta com texto branco)
    fr = font(FONT_BOLD, mm(2.6))
    tag = f"{codigo} · {refeicao}" if codigo else refeicao
    tb = d.textbbox((0, 0), tag, font=fr)
    th = mm(3.6)
    d.rectangle([x0, y_top, x0 + tw, y_top + th], fill=0)
    d.text((x0 + (tw - (tb[2] - tb[0])) / 2 - tb[0], y_top + (th - (tb[3] - tb[1])) / 2 - tb[1]), tag, font=fr, fill=1)
    y_name = y_top + th + mm(0.8)

    # rodapé: fabricado / validade
    fl = font(FONT_REG, mm(2.1))
    fv = font(FONT_BOLD, mm(2.6))
    row_h = mm(3.2)
    foot_top = H - m - 2 * row_h
    d.line([x0, foot_top - mm(0.6), x0 + tw, foot_top - mm(0.6)], fill=0, width=lw)
    xl = x0 + d.textlength("FABRICADO", font=fl) + mm(1.5)
    for i, (lab, v) in enumerate([("FABRICADO", fab), ("VALIDADE", val)]):
        y = foot_top + i * row_h
        d.text((x0, y + mm(0.5)), lab, font=fl, fill=0)
        if v:
            d.text((x0 + tw - d.textlength(v, font=fv), y), v, font=fv, fill=0)
        else:
            for frac in (0.3, 0.6):
                d.text((xl + (x0 + tw - xl) * frac, y + mm(0.5)), "/", font=fl, fill=0)
            d.line([xl, y + row_h - mm(0.4), x0 + tw, y + row_h - mm(0.4)], fill=0, width=lw)

    # nome (ajusta para caber)
    avail = foot_top - mm(1.2) - y_name
    for size in [x / 10 for x in range(34, 15, -1)]:
        fn = font(FONT_BOLD, mm(size))
        lines = wrap(d, nome.upper(), fn, tw)
        lh = mm(size * 1.15)
        if len(lines) * lh <= avail and all(d.textlength(l, font=fn) <= tw for l in lines):
            break
    y = y_name + (avail - len(lines) * lh) / 2
    for l in lines:
        d.text((x0 + (tw - d.textlength(l, font=fn)) / 2, y), l, font=fn, fill=0)
        y += lh
    return im


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    ap = argparse.ArgumentParser()
    ap.add_argument("--lista", default=os.path.join(here, "personalizadas.csv"))
    ap.add_argument("--titulo", default="FIT CLUB", help="texto grande do topo")
    ap.add_argument("--codigos", help="só estes códigos (ex.: R1,R3)")
    ap.add_argument("--fabricado", default="")
    ap.add_argument("--validade-dias", type=int, default=90)
    ap.add_argument("--logo", default=os.path.join(here, "assets", "logo.png"))
    ap.add_argument("--saida", default=os.path.join(here, "saida", "personalizadas"))
    a = ap.parse_args()
    fab = val = ""
    if a.fabricado:
        dt = datetime.datetime.strptime(a.fabricado, "%d/%m/%Y").date()
        fab, val = dt.strftime("%d/%m/%Y"), (dt + datetime.timedelta(days=a.validade_dias)).strftime("%d/%m/%Y")
    with open(a.lista, encoding="utf-8") as fh:
        rows = list(csv.DictReader(fh, delimiter=";"))
    if a.codigos:
        want = {c.strip().upper() for c in a.codigos.split(",")}
        rows = [r for r in rows if r["codigo"].strip().upper() in want]
    os.makedirs(a.saida, exist_ok=True)
    suf = "fab_" + fab.replace("/", "-") if fab else "fitclub"
    for r in rows:
        c = r["codigo"].strip().upper()
        base = os.path.join(a.saida, f"{c or slug(a.titulo + ' ' + r['nome'])}_{suf}")
        for dpi in (203, 300):
            img = render(c, r["nome"].strip(), r["refeicao"].strip().upper(), fab, val, a.logo, dpi, a.titulo.upper())
            img.save(f"{base}_{dpi}dpi.png", dpi=(dpi, dpi))
            if dpi == 300:
                img.convert("L").save(f"{base}.pdf", resolution=300)
        print(f"{base}.pdf")


if __name__ == "__main__":
    main()
