"""Kit canônico de montagem de Reels com fala (video/reels/PADRAO_REELS.md).

Nasceu nos Reels da Captação 03 do Crematório Pet (R04 v9, R05 v8, outubro de
2026), os primeiros aprovados depois de 30 rodadas de ajuste. O desenho:

- corte, rotação, HLG->bt709 e correção de cor no ffmpeg (`prep`);
- legenda contínua, assinatura e encerramento no HyperFrames (`write_html`),
  render com `--workers 1` (no Mac multi-worker grava cada frame em disco);
- tempo da legenda pelos offsets do whisper-cli no trecho JÁ cortado, com
  "snap" nos ataques reais de fala (o whisper erra depois de silêncio).

Nada aqui é de um cliente só: fonte, logo, cores, arroba e assinatura vêm de
`spec["marca"]` (ver `MARCA_PADRAO`). Área temporária: env `REEL_TMP`.
"""
import os, re, json, subprocess, shutil, unicodedata, difflib, wave, glob, tempfile, pathlib
import numpy as np

AQUI = pathlib.Path(__file__).resolve().parent
TMP = os.environ.get("REEL_TMP") or str(pathlib.Path.home() / "agents" / "video" / "_temp" / "reels")
os.makedirs(TMP, exist_ok=True)


def _gsap():
    achados = sorted(glob.glob(os.path.expanduser(
        "~/.claude/plugins/cache/hyperframes/hyperframes/*/skills/talking-head-recut/assets/vendor/gsap.min.js")))
    return achados[-1] if achados else None


GSAP = _gsap()
GRADE = "colorchannelmixer=rr=1.0:gg=0.97:bb=0.945,curves=m='0/0 0.12/0.085 0.5/0.50 0.80/0.85 1/1',eq=saturation=1.12"
TAG = "scale=out_range=tv,setparams=colorspace=bt709:color_primaries=bt709:color_trc=bt709:range=tv"
ENC = ("-c:v libx264 -crf 17 -preset medium -g 30 -keyint_min 30 -pix_fmt yuv420p -colorspace bt709 "
       "-color_primaries bt709 -color_trc bt709 -color_range tv -r 30 -an -movflags +faststart")
HLG = (AQUI / "hlg.vf").read_text().strip()
WHISPER = os.path.expanduser("~/.cache/whisper/ggml-small.bin")
FPS = 30

# Marca do cliente. Tudo que aparece na tela e não é a fala sai daqui; nada fica
# cravado num cliente. `fonte` é o .ttf da marca (ver clientes/<slug>/marca.md).
MARCA_PADRAO = dict(
    fonte=None,              # caminho do .ttf/.otf (obrigatório)
    familia="Marca",         # nome da família no CSS
    logo=None,               # PNG do encerramento (opcional; sem ele, só a arroba)
    cor_fim="#000000",       # fundo do encerramento
    arroba="",               # @perfil no encerramento
    assinatura_nome="",      # lower-third: nome de quem fala
    assinatura_sub="",       # lower-third: empresa/cargo
    cor_assinatura="#ffffff",
)


def marca_do_spec(spec):
    m = {**MARCA_PADRAO, **(spec.get("marca") or {})}
    if not m["fonte"] or not os.path.exists(m["fonte"]):
        raise RuntimeError("spec['marca']['fonte'] precisa apontar para a fonte da marca do cliente")
    return m


def sh(cmd):
    r = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    if r.returncode:
        raise RuntimeError(cmd[:200] + "\n" + r.stderr[-1500:])
    return r.stdout


def fr(d):
    return round(d * FPS) / FPS


