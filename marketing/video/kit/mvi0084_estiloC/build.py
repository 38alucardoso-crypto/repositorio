#!/usr/bin/env python3
"""
MVI_0084 -> Reel estilo C (mesma linguagem do MVI_0082 v3).
Fonte: master.mp4 (ja rotacionado transpose=1 -> 1080x1920).
- Silencios/respiros cortados (keep-ranges Whisper).
- Acao a cada <=2.8s: punch de zoom no talking head (ancorado pro rosto, plano aberto) + b-roll.
- Legenda kinetic alinhada a esquerda, escalonada; numeros = palavra-chave GIGANTE.
- B-roll tematico: dinheiro (R$), calculadora (conta), grafico (custo/historico).
"""
import os, json, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HOME = os.path.expanduser("~")
WORK = f"marketing/video/kit/mvi0084_estiloC"
SRC = f"{WORK}/master.mp4"
BROLL = f"marketing/video/kit/_broll"
FRAMES = f"{WORK}/frames"
OUT = f"marketing/video/kit/output/MVI_0084_estiloC_v2.mp4"
W, H, FPS = 1080, 1920, 30
MAXCELL = 2.8
CY = 820  # plano mais aberto: legenda sobre o peito/abaixo do queixo, fora do rosto
os.makedirs(FRAMES, exist_ok=True)

words = json.load(open("/tmp/mvi84/transcript.json"))["words"]
PRE, POST, MERGE = 0.10, 0.18, 0.30
KEEPS = []
for w in words:
    s, e = w["s"] - PRE, w["e"] + POST
    if KEEPS and s - KEEPS[-1][1] < MERGE:
        KEEPS[-1][1] = max(KEEPS[-1][1], e)
    else:
        KEEPS.append([s, e])
SPEECH_DUR = sum(e - s for s, e in KEEPS)
ENDCARD_DUR = 3.2
TOTAL = SPEECH_DUR + ENDCARD_DUR

def o(t):
    acc = 0.0
    for s, e in KEEPS:
        if t < s:
            return acc
        if t <= e:
            return acc + (t - s)
        acc += e - s
    return acc

SPAN = (3.50, 97.50)
GAP = (27.7, 33.1)
BR_REGIONS = [
    (26.50, 27.62, "m84_br1_relogio.mp4", 1.0),     # "uma conta reversa" -> relogio ao contrario
    (33.88, 35.60, "m84_br2_chave.mp4", 1.0),       # "venda vale 5 mil" -> chave dourada (valor)
    (37.30, 39.30, "m84_br3_funil.mp4", 1.0),       # "10% de conversao" -> funil de particulas
    (44.60, 46.00, "m84_br4_moedas.mp4", 1.0),      # "500 reais por venda" -> moedas empilhando
    (51.60, 53.80, "m84_br5_aplicar.mp4", 1.0),     # "investimento 2 mil" -> dinheiro aplicado
    (73.60, 76.60, "m84_br6_estancar.mp4", 0.5),    # "reduzir custo de aquisicao" -> estancar desperdicio
    (85.30, 88.20, "m84_br7_foco.mp4", 0.0),        # "historico / clareza" -> lente desfoque->foco
]
# plano aberto: zoom maior e ancorado pro alto (dy<0) p/ enquadrar o rosto
LOOKS = [(1.14, 0, -0.12), (1.46, 0, -0.20), (1.24, 0.10, -0.15),
         (1.55, -0.08, -0.22), (1.18, 0, -0.10), (1.38, 0.10, -0.18)]

def build_timeline():
    tl, cursor, li = [], SPAN[0], 0
    def fill_th(a, b):
        nonlocal li
        t = a
        while t < b - 0.01:
            ce = min(b, t + MAXCELL)
            tl.append((t, ce, "th", LOOKS[li % len(LOOKS)]))
            li += 1
            t = ce
    for (bs, be, f, bin0) in sorted(BR_REGIONS):
        if bs > cursor:
            a, b = cursor, bs
            if a < GAP[0] < b:
                fill_th(a, GAP[0])
                if b > GAP[1]:
                    fill_th(GAP[1], b)
            elif GAP[0] <= a < GAP[1]:
                fill_th(max(a, GAP[1]), b)
            else:
                fill_th(a, b)
        tl.append((bs, be, "br", (f, bin0)))
        cursor = be
    if cursor < SPAN[1]:
        fill_th(cursor, SPAN[1])
    return tl

