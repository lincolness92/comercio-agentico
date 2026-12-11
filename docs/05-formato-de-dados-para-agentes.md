# Formato de dados de produto para agentes de IA: quem propõe, quem ganhou e o argumento "virar referência"

Versão de **02/12/2026**. Pesquisa feita em 02/12/2026. Só informação pública.
Liga-se a [`04-open-finance-dados-abertos.md`](04-open-finance-dados-abertos.md) (o teste das APIs) e à PT-1 de
[`06-propostas-pt1-e-pt4.md`](06-propostas-pt1-e-pt4.md) (consertar o dado aberto, cartão de produto, família
`opendata-consortium`, checagem de plausibilidade).

> **Nota de 10/12/2026.** Revisão e atualização em [`09-revisao-e-atualizacao-2026-12-10.md`](09-revisao-e-atualizacao-2026-12-10.md). Os números soltos no texto (11, 11b, 11c, 12, 14, 16) são do estudo de origem: 11 = `01`, 11b = `02`, 11c = `03`, 12 = `04`, 16 = `05`, 14 = `06` (só PT-1 e PT-4). Já 07, 08, 09 e 13, quando citados como fonte, são arquivos do estudo de origem que não vieram para cá; não são os `07` e `08` desta pasta.
>
> **Nota de 11/12/2026.** Entraram fontes novas: a leitura de artigos ([documento 14](14-plano-de-tecnicas.md)) e as medições dos documentos [15](15-primeiros-resultados-das-tecnicas.md) e [16](16-estrutura-do-monitor-e-segunda-leva.md). O que muda aqui: (1) O ganho de "até 40%" do artigo original de GEO não se replica (corrigido na tabela). (2) Não há evidência causal de que schema.org ou JSON-LD aumente citação, nem efeito demonstrado do `llms.txt`; as duas técnicas ficam como higiene e como apoio ao agente que lê por API. (3) A foto de `llms.txt` de 02/12 está desatualizada: hoje 13 de 52 sites de instituições têm o arquivo, entre eles Sicredi e C6. (4) Medição própria: no ChatGPT, a busca ligada ou desligada não mudou quais marcas aparecem (BB em 33% e 34%). (5) O monitor tem hoje 51 perguntas (48 sem as que citam o BB); para ver efeito menor que uns 12 pontos, o caminho é mais perguntas, e não só mais repetições. (6) Na bancada, o melhor preço foi escolhido em 99% a 100% dos ensaios: preço publicado é preço exposto.

**Pergunta do dono do estudo.** Algum banco, o BCB, a Febraban ou outro ator propõe um **formato** de dado de produto
que agentes de IA leiam? E se o BB liderar isso, ele vira a referência, fica associado ao tema em muitos lugares, isso
entra no treino dos próximos modelos e muda a posição do BB nas respostas, mesmo sem busca na web?

**Regras.** Toda afirmação tem data e fonte. **(não verificado)** = não conferido em fonte primária. **(inferência)** =
leitura nossa. Nada aqui é recomendação: é insumo para a PT-1.

---

## Resumo

