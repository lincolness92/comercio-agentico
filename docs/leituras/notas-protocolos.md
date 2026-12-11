# Protocolos de comércio agêntico — estado lido na fonte (2026-12-11)

Método: `gh api` (metadados, releases, último commit da branch padrão) + clone raso de cada repositório em
`scratchpad/geo/proto/` + leitura dos arquivos de spec citados. Sites: WebFetch/curl. Tudo que está sob
"LIDO NA FONTE" tem arquivo citado; o que está sob "INFERÊNCIA" é interpretação minha.
Números de estrelas/datas são os retornados pela API do GitHub em 2026-12-11.
"Adoção" é sempre AUTODECLARAÇÃO do próprio repo/site, não verificada de forma independente.

Convenção das camadas: descoberta | carrinho/checkout | autorização/mandato do usuário | pagamento | identidade do agente → sim / parcial / não.

## Problemas de acesso (ler antes de usar)

- **Mastercard Agent Pay**: NÃO consegui abrir documentação técnica própria. `developer.mastercard.com/mastercard-agent-pay/documentation/` devolve HTTP 200 mas só o shell da SPA (3,5 KB, sem conteúdo); a variante `index.md` dá 404; o `llms.txt` do portal (554 KB) não lista nenhum serviço "Agent Pay" (só "Agent Suite for Merchants", cuja página também é shell vazio). `www.mastercard.com/.../mastercard-agent-pay.html` deu 403. Não há repo público de Agent Pay na org `Mastercard` do GitHub (busca por "agent"/"agentic" só retorna `Mastercard/developers-agent-toolkit`, que é um toolkit de documentação, não o protocolo). O que consegui ler é a documentação "Merchant Cloud" da própria Mastercard (guias para lojistas), que descreve Agent Pay em alto nível — usada abaixo e marcada como tal.
- **Visa TAP**: o repo abre. No developer.visa.com só abri a página de visão geral/"getting started"; a página "Merchant specifications" (campos dos objetos) NÃO foi aberta. Detalhes de campo abaixo vêm do README e do código de exemplo do repo.
- **NLWeb**: `https://nlweb.ai/spec` (citado no README como a spec) NÃO abriu: erro de certificado TLS (cert de github.io) e 404 em http. Usei só o repo.
- **agenticcommerce.dev** (ACP): abriu, mas não mostra versão nem lista de adotantes além de OpenAI e Stripe.
- **AP2**: `pushed_at` do repo (2026-06-17) é posterior ao último commit da branch `main` (2026-04-29) — houve push em outra branch; a spec em `main` está parada desde abril.
- **x402**: `coinbase/x402` agora é FORK; o canônico é `x402-foundation/x402`. Nenhum dos dois tem "GitHub Releases"; só tags por pacote.
- **ACP**: não tem GitHub Releases; versões são snapshots datados em `spec/`.
- Carta da x402 Foundation está em PDF (`foundation/x402 Technical Charter March 31, 2026.pdf`) — não li o conteúdo.

---

## 1. ACP — Agentic Commerce Protocol

Repo: `agentic-commerce-protocol/agentic-commerce-protocol` · site agenticcommerce.dev

**1. Quem mantém** — LIDO: Apache-2.0, CLA obrigatório. `MAINTAINERS.md`: "Lead maintainers: OpenAI, Stripe, Meta". `docs/governance.md`: Technical Steering Committee de até 7 assentos, um por organização; assentos nomeados pelos "Founding Maintainers (OpenAI and Stripe)", que têm poder de veto como último recurso. `changelog/unreleased/add-meta-tsc-member.md`: Meta entrou como "Seat 3". README: status `beta`.

**2. Camadas**
- Descoberta: **parcial**. `rfcs/rfc.discovery.md` (Status: Proposal) define `/.well-known/acp.json` (versão, `api_base_url`, transports, services: checkout/orders/delegate_payment/carts) — descoberta de CAPACIDADES do vendedor, e diz explicitamente "Product or catalog discovery... is out of scope". Catálogo vem por `rfcs/rfc.product_feeds.md` + `spec/2026-04-17/openapi/openapi.feed.yaml`: modelo PUSH, o lojista empurra o feed para o agente (`POST /feeds`, `PATCH /feeds/{id}/products`, arquivos `metadata.json` + `products.jsonl`).
- Carrinho/checkout: **sim**. `openapi.agentic_checkout.yaml`: `POST /checkout_sessions`, `POST|GET /checkout_sessions/{id}`, `/complete`, `/cancel`; `openapi.cart.yaml`: `/carts`; webhook de pedidos `openapi.agentic_checkout_webhook.yaml`.
- Autorização/mandato do usuário: **parcial**. Não há mandato assinado pelo usuário. O que existe é o `Allowance` do `delegate_payment` (`rfcs/rfc.delegate_payment.md` §3.5): `reason` DEVE ser `one_time`, `max_amount`, `currency`, `checkout_session_id`, `merchant_id`, `expires_at` — um token de uso único limitado, emitido pelo PSP. Mais 3DS delegado (`rfcs/rfc.delegate_authentication.md`: "3D Secure 2 only", browser channel).
- Pagamento: **sim, cartão**. `schema.delegate_payment.json` (2026-04-17): `payment_method` só aceita `PaymentMethodCard` (`type: card`, `card_number_type: fpan | network_token`). `rfc.payment_handlers.md` §7.1 lista nomes de handler `dev.acp.tokenized.card` ("ACP reference implementation"), `dev.acp.tokenized.ach` e `dev.acp.tokenized.bank_transfer` ("open for extension" — nome reservado, sem schema); `rfc.capability_negotiation.md` l.149 cita `bank_transfer.ach`, `bank_transfer.sepa`. Token = SPT "Shared Payment Token" (§7.2, §10.3.1) e "Agentic Token: MC/Visa tokens". `rfc.seller_backed_payment_handler.md`: cartão salvo no lojista, gift card, pontos, crédito de loja. Cripto/stablecoin: **não** (nenhuma menção; só "cryptogram" de 3DS). Conta a conta em tempo real: **não** (só ACH/SEPA como nomes de extensão).
- Identidade do agente: **parcial**. `rfc.agentic_checkout.md` §2: `Authorization: Bearer` obrigatório; `Signature` sobre JSON canônico + `Timestamp` RECOMENDADOS, algoritmos divulgados "out-of-band". `rfc.discovery.md` Non-Goals: "Agent registration or whitelisting: Agent identity and authorization are separate concerns (see GitHub Issue #15)". Não usa RFC 9421/Web Bot Auth (grep sem ocorrência).