def vf_for(src, extra=""):
    """cadeia de video: rotacao (camera), HLG->bt709 (iPhone), escala, grade"""
    if src.upper().startswith("DJI"):
        return f"scale=1080:1920:flags=lanczos,format=yuv420p,{extra}{GRADE.replace('saturation=1.12','saturation=1.0')},{TAG}"
    if src.upper().startswith("MVI"):
        pre = "transpose=2,scale=1080:1920,"
    else:
        pre = HLG + ",scale=1080:1920:out_color_matrix=bt709,format=yuv420p,"
        return f"{pre}{extra}{GRADE.replace('saturation=1.12','saturation=0.9')},{TAG}"
    return f"{pre}{extra}{GRADE},{TAG}"


def cut_video(dl, src, ss, dur, out, extra="", dl_drone=None):
    """Corta e trata um trecho. `dl_drone`: pasta do drone, quando ele vem de outro lugar."""
    if src.upper().startswith("DJI") and dl_drone:
        dl = dl_drone
    sh(f'ffmpeg -y -loglevel error -ss {ss:.3f} -t {dur:.3f} -i "{dl}/{src}" -vf "{vf_for(src, extra)}" {ENC} "{out}"')


def cut_audio(dl, src, ss, dur, out, gain_db=0.0):
    f = f"afade=in:d=0.02,afade=out:st={dur-0.02:.3f}:d=0.02"
    if gain_db:
        f = f"volume={gain_db}dB," + f
    sh(f'ffmpeg -y -loglevel error -ss {ss:.3f} -t {dur:.3f} -i "{dl}/{src}" -vn -af "{f}" -ar 48000 -ac 1 "{out}"')


def lufs(path):
    r = subprocess.run(f'ffmpeg -hide_banner -i "{path}" -af ebur128=framelog=quiet -f null - 2>&1 | grep -A1 "Integrated" | head -3',
                       shell=True, capture_output=True, text=True).stdout
    m = re.search(r"I:\s*(-?[\d.]+)\s*LUFS", r)
    return float(m.group(1)) if m else None


# ---------- alinhamento de legenda ----------
def norm(w):
    w = unicodedata.normalize("NFD", w.lower())
    return re.sub(r"[^a-z0-9]", "", "".join(c for c in w if not unicodedata.combining(c)))


def whisper_words(wav16):
    base = wav16[:-4]
    sh(f'whisper-cli -m {WHISPER} -l pt -ojf -of "{base}" -f "{wav16}"')
    j = json.load(open(base + ".json"))
    W = []
    for s in j["transcription"]:
        for t in s["tokens"]:
            x = t["text"]
            if x.startswith("[_") or x.startswith("<|"):
                continue
            if x.startswith(" ") or not W:
                W.append([x.strip(), t["offsets"]["from"] / 1000, t["offsets"]["to"] / 1000])
            else:
                W[-1][0] += x
                W[-1][2] = t["offsets"]["to"] / 1000
    return [w for w in W if norm(w[0])]


def align(mine, W):
    """mine: lista de palavras do texto certo. W: palavras do whisper. devolve inicio de cada palavra (s) e fim."""
    a = [norm(x) for x in mine]
    b = [norm(w[0]) for w in W]
    n, m = len(a), len(b)
    sc = np.zeros((n + 1, m + 1))
    gap = -0.6
    sc[:, 0] = np.arange(n + 1) * gap
    sc[0, :] = np.arange(m + 1) * gap
    bt = np.zeros((n + 1, m + 1), dtype=int)

    def sim(x, y):
        if x == y:
            return 1.0
        r = difflib.SequenceMatcher(None, x, y).ratio()
        return 0.6 if r >= 0.62 else -1.0
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            d = sc[i - 1, j - 1] + sim(a[i - 1], b[j - 1])
            u = sc[i - 1, j] + gap
            l = sc[i, j - 1] + gap
            sc[i, j] = max(d, u, l)
            bt[i, j] = [d, u, l].index(sc[i, j])
    i, j = n, m
    st = [None] * n
    en = [None] * n
    while i > 0 and j > 0:
        k = bt[i, j]
        if k == 0:
            if sim(a[i - 1], b[j - 1]) > 0:
                st[i - 1] = W[j - 1][1]
                en[i - 1] = W[j - 1][2]
            i -= 1
            j -= 1
        elif k == 1:
            i -= 1
        else:
            j -= 1
    # interpola
    known = [k for k in range(n) if st[k] is not None]
    if not known:
        raise RuntimeError("nada alinhou")
    for k in range(n):
        if st[k] is None:
            lo = max([x for x in known if x < k], default=None)
            hi = min([x for x in known if x > k], default=None)
            if lo is None:
                st[k] = st[hi] - 0.25 * (hi - k)
            elif hi is None:
                st[k] = en[lo] + 0.25 * (k - lo - 1) + 0.05
            else:
                st[k] = st[lo] + (st[hi] - st[lo]) * (k - lo) / (hi - lo)
    return st, sum(1 for x in a if x), len(known)


