#!/usr/bin/env python3
"""
presets.py — biblioteca de edicao dinamica (ffmpeg puro, sem dependencia nova)

Presets: speedramp, punch_in, zoom_out, ken_burns, transicao, abertura, fechamento.
Todos devolvem cadeia de filtro ffmpeg, entao compoem entre si.

Uso como biblioteca:
    from presets import punch_in, render
    render("in.mp4", "out.mp4", punch_in(dur=5))

Uso pela linha de comando:
    python3 presets.py punch_in  in.mp4 out.mp4 --dur 5 --de 1.0 --para 1.25
    python3 presets.py speedramp in.mp4 out.mp4 --curva "0:1.0,2:0.35,4:1.0"
    python3 presets.py transicao a.mp4 b.mp4 out.mp4 --tipo zoomblur --dur 0.6
"""
from __future__ import annotations
import argparse
import json
import os
import shlex
import subprocess
import sys
from pathlib import Path

# Padrao da casa (vem de estilo_referencia.md)
W, H, FPS = 1080, 1920, 60
# 'slow' custa 5x mais que 'medium' e a diferenca nao aparece em Reels.
# Sobrescreva com a variavel de ambiente PRESETS_X264 (ex: slow, veryfast).
CRF = int(os.environ.get("PRESETS_CRF", 20))
PRESET = os.environ.get("PRESETS_X264", "medium")

# ---------------------------------------------------------------- utilitarios

def run(cmd: list, label: str = "") -> subprocess.CompletedProcess:
    p = subprocess.run(cmd, capture_output=True, text=True)
    if p.returncode != 0:
        sys.stderr.write(f"\n[FALHOU] {label}\n{' '.join(shlex.quote(c) for c in cmd)}\n")
        sys.stderr.write(p.stderr[-2500:] + "\n")
        raise SystemExit(1)
    return p


def probe(src: str | Path) -> dict:
    """Devolve largura, altura, fps, duracao e se tem audio."""
    out = run(["ffprobe", "-v", "quiet", "-print_format", "json",
               "-show_streams", "-show_format", str(src)], "probe").stdout
    d = json.loads(out)
    v = next(s for s in d["streams"] if s["codec_type"] == "video")
    num, den = (v.get("r_frame_rate") or "30/1").split("/")
    return {
        "w": int(v["width"]), "h": int(v["height"]),
        "fps": float(num) / float(den or 1),
        "dur": float(d["format"]["duration"]),
        "tem_audio": any(s["codec_type"] == "audio" for s in d["streams"]),
    }


def normalizar(w: int = W, h: int = H, fps: int = FPS) -> str:
    """Enquadra em w x h sem distorcer (corta o excedente) e trava o fps."""
    return (f"scale={w}:{h}:force_original_aspect_ratio=increase:flags=lanczos,"
            f"crop={w}:{h},fps={fps},setsar=1")


def _ease(expr_t: str, tipo: str) -> str:
    """Curva de aceleracao. t vai de 0 a 1."""
    if tipo == "linear":
        return expr_t
    if tipo == "in":                       # comeca devagar
        return f"({expr_t})*({expr_t})"
    if tipo == "out":                      # termina devagar
        return f"(1-(1-({expr_t}))*(1-({expr_t})))"
    # smooth (padrao): devagar nas duas pontas — 3t^2 - 2t^3
    return f"(({expr_t})*({expr_t})*(3-2*({expr_t})))"

# -------------------------------------------------------------------- presets

def _zoom(de: float, para: float, dur: float, fps: int, easing: str,
          desl_x: str = "0", desl_y: str = "0", sup: int = 2) -> str:
    """
    Motor de zoom.

    Duas correcoes que importam:
    - normaliza para W x H ANTES de ampliar, senao o zoompan distorce o
      enquadramento ao entregar em s=WxH.
    - usa d=1. O 'd' do zoompan e quadros de saida POR quadro de entrada,
      nao duracao total. Com d=n cada quadro virava n, gerando video gigante.

    'sup' (superamostragem) tira o tremor do zoompan e sai praticamente de graca.
    """
    n = max(int(round(dur * fps)), 2)
    t = f"(on/{n - 1})"
    z = f"{de}+({para}-{de})*{_ease(t, easing)}"
    return (f"{normalizar(W, H, fps)},"
            f"scale=iw*{sup}:ih*{sup}:flags=lanczos,"
            f"zoompan=z='{z}':d=1:fps={fps}:s={W}x{H}"
            f":x='iw/2-(iw/zoom/2)+({desl_x})'"
            f":y='ih/2-(ih/zoom/2)+({desl_y})',setsar=1")