TIMELINE = build_timeline()
segs = []
for ks, ke in KEEPS:
    for (ss, se, kind, meta) in TIMELINE:
        a, b = max(ks, ss), min(ke, se)
        if b - a < 0.05:
            continue
        if kind == "th":
            segs.append(("th", a, b, meta))
        else:
            f, bin0 = meta
            segs.append(("br", a, b, (f, bin0 + (a - ss))))

# ---------- legendas (numeros = grande) ----------
BEATS = [
 {"lines": [[("uma das maiores", 4.40, 0)], [("DÚVIDAS", 5.10, 1)], [("que você tem", 5.66, 0)]]},
 {"lines": [[("é quanto", 6.22, 0)], [("INVESTIR", 6.56, 1)], [("em anúncios", 7.08, 0)]]},
 {"lines": [[("respondo com", 8.32, 0)], [("MATEMÁTICA", 9.24, 1)], [("simples", 9.76, 0)]]},
 {"lines": [[("você precisa de", 13.08, 0)], [("3 COISAS", 13.84, 1)]]},
 {"lines": [[("1. quanto", 15.68, 0)], [("VALE UMA", 15.94, 1)], [("VENDA?", 16.32, 1)]]},
 {"lines": [[("2. qual sua", 18.04, 0)], [("TAXA DE", 18.24, 1)], [("CONVERSÃO?", 18.76, 1)]]},
 {"lines": [[("3. quantos", 20.24, 0)], [("LEADS", 20.48, 1)], [("você atende", 20.72, 0)], [("sem perder", 22.04, 0), ("QUALIDADE", 22.80, 1)]]},
 {"lines": [[("com isso a gente faz", 23.92, 0)], [("uma", 26.78, 0)], [("CONTA REVERSA", 27.22, 1)]]},
 {"lines": [[("uma venda vale", 33.88, 0)], [("R$ 5 MIL", 34.62, 1)]]},
 {"lines": [[("fecha 1 a cada", 36.42, 0)], [("10 LEADS", 37.48, 1)]]},
 {"lines": [[("10%", 38.14, 1)], [("de conversão", 38.72, 0)]]},
 {"lines": [[("cada lead custa", 40.38, 0)], [("R$ 50", 41.58, 1)]]},
 {"lines": [[("vai precisar de", 43.76, 0)], [("R$ 500", 44.86, 1)], [("por venda", 45.62, 0)]]},
 {"lines": [[("se quiser", 48.32, 0)], [("4 VENDAS", 49.86, 1)], [("por mês", 50.50, 0)]]},
 {"lines": [[("o investimento fica em", 51.68, 0)], [("R$ 2 MIL", 53.24, 1)]]},
 {"lines": [[("é uma conta", 56.98, 0)], [("DE PADEIRO", 57.34, 1)]]},
 {"lines": [[("mas isso", 58.64, 0)], [("VARIA", 60.10, 1)]]},
 {"lines": [[("sua taxa de", 61.42, 0), ("CONVERSÃO", 61.90, 1)], [("VAI MUDAR", 62.58, 1)]]},
 {"lines": [[("o", 63.18, 0), ("CUSTO POR LEAD", 63.40, 1)], [("também muda", 64.04, 0)]]},
 {"lines": [[("são variáveis", 64.58, 0)], [("MÊS A MÊS", 65.52, 1)]]},
 {"lines": [[("entenda o seu", 67.50, 0)], [("CENÁRIO", 68.30, 1)], [("o seu nicho", 69.16, 0)]]},
 {"lines": [[("dá pra", 73.18, 0)], [("REDUZIR", 73.74, 1)], [("o custo do anúncio", 74.38, 0)]]},
 {"lines": [[("reduzir o custo de", 75.82, 0)], [("AQUISIÇÃO", 76.54, 1)]]},
 {"lines": [[("se você tá", 80.16, 0)], [("COMEÇANDO", 80.54, 1)], [("agora, não tem ainda", 82.16, 0)]]},
 {"lines": [[("mas com o", 84.54, 0)], [("HISTÓRICO", 85.48, 1)], [("da conta", 85.70, 0)]]},
 {"lines": [[("você passa a ter", 87.56, 0)], [("CLAREZA", 88.78, 1)]]},
 {"lines": [[("precisa de ajuda", 90.14, 0)], [("com essa", 91.04, 0), ("CONTA?", 91.62, 1)]]},
 {"lines": [[("CHAMA", 96.12, 1)], [("a gente te ajuda", 96.74, 0)]]},
]

