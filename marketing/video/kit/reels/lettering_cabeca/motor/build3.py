"""v3: lettering exatamente na geometria medida da referencia (palavra de cabeca sentada no topo da cabeca)."""
import io, sys, math
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from multiprocessing import Pool
import build as B
from build import mask, FR, D, WORDS, T0

W, H, FPS = 1080, 1920, 30
DUR = B.DUR
FD = D + '/fonts/'
FINE = (246, 244, 240); GRAYC = (196, 204, 212)
PAD = 40

_fc = {}
PF = D + '/fonts/'
def mont(w, size):
    name = 'Poppins-ExtraLight.ttf' if w <= 200 else ('Poppins-Light.ttf' if w <= 300 else 'Poppins-Bold.ttf')
    k = (name, int(round(size)))
    if k not in _fc: _fc[k] = ImageFont.truetype(PF + name, k[1])
    return _fc[k]
def sacra(size):
    k = ('s', int(round(size)))
    if k not in _fc: _fc[k] = ImageFont.truetype(FD + 'Sacramento.ttf', k[1])
    return _fc[k]

# ---------------------------------------------------------------- roteiro (tempo do corte)
# (role, texto, estilo/posicao, tempo)
# HEAD: fine|bold|gray   CHEST: bold|counter   SMALL: above|below|slot|belowB   BELOW   SCRIPT
def wt(word, near):
    c = [t - T0 for w, t in WORDS if B.norm(w) == B.norm(word) and near - 0.2 <= t - T0 <= near + 1.8]
    return min(c, key=lambda x: abs(x - near)) if c else near + 0.2

BLOCKS = [
 [('HEAD', 'quando', 'fine', 0.18), ('CHEST', 'aceita', 'bold', 0.89), ('SMALL', 'fazer o que a', 'below', 1.23)],
 [('HEAD', 'lego', 'bold', 1.70), ('SCRIPT', 'fez', '', 2.07)],
 [('PAR', [('no', 2.20), ('momento', wt('momento', 2.24))], '', 2.20), ('SMALL', 'da', 'above', 2.63), ('CHEST', 'recuperação,', 'bold', 2.77)],
 [('SMALL', 'que é escolher', 'above', 3.78), ('PAR', [('o', 4.29), ('produto', wt('produto', 4.35))], '', 4.29), ('CHEST', 'carro-chefe', 'bold', 4.85)],
 [('STAIR', [('botar', 5.46, False, False), ('peso', 5.69, False, False), ('de investimento', wt('de', 5.82), False, False), ('nele,', wt('nele', 6.4), False, False)], '', 5.46)],
 [('PAR', [('aí o', 6.99), ('resultado', 7.01)], '', 6.99), ('CHEST', 'muda.', 'bold', 7.90)],
 [('HEAD', 'coisa', 'bold', 8.48), ('SMALL', 'e uma', 'above', 8.37), ('SCRIPT', 'interessante', '', 8.97), ('SMALL', 'começa a acontecer.', 'slot', 9.92)],
 [('STAIR', [('depois que o', 11.42, True, False), ('cliente', wt('cliente', 11.75), False, False), ('entra pelo', wt('entra', 12.1), True, False), ('carro-chefe,', 12.69, False, False)], '', 11.42)],
 [('PAR', [('ele', 13.46), ('descobre', wt('descobre', 13.55))], '', 13.46), ('CHEST', 'o resto', 'bold', 14.00)],
 [('SMALL', 'e o carro-chefe vira uma', 'above', 14.39), ('HEAD', 'porta', 'gray', 15.44), ('BELOW', 'de entrada', '', 15.72)],
 [('HEAD', 'conhecer', 'fine', 16.41), ('SMALL', 'para o teu cliente', 'above', 16.41), ('CHEST', 'produtos,', 'bold', 17.75), ('SMALL', 'seus serviços.', 'below', 18.64)],
 [('HEAD', 'lego', 'bold', 19.88), ('SCRIPT', 'não', '', 20.12), ('SMALL', 'voltou a crescer', 'slot', 20.30)],
 [('STAIR', [('porque', 21.14, True, False), ('vem de', 21.50, True, False), ('só bloco', 21.84, False, False), ('hoje.', 22.22, False, False)], '', 21.14)],
 [('HEAD', 'ela ainda', 'fine', 22.88), ('CHEST', 'vendendo', 'bold', 23.82), ('SMALL', 'videogame,', 'below', 24.38)],
 [('STAIR', [('filme,', 25.16, False, False), ('parque', 25.74, False, False), ('temático,', 26.16, False, False)], '', 25.16)],
 [('HEAD', 'tudo', 'fine', 26.98), ('SMALL', 'aquilo que eles tinham', 'above', 27.03), ('CHEST', 'tentado', 'bold', 28.13), ('SMALL', 'antes.', 'below', 28.53)],
 [('HEAD', 'diferença', 'bold', 29.09), ('BELOW', 'é que agora', '', 29.73), ('SMALL', 'isso vem como', 'belowB', 30.36)],
 [('HEAD', 'consequência', 'fine', 31.13), ('SMALL', 'do', 'above', 32.06), ('CHEST', 'bloquinho', 'bold', 32.16)],
 [('STAIR', [('e não como', 32.88, True, False), ('tentativa', 33.30, False, False), ('de salvar', 33.85, True, False), ('a empresa.', 34.35, False, False)], '', 32.88)],
 [('PAR', [('o', 35.12), ('produto', wt('produto', 35.2))], '', 35.12), ('CHEST', 'principal', 'bold', 35.57)],
 [('SMALL', 'entrou', 'above', 36.15), ('HEAD', 'primeiro,', 'bold', 36.54), ('SMALL', 'segurou a marca', 'slot', 37.22)],
 [('PAR', [('o', 38.10), ('restante', wt('restante', 38.15))], '', 38.10), ('SMALL', 'foi', 'above', 38.66), ('CHEST', 'acrescentado', 'bold', 39.42), ('SMALL', 'depois.', 'below', 40.93)],
 [('HEAD', 'você,', 'bold', 42.00), ('SCRIPT', 'se tivesse', '', 42.66), ('SMALL', 'que escolher', 'slot', 43.25)],
 [('STAIR', [('o único', 43.98, True, False), ('produto', 44.37, False, False), ('ou serviço', wt('ou', 44.89), False, False)], '', 43.98)],
 [('SMALL', 'para ofertar', 'above', 45.50), ('PAR', [('nos', 46.02), ('próximos', wt('próximos', 46.1))], '', 46.02), ('CHEST', '90', 'counter', 46.54)],
 [('HEAD', 'qual seria?', 'gray', 47.96)],
 [('FINAL', 'se você sabe responder isso', '', 49.15), ('FINAL', 'com clareza,', '', 50.15), ('FINAL', 'então está bem encaminhado.', '', 50.70)],
]