- **No Brasil, ninguém propõe formato de produto para agentes.** A Febraban recomenda (estudo de nov/2026: "expor
  produtos e serviços de forma padronizada para LLMs e agentes", "tornar o banco descobrível"), mas não tem padrão,
  guia nem grupo de trabalho. O Open Finance revisou os dados abertos em 2026 só para aceitar CNPJ alfanumérico. Sem
  unidade da taxa, sem data de referência, sem consórcio. Nada sobre IA na governança do Open Finance.
- **Fora, o melhor precedente é a Austrália** (CDR Product Reference Data): público, obrigatório, com taxa tipada,
  vigência e elegibilidade. Mas cinco anos de problemas de qualidade, multas e taxa ausente. O Reino Unido mostra o
  outro risco: a API de produto parou na v2.2 porque ninguém a usa.
- **Nenhum banco, sozinho, foi autor de um padrão de dado de produto.** Quem ficou associado a um padrão foram
  empresas de pagamento e tecnologia (Stripe com o ACP, FS-ISAC com o que virou FDX, MakoLab/EDM Council com os tipos
  financeiros do schema.org). **O espaço está vago.**
- **O BCB já publica o que falta.** A taxa de administração do consórcio por administradora e por grupo (mensal,
  com unidade e data-base), e as taxas de juros por instituição ao mês e ao ano. O formato que o BB proporia tem
  âncora oficial para checar plausibilidade.
- **O argumento do treino tem base, mas não prova.** Há evidência forte de que o que o modelo sabe e associa cresce
  com o número de documentos e com a coocorrência no treino. Há evidência de mercado (correlacional, de vendedor) de
  que a visibilidade sem busca prevê a visibilidade com busca. **Não há estudo que mostre que ser autor de um padrão
  aumenta a recomendação de uma marca.** É mecanismo plausível, mensurável com o braço de API do nosso monitor.

---

## 1. Quem propõe formato hoje

### 1.1 Brasil

| Ator | O que existe | Data | Fonte | Formato para agentes? |
|---|---|---|---|---|
| **BCB / CMN (norma)** | Res. Conjunta 1/2020, art. 5º, I: lista de dados de produto. Alterada pela Res. Conjunta 15 (portabilidade); a lista de produtos não mudou. **Sem consórcio.** O § 1º deixa a convenção incluir dados | 28/11/2025 | [Res. Conj. 1, texto consolidado v9](https://normativos.bcb.gov.br/Lists/Normativos/Attachments/51028/Res_Conj_0001_v9_L.pdf) | Não |
| **BCB (norma)** | Circular 4.015/2020, art. 3º, III, c: para crédito, exige "taxa referencial ou indexador" e "valor". **Não exige unidade nem data de referência** | 04/05/2020 | [BCB normativos](https://www.bcb.gov.br/estabilidadefinanceira/exibenormativo?tipo=Circular&numero=4015) | Não |
| **BCB (qualidade)** | IN BCB 706 (manual de monitoramento 3.0): dimensões de qualidade do dado das APIs (completude, consistência com o que a instituição mostra nos próprios canais, conformidade, validade, atualidade) e índice de qualidade de 95% | 29/01/2026 (DOU 02/02/2026) | BCB normativos, IN BCB 706 | Não. Mas o texto **já cobre** taxa zerada e valor de exemplo **(inferência)** |
| **Governança do Open Finance** | Associação Open Finance criada em 05/12/2024 (CEO Ana Carla Abrão; conselho com Febraban, ABBC, OCB, Abecs e outros) **(não verificado: só imprensa; o site devolveu 403)**. Res. BCB 400 (04/07/2024) define a estrutura | 2024 | [Finsiders](https://finsidersbrasil.com.br/regulamentacao/novo-conselho-do-open-finance-e-eleito-veja-os-nomes); Res. BCB 400 | — |
| **GT de Dados Abertos** | Dados abertos v1.1.0 (v2.1.0 em canais, previdência, seguro, capitalização): **única mudança, CNPJ alfanumérico**. Especificação em 17/04/2026; certificação até 04/06; produção em 11/06/2026. Repositórios por API desde jan–abr/2026. Nenhuma família nova | abr–jun/2026 | [Informe](https://us5.campaign-archive.com/?u=49f5ff8910ce85bdb1d9a7864&id=3950ec2f14); [`api-opendata-loans`](https://github.com/OpenBanking-Brasil/api-opendata-loans); diff 1.0.1 → 1.1.0 conferido | Não |
| **Validação na prática** | O motor de qualidade (MQD) cobre só a Fase 2. Para dados abertos, a plataforma de métricas (PCM) confere **metadados da chamada** (endpoint, status, tempo), **não o conteúdo**. O Informe #969 (09/10/2026) automatiza a validação diária de 8 produtos; dados abertos fora | out–nov/2026 | Confluence "Regras de Validação - DA" (27/10/2026); [`mqd-client`](https://github.com/OpenBanking-Brasil/mqd-client) | Não. Explica por que o zero do BB e o exemplo do Inter passam |
| **Ferramenta de comparação** | `fin_search` ("Comparabilidade de Dados Abertos"): baixa as respostas de todos os participantes. Não normaliza unidade nem data | 2024–03/2026 | [`fin_search`](https://github.com/OpenBanking-Brasil/fin_search) | Parcial: é o consumidor, não o formato |
| **Open Finance e IA** | Buscas no Confluence por "Model Context Protocol", "agentes de IA", "inteligência artificial" (2025–2026): zero resultado relevante. Agenda BC#: nada sobre dado de produto | 02/12/2026 | Confluence (CQL); [BC#](https://www.bcb.gov.br/acessoinformacao/bchashtag) | **Sem evidência** |
| **BCB na Febraban Tech 2026** | Janaína Attie (BCB): "Agora temos que tratar da qualidade" | 24–26/08/2026 | [Gorila, 31/08/2026](https://gorila.com.br/blog/febraban-tech-2026) **(não verificado: imprensa)** | Sinal de prioridade, não formato |
| **Febraban** | Estudo de Tecnologias Emergentes 2026 (com Accenture). Tese 2, p. 14: **"Ser selecionável por agentes de IA – Expor produtos e serviços de forma padronizada para LLMs e agentes (ex. Model Context Protocol)"**. Tese 3, p. 18: **"Tornar o banco descobrível por agentes – Estruturar catálogos e ofertas para interpretação e consumo por motores de IA"**. Na p. 34: a primeira em "preparar as fundações", a segunda em "experimentar com disciplina" | nov/2026 (PDF de 18/11/2026) | [Estudo](https://cmsarquivos.febraban.org.br/Arquivos/documentos/PDF/Estudo%20de%20Tecnologias%20Emergentes%20para%20o%20setor%20banc%C3%A1rio%202026.pdf) | **Recomenda, não define.** Nenhum padrão, guia ou GT achado. Não liga o tema ao Open Finance |
| **BCB, consórcio** | Dados por administradora × segmento e por grupo: **taxa de administração** (% do valor do bem sobre o prazo todo), prazo, valor médio do bem, índice de correção, cotas. Mensal desde 1997; 202609 com 119 administradoras. Série agregada nova no Olinda (`PANORAMA_DE_CONSORCIOS`, 14/07/2026), com unidade explícita | 17/11/2026 (data-base 09/2026) | [Consórcios, dados consolidados](https://www.bcb.gov.br/estabilidadefinanceira/consorciobd) | **É a base de dados, não um formato de produto.** Mostra o histórico, não a oferta de hoje |
| **ABAC** | Nenhum padrão, comparador ou dado aberto achado. O release de 08/10/2025 fala em taxa de **"0,073% ao mês"**; o BCB usa % sobre o prazo todo. A mesma ambiguidade de unidade do Open Finance | 08/10/2025 | [ABAC, release](https://www.abac.org.br/sistema/pressRelease/1_(202510085517)68e65f35810875.65800414.pdf) | Não |
| **BCB, juros e tarifas** | Olinda `taxaJuros/v2`: `TaxaJurosAoMes`, `TaxaJurosAoAno`, período, CNPJ. Tarifas por instituição com `Unidade`, `DataVigencia`, `Periodicidade` | 02/12/2026 | [Olinda](https://olinda.bcb.gov.br/olinda/servico/taxaJuros/versao/v2/odata/) | O **oposto** do esquema do Open Finance: unidade e data explícitas |
| **CVM, Anbima, SUSEP** | CVM: cadastro antigo de fundos tem taxa de administração; o de RCVM 175 não. Anbima Feed migrando **(não verificado no detalhe)**. SUSEP: CP 13/2026 sem nada sobre dado de produto | 2026 | [dados.cvm.gov.br](https://dados.cvm.gov.br/) | Não |
| **Mercado** | MCPs comerciais sobre dado do cliente ou Pix (Iniciador, 21/05/2026; Celcoin; Cumbuca). Nenhum de catálogo de produto, nenhum padrão | 2026 | **(não verificado em cada fonte)** | Não |

**Quanto o BB cobra no consórcio, segundo o BCB** (data-base 09/2026, arquivo de 17/11/2026; calculado aqui). Um
modelo inventou "~12%" no monitor (07, PC-13). O dado oficial:

| Segmento | BB Consórcios | Posição (da menor para a maior taxa, administradoras com grupo ativo) | Sicoob | Itaú | Bradesco |
|---|---|---|---|---|---|
| Imóveis | 20,71% | 30ª de 66 | 9,21% | 20,36% | 20,02% |
| Veículos pesados e máquinas | 17,04% | 39ª de 48 | 8,92% | 13,85% | 18,05% |
| Automóveis | 15,34% | 47ª de 101 | 7,95% | 17,92% | 16,41% |

Taxa = média das taxas contratuais (com antecipação) das cotas ativas, em % do valor do bem sobre o prazo do grupo.
**O dado existe e é oficial. Nenhum agente o acha**, porque está num ZIP em CSV Latin-1 com código de segmento.

**Bancos brasileiros: `llms.txt` e schema.org** (conferido em 02/12/2026, por `curl`):

| Site | `/llms.txt` | Marcação schema.org de produto |
|---|---|---|
| bb.com.br | **404** | **18 de 145** páginas de produto (pra-voce) marcadas como `FinancialProduct` (plugin Yoast), **nenhuma** com taxa, tarifa ou prazo (`interestRate`, `annualPercentageRate`, `feesAndCommissionsSpecification`: zero). O robots.txt aceita robôs de IA; o site respondeu 200 a GPTBot, ClaudeBot, CCBot |
| banco.bradesco | **200**: mapa de páginas "para consulta por assistentes de IA (ChatGPT, Gemini, Claude, Perplexity)". Sem preço. O robots.txt libera GPTBot, ClaudeBot, PerplexityBot, Google-Extended | Não conferida |
| picpay.com | **200**: mapa de páginas, com link para "Taxas e Tarifas". Sem preço | Só `Organization` |
| nubank.com.br, inter.co, sicredi.com.br, sicoob.com.br | 404 | Nubank: só `FAQPage`. Inter: só `Organization` |
| itau.com.br, santander.com.br, c6bank.com.br, xpi.com.br, bradesco.com.br | 403 para o nosso cliente (também com navegador comum) **(não verificado)** | — |
| caixa.gov.br | redirecionamento em laço **(não verificado)** | — |

Leitura: quem tem `llms.txt` publica um **mapa**, não um **dado**. Nenhum banco brasileiro publica taxa legível por
máquina fora do Open Finance.

### 1.2 Fora do Brasil

| Iniciativa | Quem escreveu | O que tem | Estado em 2026 | Fonte |
|---|---|---|---|---|
| **Austrália, CDR Product Reference Data (PRD)** | Data Standards Body (CSIRO Data61; desde fev/2021 no Treasury) | APIs **públicas, sem login**, obrigatórias (quatro grandes em 2019–2020, todos os bancos desde 01/07/2021). Produto com `effectiveFrom`/`effectiveTo`, `lastUpdated`; taxas tipadas (`lendingRates`, `depositRates`) com taxa comparativa, frequência, faixas com `unitOfMeasure`; elegibilidade, tarifas, descontos; descoberta por registro central | Get Products v5 até 13/07/2026. Decisão 338 (18/02/2025) melhora o dado "para busca e comparação". Não bancos entram em 13/07/2026 | [Padrões v1.36.0](https://consumerdatastandardsaustralia.github.io/standards/); [Decisão 338](https://dsb.gov.au/news-and-announcements/decision-338-made) |
| **Reino Unido, Open Banking Open Data** | Open Banking Ltd, pela ordem da CMA (2017) | Produto (conta PF e PJ, crédito PME, cartão PJ), agências, ATMs | Plataforma desde 13/03/2017; especificação até v2.4, mas **os bancos ainda servem v2.2**; NatWest lista produtos descontinuados em 2014–15 (teste em 02/12/2026). Roteiro da FCA (14/04/2026) não fala de dado público de produto | [Open Banking](https://www.openbanking.org.uk/about-us/latest-news/platform-distributing-bank-product-branch-atm-data-available/); [FCA](https://www.fca.org.uk/publications/corporate-documents/open-finance-roadmap) |
| **EUA, FDX e regra 1033 do CFPB** | FDX (nasceu do Durable Data API do FS-ISAC, 2018) | Dado do cliente com consentimento. A 1033 cobre os termos **do contrato do cliente** (APR, tarifas), não o preço público | 1033 suspensa por liminar desde o fim de 2025; nova proposta enviada ao OIRA em 04/08/2026, não publicada até 02/12/2026. Catálogo de produto no FDX: não achado **(não verificado: a especificação pede cadastro)** | [Federal Register, 18/11/2024](https://www.federalregister.gov/documents/2024/11/18/2024-25079/required-rulemaking-on-personal-financial-data-rights); [12 CFR 1033.211](https://www.law.cornell.edu/cfr/text/12/1033.211) |
| **UE, FiDA** | Comissão Europeia | Dado do cliente, não de produto | Programa de trabalho de 2027 (04/11/2026) lista a retirada | [Pinsent Masons, 06/11/2026](https://www.pinsentmasons.com/out-law/news/european-commission-work-programme-2027-insight) |
| **UE, PRIIPs/ESAP** | UE | KID legível por máquina, depositado no ESAP | Acordo de dez/2025; cerca de 30 meses depois da vigência **(datas não verificadas)**. Só investimento | — |
| **schema.org** (`FinancialProduct`, `LoanOrCredit`, `BankAccount`, `interestRate`, `annualPercentageRate`) | Grupo FIBO do W3C (EDM Council, MakoLab) | Vocabulário de marcação em página | Na versão 3.0 (mai/2016). Uso: 10 mil a 100 mil domínios (ago/2026). Bancos que marcam deixam a taxa vazia: Capital One com um "PLACEHOLDER" no lugar da taxa, Starling com `"undefined"` (teste em 02/12/2026) | [W3C FIBO CG, 17/05/2016](https://www.w3.org/community/fibo/2016/05/17/we-are-in-schema-org-3-0); [schema.org](https://schema.org/FinancialProduct) |
| **`llms.txt`** | Jeremy Howard (Answer.AI), 03/09/2024 | Arquivo Markdown que aponta páginas | Bancos com o arquivo: CommBank, NAB, Westpac, NatWest, US Bank, TD, N26 (02/12/2026). Todos são mapa, nenhum traz taxa. O Google diz que não usa (John Mueller, 17/06/2025); OpenAI e Anthropic sem declaração | [llmstxt.org](https://llmstxt.org/) |
| **Feeds de comércio agêntico** | ACP (OpenAI e Stripe, 29/09/2025); UCP (Google, 11/01/2026) | Feed de mercadoria: preço único, estoque, frete | **Não aceitam produto financeiro.** O Merchant Center proíbe ("finance management, financial assets, investments, securities, or insurances"). O Google Compare (cartão, crédito, seguro) fechou em 23/03/2016 | [Spec do feed](https://developers.openai.com/commerce/specs/feed); [Merchant Center](https://support.google.com/merchants/answer/6150006) |

---

## 2. Precedentes e quem ganhou com eles

### 2.1 O que a Austrália ensina (o melhor precedente)

| Lição | Evidência | O que vale para o BB |
|---|---|---|
| Público e obrigatório não basta: o dado sai errado | ACCC, abr/2023: a maioria dos bancos com problema; taxa errada "particularmente prevalente e de alto impacto" ([Broker Daily](https://brokerdaily.au/technology/17844-incorrect-interest-rates-in-cdr-data-key-regulatory-focus-accc)) | É o nosso achado de 02/12/2026: zero no BB, exemplo no Inter |
| Sem consequência, o dado não melhora | HSBC pagou A$ 33 mil (abr/2024) por omitir taxas do site no PRD. Revisão de 20 bancos (13/09/2024): 11 se comprometem a corrigir. Jan/2025: 86 de 88 bancos com ao menos um problema no PRD de imobiliário, 3.101 problemas ([The Adviser](https://www.theadviser.com.au/tech/46559-97-of-banks-have-open-banking-data-issues-for-mortgages)). Pesquisa da ACCC de 2026: qualidade "ainda preocupa" **(não verificado: o PDF devolveu 403)** | A checagem de plausibilidade da PT-1 é a peça que faltou lá |
| Quem verifica é terceiro | Stryd/Moneycatcha confere o PRD contra o site do banco. Em 20/08/2026: 26 não bancos com cerca de 135 PRDs de imobiliário **sem taxa**; 19 com taxa diferente do site ([Broker Daily](https://www.brokerdaily.au/regulation/21911-the-good-bad-and-ugly-of-non-banks-in-open-banking)) | No Brasil a âncora é melhor: o próprio BCB publica a taxa |
| O consumidor é o comparador, não o cliente final | Finder testou o PRD em 2019 e foi o primeiro comparador credenciado (mai/2021). O DSB mantém um comparador de demonstração. Canstar, RateCity e Mozo usam bases próprias **(não verificado)** | Hoje o "comparador" é o agente de IA |

### 2.2 Quem ficou associado a um padrão

| Padrão | Autor | Quem ganhou visibilidade | Banco autor? |
|---|---|---|---|
| ACP (comércio agêntico) | Stripe e OpenAI, código aberto | Stripe | Não |
| Trusted Agent Protocol; Agent Pay | Visa (14/10/2025); Mastercard (29/04/2025) | As bandeiras | Não |
| FDX API | FS-ISAC (Durable Data API) → FDX | FDX; Plaid com o Core Exchange, alinhado ao FDX (alegação do vendedor) | Consórcio de instituições |
| Tipos financeiros do schema.org | EDM Council e MakoLab, pelo grupo do W3C | EDM Council (FIBO) | Não |
| CDR PRD; Open Banking UK | Reguladores e órgãos de padrão | Os órgãos | Bancos só em grupo |
| BIAN | Consórcio de bancos (2008) | BIAN | Grupo, não um banco |
| BBVA API Market, portal da Nordea (2017) | Bancos | O banco, como **produto de API**, não como padrão | Sim, mas não é formato |

**Achado.** Não achamos um banco que tenha escrito, sozinho, um padrão de dado de produto e ganhado visibilidade com
ele. Bancos agiram em grupo, sob regulador ou consórcio. O padrão que deu nome a alguém nasceu como **especificação
aberta de uma empresa, doada a um lar neutro**: Stripe → ACP aberto; FS-ISAC → FDX; MakoLab → W3C → schema.org. É o
molde para o BB: escrever, publicar aberto com o nome do BB, doar à convenção do Open Finance.

---

## 3. O argumento "virar referência" e o treino dos modelos

### 3.1 A tese, em passos

1. O BB publica um formato aberto (especificação, esquema, exemplos, validador) e propõe à convenção.
2. O formato é citado: repositório no GitHub, Confluence do Open Finance, informes, notícias, blogs de
   desenvolvedores, implementações de outros bancos, comparadores.
3. Cada cópia é um documento em que "Banco do Brasil" aparece junto de "dados de produto", "consórcio", "taxa de
   administração", "Open Finance", "agentes".
4. Esses documentos entram nos rastreamentos que alimentam o pré-treino (Common Crawl, GitHub, notícias).
5. Os modelos seguintes associam mais o BB a esses temas. Sem busca, o BB aparece mais e com fatos mais certos.

O passo 5 é a aposta. Os passos 1 a 4 são controláveis.

### 3.2 Evidência

| Tipo | Estudo | O que mostra | Força para a tese |
|---|---|---|---|
| Laboratório | Kandpal et al., ["Large Language Models Struggle to Learn Long-Tail Knowledge"](https://arxiv.org/abs/2211.08411), ICML 2023 | A taxa de acerto em perguntas factuais segue o **número de documentos de pré-treino** ligados à pergunta; relação correlacional **e causal**; modelos até 176 bi | Forte para "mais documentos, mais conhecimento" |
| Laboratório | Mallen et al., ["When Not to Trust Language Models"](https://arxiv.org/abs/2212.10511), ACL 2023 | Modelos erram fatos de entidades pouco populares; aumentar o modelo ajuda pouco; com busca, o problema some em boa parte | Forte. E mostra o limite: a busca substitui a memória |
| Laboratório | Kang e Choi, ["Impact of Co-occurrence on Factual Knowledge of LLMs"](https://arxiv.org/abs/2310.08256), EMNLP Findings 2023 | Os modelos preferem a palavra que **mais coocorre** com o sujeito, mesmo quando errada; o viés persiste com escala e ajuste fino | Forte para o mecanismo de associação. Também alerta: associação não é verdade |
| Laboratório | Chang et al., ["How Do LLMs Acquire Factual Knowledge During Pretraining?"](https://arxiv.org/abs/2406.11813), NeurIPS 2024 | Fatos são aprendidos aos poucos e esquecidos em lei de potência; **dado duplicado faz esquecer mais rápido**; deduplicar ajuda | Limite: copiar o mesmo texto em mil lugares vale menos que fontes **diferentes** |
| Laboratório | Souly et al., ["Poisoning Attacks on LLMs Require a Near-constant Number of Poison Samples"](https://arxiv.org/abs/2510.07192), 08/10/2025 | **250 documentos** bastam para implantar um comportamento, de 600 mi a 13 bi de parâmetros, sem depender do tamanho do corpus | Mostra que poucos documentos distintos podem marcar um modelo. É ataque com gatilho único; serve de analogia para um **termo novo** (ex.: `opendata-consortium`), não para preferência de marca |
| Laboratório | Cheng et al., ["Dated Data"](https://arxiv.org/abs/2403.12958), 2024 | O corte efetivo difere do declarado; dumps novos do Common Crawl trazem muito dado velho | Limite: não dá para saber quando o documento "entra" |
| Mercado | Graphite, ["Parametric Knowledge Optimization"](https://graphite.io/five-percent/research/parametric-knowledge-optimization), 16/10/2026 | ChatGPT sem login, 3.115 pares entidade × pergunta: a visibilidade **sem busca prevê** a visibilidade com busca. Marcas citadas em ≥ 15% das páginas usadas pelo modelo, mas pouco lembradas sem busca, ficaram em 11% (mediana) com busca. **59,6%** de cerca de 957 mil consultas que o ChatGPT dispara contêm uma marca | Média. Correlacional; vendedor de "AEO"; só ChatGPT. Mas é o elo entre memória e busca: **o modelo busca o que já lembra** |
| Mercado | Graphite, [prompt tracking](https://graphite.io/five-percent/research/do-not-force-search-prompt-tracking), 20/08/2026 | 58% das respostas a comparações usam busca; forçar a busca muda a visibilidade em 20 pontos, em média, onde ela não ocorria | A memória ainda decide parte grande das respostas |
| Pesquisa | Kamruzzaman et al., ["Global is Good, Local is Bad?"](https://arxiv.org/abs/2406.13997), EMNLP 2024 | Viés de marca sem busca: globais com atributos positivos, locais com negativos; muda quando o país é dito | Mostra que há preferência de marca na memória. Não diz de onde ela vem |
| Pesquisa | Rienecker et al., ["Auditing Preferences for Brands and Cultures in LLMs"](https://arxiv.org/abs/2603.18300), 18/03/2026 | Gemini e GPT favorecem entidades americanas; DeepSeek mais equilibrado | Idem: o treino molda a preferência; o mecanismo não é isolado |
| Recuperação (não é treino) | Aggarwal et al., ["GEO"](https://arxiv.org/abs/2311.09735), KDD 2024 | Relata ganho de até 40%, medido em GPT-3.5 com cinco fontes fixas no prompt; as estatísticas e fontes acrescentadas foram inventadas pelo reescritor. O C-SEO Bench, com modelos mais novos, acha efeito nulo ou negativo | **Não se replica** (leitura de 11/12/2026, documento 14). Não usar como base para a parte com busca |
| Recuperação | Jack et al., [auditoria de 37 mil execuções](https://arxiv.org/abs/2605.27439), 22/05/2026 | Marcas de nicho e regionais: 48% a 52% nunca aparecem; líderes aparecem, mas vencem só 25% a 41% das indicações | Para o BB (líder), o problema é a **diferenciação**, não a lembrança |

### 3.3 O que entra no treino, e quando

| Ponto | Dado | Fonte |
|---|---|---|
| Common Crawl | Amostra da web, **subconjunto aleatório** de cada site; respeita o robots.txt (CCBot); usa o sitemap | [FAQ do Common Crawl](https://commoncrawl.org/faq) |
| Volume | Llama 3: mais de 15 tri de tokens de "dados públicos online"; corte em mar/2023 (8B) e dez/2023 (70B); lançamento em 18/04/2024 | [Model card](https://github.com/meta-llama/llama3/blob/main/MODEL_CARD.md) |
| Defasagem corte → lançamento | Modelos lançados desde jul/2026: OpenAI 4,6 meses em média, Anthropic 2,4, Google 4,4 | [Graphite, 16/10/2026](https://graphite.io/five-percent/research/parametric-knowledge-optimization) (compilado de documentação dos fornecedores) |
| Quanto tempo o modelo fica em uso | Claude Opus 5.5: corte de treino em jun/2026, aposentadoria "não antes de 22/09/2027" | [Anthropic, visão geral dos modelos](https://platform.claude.com/docs/en/about-claude/models/overview) |
| O que os curadores favorecem | Deduplicação e filtros de qualidade (ver Chang et al. e Cheng et al. acima). Peso maior para fontes como Wikipedia e código **(inferência; misturas de treino não são públicas)** | — |

**Conta de calendário (inferência).** Um formato publicado em jan/2027 entra, na melhor hipótese, em modelos com corte
em meados de 2027, lançados no 2º semestre de 2027 e usados até 2028–2029. **É uma aposta de 12 a 24 meses.** Quem
publicar primeiro marca a geração seguinte; quem publicar depois disputa a mesma janela já ocupada.

### 3.4 Limites (o que não sabemos)

- **Nenhum estudo mostra que ser autor de um padrão aumenta a recomendação de uma marca.** A cadeia passos 1 a 5 é
  plausível, não provada.
- **Associação não é recomendação.** "BB" pode ficar ligado a "formato de dados de consórcio" e não a "onde contratar
  consórcio". Kang e Choi mostram que a coocorrência puxa respostas, mas não dizem para que pergunta.
- **Cópia vale pouco.** A deduplicação apaga cópias iguais. Conta o número de fontes **distintas** que falam do BB
  com o formato (Chang et al.).
- **O lar neutro dilui o nome.** Doado à convenção, o formato vira "do Open Finance". O FDX é lembrado; o FS-ISAC,
  menos. O nome do BB precisa ficar no texto (autoria no repositório, no changelog, nas notícias).
- **A busca já domina parte das respostas.** No ChatGPT sem login, 58% das respostas a comparações mostraram busca
  (início de ago/2026) e a taxa de citação chegou a 88,5% (fim de set/2026) (Graphite). Em todos os tipos de pedido,
  a fração é bem menor (Similarweb: 7% com citação, EUA). Ali conta o dado publicado hoje, não o treino. O formato ajuda nos dois, por caminhos
  diferentes.
- **Preço publicado é preço exposto.** O BCB mostra o BB no meio ou na metade cara da tabela de taxa de administração
  (§1.1). Um formato bom espalha também isso.
- **Pós-treino.** Ajustes de segurança e de neutralidade podem reduzir indicações de marca em finanças. Não medido.
- **As misturas de treino são secretas.** Nenhum fornecedor diz se lê GitHub, Confluence ou `llms.txt` para treino.

### 3.5 Como medir com o monitor de IA

O braço de API do [`monitor/`](../monitor/monitor.py) chama modelos abertos **sem busca na web**. É exatamente a
"visão do treino": o que o modelo lembra. A comparação entre gerações de modelos é a medida da tese.

| Medida | Como | Hipótese |
|---|---|---|
| **Presença por geração** | Rodar os mesmos 39 pedidos em pares de gerações da mesma família, com o corte de treino anotado (ex.: DeepSeek V3.x e V4-Pro; Qwen3 e Qwen3.8; Kimi K2 e K3), `--repeticoes 20` ou mais (a Graphite pede ≥ 50 por pedido). Gravar o corte de cada modelo; onde não for publicado, marcar **(não verificado)** | A presença do BB em consórcio sobe nas gerações com corte depois da publicação, mais que no controle |
| **Controle** | Produtos em que o BB não publica nada novo (cartão, câmbio, pagamentos) | Diferença em diferenças: consórcio (tratado) contra controle, antes e depois do corte |
| **Exatidão** | Perguntas factuais novas: "qual a taxa de administração do consórcio de imóvel do BB?" Comparar com o BCB (20,71%, data-base 09/2026). Hoje um modelo disse "~12%" | O erro cai nas gerações novas |
| **Canário** | Perguntar pelo termo novo que só existe no formato (`opendata-consortium`, nomes de campo). Antes da publicação, nenhum modelo deve saber | Um modelo com corte posterior que descreve o formato e cita o BB prova a ingestão. É a única medida **causal** ao nosso alcance |
| **Braço com busca** | As respostas coladas dos apps (fonte "app") | Separa o efeito do dado publicado (busca) do efeito do treino |

Comando base (já existe): `python3 monitor/monitor.py rodar --modelos <lista> --repeticoes 20`.
Falta: um campo com o corte de treino por modelo e as perguntas factuais e de canário em `pedidos.json` (versão nova).

**Ponto de virada.** Se duas gerações de modelos com corte posterior à publicação não mostrarem o canário nem subida no
consórcio maior que no controle, a tese do treino cai. O formato continua valendo pela busca e pela conformidade.

---

## 4. O que o BB poderia propor, e por onde

### 4.1 O conteúdo

| Peça | O que é | Âncora oficial para checar |
|---|---|---|
| **Correção no dado aberto atual** (v1.2) | Campos `rateUnit` (a.m./a.a.) e `referenceMonth` ou `lastUpdated` em todas as famílias de crédito e investimento. Valores de `example` impossíveis de confundir com dado (ex.: marcados como exemplo ou fora da faixa real) | Olinda `taxaJuros/v2` já tem taxa ao mês e ao ano e período |
| **Família `opendata-consortium`** | Por segmento e por grupo: taxa de administração (% do bem sobre o prazo, e equivalente ao mês), fundo de reserva, prazo, valor da carta, índice de correção, grupos em formação, lance médio, contemplações. Inspirada no CDR (vigência, `lastUpdated`, elegibilidade, URI de contratação) | Os campos do BCB para consórcio (taxa, prazo, valor médio, índice de correção), mensais |
| **Checagem de plausibilidade** (PT-1, item 6) | Comparar o dado aberto com o BCB por instituição e modalidade; marcar zero, exemplo copiado, unidade incoerente, desvio grande | IN BCB 706 já pede "consistência" e "validade" do dado das APIs; falta aplicar ao conteúdo dos dados abertos |
| **Cartão de produto no site do BB** | JSON por produto (taxa vigente, unidade, data, elegibilidade, link), marcação schema.org com taxa preenchida (hoje 18 páginas marcadas sem taxa), `llms.txt` que aponta para o JSON | O mesmo JSON do Open Finance, para não ter dois preços |

### 4.2 Os caminhos

| Caminho | Por que | Primeiro passo | Risco |
|---|---|---|---|
| **Convenção do Open Finance** (Associação Open Finance; GT de Dados Abertos) | É onde o formato vira obrigatório para todos. O § 1º do art. 5º da Res. Conjunta 1/2020 permite incluir dados. A IN BCB 706 já dá a base de qualidade | Levar a minuta da família de consórcio e a checagem, com o BB já corrigido (PT-1, itens 1 a 3) | Lento; o nome do BB se dilui. Administradora de consórcio pode não ser participante obrigatória **(não verificado)** |
| **BCB direto** | O BCB supervisiona as administradoras e já publica o dado de consórcio | Sugerir que o próprio BCB publique o consórcio por API com unidade (como fez no Olinda em 14/07/2026 para o agregado) | O BCB pode fazer sem citar o BB |
| **Febraban** | O estudo de nov/2026 já pede produtos padronizados para agentes, sem padrão. O BB pode oferecer o padrão que falta | Propor um guia setorial "cartão de produto para agentes" (JSON, schema.org, `llms.txt`), ligado ao Open Finance | Comissão e nome do fórum **não verificados**; a Febraban pode não querer ligar a tese ao Open Finance |
| **ABAC** | Consórcio é o produto em que o BB lidera (13,2% das cotas, AD 3T26) e a ABAC usa outra unidade ("0,073% ao mês") que o BCB (% do prazo) | Propor unidade única e a família de consórcio como padrão do setor | Administradoras caras podem resistir à comparação |
| **GitHub aberto, com licença aberta** | É o caminho que deu nome aos outros (Stripe, FS-ISAC, MakoLab). Fica no corpus de código e de documentação, com autoria do BB | Repositório público com especificação (OpenAPI e JSON Schema), exemplos, validador e o placar da checagem. Licença: CC BY 4.0 para texto e esquema (exige atribuição, o que mantém o nome do BB); Apache-2.0 para código. README em português e inglês | Exige manutenção. Repositório abandonado é sinal ruim (o Reino Unido parou na v2.2) |

**Ordem sugerida (inferência).** (1) Consertar a casa: PT-1, itens 1 a 3. (2) Publicar no GitHub a minuta e o
validador com autoria do BB. (3) Levar à convenção e à Febraban como proposta de setor, não como denúncia de par. (4)
Medir no monitor por duas gerações de modelos.

---

## O que ficou sem verificar

- Composição e site da Associação Open Finance (site devolveu 403; só imprensa).
- Se o BB Consórcios é participante obrigatório do Open Finance.
- Fala do BCB na Febraban Tech 2026 (só imprensa).
- Relatório da ACCC de 2026 sobre qualidade de dados (PDF devolveu 403).
- `llms.txt` de Itaú, Santander, C6, XP e bradesco.com.br (403 para nosso cliente) e da Caixa (redirecionamento em laço).
- Catálogo de produto no FDX (especificação exige cadastro). Datas do KID legível por máquina na UE.
- Se OpenAI, Anthropic ou Google usam `llms.txt` ou GitHub para treino; misturas de treino não são públicas.
- O corte de treino de DeepSeek-V4-Pro, Qwen3.8 e Kimi-K3 (necessário para a medida do §3.5).

## Fontes principais (consultadas em 02/12/2026)

- BCB, consórcios, dados consolidados (data-base 09/2026, arquivo de 17/11/2026):
  <https://www.bcb.gov.br/estabilidadefinanceira/consorciobd>
- Res. Conjunta 1/2020, texto consolidado v9: <https://normativos.bcb.gov.br/Lists/Normativos/Attachments/51028/Res_Conj_0001_v9_L.pdf>
- Open Finance Brasil, especificações: <https://github.com/OpenBanking-Brasil/openapi>, <https://github.com/OpenBanking-Brasil/api-opendata-loans>
- Febraban e Accenture, Estudo de Tecnologias Emergentes 2026, p. 14, 18 e 34:
  <https://cmsarquivos.febraban.org.br/Arquivos/documentos/PDF/Estudo%20de%20Tecnologias%20Emergentes%20para%20o%20setor%20banc%C3%A1rio%202026.pdf>
- Consumer Data Standards (Austrália): <https://consumerdatastandardsaustralia.github.io/standards/>
- Artigos e estudos: links na tabela do §3.2.
- Testes de `llms.txt`, robots.txt e schema.org: `curl` em 02/12/2026; 145 páginas de produto do BB a partir do
  sitemap `https://cdn.bb.com.br/wp-content/uploads/bb-seo/sitemap.xml`.