**3. Estado** — versão estável `2026-04-17` (README "Latest Stable"; `changelog/2026-04-17.md`: "Cart, feed, orders, authentication, and MCP"); anteriores 2025-09-29, 2025-12-12, 2026-01-16, 2026-01-30. Há `spec/unreleased/` com 17 entradas de changelog pendentes. GitHub Releases: nenhum. Último commit `main`: 2026-07-18T04:51:51Z ("SEP: Optional product URL on checkout Item (#281)"). Criado 2025-09-29. Estrelas: 1.617. Vários RFCs ainda "Proposal"/"Draft" (discovery, cart, product_feeds, marketing_consent = Proposal/unreleased no cabeçalho, embora o changelog 2026-04-17 já os inclua).
Adoção autodeclarada: README — "first implemented by both OpenAI and Stripe"; agenticcommerce.dev — Stripe "the first compatible PSP", OpenAI primeira plataforma (ChatGPT). Nenhuma lista de lojistas no repo.

**4. O que implementar**
- Vendedor: os endpoints REST de checkout (e opcionalmente carts), webhook de eventos de pedido assinado com HMAC (`Merchant-Signature`), enviar feed de produtos ao agente, opcional `/.well-known/acp.json`, declarar `capabilities.payment.handlers` na sessão; binding MCP opcional (`docs/mcp-binding.md`, `openrpc.agentic_checkout.json`).
- PSP/banco: endpoint `POST /agentic_commerce/delegate_payment` (cofre: recebe credencial + allowance, devolve vault token `vt_...`), aplicar limites do allowance, sinais de risco; provedor de autenticação implementa `/delegate_authentication` (3DS2). Emissor: nada específico na spec além de 3DS e tokens de rede.

**5. Produto financeiro**
- LIDO: sem menção a Pix, UPI, Brasil, BRL, Open Banking/Finance, KYC, seguro, crédito, investimento (grep em `rfcs/`, `spec/`, `docs/`, `changelog/` — zero ocorrências; "invest" só aparece em governance). "identity linking" só como trabalho futuro (`rfc.discovery.md` l.363: "OAuth 2.0 identity linking when those capabilities are added"). Assinatura/recorrência: `rfc.extensions.md` l.234 lista `subscription` como extensão "(future)"; allowance só `one_time`. Cotação: `CheckoutSession` tem `quote_id` e `quote_expires_at` ("Quote identifier if this session is based on a quote", `openapi.agentic_checkout.yaml` l.2881) — campos soltos, sem fluxo de cotação. Consentimento: só `rfc.marketing_consent.md` (opt-in de marketing).
- INFERÊNCIA: ACP modela item de catálogo com preço → sessão → pagamento com cartão em uso único. Não tem lugar para elegibilidade, proposta personalizada, suitability, assinatura de contrato nem pagamento recorrente. Não serve hoje para crédito/seguro/consórcio/investimento; no máximo para vender um produto financeiro de prateleira com preço fixo pago no cartão.

---

## 2. AP2 — Agent Payments Protocol

Repo: `google-agentic-commerce/AP2` · site ap2-protocol.org

**1. Quem mantém** — LIDO: Apache-2.0, org do Google. `docs/index.md` l.190 e `docs/faq.md` l.149: "Standardization of the specification will continue within the Agentic Authentication Technical and Payments Technical Working Groups in FIDO" (doação à FIDO Alliance anunciada junto com a v0.2). O repo segue como casa do SDK e exemplos.

