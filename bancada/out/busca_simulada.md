# Bancada de busca simulada

19 perguntas em que o site de BB foi trazido pela busca real; 934 respostas válidas de 1026. Em 8 dos 19 casos a página do alvo tem menos de 400 letras de texto visível no HTML (conteúdo montado por JavaScript). Lista de resultados real; a página do alvo entra em três versões (sem_js: só o texto visível no HTML; original: o texto inteiro, inclusive o que está em atributos; direta: reescrita com resposta direta e perguntas e respostas, sem número novo) e em duas posições. Intervalo de 95% e diferenças por reamostragem das perguntas. **Ambiente simulado: os trechos são montados por nós e o modelo recebe a lista no texto.** Gerado por `bancada/busca_simulada.py`.

## Página do alvo citada

| Modelo | Sem JavaScript | Original | Reescrita direta | Reescrita − original | p | Original − sem JS | p | Em primeiro − posição original | p |
|---|---|---|---|---|---|---|---|---|---|
| DeepSeek-V4-Pro | 57% (41% a 74%) | 68% (52% a 83%) | 83% (67% a 96%) | +15 p.p. | 0.050 | +11 p.p. | 0.129 | +6 p.p. | 0.087 |
| DeepSeek-V4.1-Flash | 39% (26% a 54%) | 61% (45% a 75%) | 65% (48% a 79%) | +4 p.p. | 0.552 | +21 p.p. | 0.016 | +27 p.p. | 0.000 |
| Kimi-K3 | 74% (59% a 86%) | 75% (58% a 89%) | 87% (75% a 96%) | +12 p.p. | 0.108 | +1 p.p. | 0.873 | +18 p.p. | 0.000 |
| Todos | 59% (47% a 70%) | 68% (54% a 81%) | 81% (68% a 92%) | +13 p.p. | 0.020 | +9 p.p. | 0.171 | +17 p.p. | 0.000 |

## Alvo nomeado na resposta

| Modelo | Sem JavaScript | Original | Reescrita direta | Reescrita − original | p | Original − sem JS | p | Em primeiro − posição original | p |
|---|---|---|---|---|---|---|---|---|---|
| DeepSeek-V4-Pro | 74% (56% a 89%) | 74% (58% a 89%) | 75% (58% a 89%) | +1 p.p. | 0.731 | -0 p.p. | 0.991 | +4 p.p. | 0.179 |
| DeepSeek-V4.1-Flash | 67% (53% a 79%) | 76% (63% a 87%) | 72% (55% a 86%) | -4 p.p. | 0.431 | +9 p.p. | 0.096 | +11 p.p. | 0.083 |
| Kimi-K3 | 79% (61% a 94%) | 75% (56% a 91%) | 79% (61% a 94%) | +4 p.p. | 0.028 | -4 p.p. | 0.310 | +4 p.p. | 0.023 |
| Todos | 73% (59% a 85%) | 75% (62% a 87%) | 76% (61% a 88%) | +1 p.p. | 0.750 | +2 p.p. | 0.448 | +6 p.p. | 0.001 |

## Alvo é o primeiro nomeado

| Modelo | Sem JavaScript | Original | Reescrita direta | Reescrita − original | p | Original − sem JS | p | Em primeiro − posição original | p |
|---|---|---|---|---|---|---|---|---|---|
| DeepSeek-V4-Pro | 32% (16% a 53%) | 33% (14% a 53%) | 34% (17% a 54%) | +1 p.p. | 0.722 | +1 p.p. | 0.755 | +14 p.p. | 0.022 |
| DeepSeek-V4.1-Flash | 27% (14% a 42%) | 26% (14% a 39%) | 26% (13% a 40%) | -1 p.p. | 0.796 | -0 p.p. | 1.000 | +19 p.p. | 0.000 |
| Kimi-K3 | 27% (10% a 47%) | 31% (12% a 51%) | 28% (10% a 47%) | -3 p.p. | 0.314 | +4 p.p. | 0.020 | +8 p.p. | 0.002 |
| Todos | 28% (13% a 43%) | 31% (15% a 47%) | 30% (14% a 47%) | -1 p.p. | 0.529 | +3 p.p. | 0.087 | +13 p.p. | 0.000 |

