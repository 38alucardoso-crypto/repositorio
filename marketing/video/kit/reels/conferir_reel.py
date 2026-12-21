#!/usr/bin/env python3
"""Conferência de um Reel antes da entrega: imprime a tabela e sai != 0 se reprovar.

Cada linha é uma reprovação real do pacote de origem virada em medida (PADRAO_REELS.md):

  formato     1080x1920, 30 fps, com áudio
  ritmo       apoio a cada ~4 s: nenhum trecho sem troca > --max-sem-troca (6,5 s),
              nenhum apoio < 2,5 s ("apoio relâmpago corta a tela")
  sincronia   início de cada legenda x início da palavra no áudio FINAL (whisper):
              mediana <= 0,15 s, no máximo 10% dos blocos acima de 0,35 s e
              nenhum acima de 0,6 s
  continua    legenda não some enquanto alguém fala (buraco com voz > 0,6 s)
  voz solta   voz no áudio final fora de qualquer legenda (o "foi" do câmera,
              o "pode ir", alguém de fora)
  quem fala   cada trecho de voz usado vem de janela com a boca mexendo
              (tabela do quem_fala.py para cada bruto de fala; sem tabela, reprova)
  volume      entre -17 e -13 LUFS (o Instagram normaliza em -14; os aprovados
              ficaram entre -14 e -17), pico real <= -1 dBTP, nenhuma amostra clipada

uso:
    conferir_reel.py <final.mp4> --timing <timing.json> --quem-fala <tab1.json> [<tab2.json> ...]
    conferir_reel.py <final.mp4> --timing <timing.json> --sem-fala   # Reel sem voz (só trilha)
"""
import argparse
import json
import os
import pathlib
import re
import subprocess
import sys
import tempfile
import unicodedata
import wave

import numpy as np

WHISPER = os.path.expanduser("~/.cache/whisper/ggml-small.bin")
OK, FALHA, ATENCAO = "APROVADO", "REPROVADO", "ATENCAO"


def _sh(cmd):
    return subprocess.run(cmd, shell=True, capture_output=True, text=True)


def norm(w):
    w = unicodedata.normalize("NFD", (w or "").lower())
    return re.sub(r"[^a-z0-9]", "", "".join(c for c in w if not unicodedata.combining(c)))


def texto_da_legenda(t):
    t = re.sub(r"<[^>]+>", " ", t or "")
    return re.sub(r"[{}|]", " ", t)


# --- medidas puras ----------------------------------------------------------

def checar_ritmo(apoios, speech_end, max_sem_troca=6.5, min_apoio=2.5):
    """apoios: [(inicio, duracao), ...]. Devolve (status, detalhe)."""
    if not apoios:
        return FALHA, "nenhum apoio: o Reel inteiro é um take só (maçante)"
    ap = sorted((float(a), float(d)) for a, d in apoios)
    curtos = [f"{a:.1f}s ({d:.1f}s)" for a, d in ap if d < min_apoio]
    trechos, t = [], 0.0
    for a, d in ap:
        if a > t:
            trechos.append((t, a))
        t = max(t, a + d)
    if speech_end > t:
        trechos.append((t, speech_end))
    longos = [f"{a:.1f}-{b:.1f}s" for a, b in trechos if b - a > max_sem_troca]
    inicios = [a for a, _ in ap]
    passo = float(np.median(np.diff([0.0] + inicios))) if len(inicios) > 1 else inicios[0]
    det = f"{len(ap)} apoios, maior trecho sem troca {max((b - a for a, b in trechos), default=0):.1f}s"
    if curtos or longos:
        return FALHA, det + ("; apoio curto: " + ", ".join(curtos) if curtos else "") + \
            ("; sem troca demais: " + ", ".join(longos) if longos else "")
    return OK, det