TTC = "/System/Library/Fonts/HelveticaNeue.ttc"
SZ_BIG, SZ_SML = 124, 46
GAPX = 16
LEAD = 0.92
X0 = 84
STAG = [0, 46, 18, 60, 30]
MAXW = W - 120
_fc = {}
def font(size, idx):
    k = (size, idx)
    if k not in _fc:
        _fc[k] = ImageFont.truetype(TTC, size, index=idx)
    return _fc[k]
_m = ImageDraw.Draw(Image.new("RGBA", (8, 8)))

def beat_layout(beat):
    L = []
    for li, ln in enumerate(beat["lines"]):
        w, has_big = 0, False
        for txt, t, big in ln:
            f = font(SZ_BIG, 1) if big else font(SZ_SML, 10)
            w += _m.textlength(txt, font=f) + GAPX
            has_big = has_big or big
        w -= GAPX
        sc = min(1.0, MAXW / w) if w > 0 else 1.0
        fb = font(max(16, int(SZ_BIG * sc)), 1)
        fs = font(max(13, int(SZ_SML * sc)), 10)
        line_asc = fb.getmetrics()[0] if has_big else fs.getmetrics()[0]
        L.append((STAG[li % len(STAG)], ln, fb, fs, line_asc))
    total_h = sum(la * LEAD for *_, la in L)
    cur = CY - total_h / 2
    placements = []
    for indent, ln, fb, fs, line_asc in L:
        baseline = cur + line_asc
        x = X0 + indent
        for txt, t, big in ln:
            f = fb if big else fs
            placements.append((txt, f, x, baseline, (txt, t, big)))
            x += _m.textlength(txt, font=f) + GAPX
        cur += line_asc * LEAD
    return placements

def draw_state(beat, n_visible):
    words_flat = sorted([wd for ln in beat["lines"] for wd in ln], key=lambda x: x[1])
    visible = words_flat[:n_visible]
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    for txt, f, x, baseline, tok in beat_layout(beat):
        if tok in visible:
            asc = f.getmetrics()[0]
            col = (255, 255, 255, 255) if tok[2] else (255, 255, 255, 232)
            d.text((x, baseline - asc), txt, font=f, fill=col)
    a = layer.split()[3].filter(ImageFilter.GaussianBlur(9))
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sh.putalpha(a.point(lambda v: int(min(255, v * 1.10))))
    return Image.alpha_composite(sh, layer)

events = []
for bi, beat in enumerate(BEATS):
    bw = sorted([wd for ln in beat["lines"] for wd in ln], key=lambda x: x[1])
    t_end = o(bw[-1][1]) + 1.0
    if bi + 1 < len(BEATS):
        nxt = o(sorted([wd for ln in BEATS[bi+1]["lines"] for wd in ln], key=lambda x: x[1])[0][1])
        t_end = min(t_end, nxt)
    for k, wd in enumerate(bw):
        t0 = o(wd[1])
        t1 = o(bw[k+1][1]) if k + 1 < len(bw) else t_end
        if t1 > t0 + 0.01:
            events.append((t0, t1, bi, k + 1))

Image.new("RGBA", (W, H), (0, 0, 0, 0)).save(f"{FRAMES}/blank.png")
cl = ["ffconcat version 1.0"]
cursor, n = 0.0, 0
for (t0, t1, bi, nv) in events:
    if t0 > cursor + 0.01:
        cl += ["file 'blank.png'", f"duration {t0 - cursor:.3f}"]
    fn = f"s{n:04d}.png"
    draw_state(BEATS[bi], nv).save(f"{FRAMES}/{fn}")
    cl += [f"file '{fn}'", f"duration {t1 - t0:.3f}"]
    cursor = t1
    n += 1
if TOTAL > cursor:
    cl += ["file 'blank.png'", f"duration {TOTAL - cursor:.3f}"]
cl += ["file 'blank.png'"]
open(f"{FRAMES}/captions.txt", "w").write("\n".join(cl))