**2. Camadas** (`docs/ap2/specification.md`, "Agentic Payment Protocol (v0.2)")
- Descoberta: **não**. "The exact details of the Commerce Protocol (e.g., catalog APIs, checkout updates...) are outside the scope of AP2."
- Carrinho/checkout: **não** (só o amarra): o lojista entrega um Checkout JWT assinado; o conteúdo do checkout é do protocolo de comércio (UCP recomendado).
- Autorização/mandato: **sim — é o núcleo**. Dois mandatos, cada um "open" (restrições, para modo autônomo) e "closed" (transação específica): Checkout Mandate (`checkout_mandate.md`, verificado pelo lojista) e Payment Mandate (`payment_mandate.md`, verificado por Credential Provider, rede e processador). Formato SD-JWT VC com divulgação seletiva (`agent_authorization.md`); delegação via credencial do usuário (OpenID4VP, exemplo com `vct: com.emvco.dpc`) ou via "Trusted Agent Provider". Restrições do Payment Mandate: `payment.agent_recurrence` (frequency, max_occurrences), `payment.allowed_payees`, `payment.allowed_payment_instruments`, `payment.allowed_pisps`, `payment.amount_range`, `payment.budget`, `payment.reference`, `payment.execution_date`. Recibos assinados (Checkout Receipt, Payment Receipt) como evidência de disputa.
- Pagamento: **parcial — agnóstico de trilho, não executa**. "AP2 is agnostic to the particular payment instrument used" (specification.md, Extension Points). `docs/index.md` l.107-111: "the initial version supports common 'pull' payment methods like credit and debit cards. The roadmap includes e-wallets, 'push' payments such as real-time bank transfers (e.g., UPI and PIX), and digital currencies". A spec v0.2 já prevê push: "In the case that the payment method pushes funds to the Merchant, the Merchant will instead receive confirmation of funds sent" e o Credential Provider pode "initiate sending of funds to the merchant... Releasing the payment token or funding reference number" (`implementation_considerations.md`). Exemplo de instrumento `"type": "UPI"` em `payment_mandate.md` l.131. Cripto: exemplo "Human Not Present x402" (`docs/index.md`), FAQ cita Coinbase, Ethereum Foundation, Metamask.
- Identidade do agente: **parcial**. Chave do agente (`cnf`) liga mandatos abertos ao agente; mas `implementation_considerations.md` "Agent Identification": "AP2 is designed to constrain Agent behaviors without them having to be inherently trustworthy... These details are left to the Commerce Protocol layer."

**3. Estado** — spec v0.2; release `v0.2.0` em 2026-04-28T12:40:54Z (anterior `v0.1.0` 2025-09-16). Último commit `main`: 2026-04-29T16:51:41Z. `pushed_at` 2026-06-17. Estrelas: 3.298. Pacote PyPI "will be published at a later time" (README).
Adoção autodeclarada: o repo NÃO traz lista de adotantes em texto (há imagem de logos em `docs/assets`, não lida). FAQ cita "partners like Coinbase, Ethereum Foundation, and Metamask". A lista de extensões do A2A classifica AP2 como "Spec + ref impl".

**4. O que implementar**
- Vendedor (`implementation_considerations.md`): endpoints de catálogo/checkout de um protocolo de comércio (ex. UCP); gerar Checkout JWT assinado (ECDSA, não determinístico); verificar Checkout Mandate (hash do checkout, restrições) ou delegar ao processador; emitir Checkout Receipt assinado.
- Banco/emissor/carteira (papel "Credential Provider" e "Network"): expor instrumentos de pagamento ao agente; verificar o Payment Mandate (SD-JWT, cadeia de delegação, restrições); emitir token de pagamento escopado ao mandato OU iniciar o envio de fundos; guardar Payment Receipt. Opcionalmente ser emissor da credencial do usuário (DPC/EMVCo via OpenID4VP) e/ou a "Trusted Surface" que coleta o consentimento. Processador do lojista: verificar mandato dentro do token, emitir Payment Receipt.

**5. Produto financeiro**
- LIDO: Pix e UPI citados nominalmente, como ROADMAP de pagamentos push (`docs/index.md` l.110). Brasil/BRL: sem menção. PISP (termo de Open Banking) aparece como restrição `payment.allowed_pisps`. SCA no glossário. Recorrência: restrições `agent_recurrence` + `budget`. Sem menção a KYC, seguro, crédito, investimento, cotação.
- INFERÊNCIA: AP2 é a peça mais aproveitável para finanças — mandato com teto, favorecido, PISP, janela de data e recorrência é estruturalmente parecido com consentimento de iniciação de pagamento do Open Finance e com Pix Automático, e o papel "Credential Provider" cabe a um banco/ITP. Mas cobre só a autorização do PAGAMENTO; não cobre cotação, elegibilidade, suitability nem contratação. Pix está no roadmap, não especificado.

---

## 3. UCP — Universal Commerce Protocol

Repo: `Universal-Commerce-Protocol/ucp` · site ucp.dev

**1. Quem mantém** — LIDO: Apache-2.0. Governança em `Universal-Commerce-Protocol/.github` (`GOVERNANCE.md`, `MAINTAINERS.md`): Governing Council (Amit Handa/Google, Ilya Grigorik/Shopify, Twum Djin/Stripe + 2 vagas) e Domain Tech Councils: Shopping (Google, Shopify, Etsy, Meta, Amazon, Target, Stripe, Salesforce, Wayfair, Microsoft), Food (Google, Square, Toast, DoorDash, Uber Eats), Lodging (Expedia, Booking.com, Trip.com, Marriott, Hilton, Amadeus, Google), Payments (Google, Shopify, PayPal, Coinbase, Adyen, Stripe, Global Payments, Ant International). Grupos de trabalho por domínio podem ser criados por 3+ organizações. NÃO existe conselho/domínio financeiro.

