# Ferramentas de vídeo e design (GitHubs públicos)

O código delas **não** está copiado aqui. As que rodam na nuvem estão instaladas como **plugins do Claude Code no escopo do projeto** (declaradas em `.claude/settings.json`), então toda sessão nova neste repositório já abre com elas. As que dependem de programa no computador ficam com o passo a passo para instalar na sua máquina.

Instalado em 14/12/2026, seguindo o README de cada projeto.

## Instaladas no projeto (funcionam na nuvem)
| # | Ferramenta | GitHub | Para que serve na FitLab | Como chamar |
|---|---|---|---|---|
| 1 | **HyperFrames** (HeyGen) | https://github.com/heygen-com/hyperframes | Página web vira vídeo animado; acabamento do `reels-com-fala` | `/hyperframes` ou "faça um vídeo com HyperFrames". CLI: `npx hyperframes` |
| 10 | **FFmpeg Skill** | https://github.com/kajisho5/ffmpeg-skill | Corte, legenda, áudio e exportação de reels | Peça "corta/legenda/exporta este vídeo". Checagem: `npx ffmpeg-skill doctor` |
| 6 | **Anidoodle** | https://github.com/alexgreensh/anidoodle | Ilustração e animação com cara de desenho à mão (explicativos, stories) | `/anidoodle` |
| 7 | **Unslop** | https://github.com/heydamir/unslop | Tira a cara genérica de telas e peças feitas por IA | `/unslop` |
| 11 | **Impeccable** | https://github.com/pbakaus/impeccable | Acha e corrige erro de design e hierarquia visual | `/impeccable` |
| 12 | **Taste Skill** | https://github.com/Leonxlnx/taste-skill | Senso estético e direção de arte para o agente | `/taste-skill:design-taste-frontend` |
| 13 | **Hallmark** | https://github.com/Nutlope/hallmark | Design original, com cara de feito por gente | `/hallmark:hallmark <pedido>` |

Observação do HyperFrames: na instalação, os arquivos grandes (Git LFS) e os pacotes do plugin não foram baixados. A CLI (`npx hyperframes`) funciona; se alguma parte falhar, rodar `git -C ~/.claude/plugins/marketplaces/hyperframes lfs pull`.

## Já cobertas sem instalar nada
| # | Ferramenta | GitHub | Situação |
|---|---|---|---|
| 2 | **Remotion** | https://github.com/remotion-dev/remotion | Skill `remotion-best-practices` já instalada em `.claude/skills/`. Projeto novo: `npx create-video@latest`. Skills oficiais atualizadas: `npx skills add remotion-dev/skills` |
| 3 | **Three.js** | https://github.com/mrdoob/three.js | É uma biblioteca, não uma skill: entra em cada projeto com `npm install three` (ou `import * as THREE from 'three'`). Usar junto com Remotion/HyperFrames para cenas 3D |
| – | **FFmpeg** | https://github.com/FFmpeg/FFmpeg | Já vem instalado na nuvem. Mac: `brew install ffmpeg` |

## Precisam do seu computador (não rodam na nuvem)
| # | Ferramenta | GitHub | Por quê | Como instalar na sua máquina |
|---|---|---|---|---|
| 4 | **Blender MCP** | https://github.com/ahujasid/mcp-for-blender | A IA controla o Blender aberto no seu computador | Instale o Blender 3.0+, rode o instalador do README (`install.sh` no Mac/Linux, `install.ps1` no Windows), feche e abra o Claude, abra o Blender. No Claude Code: `/plugin marketplace add ahujasid/mcp-for-blender` e `/plugin install mcp-for-blender@mcp-for-blender` |
| 5 | **OpenScreen** | https://github.com/getopenscreen/openscreen | Grava a sua tela; é um app de desktop | Baixe o app em getopenscreen.com. Plugin: `/plugin marketplace add getopenscreen/openscreen` e `/plugin install openscreen@openscreen` |
| 9 | **Open Design** | https://github.com/nexu-io/open-design | Estúdio de design local, servido pelo programa `od` | Baixe o app de desktop (Mac/Windows) no README. Plugin: `/plugin marketplace add nexu-io/open-design` e `/plugin install open-design@open-design` |
| 8 | **Real-ESRGAN** | https://github.com/xinntao/Real-ESRGAN | Aumenta a resolução; precisa de placa de vídeo para ser rápido | Baixe o executável portátil do README (Windows/Linux/Mac) e rode `realesrgan-ncnn-vulkan -i foto.jpg -o foto_4x.png`. Na nuvem dá para rodar em Python (`pip install realesrgan`), mas é lento sem GPU: instalar só quando houver um trabalho |

## Dependências do kit antigo (`marketing/video/kit/`)
- `whisper-cli` e o modelo `ggml-small.bin` em `~/.cache/whisper/`: transcrição para legenda e cortes.
- Python 3 com `Pillow` e `numpy` (ver `kit/requirements.txt`).
- macOS (Vision e `swiftc`) só para o recorte da pessoa no `reel-lettering-cabeca`.
