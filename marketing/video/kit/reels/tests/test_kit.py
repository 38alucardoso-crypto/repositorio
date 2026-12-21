import json
import os
import pathlib
import shutil
import subprocess
import sys
import wave

import numpy as np
import pytest

KIT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(KIT))

import conferir_reel as cr  # noqa: E402
import quem_fala as qf  # noqa: E402
import reel_lib as rl  # noqa: E402


# --- reel_lib: puro ----------------------------------------------------------

def test_fr_arredonda_para_o_quadro():
    assert rl.fr(1.01) == pytest.approx(30 / 30)
    assert rl.fr(0.517) == pytest.approx(16 / 30)


def test_align_acha_as_palavras_e_interpola_a_que_faltou():
    W = [["a", 0.0, 0.2], ["perda", 0.3, 0.7], ["de", 0.8, 0.9], ["pet", 1.4, 1.7]]
    st, n, achadas = rl.align(["A", "PERDA", "DE", "UM", "PET"], W)
    assert achadas == 4 and n == 5
    assert st[1] == pytest.approx(0.3) and st[4] == pytest.approx(1.4)
    assert 0.8 < st[3] < 1.4


def test_onsets_acha_o_ataque_depois_do_silencio(tmp_path):
    sr = 16000
    x = np.zeros(sr * 2)
    x[int(0.8 * sr):int(1.4 * sr)] = 0.3 * np.sin(np.arange(int(0.6 * sr)) * 2 * np.pi * 200 / sr)
    p = tmp_path / "a.wav"
    with wave.open(str(p), "w") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
        w.writeframes((x * 32767).astype(np.int16).tobytes())
    ons = rl.onsets(str(p))
    assert len(ons) == 1 and ons[0] == pytest.approx(0.8, abs=0.03)


def test_marca_exige_fonte_do_cliente():
    with pytest.raises(RuntimeError):
        rl.marca_do_spec({"marca": {}})


def test_html_nao_tem_marca_de_outro_cliente(tmp_path):
    fonte = tmp_path / "Marca.ttf"
    fonte.write_bytes(b"x")
    spec = dict(cid="t", xf=0.3, lt=(0.3, 2.0), marca=dict(
        fonte=str(fonte), familia="Quicksand", arroba="@mdoisjoias", cor_fim="#223843",
        assinatura_nome="ANA", assinatura_sub="MDois Joias"))
    timing = dict(caps=[(0.0, 1.0, "OI", False)], zooms=[[0, 1, 1.0, 1.04, "50% 25%"]], apoios=[],
                  base_dur=1.0, speech_end=1.0, end_start=0.9, total=3.9, voice_dur=1.02)
    rl.write_html(spec, str(tmp_path), timing)
    html = (tmp_path / "index.html").read_text()
    assert "Quicksand" in html and "@mdoisjoias" in html and "#223843" in html and "ANA" in html
    for alheio in ("Montserrat", "crematorio", "DIEGO", "#71895b"):
        assert alheio.lower() not in html.lower()


# --- quem_fala ----------------------------------------------------------------

def test_veredito_da_boca():
    assert qf.veredito(dict(rosto=0.9, act=20, vel=9)).startswith("QUEM FALA")
    assert qf.veredito(dict(rosto=0.9, act=8, vel=3)).startswith("OUTRA VOZ")
    assert qf.veredito(dict(rosto=0.9, act=13, vel=6)) == "AMBIGUO"
    assert qf.veredito(dict(rosto=0.2, act=20, vel=9)) == "SEM ROSTO"


# --- conferir_reel: puro --------------------------------------------------------

def test_ritmo_aprova_apoio_a_cada_4s():
    ap = [(4.0, 3.5), (11.5, 3.5), (19.0, 3.5)]
    assert cr.checar_ritmo(ap, 26.0)[0] == cr.OK


def test_ritmo_reprova_trecho_longo_sem_troca_e_apoio_relampago():
    st, det = cr.checar_ritmo([(4.0, 1.2), (20.0, 3.0)], 26.0)
    assert st == cr.FALHA and "apoio curto" in det and "sem troca demais" in det