def checar_sincronia(caps, palavras, mediana_max=0.15, pior_max=0.35, teto=0.6, fracao_max=0.10):
    """caps: [(t0, t1, texto)]; palavras: [(palavra, inicio, fim)] do áudio final."""
    difs, sem_par = [], []
    for t0, _, txt in caps:
        primeiras = [norm(w) for w in texto_da_legenda(txt).split() if norm(w)]
        if not primeiras:
            continue
        alvo = primeiras[0]
        cand = [p for p in palavras if norm(p[0]) == alvo and abs(p[1] - t0) <= 1.5]
        if not cand:
            sem_par.append(f"{t0:.1f}s '{alvo}'")
            continue
        difs.append((min((t0 - p[1] for p in cand), key=abs), t0, texto_da_legenda(txt).strip()))
    if not difs:
        return FALHA, "nenhuma legenda casou com a fala transcrita"
    ad = np.abs([d for d, _, _ in difs])
    pd, pt, ptxt = max(difs, key=lambda x: abs(x[0]))
    det = (f"{len(difs)} blocos, mediana {np.median(ad):.2f}s, pior {abs(pd):.2f}s "
           f"({pt:.1f}s '{ptxt[:24]}', legenda {'atrasada' if pd > 0 else 'adiantada'})")
    if sem_par:
        det += f", sem par na fala: {len(sem_par)} ({', '.join(sem_par[:3])})"
    if np.median(ad) > mediana_max or ad.max() > teto or (ad > pior_max).mean() > fracao_max:
        return FALHA, det
    if ad.max() > pior_max:
        return ATENCAO, det
    if len(sem_par) > max(1, len(caps) // 5):
        return ATENCAO, det
    return OK, det


def intervalos_de_voz(x, sr, off=14, mingap=0.12, minlen=0.25):
    h = int(sr / 100)
    m = len(x) // h
    if m == 0:
        return []
    e = 20 * np.log10(np.sqrt((x[:m * h].reshape(m, h) ** 2).mean(1)) + 1e-7)
    fl = np.percentile(e, 10)
    v = e > fl + off
    iv, s = [], None
    for i, f in enumerate(v):
        if f and s is None:
            s = i
        if not f and s is not None:
            iv.append([s / 100, i / 100]); s = None
    if s is not None:
        iv.append([s / 100, m / 100])
    mg = []
    for a, b in iv:
        if mg and a - mg[-1][1] < mingap:
            mg[-1][1] = b
        else:
            mg.append([a, b])
    return [q for q in mg if q[1] - q[0] >= minlen]


def checar_continuidade(caps, voz, buraco_max=0.6):
    buracos = []
    cs = sorted((float(a), float(b)) for a, b, _ in caps)
    for (a0, b0), (a1, b1) in zip(cs, cs[1:]):
        if a1 - b0 > buraco_max:
            if any(min(a1, z) - max(b0, a) > 0.2 for a, z in voz):
                buracos.append(f"{b0:.1f}-{a1:.1f}s")
    if buracos:
        return FALHA, "legenda some com voz no ar: " + ", ".join(buracos)
    return OK, f"{len(cs)} blocos contínuos"


def checar_voz_solta(caps, voz, folga=0.4, fim_da_fala=None):
    cobertura = [(float(a) - folga, float(b) + folga) for a, b, _ in caps]
    soltas = []
    for a, z in voz:
        if fim_da_fala is not None and a >= fim_da_fala:
            continue
        coberto = sum(max(0.0, min(z, cb) - max(a, ca)) for ca, cb in cobertura)
        if coberto < 0.5 * (z - a):
            soltas.append(f"{a:.1f}-{z:.1f}s")
    if soltas:
        return FALHA, "voz sem legenda (câmera, ditado ou som de fora?): " + ", ".join(soltas[:6])
    return OK, "toda voz do áudio está legendada"


def checar_quem_fala(segs, tabelas):
    """segs: [(ss, dur, out0, src)]; tabelas: {nome_do_bruto: [linhas do quem_fala]}."""
    if not segs:
        return ATENCAO, "timing sem trechos de fala (segs)"
    falta, ruins, amb = set(), [], []
    for ss, dur, _, src in segs:
        chave = pathlib.Path(src).stem
        linhas = tabelas.get(chave)
        if linhas is None:
            falta.add(src)
            continue
        for r in linhas:
            sobra = min(ss + dur, r["z"]) - max(ss, r["a"])
            if sobra <= 0.3:
                continue
            if r["veredito"].startswith("OUTRA VOZ"):
                ruins.append(f"{src} {r['a']:.1f}-{r['z']:.1f}s")
            elif r["veredito"] == "AMBIGUO":
                amb.append(f"{src} {r['a']:.1f}-{r['z']:.1f}s")
    if falta:
        return FALHA, "falta a tabela do quem_fala.py para: " + ", ".join(sorted(falta))
    if ruins:
        return FALHA, "voz de quem NÃO está falando no quadro: " + ", ".join(ruins)
    if amb:
        return FALHA, "trecho ambíguo (na dúvida, descartar): " + ", ".join(amb)
    return OK, f"{len(segs)} trechos de fala com boca mexendo"


def checar_volume(lufs, pico_dbtp, clip):
    det = f"{lufs if lufs is not None else '?'} LUFS, pico {pico_dbtp if pico_dbtp is not None else '?'} dBTP, {clip} amostras clipadas"
    if lufs is None:
        return FALHA, "não medi o volume: " + det
    if not (-17.0 <= lufs <= -13.0) or (pico_dbtp is not None and pico_dbtp > -1.0) or clip > 0:
        return FALHA, det
    return OK, det


# --- medição no arquivo ----------------------------------------------------

def sondar(mp4):
    r = _sh(f'ffprobe -v error -show_streams -of json "{mp4}"')
    st = json.loads(r.stdout or "{}").get("streams", [])
    v = next((s for s in st if s.get("codec_type") == "video"), {})
    a = next((s for s in st if s.get("codec_type") == "audio"), None)
    num, den = (v.get("r_frame_rate") or "0/1").split("/")
    fps = float(num) / float(den or 1)
    return v.get("width"), v.get("height"), round(fps, 2), a is not None


def medir_volume(mp4):
    r = _sh(f'ffmpeg -hide_banner -nostats -i "{mp4}" -af ebur128=peak=true -f null - 2>&1')
    txt = r.stdout + r.stderr
    resumo = txt[txt.rfind("Summary:"):] if "Summary:" in txt else txt
    m = re.search(r"I:\s*(-?[\d.]+)\s*LUFS", resumo)
    p = re.search(r"Peak:\s*(-?[\d.]+|-inf)\s*dBFS", resumo)
    lufs = float(m.group(1)) if m else None
    pico = None if not p or p.group(1) == "-inf" else float(p.group(1))
    return lufs, pico


def audio_16k(mp4, pasta):
    wav = os.path.join(pasta, "final16k.wav")
    _sh(f'ffmpeg -y -loglevel error -i "{mp4}" -vn -ar 16000 -ac 1 "{wav}"')
    w = wave.open(wav)
    x = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(float) / 32768
    return wav, x, w.getframerate()


def palavras_do_whisper(wav):
    base = wav[:-4]
    _sh(f'whisper-cli -m "{WHISPER}" -l pt -ojf -of "{base}" -f "{wav}"')
    j = json.load(open(base + ".json"))
    W = []
    for s in j.get("transcription", []):
        for t in s.get("tokens", []):
            x = t["text"]
            if x.startswith("[_") or x.startswith("<|"):
                continue
            if x.startswith(" ") or not W:
                W.append([x.strip(), t["offsets"]["from"] / 1000, t["offsets"]["to"] / 1000])
            else:
                W[-1][0] += x
                W[-1][2] = t["offsets"]["to"] / 1000
    return [w for w in W if norm(w[0])]


def conferir(mp4, timing, tabelas, sem_fala=False, max_sem_troca=6.5):
    linhas = []
    w, h, fps, tem_audio = sondar(mp4)
    fmt_ok = (w, h) == (1080, 1920) and abs(fps - 30) < 0.5 and tem_audio
    linhas.append(("formato", OK if fmt_ok else FALHA, f"{w}x{h}, {fps} fps, áudio {'sim' if tem_audio else 'NÃO'}"))
    T = json.load(open(timing)) if timing else {}
    caps = [(c[0], c[1], c[2]) for c in T.get("caps", [])]
    fim_fala = T.get("speech_end") or (max((c[1] for c in caps), default=0) if caps else None)
    apoios = [(a[0], a[1]) for a in T.get("apoios", [])] if T else []
    if T:
        linhas.append(("ritmo", *checar_ritmo(apoios, fim_fala or 0, max_sem_troca)))
    else:
        linhas.append(("ritmo", FALHA, "sem timing.json do kit (video/reels/reel_lib.py)"))
    with tempfile.TemporaryDirectory() as tmp:
        if tem_audio:
            lufs, pico = medir_volume(mp4)
            wav, x, sr = audio_16k(mp4, tmp)
            clip = int((np.abs(x) > 0.999).sum())
            linhas.append(("volume", *checar_volume(lufs, pico, clip)))
            if not sem_fala:
                voz = intervalos_de_voz(x, sr)
                if caps:
                    linhas.append(("sincronia", *checar_sincronia(caps, palavras_do_whisper(wav))))
                    linhas.append(("continua", *checar_continuidade(caps, voz)))
                    linhas.append(("voz solta", *checar_voz_solta(caps, voz, fim_da_fala=T.get("end_start"))))
                else:
                    linhas.append(("sincronia", FALHA, "timing.json sem legendas (caps)"))
        if not sem_fala:
            segs = [tuple(s[:4]) for s in T.get("segs", [])]
            linhas.append(("quem fala", *checar_quem_fala(segs, tabelas)))
    return linhas


def imprimir(linhas):
    largura = max(len(n) for n, _, _ in linhas)
    print(f"{'item':{largura}s} | {'resultado':9s} | detalhe")
    print("-" * (largura + 60))
    for n, st, det in linhas:
        print(f"{n:{largura}s} | {st:9s} | {det}")
    reprovou = any(st == FALHA for _, st, _ in linhas)
    print("-" * (largura + 60))
    print("VEREDITO:", "REPROVADO, não entregue" if reprovou else "APROVADO para entrega")
    return reprovou


def main(argv=None):
    p = argparse.ArgumentParser()
    p.add_argument("mp4")
    p.add_argument("--timing", help="timing.json gerado pelo reel_lib.build")
    p.add_argument("--quem-fala", nargs="*", default=[], help="tabelas JSON do quem_fala.py, uma por bruto de fala")
    p.add_argument("--sem-fala", action="store_true", help="Reel sem voz: pula sincronia e quem fala")
    p.add_argument("--max-sem-troca", type=float, default=6.5)
    a = p.parse_args(argv)
    tabelas = {}
    for t in a.quem_fala:
        j = json.load(open(t))
        tabelas[pathlib.Path(j.get("bruto", t)).stem] = j["linhas"]
    linhas = conferir(a.mp4, a.timing, tabelas, a.sem_fala, a.max_sem_troca)
    return 1 if imprimir(linhas) else 0


if __name__ == "__main__":
    sys.exit(main())
