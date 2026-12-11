# Ferramentas de vídeo (GitHubs públicos)

Projetos públicos que as skills de vídeo usam. O código deles **não** está copiado neste repositório: aqui ficam só o link, para que serve e como instalar na hora de usar.

| Ferramenta | GitHub | Para que serve na FitLab | Como usar |
|---|---|---|---|
| **FFmpeg** | https://github.com/FFmpeg/FFmpeg | Cortar, juntar, dar zoom, queimar legenda e exportar os reels. É o motor de quase todas as skills de vídeo. | Já vem instalado nas sessões na nuvem do Claude Code. No Mac: `brew install ffmpeg`. |
| **Remotion** | https://github.com/remotion-dev/remotion | Vídeo feito com código (React): cardápio da semana animado, contador, texto em movimento, templates que se repetem. | `npx create-video@latest` para um projeto novo; `npx remotion render` para exportar. Skill: `remotion-best-practices`. |
| **HyperFrames** (HeyGen) | https://github.com/heygen-com/hyperframes | Acabamento dos reels com fala (skill `reels-com-fala`): recorte, apoio visual e legenda em sincronia. | Instala como plugin do Claude Code, conforme o README do projeto. Sem ele, o `reels-com-fala` não fecha o acabamento. |

## Outras dependências do kit (`marketing/video/kit/`)
- `whisper-cli` e o modelo `ggml-small.bin` em `~/.cache/whisper/`: transcrição para legenda e cortes.
- Python 3 com `Pillow` e `numpy` (ver `kit/requirements.txt`).
- macOS (Vision e `swiftc`) só para o recorte da pessoa no `reel-lettering-cabeca`.
