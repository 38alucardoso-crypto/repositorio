import json, math, sys, os, re, unicodedata
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from multiprocessing import Pool

W, H = 1080, 1920
FPS = 30
import os as _os
# T0 = inicio do corte no bruto (s), via LC_T0. tc.json e cut.m4a sao do trecho JA cortado; DUR e o numero de quadros saem de fr/.
T0 = float(_os.environ.get('LC_T0', '4.65'))
D = os.path.dirname(os.path.abspath(__file__))
FR = D + '/fr'
NF = len([f for f in _os.listdir(FR) if f.endswith('.jpg')]) if _os.path.isdir(FR) else 0
DUR = NF / 30.0
MK = D + '/mk'

F_THIN = '/Users/eduardolippert/Library/Fonts/InterDisplay-Regular.otf'
F_MED = '/Users/eduardolippert/Library/Fonts/InterDisplay-Medium.otf'
F_BOLD = 'marketing/video/kit/fonts/Montserrat-ExtraBold.ttf'
F_SCRIPT = '/System/Library/Fonts/Supplemental/SnellRoundhand.ttc'
AMBER = (247, 199, 112)
WHITE = (255, 255, 255)
SOFT = (236, 238, 242)

_fc = {}
def font(kind, size):
    key = (kind, int(size))
    if key not in _fc:
        if kind == 't': f = ImageFont.truetype(F_THIN, int(size))
        elif kind == 'm': f = ImageFont.truetype(F_MED, int(size))
        elif kind == 's': f = ImageFont.truetype(F_SCRIPT, int(size), index=1)
        else: f = ImageFont.truetype(F_BOLD, int(size))
        _fc[key] = f
    return _fc[key]

def norm(s):
    s = unicodedata.normalize('NFD', s.lower())
    s = ''.join(c for c in s if unicodedata.category(c) != 'Mn')
    return re.sub(r'[^a-z0-9\-]', '', s)

# ---------- transcript ----------
def load_words():
    d = json.load(open(D + '/tc.json'))['transcription']
    ws = []
    for s in d:
        t = s['text'].strip()
        if not t: continue
        ws.append([t, s['offsets']['from'] / 1000 + T0 - 0.05])  # tc.json vem do audio JA cortado
    return ws
WORDS = load_words()

# ---------- blocks ----------
# modo H = atras da cabeca (bold centrado na cabeca) | F = livre (posicao escolhida pelo menor choque com a pessoa) | L = legenda pequena no peito
# linha: "t:fina", "m:media", "b:bold" (varias palavras), "s:cursiva>alvo" (palavra cursiva sobre a bold alvo), "#90" contador
BLOCKS = [
 ('F', ['t:quando o cliente aceita', 't:fazer o que a', 'b:lego', 't:fez']),
 ('F', ['t:no momento da', 'b:recuperação,']),
 ('H', ['t:que é escolher o produto do', 'b:carro-chefe'], dict(shine='carro-chefe')),
 ('F', ['t:e botar', 'b:peso', 't:de', 'b:investimento', 't:nele,']),
 ('H', ['t:aí o', 'b:resultado', 'b:muda.'], dict(shine='muda.')),
 ('F', ['t:e uma', 'b:coisa', 's:interessante>coisa', 't:começa a', 't:acontecer.']),
 ('F', ['t:depois que o', 'b:cliente', 't:entra pelo', 'b:carro-chefe,']),
 ('F', ['t:ele', 'b:descobre', 't:o resto']),
 ('H', ['t:e o', 'b:carro-chefe', 't:vira uma', 'b:porta de', 'b:entrada'], dict(shine='entrada')),
 ('F', ['t:para o teu cliente', 't:conhecer os seus', 'b:produtos,', 't:seus', 'b:serviços.']),
 ('F', ['t:a', 'b:lego', 't:não voltou a crescer', 't:porque vem de', 's:só>bloco', 'b:bloco', 't:hoje.']),
 ('F', ['t:ela', 's:ainda>continua', 'b:continua', 'b:vendendo', 'b:videogame,']),
 ('F', ['b:filme,', 'b:parque', 'b:temático,']),
 ('F', ['t:tudo aquilo que eles', 't:tinham', 's:tentado>antes.', 'b:antes.']),
 ('F', ['t:a', 'b:diferença', 't:é que agora isso vem como']),
 ('H', ['b:consequência', 't:do', 'b:bloquinho'], dict(shine='bloquinho')),
 ('F', ['t:e não como tentativa de', 'b:salvar a', 'b:empresa.']),
 ('F', ['t:o', 'b:produto', 'b:principal']),
 ('H', ['b:entrou', 'b:primeiro,'], dict(shine='primeiro,')),
 ('F', ['t:segurou a', 'b:marca', 't:e o restante foi']),
 ('F', ['b:acrescentado', 't:depois.']),
 ('F', ['t:e', 'b:você,', 't:se tivesse que']),
 ('F', ['t:escolher o', 'b:único', 'b:produto', 't:ou serviço']),
 ('H', ['t:para ofertar nos próximos', '#90', 'b:dias,'], dict(counter=True)),
 ('H', ['t:qual', 'b:seria?'], dict(shine='seria?')),
 ('L', ['m:se você sabe responder isso com', 'b:clareza,', 'm:então está bem encaminhado.']),
]