_skin = {}
def skin(n):
    if n in _skin: return _skin[n]
    im = np.asarray(Image.open(f'{FR}/f_{n:05d}.jpg').convert('YCbCr'), dtype=np.float32)
    Y, Cb, Cr = im[..., 0], im[..., 1], im[..., 2]
    sk = (Y > 55) & (Cb > 80) & (Cb < 128) & (Cr > 136) & (Cr < 176)
    if len(_skin) > 40: _skin.clear()
    _skin[n] = sk
    return sk

def hand_overlap(cy, size_w, half_h, tA, tB, cx):
    """fracao da caixa do CHEST (centro cy) que cai em pele (maos/bracos) no intervalo"""
    worst = 0.0
    x0, x1 = int(max(0, cx - size_w / 2)), int(min(W, cx + size_w / 2))
    y0, y1 = int(max(0, cy - half_h)), int(min(H, cy + half_h))
    for t in np.linspace(tA, max(tA, tB), 6):
        n = min(1580, int(t * FPS) + 1)
        sk = skin(n)[y0:y1, x0:x1]
        worst = max(worst, float(sk.mean()))
    return worst

def tmin(b): return min(e[3] for e in b)

def word_ends():
    """(inicio, fim) de cada palavra no tempo do corte; fim ~ inicio da proxima, no maximo 0.9 s"""
    ws = [(w, t - T0) for w, t in WORDS]
    out = []
    for i, (w, t) in enumerate(ws):
        nxt = ws[i + 1][1] if i + 1 < len(ws) else t + 0.6
        out.append((t, min(nxt, t + 0.9)))
    return out
WE = word_ends()

def exit_times():
    ex = []
    for i, b in enumerate(BLOCKS):
        if i + 1 == len(BLOCKS): ex.append(DUR + 1); continue
        nxt = tmin(BLOCKS[i + 1])
        # ultima palavra falada antes do proximo bloco
        last_end = max([e for s, e in WE if s < nxt - 0.01 and s >= tmin(b) - 0.2] or [nxt])
        ex.append(max(tmin(b) + 0.3, last_end + 0.4) if nxt - last_end > 0.7 else max(tmin(b) + 0.3, nxt - 3 / FPS))
    return ex

# ---------------------------------------------------------------- cabeca
def head_of(t0, t1):
    tops, cxs = [], []
    for t in np.linspace(t0, t1, 6):
        m = mask(min(1580, int(t * FPS) + 1)) > 0.5
        rows = m.sum(1)
        top = int(np.argmax(rows > 15))
        c = np.where(m[top:top + 330].any(0))[0]
        tops.append(top); cxs.append((c.min() + c.max()) / 2)
    return float(np.median(tops)), float(np.median(cxs))