def punch_in(dur: float = 4.0, de: float = 1.0, para: float = 1.25,
             easing: str = "smooth", fps: int = FPS) -> str:
    """Aproximacao progressiva. O 'Estilo D punch-in 1.33x' equivale a para=1.33."""
    return _zoom(de, para, dur, fps, easing)


def zoom_out(dur: float = 4.0, de: float = 1.30, para: float = 1.0,
             easing: str = "smooth", fps: int = FPS) -> str:
    """Afastamento progressivo. Bom para revelar o ambiente."""
    return _zoom(de, para, dur, fps, easing)


def ken_burns(dur: float = 6.0, de: float = 1.0, para: float = 1.18,
              direcao: str = "direita", fps: int = FPS) -> str:
    """Zoom lento com deriva lateral. Usa para foto parada ou plano estatico."""
    n = max(int(round(dur * fps)), 2)
    t = f"(on/{n - 1})"
    amp = "(iw*0.06)"                      # deriva de 6% da largura
    dx = {"direita": f"{amp}*{t}", "esquerda": f"-{amp}*{t}"}.get(direcao, "0")
    dy = {"baixo": f"{amp}*{t}", "cima": f"-{amp}*{t}"}.get(direcao, "0")
    return _zoom(de, para, dur, fps, "linear", desl_x=dx, desl_y=dy)


def speedramp(curva: list[tuple[float, float]], dur_total: float,
              fatias: int = 24, interpolar: bool = True,
              fps: int = FPS) -> tuple[str, float]:
    """
    Velocidade variavel com aceleracao suave.

    curva: [(segundo, velocidade), ...] — ex [(0,1.0),(2,0.35),(4,1.0)]
           velocidade < 1 = camera lenta, > 1 = acelerado.
    fatias: em quantos pedacos dividir. Mais fatias = rampa mais suave.

    Devolve (cadeia_de_filtro, duracao_de_saida).
    """
    curva = sorted(curva)
    if not curva:
        raise ValueError("curva vazia")

    def vel_em(s: float) -> float:
        if s <= curva[0][0]:
            return curva[0][1]
        if s >= curva[-1][0]:
            return curva[-1][1]
        for (s0, v0), (s1, v1) in zip(curva, curva[1:]):
            if s0 <= s <= s1:
                t = 0.0 if s1 == s0 else (s - s0) / (s1 - s0)
                sm = t * t * (3 - 2 * t)          # suaviza a transicao de velocidade
                return v0 + (v1 - v0) * sm
        return curva[-1][1]

    passo = dur_total / fatias
    partes, saida = [], 0.0
    for i in range(fatias):
        ini = i * passo
        v = max(vel_em(ini + passo / 2), 0.05)
        # minterpolate so na camera lenta, que e onde o picote aparece
        extra = f",minterpolate=fps={fps}:mi_mode=mci:mc_mode=aobmc:vsbmc=1" \
                if (interpolar and v < 0.9) else ""
        partes.append(
            f"[0:v]trim=start={ini:.4f}:end={ini + passo:.4f},setpts=PTS-STARTPTS,"
            f"{normalizar(fps=fps)},setpts={1 / v:.5f}*PTS{extra}[r{i}];")
        saida += passo / v
    cadeia = "".join(partes) + "".join(f"[r{i}]" for i in range(fatias))
    cadeia += f"concat=n={fatias}:v=1:a=0,fps={fps}[vout]"
    return cadeia, saida


