#!/usr/bin/env python3
"""
MVI_0082 -> Reel estilo C — v3.
Mudancas vs v2:
- Acao a cada <=2.8s: trechos de talking head subdivididos em celulas, cada uma
  com um "punch" de zoom/enquadramento diferente (jump-cut). B-roll mantido nos pontos tematicos.
- Legenda no estilo da referencia: alinhada a esquerda, escalonada/empilhada,
  palavra-chave GRANDE + conectores pequenos, no terco superior (sobre a testa).
"""
import os, json, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HOME = os.path.expanduser("~")
SRC = f"{HOME}/Downloads/pasta sem título 2/Brutos 2/MVI_0082.MP4"
BROLL = f"marketing/video/kit/_broll"
WORK = f"marketing/video/kit/mvi0082_estiloC"
FRAMES = f"{WORK}/frames_v3"
OUT = f"marketing/video/kit/output/MVI_0082_estiloC_v3.mp4"
W, H, FPS = 1080, 1920, 30
MAXCELL = 2.8
os.makedirs(FRAMES, exist_ok=True)

# ---------- keep-ranges (fala) e mapeamento src -> out ----------
words = [w for w in json.load(open("/tmp/mvi82/transcript_medium.json"))["words"]
         if not (60.9 < w["s"] < 64.6)]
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

# ---------- timeline de shots em tempo SRC ----------
SPAN = (3.90, 96.10)
GAP = (60.9, 64.6)  # frase engasgada, fora
BR_REGIONS = [  # (src_in, src_out, arquivo, broll_inpoint)
    (10.30, 13.50, "social_media_scrolling_6756650.mp4", 2.0),
    (13.50, 15.90, "person_phone_7277928.mp4", 5.0),
    (32.50, 36.20, "social_media_feed_4199353.mp4", 1.0),
    (36.20, 39.00, "whatsapp_typing_649791.mp4", 1.0),
    (39.00, 42.60, "vendedor_phone_6542032.mp4", 2.0),
    (64.60, 68.80, "typing_laptop_5495784.mp4", 2.0),
    (82.30, 83.70, "whatsapp_typing_649791.mp4", 7.0),
    (83.70, 85.70, "callcenter_7543835.mp4", 0.5),
    (85.70, 88.90, "tenso_celular_6309750.mp4", 3.0),
]
# "looks" de punch p/ talking head (zoom, dx, dy) — dx/dy fracao do espaco livre.
# Alternancia forte aberto<->fechado p/ o corte ficar evidente (jump-cut dinamico).
LOOKS = [(1.00, 0, 0), (1.30, 0, -0.05), (1.12, 0.16, 0.02),
         (1.36, -0.12, -0.06), (1.06, 0, 0), (1.24, 0.12, 0.04)]

# constroi timeline contigua de shots
def build_timeline():
    tl = []
    cursor = SPAN[0]
    brs = sorted(BR_REGIONS)
    look_i = 0
    def fill_th(a, b):
        nonlocal look_i
        t = a
        while t < b - 0.01:
            ce = min(b, t + MAXCELL)
            tl.append((t, ce, "th", LOOKS[look_i % len(LOOKS)]))
            look_i += 1
            t = ce
    for (bs, be, f, bin0) in brs:
        if bs > cursor:
            # respeita o gap descartado
            seg_a, seg_b = cursor, bs
            if seg_a < GAP[0] < seg_b:
                fill_th(seg_a, GAP[0]); fill_th(GAP[1], seg_b) if seg_b > GAP[1] else None
            elif GAP[0] <= seg_a < GAP[1]:
                fill_th(max(seg_a, GAP[1]), seg_b)
            else:
                fill_th(seg_a, seg_b)
        tl.append((bs, be, "br", (f, bin0)))
        cursor = be
    if cursor < SPAN[1]:
        fill_th(cursor, SPAN[1])
    return tl

TIMELINE = build_timeline()

# intersecta com KEEPS p/ remover silencio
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

