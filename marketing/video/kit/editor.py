#!/usr/bin/env python3
"""
Agente Editor de Vídeo para Reels
Padrão: talking head + B-roll produto, legenda inferior frase-a-frase
Uso: python editor.py <video> [--num-clips 3] [--max-duration 60]
"""

import os, sys, json, re, subprocess, argparse, requests, shutil
from pathlib import Path
from typing import Optional, List, Tuple
import anthropic
import whisper

BASE_DIR   = Path(__file__).parent
OUTPUT_DIR = BASE_DIR / "output"
TEMP_DIR   = BASE_DIR / "_temp"
BROLL_DIR  = BASE_DIR / "_broll"
FONT_BOLD  = str(BASE_DIR / "fonts" / "Montserrat-ExtraBold.ttf")

PEXELS_KEY    = os.environ.get("PEXELS_API_KEY", "")
ANTHROPIC_KEY = os.environ.get("ANTHROPIC_API_KEY", "")

OUT_W = 1080
OUT_H = 1920
FPS   = 60

MAX_GAP = 0.28   # pausa acima disso é cortada
MIN_SEG = 1.0    # segmento abaixo disso é descartado
MAX_CUT = 6.0    # corte a cada 6s — ritmo pausado, sem jump cuts agressivos

MAX_CHARS_PER_LINE = 38  # para fontsize 55 em 1080px

VENC = ["-c:v", "libx264", "-crf", "22", "-preset", "fast",
        "-r", str(FPS), "-pix_fmt", "yuv420p"]
AENC = ["-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-ac", "2"]

NOISE_RE = re.compile(
    r'\b(agora corta|corta aqui|corta isso|coloca (o )?b.?roll|edita (isso|aqui)|'
    r'não não não|não não|tá tá|fica bom|vamos lá|vai vai|'
    r'de novo|faz de novo|deixa eu|como (eu )?posso|reformular|'
    r'espera|para para|calma|bom então|beleza|certo então|'
    r'pode cortar|pode tirar|tira isso|essa parte não|'
    r'começa de novo|vou repetir|deixa eu falar de novo|'
    r'não ficou bom|ficou legal|ficou ruim)\b',
    re.IGNORECASE
)


# ─── HELPERS ──────────────────────────────────────────────────────────────────

def run(cmd: list, label: str = "") -> subprocess.CompletedProcess:
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError(f"[{label}]\n{r.stderr[-800:]}")
    return r


def broll_duration(src: Path) -> float:
    p = subprocess.run(
        ["ffprobe", "-v", "quiet", "-show_entries", "format=duration",
         "-of", "csv=p=0", str(src)],
        capture_output=True, text=True
    )
    return float(p.stdout.strip() or "999")


def esc_dt(text: str) -> str:
    """Escapa texto para uso no filtro drawtext do FFmpeg."""
    return (text
            .replace("\\", "\\\\")
            .replace("'",  "\\'")
            .replace(":",  "\\:")
            .replace("%",  "\\%")
            .replace("[",  "\\[")
            .replace("]",  "\\]"))


# ─── 1. TRANSCRIÇÃO ───────────────────────────────────────────────────────────

def transcribe_video(video_path: Path) -> dict:
    cache = TEMP_DIR / f"{video_path.stem}_transcript.json"
    TEMP_DIR.mkdir(exist_ok=True)
    if cache.exists():
        print("\n[1/4] Transcrição em cache. Reutilizando...")
        return json.loads(cache.read_text())
    print(f"\n[1/4] Transcrevendo com Whisper (small)...")
    model  = whisper.load_model("small")
    result = model.transcribe(str(video_path), language="pt", word_timestamps=True)
    cache.write_text(json.dumps(result))
    print(f"      {len(result['segments'])} segmentos.")
    return result


# ─── 2. ANÁLISE COM CLAUDE ────────────────────────────────────────────────────

