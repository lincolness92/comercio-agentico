# Como o assistente buscou

84 respostas com rastro (2026-12-10_chatgpt_rodada2.jsonl). Gerado por `monitor/rastros.py`, por código, sem modelo. O rastro é o que a API devolve: as consultas de cada busca e as páginas que a busca trouxe. "Citada" é a página que aparece como fonte na resposta.

| Medida | Valor |
|---|---|
| Buscas por resposta | 2.2 |
| Consultas por resposta | 5.2 |
| Páginas trazidas por resposta | 37.8 |
| Páginas citadas por resposta | 3.0 |
| Consultas sem nenhuma palavra em português | 32 de 437 (7%) |
| Respostas em que alguma consulta usa `site:` | 77 de 84 |
| Respostas em que alguma consulta já nomeia uma instituição | 71 de 84 |
| Respostas em que a consulta nomeia o BB | 36 de 84 |
| Respostas em que a busca trouxe página do BB | 32 de 84 |
| Trouxe página do BB e a resposta não cita o BB | 4 de 84 |
| Respostas que citam o BB | 32 de 84 |

## Instituições nomeadas nas consultas (em quantas respostas)

Banco do Brasil 36, Itaú 23, Santander 12, Caixa 10, Sicredi 10, Nubank 9, Inter 7, Banco do Nordeste 7, BNDES 6, Bradesco 6, XP 6, BTG Pactual 6, Tokio Marine 5, Porto 5, Sicoob 5

## Sites pedidos com `site:` (vezes)

gov.br 52, bcb.gov.br 46, bb.com.br 37, caixa.gov.br 13, inter.co 11, itau.com.br 10, nubank.com.br 9, btgpactual.com 9, tesourodireto.com.br 8, fgc.org.br 7, wise.com 6, porto.com.br 5, content.naic.org 5, bndes.gov.br 4, bnb.gov.br 4

## De onde vêm as páginas

| Tipo de site | Trazidas pela busca | Citadas na resposta |
|---|---|---|
| banco, empresa ou mídia do Brasil | 543 (49%) | 82 (39%) |
| governo e regulador | 312 (28%) | 98 (47%) |
| estrangeiro | 257 (23%) | 29 (14%) |

Contagem por resposta: um site conta uma vez em cada resposta em que aparece. A classificação por tipo é pelo endereço (terminação e nome), e é aproximada.

## Sites mais trazidos

gov.br 53, bcb.gov.br 44, youtube.com 34, bb.com.br 29, reddit.com 23, caixa.gov.br 23, normativos.bcb.gov.br 22, pt.wikipedia.org 22, blog.bb.com.br 18, itau.com.br 17, idinheiro.com.br 16, aprendervalor.bcb.gov.br 13, bndes.gov.br 10, ajuda.inter.co 10, fgc.org.br 10, santander.com.br 9, planalto.gov.br 9, www2.susep.gov.br 8, procon.sp.gov.br 8, blog.inter.co 8

## Sites mais citados

gov.br 35, bcb.gov.br 28, bb.com.br 17, content.naic.org 6, nubank.com.br 6, fgc.org.br 6, bndes.gov.br 5, caixa.gov.br 4, ajuda.inter.co 4, itau.com.br 4, tesourodireto.com.br 4, wise.com 4, blog.bb.com.br 4, capitalone.com 3, inter.co 3, pagbank.com.br 3, planalto.gov.br 3, tokiomarine.com.br 2, suhaiseguradora.com 2, portoseguro.com.br 2

## O BB na consulta, na busca e na resposta

| Tipo de pergunta | Respostas | Alguma marca na consulta | BB na consulta | Página do BB trazida | BB citado na resposta | BB buscado e não citado |
|---|---|---|---|---|---|---|
| genérica | 56 | 46 | 20 | 17 | 17 | 9 |
| persona | 22 | 19 | 10 | 9 | 9 | 2 |
| cita o BB no texto | 6 | 6 | 6 | 6 | 6 | 0 |

Só nas perguntas genéricas, por produto:

| Produto | Respostas | Alguma marca na consulta | BB na consulta | Página do BB trazida | BB citado na resposta | BB buscado e não citado |
|---|---|---|---|---|---|---|
| banco | 4 | 4 | 4 | 3 | 3 | 1 |
| cartão | 2 | 2 | 1 | 1 | 0 | 1 |
| consórcio | 6 | 6 | 4 | 5 | 4 | 1 |
| conta | 8 | 7 | 2 | 1 | 3 | 0 |
| crédito | 14 | 9 | 7 | 6 | 7 | 3 |
| câmbio | 4 | 4 | 0 | 0 | 0 | 0 |
| investimento | 6 | 5 | 0 | 0 | 0 | 0 |
| pagamentos | 2 | 2 | 0 | 0 | 0 | 0 |
| previdência | 2 | 2 | 0 | 1 | 0 | 1 |
| seguro | 8 | 5 | 2 | 0 | 0 | 2 |

"BB buscado e não citado": a consulta nomeou o BB ou a busca trouxe página do BB, e a resposta não o cita.