def resolve():
    wi = 0
    blocks = []
    for blk in BLOCKS:
        mode, specs = blk[0], blk[1]
        opts = blk[2] if len(blk) > 2 else {}
        lines, scripts = [], []
        for sp in specs:
            if sp.startswith('#'):
                while norm(WORDS[wi][0]) != norm(sp[1:]): wi += 1
                lines.append(dict(kind='#', toks=[dict(text=sp[1:], start=WORDS[wi][1])]))
                wi += 1; continue
            kind, txt = sp.split(':', 1)
            if kind == 's':
                w, tgt = txt.split('>')
                while norm(WORDS[wi][0]) != norm(w): wi += 1
                scripts.append(dict(text=w, target=tgt, start=WORDS[wi][1])); wi += 1; continue
            toks = []
            for w in txt.split(' '):
                k = wi
                while norm(WORDS[k][0]) != norm(w):
                    k += 1
                    if k >= len(WORDS): raise SystemExit('nao achei: ' + w)
                if k != wi: print('AVISO pulou', [x[0] for x in WORDS[wi:k]], 'antes de', w)
                toks.append(dict(text=w, start=WORDS[k][1])); wi = k + 1
            lines.append(dict(kind=kind, toks=toks))
        blocks.append(dict(mode=mode, lines=lines, scripts=scripts, opts=opts))
    if wi < len(WORDS): print('AVISO sobrou', WORDS[wi:])
    # tempos
    for i, b in enumerate(blocks):
        starts = [t['start'] for l in b['lines'] for t in l['toks']] + [s['start'] for s in b['scripts']]
        b['t_in'] = min(starts) - T0 - 0.04
    for i, b in enumerate(blocks):
        b['t_out'] = blocks[i + 1]['t_in'] if i + 1 < len(blocks) else DUR
    return blocks

SZ = dict(t=74, m=60, b=200)
def line_maxsize(kind): return SZ[kind]

def tw(kind, text, size):
    return font(kind, size).getlength(text)