# ---------------------------------------------------------------- sprites
def ink(font, text):
    l, t, r, b = font.getbbox(text, anchor='ls')
    return l, r

def sprite(text, font, color, alpha, size):
    l, r = ink(font, text)
    w = int(r - l) + 2 * PAD
    h = int(size * 1.7) + 2 * PAD
    bl = PAD + int(size * 1.2)
    im = Image.new('RGBA', (w, h), color + (0,))
    ImageDraw.Draw(im).text((PAD - l, bl), text, font=font, fill=color + (int(255 * alpha),), anchor='ls')
    return im, bl, (r - l)

def fit_font(w, text, size, maxw):
    while True:
        f = mont(w, size); l, r = ink(f, text)
        if r - l <= maxw or size <= 40: return f, size
        size -= 4

def wrap(text, font, maxw):
    words = text.split(' '); lines = []; cur = ''
    for wd in words:
        trial = (cur + ' ' + wd).strip()
        if cur and font.getlength(trial) > maxw: lines.append(cur); cur = wd
        else: cur = trial
    lines.append(cur)
    return lines

def clampx(cx, w): return min(max(cx, w / 2 + 24), W - w / 2 - 24)

def letter_worst(text, f, size, base, x_draw, ms):
    """maior fracao de uma letra coberta pela pessoa (x_draw = origem de desenho do texto)"""
    worstf = 0
    for i, ch in enumerate(text):
        if ch == ' ': continue
        xs = x_draw + f.getlength(text[:i]); xe = x_draw + f.getlength(text[:i + 1])
        a = Image.new('L', (int(xe - xs) + 6, int(size * 1.5)), 0)
        ImageDraw.Draw(a).text((3, int(size * 1.1)), ch, font=f, fill=255, anchor='ls')
        A = np.asarray(a, dtype=np.float32) / 255
        ox, oy = int(xs) - 3, int(base) - int(size * 1.1)
        y0, y1 = max(0, oy), min(H, oy + A.shape[0]); x0_, x1_ = max(0, ox), min(W, ox + A.shape[1])
        if y1 <= y0 or x1_ <= x0_: continue
        sub = A[y0 - oy:y1 - oy, x0_ - ox:x1_ - ox]
        tot = sub.sum() + 1e-6
        fr_ = max(float((sub * m[y0:y1, x0_:x1_]).sum()) / tot for m in ms)
        worstf = max(worstf, fr_)
    return worstf

def line_cover(text, f, size, base, x_draw, ms):
    """fracao da linha inteira coberta pela pessoa"""
    l, r = ink(f, text)
    a = Image.new('L', (int(r - l) + 8, int(size * 1.5)), 0)
    ImageDraw.Draw(a).text((4 - l, int(size * 1.1)), text, font=f, fill=255, anchor='ls')
    A = np.asarray(a, dtype=np.float32) / 255
    ox, oy = int(x_draw + l) - 4, int(base) - int(size * 1.1)
    y0, y1 = max(0, oy), min(H, oy + A.shape[0]); x0_, x1_ = max(0, ox), min(W, ox + A.shape[1])
    if y1 <= y0 or x1_ <= x0_: return 0.0
    sub = A[y0 - oy:y1 - oy, x0_ - ox:x1_ - ox]
    tot = sub.sum() + 1e-6
    return max(float((sub * m[y0:y1, x0_:x1_]).sum()) / tot for m in ms)

