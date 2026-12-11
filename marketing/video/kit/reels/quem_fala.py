#!/usr/bin/env python3
"""Quem fala em cada trecho de voz de um bruto: a BOCA prova, a transcrição não.

Por que existe (06/10/2026, R05 do Crematório Pet): 3 de 5 trechos de voz eram
do videomaker ditando a frase para o apresentador repetir. O texto batia com o
roteiro e o trecho estava coberto por apoio, então ninguém viu a boca. O pitch
não separa as duas vozes (ambas 180-210 Hz) e o timbre acertou 26 de 37.

Regra: todo trecho de voz usado no Reel precisa vir de uma janela em que a boca
de quem fala se mexe (Vision do macOS, landmarks de lábio). Medido no MVI_2998
a 540x960: boca mexendo = atividade >= 15 e velocidade >= 7; parada = < 12 e < 5.

uso:
    quem_fala.py <bruto.mp4> [--rot transpose=2] [--de 0] [--ate 999] [--saida tabela.json] [--sem-texto]

A tabela (JSON) é o que o `conferir_reel.py --quem-fala` exige na entrega.
"""
import argparse
import glob
import json
import os
import pathlib
import subprocess
import sys
import wave

import numpy as np

AQUI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
VISION_PY = os.path.expanduser("~/agents/_shared/.venv_vision/bin/python")
TMP = os.environ.get("REEL_TMP") or str(pathlib.Path.home() / "agents" / "video" / "_temp" / "reels")
LARG, ALT = 540, 960


def _sh(cmd):
    r = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    if r.returncode:
        raise RuntimeError(cmd[:200] + "\n" + r.stderr[-800:])
    return r.stdout


def load_wav(p):
    w = wave.open(p)
    x = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768
    return x, w.getframerate()


def env_db(x, sr):
    h = int(sr / 100)  # 10 ms
    m = len(x) // h
    return 20 * np.log10(np.sqrt((x[:m * h].reshape(m, h) ** 2).mean(1)) + 1e-7)


def intervalos_de_voz(env, off=9, mingap=0.25, minlen=0.3):
    fl = float(np.percentile(env, 10))
    v = env > fl + off
    iv, s = [], None
    for i, f in enumerate(v):
        if f and s is None:
            s = i
        if not f and s is not None:
            iv.append([s / 100, i / 100]); s = None
    if s is not None:
        iv.append([s / 100, len(v) / 100])
    m = []
    for a, b in iv:
        if m and a - m[-1][1] < mingap:
            m[-1][1] = b
        else:
            m.append([a, b])
    return fl, [x for x in m if x[1] - x[0] >= minlen]


def f0_mediano(x, sr, a, z):
    seg = x[int(a * sr):int(z * sr)]
    hop, win = int(0.01 * sr), int(0.04 * sr)
    f0s = []
    for i in range(0, len(seg) - win, hop):
        fr = seg[i:i + win]
        if np.sqrt((fr ** 2).mean()) < 0.01:
            continue
        fr = fr - fr.mean()
        ac = np.correlate(fr, fr, "full")[win - 1:]
        lo, hi = int(sr / 320), int(sr / 70)
        k = lo + np.argmax(ac[lo:hi])
        if ac[k] / (ac[0] + 1e-9) > 0.45:
            f0s.append(sr / k)
    return float(np.median(f0s)) if len(f0s) > 8 else None


def serie_da_boca(mj):
    n = len(mj)
    op = np.full(n, np.nan)
    for i, m in enumerate(mj):
        if m is not None and m[3] > 0:
            op[i] = (m[0] + 0.5 * m[2]) / m[3]
    ok = ~np.isnan(op)
    idx = np.arange(n)
    if ok.sum() > 5:
        op = np.interp(idx, idx[ok], op[ok])
    return op, ok


def veredito(r):
    if r["rosto"] < 0.5:
        return "SEM ROSTO"
    if r["act"] >= 15 and r["vel"] >= 7:
        return "QUEM FALA (boca mexe)"
    if r["act"] < 12 and r["vel"] < 5:
        return "OUTRA VOZ (boca parada)"
    return "AMBIGUO"


def analisar(x, sr, mj, de=0.0, ate=1e9):
    op, ok = serie_da_boca(mj)
    env = env_db(x, sr)
    fl, iv = intervalos_de_voz(env)
    linhas = []
    for a, z in iv:
        if z < de or a > ate:
            continue
        fa, fz = max(int(a * 30), 0), min(int(z * 30), len(op))
        if fz - fa < 6:
            continue
        seg = op[fa:fz]
        sm = np.convolve(seg, np.ones(7) / 7, mode="same")
        r = dict(a=round(a, 2), z=round(z, 2), act=float(np.std(seg - sm)) * 1000,
                 vel=float(np.abs(np.diff(seg)).mean()) * 1000, rosto=float(ok[fa:fz].mean()),
                 f0=f0_mediano(x, sr, a, z))
        r["veredito"] = veredito(r)
        linhas.append(r)
    return fl, linhas


def main(argv=None):
    p = argparse.ArgumentParser()
    p.add_argument("bruto")
    p.add_argument("--rot", default="", help="filtro de rotação do ffmpeg, ex. transpose=2 (câmera deitada)")
    p.add_argument("--de", type=float, default=0.0)
    p.add_argument("--ate", type=float, default=1e9)
    p.add_argument("--saida")
    p.add_argument("--sem-texto", action="store_true")
    a = p.parse_args(argv)
    nome = pathlib.Path(a.bruto).stem
    base = pathlib.Path(TMP) / f"quem_fala_{nome}"
    (base / "q").mkdir(parents=True, exist_ok=True)
    wav = str(base / "a16.wav")
    _sh(f'ffmpeg -y -loglevel error -i "{a.bruto}" -vn -ar 16000 -ac 1 "{wav}"')
    if not glob.glob(str(base / "q" / "*.jpg")):
        rot = f"{a.rot}," if a.rot else ""
        _sh(f'ffmpeg -y -loglevel error -i "{a.bruto}" -vf "fps=30,{rot}scale={LARG}:{ALT}" -q:v 4 "{base}/q/%06d.jpg"')
    mjp = str(base / "mouth.json")
    if not os.path.exists(mjp):
        _sh(f'"{VISION_PY}" "{AQUI}/mouth_batch.py" "{base}/q" "{mjp}" {LARG} {ALT}')
    x, sr = load_wav(wav)
    fl, linhas = analisar(x, sr, json.load(open(mjp)), a.de, a.ate)
    if not a.sem_texto:
        from reel_lib import whisper_words
        for r in linhas:
            p16 = str(base / f"iv_{r['a']:.2f}.wav")
            _sh(f'ffmpeg -y -loglevel error -ss {max(0, r["a"] - 0.2):.2f} -t {r["z"] - r["a"] + 0.4:.2f} -i "{wav}" "{p16}"')
            r["texto"] = " ".join(w[0] for w in whisper_words(p16))
    print("piso de ruído", round(fl, 1), "dB |", nome)
    for r in linhas:
        print(f"{r['a']:7.2f}-{r['z']:7.2f} | act {r['act']:5.1f} vel {r['vel']:5.1f} rosto {r['rosto']:.2f} "
              f"f0 {r['f0'] and round(r['f0'])} | {r['veredito']:24s} | {r.get('texto', '')}")
    saida = a.saida or str(pathlib.Path(a.bruto).with_suffix("")) + "_quem_fala.json"
    json.dump(dict(bruto=a.bruto, linhas=linhas), open(saida, "w"), ensure_ascii=False, indent=1)
    print("tabela:", saida)


if __name__ == "__main__":
    main()
