# Estatística do monitor (api_web)

166 respostas válidas, 48 perguntas, 2 assistentes. Intervalos de 95% por reamostragem das perguntas (2000 reamostras, semente 7). Fora das contas: 3 perguntas que já nomeiam BB no texto (P31, P36, P41). Gerado por `monitor/estatistica.py`; não editar à mão.

## 1. Em quantas respostas BB aparece

| Assistente | Respostas | Perguntas | Aparece | IC 95% | Em primeiro | IC 95% |
|---|---|---|---|---|---|---|
| ChatGPT (gpt-6.2-astra) | 78 | 39 | 26% | 14% a 38% | 23% | 12% a 36% |
| ChatGPT (gpt-6.2-sol) | 88 | 48 | 33% | 21% a 46% | 20% | 11% a 31% |

As dez instituições mais citadas, somando os assistentes:

| Instituição | Aparece | IC 95% |
|---|---|---|
| BB | 28% | 17% a 39% |
| Itaú | 18% | 9% a 28% |
| Caixa | 14% | 6% a 23% |
| Nubank | 9% | 3% a 17% |
| Sicredi | 10% | 2% a 19% |
| Inter | 10% | 3% a 18% |
| BNDES | 6% | 1% a 12% |
| BTG | 6% | 1% a 12% |
| Porto | 8% | 2% a 15% |
| Santander | 5% | 1% a 9% |

## 2. Diferença entre assistentes na citação de BB

Pareada por pergunta. O valor-p ajustado (Holm) corrige o fato de haver várias comparações.

| A | B | Perguntas comuns | A − B | p | p ajustado |
|---|---|---|---|---|---|
| ChatGPT (gpt-6.2-astra) | ChatGPT (gpt-6.2-sol) | 39 | -13 p.p. | 0.023 | 0.023 |

## 3. Cobertura: quanto as repetições já mostraram

Para cada pergunta com duas ou mais respostas do mesmo assistente, o estimador Chao2 projeta quantas marcas e sites diferentes apareceriam com repetições sem fim. Cobertura = observado ÷ estimado, somando as perguntas. Com poucas repetições por pergunta a estimativa é grosseira e tende a subestimar o que falta.

| Assistente | O quê | Perguntas | Repetições (mediana) | Observado | Estimado | Cobertura |
|---|---|---|---|---|---|---|
| ChatGPT (gpt-6.2-astra) | marcas no texto | 34 | 2 | 72 | 78 | 93% |
| ChatGPT (gpt-6.2-astra) | sites citados | 39 | 2 | 120 | 145 | 83% |
| ChatGPT (gpt-6.2-sol) | marcas no texto | 38 | 2 | 110 | 118 | 93% |
| ChatGPT (gpt-6.2-sol) | sites citados | 39 | 2 | 146 | 165 | 88% |
| ChatGPT (gpt-6.2-sol) | sites trazidos pela busca | 1 | 2 | 22 | 29 | 77% |

## 4. Funil por instituição (respostas com rastro da busca)

88 respostas com rastro. Cada coluna conta respostas; uma instituição pode ser citada sem ter sido nomeada na consulta. Só entram instituições com endereço em `dominios.json`.

| Instituição | Nomeada na consulta | Site trazido | Site citado | Nome no texto | Trazido e não citado |
|---|---|---|---|---|---|
| BB | 34 | 29 | 15 | 28 | 14 |
| Caixa | 10 | 26 | 6 | 14 | 20 |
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
| Todos | 505 | 38% | 47% | 15% |
| banco | 20 | 35% | 50% | 15% |
| cartão | 13 | 85% | 0% | 15% |
| consórcio | 69 | 41% | 58% | 1% |
| conta | 53 | 45% | 42% | 13% |
| crédito | 136 | 37% | 58% | 5% |
| câmbio | 28 | 46% | 29% | 25% |
| investimento | 59 | 32% | 47% | 20% |
| pagamentos | 9 | 89% | 0% | 11% |
| previdência | 25 | 24% | 64% | 12% |
| seguro | 93 | 26% | 38% | 37% |

Terceiros por classe, nas respostas com rastro: páginas trazidas pela busca e quantas citações a classe recebeu.

| Classe de terceiro | Páginas trazidas | Citações | Citações ÷ trazidas |
|---|---|---|---|
| outros | 294 | 1 | 0% |
| instituição fora da lista | 255 | 24 | 9% |
| comunidade e vídeo | 208 | 0 | 0% |
| comparador e calculadora | 128 | 2 | 2% |
| regulador estrangeiro | 77 | 12 | 16% |
| associação e entidade | 68 | 4 | 6% |
| enciclopédia | 59 | 0 | 0% |
| imprensa | 11 | 0 | 0% |

Terceiros mais citados: content.naic.org (14), capitalone.com (7), bv.com.br (7), consumerfinance.gov (5), suhaiseguradora.com (3), bannerlife.com (3), filemanager-cdn.mziq.com (3), funpresp.com.br (3), protective.com (3), revolut.com (3), rendafixa.finance (2), sofisadireto.zendesk.com (2), creditcards.wellsfargo.com (2), vanguardseguros.com.br (2), sites.rj.sebrae.com.br (1).

## 6. Busca ligada contra desligada

Mesma pergunta ao mesmo modelo sem a ferramenta de busca (144 respostas): o que sai só do treino. A diferença é pareada por pergunta. Rodadas de datas diferentes entram juntas.

| Assistente | Perguntas comuns | BB com busca | BB sem busca | Diferença | p | Marcas por resposta, com | sem |
|---|---|---|---|---|---|---|---|
| ChatGPT (gpt-6.2-sol) | 48 | 33% | 34% | -1 p.p. | 0.942 | 2.2 | 2.2 |