**2. Camadas** (`docs/specification/overview/index.md` salvo indicação)
- Descoberta: **sim**. Perfil em `/.well-known/ucp` (capacidades, endpoints, chaves JWK, payment handlers) + negociação; catálogo: `POST /catalog/search`, `/catalog/lookup`, `/catalog/product` (`shopping/catalog/rest.md`); em `main` também feed e `ask`.
- Carrinho/checkout: **sim**. `shopping/checkout/rest.md`: `POST /checkout-sessions`, `GET|PUT /checkout-sessions/{id}`, `/complete`, `/cancel`; cart; order (webhooks). Transportes REST, MCP, A2A e "Embedded".
- Autorização/mandato: **parcial/sim por extensão**. Identity Linking via OAuth 2.0 (`common/identity-linking/index.md`, três níveis: público, agente autenticado, usuário autenticado). Extensão `dev.ucp.common.payment.ap2_mandate` (`payment/extensions/ap2-mandates.md`): lojista assina o checkout, plataforma entrega mandatos AP2 no `complete`.
- Pagamento: **sim (cartão/carteiras via handlers), demais parcial**. Arquitetura de "payment handlers" definidos pelo provedor de credencial (ex. `com.google.pay`, `dev.shopify.shop_pay`); schemas de credencial: cartão PAN, network token (com cryptogram), token genérico. Extensões: authentication/3DS, split payments, payment terms. Cripto: sem menção. Conta a conta: sem handler; única menção é em `shopping/checkout/embedded.md` l.397-398 (navegações permitidas: "Bank authorization: open banking or similar authorization flows"; "Identity verification: KYC/AML compliance checks when required").
- Identidade do agente: **sim**. Seção "Identity & Authentication": plataforma anuncia perfil no cabeçalho `UCP-Agent`; assinaturas HTTP RFC 9421 (`specification/signatures.md`) com chaves no perfil; interop opcional com Web Bot Auth (`Signature-Agent`); também API key, OAuth, mTLS. Webhooks do lojista DEVEM ser assinados.

**3. Estado** — versões datadas; release `v2026-08-25` em 2026-08-25T13:53:03Z (anteriores v2026-04-08, v2026-01-23, v2026-01-11). Último commit `main`: 2026-12-11T17:34:26Z (repo muito ativo). Criado 2025-12-31. Estrelas: 3.551. Presentes só em `main` (depois do release de agosto, comparado por árvore do tag): Food checkout, Lodging booking, Ask, Feed, purchase-options (assinatura), recommendations, return-policy.
Adoção autodeclarada (`docs/index.md`): "Co-developed by": Google, Shopify, Etsy, Wayfair, Target, Walmart, Amazon, Microsoft, Meta, Salesforce, Stripe; lodging: Amadeus, Booking.com, Expedia, Hilton, Marriott, Trip.com; food: DoorDash, Square, Toast, Uber Eats. "Endorsed across the ecosystem" (logos): Accor, Adyen, Affirm, Amex, Ant International, Best Buy, Block, Carrefour, Checkout.com, Chewy, Fiserv, Flipkart, Gap, IHG, Klarna, Kroger, Lowe's, Macy's, Mastercard, PayPal, SAP, Sephora, Shopee, Splitit, The Home Depot, Ulta, Visa, **VTEX**, Worldpay, Wyndham, Zalando, entre outros. Endosso ≠ implementação.

**4. O que implementar**
- Vendedor: publicar `/.well-known/ucp` (HTTPS, sem redirect, Cache-Control público, chaves JWK); endpoints de catálogo, carrinho, checkout, pedido (REST e/ou MCP/A2A); verificar assinatura RFC 9421 da plataforma; assinar webhooks; servidor OAuth 2.0 próprio para identity linking; configurar handlers de pagamento; se AP2: assinar o checkout e verificar mandato.
- Banco/PSP/carteira (papel "Payment Credential Provider"): AUTORAR a spec do handler (schemas de config/instrumento/credencial) e operar a tokenização (`payment/tokenization.md`, `source/handlers/tokenization/openapi.json`); 3DS; se AP2, validar o payment mandate.

**5. Produto financeiro**
- LIDO: sem Pix, UPI, Brasil, BRL (grep em `docs/` e `source/`). `documentation/roadmap.md`: "phased rollout across markets, including India, Asia Pacific, Latin America... localized payment interoperability" e "Expanding across industries" (só Food e Lodging nomeados). KYC: só no glossário e na exceção de navegação do checkout embutido. Cotação: `checkout/index.md` l.43 — `payment` é opcional "for use cases that don't require payment processing (e.g., quote generation, cart management)"; lodging fala em "quoted pricing" com validade. Parcelamento/prazo: extensão `dev.ucp.common.payment.terms` (`payment/extensions/terms.md`): depósitos, parcelas, Net-30, com obrigação de divulgar encargo financeiro por jurisdição — mas declara que NÃO define "credential storage, future-charge authorization... or mandate requirements". Recorrência: `purchase-options.md` (só em `main`) e política `dev.ucp.shopping.policy.subscription`. BNPL citado como handler filtrável. Consentimento: `buyer-consent.md`.
- INFERÊNCIA: UCP é o único com mecanismo formal para criar verticais (Domain Working Group) e já saiu do carrinho de varejo (hospedagem tem cotação com validade, cadastro de hóspede, cronograma de pagamento). Um domínio "financial services" seria viável na governança, mas não existe nem está no roadmap. Hoje falta: elegibilidade, KYC como etapa do protocolo, suitability, proposta/contrato, trilho conta a conta.

---

## 4. A2A — Agent2Agent

Repo: `a2aproject/A2A` · a2a-protocol.org

**1.** LIDO: Apache-2.0. README: "open source project under the Linux Foundation, contributed by Google"; banner "Part of Agentic AI Foundation (aaif.io)". `GOVERNANCE.md`: TSC de 9 assentos — Google, Microsoft, Cisco, AWS, Salesforce, ServiceNow, SAP, IBM, Bloomberg.