def _blur_rampa(sigma_max: float, t0: float, t1: float,
                passos: int = 6, saindo: bool = False) -> str:
    """
    Rampa de desfoque. O 'sigma' do gblur nao aceita expressao neste ffmpeg,
    mas o filtro suporta timeline, entao empilhamos gblur com janelas 'enable'.
    saindo=False: desfoque resolve (abertura). saindo=True: desfoca (fechamento).
    """
    dur = max(t1 - t0, 1e-3)
    passo = dur / passos
    partes = []
    for i in range(passos):
        frac = (i + 0.5) / passos
        sig = sigma_max * (frac if saindo else (1 - frac))
        if sig < 0.4:
            continue
        a, b = t0 + i * passo, t0 + (i + 1) * passo
        partes.append(f"gblur=sigma={sig:.2f}:enable='between(t,{a:.3f},{b:.3f})'")
    return ",".join(partes) if partes else "null"


def abertura(tipo: str = "punch", dur: float = 1.0, fps: int = FPS) -> str:
    """Entrada do video."""
    n = max(int(round(dur * fps)), 2)
    if tipo == "punch":                    # entra fechado e abre
        return _zoom(1.35, 1.0, dur, fps, "out")
    if tipo == "fade":
        return f"fade=t=in:st=0:d={dur}"
    if tipo == "flash":
        return f"fade=t=in:st=0:d={min(dur, 0.25)}:color=white"
    if tipo == "blur":                     # desfoque que resolve
        return _blur_rampa(20, 0, dur) + f",fade=t=in:st=0:d={dur * 0.6}"
    raise ValueError(f"abertura desconhecida: {tipo}")


def fechamento(tipo: str = "zoom_fade", dur: float = 1.0,
               dur_total: float = 0.0, fps: int = FPS) -> str:
    """Saida do video. dur_total e a duracao do clipe, para posicionar o fade."""
    st = max(dur_total - dur, 0)
    if tipo == "zoom_fade":
        return f"fade=t=out:st={st}:d={dur}"
    if tipo == "preto":
        return f"fade=t=out:st={st}:d={dur}:color=black"
    if tipo == "branco":
        return f"fade=t=out:st={st}:d={dur}:color=white"
    if tipo == "blur":
        return (_blur_rampa(20, st, dur_total, saindo=True)
                + f",fade=t=out:st={st}:d={dur}")
    raise ValueError(f"fechamento desconhecido: {tipo}")


# xfade cobre 57 transicoes. Estas sao as que servem para anuncio.
TRANSICOES = ["fade", "wipeleft", "wiperight", "wipeup", "wipedown", "slideleft",
              "slideright", "slideup", "slidedown", "circlecrop", "rectcrop",
              "circleopen", "circleclose", "dissolve", "pixelize", "radial",
              "smoothleft", "smoothright", "smoothup", "smoothdown", "zoomin",
              "hlslice", "hrslice", "vuslice", "vdslice", "fadeblack", "fadewhite"]


def transicao(a: str | Path, b: str | Path, saida: str | Path,
              tipo: str = "fade", dur: float = 0.6,
              w: int = W, h: int = H, fps: int = FPS) -> Path:
    """Junta dois clipes com transicao. Normaliza os dois antes."""
    if tipo not in TRANSICOES:
        raise ValueError(f"transicao '{tipo}' nao existe. Veja presets.TRANSICOES")
    ia, ib = probe(a), probe(b)
    offset = max(ia["dur"] - dur, 0)
    fc = (f"[0:v]{normalizar(w, h, fps)}[va];"
          f"[1:v]{normalizar(w, h, fps)}[vb];"
          f"[va][vb]xfade=transition={tipo}:duration={dur}:offset={offset:.4f}[vout]")
    run(["ffmpeg", "-y", "-i", str(a), "-i", str(b), "-filter_complex", fc,
         "-map", "[vout]", "-an", "-c:v", "libx264", "-preset", PRESET,
         "-crf", str(CRF), "-pix_fmt", "yuv420p", "-r", str(fps), str(saida)],
        f"transicao {tipo}")
    return Path(saida)


# ------------------------------------------------------------------- renderer

def render(entrada: str | Path, saida: str | Path, filtro: str,
           complex_: bool = False, audio: bool = True, fps: int = FPS) -> Path:
    """Aplica uma cadeia de filtro e codifica no padrao da casa."""
    info = probe(entrada)
    cmd = ["ffmpeg", "-y", "-i", str(entrada)]
    if complex_:
        cmd += ["-filter_complex", filtro, "-map", "[vout]"]
    else:
        cmd += ["-vf", filtro]
    if audio and info["tem_audio"] and not complex_:
        cmd += ["-c:a", "aac", "-b:a", "192k"]
    else:
        cmd += ["-an"]
    cmd += ["-c:v", "libx264", "-preset", PRESET, "-crf", str(CRF),
            "-pix_fmt", "yuv420p", "-r", str(fps), str(saida)]
    run(cmd, f"render -> {saida}")
    return Path(saida)


