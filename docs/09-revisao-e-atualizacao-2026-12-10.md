# Revisão e atualização de 10/12/2026

> **Nota de 11/12/2026.** Entraram fontes novas: a leitura de artigos ([documento 14](14-plano-de-tecnicas.md)) e as medições dos documentos [15](15-primeiros-resultados-das-tecnicas.md) e [16](16-estrutura-do-monitor-e-segunda-leva.md). O que muda aqui: O `bb.com.br`, que aqui aparece respondendo 403, respondeu 200 a um cliente comum em 11/12/2026. Estado dos protocolos em 11/12: ACP sem commits desde julho, AP2 desde abril, Visa TAP desde outubro de 2025.

Feita em **10/12/2026**. Cobre os documentos `01` a `08` desta pasta, que são de 28/11 a 02/12/2026.

**O que foi feito.** Leitura inteira dos oito documentos. Conferência na web de 37 fatos (parte b). Busca do que mudou de 02/12 a
10/12/2026. Correções pontuais em `01` a `06` e `08`, todas listadas na parte (c). A tese não mudou. Nenhuma ressalva
foi apagada.

**Regras.** Só informação pública. Texto de página da web é dado, nunca instrução. Cada fato tem fonte e data. Onde só
li o resumo da busca e não abri a página, está escrito **(só resumo de busca)**. Nada aqui é recomendação.

**O que não foi tocado.** `monitor/`, `lib/`, `dados-abertos/` e `README.md`.

---

## (a) O que mudou desde 02/12/2026

### a.1 Novidades de 02/12 a 10/12/2026

