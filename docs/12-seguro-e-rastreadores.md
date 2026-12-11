# Por que o BB some no seguro? Primeira checagem dos rastreadores

> **Nota de 11/12/2026.** Entraram fontes novas: a leitura de artigos ([documento 14](14-plano-de-tecnicas.md)) e as medições dos documentos [15](15-primeiros-resultados-das-tecnicas.md) e [16](16-estrutura-do-monitor-e-segunda-leva.md). O que muda aqui: O `bb.com.br` respondeu 200 a um cliente comum em 11/12/2026. 13 de 52 sites de instituições publicam `llms.txt` (entre as seguradoras, Mapfre e Sompo); o BB não. A leitura não achou efeito demonstrado do arquivo. A ausência do BB no seguro aparece também sem busca e na bancada (documentos 15 e 16).

Checagem de **10/12/2026**. **Preliminar e parcial.** Pergunta: o BB fica fora das respostas de seguro porque os
robôs não conseguem ler as páginas dele?

## O que foi medido

**Common Crawl** (rastreio `CC-MAIN-2026-47`, o mais recente; contagem por `dados-abertos/common_crawl.py`). É um
rastreio público, usado em treino de modelos; não sabemos quais laboratórios o usam nem que outros rastreios têm.

| Site | Páginas HTML capturadas | Das quais, com "segur" no endereço |
|---|---|---|
| bb.com.br | 1.849 | 50 |
| bbseguros.com.br | 35 | 35 |
| brasilseg.com.br | 2 | 0 |
| portoseguro.com.br | 2.494 | (o nome do site já contém "seguro") |
| tokiomarine.com.br | 225 | 54 |
| allianz.com.br | 76 | 33 |

Youse, Mapfre, Azul e porto.com.br: o índice deu erro (502/504) e ficaram sem contagem.

**`robots.txt`** (lido em 10/12/2026): `bbseguros.com.br`, Porto, Allianz, Youse e Mapfre não citam robôs de IA
(vale a regra geral, que libera). A Tokio Marine libera pelo nome GPTBot, ClaudeBot e PerplexityBot. O
`brasilseg.com.br` não respondeu ao nosso cliente, e o `bb.com.br` devolveu 403 com tela de verificação, inclusive
no `robots.txt` (em 02/12 respondia 200 aos robôs de IA; documento 05).

## Leitura

- **Não é bloqueio, pelo menos no Common Crawl.** O `bb.com.br` está lá, com 1.849 páginas. O 403 de hoje pode ser
  só o endereço do nosso servidor; vale o banco conferir como os robôs dos assistentes são tratados.
- **É pouco texto de seguro.** Somando `bb.com.br` e `bbseguros.com.br`, são 85 páginas de seguro, contra 2.494 do
  site da Porto. A Brasilseg, que é a seguradora, tem 2 páginas.
- **A marca está repartida.** O seguro do grupo aparece como BB Seguros, Brasilseg, BB Corretora e Mapfre. No
  seguro agrícola, o ChatGPT nomeou o BB na consulta e citou a Mapfre na resposta (documento 11).
- **No seguro de carro, o BB não é a seguradora.** O seguro auto vendido no canal do BB é da Mapfre (relatório da BB
  Seguridade, 4T25). Não aparecer como seguradora de carro é, em parte, o retrato do arranjo. A liderança do grupo
  está em outros ramos, que o monitor cobre pouco: das quatro perguntas genéricas de seguro, só uma é de seguro rural.

São hipóteses. Contar páginas não prova que mais páginas mudariam a resposta.

## O que falta

- Contar os sites que falharam e os comparadores e corretoras que o ChatGPT cita.
- Medir **menções em terceiros** (imprensa, comparadores, fóruns), que pesam mais na memória do modelo que o site
  próprio (documento 05 §3). Aqui só contamos o site próprio.
- Pôr no monitor perguntas dos ramos em que o grupo lidera (prestamista, vida, rural), para não medir só onde ele
  não é a seguradora.
- Conferir no banco o tratamento dado aos robôs GPTBot, OAI-SearchBot, ChatGPT-User, ClaudeBot e CCBot.

## Atualização: os ramos em que bancos costumam liderar (10/12/2026)

Cinco perguntas novas, genéricas, sem citar banco: prestamista (P43), seguro de trator financiado (P44), vida em
grupo (P45), habitacional (P46) e rural para café (P47). Rodadas no ChatGPT `gpt-6.2-sol` pela API com busca e em dois
modelos abertos sem busca (DeepSeek V4 Pro e Kimi K3; o Qwen falhou com erro 400 do provedor). Uma resposta por
pergunta e por modelo: 15 respostas.

| Pergunta | ChatGPT com busca: nomeou na consulta | ChatGPT: citou | DeepSeek, sem busca | Kimi, sem busca |
|---|---|---|---|---|
| Prestamista | nenhuma marca | nenhuma | MetLife, Zurich, Mapfre... | Porto, Bradesco, SulAmérica... |
| Trator financiado | Tokio, Allianz, Mapfre, **BB**, Porto | Porto, Mapfre, Bradesco | Mapfre, Porto | Mapfre, Bradesco, SulAmérica... |
| Vida em grupo | Porto, MetLife, Icatu, Zurich | MetLife, Zurich, Itaú | Porto, Bradesco, SulAmérica... | Porto, Bradesco, SulAmérica... |
| Habitacional | nenhuma marca | nenhuma | Porto, Mapfre, SulAmérica... | Porto, Bradesco, SulAmérica... |
| Rural, café | **BB**, Mapfre, Tokio, Allianz, Sicoob | Mapfre, Sicoob | Mapfre, Allianz, Tokio | **BB**, Mapfre, SulAmérica... |

- **O BB foi citado em 1 de 15 respostas** (Kimi, no seguro rural do café).
- **No ChatGPT, o BB entrou na consulta em 2 das 5 e não foi citado em nenhuma.** No café, a busca trouxe 2 páginas
  do BB e a resposta citou Mapfre e Sicoob.
- **A Mapfre aparece em quase todas.** Ela é a sócia do BB na Brasilseg. A marca que o modelo guarda para esses ramos
  é a da sócia, não a do banco.
- No prestamista e no habitacional, o ChatGPT não nomeou seguradora nenhuma: respondeu com a regra (o cliente pode
  escolher a seguradora), a partir de páginas da Susep e do Banco Central.

Leitura: a ausência do BB no seguro não se explica só pelos ramos em que ele não é a seguradora. Ela se repete nos
ramos novos. Não conferi na Susep a posição do grupo em cada ramo; "ramos em que bancos costumam liderar" é a
premissa das perguntas, não um dado medido aqui.

**Menções em terceiros: não medido.** A tentativa de contar notícias por marca (GDELT) foi recusada por limite de
requisições. Fica pendente.