# ---------- legendas (texto/timing iguais; weight 1=grande, 0=pequeno) ----------
BEATS = [
 {"lines": [[("não tem como", 4.32, 0)], [("não falar de", 5.0, 0), ("IA", 5.80, 1)]]},
 {"lines": [[("é tanto", 7.46, 0)], [("GURU", 7.78, 1), ("aparecendo", 8.04, 0)], [("INCOMODANDO", 8.90, 1)]]},
 {"lines": [[("o cara olha", 10.64, 0)], [("PRA TODO", 10.90, 1)], [("LADO", 11.16, 1)]]},
 {"lines": [[("vê gente falando", 11.76, 0)], [("de", 12.3, 0), ("IA", 12.48, 1)], [("de", 13.00, 0), ("AUTOMAÇÃO", 13.06, 1)]]},
 {"lines": [[("tudo que tá", 14.10, 0)], [("na", 14.56, 0), ("MODA", 14.74, 1)]]},
 {"lines": [[("e aí bate", 16.12, 0)], [("aquela", 16.4, 0)], [("SENSAÇÃO", 16.66, 1)]]},
 {"lines": [[("de que você", 17.18, 0)], [("precisa", 17.64, 0)], [("CORRER ATRÁS", 17.86, 1)]]},
 {"lines": [[("senão você vai", 18.58, 0)], [("FICAR PRA", 19.20, 1)], [("TRÁS", 19.76, 1)]]},
 {"lines": [[("de todo mundo", 20.10, 0)], [("de todas as", 20.48, 0)], [("EMPRESAS", 21.00, 1)]]},
 {"lines": [[("que aplicam", 21.18, 0)], [("isso no", 21.8, 0), ("MERCADO", 22.14, 1)]]},
 {"lines": [[("uma coisa que", 23.42, 0)], [("eu tenho", 23.98, 0)], [("PERCEBIDO", 24.20, 1)]]},
 {"lines": [[("é que a", 25.86, 0)], [("TECNOLOGIA", 26.56, 1)], [("sim", 26.98, 0), ("EVOLUIU", 27.34, 1)]]},
 {"lines": [[("mas a", 28.00, 0)], [("VELOCIDADE", 28.46, 1)], [("das coisas", 28.98, 0)]]},
 {"lines": [[("evoluiu", 30.00, 0)], [("MAIS AINDA", 30.48, 1)]]},
 {"lines": [[("hoje a gente", 32.10, 0)], [("consegue", 32.52, 0)], [("TESTAR", 33.10, 1)]]},
 {"lines": [[("DEZENAS", 33.84, 1)], [("de criativos", 34.36, 0)], [("em uma", 35.06, 0), ("SEMANA", 35.54, 1)]]},
 {"lines": [[("ou qualificar", 35.84, 0)], [("um", 37.14, 0), ("LEAD", 37.36, 1)]]},
 {"lines": [[("em alguns", 37.52, 0)], [("SEGUNDOS", 38.00, 1)], [("no", 38.40, 0), ("WHATSAPP", 38.56, 1)]]},
 {"lines": [[("antes tomava", 39.12, 0)], [("O DIA", 40.80, 1)], [("INTEIRO", 41.34, 1)], [("de um vendedor", 41.64, 0)]]},
 {"lines": [[("mas o", 44.24, 0)], [("BÁSICO BEM", 44.78, 1)], [("FEITO", 45.42, 1)]]},
 {"lines": [[("continua dando", 46.06, 0)], [("RESULTADO", 46.94, 1)]]},
 {"lines": [[("o", 48.68, 0), ("CRIATIVO", 49.02, 1)], [("que roda em", 49.42, 0)], [("ANÚNCIO", 51.06, 1)]]},
 {"lines": [[("é o que mais", 51.80, 0)], [("PESA", 53.56, 1)], [("na", 53.92, 0), ("AQUISIÇÃO", 54.08, 1)]]},
 {"lines": [[("uma", 55.26, 0), ("OFERTA", 55.58, 1)], [("CLARA", 55.7, 1)], [("uma oferta", 56.48, 0), ("BOA", 56.84, 1)]]},
 {"lines": [[("continua", 57.32, 0)], [("VENDENDO", 57.68, 1)], [("MAIS", 58.16, 1)]]},
 {"lines": [[("que uma oferta", 58.48, 0)], [("CONFUSA", 59.20, 1)], [("feita numa", 59.62, 0), ("IA", 60.44, 1)]]},
 {"lines": [[("ter um", 65.00, 0)], [("PROCESSO", 65.50, 1)], [("COMERCIAL", 65.78, 1)]]},
 {"lines": [[("ajuda a", 66.32, 0)], [("NÃO PERDER", 67.82, 1)], [("LEAD", 68.22, 1)]]},
 {"lines": [[("o mais normal", 69.60, 0)], [("é o cara que", 70.4, 0)], [("quer colocar", 71.12, 0)]]},
 {"lines": [[("AGENTE DE IA", 71.64, 1)], [("pra fazer", 72.70, 0), ("TUDO", 73.08, 1)]]},
 {"lines": [[("sem", 74.16, 0)], [("ARRUMAR", 74.38, 1)], [("A CASA", 74.74, 1)]]},
 {"lines": [[("IA é sim um", 75.70, 0)], [("POTENCIA-", 76.28, 1)], [("LIZADOR", 76.6, 1)]]},
 {"lines": [[("na maioria", 77.08, 0)], [("das vezes pega", 78.24, 0)], [("o", 78.84, 0), ("PROBLEMA", 79.10, 1)]]},
 {"lines": [[("e faz", 80.16, 0)], [("ESCALAR", 80.42, 1)], [("MAIS RÁPIDO", 80.96, 1)]]},
 {"lines": [[("LEAD RUIM", 82.34, 1)], [("entra", 82.78, 0)], [("MAIS RÁPIDO", 82.98, 1)]]},
 {"lines": [[("ATENDIMENTO", 83.76, 1)], [("RUIM acontece", 84.24, 0)], [("MAIS RÁPIDO", 84.92, 1)]]},
 {"lines": [[("FOLLOW-UP", 85.80, 1)], [("que não existe", 86.26, 0)], [("vai continuar", 87.06, 0)], [("SEM EXISTIR", 87.86, 1)]]},
 {"lines": [[("então fica", 89.64, 0)], [("a", 90.32, 0), ("DÚVIDA", 90.44, 1)]]},
 {"lines": [[("será que a IA", 91.36, 0)], [("tá", 92.44, 0), ("AJUDANDO", 92.70, 1)]]},
 {"lines": [[("ou tá", 93.56, 0)], [("ATRAPALHANDO", 94.04, 1)]]},
]