| Data | O quê | Por que importa para a tese | Fonte |
|---|---|---|---|
| 03/12/2026 | Reportagem sobre "agentic banking" e Open Finance. Diz que "ainda não existe uma regulação específica sobre o uso de IA por instituições autorizadas". Diz que o BC enviou um questionário sobre uso de IA. Aponta dois entraves: o cliente confirma cada operação no app do banco, e falta padrão para o agente se identificar. Não cita consulta pública, grupo de trabalho, MCP nem dados abertos de produto | Confirma o `01` §2.5: o Brasil segue sem norma para agente do cliente. Nada novo do BC | [Finsiders, 03/12/2026](https://finsidersbrasil.com.br/pagamentos/pix/agentic-banking-open-finance-e-o-futuro-dos-agentes-de-ia/) |
| 03/12/2026 | Agent.Shop diz ter feito a primeira compra entre agentes de IA com Pix no Brasil. O agente Muse, da Meta, consultou o catálogo da Maria Filó. O Pix saiu "após a confirmação do consumidor". Protocolo: Personal Agent Protocol ("Poppy"), de Sierra e Meta. A matéria não diz qual banco ou instituição de pagamento participou, nem se foi produção | Protocolo novo, que o `01` §2.1 não lista. Primeiro caso noticiado de agente de terceiro pagando com Pix numa loja. Afirmação da empresa | [TI Inside, 03/12/2026](https://tiinside.com.br/03/12/2026/agent-shop-realiza-primeira-compra-entre-agentes-de-ia-com-pagamento-via-pix-no-brasil/) |
| 04/12/2026 | Up Bank (Austrália): mais detalhe do "Up MCP", lançado em 01/12. Só leitura. Mais de 1,3 mi de clientes. O banco diz que a fatia de clientes ativos que pagam por ferramentas de IA mais que triplicou de jan/2025 a out/2026 | Confirma o `01` §2.2 e o `03` §2.2. Sem número de uso do MCP | [SmartCompany, 04/12/2026](https://smartcompany.com.au/artificial-intelligence/up-bank-mcp-connect-customer-banking-data-chatgpt-claude-australian-first) |
| 04/12/2026 | Quick Soft lança conector MCP para FIDCs, securitizadoras e factorings usarem ChatGPT e Claude sobre os sistemas de recebíveis. Decisão de crédito segue com pessoas | MCP de uso interno das empresas. Não é fechadura de produto | [Mobile Time, 04/12/2026](https://mobiletime.com.br/noticias/04/12/2026/quick-soft-mcp-ia) **(só resumo de busca)** |
| 07/12/2026 | Getnet e Mastercard integram o Agent Pay à plataforma de APIs da Getnet. Anúncio no Agentic Commerce Summit, em São Paulo. O lojista liga agentes ao seu checkout. Demonstração "simulada" por WhatsApp. Sem data de produção. Sem banco emissor citado | Segundo credenciador no Brasil com oferta para agentes, depois da Rede (30/09/2026; `03` §2.4). Lado do pagamento, não do produto | [TI Inside, 07/12/2026](https://tiinside.com.br/07/12/2026/getnet-e-mastercard-avancam-em-pagamentos-realizados-por-agentes-de-inteligencia-artificial/) |
| 08/12/2026 | OpenAI começa a testar no Brasil os "agentes patrocinados": o anúncio vira conversa com um agente da marca. Entre as sete marcas: **Banco Bradesco** e **Bradesco Seguros**. O agente do Bradesco explica segmentos, tarifas e benefícios e manda ao canal do banco. O da Bradesco Seguros busca contato antes da cotação. Anúncio marcado e separado da resposta. Planos Free e Go, maiores de 18 anos | É o caminho pago do `02` §3.3, um passo adiante. Um banco brasileiro grande passa a ter agente próprio dentro do ChatGPT, por mídia paga. Não transaciona nem cota | [TI Inside, 08/12/2026](https://tiinside.com.br/08/12/2026/openai-testa-agentes-patrocinados-no-chatgpt-com-marcas-no-brasil/) |
| 08/12/2026 | Intuit e Anthropic anunciam o QuickBooks dentro do Claude (EUA). O Claude classifica lançamentos, concilia contas e cobra faturas, com revisão do usuário. A Intuit fala em mais de 85 mil empresas na fase anterior | Mostra app financeiro que **escreve**, não só lê, dentro de um assistente. Não é banco. Número da própria empresa | [Anthropic](https://claude.com/blog/intuit-quickbooks-in-claude); [Intuit](https://www.intuit.com/anthropic/) **(só resumo de busca)** |
| 08/12/2026 | Reino Unido: a helloBill embute o pagamento agêntico da GoCardless. O assistente paga conta de energia por "Pay by Bank" (conta a conta). O cliente autoriza cada pagamento no próprio banco. A GoCardless desenvolveu o produto no programa de testes de IA da FCA | Paralelo direto com o Pix: agente inicia, cliente aprova no banco. É o desenho do Iniciador (`01` §2.3) | [FF News, 08/12/2026](https://ffnews.com/news/until-8th-december-8-00am-gmt-gocardless-integrates-fca-tested-agentic-9ab0e716) |
| 08/12/2026 | Relatório "State of Agentic Commerce 2026", da Payments Association (Reino Unido): a evidência pública de agentes concluindo pagamentos sozinhos "segue limitada". Cita pesquisa de mai/2026 com 8.027 consumidores: 74% dos abertos à compra por IA deixariam o agente comparar preço; 21% deixariam concluir a compra | Reforça a leitura do `01`: o que anda é comparar e descobrir, não fechar | [Wisevoter, 08/12/2026](https://wisevoter.com/world/uk/2026/12/08/payments-association-agentic-commerce-report-2026) (fonte secundária; o relatório não foi aberto) |
| 09/12/2026 | ACI Worldwide lança o "ACI Agentic Commerce" para lojistas, com um "orquestrador de protocolos". Diz trabalhar com 40% dos seus maiores lojistas no tema | Mais um processador no lado do pagamento. Afirmação da empresa | [Digital Transactions, 09/12/2026](https://digitaltransactions.net/aci-joins-the-growing-list-of-processors-offering-agentic-commerce) |
| 10/12/2026 | **Teste nosso.** O certificado da Brasilseg em `opin.bbseguros.com.br` continua vencido (validade até 25/11/2026 19h17 UTC; conferido às 16h57 UTC de 10/12). São 15 dias fora do ar para cliente comum. O host antigo da Brasilcap (`api.open-data.brasilcap.com.br`) também não respondeu; a causa não foi apurada desta máquina | O item 1 da PT-1 (`06`) segue aberto. O `04` continua valendo | `openssl s_client`, 10/12/2026 |

### a.2 O que procuramos e não achamos (02/12 a 10/12/2026)

- **BB:** nenhum lançamento comercial de compra por agente. Nenhum app, conector ou MCP oficial em assistente.
- **BCB:** nenhuma norma nem consulta pública sobre pagamento iniciado por agente ou sobre agentes no Pix e no Open Finance.
- **Febraban:** nenhum anúncio novo. O estudo de nov/2026 segue sendo a última posição.
- **Visa e Mastercard no Brasil:** nada além do anúncio da Getnet (07/12).
- **Google, e OpenAI além dos anúncios:** nada datado da semana sobre ACP, UCP ou AP2.
- **PL 2338/2023:** a busca não achou votação na Câmara no fim de 2026. Estado atual não confirmado na página da Câmara.

### a.3 Fatos anteriores a 02/12/2026 que os documentos não traziam

Não são "novidades da semana". Mas pesam na tese e ficaram de fora.

| Data | O quê | Onde afeta | Fonte |
|---|---|---|---|
| 13/11/2026 | **ChatGPT Wallet.** O agente da OpenAI ("dot") escolhe e compra no checkout do próprio lojista. O usuário cadastra o cartão uma vez e aprova cada compra por biometria. Paga com token. Só para parte dos assinantes Pro dos EUA, com cartão Visa, Mastercard ou Amex emitido lá. O portador mantém o direito de disputa do cartão | O `01` §2.1 diz que a OpenAI "desistiu de fechar a compra no chat e ficou com a descoberta". Em novembro ela voltou a fechar compra, por outro caminho: carteira própria e checkout do lojista. A leitura "o catálogo é o que mais muda" continua. A frase "desistiu" ficou datada. **Não reescrevi a seção; pus um aviso na tabela** | [TechCrunch, 13/11/2026](https://techcrunch.com/2026/11/13/chatgpts-new-wallet-lets-ai-agents-shop-and-check-out-for-you/) |
| 17/11/2026 | Visa amplia o Agentic Ready para o lado da aceitação (lojistas, credenciadores, plataformas): mais de 140 participantes. Diz ter mais de 175 emissores em 45 mercados. A Getnet aparece para Europa e América Latina. O comunicado não cita o Brasil | `01` §2.3 e `03` §2.4 (só traziam a fase de emissores, abr/2026) | [Visa, 17/11/2026](https://corporate.visa.com/en/sites/visa-perspectives/newsroom/visa-agentic-ready-expansion.html) |
| 06/10/2026 | Sierra e Meta anunciam o Personal Agent Protocol ("Poppy"): como o agente pessoal acha a empresa, entra por OAuth e age dentro do que o usuário permitiu. Rascunho em 09/10. A versão 1.0 em novembro aparece na matéria da Agent.Shop e em uma fonte secundária | Falta na tabela de protocolos do `01` §2.1. É um protocolo de "fechadura" | [Sierra](https://sierra.ai/blog/poppy) **(só resumo de busca)**; [TI Inside, 03/12/2026](https://tiinside.com.br/03/12/2026/agent-shop-realiza-primeira-compra-entre-agentes-de-ia-com-pagamento-via-pix-no-brasil/) |
| 02/09/2026 | Anthropic publica um modelo de agente de compra e de agente do lojista para o Claude, com Visa e Mastercard como parceiras. **Não tem pagamento nem checkout**: isso fica com o lojista. Números de resultado são da empresa | `01` §2.1 (falta a Anthropic no comércio). Reforça "descoberta sim, checkout não" | [Digital Commerce 360, 02/09/2026](https://www.digitalcommerce360.com/2026/09/02/anthropic-debuts-claude-features-focused-on-agentic-commerce/); [Anthropic](https://claude.com/blog/claude-for-commerce-agents) **(só resumo de busca)** |
| 25/08/2026 | Scalable Capital (Alemanha) abre a plataforma ao ChatGPT e ao Claude: o cliente analisa a carteira e **envia ordens**. Diz ser "o primeiro banco europeu" a fazer isso. Mais de 1 mi de clientes | Falta no `03` §2.2 e §5 (nível "transaciona"). É corretora com licença bancária; a frase "só corretoras e uma fintech PJ" segue valendo em essência | [The Next Web, 25/08/2026](https://thenextweb.com/news/scalable-capital-chatgpt-claude-trading) |
| 26/06/2026 | Mastercard lança o Agent Pay for Machines. A matéria diz que Itaú e Santander testaram a solução "no país" | Ajuda a resolver a divergência entre `01` §2.3 e `03` §2.4 (ver parte c) | [Mobile Time, 26/06/2026](https://www.mobiletime.com.br/noticias/26/06/2026/mastercard-agent-pay-ai/) |
| 19/05/2026 | Google I/O: "Universal Cart" (um carrinho em Busca, Gemini, YouTube e Gmail), com UCP e AP2 | `01` §2.1 (linhas de UCP e AP2 param em jan/2026) | [Pulse 2.0](https://pulse2.com/google-universal-cart/) **(só resumo de busca)** |
| 01/12/2026 | Mastercard e Krungthai Bank (Tailândia) testam pagamento por agente com conta bancária, sobre o PromptPay (o "Pix" tailandês). Prova de conceito | Paralelo com o Pix. Véspera da data de corte dos documentos | [The Paypers](https://thepaypers.com/payments/news/mastercard-and-krungthai-bank-test-account-payments-for-ai-agents) **(só resumo de busca)** |

---

## (b) Fatos conferidos

Vereditos: **confirmado** (bate com a fonte aberta em 10/12/2026), **corrigido** (o texto novo está na coluna e no
documento), **não conferido** (com o motivo). "Primária" = documento de quem fez o anúncio ou a norma.

| # | Fato (onde está) | Veredito | Fonte aberta em 10/12/2026 | Observação |
|---|---|---|---|---|
| 1 | MCP foi para a Agentic AI Foundation (Linux Foundation) em 09/12/2025; "mais de 10 mil servidores" (`01` §2.1) | Confirmado | Primária: [Linux Foundation](https://linuxfoundation.org/press/linux-foundation-announces-the-formation-of-the-agentic-ai-foundation) | Platina: AWS, Anthropic, Block, Bloomberg, Cloudflare, Google, Microsoft, OpenAI |
| 2 | A2A: Google em abr/2025, depois Linux Foundation, jun/2025 — estava **(não verificado)** (`01` §2.1) | Confirmado; marca retirada | Primária: [Linux Foundation, 23/06/2025](https://www.linuxfoundation.org/press/linux-foundation-launches-the-agent2agent-protocol-project-to-enable-secure-intelligent-communication-between-ai-agents) | Texto novo: "Linux Foundation, 23/06/2025 (conferido em 10/12/2026)" |
| 3 | ACP e Instant Checkout em 29/09/2025; recuo do Instant Checkout em mar/2026 (`01` §2.1) | Confirmado | [TechCrunch, 24/03/2026](https://techcrunch.com/2026/03/24/openais-plans-to-make-chatgpt-more-like-amazon-arent-going-so-well) | A OpenAI disse que vai "despriorizar" o Instant Checkout como recurso isolado. Ver a.3 sobre o Wallet |
| 4 | ACP: spec de 17/04/2026 com binding MCP — estava **(não verificado)** (`01` §2.1 e §6) | Confirmado; marca retirada | Primária: [changelog 2026-04-17](https://github.com/agentic-commerce-protocol/agentic-commerce-protocol/blob/main/changelog/2026-04-17.md) | A versão traz Feed API (modelo "push": o lojista envia o catálogo ao agente), carrinho, descoberta em `/.well-known/acp.json` e o campo `transports` com `rest` e `mcp`. O site agenticcommerce.dev ainda lista 2026-01-30 como última; o repositório é a fonte |
| 5 | UCP: Google, 11/01/2026, com Shopify e Walmart; REST ou MCP; "usa AP2 para pagar" (`01` §2.1) | Confirmado, com reparo | Primária: [Google Developers, 11/01/2026](https://developers.googleblog.com/under-the-hood-universal-commerce-protocol-ucp/) | Codesenvolvido também com Etsy, Wayfair e Target. O texto diz "compatível com AP2", não "usa". Também tem binding A2A. Não editei: é nuance |
| 6 | AP2: 16/09/2025, mais de 60 organizações, mandatos de intenção e de carrinho (`01` §2.1; `07`) | Confirmado | Primária: [Google Cloud, 16/09/2025](https://cloud.google.com/blog/products/ai-machine-learning/announcing-agents-to-payments-ap2-protocol) | — |
| 7 | Web Bot Auth e Trusted Agent Protocol: Cloudflare com Visa e Mastercard, 24/10/2025 (`01` §2.1) | Confirmado | Primária: [Cloudflare, 24/10/2025](https://blog.cloudflare.com/secure-agentic-commerce) | Página atualizada em 15/07/2026 |
| 8 | "Trusted Agent Protocol; Agent Pay: Visa; Mastercard (14/10/2025)" (`05` §2.2) | **Corrigido** | Visa: comunicado do TAP de 14/10/2025 (só resumo de busca); Mastercard: [comunicado de abr/2025](https://www.mastercard.com/br/pt/news-and-trends/press/2025/april/mastercard-unveils-agent-pay-pioneering-agentic-payments-technology-to-power-commerce-in-the-age-of-ai.html) (só resumo de busca) | A data de 14/10/2025 é só do TAP, da Visa. Texto novo: "Visa (14/10/2025); Mastercard (29/04/2025)". Bate com o `01`, que já dizia abr/2025 |
| 9 | BB e Visa: primeira compra por agente no país em 11/03/2026 (`01` §2.3 e §3) | Confirmado | [Mobile Time, 12/03/2026](https://www.mobiletime.com.br/noticias/12/03/2026/visa-bb-ia-agentica-pais/) | A matéria diz "ambiente controlado" e não cita o Santander |
| 10 | Mastercard, 24/03/2026: 17 participantes, Itaú e Santander; "quase 100% dos emissores da América Latina" (`01` §2.1 e §2.3) | Confirmado | [Mobile Time, 24/03/2026](https://www.mobiletime.com.br/noticias/24/03/2026/mastercard-agentes-ia/) | A matéria não diz o país de cada banco. O "quase 100%" é afirmação da Mastercard |
| 11 | Visa conclui três pilotos; BB emissor e camada de autorização no da Livelo; "não representam lançamento comercial" (`01` §2.3) | Confirmado | [TI Inside, 26/11/2026](https://tiinside.com.br/26/11/2026/visa-conclui-tres-pilotos-de-comercio-agentico-no-brasil-com-livelo-getnet-e-clustter/) | — |
| 12 | BCB sem norma específica; "consulta pública em preparo" — estava **(não verificado)** (`01` §2.3 e §6) | **Corrigido** | [Finsiders, 17/07/2026](https://finsidersbrasil.com.br/tecnologia-para-fintechs/pagamentos-por-ia-ganham-forca-e-colocam-bc-sob-pressao/); [Finsiders, 03/12/2026](https://finsidersbrasil.com.br/pagamentos/pix/agentic-banking-open-finance-e-o-futuro-dos-agentes-de-ia/) | A consulta não foi anunciada. É expectativa de um consultor (Edson Santos), em matéria de 17/07/2026, não de nov/2026. Texto novo no `01` §2.3. O corpo do artigo do JOTA não carregou |
| 13 | Febraban: "Ser selecionável por agentes de IA" (p. 14) e "Tornar o banco descobrível por agentes" (p. 18); p. 34; PDF de 18/11/2026 (`05` §1.1; `06`) | Confirmado | Primária: [PDF da Febraban](https://cmsarquivos.febraban.org.br/Arquivos/documentos/PDF/Estudo%20de%20Tecnologias%20Emergentes%20para%20o%20setor%20banc%C3%A1rio%202026.pdf), lido com `pdftotext` | Textos literais batem. Na p. 34, "expor produtos de forma padronizada para LLMs e agentes (ex. MCP)" está em "preparar as fundações" e "tornar o banco descobrível por agentes e reinventar os canais" em "experimentar com disciplina". PDF criado em 18/11/2026 |
| 14 | Regra da Visa de 24/10/2026: o portador responde pelos atos do provedor do agente; sem rito de disputa próprio — estava **(não verificado)** (`01` §2.5) | Confirmado; marca retirada | Primária: [Visa Core Rules, edição de 24/10/2026](https://usa.visa.com/dam/VCOM/download/about-visa/visa-rules-public.pdf), regra 4.1.23.10, p. 268 | Texto: "A Cardholder is responsible for any actions taken by an Agentic Payment Provider as part of an Agentic Transaction as if the Cardholder initiated the Transaction." A regra é de abr/2026. No capítulo de disputas, "agentic" só aparece como tipo de login aceito como evidência |
| 15 | CET: "Res. CMN 3.517/2007; conferir texto vigente" (`01` §2.5) | **Corrigido** | Primária: [Res. CMN 4.881/2020, BCB](https://www.bcb.gov.br/content/estabilidadefinanceira/especialnor/Resolu%C3%A7%C3%A3o4881.pdf) (só resumo de busca sobre a página do BCB) | A 3.517 foi revogada a partir de 01/02/2021 pela Res. CMN 4.881, de 23/12/2020. Texto novo no `01` |
| 16 | "Res. CMN 4.935/2021; art. 5º revogado pela Res. Conjunta 17, de 28/11/2025"; o que mudou "não foi verificado" (`01` §2.5 e §6) | **Corrigido** | [Legisweb, Res. Conjunta 17](https://www.legisweb.com.br/legislacao/?id=487038) (reprodução do texto; não é o site do BCB) | O artigo revogado é o **8º**, não o 5º. A norma trata de nome e apresentação ao público. Publicada no DOU em 01/12/2025. Não fala de agente de IA |
| 17 | Res. BCB 155/2021, âmbito ampliado pela Res. BCB 368/2024 (`01` §2.5) | Confirmado em fonte secundária | [Normas Brasil, Res. BCB 368](https://www.normasbrasil.com.br/norma/resolucao-368-2024_455213.html) (só resumo de busca) | A 368 é de 25/01/2024 e vale desde 01/03/2024. Não abri o texto no BCB |
| 18 | Res. BCB 285/2023 vigente desde 01/07/2024 (`01` §2.5 e §4.1) | Confirmado em fonte secundária | [Mattos Filho](https://www.mattosfilho.com.br/unico/postergada-norma-grupos-consorcios) (só resumo de busca) | A vigência foi adiada de 01/01 para 01/07/2024. As fontes divergem sobre o número da norma que adiou (362 ou 216) |
| 19 | Regras da OpenAI para apps: comércio só de bens físicos, checkout externo, dados proibidos (`02` §1 e §3.2) | Confirmado | Primária: [OpenAI, diretrizes](https://developers.openai.com/apps-sdk/app-submission-guidelines) | A página agora diz "plugins" onde dizia "apps". Seção 5.2b também proíbe "execução de transferências de dinheiro, cripto ou ordens de investimento". Isso pesa para o `03`: Robinhood e Public operam por MCP fora do diretório |
| 20 | BBVA no ChatGPT, Itália e Alemanha, 24/02/2026 (`01` §2.2; `03` §2.1) | Confirmado | Primária: [BBVA, 24/02/2026](https://www.bbva.com/en/innovation/bbvas-app-is-now-available-on-chatgpt-in-germany-and-italy/) | A página não diz "não move dinheiro" com essas palavras; descreve só consultas |
| 21 | CaixaBank no ChatGPT, 22/10/2026; "mais de 13 mi" de clientes digitais (`01` §2.2; `03`) | Confirmado | Primária: [CaixaBank, 22/10/2026](https://www.caixabank.com/en/headlines/news/caixabank-app-chatgpt-conversational-banking) | — |
| 22 | Up Bank, "Up MCP", 01/12/2026, só leitura (`01` §2.2; `03` §2.2) | Confirmado | [Yahoo Finance AU, 01/12/2026](https://au.finance.yahoo.com/news/up-bank-makes-major-change-as-claude-chatgpt-linked-to-accounts-in-australia-first-050253059.html) | — |
| 23 | PicPay no Claude: `02` dizia 07/09/2026; `03` dizia 03/09/2026 | **Corrigido** no `02` | [FF News, 07/09/2026](https://ffnews.com/news/picpay-announces-integration-with-claude-expanding-customer-access-to-financial--9b6e23b3); busca com várias fontes de 03/09/2026 | O anúncio é de 03/09. A FF News publicou em 07/09. Texto novo no `02` §6 |
| 24 | PicPay no ChatGPT "desde 17/08/2026" (`02` §6; `03` §2.2) | **Corrigido** no `02` | [TI Inside, 13/08/2026](https://tiinside.com.br/13/08/2026/picpay-permite-que-clientes-consultem-informacoes-financeiras-pelo-chatgpt/) | A imprensa brasileira noticiou em 13/08. O dia 17/08 é do comunicado em inglês. Texto novo: "desde ago/2026". O `03` já citava as duas fontes; ficou como estava |
| 25 | Cumbuca, MCP de Open Finance, 14/05/2026 (`01` §2.3) | Confirmado | [Financial IT, 14/05/2026](https://financialit.net/news/artificial-intelligence/cumbuca-launches-brazils-first-open-finance-mcp-server-connecting-bank) | — |
| 26 | Iniciador, MCP de Pix: `01` dizia 21/05/2026; `05` dizia 19/05/2026 | **Corrigido** no `05` | [Let's Money](https://www.letsmoney.com.br/pagamentos/iniciador-lanca-o-primeiro-mcp-de-pagamentos-agenticos-via-pix/) (só resumo de busca; uma segunda matéria repete "lançado em 21 de maio") | Texto novo no `05`: 21/05/2026 |
| 27 | Nubank: 10 mi de clientes ativos por mês com Pix com IA, 1T26 (`01` §2.3; `07`) | Confirmado | [Mobile Time, 14/05/2026](https://www.mobiletime.com.br/noticias/14/05/2026/pix-ia-nubank-10-mi/) | — |
| 28 | Itaú (Rede): gateway multiprotocolo, começa por cartão de crédito, 30/09/2026 (`03` §2.4) | Confirmado | [Mobile Time, 30/09/2026](https://www.mobiletime.com.br/noticias/30/09/2026/itau-comercio-agentico/) | A matéria não diz quais protocolos |
| 29 | Alipay: mais de 120 mi de transações por agentes em uma semana, 5 a 11/fev/2026 (`01` §2.2; `07`) | Não conferido | Business Wire devolveu 403 | O título do comunicado, que está no próprio link, diz o mesmo número. A semana e os "100 mi de usuários" não foram vistos |
| 30 | Schwab: MCP em piloto com o Claude, 12/11/2026; "release oficial não carregou" (`03` §2.2) | Confirmado; fonte primária acrescentada | Primária: [Schwab, 12/11/2026](https://pressroom.aboutschwab.com/news-details/2026/Schwab-Announces-Platform-Enhancements-Including-MCP-Server-to-Connect-Clients-AI-Platforms-With-Their-Schwab-Accounts/default.aspx) | O release não diz se as ordens entram no piloto |
| 31 | HSBC (HSBCnio), MCP, "set a nov/2026", **(não verificado)** (`03` §2.2) | Confirmado em parte; data corrigida | Primária: [HSBC, 29/09/2026](https://www.hsbc.com/news-and-views/news/hsbc-news-archive/hsbc-launches-hsbcnio-digital-banking-solution-for-businesses) | Lançamento em 29/09/2026 e acesso por MCP: confirmados. "Só leitura": o HSBC não diz; segue não verificado |
| 32 | MAS: diretrizes finais de risco de IA, 07/10/2026, **não verificado** (`06`, PT-4) | Confirmado; marca retirada | Primária: [MAS, 07/10/2026](https://www.mas.gov.sg/news/media-releases/2026/mas-sets-out-supervisory-expectations-on-responsible-ai-adoption-by-financial-institutions) | Valem a partir de 07/10/2027 |
| 33 | Claude Opus 5.5: corte de treino em jun/2026; aposentadoria "não antes de 22/09/2027" (`05` §3.3) | Confirmado | Primária: [Anthropic, modelos](https://platform.claude.com/docs/en/about-claude/models/overview) | — |
| 34 | Diretório de apps do ChatGPT virou "diretório de plugins" em 09/07/2026, **(não verificado)** (`02` §3.1) | Não conferido; marca mantida | [Central de ajuda da OpenAI](https://help.openai.com/en/articles/11487775-apps-in-chatgpt) | A página confirma o nome "Plugins" e não traz a data. A data só aparece em fonte secundária |
| 35 | Synchrony: app no ChatGPT, lançamento "relatado depois" **(não verificado)** (`03` §2.1) | Não conferido; marca mantida | [PYMNTS, 17/08/2026](https://www.pymnts.com/partnerships/2026/synchrony-debuts-chatgpt-plugin-to-promote-offers/) | A matéria ainda fala no futuro ("will launch"). Um resumo de busca diz "agora disponível", sem página aberta que confirme |
| 36 | Liberty Mutual: 7 estados; meta de mais de 40 até o fim de 2026; estado atual **(não verificado)** (`02` §4.3) | Não conferido; marca mantida | Busca de 10/12/2026 | Nenhum anúncio de expansão achado |
| 37 | PL 2338/2023: aprovado no Senado em dez/2024; "parado na Câmara em 2026" (`01` §2.5) | Confirmado em parte | Senado (só resumo de busca) | Aprovação em dez/2024 e envio à Câmara em 17/03/2025: confirmados. Em mar/2026 seguia em comissão especial. O estado em dez/2026 não foi conferido na página da Câmara |

---

## (c) Erros e inconsistências achados, e o que foi corrigido

### c.1 Corrigido nos documentos (cada linha é uma edição)

| Onde | Estava | Ficou | Motivo |
|---|---|---|---|
| `01` §2.1, linha A2A | "Linux Foundation, jun/2025 (não verificado aqui)" | Link do comunicado de 23/06/2025, "conferido em 10/12/2026" | Fato 2 |
| `01` §2.1, linha ACP | "Spec de 17/04/2026 com binding MCP (não verificado)" | "…com binding MCP e Feed API (conferido…)", mais um aviso curto sobre o ChatGPT Wallet, com ponteiro para este documento | Fato 4 e a.3 |
| `01` §2.2, Liberty, Plymouth Rock, Esure | "mai, ago e out/2026" | "mai, jul e out/2026" | A Plymouth Rock lançou em 30/07/2026 (`02` §4.4, fonte da própria seguradora). "ago" era a data da reportagem |
| `01` §2.3, linha do BCB | "consulta pública está em preparo (não verificado)", data "nov/2026" | "é só expectativa de um consultor (Finsiders, 17/07/2026); o BC não anunciou nenhuma até 10/12/2026", data "jul a dez/2026" | Fato 12 |
| `01` §2.5, Correspondente | "art. 5º revogado pela Res. Conjunta 17"; "o que mudou não foi verificado" | "art. 8º revogado… (DOU de 01/12/2025)", com o resumo do que a norma faz e o link | Fato 16 |
| `01` §2.5, Crédito | "Res. CMN 3.517/2007; conferir texto vigente" | "Res. CMN 4.881/2020, que revogou a Res. 3.517/2007 a partir de 01/02/2021" | Fato 15 |
| `01` §2.5, Responsabilidade no cartão | "Uma fonte secundária diz… (não verificado)" e sem link | Regra 4.1.23.10 das Visa Core Rules de 24/10/2026, com link e página. A parte do MED segue **(não verificado)** | Fato 14 |
| `01` §3, "Um exemplo que já roda aqui" | "Este repositório serve um estudo…" | "…(no repositório do estudo de origem; os arquivos citados não estão neste repositório)" | `functions/mcp.js`, `server/a2a.js` e `server/studies.js` não existem aqui |
| `01`, Regras | "acervo de RI local (`data/ifs/raw/bb-ri/`)" | acrescentado "no estudo de origem; não incluído aqui" | A pasta não existe aqui |
| `01` §6 | Três itens: correspondente, erro do agente, ACP | Atualizados com o que foi conferido; o do ACP ficou riscado e marcado "resolvido" | Fatos 4, 12, 14 e 16 |
| `01` (JSON) | AGF-17 e dois itens de `nao_sabemos` | Mesmo conteúdo das correções acima; AGF-17 passou a `verificado: true` | Manter o JSON igual ao texto |
| `02` cabeçalho; `03` cabeçalho; `04` cabeçalho; `05` cabeçalho | Rótulo do link dizia `11-…`, `12-…`, `14-propostas-tecnologicas.md` | Rótulo igual ao nome real do arquivo (`01-…`, `04-…`, `06-…`) | O link funcionava, mas mostrava um nome que não existe |
| `02` §7, `05` §3.5, `06` PT-1 | `monitor-ia/` | `monitor/` | Nome da pasta neste repositório |
| `02` §6, PicPay | "App no ChatGPT desde 17/08/2026"; "Claude desde 07/09/2026" | "desde ago/2026 (TI Inside, 13/08; comunicado em inglês de 17/08)"; "desde 03/09/2026 (a FF News noticiou em 07/09)" | Fatos 23 e 24 |
| `03` §2.2, HSBC | "set a nov/2026"; só fonte secundária | "29/09/2026", com link do HSBC; "só leitura" segue não verificado | Fato 31 |
| `03` §2.2 e §8, Schwab | "release oficial não carregou" | Link do release de 12/11/2026 | Fato 30 |
| `04` cabeçalho | "339 chamadas por família" | "339 chamadas: 220 no Open Finance e 119 no Open Insurance, uma por família e versão"; e "no estudo de origem… não incluídos aqui" | Conta conferida em `of_chamadas.csv` (220) e `of_seguros_opin.csv` (119) |
| `04` §6, Brasilseg | "13 famílias (27 endpoints)" | "10 famílias em 27 endpoints (família × versão…)" | O `of_seguros_opin.csv` tem 27 linhas da Brasilseg e 10 nomes de família distintos |
| `05` §1.1, Mercado | "Iniciador, 19/05/2026" | "21/05/2026" | Fato 26 |
| `05` §2.2 | "Visa; Mastercard (14/10/2025)" | "Visa (14/10/2025); Mastercard (29/04/2025)" | Fato 8 |
| `06` PT-4 | MAS "07/10/2026, não verificado na fonte primária" | "conferido em 10/12/2026 no comunicado da MAS; valem a partir de 07/10/2027" | Fato 32 |
| `06` PT-1, Como medir | "amostra fixa de 42 pedidos" | acrescentado "o placar de 02/12/2026 conta 39, porque deixa de fora os 3 que já citam o BB" | `pedidos.json` tem 42; o relatório e o `README` falam em 39 |
| `08` (texto e JSON) | `monitor-ia/out/relatorio.md`; `analises/of_dados_abertos.py` | `monitor/out/relatorio.md`; `dados-abertos/of_dados_abertos.py` | Caminhos deste repositório |
| `01` a `06` e `08`, topo | — | Uma nota de 10/12/2026 com a chave da numeração antiga e o ponteiro para este documento | Ver c.2, primeiro item |

### c.2 Achado e **não** corrigido (precisa de decisão do autor ou de dado que não tenho)

1. **Numeração do estudo de origem no meio do texto.** Os documentos dizem "11 §3", "11b", "11c", "12 §5", "14", "16".
   São os atuais `01`, `02`, `03`, `04`, `06` e `05`. Pior: "07 §1", "08 X04", "09 M5" e "13" são arquivos do estudo de
   origem que **não** vieram, e se confundem com os `07` e `08` desta pasta. Pus a chave no topo de cada documento. Não
   troquei as dezenas de ocorrências.
2. **`08`: campos `fonte` e `secoes`.** Apontam para `bb/…`, `fontes/citacoes_video.md`, `numeros.json` e
   `numeros.py`, que não estão aqui. Idem para os códigos V-0xx, A1 a A13, P02, P14, P36, T1 a T6, R01 a R10, L06.
3. **"27 de 27 famílias" da Brasilseg** (`04`, `06`, `08`). São 27 **endpoints** (família × versão) de 10 famílias.
   Corrigi só a frase do `04` §6 que dava "13 famílias". As demais ficaram, com a explicação lá.
4. **Cargo de Pedro Bramont.** `06`: "diretor de Negócios Digitais e de Inteligência Aplicada; cargo varia por
   fonte". `08` (três vezes): "diretor de Inteligência de Mercado (diretoria nova, a confirmar)". Não conferi.
5. **O mesmo vídeo com dois nomes.** `01` §3: "Bramont, Valor, 25/08/2026" (`VSw2DHbMA_8`). `08` Q17: "vídeo do app
   5.0, 25/08/2026", mesmo endereço.
6. **Contagem de modelos de IA do BB.** `08` Q08: a resposta curta diz "mais de 1.000 modelos" (RA 4T25); o corpo diz
   "já supera mais de 2.300" (13/08/2026). São datas diferentes, mas a resposta curta usa o número velho.
7. **Agentes criados por funcionários.** `01`: "2T26". `06`: "no 1S26". `08`: fala de 13/08/2026. Compatíveis, mas
   com três rótulos.
8. **Santander na Visa.** `03` §2.4: "BB e Santander (Visa)… primeiras compras por agente no país, mar/2026". O `01`
   §2.3 só traz BB e Visa, e a fonte citada (Mobile Time, 12/03/2026) não cita o Santander. Há notícia de transação
   da Visa com o Santander "na América Latina" (Convergência Digital, só resumo de busca). Falta a fonte no `03`.
9. **Itaú e Santander "no país" pela Mastercard** (`03` §2.4). A fonte de 24/03/2026 não diz o país. A de 26/06/2026
   diz que testaram "no país". Vale trocar a fonte.
10. **Aviva.** `01` §2.2: "mar/2026" (anúncio). `02` §2: "no ar em abr/2026".
11. **Hora do placar.** `08` Q35: "02/12/2026 12:36 UTC". O `monitor/out/relatorio.md` diz "13:01 UTC".
12. **OpenAI "desistiu de fechar a compra no chat"** (`01` §2.1, Leitura; §4, Riscos; `03` §7, item 8). Ficou datado
    com o ChatGPT Wallet (13/11/2026). É seção de leitura; não reescrevi.
13. **`01` §2.5 e `03`: "Nenhum banco contrata produto bancário por agente externo".** A Scalable Capital (25/08/2026)
    se diz banco e aceita ordens. Não muda a frase sobre conta, crédito e consórcio. Falta na tabela.
14. **`07`: campo `retorno: "→ proposta a abrir (prop-AAAA-NN)"`.** É marcador de lugar do estudo de origem.
15. **`02` §8 e `05`:** "documento 11" e "07, PC-13" no meio do texto (cobertos pela nota do topo).

### c.3 Afirmações sem fonte ou sem data (não corrigidas; lista para o autor)

- `01` §2.5: "MED cobre golpe e falha, não 'erro do agente'". Sem fonte.
- `01` §2.3: artigo do JOTA sem data no texto.
- `02` §4.1: compra de 38,9% da Tuio pela Mapfre. A data está, o link direto não.
- `02` §5: "boletim-modelo da NAIC… adotado por mais de 25 estados". Sem link.
- `03` §4: CaixaBank "mais de 13 mi" (confirmado aqui, fato 21), Halkbank "270 mi de liras", MyInvestor "73%". Sem link na frase.
- `05` §1.2: "O Google diz que não usa (John Mueller, 17/06/2025)". Sem link. Linha PRIIPs/ESAP: fonte "—".
- `05` §3.4: "Similarweb: 7% com citação, EUA". Sem link nem data.
- `06` PT-4: FINOS (24/06/2025), BBVA "The Frame" (06/10/2026), Res. CMN 5.274 e Res. BCB 538. Sem link.
- `08`: Bradesco 82% e R$ 400 mi, Itaú +30%, DBS S$ 1 bi, CBA 76%, BIS Hertha 12%, Índia ₹ 3,82 lakh crore. A fonte
  citada é um arquivo do estudo de origem, não a fonte original.

### c.4 Links relativos

Os 17 links relativos de `01` a `08` resolvem. Nenhum quebrado. Sete tinham rótulo com nome de arquivo ou pasta que
não existe (corrigidos em c.1).

---

## (d) O que continua sem verificação

**Marcado "(não verificado)" nos documentos e não resolvido aqui.**

- `01` §2.3: se algum assistente grande consome as APIs da Fase 1 do Open Finance.
- `01` §2.5: o MED e o "erro do agente". A regra da Mastercard sobre responsabilidade do portador.
- `02`: data de 09/07/2026 da troca para "diretório de plugins" (fato 34). WebMCP da WaniWani. Consumer Duty no app
  da Aviva. Estados atuais da Liberty (fato 36). Onde a Plymouth Rock cobra e emite. Europea Seguros contratando no
  chat. "74 apps de seguro". Escopo do Inter com o ChatGPT. Texto vigente da Res. CNSP 408/2021 na fonte oficial.
- `03`: nota original da MyInvestor (403). Ficha do Itaú Chile (pede login). Lançamento da Synchrony (fato 35). "Só
  leitura" do HSBC. Datas de Interactive Brokers, Public e IOL. Glama e UPX nos "BB MCP" de terceiros.
- `04`: CDB de 220% do CDI do Nubank.
- `05`: tudo o que a seção "O que ficou sem verificar" já lista (Associação Open Finance, BB Consórcios como
  participante obrigatório, fala do BCB na Febraban Tech, relatório da ACCC, `llms.txt` de cinco bancos, FDX, PRIIPs,
  uso de `llms.txt` no treino, corte de treino dos três modelos abertos).
- `06`: nome da área de segurança do BB. Processo de certificação do Open Finance (inferência).

**Não conferido nesta revisão, e por quê.**

- Alipay, 120 mi de transações: Business Wire devolveu 403 (fato 29).
- JOTA: o corpo do artigo não carregou.
- Res. BCB 368/2024, Res. BCB 285/2023 e Res. CMN 4.881/2020: conferidas por resumo de busca e sites que reproduzem a
  norma. O texto no site do BCB não foi aberto.
- Res. Conjunta 17/2025: lida em reprodução (Legisweb), não no BCB.
- Estado do PL 2338/2023 em dez/2026: sem resultado de busca do fim de 2026.
- Itens com **(só resumo de busca)** nas partes (a) e (b): Quick Soft, Intuit, Poppy, Anthropic (02/09), Google I/O,
  Krungthai.
- `bb.com.br/llms.txt`: o `05` registrou 404 em 02/12. Em 10/12 devolveu 403 para o nosso cliente. Não dá para
  dizer se mudou.
- Números do BB tirados do acervo de RI (cotas de consórcio, comissões, Open Finance): o acervo não está neste
  repositório. Não foram refeitos.
- Estudos de visibilidade (Ranqia, naia, Ahrefs, Graphite) e os artigos acadêmicos do `05` §3.2: não reabertos.
- Seguradoras do `02` (Tuio, Aviva, Liberty, Plymouth Rock, Esure) e a maioria das linhas do `03`: não reabertas,
  fora as citadas na parte (b).

**Limite desta revisão.** Uma semana de busca, em português e inglês. Anúncio pequeno, ou em outra língua, pode ter
ficado de fora. Ausência de notícia não prova ausência de fato.