**2.** Descoberta: **sim** (de agentes/skills, não de produtos) — Agent Card em `/.well-known/agent-card.json` (`docs/specification.md` §8). Checkout: **não**. Mandato: **não** no núcleo (extensões experimentais OID4VP/CRATB-Auth em `docs/topics/extensions-list.md`). Pagamento: **não** no núcleo; extensões independentes listadas: A2A x402, AP2, UCP (todas com alvo A2A v0.3). Identidade do agente: **sim** — `securitySchemes` (API key, HTTP, OAuth2, OIDC, mTLS) e `AgentCardSignature` (JWS sobre o card).

**3.** Release `v1.0.1` 2026-05-28T11:34:36Z (v1.0.0 em 2026-03-12). Último commit 2026-12-11T10:17:16Z. Estrelas 26.928. Nenhuma extensão "Official" graduada ainda ("No extensions have graduated to Official status yet", verificado 2026-12-04 segundo a própria página). `docs/partners.md`: ~184 parceiros autodeclarados (inclui Accenture, Adobe, Atlassian, AWS, Block, Bloomberg, Cisco...).

**4.** Vendedor: publicar Agent Card e um servidor A2A (JSON-RPC/gRPC/HTTP+JSON) — só faz sentido se expuser um agente vendedor. Banco: idem, nada financeiro específico.

**5.** LIDO: nenhuma menção a pagamento/finanças no núcleo; sem Pix/Brasil. INFERÊNCIA: é transporte/coordenação; útil para negociação multi-turno (estado `input-required`, `auth-required`) que produtos financeiros exigem, mas sem semântica de proposta/contrato.

---

## 5. x402

Repo canônico: `x402-foundation/x402` (README do `coinbase/x402`: "We've moved the x402 repo under the x402 Foundation repo... Our repo is now a development fork"; API confirma `fork: true, parent: x402-foundation/x402`).

**1.** LIDO: Apache-2.0. `TSC.md`: Technical Steering Committee = Coinbase (Erik Reppel), Cloudflare (Rohin Lohe), Stripe (Steve Kaliski). Grupos de trabalho na org: wg-tax, wg-card-acceptance, wg-domain-discovery, wg-identity. Reuniões via LFX (plataforma da Linux Foundation) segundo `wg-card-acceptance/README.md`; vínculo formal com a LF não confirmado em texto (carta em PDF não lida).

**2.** (`specs/x402-specification-v2.md`)
- Descoberta: **parcial** — de recursos/APIs pagos, não de produtos: §8 Discovery API (`GET /discovery/resources`, `/discovery/search`) e extensão `bazaar`.
- Checkout: **não** (paga-se por requisição HTTP: 402 → `PAYMENT-REQUIRED` → cliente reenvia com `PAYMENT-SIGNATURE`).
- Mandato: **parcial** — a autorização é a assinatura da carteira sobre o pagamento; "Client-side budget management" está fora de escopo (cabeçalho da spec). Esquemas `upto` (teto) e `auth-capture`.
- Pagamento: **sim, cripto/stablecoin**. Esquemas `exact`, `upto`, `batch-settlement`, `auth-capture`; ~20 redes em `specs/schemes/exact/` (EVM, Solana, Stellar, XRPL, TON, Tron, Lightning...). Fiat: **parcial** — campo `asset` aceita "ISO 4217 currency code for fiat"; §11.1: "Non-blockchain networks are encouraged to follow the CAIP-2 format (e.g., `ach:us`, `sepa:eu`)"; único esquema fiat especificado é `scheme_batch_settlement_cloudflare.md` (Cloudflare como Merchant of Record, cobrança em USD de identidade de faturamento). Cartão: **não** na spec; há o grupo "Card Acceptance WG" cujo objetivo é definir isso e mapear "Mastercard Agent Pay and Visa Intelligent Commerce".
- Identidade do agente: **parcial** — extensões `http-message-signatures` (RFC 9421, identidade do pagador), `sign-in-with-x` (CAIP-122, carteira), `extension-offer-and-receipt` (oferta e recibo assinados pelo servidor).

**3.** Versão do protocolo: 2 (histórico na spec: v2.0 em 2025-12-9). GitHub Releases: nenhum; tags por pacote (ex. `pypi-x402@v2.31.0`). Último commit 2026-12-10T20:47:33Z. Criado 2025-02-21. Estrelas 6.869 (o fork `coinbase/x402` tem 189). Adoção: README aponta diretórios comunitários (x402scan.com, Agentic.Market, Pay.sh); não li lista de adotantes no repo.

**4.** Vendedor: middleware que responde 402 com `PaymentRequirements` e verifica/liquida via facilitador (`POST /verify`, `POST /settle`, `GET /supported`) ou localmente. Banco/IP: poderia operar um FACILITADOR e definir um esquema/rede fiat próprio (identificador estilo CAIP-2) — isso é extensão não escrita.

**5.** LIDO: sem Pix, UPI, Brasil, KYC. INFERÊNCIA: serve a micropagamento máquina-a-máquina (APIs, dados, conteúdo). Um esquema `pix:br` é tecnicamente concebível pelo padrão de nomes, mas é especulação; não é protocolo de contratação.

---

## 6. MCP — Model Context Protocol

Repo: `modelcontextprotocol/modelcontextprotocol`

**1.** LIDO: `GOVERNANCE.md`: "Model Context Protocol a Series of LF Projects, LLC". Licença em transição MIT → Apache-2.0 (código e spec), docs CC-BY-4.0 (`LICENSE`; API devolve NOASSERTION).