# ------------------------------------------------------------------------ cli

def _cli():
    p = argparse.ArgumentParser(description="Presets de edicao dinamica")
    sub = p.add_subparsers(dest="cmd", required=True)

    for nome in ("punch_in", "zoom_out"):
        s = sub.add_parser(nome)
        s.add_argument("entrada"); s.add_argument("saida")
        s.add_argument("--dur", type=float, default=4.0)
        s.add_argument("--de", type=float, default=None)
        s.add_argument("--para", type=float, default=None)
        s.add_argument("--easing", default="smooth",
                       choices=["linear", "in", "out", "smooth"])
        s.add_argument("--fps", type=int, default=FPS,
                       help="60 = padrao da casa (~15x tempo real); 30 = ~6x")

    s = sub.add_parser("ken_burns")
    s.add_argument("entrada"); s.add_argument("saida")
    s.add_argument("--dur", type=float, default=6.0)
    s.add_argument("--direcao", default="direita",
                   choices=["direita", "esquerda", "cima", "baixo"])
    s.add_argument("--fps", type=int, default=FPS)

    s = sub.add_parser("speedramp")
    s.add_argument("entrada"); s.add_argument("saida")
    s.add_argument("--curva", required=True, help='ex: "0:1.0,2:0.35,4:1.0"')
    s.add_argument("--fatias", type=int, default=24)
    s.add_argument("--sem-interpolar", action="store_true")

    s = sub.add_parser("transicao")
    s.add_argument("a"); s.add_argument("b"); s.add_argument("saida")
    s.add_argument("--tipo", default="fade")
    s.add_argument("--dur", type=float, default=0.6)

    s = sub.add_parser("abertura")
    s.add_argument("entrada"); s.add_argument("saida")
    s.add_argument("--tipo", default="punch",
                   choices=["punch", "fade", "flash", "blur"])
    s.add_argument("--dur", type=float, default=1.0)

    s = sub.add_parser("fechamento")
    s.add_argument("entrada"); s.add_argument("saida")
    s.add_argument("--tipo", default="zoom_fade",
                   choices=["zoom_fade", "preto", "branco", "blur"])
    s.add_argument("--dur", type=float, default=1.0)

    sub.add_parser("transicoes")   # so lista

    a = p.parse_args()

    if a.cmd == "transicoes":
        print("\n".join(TRANSICOES)); return

    if a.cmd == "transicao":
        print(transicao(a.a, a.b, a.saida, a.tipo, a.dur)); return

    if a.cmd == "speedramp":
        curva = [(float(x.split(":")[0]), float(x.split(":")[1]))
                 for x in a.curva.split(",")]
        info = probe(a.entrada)
        cadeia, saida_dur = speedramp(curva, info["dur"], a.fatias,
                                      not a.sem_interpolar)
        render(a.entrada, a.saida, cadeia, complex_=True)
        print(f"{a.saida}  ({info['dur']:.2f}s -> {saida_dur:.2f}s)"); return

    info = probe(a.entrada)
    fps = getattr(a, "fps", FPS)
    if a.cmd == "punch_in":
        f = punch_in(a.dur, a.de or 1.0, a.para or 1.25, a.easing, fps)
    elif a.cmd == "zoom_out":
        f = zoom_out(a.dur, a.de or 1.30, a.para or 1.0, a.easing, fps)
    elif a.cmd == "ken_burns":
        f = ken_burns(a.dur, direcao=a.direcao, fps=fps)
    elif a.cmd == "abertura":
        f = normalizar() + "," + abertura(a.tipo, a.dur)
    elif a.cmd == "fechamento":
        f = normalizar() + "," + fechamento(a.tipo, a.dur, info["dur"])
    render(a.entrada, a.saida, f, fps=fps)
    print(a.saida)


if __name__ == "__main__":
    _cli()
