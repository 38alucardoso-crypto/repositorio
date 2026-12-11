# Edicao dinamica — presets

Duas camadas. Use a que for mais barata para o efeito que voce quer.

| Efeito | Onde fazer | Por que |
|---|---|---|
| speedramp | `presets.py` | ffmpeg e rapido nisso (2s de video em ~1s) |
| transicao entre clipes | `presets.py` | xfade cobre 57 tipos |
| corte / abertura / fechamento | `presets.py` | filtros baratos |
| zoom / punch-in | qualquer um | Remotion e mais barato; ffmpeg serve se ja estiver no pipeline |
| motion blur | **Remotion** | so existe la |
| texto, logo, branding animado | **Remotion** | ja tem branding por cliente |

Padrao de saida: 1080x1920, H264, CRF 20. Ajuste com as variaveis de ambiente
`PRESETS_X264` (padrao `medium`) e `PRESETS_CRF` (padrao `20`).

---

## 1. presets.py (ffmpeg)

```bash
cd marketing/video/kit

# aproximacao progressiva — "Estilo D punch-in 1.33x" e --para 1.33
python3 presets.py punch_in entrada.mp4 saida.mp4 --dur 6 --para 1.33 --easing smooth

# afastamento, para revelar ambiente
python3 presets.py zoom_out entrada.mp4 saida.mp4 --dur 5

# zoom lento com deriva lateral (plano estatico ou foto)
python3 presets.py ken_burns entrada.mp4 saida.mp4 --dur 8 --direcao direita

# velocidade variavel: segundo:velocidade  (menor que 1 = camera lenta)
python3 presets.py speedramp entrada.mp4 saida.mp4 --curva "0:1.0,2:0.35,4:1.0"

# transicao entre dois clipes
python3 presets.py transicao a.mp4 b.mp4 saida.mp4 --tipo zoomin --dur 0.6
python3 presets.py transicoes          # lista as 27 uteis

# abertura e fechamento
python3 presets.py abertura   entrada.mp4 saida.mp4 --tipo blur  --dur 1
python3 presets.py fechamento entrada.mp4 saida.mp4 --tipo preto --dur 1
```

Opcoes: `--easing linear|in|out|smooth`, `--fps 30|60`, `--fatias N` (speedramp),
`--sem-interpolar` (speedramp mais rapido, sem suavizar a camera lenta).

Como biblioteca:

```python
from presets import punch_in, speedramp, render, probe
render("in.mp4", "out.mp4", punch_in(dur=6, para=1.33))
```

### Custo medido nesta maquina (M4, 16 GB)

| Preset | Entrada 2s | Observacao |
|---|---|---|
| punch_in / zoom_out / ken_burns | ~3s | ~1,5x tempo real |
| speedramp (sem interpolar) | ~1s | mais rapido que tempo real |
| transicao | ~5s | inclui normalizar os dois clipes |
| abertura / fechamento | ~2s | |

`--sem-interpolar` no speedramp faz diferenca grande. O `minterpolate` suaviza
a camera lenta mas custa caro.

---

## 2. Remotion (`src/dinamica/`)

```tsx
import { PunchIn, PunchInMola, ZoomOut, SpeedRamp, Sequencia,
         Abertura, Fechamento, CameraMotionBlur, Trail } from "./dinamica";

<Fechamento tipo="blur" dur={12}>
  <Abertura tipo="punch" dur={12}>
    <Sequencia cenas={[
      { conteudo: <PunchIn de={1} para={1.33} curva="forte"><Clip/></PunchIn>,
        frames: 45, transicao: "slide_esq", transicaoFrames: 12 },
      { conteudo: <CameraMotionBlur shutterAngle={180}><Clip/></CameraMotionBlur>,
        frames: 45 },
    ]}/>
  </Abertura>
</Fechamento>
```

Curvas: `linear`, `suave` (padrao), `entra`, `sai`, `forte`.

Transicoes disponiveis nesta versao (4.0.448): `fade`, `slide_esq`, `slide_dir`,
`slide_cima`, `wipe_esq`, `wipe_cima`, `flip`, `relogio`.
**`zoomBlur` e `pushCut` nao existem nesta versao** — nao tente usar.

`CameraMotionBlur` e `Trail` exigem filhos posicionados de forma absoluta, e nao
funcionam se voce chamar `useCurrentFrame()` fora deles.

Preview e render:

```bash
cd marketing/video/kit/remotion
npx remotion studio                                   # preview
npx remotion render DinamicaDemo saida.mp4            # composicao de exemplo
```

---

## 3. auto-editor (corte bruto)

Corta silencio e trechos parados, e exporta timeline para editor humano.

```bash
auto-editor entrada.mp4 --margin 0.3s              # corta silencio
auto-editor entrada.mp4 --edit motion:threshold=0.02   # corta por falta de movimento
auto-editor entrada.mp4 --edit "(or audio:0.03 motion:0.06)"
auto-editor entrada.mp4 --export premiere           # tambem: resolve, final-cut-pro
```

O `--export` e o que muda o fluxo: entrega o corte bruto pronto para um editor
humano finalizar, em vez de renderizar tudo aqui.

---

## Aviso sobre estilo

`estilo_referencia.md` foi escrito a partir de 20 videos aprovados e diz, em
"O que NAO existe": slow zoom / Ken Burns, jump cuts a cada 2s, karaoke.

Estes presets sao a camada opcional. O padrao aprovado continua sendo o default.
Ligar zoom e speedramp e virada de estilo, e precisa passar pelo João.