**2.** Descoberta: **parcial** (ferramentas/capacidades de UM servidor: `server/discover`, `tools/list`; não há descoberta de produtos). Checkout: **não**. Mandato: **parcial** (OAuth 2.1 para autorizar o cliente no servidor; elicitation). Pagamento: **não** — única menção: `client/elicitation.mdx`, "URL mode elicitation... essential for auth flows, payment processing" (manda o usuário a uma URL fora do cliente; não trafega credencial). Identidade: **parcial** (OAuth: RFC 9728 `/.well-known/oauth-protected-resource`, registro de cliente; `clientInfo` autodeclarado).

**3.** Spec `2026-07-28` (release em 2026-07-28T16:47:49Z; anterior 2025-11-25). Mudança grande: protocolo sem sessão/handshake (`changelog.mdx`). Último commit 2026-12-10T17:50:55Z. Estrelas 9.891.

**4.** Vendedor/banco: um servidor MCP com ferramentas; ACP e UCP têm bindings MCP. Nada financeiro específico.

**5.** LIDO: zero menção a serviços financeiros, Pix, Brasil. INFERÊNCIA: é o encanamento; uma ferramenta "simular_crédito" pode existir, mas a semântica (oferta vinculante, consentimento, contrato) fica toda por conta de quem implementa.

---

## 7. NLWeb

Repo: `nlweb-ai/NLWeb` ("Main reference implementation for NLWeb, implemented in Python")

**1.** LIDO: MIT, copyright Microsoft Corporation; código de conduta da Microsoft. Sem documento de governança no repo.
**2.** Descoberta: **sim** (conteúdo/produtos via pergunta em linguagem natural; resposta em JSON Schema.org) — endpoints `/ask` e `/mcp` (`docs/nlweb-rest-api.md`). Checkout, mandato, pagamento, identidade do agente: **não** (grep por payment/checkout só acha uma linha de exemplo de e-commerce).
**3.** Sem releases; notas de release só até 2025-07-29. Último commit 2026-06-10T18:19:18Z; `pushed_at` 2026-08-11. Estrelas 6.262. Atividade baixa em 2026. Spec em nlweb.ai/spec: não consegui abrir.
**4.** Vendedor: ter marcação Schema.org/RSS, indexar num vector store e expor `/ask` (e `/mcp`). Banco: nada.
**5.** LIDO: nada financeiro. INFERÊNCIA: só camada de consulta/descoberta de conteúdo.

---

## 8. WebMCP

Repo: `webmachinelearning/webmcp` · rascunho em webmachinelearning.github.io/webmcp

**1.** LIDO: W3C Web Machine Learning Community Group (`w3c.json` `repo-type: cg-report`; `index.bs` `Status: CG-DRAFT`); editores de Microsoft e Google; W3C Software and Document License. Rascunho de Community Group, não é Recomendação W3C.
**2.** Descoberta: **parcial** (ferramentas que a PÁGINA aberta registra via `document.modelContext.registerTool()`; só existe com a página carregada no navegador). Checkout: **parcial** (o site pode expor uma ferramenta "checkout"; `continuations-explainer.md` usa esse exemplo). Mandato, pagamento, identidade do agente: **não** (usa a sessão do usuário já logado no navegador).
**3.** Sem versão numerada nem releases. Último commit 2026-12-10T13:56:00Z. Estrelas 5.135. `implementation-status.md` (autodeclaração do repo): Chrome 149 em Origin Trial; Edge 150 em Origin Trial; suportado em ChatGPT Desktop e Opera; Brave 1.102.2 previsto para 2027-01-05; Firefox e Safari só com issue de posição; polyfill `@w3c/webmcp-polyfill`.
**4.** Vendedor: JavaScript no front-end registrando ferramentas (ou API declarativa em `<form>`, em exploração). Banco: idem no internet banking; nada de backend.
**5.** LIDO: nada financeiro. INFERÊNCIA: interessante para jornadas reguladas porque mantém o usuário logado, a UI do banco e o humano no circuito (simulação e proposta na própria página), mas não resolve pagamento nem mandato.

---

## 9. Visa Trusted Agent Protocol (TAP)

Repo: `visa/trusted-agent-protocol` · developer.visa.com/capabilities/trusted-agent-protocol

**1.** LIDO: mantido pela Visa. Licença NÃO é open source: `LICENSE.md` remete aos "Visa Developer Center Terms of Use" e "Visa Trusted Agent Protocol Product Terms" (API: NOASSERTION). Sem governança aberta.
**2.** Descoberta: **não**. Checkout: **não** (o agente navega o site normal do lojista). Mandato: **parcial** — README: assinatura prova que o agente "has the user's permission", ligada ao domínio e à operação (tags `agent-browser-auth` para navegação e `agent-payer-auth` para checkout, `tap-agent/README.md`). Pagamento: **parcial, cartão** — README: o agente pode passar "Payment Account References (PARs) for cards on file", identificadores do consumidor, e-mail, telefone; não liquida. Identidade do agente: **sim — é o núcleo**: assinaturas HTTP RFC 9421 (`Signature-Input`/`Signature`; componentes `@authority`, `@path`, `created`, `expires`, `nonce`, `keyId`, `tag`; Ed25519 ou RSA-PSS), chave pública buscada num registro de agentes. A página da Visa fala em agentes "Visa-approved".
**3.** Sem versão nem releases. Último commit 2025-10-28T22:43:43Z (parado há mais de 13 meses; criado 2025-10-10). Estrelas 228. O repo é implementação de EXEMPLO (agente, lojista, proxy CDN, registro). Sem lista de adotantes no repo nem na página que abri.
**4.** Vendedor: verificar a assinatura na borda (CDN/proxy) ou no backend — reconstruir a signature base e validar com a chave pública do agente; opcionalmente usar os identificadores para preencher o checkout. Emissor/banco: nada no repo (tokenização é do programa Visa Intelligent Commerce, fora deste repo).
**5.** LIDO: nada sobre finanças, Pix, Brasil. INFERÊNCIA: é só "este robô é legítimo"; reaproveitável como padrão de identidade de agente em qualquer site, inclusive de banco.