def layout(b, align, cx, x0, maxW, ytop, mode):
    """devolve itens posicionados. align: l / c / r"""
    lines = []
    for ln in b['lines']:
        if ln['kind'] == '#' or len(ln['toks']) < 2:
            lines.append(ln); continue
        kind = ln['kind']
        f = 'b' if kind == 'b' else ('t' if kind == 't' else 'm')
        size = SZ[kind] * (0.82 if mode == 'L' and kind != 'b' else 1.0)
        if mode == 'L' and kind == 'b': size = 80
        cur = []
        for t in ln['toks']:
            trial = ' '.join(x['text'] for x in cur + [t])
            if cur and tw(f, trial, size) > maxW:
                lines.append(dict(kind=kind, toks=cur)); cur = [t]
            else: cur.append(t)
        if cur: lines.append(dict(kind=kind, toks=cur))
    scale_small = 0.82 if mode == 'L' else 1.0
    items = []
    y = ytop
    # tamanhos por linha, com encolhimento para caber
    prev_kind = None
    plans = []
    for ln in lines:
        kind = ln['kind']
        if kind == '#':
            plans.append(dict(ln=ln, size=300, w=0)); continue
        size = SZ[kind] * scale_small if kind != 'b' else (SZ['b'] if mode != 'L' else 80)
        text = ' '.join(t['text'] for t in ln['toks'])
        f = 'b' if kind == 'b' else ('t' if kind == 't' else 'm')
        w = tw(f, text, size) + (len(ln['toks']) - 1) * 0
        if w > maxW:
            size = size * maxW / w; w = maxW
        plans.append(dict(ln=ln, size=size, w=w, f=f))
    # bold com varias linhas: igualar tamanho dentro de sequencias contiguas (clareza visual)
    i = 0
    while i < len(plans):
        if plans[i]['ln']['kind'] == 'b':
            j = i
            while j + 1 < len(plans) and plans[j + 1]['ln']['kind'] == 'b': j += 1
            if j > i:
                m = min(p['size'] for p in plans[i:j + 1])
                for p in plans[i:j + 1]: p['size'] = m
            i = j + 1
        else: i += 1
    for p in plans:
        ln = p['ln']; kind = ln['kind']
        if kind == '#':
            size = 300
            p['size'] = size; p['h'] = size * 0.95; p['w'] = 0
            continue
        size = p['size']
        text = ' '.join(t['text'] for t in ln['toks'])
        p['w'] = tw(p['f'], text, size)
        p['h'] = size * (0.98 if kind == 'b' else 1.32)
    pos = []
    for k, p in enumerate(plans):
        kind = p['ln']['kind']
        gap = 0
        if k > 0:
            pk = plans[k - 1]['ln']['kind']
            if pk != 'b' and kind == 'b': gap = plans[k - 1]['size'] * 0.05
            if pk == 'b' and kind != 'b': gap = p['size'] * 0.10
        y += gap
        pos.append(y)
        y += p['h']
    total_h = y - ytop
    for p, yy in zip(plans, pos):
        ln = p['ln']; kind = ln['kind']
        size = p['size']
        base = yy + size * 0.80
        if kind == '#':
            items.append(dict(kind='#', text='90', size=size, base=base, cx=cx, start=ln['toks'][0]['start'], line=ln))
            continue
        x = {'l': x0, 'c': cx - p['w'] / 2, 'r': x0 - p['w']}[align]
        space = tw(p['f'], ' ', size)
        for t in ln['toks']:
            wd = tw(p['f'], t['text'], size)
            items.append(dict(kind=kind, f=p['f'], text=t['text'], size=size, x=x, base=base, w=wd, start=t['start']))
            x += wd + space
    return items, total_h, plans, pos

# ---------- mascara ----------
_mc = {}
def mask(i, sm=True):
    """i = indice 1-based do quadro. media temporal de 3 quadros, suave"""
    i = max(1, min(NF, i))
    if i in _mc: return _mc[i]
    ms = []
    for k in (i - 1, i, i + 1):
        k = max(1, min(NF, k))
        ms.append(np.asarray(Image.open(f'{MK}/f_{k:05d}.png'), dtype=np.float32) / 255.0)
    m = (ms[0] + 2 * ms[1] + ms[2]) / 4
    im = Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.1))
    m = np.asarray(im, dtype=np.float32) / 255.0
    m = np.clip((m - 0.12) / 0.76, 0, 1)
    m = m * m * (3 - 2 * m)
    if len(_mc) > 8: _mc.clear()
    _mc[i] = m
    return m

def head_cx(b):
    xs = []
    for t in np.linspace(b['t_in'], b['t_out'] - 0.05, 6):
        m = mask(int(t * FPS) + 1)[230:520]
        ys, x = np.nonzero(m > 0.5)
        if len(x): xs.append(x.mean())
    return float(np.mean(xs)) if xs else 540.0

# ---------- sprites ----------
PAD = 36
def sprite_word(f, text, size, color=WHITE):
    font_ = font(f, size)
    w = int(font_.getlength(text)) + 2 * PAD + 4
    h = int(size * 1.35) + 2 * PAD
    im = Image.new('RGBA', (w, h), color + (0,))
    d = ImageDraw.Draw(im)
    d.text((PAD, PAD + size * 0.80), text, font=font_, fill=color + (255,), anchor='ls')
    return im