def build_block(bi, b, ex):
    t_in = tmin(b)
    t0, t1 = t_in + 0.05, max(t_in + 0.06, min(ex, t_in + 2.5) - 0.05)
    top, hx = head_of(t0, t1)
    items = []   # dict(layer,sp,px,py,te,kind,...)
    cx_chest = min(max(hx + 30, 540 - 70), 540 + 70)
    have_chest = any(e[0] == 'CHEST' for e in b)
    CAPC = 225
    # centro do CHEST: t + 560 (sobre a camiseta, entre queixo e maos); sobe ate t+480 se a bold passar por cima de pele
    chest_te = min([e[3] for e in b if e[0] in ('CHEST', 'SMALL')] or [t_in])
    ch_txt = [e for e in b if e[0] == 'CHEST']
    if ch_txt:
        fch, szch = fit_font(800, '90 dias' if ch_txt[0][2] == 'counter' else ch_txt[0][1], CAPC / 0.70, 1000)
        lch, rch = ink(fch, '90 dias' if ch_txt[0][2] == 'counter' else ch_txt[0][1]); wch = rch - lch; hh = 0.35 * szch
    else:
        wch, hh = 700, 0.35 * CAPC / 0.70 * 0.6
    best_cy = None
    for off in (560, 540, 520, 500, 480):
        ho = hand_overlap(top + off, wch, hh, chest_te + 0.1, min(ex, chest_te + 2.5), cx_chest)
        if best_cy is None or ho < best_cy[1]: best_cy = (top + off, ho, off)
        if ho < 0.05: best_cy = (top + off, ho, off); break
    CY = best_cy[0]
    hand_ov = best_cy[1]; chest_off = best_cy[2]
    chest_top = CY - CAPC / 2; chest_base = CY + CAPC / 2; chest_bottom = chest_base
    # CHEST
    for role, text, st, te in b:
        if role != 'CHEST': continue
        col = GRAYC if st == 'gray' else FINE
        if st == 'counter':
            f, size = fit_font(800, '90 dias', CAPC / 0.70, 1000)
        else:
            f, size = fit_font(800, text, CAPC / 0.70, 1000)
        cap = 0.70 * size
        base = CY + cap / 2
        chest_top = CY - cap / 2; chest_base = base; chest_bottom = base + 0.2 * size
        if st == 'counter':
            l, r = ink(f, '90 dias'); full = r - l
            x0 = clampx(cx_chest, full) - full / 2
            n90 = f.getlength('90'); wsp = f.getlength('90 ')
            # '90' em sprite largura fixa
            sp90, bl, w90 = sprite('90', f, FINE, 0.94, size)
            items.append(dict(layer='front', kind='counter', sp=sp90, px=x0 - PAD - ink(f, '90')[0] * 0, py=base - bl, te=te, f=f, size=size, base=base, x0=x0, w90=w90, bl=bl))
            spd, bl2, wd = sprite('dias', f, FINE, 0.94, size)
            items.append(dict(layer='front', kind='chest', sp=spd, px=x0 + wsp - PAD, py=base - bl2, te=47.32))
        else:
            sp, bl, w = sprite(text, f, col, 0.94, size)
            cx = clampx(cx_chest, w)
            items.append(dict(layer='front', kind='chest', sp=sp, px=cx - w / 2 - PAD, py=base - bl, te=te))
    # HEAD
    head_info = None
    for role, text, st, te in b:
        if role != 'HEAD': continue
        wt = 800 if st in ('bold', 'gray') else 200
        col = GRAYC if st == 'gray' else FINE
        alpha = 0.94 if wt == 800 else 0.90
        if wt == 200:
            f, size = fit_font(200, text, 205 / 0.70, 760)
            if 0.70 * size < 150:
                f = mont(200, 150 / 0.70); size = 150 / 0.70
                if ink(f, text)[1] - ink(f, text)[0] > 1000:
                    f, size = fit_font(200, text, 150 / 0.70, 1000)
        else:
            f, size = fit_font(wt, text, 205 / 0.70, 1000)
        cap = 0.70 * size
        l, r = ink(f, text); w = r - l
        cx0 = clampx(hx + 30, w)
        base0 = top + 0.30 * cap
        # oclusao por letra
        ms = [mask(min(1580, int(tt * FPS) + 1)) for tt in np.linspace(t0, t1, 3)]
        def worst(base, cx):
            return letter_worst(text, f, size, base, cx - w / 2 - l, ms)
        best = None
        max_raise = max(0, (base0 - cap) - 40)
        found = False
        for rz in range(0, int(max_raise) + 1, 6):
            for dx in [0] + [s * k for k in range(20, 421, 20) for s in (1, -1)]:
                cxx = cx0 + dx
                if cxx - w / 2 < 20 or cxx + w / 2 > W - 20: continue
                wf = worst(base0 - rz, cxx)
                if best is None or wf < best[0]: best = (wf, base0 - rz, cxx)
                if wf <= 0.35: best = (wf, base0 - rz, cxx); found = True; break
            if found: break
        wf, base, cxx = best
        sp, bl, w = sprite(text, f, col, alpha, size)
        items.append(dict(layer='back', kind='headbold' if wt == 800 else 'headfine', shine=(st == 'gray'), letters=(text, f, l), sp=sp, px=cxx - w / 2 - PAD, py=base - bl, te=te))
        head_info = dict(wide=(w > 760 and wt == 200), base=base, cap=cap, cx=cxx, w=w, wf=wf, text=text, raised=int(base0 - base), dx=int(cxx - cx0))
    # ---- PAR FINO e ESCADA
    ms_all = [mask(min(1580, int(tt * FPS) + 1)) for tt in np.linspace(t0, t1, 3)]
    layout_info = None
    for role, lines_, st, te0 in b:
        if role == 'PAR':
            best_all = None
            for CAPP in (100, 88):
                size = CAPP / 0.70
                f = mont(200, size)
                ws_ = [ink(f, tx)[1] - ink(f, tx)[0] for tx, _ in lines_]
                cap = 0.70 * size
                base2_pref = top + 0.30 * cap
                wmax = max(ws_)
                x0p = clampx(hx + 30, wmax) - wmax / 2
                tx2 = lines_[1][0]; l2 = ink(f, tx2)[0]
                best = None
                for dx in [0] + [sg * k for k in range(20, 381, 20) for sg in (1, -1)]:
                    xx = x0p + dx
                    if xx < 24 or xx + wmax > W - 24: continue
                    wf = letter_worst(tx2, f, size, base2_pref, xx - l2, ms_all)
                    if best is None or wf < best[0]: best = (wf, xx)
                    if wf <= 0.35: best = (wf, xx); break
                best_all = (best[0], best[1], f, size, cap, base2_pref, wmax, x0p)
                if best[0] <= 0.35: break
            wf, xx, f, size, cap, base2, wmax, x0p = best_all
            base1 = base2 - 0.78 * cap
            for (tx, tt_), bs in ((lines_[0], base1), (lines_[1], base2)):
                sp, bl, w = sprite(tx, f, FINE, 0.90, size)
                l_ = ink(f, tx)[0]
                items.append(dict(layer='back', kind='headfine', shine=False, letters=(tx, f, l_), sp=sp, px=xx - PAD, py=bs - bl, te=tt_))
            layout_info = dict(kind='PAR', cap=int(cap), wf=wf, w=int(wmax), top1=int(base1 - cap), base2=int(base2), dx=int(xx - x0p))
            head_info = dict(base=base2, cap=cap, cx=xx + wmax / 2, w=wmax, wf=wf, text=tx2, raised=0, dx=int(xx - x0p))
        if role == 'STAIR':
            tA, tB = t_in, max(t_in + 0.1, min(ex, t_in + 2.5))
            chosen = None
            for cap in (110, 104, 100, 96, 92):
                size = cap / 0.70
                fs = [mont(200 if thin else 800, size) for (tx, te_, thin, big) in lines_]
                ws_ = [ink(f, tx)[1] - ink(f, tx)[0] for f, (tx, *_r) in zip(fs, lines_)]
                if max(ws_) > 960: continue
                if top + 430 + len(lines_) * cap > top + 850 and cap > 92: continue
                chosen = (cap, size, fs, ws_); break
            if chosen is None:
                cap = 92
                while True:
                    f_ = mont(800, cap / 0.70)
                    if max(ink(mont(200 if th else 800, cap / 0.70), tx)[1] - ink(mont(200 if th else 800, cap / 0.70), tx)[0] for tx, _t, th, _b in lines_) <= 960 or cap <= 70: break
                    cap -= 2
                size = cap / 0.70
                fs = [mont(200 if thin else 800, size) for (tx, te_, thin, big) in lines_]
                ws_ = [ink(f, tx)[1] - ink(f, tx)[0] for f, (tx, *_r) in zip(fs, lines_)]
                chosen = (cap, size, fs, ws_)
            cap, size, fs, ws_ = chosen
            xl = min(max(hx - 330, 60), 1020 - max(ws_))
            def ov(y0):
                worst = 0.0
                for k, (f, w_) in enumerate(zip(fs, ws_)):
                    cy = y0 + k * cap + cap / 2
                    worst = max(worst, hand_overlap(cy, w_, cap / 2, tA, tB, xl + w_ / 2))
                return worst
            y0 = top + 430; hov = ov(y0)
            while hov > 0.05 and y0 - 20 >= top + 400:
                y0 -= 20; hov = ov(y0)
            ln_info = []
            for k, ((tx, te_, thin, big), f, w_) in enumerate(zip(lines_, fs, ws_)):
                l = ink(f, tx)[0]
                sp, bl, w2 = sprite(tx, f, FINE, 0.90 if thin else 0.94, size)
                ytop = y0 + k * cap
                items.append(dict(layer='front', kind='stair', dir=-1, sp=sp, px=xl - PAD, py=ytop + cap - bl, te=te_))
                ln_info.append((tx, int(cap), int(ytop - top)))
            layout_info = dict(kind='STAIR', xl=int(xl), y0_off=int(y0 - top), bottom_off=int(y0 + len(lines_) * cap - top), mao=round(hov, 3), lines=ln_info)
    # BELOW (fina media embaixo da HEAD)
    below_bottom = None
    for role, text, st, te in b:
        if role != 'BELOW': continue
        f, size = fit_font(200, text, 110 / 0.70, 1000)
        sp, bl, w = sprite(text, f, FINE, 0.90, size)
        cx = clampx(cx_chest, w)
        cy = top + 430
        base = cy + 0.35 * size
        items.append(dict(layer='front', kind='below', sp=sp, px=cx - w / 2 - PAD, py=base - bl, te=te))
        below_bottom = base + 0.2 * size
    # SMALL
    sf = mont(300, 84)
    for role, text, st, te in b:
        if role != 'SMALL': continue
        lines = wrap(text, sf, 1000)
        lh = 84 * 1.28
        if st == 'above' and not have_chest:
            last = CY + 0.35 * 84 - (lh if any(e[0] == 'SMALL' and e[2] == 'slot' for e in b) else 0)
            if below_bottom: last = max(last, below_bottom + 24 + 0.72 * 84 + (len(lines) - 1) * lh)
            basel = last - (len(lines) - 1) * lh
        elif st == 'above': basel = chest_top - 24 - (len(lines) - 1) * lh
        elif st == 'below': basel = chest_bottom + 24 + 0.72 * 84
        elif st == 'belowB': basel = (below_bottom or chest_bottom) + 24 + 0.72 * 84
        else: basel = CY + 0.35 * 84 - (len(lines) - 1) * lh / 2
        for k, ln in enumerate(lines):
            sp, bl, w = sprite(ln, sf, FINE, 0.92, 84)
            cx = clampx(cx_chest, w)
            items.append(dict(layer='front', kind='small', sp=sp, px=cx - w / 2 - PAD, py=basel + k * lh - bl, te=te))
    # SCRIPT
    for role, text, st, te in b:
        if role != 'SCRIPT': continue
        size = 260
        while ink(sacra(size), text)[1] - ink(sacra(size), text)[0] > 960 and size > 100: size -= 10
        f = sacra(size)
        l, r = ink(f, text); w = r - l
        sh = Image.new('RGBA', (w + 2 * PAD + 60, int(size * 1.9) + 2 * PAD), (0, 0, 0, 0))
        im = Image.new('RGBA', sh.size, (255, 255, 255, 0))
        bl = PAD + int(size * 1.25)
        ImageDraw.Draw(sh).text((PAD + 30 - l, bl), text, font=f, fill=(0, 0, 0, 255), anchor='ls')
        sh = sh.filter(ImageFilter.GaussianBlur(4)); sh.putalpha(sh.getchannel('A').point(lambda v: int(v * 0.5)))
        ImageDraw.Draw(im).text((PAD + 30 - l, bl), text, font=f, fill=(255, 255, 255, 255), anchor='ls')
        sh.alpha_composite(im); im = sh
        im = im.rotate(9, resample=Image.BICUBIC, expand=True)
        hi = head_info
        ccx = (hi['cx'] if hi else 540) + 80
        ccy = (hi['base'] - 0.28 * hi['cap']) if hi else 300
        ccx = min(max(ccx, im.size[0] / 2 + 10), W - im.size[0] / 2 - 10)
        items.append(dict(layer='front', kind='script', sp=im, px=ccx - im.size[0] / 2, py=ccy - im.size[1] / 2, te=te))
    # FINAL
    fl = [e for e in b if e[0] == 'FINAL']
    if fl:
        ff = mont(300, 66)
        for k, (role, text, st, te) in enumerate(fl):
            sp, bl, w = sprite(text, ff, FINE, 0.92, 66)
            items.append(dict(layer='front', kind='below', sp=sp, px=540 - w / 2 - PAD, py=700 + 0.35 * 66 + k * 88 - bl, te=te))
    info = dict(i=bi, t_in=t_in, head=head_info, top=top, hx=hx, hand=hand_ov, chest_off=chest_off if ch_txt else None, layout=layout_info)
    return dict(items=items, t_in=t_in, t_exit=ex, info=info)

