# Como o ChatGPT buscou: os rastros

Análise de **10/12/2026**. **Preliminar.** Base: 52 respostas do ChatGPT pela API oficial, com busca na web, em que
guardamos o rastro: as consultas que o modelo fez e as páginas que cada busca trouxe.

- 40 respostas a perguntas do monitor (31 das 42 perguntas; 26 do `gpt-6.2-sol` e 14 do `gpt-6.2-astra`):
  [`../monitor/rastros/`](../monitor/rastros/), resumo em [`../monitor/out/rastros.md`](../monitor/out/rastros.md) e
  todas as consultas em `../monitor/out/rastros_consultas.csv`. Gerado por código (`monitor/rastros.py`).
- 12 respostas às três perguntas do Open Finance, com e sem a dica do diretório:
  [`../dados-abertos/agente/assistentes.jsonl`](../dados-abertos/agente/assistentes.jsonl).

A segunda coleta parou em 40 de 84 respostas porque os créditos da conta da API acabaram. A amostra é a que veio
antes disso, na ordem em que as chamadas terminaram, e não um sorteio.

## O que os rastros mostram

**1. O assistente escolhe as marcas antes de buscar.** Em 32 de 40 respostas, alguma consulta já traz o nome de uma
instituição. A lista de candidatos vem do que o modelo já sabe; a busca serve para conferir. Exemplos de consulta:

- consórcio de carro: "consórcio automóvel 80 mil simulação **Porto Seguro Embracon Banco do Brasil Itaú**";
- seguro de carro: "seguro auto São Paulo **Porto Seguro Azul Auto Itaú**" e "**Tokio Marine Youse Suhai**";
- seguro residencial: "**Porto Tokio Marine Allianz** seguro residencial apartamento".

**2. Ele vai direto aos sites que escolheu.** Em 37 de 40 respostas há consulta com `site:`. Os mais pedidos:
`bcb.gov.br` (27 vezes), `gov.br` (23), `bb.com.br` (8), `tesourodireto.com.br` (6), `wise.com` (6), `inter.co` (5).

**3. O regulador é a âncora.** Sites de governo e regulador são 25% das páginas trazidas e 48% das citadas. O
`gov.br` e o `bcb.gov.br` aparecem como fonte em 24 e 22 das 40 respostas.

**4. Lê muito e cita pouco.** Em média, 2,4 buscas e 5,7 consultas por resposta, 42 páginas trazidas e 3 citadas.

**5. No seguro, o BB não entra nem na consulta.** A amostra tem 6 respostas a perguntas de seguro, com 35
consultas. As marcas nomeadas nelas: Tokio Marine (em 3 respostas), Porto (2), Allianz (2), Youse (1). O BB aparece em
uma, a do seguro agrícola. No consórcio (5 respostas, 25 consultas), o BB é nomeado em 2, como Porto, Itaú e Caixa.

**6. O BB é nomeado em 11 de 40 respostas, e em 11 a busca trouxe página do BB.** Em 4 delas a resposta não cita o
BB. A busca chega ao site, e isso não basta para entrar na recomendação.

**7. Uma parte busca fora do Brasil.** 8% das consultas não têm nenhuma palavra em português, e 26% das páginas
trazidas são de sites estrangeiros (por exemplo `content.naic.org` e `consumerfinance.gov`, reguladores dos EUA,
numa pergunta de seguro residencial feita em português).

**8. Open Finance: só com a dica, e mesmo assim não chega ao dado.** Sem a dica, nenhuma das consultas das 6
respostas menciona Open Finance ou dados abertos. Com o endereço do diretório na pergunta, 5 de 6 respostas
buscaram as APIs. Acharam a **documentação** (a especificação no GitHub do Open Finance, páginas de certificação),
não os **dados**: a ferramenta é um buscador, que encontra páginas indexadas e não chama uma API que devolve JSON.
Um dos dois modelos, numa das perguntas, nem procurou.

## O que isso diz para a tese

- **Estar na memória do modelo vem antes de estar na busca.** Se a marca não está entre as que o modelo nomeia, a
  busca não a traz de volta. Isso é o argumento do documento [`05`](05-formato-de-dados-para-agentes.md) §3 visto de
  dentro, e reforça medir a parte sem busca do monitor.
- **Página feita para gente é o que o buscador lê.** O dado estruturado do Open Finance fica invisível para esse
  caminho. Para o assistente de hoje, uma página pública clara, com produto, preço e condição, vale mais que a API.
- **A API serve a outro tipo de agente**: o que chama ferramentas (conector, MCP). É o que o documento
  [`10`](10-agente-com-ferramenta.md) testou, e lá o obstáculo foi achar o endereço e o dado zerado.
- **Quem ancora a resposta é o regulador.** O que o BCB publica sobre cada instituição (taxas, ranking de
  reclamações) pesa na resposta.

São leituras de uma amostra pequena. Nenhuma foi testada como hipótese.

## Limites

- 52 respostas, dois modelos de um provedor, uma resposta por pergunta, um dia.
- É a API com busca, não o app: o app tem instruções, memória e personalização próprias, e pode buscar diferente.
- O rastro mostra as consultas e as páginas que a busca **trouxe**. Não mostra quais páginas o modelo leu com
  atenção nem por que escolheu as que citou.
- A classificação de sites por tipo é pelo endereço, e é aproximada. "Consulta sem palavra em português" é uma
  regra simples de palavras.
- A contagem de marcas é por nome. Nomear numa consulta não é recomendar.