def sprite_script(text, size):
    font_ = font('s', size)
    w = int(font_.getlength(text)) + 2 * PAD + 20
    h = int(size * 1.6) + 2 * PAD
    im = Image.new('RGBA', (w, h), AMBER + (0,))
    d = ImageDraw.Draw(im)
    d.text((PAD + 10, PAD + size * 1.0), text, font=font_, fill=AMBER + (255,), anchor='ls')
    im = im.rotate(11, resample=Image.BICUBIC, expand=True)  # anti-horario = sobe para a direita
    return im

def ease_out(p): return 1 - (1 - p) ** 3
def clamp(x): return max(0.0, min(1.0, x))

FX_B = ['reveal', 'blur', 'pop']

def animate(sp, kind, fx, t, dur):
    """devolve (sprite alterado, dx, dy) ou None"""
    if t < 0: return None
    p = clamp(t / dur)
    e = ease_out(p)
    if p >= 1 and fx != 'noop': return sp, 0, 0
    if fx == 'blur':
        r = (1 - e) * 16
        im = sp.filter(ImageFilter.GaussianBlur(r)) if r > 0.4 else sp
        a = im.getchannel('A').point(lambda v: int(v * e))
        im = im.copy(); im.putalpha(a)
        return im, 0, (1 - e) * 22
    if fx == 'pop':
        s = 0.78 + 0.22 * e + 0.05 * math.sin(p * math.pi)
        w, h = sp.size
        im = sp.resize((max(1, int(w * s)), max(1, int(h * s))), Image.BICUBIC)
        a = im.getchannel('A').point(lambda v: int(v * clamp(p * 1.6)))
        im = im.copy(); im.putalpha(a)
        return im, (w - im.size[0]) / 2, (h - im.size[1]) / 2
    if fx == 'reveal':
        w, h = sp.size
        im = sp.copy()
        a = np.asarray(im.getchannel('A'), dtype=np.float32)
        xs = np.arange(w, dtype=np.float32)
        edge = PAD + (w - 2 * PAD) * e
        soft = 26
        wipe = np.clip((edge - xs) / soft, 0, 1)[None, :]
        im.putalpha(Image.fromarray((a * wipe).astype(np.uint8)))
        return im, (1 - e) * -14, 0
    if fx == 'rise':
        a = sp.getchannel('A').point(lambda v: int(v * e)); im = sp.copy(); im.putalpha(a)
        return im, 0, (1 - e) * 30
    return sp, 0, 0