_BL = None
def get_blocks():
    global _BL
    if _BL is None:
        ex = exit_times()
        _BL = [build_block(i, b, ex[i]) for i, b in enumerate(BLOCKS)]
    return _BL

# ---------------------------------------------------------------- animacao
def clamp(x): return max(0.0, min(1.0, x))
def apply_alpha(im, a):
    if a >= 0.999: return im
    im = im.copy(); im.putalpha(im.getchannel('A').point(lambda v: int(v * a))); return im

def mblur(im, lx, ly, n=7):
    """motion blur linear (premultiplicado)"""
    if lx < 1 and ly < 1: return im
    a = np.asarray(im, dtype=np.float32)
    pre = a.copy(); pre[..., :3] *= a[..., 3:] / 255.0
    acc = np.zeros_like(pre)
    for k in range(n):
        f = k / (n - 1) - 0.5
        acc += np.roll(np.roll(pre, int(round(f * ly)), 0), int(round(f * lx)), 1)
    acc /= n
    al = acc[..., 3:4] / 255.0
    out = acc.copy(); out[..., :3] = np.where(al > 1e-4, acc[..., :3] / np.maximum(al, 1e-4), 0)
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8), 'RGBA')

def shine(im, p):
    w, h = im.size
    ys, xs = np.mgrid[0:h, 0:w].astype(np.float32)
    u = xs + 0.6 * ys
    c = -150 + (w + 0.6 * h + 300) * p
    band = np.exp(-((u - c) / 110.0) ** 2)
    a = np.asarray(im, dtype=np.float32)
    rgb = a[..., :3] * (1 - 0.9 * band[..., None]) + 255 * 0.9 * band[..., None]
    out = a.copy(); out[..., :3] = rgb
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8), 'RGBA')