TTC = "/System/Library/Fonts/HelveticaNeue.ttc"
SZ_BIG, SZ_SML = 100, 44
GAPX = 16
LEAD = 0.92
X0 = 84
STAG = [0, 46, 18, 60, 30]
MAXW = W - 120
CY = 410
_fc = {}
def font(size, idx):
    k = (size, idx)
    if k not in _fc:
        _fc[k] = ImageFont.truetype(TTC, size, index=idx)
    return _fc[k]
_m = ImageDraw.Draw(Image.new("RGBA", (8, 8)))

def beat_layout(beat):
    """placements estaveis (calculados com todos os tokens)."""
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
    a = layer.split()[3].filter(ImageFilter.GaussianBlur(7))
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sh.putalpha(a.point(lambda v: int(v * 0.85)))
    out = Image.alpha_composite(sh, layer)
    return out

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

blank = Image.new("RGBA", (W, H), (0, 0, 0, 0))
blank.save(f"{FRAMES}/blank.png")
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
                  f"eq=contrast=1.05:saturation=0.88,format=yuv420p[{lab}]")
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
     "-c:a", "aac", "-b:a", "160k", f"{WORK}/base_v3.mp4"], check=True)
print("base ok, aplicando legendas...")

subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", f"{WORK}/base_v3.mp4",
    "-f", "concat", "-safe", "0", "-i", f"{FRAMES}/captions.txt",
    "-filter_complex", f"[1:v]format=rgba,fps={FPS}[cap];[0:v][cap]overlay=0:0:shortest=1[v]",
    "-map", "[v]", "-map", "0:a", "-c:v", "libx264", "-preset", "fast", "-crf", "19",
    "-c:a", "copy", OUT], check=True)
print(f"OK -> {OUT}")