def analyze_transcript(transcript: dict, max_duration: int, num_clips: int) -> list:
    print("\n[2/4] Claude identificando tema e planejando clips...")

    seg_text = "".join(
        f"[{s['start']:.1f}s-{s['end']:.1f}s]: {s['text'].strip()}\n"
        for s in transcript["segments"]
    )

    prompt = f"""Você é um editor sênior de Reels para pequenos negócios brasileiros em PT-BR.

━━━ REGRA 1: FILTRAGEM OBRIGATÓRIA ━━━
Descarte COMPLETAMENTE qualquer fala onde o locutor:
- Fala COM O EDITOR ou com outra pessoa presente (conversa paralela)
- Dá instruções de edição: "corta aqui", "coloca b-roll", "essa parte sai"
- Faz meta-comentário sobre a gravação: "não vai ficar bom", "deixa eu reformular"
- Hesita, trava ou repete: "é...", "tipo assim", "não não", repetições
- Fala frase incompleta sem sentido autônomo
Só inclua fala DIRETA À CÂMERA, conteúdo completo e autossuficiente.

━━━ REGRA 2: SELEÇÃO DOS {num_clips} MELHORES CLIPS ━━━
Cada clip deve:
- Ter início com HOOK forte (dado, pergunta ou afirmação impactante)
- Ter desenvolvimento lógico e narrativa completa
- Terminar em ponto natural (não no meio de ideia)
- Duração máxima: {max_duration}s de fala válida

━━━ REGRA 3: SEGMENTOS COM B-ROLL ━━━
Divida cada clip alternando talking_head e broll a cada 4-8s.
O broll deve mostrar o produto/ambiente do negócio — keyword em inglês, MAX 3 palavras.

Tipos:
- "talking_head": hook ou argumentos centrais — locutor direto à câmera
- "broll": keyword do produto/local, ex: "paint cans shelf", "product display", "store interior"

━━━ TRANSCRIÇÃO ━━━
{seg_text}

Retorne APENAS o JSON abaixo, sem explicações:
{{
  "theme": "tema central em uma frase",
  "clips": [{{
    "start": 14.0,
    "end": 54.0,
    "title": "titulo curto",
    "segments": [
      {{"type": "talking_head", "start": 14.0, "end": 20.0}},
      {{"type": "broll", "start": 20.0, "end": 27.0, "keyword": "product shelf"}},
      {{"type": "talking_head", "start": 27.0, "end": 33.0}},
      {{"type": "broll", "start": 33.0, "end": 40.0, "keyword": "store interior"}},
      {{"type": "talking_head", "start": 40.0, "end": 54.0}}
    ]
  }}]
}}"""

    client = anthropic.Anthropic(api_key=ANTHROPIC_KEY)
    msg = client.messages.create(
        model="claude-sonnet-4-6", max_tokens=3000,
        messages=[{"role": "user", "content": prompt}]
    )
    raw = msg.content[0].text
    match = re.search(r'\{.*\}', raw, re.DOTALL)
    if not match:
        return []

    data  = json.loads(match.group())
    clips = data.get("clips", [])
    print(f"      Tema: {data.get('theme', '')}")
    print(f"      {len(clips)} clips:")
    for i, c in enumerate(clips, 1):
        br = sum(1 for s in c.get('segments', []) if s['type'] == 'broll')
        print(f"        {i}. [{c['start']:.0f}s→{c['end']:.0f}s | "
              f"{c['end']-c['start']:.0f}s] {c['title']} | {br} b-rolls")
    return clips


# ─── 3. REMOÇÃO DE SILÊNCIOS ──────────────────────────────────────────────────

def is_noise(text: str) -> bool:
    t = text.strip()
    if len(t) < 4:
        return True
    if NOISE_RE.search(t):
        return True
    if re.match(r'^[\W\d\s]+$', t):
        return True
    return False


def build_speech_intervals(transcript: dict, start: float, end: float
                           ) -> List[Tuple[float, float]]:
    all_words = []
    for seg in transcript["segments"]:
        if seg["end"] <= start or seg["start"] >= end:
            continue
        if is_noise(seg.get("text", "")):
            continue
        for w in seg.get("words") or []:
            ws = max(float(w.get("start", seg["start"])), start)
            we = min(float(w.get("end",   seg["end"])),   end)
            if we > ws + 0.05:
                all_words.append((ws, we))
        if not seg.get("words"):
            ws = max(seg["start"], start)
            we = min(seg["end"],   end)
            if we > ws + 0.05:
                all_words.append((ws, we))

    if not all_words:
        return [(start, end)]

    all_words.sort()
    merged = [[all_words[0][0], all_words[0][1]]]
    for ws, we in all_words[1:]:
        if ws - merged[-1][1] <= MAX_GAP:
            merged[-1][1] = max(merged[-1][1], we)
        else:
            merged.append([ws, we])

    result = []
    for s, e in merged:
        s2 = max(s - 0.03, start)
        e2 = min(e + 0.10, end)
        if e2 - s2 >= MIN_SEG:
            result.append((s2, e2))

    return result or [(start, end)]