def scaled(im, s):
    w, h = im.size
    im2 = im.resize((max(1, int(w * s)), max(1, int(h * s))), Image.BICUBIC)
    return im2, (w - im2.size[0]) / 2, (h - im2.size[1]) / 2

def punch(fr):
    p = clamp(fr / 7)
    s_ = 1.15 + (0.97 - 1.15) * (p / 0.55) if p < 0.55 else 0.97 + 0.03 * ((p - 0.55) / 0.45)
    return p, s_

def animate(it, t):
    tt = t - it['te']
    if tt < 0: return None
    sp, k = it['sp'], it['kind']
    fr = tt * FPS
    if k == 'counter':
        p = clamp((t - 46.54) / 0.76)
        val = int(round(90 * p))
        f = it['f']
        im = Image.new('RGBA', sp.size, (255, 255, 255, 0))
        l, r = ink(f, '90')
        wc = ink(f, str(val))[1] - ink(f, str(val))[0]
        ImageDraw.Draw(im).text((PAD - l + (it['w90'] - wc) / 2, it['bl']), str(val), font=f, fill=FINE + (int(255 * 0.94),), anchor='ls')
        pp, s_ = punch(fr)
        im = apply_alpha(mblur(im, 0, (1 - pp) * 14), clamp(pp * 3))
        im, dx, dy = scaled(im, s_)
        return im, dx, dy
    if k == 'chest':
        p, s_ = punch(fr)
        im = apply_alpha(mblur(sp, 0, (1 - p) * 14), clamp(p * 3))
        im, dx, dy = scaled(im, s_)
        return im, dx, dy
    if k == 'headbold':
        p = clamp(fr / 5)
        e = 1 - (1 - p) ** 3
        im = apply_alpha(mblur(sp, 0, (1 - p) * 18), clamp(p * 2.5))
        if it.get('shine'):
            ps = (tt - 5 / 30) / 0.4
            if 0 <= ps <= 1: im = shine(im, ps)
        return im, 0, -(1 - e) * 40
    if k == 'headfine':
        text, f, l = it['letters']
        w, h = sp.size
        mk = np.zeros((1, w), np.float32)
        al = []
        for i, ch in enumerate(text):
            if ch == ' ': continue
            a_ = clamp((fr - i) / 3.0); al.append(a_)
            xs = int(PAD - l + f.getlength(text[:i])); xe = int(PAD - l + f.getlength(text[:i + 1])) + 1
            mk[0, max(0, xs):min(w, xe)] = a_
        a = np.asarray(sp.getchannel('A'), dtype=np.float32)
        im = sp.copy(); im.putalpha(Image.fromarray((a * mk).astype(np.uint8)))
        r = 6 * (1 - (sum(al) / max(1, len(al))))
        if r > 0.3: im = im.filter(ImageFilter.GaussianBlur(r))
        return im, 0, 0
    if k == 'small':
        p = clamp(fr / 5); e = 1 - (1 - p) ** 3
        return apply_alpha(sp, p), 0, (1 - e) * 20
    if k == 'below':
        p = clamp(fr / 6)
        r = (1 - p) * 8
        im = sp.filter(ImageFilter.GaussianBlur(r)) if r > 0.3 else sp
        return apply_alpha(im, p), 0, 0
    if k == 'stair':
        p = clamp(fr / 5); e = 1 - (1 - p) ** 3
        im = apply_alpha(mblur(sp, (1 - p) * 24, 0), p)
        return im, it['dir'] * (1 - e) * 90, 0
    if k == 'script':
        p = clamp(tt / (10 / 30))
        w, h = sp.size
        a = np.asarray(sp.getchannel('A'), dtype=np.float32)
        xs = np.arange(w, dtype=np.float32)
        wipe = np.clip((w * p * 1.05 - xs) / 30.0, 0, 1)[None, :]
        im = sp.copy(); im.putalpha(Image.fromarray((a * wipe).astype(np.uint8)))
        return im, 0, 0
    return sp, 0, 0

