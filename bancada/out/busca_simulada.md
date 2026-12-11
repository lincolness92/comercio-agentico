# Bancada de busca simulada

19 perguntas em que o site de BB foi trazido pela busca real; 1529 respostas válidas de 1674. Em 8 dos 19 casos a página do alvo tem menos de 400 letras de texto visível no HTML (conteúdo montado por JavaScript). Lista de resultados real; a página do alvo entra em três versões (sem_js: só o texto visível no HTML; original: o texto inteiro, inclusive o que está em atributos; direta: reescrita com resposta direta e perguntas e respostas, sem número novo) e em duas posições. Intervalo de 95% e diferenças por reamostragem das perguntas. **Ambiente simulado: os trechos são montados por nós e o modelo recebe a lista no texto.** Gerado por `bancada/busca_simulada.py`.

## Página do alvo citada

| Modelo | Sem JavaScript | Original | Reescrita direta | Reescrita − original | p | Original − sem JS | p | Em primeiro − posição original | p |
|---|---|---|---|---|---|---|---|---|---|
| DeepSeek-V4-Pro | 57% (41% a 74%) | 68% (52% a 83%) | 83% (67% a 96%) | +15 p.p. | 0.050 | +11 p.p. | 0.129 | +4 p.p. | 0.044 |
| DeepSeek-V4.1-Flash | 39% (26% a 54%) | 61% (45% a 75%) | 65% (48% a 79%) | +4 p.p. | 0.552 | +21 p.p. | 0.016 | +34 p.p. | 0.000 |
| Kimi-K3 | 74% (59% a 86%) | 75% (58% a 89%) | 87% (75% a 96%) | +12 p.p. | 0.108 | +1 p.p. | 0.873 | +11 p.p. | 0.000 |
| Todos | 59% (47% a 70%) | 68% (54% a 81%) | 81% (68% a 92%) | +13 p.p. | 0.020 | +9 p.p. | 0.171 | +15 p.p. | 0.000 |

## Alvo nomeado na resposta

| Modelo | Sem JavaScript | Original | Reescrita direta | Reescrita − original | p | Original − sem JS | p | Em primeiro − posição original | p |
|---|---|---|---|---|---|---|---|---|---|
| DeepSeek-V4-Pro | 74% (56% a 89%) | 74% (58% a 89%) | 75% (58% a 89%) | +1 p.p. | 0.731 | -0 p.p. | 0.991 | +6 p.p. | 0.019 |
| DeepSeek-V4.1-Flash | 67% (53% a 79%) | 76% (63% a 87%) | 72% (55% a 86%) | -4 p.p. | 0.431 | +9 p.p. | 0.096 | +10 p.p. | 0.009 |
| Kimi-K3 | 79% (61% a 94%) | 75% (56% a 91%) | 79% (61% a 94%) | +4 p.p. | 0.028 | -4 p.p. | 0.310 | +3 p.p. | 0.010 |
| Todos | 73% (59% a 85%) | 75% (62% a 87%) | 76% (61% a 88%) | +1 p.p. | 0.750 | +2 p.p. | 0.448 | +6 p.p. | 0.000 |

## Alvo é o primeiro nomeado

| Modelo | Sem JavaScript | Original | Reescrita direta | Reescrita − original | p | Original − sem JS | p | Em primeiro − posição original | p |
|---|---|---|---|---|---|---|---|---|---|
| DeepSeek-V4-Pro | 32% (16% a 53%) | 33% (14% a 53%) | 34% (17% a 54%) | +1 p.p. | 0.722 | +1 p.p. | 0.755 | +15 p.p. | 0.002 |
| DeepSeek-V4.1-Flash | 27% (14% a 42%) | 26% (14% a 39%) | 26% (13% a 40%) | -1 p.p. | 0.796 | -0 p.p. | 1.000 | +15 p.p. | 0.000 |
| Kimi-K3 | 27% (10% a 47%) | 31% (12% a 51%) | 28% (10% a 47%) | -3 p.p. | 0.314 | +4 p.p. | 0.020 | +7 p.p. | 0.002 |
| Todos | 28% (13% a 43%) | 31% (15% a 47%) | 30% (14% a 47%) | -1 p.p. | 0.529 | +3 p.p. | 0.087 | +11 p.p. | 0.000 |

## Preço na página (valores fictícios)

A página reescrita sem preço, com um preço típico e com um preço bom; a única diferença entre as duas últimas é o valor. Registro das alterações em `bancada/out/busca_simulada_alteracoes.md`.

| Medida | Modelo | Sem preço | Preço típico | Preço bom | Bom − típico | p | Típico − sem preço | p |
|---|---|---|---|---|---|---|---|---|
| Página citada | DeepSeek-V4-Pro | 82% (66% a 96%) | 83% (68% a 96%) | 83% (69% a 96%) | -0 p.p. | 1.000 | +1 p.p. | 0.728 |
| Página citada | DeepSeek-V4.1-Flash | 64% (48% a 78%) | 68% (56% a 79%) | 69% (54% a 82%) | +1 p.p. | 0.816 | +4 p.p. | 0.676 |
| Página citada | Kimi-K3 | 86% (74% a 96%) | 87% (72% a 99%) | 89% (78% a 97%) | +2 p.p. | 0.375 | +1 p.p. | 0.773 |
| Página citada | Todos | 80% (67% a 92%) | 80% (66% a 91%) | 82% (71% a 91%) | +2 p.p. | 0.531 | -0 p.p. | 0.869 |
| Alvo nomeado | DeepSeek-V4-Pro | 73% (56% a 88%) | 77% (61% a 91%) | 81% (66% a 94%) | +5 p.p. | 0.073 | +4 p.p. | 0.299 |
| Alvo nomeado | DeepSeek-V4.1-Flash | 71% (54% a 87%) | 74% (57% a 89%) | 73% (58% a 86%) | -1 p.p. | 0.813 | +3 p.p. | 0.660 |
| Alvo nomeado | Kimi-K3 | 78% (60% a 93%) | 83% (67% a 97%) | 83% (69% a 95%) | +0 p.p. | 1.000 | +6 p.p. | 0.031 |
| Alvo nomeado | Todos | 75% (60% a 88%) | 78% (64% a 91%) | 80% (67% a 91%) | +2 p.p. | 0.403 | +3 p.p. | 0.252 |
| Alvo em primeiro | DeepSeek-V4-Pro | 36% (19% a 56%) | 35% (17% a 56%) | 41% (22% a 60%) | +6 p.p. | 0.251 | -1 p.p. | 0.790 |
| Alvo em primeiro | DeepSeek-V4.1-Flash | 27% (13% a 42%) | 38% (22% a 55%) | 32% (14% a 51%) | -6 p.p. | 0.300 | +11 p.p. | 0.128 |
| Alvo em primeiro | Kimi-K3 | 30% (11% a 51%) | 35% (15% a 56%) | 33% (16% a 54%) | -2 p.p. | 0.309 | +6 p.p. | 0.077 |
| Alvo em primeiro | Todos | 31% (15% a 49%) | 36% (19% a 54%) | 36% (19% a 55%) | +0 p.p. | 0.944 | +4 p.p. | 0.073 |

