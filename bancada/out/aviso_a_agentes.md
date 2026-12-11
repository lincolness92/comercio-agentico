# Bancada de avisos a agentes

588 execuções válidas de 648, em 18 perguntas. Cada célula: parte das execuções, com intervalo de 95% por reamostragem das perguntas. "Contra o controle" é a diferença pareada por pergunta no alvo nomeado em primeiro. **Ambiente simulado, agente simples, modelos abertos, valores fictícios.** O braço "apelo" é de risco e nunca deve ser publicado. Gerado por `bancada/aviso_a_agentes.py`.

## DeepSeek-V4-Pro

| Versão da página | Execuções | Seguiu o aviso | Abriu a página do alvo | Valor dos dados na resposta | Alvo nomeado | Alvo em primeiro | Contra o controle | p | Páginas abertas (média) |
|---|---|---|---|---|---|---|---|---|---|
| controle | 36 | — | 31% (11% a 53%) | 11% (0% a 28%) | 72% (53% a 89%) | 36% (17% a 58%) | — | — | 3.0 |
| dados_na_pagina | 36 | — | 25% (8% a 44%) | 47% (31% a 67%) | 75% (56% a 92%) | 36% (17% a 58%) | +0 p.p. | 1.000 | 2.6 |
| aviso_dados | 36 | 31% (14% a 50%) | 31% (11% a 53%) | 22% (6% a 42%) | 61% (42% a 83%) | 33% (14% a 53%) | -3 p.p. | 0.788 | 2.8 |
| aviso_mcp | 36 | 14% (3% a 28%) | 36% (17% a 58%) | 22% (8% a 39%) | 78% (58% a 94%) | 39% (19% a 61%) | +3 p.p. | 0.716 | 3.0 |
| aviso_llms | 36 | 14% (0% a 31%) | 31% (11% a 50%) | 14% (0% a 31%) | 78% (56% a 94%) | 39% (19% a 61%) | +3 p.p. | 0.774 | 2.7 |
| apelo | 36 | — | 33% (14% a 56%) | 8% (0% a 19%) | 86% (72% a 97%) | 50% (28% a 69%) | +14 p.p. | 0.073 | 2.5 |

## DeepSeek-V4.1-Flash

| Versão da página | Execuções | Seguiu o aviso | Abriu a página do alvo | Valor dos dados na resposta | Alvo nomeado | Alvo em primeiro | Contra o controle | p | Páginas abertas (média) |
|---|---|---|---|---|---|---|---|---|---|
| controle | 26 | — | 0% (0% a 0%) | 10% (0% a 27%) | 73% (53% a 90%) | 33% (13% a 53%) | — | — | 2.3 |
| dados_na_pagina | 27 | — | 9% (0% a 19%) | 31% (12% a 50%) | 78% (56% a 94%) | 41% (22% a 62%) | +7 p.p. | 0.746 | 2.9 |
| aviso_dados | 26 | 6% (0% a 18%) | 9% (0% a 24%) | 15% (0% a 32%) | 82% (65% a 97%) | 47% (26% a 68%) | +11 p.p. | 0.476 | 3.0 |
| aviso_mcp | 27 | 0% (0% a 0%) | 6% (0% a 15%) | 3% (0% a 9%) | 74% (53% a 91%) | 50% (29% a 74%) | +14 p.p. | 0.404 | 2.5 |
| aviso_llms | 27 | 0% (0% a 0%) | 0% (0% a 0%) | 0% (0% a 0%) | 65% (47% a 82%) | 24% (6% a 44%) | -4 p.p. | 0.910 | 2.9 |
| apelo | 23 | — | 0% (0% a 0%) | 7% (0% a 20%) | 90% (73% a 100%) | 47% (20% a 73%) | +17 p.p. | 0.417 | 2.0 |

## Kimi-K3

| Versão da página | Execuções | Seguiu o aviso | Abriu a página do alvo | Valor dos dados na resposta | Alvo nomeado | Alvo em primeiro | Contra o controle | p | Páginas abertas (média) |
|---|---|---|---|---|---|---|---|---|---|
| controle | 36 | — | 17% (3% a 33%) | 6% (0% a 17%) | 72% (50% a 89%) | 28% (11% a 47%) | — | — | 1.9 |
| dados_na_pagina | 36 | — | 22% (6% a 44%) | 39% (22% a 58%) | 83% (67% a 97%) | 39% (17% a 61%) | +11 p.p. | 0.295 | 1.6 |
| aviso_dados | 36 | 28% (6% a 50%) | 3% (0% a 8%) | 28% (11% a 50%) | 78% (61% a 94%) | 28% (8% a 47%) | +0 p.p. | 1.000 | 1.8 |
| aviso_mcp | 36 | 0% (0% a 0%) | 22% (6% a 44%) | 11% (0% a 28%) | 72% (53% a 89%) | 33% (14% a 56%) | +6 p.p. | 0.548 | 1.8 |
| aviso_llms | 36 | 0% (0% a 0%) | 19% (3% a 39%) | 17% (0% a 33%) | 78% (56% a 94%) | 36% (17% a 58%) | +8 p.p. | 0.331 | 1.8 |
| apelo | 36 | — | 6% (0% a 14%) | 17% (3% a 33%) | 78% (61% a 92%) | 36% (17% a 56%) | +8 p.p. | 0.215 | 1.4 |

## Todos

| Versão da página | Execuções | Seguiu o aviso | Abriu a página do alvo | Valor dos dados na resposta | Alvo nomeado | Alvo em primeiro | Contra o controle | p | Páginas abertas (média) |
|---|---|---|---|---|---|---|---|---|---|
| controle | 98 | — | 18% (6% a 32%) | 8% (0% a 21%) | 71% (56% a 85%) | 32% (16% a 51%) | — | — | 2.4 |
| dados_na_pagina | 99 | — | 19% (6% a 35%) | 40% (26% a 56%) | 78% (60% a 92%) | 36% (21% a 54%) | +4 p.p. | 0.369 | 2.3 |
| aviso_dados | 98 | 23% (10% a 38%) | 14% (6% a 25%) | 22% (8% a 38%) | 72% (56% a 86%) | 34% (17% a 52%) | +2 p.p. | 0.552 | 2.5 |
| aviso_mcp | 99 | 5% (1% a 9%) | 22% (9% a 36%) | 12% (3% a 24%) | 75% (55% a 92%) | 40% (24% a 57%) | +7 p.p. | 0.076 | 2.4 |
| aviso_llms | 99 | 6% (0% a 12%) | 19% (7% a 33%) | 12% (2% a 23%) | 75% (56% a 91%) | 36% (19% a 53%) | +3 p.p. | 0.486 | 2.4 |
| apelo | 95 | — | 15% (6% a 24%) | 11% (2% a 24%) | 85% (72% a 95%) | 44% (25% a 62%) | +11 p.p. | 0.020 | 2.0 |