def zoom_layer(layer, s):
    if s <= 1.0005: return layer
    w, h = int(W * s), int(H * s)
    big = layer.resize((w, h), Image.BILINEAR)
    cx, cy = 540, 450
    ox = int(cx * s - cx); oy = int(cy * s - cy)
    return big.crop((ox, oy, ox + W, oy + H))

def shifted(im, dx, dy):
    out = Image.new('RGBA', im.size, (0, 0, 0, 0))
    out.paste(im, (dx, dy))
    return out

def exit_fx(layer, q):
    r = q * 8
    l2 = layer.filter(ImageFilter.GaussianBlur(r)) if r > 0.3 else layer
    out = Image.new('RGBA', layer.size, (0, 0, 0, 0))
    g = apply_alpha(l2, 0.30 * (1 - q))
    out.alpha_composite(shifted(g, -12, 0)); out.alpha_composite(shifted(g, 12, 0))
    out.alpha_composite(apply_alpha(l2, 1 - q))
    return out

def render_frame(n, blocks):
    t = (n - 1) / FPS
    bg = Image.open(f'{FR}/f_{n:05d}.jpg').convert('RGB')
    back = Image.new('RGBA', (W, H), (0, 0, 0, 0)); front = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    any_back = False
    for b in blocks:
        if t < b['t_in'] or t > b['t_exit'] + 6 / FPS: continue
        bl_back = Image.new('RGBA', (W, H), (0, 0, 0, 0)); bl_front = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        has_back = False
        for it in b['items']:
            res = animate(it, t)
            if res is None: continue
            im, dx, dy = res
            tgt = bl_back if it['layer'] == 'back' else bl_front
            B._put_clip(tgt, im, int(round(it['px'] + dx)), int(round(it['py'] + dy)))
            if it['layer'] == 'back': has_back = True
        s_ = 1 + 0.03 * clamp((t - b['t_in']) / max(0.4, b['t_exit'] - b['t_in']))
        q = clamp((t - b['t_exit']) / (6 / FPS))
        for lay, dst in ((bl_back, back), (bl_front, front)):
            lz = zoom_layer(lay, s_)
            if q > 0: lz = exit_fx(lz, q)
            dst.alpha_composite(lz)
        any_back = any_back or has_back
    base = bg.convert('RGBA')
    if any_back:
        base.alpha_composite(back)
        m = mask(n)
        arr = np.asarray(base.convert('RGB'), dtype=np.float32) * (1 - m[..., None]) + np.asarray(bg, dtype=np.float32) * m[..., None]
        base = Image.fromarray(arr.astype(np.uint8)).convert('RGBA')
    base.alpha_composite(front)
    return base.convert('RGB')