# ---------- end card ----------
ec = Image.new("RGB", (W, H), (12, 10, 10))
ed = ImageDraw.Draw(ec)
f_card = ImageFont.truetype(TTC, 150, index=9)
f_sub = ImageFont.truetype("/System/Library/Fonts/Supplemental/SnellRoundhand.ttc", 80)
RED = (200, 30, 30)
y = 770
for ltxt in ["FAÇA", "A CONTA"]:
    bb = ed.textbbox((0, 0), ltxt, font=f_card)
    ed.text(((W - (bb[2]-bb[0])) // 2 - bb[0], y), ltxt, font=f_card, fill=RED)
    y += (bb[3]-bb[1]) + 18
sub = "a gente te ajuda com os números"
bb = ed.textbbox((0, 0), sub, font=f_sub)
ed.text(((W - (bb[2]-bb[0])) // 2 - bb[0], y + 30), sub, font=f_sub, fill=(245, 245, 245))
ec.save(f"{WORK}/endcard.png")

n_th = sum(1 for s in segs if s[0] == "th")
n_br = sum(1 for s in segs if s[0] == "br")
print(f"{n} estados legenda | {len(segs)} segmentos ({n_th} th + {n_br} br) | fala {SPEECH_DUR:.1f}s | total {TOTAL:.1f}s")

# ---------- base ----------
broll_files = []
for s in segs:
    if s[0] == "br" and s[3][0] not in broll_files:
        broll_files.append(s[3][0])
inputs = ["-i", SRC]
for b in broll_files:
    inputs += ["-i", f"{BROLL}/{b}"]
inputs += ["-loop", "1", "-t", f"{ENDCARD_DUR}", "-i", f"{WORK}/endcard.png"]
idx_end = 1 + len(broll_files)

fc, vlabels = [], []
for i, s in enumerate(segs):
    lab = f"v{i}"
    if s[0] == "th":
        _, a, b, (z, dx, dy) = s
        if z > 1.0:
            cx = f"(iw-iw/{z})*{0.5 + dx:.3f}"
            cy = f"(ih-ih/{z})*{0.5 + dy:.3f}"
            crop = f"crop=iw/{z}:ih/{z}:{cx}:{cy},"
        else:
            crop = ""
        fc.append(f"[0:v]trim=start={a:.3f}:end={b:.3f},setpts=PTS-STARTPTS,{crop}"
                  f"scale={W}:{H},fps={FPS},setsar=1,format=yuv420p[{lab}]")
    else:
        _, a, b, (fname, bt) = s
        bi = 1 + broll_files.index(fname)
        fc.append(f"[{bi}:v]trim=start={bt:.3f}:end={bt + (b - a):.3f},setpts=PTS-STARTPTS,"
                  f"scale=-2:{H},crop={W}:{H},fps={FPS},setsar=1,"
                  f"eq=contrast=1.05:saturation=0.92,format=yuv420p[{lab}]")
    vlabels.append(f"[{lab}]")
fc.append(f"[{idx_end}:v]scale={W}:{H},fps={FPS},setsar=1,format=yuv420p[vend]")
vlabels.append("[vend]")
fc.append("".join(vlabels) + f"concat=n={len(vlabels)}:v=1:a=0[vout]")

alabels = []
for i, (s, e) in enumerate(KEEPS):
    fc.append(f"[0:a]atrim=start={s:.3f}:end={e:.3f},asetpts=PTS-STARTPTS[a{i}]")
    alabels.append(f"[a{i}]")
fc.append(f"aevalsrc=0:d={ENDCARD_DUR}:s=48000[asil]")
alabels.append("[asil]")
fc.append("".join(alabels) + f"concat=n={len(alabels)}:v=0:a=1,"
          f"afade=t=out:st={SPEECH_DUR - 0.2:.2f}:d={ENDCARD_DUR + 0.2:.2f}[aout]")

subprocess.run(["ffmpeg", "-y", "-v", "error"] + inputs +
    ["-filter_complex", ";".join(fc), "-map", "[vout]", "-map", "[aout]",
     "-c:v", "libx264", "-preset", "fast", "-crf", "19",
     "-c:a", "aac", "-b:a", "160k", f"{WORK}/base.mp4"], check=True)
print("base ok, aplicando legendas...")

subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", f"{WORK}/base.mp4",
    "-f", "concat", "-safe", "0", "-i", f"{FRAMES}/captions.txt",
    "-filter_complex", f"[1:v]format=rgba,fps={FPS}[cap];[0:v][cap]overlay=0:0:shortest=1[v]",
    "-map", "[v]", "-map", "0:a", "-c:v", "libx264", "-preset", "fast", "-crf", "19",
    "-c:a", "copy", OUT], check=True)
print(f"OK -> {OUT}")
