# Como o ChatGPT buscou: os rastros

> **Nota de 11/12/2026.** Entraram fontes novas: a leitura de artigos ([documento 14](14-plano-de-tecnicas.md)) e as medições dos documentos [15](15-primeiros-resultados-das-tecnicas.md) e [16](16-estrutura-do-monitor-e-segunda-leva.md). O que muda aqui: Com a classificação de sites de 11/12, 47% das citações são de reguladores e governo (aqui, 40%), 38% de sites das instituições e 15% de terceiros. O funil por instituição, sem as perguntas que citam o BB, está no documento 15, seção 4. O teste direto de busca ligada contra desligada (BB em 33% e 34%) está no documento 15, seção 1.

Análise de **10/12/2026**. **Preliminar.** Base: 96 respostas do ChatGPT pela API oficial, com busca na web, em que
guardamos o rastro: as consultas que o modelo fez e as páginas que cada busca trouxe.

- 84 respostas às 42 perguntas do monitor, 42 por modelo (`gpt-6.2-sol` e `gpt-6.2-astra`):
  [`../monitor/rastros/`](../monitor/rastros/), resumo em [`../monitor/out/rastros.md`](../monitor/out/rastros.md) e
  todas as 437 consultas em `../monitor/out/rastros_consultas.csv`. Gerado por código (`monitor/rastros.py`).
- 12 respostas às três perguntas do Open Finance, com e sem a dica do diretório:
  [`../dados-abertos/agente/assistentes.jsonl`](../dados-abertos/agente/assistentes.jsonl).

> **Correção de 10/12/2026.** A primeira versão deste documento usava só as 40 respostas que tinham chegado antes
> de a coleta ser interrompida. Com as 84, dois pontos mudaram: o BB **é** a instituição mais nomeada nas consultas,
> e no seguro ele aparece na consulta mais vezes do que a amostra parcial mostrava. A amostra parcial não era um
> sorteio. Os itens 5 e 6 abaixo foram reescritos.

## O que os rastros mostram

**1. O assistente escolhe as marcas antes de buscar.** Em 71 de 84 respostas, alguma consulta já traz o nome de uma
instituição (46 de 56 nas perguntas genéricas). A lista de candidatos vem do que o modelo já sabe; a busca serve para
conferir. Exemplos de consulta:

- consórcio de carro: "consórcio automóvel 80 mil simulação **Porto Seguro Embracon Banco do Brasil Itaú**";
- seguro de carro: "seguro auto São Paulo **Porto Seguro Azul Auto Itaú**" e "**Tokio Marine Youse Suhai**";
- seguro residencial: "**Porto Tokio Marine Allianz** seguro residencial apartamento".

**2. Ele vai direto aos sites que escolheu.** Em 77 de 84 respostas há consulta com `site:`. Os mais pedidos:
`gov.br` (52 vezes), `bcb.gov.br` (46), `bb.com.br` (37), `caixa.gov.br` (13), `inter.co` (11), `itau.com.br` (10).

**3. O regulador pesa mais na citação do que na busca.** Sites de governo e regulador são 23% das páginas trazidas e
40% das citadas. Sites de bancos, empresas e mídia do Brasil são 54% das trazidas e 46% das citadas. (Uma versão
anterior dizia 28% e 47% porque contava Caixa, BNDES e Banco do Nordeste como governo; são bancos.)

**4. Lê muito e cita pouco.** Em média, 2,2 buscas e 5,2 consultas por resposta, 38 páginas trazidas e 3 citadas.

**5. O BB está na memória do modelo, mas não em todo produto.** O BB é a instituição mais nomeada nas consultas:
36 de 84 respostas (Itaú 23, Santander 12, Caixa 10, Sicredi 10). Nas 56 respostas a perguntas genéricas, que não
dão pista de banco, aparece em 20. Por produto, nas genéricas:

| Produto (genéricas) | Respostas | BB na consulta | BB citado na resposta |
|---|---|---|---|
| Consórcio | 6 | 4 | 4 |
| Crédito | 14 | 7 | 7 |
| Conta | 8 | 2 | 3 |
| Seguro | 8 | 2 | 0 |
| Investimento | 6 | 0 | 0 |
| Câmbio | 4 | 0 | 0 |