def onsets(wav, mingap=0.25, off=9.0, minlen=0.15):
    w = wave.open(wav)
    x = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(float) / 32768
    h = int(w.getframerate() / 100)
    m = len(x) // h
    e = 20 * np.log10(np.sqrt((x[:m * h].reshape(m, h) ** 2).mean(1)) + 1e-7)
    th = np.percentile(e, 10) + off
    v = e > th
    iv, st = [], None
    for i, f in enumerate(v):
        if f and st is None:
            st = i
        if not f and st is not None:
            iv.append([st / 100, i / 100]); st = None
    if st is not None:
        iv.append([st / 100, m / 100])
    mg = []
    for a, b in iv:
        if mg and a - mg[-1][1] < mingap:
            mg[-1][1] = b
        else:
            mg.append([a, b])
    return [a for a, b in mg if b - a >= minlen]


# ---------- HTML ----------
def chunk_html(text, idx):
    """'PRE|ENFASE' -> pre pequeno + palavra grande (id em{idx})"""
    if "|" in text:
        pre, em = text.split("|", 1)
        return (f'<span class="pre">{pre}</span>' if pre.strip() else "") + f'<span class="em" id="em{idx}">{em}</span>', True
    return text, False


def write_html(spec, pub, timing):
    """timing: dict com caps=[(inicio, fim, html, em?)], total, speech_end, base_dur, zooms, apoios"""
    caps = timing["caps"]
    cap_html = "".join(f'<div class="cap" id="cap{i}">{c[2]}</div>' for i, c in enumerate(caps))
    capj = json.dumps([(round(c[0], 3), round(c[1], 3)) for c in caps])
    ems = json.dumps([[f"#em{i}", round(c[0] + 0.0, 3)] for i, c in enumerate(caps) if c[3]])
    ap = timing["apoios"]
    ap_html = "".join(
        f'<div class="zoom" id="za{i}"><video id="va{i}" src="media/ap{i}.mp4" muted playsinline data-start="{a["at"]}" data-duration="{a["dur"]}" data-track-index="2"></video></div>'
        for i, a in enumerate(ap))
    apj = json.dumps([[f"a{i}", a["at"], a["dur"], 1 if a.get("out", True) else 0, a.get("zoom", 1.06)] for i, a in enumerate(ap)])
    zj = json.dumps(timing["zooms"])
    XF = spec.get("xf", 0.22)
    lt = spec.get("lt")  # (t0, t1) assinatura
    lt_html = ""
    lt_js = ""
    marca = marca_do_spec(spec)
    if lt and marca["assinatura_nome"]:
        lt_html = f'<div id="ltw" class="clip" data-start="0" data-duration="{lt[1]+0.1:.2f}" data-track-index="6"><div id="lt"><div class="n" id="ltn">{marca["assinatura_nome"]}</div><div class="l" id="ltl"></div><div class="s" id="lts">{marca["assinatura_sub"]}</div></div></div>'
        t0, t1 = lt
        lt_js = f""" tl.fromTo('#ltw',{{opacity:0}},{{opacity:1,duration:.3,ease:'power2.out'}},{t0});
 tl.fromTo('#ltn',{{opacity:0,x:-30}},{{opacity:1,x:0,duration:.45,ease:'power2.out'}},{t0+0.05});
 tl.fromTo('#ltl',{{width:0}},{{width:300,duration:.5,ease:'power2.out'}},{t0+0.25});
 tl.fromTo('#lts',{{opacity:0,x:-30}},{{opacity:1,x:0,duration:.45,ease:'power2.out'}},{t0+0.45});
 tl.to('#ltw',{{opacity:0,duration:.35,ease:'power2.in'}},{t1-0.35});
"""
    marca = marca_do_spec(spec)
    ltcolor = spec.get("lt_color", marca["cor_assinatura"])
    fam = marca["familia"]
    fonte_arq = os.path.basename(marca["fonte"])
    cor_fim = marca["cor_fim"]
    arroba = marca["arroba"]
    logo_html = '<img src="media/logo.png" id="endlogo">' if marca.get("logo") else ""
    extra_html = spec.get("extra_html", "")
    extra_css = spec.get("extra_css", "")
    extra_js = spec.get("extra_js", "")
    end_t = timing["end_start"]
    total = timing["total"]
    cid = spec["cid"]
    html = f'''<!doctype html>
<html lang="pt-BR"><head><meta charset="utf-8">
<style>
@font-face{{font-family:"{fam}";src:url("fonts/{fonte_arq}");font-weight:100 900;font-display:block}}
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{width:100%;height:100%;background:#000;overflow:hidden}}
#root{{position:relative;width:100%;height:100%;overflow:hidden;background:#000}}
.zoom{{position:absolute;left:0;top:0;width:1080px;height:1920px;overflow:hidden}}
.zoom video{{position:absolute;left:0;top:0;width:1080px;height:1920px;object-fit:cover}}
#capwrap{{position:absolute;left:70px;width:940px;top:1290px;height:230px}}
.cap{{position:absolute;left:0;top:0;width:940px;height:230px;display:none;align-items:center;justify-content:center;text-align:center;font-family:"{fam}",sans-serif;font-weight:600;font-size:60px;line-height:1.22;letter-spacing:.01em;color:#fff;text-shadow:0 2px 2px rgba(0,0,0,.7),0 4px 18px rgba(0,0,0,.75),0 0 4px rgba(0,0,0,.8)}}
#ltw{{position:absolute;left:70px;top:130px;width:760px;height:120px}}
.cap .pre{{display:block;width:100%;font-size:52px;line-height:1.1;margin-bottom:4px}}
.cap .em{{display:block;width:100%;font-weight:800;font-size:112px;line-height:1.0;opacity:.28}}
#lt{{width:max-content}}
#lt .n{{font-family:"{fam}",sans-serif;font-weight:600;font-size:34px;letter-spacing:.16em;color:{ltcolor};white-space:nowrap}}
#lt .l{{width:0;height:2px;background:{ltcolor};margin:10px 0 8px;opacity:.7}}
#lt .s{{font-family:"{fam}",sans-serif;font-weight:400;font-size:26px;letter-spacing:.05em;color:{ltcolor};white-space:nowrap}}
#endw{{position:absolute;left:0;top:0;width:1080px;height:1920px}}
#end{{position:absolute;left:0;top:0;width:1080px;height:1920px;background:{cor_fim};opacity:0}}
#end img{{position:absolute;left:110px;top:480px;width:860px;height:862px}}
#end .h{{position:absolute;left:0;width:1080px;top:1420px;text-align:center;font-family:"{fam}",sans-serif;font-weight:500;font-size:36px;letter-spacing:.12em;color:#fff;opacity:0}}
{extra_css}
</style></head><body>
<div id="root" data-composition-id="{cid}" data-start="0" data-duration="{total:.2f}" data-fps="30" data-width="1080" data-height="1920">
<audio id="voz" src="media/voice.wav" data-start="0" data-duration="{timing['voice_dur']:.2f}" data-track-index="0" data-volume="1"></audio>
<div class="zoom" id="zth"><video id="vth" src="media/th.mp4" muted playsinline data-start="0" data-duration="{timing['base_dur']:.3f}" data-track-index="1"></video></div>
{ap_html}
{extra_html}
{lt_html}
<div id="capwrap" class="clip" data-start="0" data-duration="{timing['speech_end']:.2f}" data-track-index="8">{cap_html}</div>
<div id="endw"><div id="end">{logo_html}<div class="h" id="endh">{arroba}</div></div></div>
<script src="vendor/gsap.min.js"></script>
<script>
(function(){{
 const tl=gsap.timeline({{paused:true}});
 const caps={capj};
 caps.forEach((c,i)=>{{
  const el='#cap'+i;
  tl.set(el,{{display:'flex'}},c[0]);
  tl.set(el,{{display:'none'}},c[1]);
 }});
 const zs={zj};
 zs.forEach(z=>{{
  tl.set('#zth',{{transformOrigin:z[4]}},z[0]);
  tl.fromTo('#zth',{{scale:z[2]}},{{scale:z[3],duration:z[1]-z[0],ease:'none',immediateRender:false}},z[0]);
 }});
 const cas={apj};
 cas.forEach(c=>{{const z='#z'+c[0];
  if(c[1]<0.05) tl.set(z,{{opacity:1}},0); else tl.fromTo(z,{{opacity:0}},{{opacity:1,duration:{XF},ease:'power1.inOut'}},c[1]);
  tl.fromTo(z+' video',{{scale:1.0}},{{scale:c[4],duration:c[2],ease:'none',immediateRender:false}},c[1]);
  if(c[3]) tl.to(z,{{opacity:0,duration:{XF},ease:'power1.inOut'}},c[1]+c[2]-{XF});
 }});
{lt_js}
 const ems={ems};
 ems.forEach(k=>{{
  tl.fromTo(k[0],{{opacity:.28,scale:.92,filter:'blur(7px)'}},{{opacity:1,scale:1,filter:'blur(0px)',duration:.55,ease:'power2.out'}},k[1]);
 }});
{extra_js}
 tl.fromTo('#end',{{opacity:0}},{{opacity:1,duration:.45,ease:'power1.inOut'}},{end_t:.2f});
 if(document.querySelector('#endlogo')) tl.fromTo('#endlogo',{{scale:.95}},{{scale:1,duration:3,ease:'power1.out'}},{end_t:.2f});
 tl.fromTo('#endh',{{opacity:0}},{{opacity:1,duration:.6}},{end_t+0.85:.2f});
 window.__timelines=window.__timelines||{{}};
 window.__timelines['{cid}']=tl;
}})();
</script></div></body></html>'''
    open(pub + "/index.html", "w").write(html)