---

## 10. Mastercard Agent Pay

**Não há repo público nem página de spec que eu tenha conseguido abrir** (ver "Problemas de acesso"). O que segue vem da documentação Merchant Cloud da Mastercard (guia para lojistas, texto de divulgação técnica, "Subject to change"):
`developer.mastercard.com/merchant-cloud/documentation/tutorials-and-guides/ai-revolution/14/index.md` e `.../agentic-commerce-guide/{index,21,23}/index.md`.

- LIDO: agentes precisam ser registrados/certificados pela rede e entram em listas de agentes confiáveis; identidade do agente construída sobre Web Bot Auth (RFC 9421, Ed25519), com verificação na borda por parceiros como a Cloudflare; agente nunca vê o número do cartão — usa "Agentic Token"; objeto de pagamento = "Tokenized payload containing DSRP cryptogram and card metadata"; agentes NÃO podem usar cartão já salvo no lojista (sem Agentic Token o emissor não reconhece a transação como agêntica); a rede faz a destokenização antes do emissor; lojista é registrado no programa pelo adquirente/PSP; emissores "Apply agentic-specific authorization logic; validate consumer consent"; dados de intenção do consumidor trafegam até lojista e emissor (parte "future facing", nível 3). Cita "Mastercard Agent Pay Acceptance Framework" como a spec detalhada (não localizada). Transações reais citadas: Tailândia (Krungthai Card) e América Latina (Santander) — autodeclaração.
- **Verifiable Intent** (LIDO no mesmo guia + API): "In March 2026, Mastercard and Google open-sourced Verifiable Intent" — repo `agent-intent/verifiable-intent`, Apache-2.0, 109 estrelas, criado 2026-03-05, último push 2026-04-20; "Open specification for cryptographic agent authorization in commerce"; divulgação seletiva; "Works with AP2, UCP, ACP"; parceiros citados: Google, IBM, Fiserv, Checkout.com, Worldpay, Adyen. Não li a spec desse repo.
- Camadas (com a ressalva da fonte): descoberta não | checkout não | mandato parcial (intenção/Verifiable Intent) | pagamento sim, só cartão (token de rede) | identidade do agente sim (registro + Web Bot Auth).
- Vendedor: verificar assinatura Web Bot Auth, aceitar o token pelo PSP, registrar-se via adquirente. Banco emissor: tokenização (MDES), lógica de autorização para transação agêntica, validação de consentimento/intenção; autenticação do portador (passkey) é mencionada só de passagem.
- Produto financeiro: nada lido. Sem menção a Brasil/Pix nesses guias.

---

## Outros citados nas specs (anotação breve)

- **Web Bot Auth / HTTP Message Signatures (RFC 9421)**: base comum de identidade de agente. Citado em UCP (`signatures.md`, interop `Signature-Agent`), x402 (`scheme_batch_settlement_cloudflare.md`, diretório `.well-known/http-message-signatures-directory`), Visa TAP (RFC 9421) e nos guias da Mastercard (que dizem que Mastercard, Visa e Amex constroem sobre ele; "IETF Working Group", revisão IESG "expected April 2026" — afirmação do guia, não verifiquei no IETF). Repo de referência `cloudflare/web-bot-auth`: Apache-2.0, 197 estrelas, push 2026-12-09.
- **Stripe Shared Payment Token (SPT)**: é a credencial padrão do ACP (`rfc.payment_handlers.md` §7.2/§10.3.1, token `vt_...`).
- **a2a-x402** (`google-agentic-commerce/a2a-x402`): Apache-2.0, 575 estrelas, push 2026-12-07; ponte A2A + x402 citada no FAQ do AP2.
- **EMVCo DPC / OpenID4VP / SD-JWT VC / FIDO**: base das credenciais do AP2 (`agent_authorization.md`).
- **Visa Intelligent Commerce, Amex ACE**: citados só nos guias da Mastercard; não pesquisados na fonte.
- **ERC-8004, Skyfire KYA, PayPal como protocolo**: nenhuma ocorrência nas specs lidas (grep em todos os clones). PayPal aparece só como membro do Payments Tech Council do UCP.
- **Open Finance Brasil / Pix / mandato do Open Finance**: nenhuma spec cita Open Finance nem o Brasil. Pix aparece UMA vez, em `AP2/docs/index.md` l.110, como item de roadmap. UPI aparece ali e num exemplo de instrumento do AP2.

---

## Tabela comparativa

Camadas na ordem: Desc(oberta) / Chk (carrinho-checkout) / Mand(ato) / Pag(amento) / Id (identidade do agente). S = sim, P = parcial, N = não.

