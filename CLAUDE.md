# FitLab · memória do projeto

## Repositório padrão
- Use SEMPRE este repositório (`38alucardoso-crypto/repositorio`) para salvar skills, memória e arquivos de operações.
- O repositório antigo `fitlabsmrs/repo` foi abandonado: não usar mais.

## Negócio
FitLab: marmitas congeladas saudáveis para pessoas de 30 a 60 anos, com rotina corrida e maior poder aquisitivo (médicos, advogados, professores, empresários), que buscam comida saudável e praticidade.

## Onde está cada coisa
- Skills: `.claude/skills/`
- **Base da produção (fonte única):** `operacoes/producao/base/fitlab-base-completa.md`, com regras da casa, cardápio de 39 códigos, fatores de cocção, fichas técnicas rev. 29, modelos das folhas e personalizadas
- Folhas geradas a cada semana: `operacoes/producao/semanas/AAAA-MM-DD/`
- Rotina e aprendizados: `memoria/rotina.md`
- **Adesivos 80 x 30 mm (L42 Pro):** gerador em `adesivos/gerar_adesivo.py`, cardápio com nome e peso em `adesivos/cardapio.csv`, logo e QR Code em `adesivos/assets/`
- Skills de operações (feitas e próximas): `operacoes/README.md`
- Skills de marketing e vídeo: `marketing/README.md` (kit de vídeo em `marketing/video/kit/`, links das ferramentas em `marketing/video/FERRAMENTAS.md`)
- Diagnóstico da calculadora (por área, em horas): `memoria/diagnostico-calculadora.md`

## Ferramentas que o dono usa
- Trello: quadro "01 - Fit Lab." (listas de compras vão para lá, separadas em Carnes / Hortifrúti / Temperos / Restante)
- Google Drive: cardápio e planilhas
- Sistema de gestão: estoque de marmitas e relatório de vendas (estoque de insumos ainda é lançado à mão)

## Como trabalhar na produção
- O João manda o pedido da semana e eu devolvo as folhas prontas em PDF A4, anexadas: produção por dia, compras, montagem das personalizadas e adesivos, e também os adesivos prontos em PDF de cada dia, com fabricação = dia da produção e validade de 90 dias. Skill: `operacoes-lista-producao`.
- Estilo direto e técnico. Questionar e trazer soluções profissionais. Prioridade do produto: praticidade, comida saudável e economia, nessa ordem.
- Toda correção de fator ou regra atualiza a base e o histórico de fatores (§5), e vai em commit.