def setup_pub(pub, marca):
    os.makedirs(pub + "/media", exist_ok=True)
    os.makedirs(pub + "/fonts", exist_ok=True)
    os.makedirs(pub + "/vendor", exist_ok=True)
    shutil.copy(marca["fonte"], pub + "/fonts/" + os.path.basename(marca["fonte"]))
    if not GSAP:
        raise RuntimeError("gsap do HyperFrames não achado: instale o plugin hyperframes")
    shutil.copy(GSAP, pub + "/vendor/gsap.min.js")
    if marca.get("logo"):
        from PIL import Image
        im = Image.open(marca["logo"]).convert("RGBA")
        im.thumbnail((860, 862), Image.LANCZOS)
        im.save(pub + "/media/logo.png")


def build(spec, root, dl, redo_media=True, dl_drone=None):
    """spec:
      cid, name
      segs: [{src, ss, dur, zoom:(a,b,origin)}]   trechos da fala (base)
      lines: [{seg, chunks:[str,...]}]            legenda (texto certo; 'PRE|ENFASE' para enfase)
      apoios: [{src, ss, dur, at, out, zoom}]
      lt: (t0,t1) assinatura ; end_pad
    """
    pub = root + "/pub"
    setup_pub(pub, marca_do_spec(spec))
    M = pub + "/media"
    tmp = root + "/tmp"
    os.makedirs(tmp, exist_ok=True)
    # --- base
    out_t = 0.0
    segs = spec["segs"]
    vlist, alist = [], []
    for i, sg in enumerate(segs):
        sg["dur"] = fr(sg["dur"])
        sg["out0"] = out_t
        if redo_media:
            if not spec.get("black_base"):
                cut_video(dl, sg["src"], sg["ss"], sg["dur"], f"{tmp}/v{i}.mp4", sg.get("vf", ""), dl_drone)
            cut_audio(dl, sg["src"], sg["ss"], sg["dur"], f"{tmp}/a{i}.wav", sg.get("gain", 0.0))
        vlist.append(f"file '{tmp}/v{i}.mp4'")
        alist.append(f"file '{tmp}/a{i}.wav'")
        out_t += sg["dur"]
    base_dur = out_t
    if redo_media:
        open(tmp + "/v.txt", "w").write("\n".join(vlist))
        open(tmp + "/a.txt", "w").write("\n".join(alist))
        if spec.get("black_base"):
            sh(f'ffmpeg -y -loglevel error -f lavfi -i color=c=black:s=1080x1920:r=30 -t {base_dur:.3f} {ENC} "{M}/th.mp4"')
        else:
            sh(f'ffmpeg -y -loglevel error -f concat -safe 0 -i {tmp}/v.txt -c copy "{M}/th.mp4"')
        sh(f'ffmpeg -y -loglevel error -f concat -safe 0 -i {tmp}/a.txt -c copy "{tmp}/voice_raw.wav"')
        L = lufs(tmp + "/voice_raw.wav")
        g = (-16.0 - L) if L else 0
        g = max(min(g, 12), -12)
        sh(f'ffmpeg -y -loglevel error -i "{tmp}/voice_raw.wav" -af "volume={g:.2f}dB,alimiter=limit=0.89" -ar 48000 -ac 1 "{M}/voice.wav"')
        spec["_lufs_raw"] = L
        spec["_gain"] = g
    # --- apoios
    for i, a in enumerate(spec.get("apoios", [])):
        a["dur"] = fr(a["dur"])
        a["at"] = fr(a["at"])
        if redo_media:
            cut_video(dl, a["src"], a["ss"], a["dur"], f"{M}/ap{i}.mp4", a.get("vf", ""), dl_drone)
    # --- legenda: timing por segmento (whisper no trecho cortado)
    caps = []
    marks = []
    for ln in spec["lines"]:
        sgi = ln["seg"]
        sg = segs[sgi]
        if "W" not in sg:
            sh(f'ffmpeg -y -loglevel error -i "{tmp}/a{sgi}.wav" -ar 16000 -ac 1 "{tmp}/w{sgi}.wav"')
            sg["W"] = whisper_words(f"{tmp}/w{sgi}.wav")
    for sgi, sg in enumerate(segs):
        lines = [l for l in spec["lines"] if l["seg"] == sgi]
        words = []
        owner = []
        for li, l in enumerate(lines):
            for ci, c in enumerate(l["chunks"]):
                plain = c.replace("|", " ").replace("{", " ").replace("}", " ")
                for w in plain.split():
                    words.append(w)
                    owner.append((li, ci))
        if not words:
            continue
        st, nwords, nal = align(words, sg["W"])
        sg["_align"] = (nwords, nal)

        # inicio de cada chunk = inicio da 1a palavra
        first = {}
        for k, o in enumerate(owner):
            first.setdefault(o, st[k])
        # snap em inicios de fala reais (apos pausa): o whisper erra quando ha silencio antes
        keys = [(li, ci) for li, l in enumerate(lines) for ci in range(len(l["chunks"]))]
        tt = {k: first[k] for k in keys}
        ons = onsets(f"{tmp}/a{sgi}.wav")
        claimed = {}
        for o in ons:
            best = min(keys, key=lambda k: abs(tt[k] - o))
            if abs(tt[best] - o) <= 0.9:
                if best not in claimed or abs(tt[best] - o) < abs(tt[best] - claimed[best]):
                    claimed[best] = o
        for k, o in claimed.items():
            tt[k] = o
        sg["_snap"] = {str(k): round(o, 2) for k, o in claimed.items()}
        for li, l in enumerate(lines):
            for ci, c in enumerate(l["chunks"]):
                t = tt[(li, ci)]
                if c.startswith("{"):
                    marks.append((re.match(r"\{([^},.!?]*)", c).group(1).upper(), sg["out0"] + t))
                t = max(0.0, t - 0.04)
                caps.append([sg["out0"] + t, None, c, sgi])
    # fim de cada legenda = inicio da proxima (continua); ultima segura ate o fim da fala
    speech_end = base_dur - spec.get("tail_trim", 0.0)
    for k, c in enumerate(caps):
        nxt = caps[k + 1][0] if k + 1 < len(caps) else speech_end
        # dentro de uma mesma fala nao deixa buraco; entre trechos segue o proximo
        c[1] = max(nxt, c[0] + 0.3)
    # garante monotonia
    for k in range(len(caps) - 1):
        if caps[k][1] > caps[k + 1][0]:
            caps[k][1] = caps[k + 1][0]
    out_caps = []
    for k, c in enumerate(caps):
        c[2] = re.sub(r"\{[^}]*\}\s*", "", c[2])
        h, em = chunk_html(c[2], k)
        out_caps.append((c[0], c[1], h, em))
    # zoom base
    zooms = []
    for sg in segs:
        z = sg.get("zoom", (1.0, 1.05, "50% 25%"))
        zooms.append([sg["out0"], sg["out0"] + sg["dur"], z[0], z[1], z[2]])
    end_start = speech_end + spec.get("end_gap", -0.25)
    total = end_start + 2.95
    timing = dict(caps=out_caps, zooms=zooms, apoios=spec.get("apoios", []), base_dur=base_dur,
                  speech_end=speech_end, end_start=end_start, total=total, voice_dur=base_dur + 0.02)
    write_html(spec, pub, timing)
    json.dump({"caps": [(round(c[0], 2), round(c[1], 2), c[2]) for c in caps], "aligned": [s.get("_align") for s in segs],
               "segs": [[s["ss"], s["dur"], s["out0"], s["src"]] for s in segs],
               "apoios": [[a["at"], a["dur"], a["src"], a["ss"]] for a in spec.get("apoios", [])],
               "base_dur": base_dur, "total": total, "marks": marks, "lufs_raw": spec.get("_lufs_raw"), "gain": spec.get("_gain")},
              open(root + "/timing.json", "w"), ensure_ascii=False, indent=1)
    timing['marks'] = marks
    return timing


def render(root, name, fps_check=True):
    """Comando do render do HyperFrames. Rodar em segundo plano: se o shell que
    chamou termina, o render morre ("render_cancelled_parent_exited")."""
    pub = root + "/pub"
    out = root + "/" + name
    cache = os.path.join(TMP, "fcache-" + os.path.basename(root.rstrip("/")))
    os.makedirs(cache, exist_ok=True)
    cmd = (f'cd "{pub}" && HYPERFRAMES_SKIP_SKILLS=1 npx hyperframes render --workers 1 --quality delivery '
           f'--frames-cache-dir "{cache}" --output "{out}" > "{root}/render.log" 2>&1')
    return cmd
