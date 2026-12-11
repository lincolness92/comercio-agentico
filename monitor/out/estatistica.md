# Estatística do monitor (api_web)

178 respostas válidas, 51 perguntas, 2 assistentes. Intervalos de 95% por reamostragem das perguntas (2000 reamostras, semente 7). Gerado por `monitor/estatistica.py`; não editar à mão.

## 1. Em quantas respostas BB aparece

| Assistente | Respostas | Perguntas | Aparece | IC 95% | Em primeiro | IC 95% |
|---|---|---|---|---|---|---|
| ChatGPT (gpt-6.2-astra) | 84 | 42 | 31% | 19% a 44% | 29% | 17% a 42% |
| ChatGPT (gpt-6.2-sol) | 94 | 51 | 37% | 25% a 50% | 25% | 14% a 37% |

As dez instituições mais citadas, somando os assistentes:

| Instituição | Aparece | IC 95% |
|---|---|---|
| BB | 32% | 22% a 44% |
| Itaú | 17% | 9% a 27% |
| Caixa | 13% | 5% a 23% |
| Nubank | 8% | 2% a 16% |
| Sicredi | 9% | 2% a 17% |
| Inter | 9% | 2% a 17% |
| BNDES | 5% | 0% a 12% |
| BTG | 5% | 0% a 12% |
| Porto | 7% | 1% a 14% |
| Santander | 4% | 1% a 9% |

## 2. Diferença entre assistentes na citação de BB

Pareada por pergunta. O valor-p ajustado (Holm) corrige o fato de haver várias comparações.

| A | B | Perguntas comuns | A − B | p | p ajustado |
|---|---|---|---|---|---|
| ChatGPT (gpt-6.2-astra) | ChatGPT (gpt-6.2-sol) | 42 | -12 p.p. | 0.030 | 0.030 |

## 3. Cobertura: quanto as repetições já mostraram

Para cada pergunta com duas ou mais respostas do mesmo assistente, o estimador Chao2 projeta quantas marcas e sites diferentes apareceriam com repetições sem fim. Cobertura = observado ÷ estimado, somando as perguntas. Com poucas repetições por pergunta a estimativa é grosseira e tende a subestimar o que falta.

| Assistente | O quê | Perguntas | Repetições (mediana) | Observado | Estimado | Cobertura |
|---|---|---|---|---|---|---|
| ChatGPT (gpt-6.2-astra) | marcas no texto | 37 | 2 | 76 | 82 | 93% |
| ChatGPT (gpt-6.2-astra) | sites citados | 42 | 2 | 129 | 154 | 84% |
| ChatGPT (gpt-6.2-sol) | marcas no texto | 41 | 2 | 116 | 125 | 93% |
| ChatGPT (gpt-6.2-sol) | sites citados | 42 | 2 | 160 | 182 | 88% |
| ChatGPT (gpt-6.2-sol) | sites trazidos pela busca | 1 | 2 | 22 | 29 | 77% |

## 4. Funil por instituição (respostas com rastro da busca)

94 respostas com rastro. Cada coluna conta respostas; uma instituição pode ser citada sem ter sido nomeada na consulta. Só entram instituições com endereço em `dominios.json`.

| Instituição | Nomeada na consulta | Site trazido | Site citado | Nome no texto | Trazido e não citado |
|---|---|---|---|---|---|
| BB | 40 | 35 | 21 | 34 | 14 |
| Caixa | 10 | 27 | 6 | 14 | 21 |
| Itaú | 25 | 19 | 7 | 18 | 12 |
| Inter | 8 | 11 | 7 | 8 | 4 |
| Santander | 12 | 10 | 1 | 7 | 9 |
| BNDES | 6 | 10 | 5 | 6 | 5 |
| Nubank | 9 | 8 | 6 | 9 | 2 |
| Banco do Nordeste | 7 | 8 | 2 | 5 | 6 |
| Tesouro Direto | 3 | 7 | 5 | 5 | 2 |
| Sicredi | 11 | 7 | 2 | 9 | 5 |
| Tokio Marine | 7 | 6 | 2 | 4 | 4 |
| Porto | 8 | 6 | 3 | 5 | 4 |
| Mapfre | 5 | 6 | 4 | 6 | 2 |
| Wise | 4 | 5 | 4 | 4 | 1 |
| Sicoob | 6 | 5 | 1 | 6 | 4 |
| Bradesco | 6 | 5 | 0 | 3 | 5 |
| BTG | 6 | 5 | 2 | 5 | 3 |
| Allianz | 6 | 5 | 2 | 3 | 3 |
| Remessa Online | 2 | 4 | 2 | 2 | 2 |
| PagBank | 5 | 4 | 3 | 3 | 1 |

## 5. De quem são os sites citados

Próprio = site de uma instituição da lista. Regulador = governo, regulador e autorregulação. Terceiro = todo o resto (imprensa, comparadores, blogs, sites estrangeiros).

| Produto | Citações | Próprio | Regulador | Terceiro |
|---|---|---|---|---|
| Todos | 547 | 39% | 47% | 14% |
| banco | 20 | 35% | 50% | 15% |
| cartão | 13 | 85% | 0% | 15% |
| consórcio | 69 | 41% | 58% | 1% |
| conta | 66 | 53% | 33% | 14% |
| crédito | 165 | 37% | 59% | 4% |
| câmbio | 28 | 46% | 29% | 25% |
| investimento | 59 | 32% | 47% | 20% |
| pagamentos | 9 | 89% | 0% | 11% |
| previdência | 25 | 24% | 64% | 12% |
| seguro | 93 | 26% | 38% | 37% |

Terceiros mais citados: content.naic.org (14), capitalone.com (7), bv.com.br (7), consumerfinance.gov (5), suhaiseguradora.com (3), bannerlife.com (3), filemanager-cdn.mziq.com (3), funpresp.com.br (3), protective.com (3), revolut.com (3), rendafixa.finance (2), sofisadireto.zendesk.com (2), ton.com.br (2), creditcards.wellsfargo.com (2), vanguardseguros.com.br (2).

## 6. Busca ligada contra desligada

Mesma pergunta ao mesmo modelo sem a ferramenta de busca (153 respostas): o que sai só do treino. A diferença é pareada por pergunta. Rodadas de datas diferentes entram juntas.

| Assistente | Perguntas comuns | BB com busca | BB sem busca | Diferença | p | Marcas por resposta, com | sem |
|---|---|---|---|---|---|---|---|
| ChatGPT (gpt-6.2-sol) | 51 | 37% | 38% | -1 p.p. | 0.947 | 2.1 | 2.2 |