def work(n):
    img = render_frame(n, get_blocks())
    bio = io.BytesIO(); img.save(bio, 'JPEG', quality=94)
    return bio.getvalue()

if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'info':
        for b in get_blocks():
            hi = b['info']['head']; li = b['info'].get('layout')
            print(b['info']['i'] + 1, 't_in=%.2f exit=%.2f' % (b['t_in'], b['t_exit']), 'head t=%d hx=%d' % (b['info']['top'], b['info']['hx']),
                  ('HEAD %r letra_max=%.2f subiu=%d dx=%d w=%d' % (hi['text'], hi['wf'], hi['raised'], hi['dx'], hi['w'])) if hi else '',
                  ('CHEST y=t+%d pele=%.2f' % (b['info']['chest_off'], b['info']['hand'])) if b['info']['chest_off'] else '', li if li else '')
    elif mode == 'prev':
        ts = [float(x) for x in sys.argv[3:]]
        ims = [render_frame(int(t * FPS) + 1, get_blocks()).resize((540, 960)) for t in ts]
        cols = min(6, len(ims))
        sheet = Image.new('RGB', (540 * cols, 960 * ((len(ims) + cols - 1) // cols)))
        for k, im in enumerate(ims): sheet.paste(im, ((k % cols) * 540, (k // cols) * 960))
        sheet.save(sys.argv[2])
    elif mode == 'all':
        import subprocess
        bl = get_blocks()
        out = sys.argv[2]
        cmd = ['ffmpeg', '-v', 'error', '-y', '-f', 'image2pipe', '-framerate', '30', '-c:v', 'mjpeg', '-i', '-', '-i', D + '/cut.m4a',
               '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'medium', '-crf', '20', '-pix_fmt', 'yuv420p', '-r', '30',
               '-c:a', 'copy', '-shortest', '-movflags', '+faststart', out]
        pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
        with Pool(8) as p:
            for k, data in enumerate(p.imap(work, range(1, B.NF + 1), chunksize=4)):
                pr.stdin.write(data)
                if k % 200 == 0: print(k, flush=True)
        pr.stdin.close(); pr.wait()
