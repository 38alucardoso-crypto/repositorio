# Marketing · FitLab

## Skills instaladas
### Vídeo (pacote importado em 11/12/2026)
Vieram de um pacote de skills de edição de vídeo de terceiros e foram adaptadas para a FitLab: caminhos apontando para `marketing/video/kit/`, menções à agência de origem trocadas e material de cliente da origem retirado.

| Skill | Para quê | Funciona aqui? |
|---|---|---|
| `roteiro-video` | Roteiro de Reels/Stories pronto para gravar | Sim |
| `cortar-reels` | Cortes de Reels a partir de um vídeo bruto longo | Sim, com Whisper instalado. O `editor.py` usa também a chave da Anthropic e a do Pexels |
| `legenda-queimada` | Legenda na tipografia da marca | Parcial: cita uma biblioteca da origem (`_shared/lib`) que não veio |
| `reels-com-fala` | Reel com fala, apoio a cada ~4 s e legenda contínua | Parcial: o plugin HyperFrames já está instalado; falta testar o kit |
| `reel-estilo-c` | Kinetic typography com punch de zoom | Parcial: os builds-modelo vieram sem o vídeo-base |
| `reel-lettering-cabeca` | Lettering "na cabeça" para vídeo de fala | Não na nuvem: o recorte usa o Vision do Mac; faltam as fontes Inter Display e os quadros de referência |
| `animar-foto` | Foto vira vídeo (Kling 2.5) | Não: depende de conta Magnific e de uma ponte que não veio |
| `remotion-best-practices` | Boas práticas do Remotion (público) | Sim, com `npx` |
| `video` | Produção de vídeo com IA e frameworks (público) | Sim, como guia |

### Plugins de vídeo e design (instalados em 14/12/2026)
HyperFrames, FFmpeg Skill, Anidoodle, Unslop, Impeccable, Taste Skill e Hallmark, como plugins do projeto (`.claude/settings.json`). Blender MCP, OpenScreen, Open Design e Real-ESRGAN dependem do computador do João.

Ferramentas, links dos GitHubs e como chamar cada uma: [`video/FERRAMENTAS.md`](video/FERRAMENTAS.md).

**O que ficou de fora do pacote:** os vídeos de referência (45 MB) e os quadros de referência do lettering, porque eram material da agência de origem; e o subagente de vídeo, porque dependia de peças da agência.

## Skill de marketing 1.0 (em andamento)
Opções levantadas a partir do diagnóstico e da rotina (ver `memoria/diagnostico-calculadora.md`):
1. Post/reels a partir de uma ideia solta (diagnóstico: conteúdo para redes, ~3 h/semana). **Recomendada.**
2. Material técnico/didático (~1 h 25 min/semana).
3. Campanha da semana para clientes no WhatsApp/e-mail (~45 min/semana).