def test_ritmo_reprova_take_unico():
    assert cr.checar_ritmo([], 20.0)[0] == cr.FALHA


def test_sincronia():
    palavras = [("a", 0.50, 0.6), ("perda", 0.62, 1.0), ("e", 2.00, 2.1), ("por", 2.1, 2.3)]
    bom = [(0.48, 1.9, "A PERDA"), (1.98, 3.0, "E POR")]
    ruim = [(0.48, 1.9, "A PERDA"), (2.70, 3.0, "E POR")]
    assert cr.checar_sincronia(bom, palavras)[0] == cr.OK
    assert cr.checar_sincronia(ruim, palavras)[0] == cr.FALHA


def test_legenda_que_some_com_voz_no_ar_reprova():
    caps = [(0.0, 2.0, "A"), (4.0, 6.0, "B")]
    assert cr.checar_continuidade(caps, [[0.0, 6.0]])[0] == cr.FALHA
    assert cr.checar_continuidade(caps, [[0.0, 1.9], [4.1, 6.0]])[0] == cr.OK


def test_voz_sem_legenda_e_som_de_fora():
    caps = [(1.0, 3.0, "A"), (3.0, 5.0, "B")]
    st, det = cr.checar_voz_solta(caps, [[0.0, 0.5], [1.0, 5.0]])
    assert st == cr.FALHA and "0.0-0.5" in det
    assert cr.checar_voz_solta(caps, [[1.0, 5.0], [6.0, 7.0]], fim_da_fala=5.5)[0] == cr.OK


def test_quem_fala_reprova_sem_tabela_e_com_outra_voz():
    segs = [(6.0, 5.4, 0.0, "MVI_2998.MP4")]
    assert cr.checar_quem_fala(segs, {})[0] == cr.FALHA
    boa = {"MVI_2998": [dict(a=6.1, z=11.1, veredito="QUEM FALA (boca mexe)")]}
    ruim = {"MVI_2998": [dict(a=6.1, z=8.0, veredito="OUTRA VOZ (boca parada)")]}
    assert cr.checar_quem_fala(segs, boa)[0] == cr.OK
    assert cr.checar_quem_fala(segs, ruim)[0] == cr.FALHA


def test_volume():
    assert cr.checar_volume(-16.2, -1.5, 0)[0] == cr.OK
    assert cr.checar_volume(-14.2, -1.5, 0)[0] == cr.OK
    assert cr.checar_volume(-21.0, -1.5, 0)[0] == cr.FALHA
    assert cr.checar_volume(-16.0, -0.2, 0)[0] == cr.FALHA


# --- conferir_reel no arquivo (ffmpeg) -----------------------------------------

@pytest.mark.skipif(not shutil.which("ffmpeg"), reason="sem ffmpeg")
def test_conferir_reel_em_mp4_sintetico(tmp_path):
    mp4 = tmp_path / "f.mp4"
    subprocess.run(f'ffmpeg -loglevel error -y -f lavfi -i testsrc=size=1080x1920:rate=30 '
                   f'-f lavfi -i "sine=frequency=220:sample_rate=48000" -t 6 -shortest '
                   f'-af volume=-12dB -pix_fmt yuv420p -c:v libx264 -c:a aac "{mp4}"', shell=True, check=True)
    timing = tmp_path / "timing.json"
    timing.write_text(json.dumps(dict(caps=[], apoios=[[2.0, 3.0, "x.mp4", 1.0]], speech_end=6.0, segs=[])))
    linhas = cr.conferir(str(mp4), str(timing), {}, sem_fala=True)
    d = {n: (st, det) for n, st, det in linhas}
    assert d["formato"][0] == cr.OK
    assert d["ritmo"][0] == cr.OK
    assert "LUFS" in d["volume"][1]
    assert cr.main([str(mp4), "--sem-fala"]) == 1  # sem timing do kit, reprova