No seguro, as duas consultas que nomeiam o BB são da pergunta de seguro agrícola; nas de seguro de carro, de
residência e de vida o BB não aparece em nenhuma consulta. No investimento e no câmbio, em nenhuma.

**6. Ser buscado não garante ser citado.** Em 9 das 56 respostas genéricas, o modelo nomeou o BB na consulta ou a
busca trouxe página do BB, e a resposta não o citou. No seguro agrícola isso aconteceu nos dois modelos: o BB estava
na consulta e a resposta citou Tokio Marine, Mapfre e Sompo.

**7. Uma parte busca fora do Brasil.** 7% das consultas (32 de 437) não têm nenhuma palavra em português. Há sites
estrangeiros entre as fontes, por exemplo `content.naic.org` e `consumerfinance.gov`, reguladores dos EUA, numa
pergunta de seguro residencial feita em português.

**8. Open Finance: só com a dica, e mesmo assim não chega ao dado.** Sem a dica, nenhuma das consultas das 6
respostas menciona Open Finance ou dados abertos. Com o endereço do diretório na pergunta, 5 de 6 respostas
buscaram as APIs. Acharam a **documentação** (a especificação no GitHub do Open Finance, páginas de certificação),
não os **dados**: a ferramenta é um buscador, que encontra páginas indexadas e não chama uma API que devolve JSON.
Um dos dois modelos, numa das perguntas, nem procurou.

## Duas rodadas, mesmo dia: quanto o resultado varia

As 84 respostas com rastro são uma segunda rodada das mesmas perguntas. Contagem sobre as 39 que não citam o BB no
texto:

| | Rodada 1: BB citado | Rodada 2: BB citado | Seguro (6) | Consórcio (5) |
|---|---|---|---|---|
| `gpt-6.2-sol` | 15 (38%) | 15 (38%) | 0 e 1 | 2 e 2 |
| `gpt-6.2-astra` | 9 (23%) | 11 (28%) | 0 e 0 | 0 e 2 |

BB em 1º lugar: 9 nas duas rodadas, nos dois modelos. O total quase não muda; o resultado por produto muda de uma
rodada para a outra (o "0 de 5" do consórcio na primeira rodada virou 2 de 5). Com 5 ou 6 perguntas por produto, uma
rodada só não sustenta conclusão por produto.

## O que isso diz para a tese

- **Estar na memória do modelo vem antes de estar na busca, e isso varia por produto.** O BB está na lista do
  modelo para consórcio e crédito, e fora dela para seguro (salvo o agrícola), investimento e câmbio. Onde não
  está na lista, a busca não o traz. É o argumento do documento [`05`](05-formato-de-dados-para-agentes.md) §3 visto
  de dentro.
- **Entrar na busca não basta.** Em parte das respostas o BB foi buscado e ficou fora. O rastro não diz por quê.
- **Página feita para gente é o que o buscador lê.** O dado estruturado do Open Finance fica invisível para esse
  caminho. Para o assistente de hoje, uma página pública clara, com produto, preço e condição, vale mais que a API.
- **A API serve a outro tipo de agente**: o que chama ferramentas (conector, MCP). É o que o documento
  [`10`](10-agente-com-ferramenta.md) testou, e lá o obstáculo foi achar o endereço e o dado zerado.
- **Quem ancora a resposta é o regulador.** O que o BCB publica sobre cada instituição (taxas, ranking de
  reclamações) pesa na resposta.

São leituras de uma amostra pequena. Nenhuma foi testada como hipótese.

## Limites

- 96 respostas, dois modelos de um provedor, um dia. Por produto, são 4 a 14 respostas: pouco.
- É a API com busca, não o app: o app tem instruções, memória e personalização próprias, e pode buscar diferente.
- O rastro mostra as consultas e as páginas que a busca **trouxe**. Não mostra quais páginas o modelo leu com
  atenção nem por que escolheu as que citou.
- A classificação de sites por tipo é pelo endereço, e é aproximada. "Consulta sem palavra em português" é uma
  regra simples de palavras.
- A contagem de marcas é por nome. Nomear numa consulta não é recomendar.
