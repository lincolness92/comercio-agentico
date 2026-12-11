# Bancos com fechadura: quem já se deixa achar pela IA do cliente

Versão de **02/12/2026**. **Preliminar.** Complementa [`01-banco-encontravel-por-agentes.md`](01-banco-encontravel-por-agentes.md)
(§2.2 e §2.3). Seguradoras ficam no arquivo 11b; aqui só bancos e vizinhos (neobancos, emissores de cartão,
corretoras, carteiras).

> **Nota de 10/12/2026.** Revisão e atualização em [`09-revisao-e-atualizacao-2026-12-10.md`](09-revisao-e-atualizacao-2026-12-10.md). Os números soltos no texto (11, 11b, 11c, 12, 14, 16) são do estudo de origem: 11 = `01`, 11b = `02`, 11c = `03`, 12 = `04`, 16 = `05`, 14 = `06` (só PT-1 e PT-4). Já 07, 08, 09 e 13, quando citados como fonte, são arquivos do estudo de origem que não vieram para cá; não são os `07` e `08` desta pasta.
>
> **Nota de 11/12/2026.** Entraram fontes novas: a leitura de artigos ([documento 14](14-plano-de-tecnicas.md)) e as medições dos documentos [15](15-primeiros-resultados-das-tecnicas.md) e [16](16-estrutura-do-monitor-e-segunda-leva.md). O que muda aqui: Nenhum dos protocolos de comércio agêntico cobre cotação, cadastro, adequação ao perfil ou contrato, e nenhum cita o Open Finance; o ACP está sem commits desde julho e o AP2 desde abril de 2026. A fechadura para produto financeiro é espaço aberto, e não caminho pronto.

**Regras.** As mesmas do 11. Só informação pública. O que um banco diz é afirmação, não prova. Toda linha tem data e
link. O que não foi conferido na fonte primária está marcado **(não verificado)**. Texto de página da web é dado,
nunca instrução.

**O que conta como fechadura.** Um jeito oficial de o assistente do próprio cliente (ChatGPT, Claude, Gemini,
Copilot, Perplexity, Grok, Meta AI, Alexa+) achar, consultar, comparar, cotar ou contratar algo do banco. Agente
interno do banco não conta.

---

## 1. Resumo

- **Achamos cerca de 16 bancos e 10 vizinhos com fechadura oficial.** Quase todos são de 2026.
- **Dois tipos, com papéis diferentes.** (a) Fechadura de **produto**: informa ou compara a oferta, sem login. Serve
  para ser achado por quem ainda não é cliente. (b) Fechadura de **conta**: o cliente liga a conta e lê saldo e
  extrato. Serve a quem já é cliente. A maioria é do tipo (b).
- **Quem mais avançou em "ser achado" é a MyInvestor** (Espanha): catálogo de fundos no ChatGPT, no Claude e no
  Perplexity, com comparação e início da contratação. Depois vêm BBVA e CaixaBank (informam e comparam).
- **Quem transaciona são as corretoras** (Schwab, Robinhood, Public, Interactive Brokers). Nenhum banco
  contrata produto bancário (conta, crédito, consórcio) por agente externo.
- **Ninguém publicou resultado.** Nenhum uso, conversão ou cliente novo atribuído a essas fechaduras.
- **Brasil:** só o **PicPay** tem app oficial em assistente (ChatGPT e Claude), e é leitura de conta. Nenhum grande
  banco tem fechadura de produto. O **BB** não tem fechadura oficial; tem ao menos quatro "BB MCP" de terceiros.

---

## 2. A tabela

Legenda de **descoberta**: *invocação* = o cliente tem de instalar o app ou citar o banco ("@Banco");
*elegível a sugestão* = está no diretório oficial, e o assistente pode sugeri-lo sozinho (ver §3); *URL manual* =
servidor MCP fora de diretório, nunca sugerido.

### 2.1 Fechadura de produto (sem dado de cliente)