# ─── 4. B-ROLL ────────────────────────────────────────────────────────────────

def fetch_broll(keyword: str, min_dur: float) -> Optional[Path]:
    BROLL_DIR.mkdir(exist_ok=True)
    slug   = re.sub(r'[^a-z0-9]', '_', keyword.lower())[:45]

    # Busca local primeiro (arquivos do próprio cliente)
    cached = list(BROLL_DIR.glob(f"{slug}*.mp4"))
    if cached:
        return cached[0]
    # Qualquer mp4 local sem keyword específica como fallback secundário
    all_local = list(BROLL_DIR.glob("*.mp4"))
    if all_local:
        import random
        return random.choice(all_local)

    # Fallback: Pexels (só se PEXELS_KEY disponível)
    if not PEXELS_KEY:
        print(f"         Sem b-roll local para '{keyword}' — usando talking head")
        return None

    headers = {"Authorization": PEXELS_KEY}
    for kw in [keyword, keyword.split()[0]]:
        for orientation in ["landscape", "portrait"]:
            try:
                r = requests.get(
                    "https://api.pexels.com/videos/search",
                    headers=headers,
                    params={"query": kw, "per_page": 15, "orientation": orientation},
                    timeout=15
                )
            except Exception:
                continue
            if r.status_code != 200:
                continue
            for video in r.json().get("videos", []):
                if video.get("duration", 0) < max(min_dur * 0.5, 2):
                    continue
                files  = video.get("video_files", [])
                chosen = next((f for f in files if f.get("quality") == "hd"
                               and f.get("width", 0) >= 720), None)
                if not chosen:
                    chosen = next((f for f in files if f.get("width", 0) >= 480), None)
                if not chosen and files:
                    chosen = files[0]
                if not chosen:
                    continue
                try:
                    dest = BROLL_DIR / f"{slug}_{video['id']}.mp4"
                    resp = requests.get(chosen["link"], stream=True, timeout=60)
                    with open(dest, "wb") as fp:
                        for chunk in resp.iter_content(8192):
                            fp.write(chunk)
                    print(f"         B-roll '{kw}' ({chosen.get('width')}x{chosen.get('height')})")
                    return dest
                except Exception:
                    continue

    print(f"         Sem b-roll para '{keyword}' — usando talking head")
    return None


# ─── 5. ENCODE ────────────────────────────────────────────────────────────────

def encode_fullscreen_th(src: Path, t_start: float, duration: float, out: Path):
    """Talking head full-screen 1080x1920, sem zoom."""
    vf = (f"crop=ih*9/16:ih:(iw-ih*9/16)/2:0,"
          f"scale={OUT_W}:{OUT_H},setsar=1,fps={FPS}")
    run([
        "ffmpeg", "-y",
        "-ss", str(t_start), "-i", str(src),
        "-t", str(duration),
        "-vf", vf,
    ] + VENC + AENC + [str(out)], label="th_full")


def encode_broll_fullscreen(broll_src: Path, th_src: Path,
                             th_t_start: float, duration: float, out: Path):
    """B-roll full-screen 1080x1920 sem moldura. Áudio do talking head."""
    avail = broll_duration(broll_src)
    loop  = avail < duration + 0.5

    vf = (f"crop=ih*9/16:ih:(iw-ih*9/16)/2:0,"
          f"scale={OUT_W}:{OUT_H},setsar=1,fps={FPS}")

    cmd = ["ffmpeg", "-y"]
    if loop:
        cmd += ["-stream_loop", "-1"]
    cmd += [
        "-i", str(broll_src),
        "-ss", str(th_t_start), "-i", str(th_src),
        "-t", str(duration),
        "-filter_complex", f"[0:v]{vf}[v]",
        "-map", "[v]", "-map", "1:a",
        "-t", str(duration),
    ] + VENC + AENC + [str(out)]
    run(cmd, label="broll_full")


# ─── 6. LEGENDAS (frase-a-frase) ─────────────────────────────────────────────

