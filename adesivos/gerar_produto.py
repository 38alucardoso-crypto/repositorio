#!/usr/bin/env python3
"""Adesivo 80 x 30 mm de produto avulso (ex.: Brownie Fit): logo à esquerda,
nome grande no topo, ingredientes, faixa de avisos (glúten/lactose), alérgicos e datas.

  python3 gerar_produto.py --nome "BROWNIE FIT" --ingredientes "..." \
      --avisos "CONTÉM GLÚTEN|CONTÉM LACTOSE" --alergicos "..." --fabricado 09/12/2026
"""
import argparse, datetime, os
from PIL import Image, ImageDraw
from gerar_adesivo import font, wrap, load_bw, FONT_BOLD, FONT_REG, FONT_BLACK, W_MM, H_MM, slug


def fit_lines(d, text, path, w, h, sizes, mm, lead=1.15):
    for size in sizes:
        f = font(path, mm(size))
        lines = wrap(d, text, f, w)
        lh = mm(size * lead)
        if len(lines) * lh <= h:
            return f, lines, lh
    return f, lines, lh


def render(nome, ingr, avisos, alerg, fab, val, logo, dpi):
    mm = lambda v: round(v * dpi / 25.4)
    W, H = mm(W_MM), mm(H_MM)
    im = Image.new("1", (W, H), 1)
    d = ImageDraw.Draw(im)
    m, lw = mm(1.8), max(1, mm(0.25))

    box = mm(17)
    lg = load_bw(logo, box, H - 2 * m)
    im.paste(lg, (m + (box - lg.width) // 2, (H - lg.height) // 2))
    div_x = m + box + mm(1.5)
    d.line([div_x, m, div_x, H - m], fill=0, width=lw)
    x0 = div_x + mm(1.5)
    tw = W - m - x0

    # nome grande
    fn = font(FONT_BLACK, mm(5.0))
    bb = d.textbbox((0, 0), nome, font=fn)
    d.text((x0 + (tw - (bb[2] - bb[0])) / 2 - bb[0], m - bb[1]), nome, font=fn, fill=0)
    y = m + (bb[3] - bb[1]) + mm(1.0)

    # rodapé (de baixo para cima): datas, alérgicos, faixa de avisos
    fl, fv = font(FONT_REG, mm(1.9)), font(FONT_BOLD, mm(2.2))
    row = mm(2.7)
    y_dates = H - m - row
    for lab, v, xa in [("FAB.", fab, x0), ("VAL.", val, x0 + tw / 2 + mm(1))]:
        d.text((xa, y_dates + mm(0.3)), lab, font=fl, fill=0)
        d.text((xa + d.textlength(lab, font=fl) + mm(1), y_dates), v, font=fv, fill=0)
    d.line([x0, y_dates - mm(0.5), x0 + tw, y_dates - mm(0.5)], fill=0, width=lw)

    fa, al_lines, al_lh = fit_lines(d, alerg, FONT_BOLD, tw, mm(4.4), [1.7, 1.6, 1.5, 1.4], mm)
    y_al = y_dates - mm(0.9) - len(al_lines) * al_lh
    for i, l in enumerate(al_lines):
        d.text((x0, y_al + i * al_lh), l, font=fa, fill=0)

    th = mm(3.2)
    y_band = y_al - mm(0.6) - th
    d.rectangle([x0, y_band, x0 + tw, y_band + th], fill=0)
    fb = font(FONT_BLACK, mm(2.2))
    t = "  ·  ".join(avisos)
    tb = d.textbbox((0, 0), t, font=fb)
    d.text((x0 + (tw - (tb[2] - tb[0])) / 2 - tb[0], y_band + (th - (tb[3] - tb[1])) / 2 - tb[1]), t, font=fb, fill=1)

    # ingredientes no espaço que sobrou
    txt = "INGREDIENTES: " + ingr
    fi, lines, lh = fit_lines(d, txt, FONT_REG, tw, y_band - mm(0.6) - y, [x / 10 for x in range(24, 13, -1)], mm)
    for i, l in enumerate(lines):
        d.text((x0, y + i * lh), l, font=fi, fill=0)
    return im


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    ap = argparse.ArgumentParser()
    ap.add_argument("--nome", required=True)
    ap.add_argument("--ingredientes", required=True)
    ap.add_argument("--avisos", required=True, help="separados por |")
    ap.add_argument("--alergicos", required=True)
    ap.add_argument("--fabricado", required=True)
    ap.add_argument("--validade-dias", type=int, default=90)
    ap.add_argument("--logo", default=os.path.join(here, "assets", "logo.png"))
    ap.add_argument("--saida", default=os.path.join(here, "saida", "produtos"))
    a = ap.parse_args()
    dt = datetime.datetime.strptime(a.fabricado, "%d/%m/%Y").date()
    fab, val = dt.strftime("%d/%m/%Y"), (dt + datetime.timedelta(days=a.validade_dias)).strftime("%d/%m/%Y")
    os.makedirs(a.saida, exist_ok=True)
    base = os.path.join(a.saida, f"{slug(a.nome)}_fab_{fab.replace('/', '-')}")
    for dpi in (203, 300):
        img = render(a.nome.upper(), a.ingredientes.upper(), a.avisos.upper().split("|"), a.alergicos.upper(), fab, val, a.logo, dpi)
        img.save(f"{base}_{dpi}dpi.png", dpi=(dpi, dpi))
        if dpi == 300:
            img.convert("L").save(f"{base}.pdf", resolution=300)
    print(f"{base}.pdf")


if __name__ == "__main__":
    main()