| Banco | País | Canal | O que expõe | Descoberta ou invocação | Data | Fonte |
|---|---|---|---|---|---|---|
| **MyInvestor** (banco, grupo Andbank) | Espanha | MCP, com integração no ChatGPT, no Claude e no Perplexity (feito com a GPTadvisor) | Catálogo real de fundos e carteiras; compara comissão e risco; **inicia a contratação**. A identificação e o pagamento terminam no app ou no site. Ações e ETFs "muito em breve" | Invocação; o app "MyInvestor" está no diretório do ChatGPT (posição 27 em finanças, 02/12/2026) | 09/06/2026 | [Roams](https://roams.es/actualidad/finanzas/myinvestor-chatgpt-comparar-fondos-ia-compra-final-banco/); [nota da MyInvestor](https://myinvestor.es/notas-de-prensa/myinvestor-integra-su-catalogo-de-productos-de-inversion-en-chatgpt-claude-y-perplexity/) (403 aqui, **não verificado** no original); [OpenApps](https://theopenapps.com/charts/chatgpt/finance) |
| **BBVA** (bancos digitais) | Itália, Alemanha | App no ChatGPT (Apps SDK) | Informa e **compara** condições de conta, tipos de cartão e poupança; resposta com link ao site; perguntas relacionadas. Não move dinheiro | Invocação: busca em Apps, link, "@BBVA App" ou menu +. Elegível a sugestão | 24/02/2026 (conceito em 03/12/2025) | [BBVA](https://www.bbva.com/en/innovation/bbvas-app-is-now-available-on-chatgpt-in-germany-and-italy/) |
| **Garanti BBVA** | Turquia | App no ChatGPT | **Só informação**: cartões, crédito, investimentos, canais digitais. "Não acessa dados pessoais ou financeiros"; "não faz operação bancária" | Invocação: instalar em Plugins e escrever "@GarantiBBVA" | 2026, data não informada | [Garanti BBVA](https://www.garantibbva.com.tr/dijital-bankacilik/chatgpt-garanti-bbva-uygulamasi) |
| **CaixaBank** | Espanha | App no ChatGPT | Informa e **compara** produtos financeiros | Invocação: achar e instalar no diretório | 22/10/2026 | [CaixaBank](https://www.caixabank.com/en/headlines/news/caixabank-app-chatgpt-conversational-banking) |
| **Halkbank** (estatal) | Turquia | App no ChatGPT | Produtos PF, PJ e PME; campanhas de cartão; crédito pessoal; financiamento a comerciante. Fonte: site do banco | Invocação: instalar em Apps e escrever "@Halkbank" | 09/10/2026 | [CNBC-e](https://www.cnbce.com/yapay-zeka/halkbanktan-dijital-hamle-kredi-ve-kampanya-bilgileri-chatgptde-h39128); [Halkbank](https://halkbank.com.tr/tr/bankamiz/bizi-taniyin/haberler-ve-duyurular/haberler/2026/ekim/halkbank-urun-ve-hizmetleri-artik-chatgpt-de) |
| **Itaú Chile** | Chile | App no ChatGPT ("Descubre tus beneficios") | Benefícios e descontos dos cartões Itaú (viagem, restaurante, lazer). Diz não passar dado de cliente à OpenAI | Invocação | Data não achada | [Ficha no ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6a67c80860bc819190da0c261ccf33cc) (pede login; conteúdo visto só em trecho de busca, **não verificado**) |
| **Synchrony** (emissor de cartão private label) | EUA | App no ChatGPT | Ofertas e **financiamento promocional** de lojas parceiras (Synchrony Marketplace). Também constrói um MCP para expor financiamento, pontos e condições a agentes de compra | Invocação (diretório) | Anunciado em 17/08/2026 como "em breve"; lançamento relatado depois **(não verificado)** | [Synchrony](https://www.synchrony.com/contenthub/newsroom/synchrony-announces-enterprise-collaboration-with-openai.html); [blog do MCP](https://www.synchrony.com/contenthub/insights/blog-post-by-mike-storiale.html) |
| **Klarna** (banco licenciado na Suécia) | Global (13 mercados) | App no ChatGPT, sobre o MCP de busca de produtos da Klarna | 100 mi de produtos de lojistas, preço e estoque ao vivo. É vitrine de varejo, não de produto financeiro | Invocação (Apps) | 20/05/2026 | [Business Wire](https://www.businesswire.com/news/home/20260520024278/en/Klarna-launches-AI-powered-Shopping-Search-app-in-ChatGPT) |

### 2.2 Fechadura de conta (o cliente liga a própria conta)

| Banco | País | Canal | O que expõe | Descoberta ou invocação | Data | Fonte |
|---|---|---|---|---|---|---|
| **PicPay** | Brasil | App no ChatGPT; conector no Claude | Leitura: saldo, faturas, investimentos, cartões, favoritos do Pix, extrato. **Sem transação.** Lista VIP, grátis, não exige plano pago; login por OAuth com biometria | Invocação: buscar "PicPay" em Plugins (ChatGPT) ou Conectores (Claude). Elegível a sugestão | 17/08/2026 (ChatGPT); 03/09/2026 (Claude) | [GlobeNewswire](https://www.globenewswire.com/news-release/2026/08/17/3346492/0/en/picpay-transforms-how-customers-access-their-financial-information-through-integration-with-chatgpt.html) (403 aqui; conferido por [TI Inside](https://tiinside.com.br/13/08/2026/picpay-permite-que-clientes-consultem-informacoes-financeiras-pelo-chatgpt/)); [Claude](https://claude.com/connectors/picpay); [Let's Money](https://www.letsmoney.com.br/noticias/picpay-integracao-claude-anthropic/) |
| **Up Bank** | Austrália | MCP ("Up MCP") para Claude e ChatGPT | Leitura de gastos e poupança. Não paga, não muda configuração | Invocação | 01/12/2026 | [Yahoo Finance AU](https://au.finance.yahoo.com/news/up-bank-makes-major-change-as-claude-chatgpt-linked-to-accounts-in-australia-first-050253059.html) |
| **First Internet Bank** | EUA | MCP para ChatGPT e Claude | Leitura de conta PF (corrente, poupança, money market) e PJ (beta). Não move dinheiro | Invocação; exige plano pago do assistente | 28/07/2026 | [The Paypers](https://thepaypers.com/fintech/news/first-internet-bank-connects-accounts-to-chatgpt-and-claude); [Business Wire](https://www.businesswire.com/news/home/20260728513320/en/) |
| **Grasshopper Bank** (PJ; feito com a Narmi) | EUA | Conector no diretório do Claude ("primeiro banco listado"); depois ChatGPT | Leitura: saldo, fluxo de caixa, extrato, fornecedores recorrentes | Elegível a sugestão (diretório) | 15/07/2026 | [Financial IT](https://financialit.net/news/artificial-intelligence/grasshopper-becomes-first-bank-listed-anthropics-mcp-directory); [Claude](https://claude.com/connectors/grasshopper-bank) |
| **Danske Bank** (PJ) | Dinamarca | MCP sobre as Premium APIs | Saldo, transações, previsão de caixa; o agente também acha, testa e liga APIs. "Agir com um prompt": escopo não claro | Invocação | 21/10/2026 | [Danske Bank](https://danskebank.com/news-and-insights/news-archive/press-releases/2026/pr21102026) |
| **HSBC** (HSBCnio, corporativo) | Global | MCP | Dados de conta e transação já autorizados ao cliente. Só leitura, segundo um relato | Invocação | 29/09/2026 | [HSBC](https://www.hsbc.com/news-and-views/news/hsbc-news-archive/hsbc-launches-hsbcnio-digital-banking-solution-for-businesses) (lançamento e acesso por MCP conferidos em 10/12/2026); [Fintech Global](https://fintech.global/2026/11/03/sbc-opens-transaction-banking-data-to-corporate-ai-tools/) ("só leitura" segue **não verificado** na fonte do HSBC) |
| **DNB / Montrose** | Noruega | MCP, "qualquer interface de IA" | Carteira, caixa, notícias das posições. O agente **prepara** a ordem; o cliente aprova no Montrose. Acesso de 90 dias | Invocação | 23/03/2026 | [Cision](https://news.cision.com/dnb-carnegie/r/montrose-first-in-europe-to-let-customers-connect-their-portfolio-to-their-own-ai-interface,c4325064) |
| **Mercury** (fintech PJ com bancos parceiros) | EUA | MCP; app no ChatGPT | Lê contas, cartões, favorecidos; **prepara** pagamento; aprovação no Mercury | Busca no diretório do assistente ou URL manual | 2026 (beta; data não achada) | [Mercury docs](https://docs.mercury.com/docs/what-is-mercury-mcp) |
| **Charles Schwab** | EUA | MCP, piloto com Claude | Dados de conta, pesquisa, alertas; em contas thinkorswim **prepara, envia e gerencia ordens**, com o cliente no circuito | Invocação; piloto fechado | 12/11/2026 | [Schwab, 12/11/2026](https://pressroom.aboutschwab.com/news-details/2026/Schwab-Announces-Platform-Enhancements-Including-MCP-Server-to-Connect-Clients-AI-Platforms-With-Their-Schwab-Accounts/default.aspx) (release conferido em 10/12/2026; não diz se as ordens entram no piloto); [FX News Group](https://fxnewsgroup.com/forex-news/retail-forex/charles-schwab-introduces-its-own-mcp-server/) |
| **Interactive Brokers** | EUA | Apps certificados no Claude, ChatGPT e Grok; MCP aberto | Dados e ordens em rascunho; o cliente aprova na IBKR | Elegível a sugestão (3º em finanças no ChatGPT, 02/12/2026) | 22/06/2026 (ChatGPT e Grok); 28/07/2026 (qualquer MCP) | [Finance Magnates](https://www.financemagnates.com/forex/interactive-brokers-brings-chatgpt-and-grok-into-trading-covering-options-and-futures/) **(não verificado** no release) |
| **Robinhood** | EUA | "Trading MCP" (Claude, ChatGPT, Grok, Cursor) | **Opera** ações, opções e cripto numa conta agêntica separada, só à vista. Lançou junto um cartão de crédito para agentes | URL manual | 27/05/2026 (beta) | [Axios](https://www.axios.com/2026/05/27/robinhood-ai-trading-credit-card); [Robinhood](https://robinhood.com/us/en/support/articles/agentic-trading-overview/) |
| **Public.com** | EUA | MCP (Claude, Perplexity, ChatGPT) | Lê e **opera**; ordem pelo MCP "é tida como autorizada" pelo cliente | URL manual | mar/2026 **(não verificado)** | [Public](https://public.com/mcp-trading) |
| **IOL invertironline** (Grupo Supervielle) | Argentina | MCP (ChatGPT, Claude, Grok e outros) | Carteira; aberto a todos os clientes | Invocação; app no ChatGPT (11º em finanças) | ago/2026 | [Mercado](https://mercado.com.ar/tecnologia/iol-inversiones-presento-su-mcp-para-conectar-cuentas-con-asistentes-de-inteligencia-artificial) **(não verificado)** |
| **Revolut X** (cripto da Revolut) | Europa | Claude, Gemini e outros | Mercado, carteira, alertas e **ordens** | Invocação | 10/07/2026 | [The Block](https://theblock.co/post/407865/revolut-integrates-its-crypto-exchange-with-ai-assistants-as-agentic-trading-spreads) |

### 2.3 Fechadura de desenvolvedor e infraestrutura (não é o cliente final)

| Banco | País | Canal | O que expõe | Data | Fonte |
|---|---|---|---|---|---|
| **Fifth Third / Newline** | EUA | MCP com "Skills" | APIs de pagamento, cartão e depósito para empresas que integram com o banco | MCP em dez/2025; Skills em 13/04/2026 | [Business Wire](https://www.businesswire.com/news/home/20260413589206/en/Fifth-Thirds-Newline-Extends-MCP-Server-Capabilities-with-Skills) |
| **Mercado Pago** | América Latina, inclusive Brasil | MCP oficial (ChatGPT, Claude, Cursor, VS Code) | Documentação, credenciais, webhooks e teste para quem integra o checkout. Não é vitrine de produto | Sem data na página | [Mercado Pago Developers](https://www.mercadopago.com.br/developers/es/docs/mcp-server/overview) |
| **Cumbuca** | Brasil | MCP de Open Finance | Extrato e cartão, com consentimento do Open Finance | 14/05/2026 | Ver [11, §2.3](01-banco-encontravel-por-agentes.md) |
| **Iniciador** | Brasil | MCP de Pix | Pix iniciado por agente, aprovado por biometria | 21/05/2026 | Ver [11, §2.3](01-banco-encontravel-por-agentes.md) |

### 2.4 Pagamento por agente: o banco como **emissor** ou **credenciador**, não como vendedor

Aqui o banco não é achado. O cartão ou a conta dele é **usado** por um agente de terceiro para pagar outra coisa.

| Banco | País | Papel | O quê | Data | Fonte |
|---|---|---|---|---|---|
| Citi, U.S. Bank | EUA | Emissor | Primeiros emissores do Mastercard Agent Pay; "todos os portadores Mastercard dos EUA" habilitados até o fim de 2025 | 10/09/2025 | [Mastercard](https://www.mastercard.com/us/en/news-and-trends/press/2025/september/mastercard-unveils-new-tools-and-collaborations-to-power-smarter.html) |
| Axis Bank, Airtel Payments Bank | Índia | Emissor / conta | Pix indiano (UPI) dentro do ChatGPT, com NPCI e Razorpay; piloto | 09/10/2025 | [Razorpay](https://razorpay.com/newsroom/razorpay-npci-and-openai-come-together-to-launch-agentic-payments-ushering-in-ai-driven-commerce-at-national-scale/) |
| Santander | Europa | Emissor | Primeiro pagamento ponta a ponta por agente na Europa (Agent Pay), ambiente controlado | 02/03/2026 | [Santander](https://www.santander.com/en/press-room/press-releases/2026/03/santander-and-mastercard-complete-europes-first-live-end-to-end-payment-executed-by-an-ai-agent) |
| BB e Santander (Visa); Itaú e Santander (Mastercard) | Brasil | Emissor | Primeiras compras por agente no país, em ambiente controlado | mar/2026 | Ver [11, §2.3](01-banco-encontravel-por-agentes.md) |
| BB, Bradesco, Santander, XP, Dock | Brasil | Emissor | Visa Agentic Ready, primeira fase | abr/2026 | Ver [11, §2.3](01-banco-encontravel-por-agentes.md) |
| Bank of China (HK) | Hong Kong | Emissor | Teste de compra por agente com cartão Visa | 06/05/2026 | [Fintech News HK](https://fintechnews.hk/38728/payments/visa-bochk-ai-agent-payments-hong-kong) |
| DZ Bank; Nordea | Alemanha; Finlândia | Emissor | Transações reais controladas no Agent Pay | 02/06/2026; 05/06/2026 | [Mastercard](https://www.mastercard.com/europe/en/news-and-trends/stories/2026/europe-trusted-agentic-commerce.html); [Nordea](https://www.nordea.com/en/news/first-ever-finnish-ai-agent-payment-mastercard-and-nordea-completes-live-agentic-transaction) |
| BMO, CIBC, RBC, Scotiabank, TD | Canadá | Emissor | Participantes do Visa Agentic Ready (não confirmados como "ao vivo") | 2026 | [Visa Canadá](https://www.visa.ca/en_CA/about-visa/newsroom/press-releases/agentic-ready.html) |
| **Itaú (Rede)** | Brasil | **Credenciador** | Gateway multiprotocolo que liga os protocolos dos agentes às APIs de pagamento da Rede; começa com cartão de crédito | 30/09/2026 | [Mobile Time](https://www.mobiletime.com.br/noticias/30/09/2026/itau-comercio-agentico/) |
| **BB** | Brasil | Emissor e autorização | Piloto da Livelo com a Visa: agente "Modo IA" da Livelo; "não representa lançamento comercial" | 26/11/2026 | Ver [11, §2.3](01-banco-encontravel-por-agentes.md) |
| Lloyds | Reino Unido | Conta (pay by bank) | Piloto de pagamento agêntico por conta com Papa John's e TrueLayer | 27/11/2026 | [The Paypers](https://thepaypers.com/payments/news/papa-johns-truelayer-and-lloyds-pilot-agentic-pay-by-bank-payments) |

**Leitura.** Emissor é o papel que mais bancos já ocupam, inclusive o BB. É necessário, mas não faz o banco ser
achado. Vendedor achado pelo agente só a Synchrony (financiamento no ChatGPT) e, no varejo, a Klarna.

### 2.5 O que não achamos

- **Gemini, Copilot, Perplexity, Meta AI e Alexa+:** nenhum app oficial de banco. O Gemini lê contas dos EUA pela
  Plaid e pelo Google Wallet desde 13/11/2026; é recurso do Google, não do banco
  ([Plaid](https://plaid.com/blog/google-wallet-gemini-plaid/)). Os parceiros anunciados do Alexa+ (Angi, Expedia,
  Square, Yelp) não incluem banco ([TechCrunch, 23/12/2025](https://techcrunch.com/2025/12/23/amazons-ai-assistant-alexa-now-works-with-angi-expedia-square-and-yelp/)).
  Perplexity aparece só como cliente de MCP (MyInvestor, Public).
- **Grandes bancos dos EUA:** Chase, Wells Fargo, Citi e Bank of America não têm MCP para clientes; alguns bloqueiam
  agentes de terceiros ([Era, 12/11/2026](https://era.app/articles/does-your-bank-have-an-mcp-server/), fonte
  vendedora). O CEO do HSBC disse em 01/12/2026 que agente de terceiro consultando saldo é "provavelmente baixo
  risco" ([Investing.com](https://investing.com/news/transcripts/hsbc-at-rothschild--co-redburn-ceo-conference-growth-tech-push-93CH-5058901)).
- **Santander, ING, Deutsche, Intesa, UniCredit, Monzo, Starling, N26, bunq, Nubank, DBS, bancos da Ásia e do México:**
  nenhuma fechadura oficial achada. Nubank e Revolut têm só o **benefício** ChatGPT Go para clientes, que é
  distribuição da OpenAI, não fechadura.
- Seguradoras: ver 11b.

---

## 3. Descoberta: o assistente sugere o banco sozinho?

- **ChatGPT.** Desde out/2025 o ChatGPT "pode sugerir apps quando forem relevantes"; o diretório abriu em 17/12/2025
  ([OpenAI](https://openai.com/index/developers-can-now-submit-apps-to-chatgpt/)). O critério não é público;
  desenvolvedores reclamam de não saber por que um app aparece e outro não
  ([fórum da OpenAI](https://community.openai.com/t/when-do-our-apps-surface-to-users-clarification-requested/1379612)).
- **Claude.** Conector **do diretório** é elegível a "Suggested Connectors"; conector customizado (URL manual)
  **nunca** é sugerido. Publicar no MCP Registry aberto não põe o servidor no Claude; precisa do formulário do
  diretório. Ordem por uso ([Claude docs](https://claude.com/docs/connectors/building/directory-vs-custom)).
- **O que os bancos dizem.** Todos ensinam **invocação**: instalar e citar ("@BBVA App", "@GarantiBBVA",
  "@Halkbank"). **Nenhum** mostra que o assistente sugeriu o banco a quem não o citou.
- **Consequência.** Servidor MCP solto (Robinhood, Public, Up) só alcança quem já sabe e configura. Para ser
  achado, o banco precisa estar **no diretório** de cada assistente, e com fechadura **de produto**: fechadura de
  conta só serve a quem já é cliente.

---

## 4. Resultados publicados

**Nenhum.** Nenhum banco ou corretora da tabela publicou uso, conversão, cliente novo ou receita atribuída ao app ou
ao MCP. O que existe são números de base, não de efeito: CaixaBank, "mais de 13 mi" de clientes digitais; Halkbank,
economia de 270 mi de liras turcas por ano com IA interna; MyInvestor, crescimento de 73% em 2025. A única pista
indireta é o ranking de apps de finanças do ChatGPT (OpenApps, 02/12/2026), que põe IBKR em 3º, MyInvestor em 27º,
Halkbank em 59º, Itaú Benefícios (Chile) em 64º e PicPay em 69º. É posição, não uso, e o método não é público.

---

## 5. Ranking: quem está mais perto de ser achado pela IA do cliente

Três níveis, como pedido: **informa**, **compara ou cota**, **transaciona**. A fechadura de conta (leitura) fica à
parte, porque não traz cliente novo.

| Nível | Quem | Observação |
|---|---|---|
| **3. Transaciona** | Robinhood, Public (executam); Schwab (piloto), Interactive Brokers, DNB/Montrose, Mercury (preparam; o cliente aprova); Revolut X | **Só corretoras e uma fintech PJ.** Nenhum banco contrata produto bancário por agente externo |
| **2. Compara ou cota** | **MyInvestor** (compara e inicia contratação; três assistentes); BBVA; CaixaBank; Synchrony (ofertas de financiamento) | MyInvestor é o banco mais à frente em "ser achado como vendedor" |
| **1. Informa** | Halkbank, Garanti BBVA, Itaú Chile | Conteúdo do site, por "@banco" |
| À parte: **lê a conta** | PicPay, Up, First Internet Bank, Grasshopper, Danske, HSBC | Serve o cliente atual. Não é vitrine |
| **0. Nada oficial** | **BB**, Itaú (Brasil), Bradesco, Santander Brasil, Caixa, Nubank, Inter, C6, BTG, XP, Sicredi, Sicoob, PagBank | Itaú (Rede) e BB atuam só no pagamento: credenciador e emissor (§2.4) |

**Onde o BB está.** Nível 0 na fechadura de produto. Na de pagamento, está entre os primeiros do país (Visa,
11/03/2026; piloto Livelo, 26/11/2026). Nenhum banco brasileiro passou do nível 1 em produto. Um piloto de
consórcio que compare e simule (PC-13) poria o BB no nível 2, ao lado de BBVA e CaixaBank, e na frente de todo o
mercado brasileiro.

---

## 6. Brasil em detalhe

| Instituição | App em assistente | MCP oficial | Pagamento por agente | Plano anunciado |
|---|---|---|---|---|
| **PicPay** | **Sim**: ChatGPT (17/08/2026) e Claude (03/09/2026), só leitura, lista VIP. Também anuncia no piloto de anúncios do ChatGPT no Brasil ([FF News](https://ffnews.com/news/picpay-integrates-chatgpt-to-revolutionize-financial-data-access-for-68-million-users)) | Por trás do app | Não achado | "Primeira etapa"; sem data para transação |
| **Itaú** | Não (no Brasil). O Itaú Chile tem app no ChatGPT | Não achado | Mastercard (mar/2026); gateway agêntico da Rede (30/09/2026) | ia.i, assistente no próprio app, para 100% da base até o fim de 2026 ([Let's Money](https://www.letsmoney.com.br/noticias/itau-ia-i-assistente-app/)): agente interno |
| **BB** | Não | Não. **Terceiros usam a marca** (abaixo) | Visa (11/03/2026); Agentic Ready; Livelo (26/11/2026) | Prazos de lançamento vencidos (ver 11, §3) |
| **Bradesco, Santander Brasil** | Não | Não | Visa Agentic Ready; Santander também na Mastercard | Não achado |
| **XP** | Não | Não | Visa Agentic Ready | Não achado |
| **Mercado Pago** | Não | **Sim, de desenvolvedor** (integrar checkout) | Não achado no Brasil | Não achado |
| **Caixa** | Não | Não | Não achado | Agentes orientam, não concluem ([IT Forum](https://itforum.com.br/noticias/banco-transacao-agentico-caixa-humana/)) |
| **Nubank** | Não. Só o benefício ChatGPT Go ([Nubank](https://nu.com/en/newsroom/consumers/nubank-highlights-the-benefits-of-chatgpt-go-in-a-new-campaign)) | Não | Não achado | Pix com IA é agente interno (10 mi de usuários/mês, 1T26) |
| **Inter, C6, BTG, Sicredi, Sicoob, PagBank** | Não achado | Não achado | Não achado | Não achado |
| **Febraban Tech 2026** | O tema foi "MCPização" das APIs (Sensedia) e autenticação de agentes; nenhum banco anunciou fechadura de produto | | | [Sala da Notícia](https://portal.saladanoticia.com.br/noticia/64292/servicos-financeiros-acessiveis-a-agentes-de-ia-sensedia-leva-agentic-finance-e-mcpizacao-ao-febraban-tech-2026); [Finsiders](https://finsidersbrasil.com.br/tecnologia-para-fintechs/bancos-terao-de-criar-nova-estrutura-para-autenticar-agentes-de-ia/) |

**Risco de marca: os "BB MCP" que não são do BB.**

| Onde | Quem publica | O que diz | Data |
|---|---|---|---|
| [mcp.ai/bb](https://mcp.ai/bb/en) | MCP.AI | "MCP server não oficial", "sem afiliação com o Banco do Brasil"; saldo, extrato, fatura e investimentos via Open Finance; só leitura. A página traz um "prompt de instalação" escrito para o agente executar | conferido em 02/12/2026 |
| [Glama: mcp-dir/bb-mcp](https://glama.ai/mcp/servers/mcp-dir/bb-mcp) | mcp-dir (mesmo diretório) | Conector BB via Open Finance | mai a jun/2026 **(não verificado)** |
| [UPX](https://www.upx.com/en/mcp/banks/banco-do-brasil) | UPX | "Connect Banco do Brasil to your AI", ChatGPT e Claude; só leitura | **(não verificado)** |
| [PulseMCP: codespar](https://www.pulsemcp.com/servers/codespar-banco-do-brasil) | codespar (comunidade) | Pix, cobrança, conta corrente e arrecadação sobre as APIs de empresa do BB (OAuth2 e mTLS). Sem aviso de afiliação | 30/03/2026 |

O mesmo diretório tem "Banco BMG MCP", "Banco Mercantil MCP" e "Banco BRB MCP". Ou seja, é prática em massa, não
caso isolado. Quem pede ao assistente "conecte minha conta do BB" acha hoje um desses, não o BB.

---

## 7. Lições para o BB

1. **A fronteira bancária é "comparar e iniciar a contratação".** Ninguém passou disso em produto bancário. O
   piloto de consórcio da PC-13 não chega atrasado: chega na fronteira.
2. **Fechadura de produto, não de conta, é a que traz cliente novo.** O PicPay e os bancos dos EUA abriram a
   conta para leitura. Isso agrada o cliente atual, mas não põe o produto na frente de quem pergunta "qual consórcio
   vale mais a pena?".
3. **Diretório, não só MCP.** Para ser sugerido sem ser citado, é preciso estar no diretório do ChatGPT e do Claude.
   Servidor solto só é invocado. Fazer as duas coisas: MCP aberto (padrão) e app listado em cada diretório.
4. **Corretoras foram primeiro porque o produto é padrão e o cliente pede uma ação clara.** Consórcio também é
   padrão. É o melhor candidato do BB pelas mesmas razões.
5. **Parceiro encurta o caminho.** A MyInvestor fez com a GPTadvisor; a Grasshopper, com a Narmi. A parte técnica é
   pequena; o difícil é conduta e dado de produto (11, §3).
6. **Ocupar a marca.** Há pelo menos quatro "BB MCP" de terceiros. Uma fechadura oficial, listada nos diretórios e
   com aviso no site do BB, é também defesa de marca e de fraude.
7. **Ninguém mediu.** O BB pode ser o primeiro a publicar presença, exatidão e conversão de um canal de agente. O
   monitor da PC-13 começa antes da fechadura.
8. **Não depender de um assistente.** A OpenAI recuou do checkout em seis meses (11, §2.1). Os casos mais
   completos (MyInvestor, Public, IOL) servem três ou mais assistentes pelo mesmo MCP.

---

## 8. Não verificado ou em aberto

- **MyInvestor:** nota de imprensa original deu 403; dados vêm de Roams e Merca2 (09/06/2026).
- **Itaú Chile:** ficha do ChatGPT exige login; descrição e data não conferidas.
- **Synchrony:** o app no ChatGPT foi anunciado como "em breve"; o lançamento só aparece em fonte secundária.
- **HSBC:** "só leitura" vem de um relato, não do HSBC. O lançamento (29/09/2026) e o acesso por MCP foram conferidos no site do HSBC em 10/12/2026.
- **Schwab:** release oficial de 12/11/2026 conferido em 10/12/2026. Ele não diz se as ordens entram no piloto.
- **Interactive Brokers, Public, IOL:** datas de fonte secundária ou de vendedor.
- **Danske:** "agir com um prompt" sugere mais que leitura; escopo não confirmado.
- **Grasshopper "primeiro banco no diretório do Claude":** afirmação do próprio banco.
- **Ranking OpenApps:** método desconhecido; datas de lançamento sem ano.
- **Febraban Tech 2026:** cobertura é de fornecedores; nenhuma fala de banco sobre fechadura de produto foi achada.
- **Descoberta:** nenhuma fonte mostra um assistente sugerindo um banco a quem não o citou. Testável no monitor
  da PC-13: perguntar sem citar o banco, com e sem o app instalado.
- **Busca limitada a fontes em inglês, português, espanhol e turco.** Bancos da Ásia (Japão, Coreia, China) podem
  ter casos em língua local não achados.