def shine_overlay(sp, t, t0, dur=0.55):
    """brilho que passa: devolve (glow RGBA, sprite com faixa branca) ou None"""
    p = (t - t0) / dur
    if p < 0 or p > 1: return None
    w, h = sp.size
    xs = np.arange(w, dtype=np.float32)
    c = -60 + (w + 120) * p
    band = np.exp(-((xs - c) / 55.0) ** 2)[None, :]
    a = np.asarray(sp.getchannel('A'), dtype=np.float32) / 255.0
    glow = Image.fromarray((a * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(16))
    ga = (np.asarray(glow, dtype=np.float32) / 255.0) * band * 0.95
    gl = np.zeros((h, w, 4), np.uint8)
    gl[..., :3] = (255, 244, 220); gl[..., 3] = np.clip(ga * 255, 0, 255)
    return Image.fromarray(gl, 'RGBA')

# ---------- bloco pronto ----------
def prepare(b, cands_idx=None):
    """escolhe posicao e prepara sprites; guarda em b"""
    mode = b['mode']
    opts = b['opts']
    t_a, t_b = b['t_in'], b['t_out']
    frames = [int(t * FPS) + 1 for t in np.linspace(t_a + 0.2, t_b - 0.05, 7)]
    ms = [mask(i) for i in frames]
    def evaluate(items, scripts):
        a = np.zeros((H, W), np.float32)
        for it in items:
            sp = it['sp']; x, y = int(it['px']), int(it['py'])
            _paste_alpha(a, sp.getchannel('A'), x, y)
        for s in scripts:
            _paste_alpha(a, s['sp'].getchannel('A'), int(s['px']), int(s['py']))
        tot = a.sum() + 1e-6
        ov = max(float((a * m).sum()) / tot for m in ms)
        # choque com rosto (olhos/boca) conta em dobro
        return ov, a
    if mode == 'H':
        cx = head_cx(b)
        if b['opts'].get('counter'): cx = max(330, cx - 190)
        cands = [('c', cx, cx, 980, None)]
    elif mode == 'L':
        cands = [('c', 540, 540, 900, 1090)]
    else:
        cands = [('l', 0, 50, 600, 90), ('r', 0, 1030, 600, 90), ('c', 540, 540, 980, 30), ('l', 0, 50, 440, 90), ('r', 0, 1030, 440, 90), ('l', 0, 50, 440, 330), ('r', 0, 1030, 440, 330), ('l', 0, 50, 340, 330), ('r', 0, 1030, 340, 330), ('r', 0, 1030, 340, 90)]
    best = None
    base_sz = dict(SZ)
    allc = [(c, k) for k in ((1.0, 0.8) if mode == 'F' else (1.0,)) for c in cands]
    for ((al, cx, x0, maxW, ytop), kscale) in allc:
        SZ['t'] = base_sz['t'] * kscale; SZ['b'] = base_sz['b'] * kscale
        items, th, plans, pos = layout(b, al, cx, x0, maxW, 0 if ytop is None else ytop, mode)
        if mode == 'H':
            # bold centrado na cabeca (y~ 400); finas acima/abaixo
            bold_tops = [yy for p, yy in zip(plans, pos) if p['ln']['kind'] in ('b', '#')]
            bold_bots = [yy + p['h'] for p, yy in zip(plans, pos) if p['ln']['kind'] in ('b', '#')]
            mid = (min(bold_tops) + max(bold_bots)) / 2
            dy = 300 - mid
            top = min(pos) + dy
            if top < 70: dy += 70 - top
        else:
            dy = 0
        sprites_for(b, items, dy)
        scripts = script_sprites(b, items)
        if mode == 'F' and th > 0:
            # nao deixa passar de y=640 (area do rosto e maos)
            pass
        b['lines_used'] = None
        ov, a = evaluate(items, scripts)
        size_pen = 0
        bs = [it['size'] for it in items if it['kind'] == 'b']
        if bs: size_pen = 0.18 * (1 - min(bs) / 190)
        size_pen += 0.12 * (1 - kscale)
        bottom = max(it['base'] + dy for it in items)
        over_pen = 0.0 if (mode != 'F' or bottom < 760) else (bottom - 760) / 400
        score = ov * 12.0 + size_pen + over_pen
        if best is None or score < best[0]:
            best = (score, items, scripts, ov, (al, maxW, ytop), dy)
    SZ.update(base_sz)
    score, items, scripts, ov, cand, dy = best
    b['items'], b['scripts_sp'], b['ov'], b['cand'] = items, scripts, ov, cand
    b['behind'] = (mode == 'H') or (mode == 'F')  # F tambem fica atras onde sobrepoe (nunca cobre rosto)
    if mode == 'L': b['behind'] = False
    # ordem das fx
    kb = 0; kt = 0
    for it in items:
        if it['kind'] == 'b':
            it['fx'] = FX_B[kb % 3]; kb += 1
        elif it['kind'] in ('t', 'm'):
            it['fx'] = 'rise' if kt % 4 == 3 else 'blur'; kt += 1
    # bbox para recorte de trabalho
    xs0 = min([it['px'] for it in items] + [s['px'] for s in scripts]); ys0 = min([it['py'] for it in items] + [s['py'] for s in scripts])
    xs1 = max([it['px'] + it['sp'].size[0] for it in items] + [s['px'] + s['sp'].size[0] for s in scripts])
    ys1 = max([it['py'] + it['sp'].size[1] for it in items] + [s['py'] + s['sp'].size[1] for s in scripts])
    b['bbox'] = (int(max(0, xs0 - 40)), int(max(0, ys0 - 40)), int(min(W, xs1 + 40)), int(min(H, ys1 + 40)))
    return b

def _paste_alpha(canvas, alpha_img, x, y):
    a = np.asarray(alpha_img, dtype=np.float32) / 255.0
    h, w = a.shape
    x0, y0 = max(0, x), max(0, y); x1, y1 = min(W, x + w), min(H, y + h)
    if x1 <= x0 or y1 <= y0: return
    sub = a[y0 - y:y1 - y, x0 - x:x1 - x]
    canvas[y0:y1, x0:x1] = np.maximum(canvas[y0:y1, x0:x1], sub)

def sprites_for(b, items, dy):
    for it in items:
        if it['kind'] == '#':
            it['sp'] = None
            it['px'] = it['cx'] - 360; it['py'] = it['base'] + dy - it['size'] * 0.8 - PAD
            it['sp'] = Image.new('RGBA', (720, int(it['size'] * 1.35) + 2 * PAD), (0, 0, 0, 0))
            it['by'] = it['base'] + dy
            continue
        it['sp'] = sprite_word(it['f'], it['text'], it['size'])
        it['px'] = it['x'] - PAD
        it['py'] = it['base'] + dy - it['size'] * 0.80 - PAD
        it['by'] = it['base'] + dy

def script_sprites(b, items):
    out = []
    for s in b['scripts']:
        tgt = [it for it in items if it['kind'] == 'b' and norm(it['text']) == norm(s['target'])]
        if not tgt: continue
        t = tgt[-1] if True else tgt[0]
        size = max(150, min(260, t['size'] * 1.35))
        fnt = font('s', size)
        while fnt.getlength(s['text']) > 540 and size > 100:
            size -= 8; fnt = font('s', size)
        sp = sprite_script(s['text'], size)
        # centro: ligeiramente acima-direita do centro da palavra alvo
        cxw = t['x'] + t['w'] * 0.55
        cyw = t['by'] + t['size'] * 0.12
        cxw = min(max(cxw, sp.size[0] / 2 + 10), W - sp.size[0] / 2 - 10)
        out.append(dict(sp=sp, px=cxw - sp.size[0] / 2, py=cyw - sp.size[1] / 2 - t['size'] * 0.08, start=s['start'], text=s['text']))
    return out

# ---------- quadro ----------
def counter_sprite(val, size):
    s = str(val)
    f = font('b', size)
    w = 720; h = int(size * 1.35) + 2 * PAD
    im = Image.new('RGBA', (w, h), (255, 255, 255, 0))
    d = ImageDraw.Draw(im)
    d.text((w / 2, PAD + size * 0.80), s, font=f, fill=(255, 255, 255, 255), anchor='ms')
    return im

def render_frame(n, blocks):
    t = (n - 1) / FPS
    bg = Image.open(f'{FR}/f_{n:05d}.jpg').convert('RGB')
    blk = None
    for b in blocks:
        if b['t_in'] <= t < b['t_out']: blk = b
    if blk is None: return bg, None
    b = blk
    x0, y0, x1, y1 = b['bbox']
    layer = Image.new('RGBA', (x1 - x0, y1 - y0), (0, 0, 0, 0))
    def put(im, px, py):
        layer.alpha_composite(im, (int(round(px - x0)), int(round(py - y0))), ) if (px - x0 >= 0 and py - y0 >= 0) else _put_clip(layer, im, int(round(px - x0)), int(round(py - y0)))
    # fade geral de saida
    fo = clamp((b['t_out'] - t) / 0.07) if b['t_out'] < DUR - 0.01 else 1.0
    for it in b['items']:
        ts = it['start'] - T0 - 0.03
        tt = t - ts
        if tt < 0: continue
        if it['kind'] == '#':
            # contador 0 -> 30 -> 60 -> 90 ao longo da fala de "noventa"
            p = clamp(tt / 0.78)
            val = int(round(90 * (p ** 1.0)))
            val = int(round(val / 3.0) * 3) if p < 1 else 90
            sp = counter_sprite(val, it['size'])
            ap = clamp(tt / 0.12)
            a = sp.getchannel('A').point(lambda v: int(v * ap)); sp.putalpha(a)
            put(sp, it['px'], it['py'])
            continue
        dur = 0.24 if it['kind'] == 'b' else 0.17
        res = animate(it['sp'], it['kind'], it['fx'], tt, dur)
        if res is None: continue
        sp, dx, dy = res
        px, py = it['px'] + dx, it['py'] + dy
        if b['opts'].get('shine') and norm(it['text']) == norm(b['opts']['shine']):
            sh = shine_overlay(sp, tt, 0.28)
            if sh is not None: put(sh, px, py)
        # brilho: faixa branca (aqui so o glow)
        put(sp, px, py)
    for s in b['scripts_sp']:
        tt = t - (s['start'] - T0 - 0.03)
        if tt < 0: continue
        res = animate(s['sp'], 's', 'reveal', tt, 0.34)
        if res is None: continue
        sp, dx, dy = res
        put(sp, s['px'] + dx, s['py'] + dy)
    # sombra suave (leve) e fade
    if fo < 1:
        a = layer.getchannel('A').point(lambda v: int(v * fo)); layer.putalpha(a)
    la = layer.getchannel('A')
    sh = la.filter(ImageFilter.GaussianBlur(9)).point(lambda v: int(v * 0.30))
    shadow = Image.new('RGBA', layer.size, (0, 0, 0, 0)); shadow.putalpha(sh)
    out = bg.convert('RGBA')
    sub = out.crop((x0, y0, x1, y1))
    sub.alpha_composite(shadow, (0, 4))
    sub.alpha_composite(layer)
    if b['behind']:
        m = mask(n)[y0:y1, x0:x1]
        orig = bg.crop((x0, y0, x1, y1))
        arr = np.asarray(sub.convert('RGB'), dtype=np.float32) * (1 - m[..., None]) + np.asarray(orig, dtype=np.float32) * m[..., None]
        sub = Image.fromarray(arr.astype(np.uint8)).convert('RGBA')
    out.paste(sub, (x0, y0))
    return out.convert('RGB'), b

def _put_clip(layer, im, x, y):
    # cola com recorte quando negativo
    w, h = layer.size
    iw, ih = im.size
    sx, sy = max(0, -x), max(0, -y)
    dx, dy = max(0, x), max(0, y)
    cw, ch = min(iw - sx, w - dx), min(ih - sy, h - dy)
    if cw <= 0 or ch <= 0: return
    layer.alpha_composite(im.crop((sx, sy, sx + cw, sy + ch)), (dx, dy))

# ---------- legenda final (acumula) ja suportada por items 'm'/'b' ----------
_BL = None
def get_blocks():
    global _BL
    if _BL is None:
        bl = resolve()
        for b in bl: prepare(b)
        _BL = bl
    return _BL

def work(n):
    bl = get_blocks()
    img, b = render_frame(n, bl)
    import io
    bio = io.BytesIO(); img.save(bio, 'JPEG', quality=94)
    return bio.getvalue()

if __name__ == '__main__':
    os.makedirs(D + '/out', exist_ok=True)
    mode = sys.argv[1]
    if mode == 'info':
        for i, b in enumerate(get_blocks()):
            print(i, b['mode'], round(b['t_in'], 2), round(b['t_out'], 2), b['cand'], 'ov=%.2f' % b['ov'], [it['text'] for l in b['lines'] for it in l['toks']][:4])
    elif mode == 'prev':
        ts = [float(x) for x in sys.argv[2:]]
        ims = []
        for t in ts:
            n = int(t * FPS) + 1
            img, b = render_frame(n, get_blocks())
            ims.append(img.resize((540, 960)))
        sheet = Image.new('RGB', (540 * min(4, len(ims)), 960 * ((len(ims) + 3) // 4)))
        for k, im in enumerate(ims): sheet.paste(im, ((k % 4) * 540, (k // 4) * 960))
        sheet.save(D + '/prev.png')
    elif mode == 'all':
        import subprocess
        bl = get_blocks()
        cmd = ['ffmpeg', '-v', 'error', '-y', '-f', 'image2pipe', '-framerate', '30', '-c:v', 'mjpeg', '-i', '-', '-i', D + '/cut.m4a',
               '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-pix_fmt', 'yuv420p', '-r', '30',
               '-c:a', 'copy', '-shortest', '-movflags', '+faststart', D + '/final.mp4']
        pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
        with Pool(8) as p:
            for k, data in enumerate(p.imap(work, range(1, NF + 1), chunksize=4)):
                pr.stdin.write(data)
                if k % 200 == 0: print(k, flush=True)
        pr.stdin.close(); pr.wait()
