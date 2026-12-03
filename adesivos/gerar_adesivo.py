#!/usr/bin/env python3
"""Gerador de adesivos FitLab 80 x 30 mm (preto e branco) para a impressora L42 Pro.

Uso:
  python3 gerar_adesivo.py --nome "Iscas de Frango Teriyaki..." --fabricado 03/12/2026 \
      [--validade-dias 90] [--logo assets/logo.png] [--qr assets/qrcode.png]

Saídas (pasta saida/):
  <arquivo>_203dpi.png  -> resolução nativa da L42 Pro (640 x 240 px), 1 bit
  <arquivo>_300dpi.png  -> versão em alta para outros programas
  <arquivo>.pdf         -> página exatamente 80 x 30 mm
"""
import argparse, datetime, os, re, unicodedata
from PIL import Image, ImageDraw, ImageFont, ImageOps

W_MM, H_MM = 80, 30
FONT_BOLD = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"
FONT_REG = "/usr/share/fonts/opentype/inter/Inter-Medium.otf"
FONT_BLACK = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"


def font(path, size_px):
    try:
        return ImageFont.truetype(path, size_px)
    except OSError:
        return ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", size_px)


def wrap(draw, text, fnt, max_w):
    lines, cur = [], ""
    for word in text.split():
        test = (cur + " " + word).strip()
        if draw.textlength(test, font=fnt) <= max_w:
            cur = test
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def load_bw(path, box_w, box_h, nearest=False):
    img = Image.open(path).convert("RGBA")
    bg = Image.new("RGBA", img.size, "white")
    img = Image.alpha_composite(bg, img).convert("L")
    if nearest:  # QR Code: limiar antes de reduzir para manter os módulos nítidos
        img = img.point(lambda p: 0 if p < 128 else 255)
    img = ImageOps.contain(img, (box_w, box_h), Image.NEAREST if nearest else Image.LANCZOS)
    return img.point(lambda p: 0 if p < 128 else 255, "1")


def render(nome, fab, val, logo, qr, dpi):
    mm = lambda v: round(v * dpi / 25.4)
    W, H = mm(W_MM), mm(H_MM)
    im = Image.new("1", (W, H), 1)
    d = ImageDraw.Draw(im)
    m = mm(2)  # margem

    # --- QR Code (direita) com legenda acima ---
    col_w = mm(25)                      # largura da coluna do QR
    col_x = W - m - col_w
    fc = font(FONT_BOLD, mm(2.1))
    cap = ["CONSULTE SUA", "TABELA NUTRICIONAL"]
    cap_lh = mm(2.5)
    for i, t in enumerate(cap):
        tw = d.textlength(t, font=fc)
        d.text((col_x + (col_w - tw) / 2, m - mm(0.3) + i * cap_lh), t, font=fc, fill=0)
    qr_top = m + len(cap) * cap_lh + mm(0.5)
    qr_s = min(col_w, H - m - qr_top)
    qx, qy = col_x + (col_w - qr_s) // 2, qr_top
    if qr and os.path.exists(qr):
        q = load_bw(qr, qr_s, qr_s, nearest=True)
        im.paste(q, (qx + (qr_s - q.width) // 2, qy + (qr_s - q.height) // 2))
    else:
        d.rectangle([qx, qy, qx + qr_s, qy + qr_s], outline=0, width=max(1, mm(0.3)))
        f = font(FONT_BOLD, mm(2.6))
        tw = d.textlength("QR CODE", font=f)
        d.text((qx + (qr_s - tw) / 2, qy + qr_s / 2 - mm(1.5)), "QR CODE", font=f, fill=0)
    qx = col_x

    # linha divisória vertical
    div_x = qx - mm(1.8)
    d.line([div_x, m, div_x, H - m], fill=0, width=max(1, mm(0.25)))
    text_w = div_x - mm(1.8) - m

    # --- Logo (canto superior esquerdo, pequena) ---
    logo_h = mm(7)
    if logo and os.path.exists(logo):
        lg = load_bw(logo, mm(8), logo_h)
        im.paste(lg, (m, m))
        logo_w = lg.width
    else:
        d.text((m, m), "FIT\nLAB", font=font(FONT_BLACK, mm(2.6)), fill=0)
        logo_w = mm(6)
    name_x = m + logo_w + mm(2)
    name_w = m + text_w - name_x
    top = m

    # --- Rodapé: fabricado / validade ---
    fl = font(FONT_REG, mm(2.3))
    fv = font(FONT_BOLD, mm(3.1))
    row_h = mm(3.9)
    foot_top = H - m - 2 * row_h
    d.line([m, foot_top - mm(1.2), m + text_w, foot_top - mm(1.2)], fill=0, width=max(1, mm(0.25)))
    for i, (lab, v) in enumerate([("FABRICADO", fab), ("VALIDADE", val)]):
        y = foot_top + i * row_h
        d.text((m, y + mm(0.6)), lab, font=fl, fill=0)
        vw = d.textlength(v, font=fv)
        d.text((m + text_w - vw, y), v, font=fv, fill=0)

    # --- Nome da marmita (ajusta fonte para caber) ---
    avail_h = foot_top - mm(1.8) - top
    for size in [x / 10 for x in range(42, 17, -1)]:
        fn = font(FONT_BOLD, mm(size))
        lines = wrap(d, nome.upper(), fn, name_w)
        lh = mm(size * 1.15)
        if len(lines) * lh <= avail_h and all(d.textlength(l, font=fn) <= name_w for l in lines):
            break
    y = top + (avail_h - len(lines) * lh) / 2
    for l in lines:
        d.text((name_x, y), l, font=fn, fill=0)
        y += lh
    return im


def slug(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "_", s.lower()).strip("_")[:40]


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    ap = argparse.ArgumentParser()
    ap.add_argument("--nome", required=True)
    ap.add_argument("--fabricado", required=True, help="dd/mm/aaaa")
    ap.add_argument("--validade-dias", type=int, default=90)
    ap.add_argument("--logo", default=os.path.join(here, "assets", "logo.png"))
    ap.add_argument("--qr", default=os.path.join(here, "assets", "qrcode.png"))
    ap.add_argument("--saida", default=os.path.join(here, "saida"))
    a = ap.parse_args()

    fab = datetime.datetime.strptime(a.fabricado, "%d/%m/%Y").date()
    val = fab + datetime.timedelta(days=a.validade_dias)
    f_fab, f_val = fab.strftime("%d/%m/%Y"), val.strftime("%d/%m/%Y")
    os.makedirs(a.saida, exist_ok=True)
    base = os.path.join(a.saida, slug(a.nome))

    for dpi in (203, 300):
        img = render(a.nome, f_fab, f_val, a.logo, a.qr, dpi)
        img.save(f"{base}_{dpi}dpi.png", dpi=(dpi, dpi))
        if dpi == 300:
            img.convert("L").save(f"{base}.pdf", resolution=dpi)
    print(f"Fabricado {f_fab} | Validade {f_val}\n{base}_203dpi.png\n{base}_300dpi.png\n{base}.pdf")


if __name__ == "__main__":
    main()