| Protocolo | Mantenedor | Camadas Desc/Chk/Mand/Pag/Id | Versão · último release | Último commit (branch padrão) | Licença | Trilhos de pagamento | Vendedor implementa | Banco/emissor/IP implementa | Serve p/ produto financeiro? |
|---|---|---|---|---|---|---|---|---|---|
| ACP | OpenAI + Stripe (fundadores, veto) + Meta; TSC até 7 | P / S / P / S / P | `2026-04-17` (snapshot; sem GitHub Release); beta | 2026-07-18 | Apache-2.0 + CLA | Cartão (FPAN/network token) via SPT; ACH/SEPA só como nome de extensão; sem cripto | REST checkout/carts, webhook HMAC, feed push, `/.well-known/acp.json` (proposta) | PSP: `delegate_payment` (cofre + allowance uso único), 3DS delegado | Não (inferência): sem recorrência, KYC, proposta; só `quote_id` solto |
| AP2 | Google; spec indo para a FIDO Alliance | N / N / S / P / P | v0.2 · `v0.2.0` 2026-04-28 | 2026-04-29 | Apache-2.0 | Agnóstico; v inicial "pull" (cartão); push (UPI, PIX) e moedas digitais no roadmap; exemplo x402 | Checkout JWT assinado, verificar Checkout Mandate, emitir recibo | Credential Provider: verificar Payment Mandate (SD-JWT), emitir token escopado ou iniciar envio de fundos; opcional emitir credencial do usuário | Parcial (inferência): bom para autorizar pagamento/recorrência; nada de cotação/contrato |
| UCP | Conselho Google/Shopify/Stripe + conselhos por domínio (Shopping, Food, Lodging, Payments) | S / S / P(S c/ AP2) / S / S | `v2026-08-25` · 2026-08-25 | 2026-12-11 | Apache-2.0 | Cartão/carteiras via handlers (GPay, Shop Pay), network token; prazos/parcelas (terms); sem cripto; sem conta a conta | `/.well-known/ucp`, catálogo, cart, checkout, order, assinatura RFC 9421, OAuth p/ identity linking | Provedor de credencial: definir handler + tokenização; 3DS; validar mandato AP2 | Parcial (inferência): tem extensibilidade por domínio e cotação em lodging; não há domínio financeiro, KYC nem contrato |
| A2A | Linux Foundation / AAIF; TSC 9 empresas | S(agentes) / N / N / N / S | v1.0.1 · 2026-05-28 | 2026-12-11 | Apache-2.0 | Nenhum (extensões externas: x402, AP2) | Agent Card `/.well-known/agent-card.json` + servidor A2A | Idem, nada específico | Não por si; transporte para negociação multi-turno |
| x402 | x402 Foundation; TSC Coinbase/Cloudflare/Stripe | P / N / P / S / P | Protocolo v2 (2025-12-09); sem GitHub Release | 2026-12-10 | Apache-2.0 | Stablecoin/cripto em ~20 redes; fiat só no esquema Cloudflare (USD em lote); cartão em grupo de trabalho | Middleware HTTP 402 + facilitador (`/verify`, `/settle`) | Poderia operar facilitador/esquema fiat (não escrito) | Não: micropagamento por requisição |
| MCP | LF Projects (série MCP) | P / N / P / N / P | `2026-07-28` · 2026-07-28 | 2026-12-10 | MIT → Apache-2.0 (transição) | Nenhum | Servidor MCP com ferramentas | Idem | Não por si; encanamento |
| NLWeb | Microsoft (repo nlweb-ai) | S / N / N / N / N | sem versão/release | 2026-06-10 | MIT | Nenhum | Schema.org + endpoint `/ask` e `/mcp` | Nada | Não; só consulta |
| WebMCP | W3C Web ML Community Group (editores Google, Microsoft) | P / P / N / N / N | CG-DRAFT, sem versão | 2026-12-10 | W3C Software and Document License | Nenhum | JS no front registrando ferramentas | Idem no internet banking | Parcial (inferência): mantém humano e UI do banco no circuito; sem pagamento/mandato |
| Visa TAP | Visa (proprietário) | N / N / P / P / S | sem versão/release | 2025-10-28 | Termos Visa Developer (não OSS) | Cartão (identificadores/PAR; não liquida) | Verificar assinatura RFC 9421 na borda/backend | Nada no repo | Não; só identidade do agente |
| Mastercard Agent Pay | Mastercard (proprietário; sem repo; spec não aberta) | N / N / P / S / S (segundo guias) | não consegui abrir | — | — | Cartão (Agentic Token + criptograma DSRP) | Verificar Web Bot Auth, aceitar token via PSP, registro via adquirente | Emissor: tokenização, lógica de autorização agêntica, validar consentimento | Não lido; inferência: só pagamento com cartão |

## Leitura cruzada (INFERÊNCIA, para o estudo)

1. Nenhum protocolo lido cobre a jornada de produto financeiro (cotação personalizada → elegibilidade/KYC → suitability → proposta → contrato). Todos partem de item com preço + pagamento.
2. Nenhuma spec menciona Brasil ou Open Finance. Pix aparece uma única vez (roadmap do AP2). Trilho conta a conta em tempo real não está especificado em nenhuma; cartão tokenizado domina (ACP, UCP, Visa, Mastercard) e stablecoin fica no x402.
3. As peças reaproveitáveis para um banco brasileiro: (a) mandato AP2 (teto, favorecido, PISP, recorrência, janela) como análogo ao consentimento de iniciação de pagamento; (b) identidade de agente por RFC 9421/Web Bot Auth, que é o ponto de convergência de UCP, x402, Visa e Mastercard; (c) o mecanismo de domínios do UCP como caminho de governança para um vertical financeiro; (d) WebMCP para jornadas em que o humano precisa ver e assinar.
4. Ritmo: UCP, A2A, MCP, x402 e WebMCP tiveram commits nesta semana; ACP parado desde julho; AP2 desde abril (spec migrando para a FIDO); Visa TAP desde outubro de 2025; NLWeb em ritmo baixo.