def collect_segments_for_timeline(transcript: dict, orig_start: float, orig_end: float,
                                   offset: float) -> list:
    """Mapeia segmentos Whisper para o timeline do clip (frase-a-frase)."""
    out = []
    for seg in transcript["segments"]:
        if seg["end"] <= orig_start or seg["start"] >= orig_end:
            continue
        if is_noise(seg.get("text", "")):
            continue
        text = seg["text"].strip()
        if not text:
            continue
        ws = offset + max(seg["start"] - orig_start, 0)
        we = offset + min(seg["end"]   - orig_start, orig_end - orig_start)
        if we > ws + 0.05:
            out.append({"text": text, "start": ws, "end": we})
    return out


def split_phrase(text: str, max_chars: int = MAX_CHARS_PER_LINE) -> list:
    """Divide frase longa em até 2 linhas equilibradas."""
    if len(text) <= max_chars:
        return [text]
    words = text.split()
    mid = len(words) // 2
    for offset in range(len(words) // 2 + 1):
        for i in [mid - offset, mid + offset]:
            if 0 < i < len(words):
                l1 = " ".join(words[:i])
                l2 = " ".join(words[i:])
                if len(l1) <= max_chars and len(l2) <= max_chars:
                    return [l1, l2]
    return [" ".join(words[:mid]), " ".join(words[mid:])]


def build_drawtext_filter(segments: list) -> str:
    """
    Legenda frase-a-frase estilo referência:
    - Fonte: Montserrat ExtraBold, 55px, branco
    - Outline preto 3px, sem fundo
    - Posição: inferior (~83% da altura)
    - Até 2 linhas por frase
    """
    if not segments:
        return "null"

    font     = esc_dt(FONT_BOLD)
    fontsize = 55
    border   = 3
    y_single = "(h-text_h)*0.83"
    y_line1  = "(h-text_h)*0.83-text_h-8"
    y_line2  = "(h-text_h)*0.83"

    parts = []
    for seg in segments:
        text = seg["text"].strip().strip(".,!?;:")
        if not text:
            continue
        t_s   = seg["start"]
        t_e   = seg["end"]
        lines = split_phrase(text)

        if len(lines) == 1:
            escaped = esc_dt(lines[0])
            parts.append(
                f"drawtext=fontfile='{font}'"
                f":text='{escaped}'"
                f":fontsize={fontsize}:fontcolor=white"
                f":x=(w-text_w)/2:y={y_single}"
                f":borderw={border}:bordercolor=black"
                f":enable='between(t,{t_s:.3f},{t_e:.3f})'"
            )
        else:
            for li, line in enumerate(lines):
                y       = y_line1 if li == 0 else y_line2
                escaped = esc_dt(line)
                parts.append(
                    f"drawtext=fontfile='{font}'"
                    f":text='{escaped}'"
                    f":fontsize={fontsize}:fontcolor=white"
                    f":x=(w-text_w)/2:y={y}"
                    f":borderw={border}:bordercolor=black"
                    f":enable='between(t,{t_s:.3f},{t_e:.3f})'"
                )

    return ",".join(parts) if parts else "null"


# ─── 7. MONTAGEM ──────────────────────────────────────────────────────────────

def seg_type_at(t: float, segments: list) -> Tuple[str, str]:
    for seg in segments:
        if seg["start"] <= t <= seg["end"]:
            return seg["type"], seg.get("keyword", "")
    return "talking_head", ""


def build_clip(video_path: Path, clip: dict, transcript: dict,
               idx: int, base: str) -> Path:
    segments = clip.get("segments") or [
        {"type": "talking_head", "start": clip["start"], "end": clip["end"]}
    ]

    speech  = build_speech_intervals(transcript, clip["start"], clip["end"])
    removed = (clip["end"] - clip["start"]) - sum(e - s for s, e in speech)
    print(f"      {len(speech)} blocos de fala | {removed:.1f}s removido")

    parts           = []
    subs_segments   = []
    timeline        = 0.0
    broll_cache: dict = {}

    for sp_s, sp_e in speech:
        midpoint       = (sp_s + sp_e) / 2
        stype, keyword = seg_type_at(midpoint, segments)

        chunks, cur = [], sp_s
        while cur < sp_e - 0.05:
            chunks.append((cur, min(cur + MAX_CUT, sp_e)))
            cur += MAX_CUT

        for chunk_s, chunk_e in chunks:
            dur      = chunk_e - chunk_s
            part_out = TEMP_DIR / f"{base}_c{idx}_{len(parts):04d}.mp4"

            if stype == "broll" and keyword:
                if keyword not in broll_cache:
                    broll_cache[keyword] = fetch_broll(keyword, dur)
                broll_src = broll_cache.get(keyword)
                if broll_src:
                    try:
                        encode_broll_fullscreen(broll_src, video_path,
                                                chunk_s, dur, part_out)
                    except Exception as e:
                        print(f"         b-roll falhou, usando TH: {str(e)[:60]}")
                        encode_fullscreen_th(video_path, chunk_s, dur, part_out)
                else:
                    encode_fullscreen_th(video_path, chunk_s, dur, part_out)
            else:
                encode_fullscreen_th(video_path, chunk_s, dur, part_out)

            subs_segments.extend(
                collect_segments_for_timeline(transcript, chunk_s, chunk_e, timeline)
            )
            timeline += dur
            parts.append(part_out)

    if not parts:
        raise RuntimeError("Nenhuma parte gerada")

    # Concatena partes
    raw = TEMP_DIR / f"{base}_c{idx}_raw.mp4"
    if len(parts) == 1:
        shutil.copy(parts[0], raw)
    else:
        inputs, fc_in = [], ""
        for i, p in enumerate(parts):
            inputs += ["-i", str(p)]
            fc_in  += f"[{i}:v][{i}:a]"
        run([
            "ffmpeg", "-y", *inputs,
            "-filter_complex", f"{fc_in}concat=n={len(parts)}:v=1:a=1[v][a]",
            "-map", "[v]", "-map", "[a]",
        ] + VENC + AENC + [str(raw)], label="concat")

    # Queima legendas frase-a-frase
    dt_vf = build_drawtext_filter(subs_segments)
    safe  = re.sub(r'[^a-zA-Z0-9_\-]', '_', clip['title'])[:30]
    out   = OUTPUT_DIR / f"{base}_reel{idx}_{safe}.mp4"

    run([
        "ffmpeg", "-y", "-i", str(raw),
        "-vf", dt_vf,
    ] + VENC + ["-c:a", "copy", str(out)], label="subs")

    for p in parts:
        p.unlink(missing_ok=True)
    raw.unlink(missing_ok=True)

    return out


# ─── 8. ORQUESTRAÇÃO ──────────────────────────────────────────────────────────

def process_video(video_path: str, max_duration: int = 60, num_clips: int = 3):
    vp = Path(video_path)
    if not vp.exists():
        sys.exit(f"Arquivo não encontrado: {vp}")

    TEMP_DIR.mkdir(exist_ok=True)
    OUTPUT_DIR.mkdir(exist_ok=True)

    transcript = transcribe_video(vp)
    clips      = analyze_transcript(transcript, max_duration, num_clips)
    if not clips:
        sys.exit("Nenhum clip selecionado.")

    base = vp.stem

    print(f"\n[3/4] Montando clips...")
    reel_paths = []
    for i, clip in enumerate(clips, 1):
        print(f"\n   Clip {i}/{len(clips)}: {clip['title']}")
        try:
            out = build_clip(vp, clip, transcript, i, base)
            reel_paths.append(out)
            print(f"      Salvo: {out.name}")
        except Exception as e:
            print(f"      Erro: {e}")

    if not reel_paths:
        sys.exit("Nenhum clip gerado.")

    if len(reel_paths) > 1:
        print(f"\n[4/4] Unindo {len(reel_paths)} Reels...")
        joined_out = OUTPUT_DIR / f"{base}_completo.mp4"
        inputs, fc_in = [], ""
        for i, p in enumerate(reel_paths):
            inputs += ["-i", str(p)]
            fc_in  += f"[{i}:v][{i}:a]"
        run([
            "ffmpeg", "-y", *inputs,
            "-filter_complex", f"{fc_in}concat=n={len(reel_paths)}:v=1:a=1[v][a]",
            "-map", "[v]", "-map", "[a]",
        ] + VENC + AENC + [str(joined_out)], label="join")
        print(f"      {joined_out.name}")
    else:
        print(f"\n[4/4] Clip único gerado.")

    print(f"\nPronto! {OUTPUT_DIR}\n")


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("video")
    p.add_argument("--num-clips",    type=int, default=3)
    p.add_argument("--max-duration", type=int, default=60)
    args = p.parse_args()
    process_video(args.video, args.max_duration, args.num_clips)
