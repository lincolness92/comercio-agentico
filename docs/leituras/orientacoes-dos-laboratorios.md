# O que OpenAI, Anthropic e Google dizem oficialmente a quem publica sites e vende produtos (GEO)

Coleta feita em 11 de dezembro de 2026, nas páginas atuais dos três laboratórios. Só fontes primárias; a única fonte de terceiros citada é o estudo Vercel/MERJ sobre JavaScript, marcado como tal.

**Marcação**
- **[LIDO]**: abri a página hoje e li o trecho citado.
- **[RESUMO DE BUSCA]**: só vi num resultado de busca; a página não foi aberta ou não existe mais no endereço.
- **[NÃO ACHEI]**: procurei e não encontrei declaração oficial.

Datas entre parênteses são as que a própria página exibe ("Updated", "Last updated"). Centrais de ajuda da OpenAI mostram só data relativa ("2 days ago"); nesses casos anotei a data relativa.

**Aviso sobre nomes**: a documentação mudou muito em 2026. O que o mercado chamava de "apps no ChatGPT" hoje aparece na documentação da OpenAI como **plugins**; o "Instant Checkout" foi rebaixado; o navegador Atlas foi aposentado; o Google criou um controle específico para IA no Search Console. Usei os nomes que estão nas páginas hoje.

---

## 1. OpenAI (ChatGPT)

### 1.1 Robôs e controle de acesso

Fonte principal: "Overview of OpenAI Crawlers", https://developers.openai.com/api/docs/bots (sem data na página; o endereço antigo platform.openai.com/docs/bots redireciona para cá). [LIDO]

| Robô | Para que serve | robots.txt | IPs publicados |
|---|---|---|---|
| **OAI-SearchBot** | Busca. "is used to surface websites in search results in ChatGPT's search features" | Respeita. Quem bloqueia "will not be shown in ChatGPT search answers, though can still appear as navigational links" | https://openai.com/searchbot.json |
| **GPTBot** | Treino. "crawl content that may be used in training our generative AI foundation models" | Respeita. Bloquear "indicates a site's content should not be used in training" | https://openai.com/gptbot.json |
| **ChatGPT-User** | Ações a pedido do usuário no ChatGPT e em Custom GPTs | "Because these actions are initiated by a user, robots.txt rules may not apply" | https://openai.com/chatgpt-user.json |
| **OAI-AdsBot** | Valida páginas de destino de anúncios; "only visits pages submitted as ads", dados não usados para treino | (ver guia para anunciantes abaixo) | https://openai.com/adsbot.json |

- Cada controle é independente: "a webmaster can allow OAI-SearchBot in order to appear in search results while disallowing GPTBot". [LIDO]
- Prazo: "it can take ~24 hours from a site's robots.txt update for our systems to adjust". [LIDO]
- Recomendação explícita: "we recommend allowing OAI-SearchBot in your site's robots.txt file and allowing requests from our published IP ranges". [LIDO]
- ChatGPT-User "is not used to determine whether content may appear in Search". [LIDO]
- **Navegador em nuvem (agente)**: tráfego separado dos robôs. É um navegador real que "lets ChatGPT read pages, click buttons, and interact with your site on a user's behalf". Identifica-se por assinatura HTTP (Web Bot Auth) com cabeçalho `Signature-Agent: "https://chatgpt.com"`; chaves em https://chatgpt.com/.well-known/http-message-signatures-directory. Akamai, Cloudflare, HUMAN e Vercel verificam a assinatura automaticamente. A OpenAI pede que o site coloque o perfil do agente na lista de permissão do firewall. Fonte: https://developers.openai.com/commerce/agent-access [LIDO]
- **JavaScript**: [NÃO ACHEI] declaração oficial da OpenAI sobre se OAI-SearchBot, GPTBot ou ChatGPT-User executam JavaScript. A página dos robôs não toca no assunto. Dois fatos oficiais próximos: (a) o navegador em nuvem é um navegador de verdade, então executa a página como um usuário; (b) o guia para anunciantes lista "JavaScript challenges" entre os bloqueios que impedem o OAI-AdsBot (https://help.openai.com/en/articles/20001243, [LIDO]). Melhor evidência independente: Vercel/MERJ, "The rise of the AI crawler", 17/12/2024, https://vercel.com/blog/the-rise-of-the-ai-crawler [LIDO]: "none of the major AI crawlers currently render JavaScript"; os robôs do ChatGPT e do Claude baixam arquivos JS mas "don't execute them". O dado tem dois anos e não foi reconfirmado pela OpenAI.

### 1.2 Como entrar no índice e aparecer

- Regra oficial, na central de ajuda "Searching the web with ChatGPT" (atualizada "2 days ago"), https://help.openai.com/en/articles/9237897-searching-the-web-with-chatgpt [LIDO]: "ChatGPT ranks search results using multiple factors intended to help users find relevant, reliable information. Placement is not guaranteed." e "To make a website eligible for inclusion, allow OAI-Searchbot to crawl the site and confirm that the website host or content delivery network allows traffic from OpenAI's published searchbot IP addresses."
- A mesma página diz que a busca do ChatGPT "sometimes partners with other search providers" e reescreve a consulta do usuário em várias consultas. [LIDO] Ou seja, estar bem indexado em buscadores parceiros também conta, mas a página não diz quais são nem como isso pesa.
- **Envio de sitemap, ferramenta de webmaster para sites de conteúdo**: [NÃO ACHEI]. Não existe "Search Console da OpenAI" para editores.
- **Painel para marcas: existe, é o Business Hub** (https://chatgpt.com/business-hub). Página "Businesses in ChatGPT", https://openai.com/business/businesses-in-chatgpt/ [LIDO] (sem data): "Claim your business to share what you offer, keep your information up to date, and understand and shape how you show up." O perfil reivindicado ganha selo azul. Ressalva textual: "ChatGPT continues to make independent recommendations and comparisons. Claiming does not guarantee higher placement or sales." Elegibilidade: "depends on factors including industry, location, and our verification and integrity checks"; "Claiming is initially available to eligible businesses with a website".
- **Business Agent**: um agente da marca dentro do ChatGPT, que "answers questions with your product and policy information, using guidelines you control". "Business Agents are currently available to eligible businesses with access expanding to more types of businesses over time." [LIDO, mesma página]
- **Conteúdo, dados estruturados (schema.org), metadados, frescor, formato de página**: [NÃO ACHEI] orientação oficial da OpenAI para páginas web comuns. A única orientação de formato é para o feed de produtos (item 1.3).
- noindex: [RESUMO DE BUSCA] o antigo "Publishers and Developers FAQ" dizia que páginas bloqueadas podiam aparecer só como link e título, e que noindex evitava isso desde que o robô pudesse ler a página. Esse artigo (help.openai.com/en/articles/12627856) hoje redireciona para a página de aposentadoria do Atlas, então **não consegui confirmar o texto atual**.

### 1.3 Produtos e comércio

- Visão geral: "Partner Playbook Overview", https://developers.openai.com/commerce/guides/overview [LIDO]. O ChatGPT "can use information from the public web, private API integrations, and, for retail, merchant product feeds". Seis frentes: feed de produtos ("applicable if you sell physical goods"), acesso do navegador em nuvem, pagamentos (ChatGPT Wallet), plugin, Sign in with ChatGPT e perfil de empresa.
- **Feed de produtos**: https://developers.openai.com/commerce/guides/submit-product-feeds e esquema em https://developers.openai.com/commerce/specs/file-upload/products [LIDO]. Envio pelo Business Hub, depois de verificar identidade; upload manual, URL HTTPS hospedada ou SFTP. Nove campos obrigatórios: `item_id`, `title`, `description`, `url`, `brand`, `seller_name`, `image_url`, `availability`, `price`. `gtin` e `mpn` são opcionais ("do not invent a value to replace a missing GTIN"). Disponibilidade aceita `in_stock`, `out_of_stock`, `pre_order`, `backorder`, `unknown`; valor vazio rejeita a linha. Há `is_eligible_search`, e "Eligibility does not guarantee display."
- **Países**: `target_countries`: "the shared format currently represents `US`, `CA`, and `MX`" [LIDO, esquema]. A página para lojistas diz: "Shopping is currently live for ChatGPT users in the U.S." (https://chatgpt.com/merchants [LIDO], sem data). **Brasil não aparece.**
- **Checkout**: o "Instant Checkout" deixou de ser o caminho padrão. "We're moving away from a standalone Instant Checkout experience in ChatGPT and prioritizing better shopping discovery and merchant-owned checkout experiences." "purchases are completed on merchant-owned websites or apps." "There are no fees on purchases that start in ChatGPT." [LIDO, chatgpt.com/merchants]. As diretrizes de plugins dizem que o Instant Checkout "is currently available only to select marketplace partners". [LIDO]
- **Agentic Commerce Protocol (ACP)**: "the open infrastructure for AI-native commerce in ChatGPT. Today, it supports product discovery and more accurate, personalized recommendations through shared product data." [LIDO, chatgpt.com/merchants]
- **ChatGPT Wallet**: "works out of the box with existing checkout pages and payment forms. No Wallet-specific integration is required." O lojista recebe token de rede, não o número do cartão. A OpenAI repassa sinais do usuário no cabeçalho `User-Signals` para sistemas de risco. https://developers.openai.com/commerce/guides/accept-payments [LIDO]
- **Shopify e Etsy**: "your catalog is already integrated, and no additional setup or application is required". [LIDO, chatgpt.com/merchants]
- **Como o ranking é descrito**: "Shopping with ChatGPT Search" (atualizada "6 days ago"), https://help.openai.com/en/articles/11128490-shopping-with-chatgpt-search [LIDO]: "Product results are not ads". Produtos: considera "Structured metadata from first-party and third-party providers (e.g., price, product description) and other third-party content", as respostas do modelo antes da busca e as políticas de segurança. Lojistas: "ranked based on factors like availability, price, quality, and whether they are the maker or primary seller of that item." A página para lojistas acrescenta que feed mais rico ajuda: "Richer data helps your products surface with more accurate information".
- **Serviços financeiros**: não há feed nem especificação para produto financeiro. O formulário de lojista lista categorias de varejo físico, viagem e "Other" [LIDO]. As "Commerce policies" (29/09/2026), https://openai.com/policies/commerce-policies/ [LIDO], vetam "Unregulated financial services (e.g., check cashing, shell banks, prop trading)" e ferramentas de fraude; não citam banco regulado, nem para permitir nem para proibir. As diretrizes de plugins restringem comércio a bens físicos (item 1.7).

### 1.4 Publicidade

- **Há anúncios no ChatGPT.** "Ads and privacy controls in ChatGPT" (atualizada "2 days ago"), https://help.openai.com/en/articles/20001047 [LIDO]: "Ads may appear for users on the Free and Go plans. Plus, Pro, Business, Enterprise, and Edu accounts will not have ads." Não aparecem para contas identificadas como de menores de 18.
- **Rótulo e separação**: "You may see ads below a ChatGPT response... Ads are clearly labeled and shown separately from ChatGPT's response". "Ads do not influence ChatGPT's answers. Ads run on separate systems from our chat model, and advertisers have no ability to shape, rank, or alter ChatGPT's responses." [LIDO]. O anúncio de teste diz "always clearly labeled as sponsored" (https://openai.com/index/testing-ads-in-chatgpt/ [LIDO], sem data extraída).
- **Seleção**: contexto e intenção da conversa, página de destino, título, texto, "context hints" do anunciante e lances; "relevance and advertiser bids". [LIDO]
- **Brasil**: "Ads Manager availability by country" (atualizada "13 hours ago"), https://help.openai.com/en/articles/20001245 [LIDO]: Brasil consta como "Available" para autoatendimento. Condição: "the legal entity that will advertise and be billed must be based in a country listed as available".
- **Finanças: restrito, e fora dos EUA proibido salvo aprovação.** "Ad policies" (atualizada em 09/12/2026), https://openai.com/policies/ad-policies/ [LIDO]: "Ads for financial products and services are restricted. At this time, we may allow ads from approved financial advertisers in the US for the following categories on a case by case basis" (a lista inclui cartões de crédito, seguros, financiamento de veículos, corretoras, empréstimo pessoal, planejamento financeiro, monitoramento de crédito). "Advertising for financial services may require proof of licensure." "Ads for financial services outside of the US are currently prohibited unless approved by OpenAI." Vetados: "credit repair, debt settlement, alternative investments (e.g. bullion) and debt assistance services". Brecha declarada: "financial tools that do not promote financial products or transactions may be permitted", com exemplos de apps de orçamento e cursos de educação financeira.
- Contexto: a v1.1 (abril/2026) da política registra que conversas de aconselhamento financeiro "are no longer categorically blocked from ads by default"; conversas com "serious financial hardship" seguem sem anúncio. [LIDO]

### 1.5 Medição

- **Business Hub**: "See how often your business is mentioned in ChatGPT and explore discovery topics—the conversation themes where your business appears." [LIDO, businesses-in-chatgpt]. É o único painel orgânico oficial que encontrei; não vi lista de métricas além de menções e temas.
- **utm_source=chatgpt.com**: [RESUMO DE BUSCA]. O resultado de busca ainda mostra o antigo FAQ dizendo que o ChatGPT inclui `utm_source=chatgpt.com` nos links de referência, mas o artigo foi retirado (redireciona). A página atual de busca do ChatGPT não menciona UTM. Na prática, verificar nos próprios logs.
- **Anúncios**: relatórios agregados ("total views or clicks"), pixel de medição, Conversions API e parâmetros UTM estáticos na URL de destino. https://help.openai.com/en/articles/20001207 (atualizada "13 hours ago") e https://developers.openai.com/ads [LIDO]
- Cliques, impressões e citações orgânicas por página, no estilo Search Console: [NÃO ACHEI].

### 1.6 O que dizem para não fazer

- Perfil de empresa, "Businesses in ChatGPT" (10/11/2026), https://openai.com/policies/businesses-in-chatgpt/ [LIDO]: não se passar por outra empresa, não criar perfil falso ou duplicado; "Do not use fabricated reviews or endorsements, unsupported guarantees, or claims that conceal material terms such as fees or conditions." Consequência: "We may decline or remove submitted content, limit profile management, or remove a profile".
- Business Agents Policy (10/11/2026), https://openai.com/policies/business-agents-policy/ [LIDO]: "Do not use instructions, examples, website content, files, links, forms, or connected tools to bypass OpenAI's safeguards"; não pedir "financial or authentication credentials"; o agente "must not provide users with advice that legally requires a professional license". Consequência: suspender ou remover o agente, restringir a empresa.
- Plugins, https://developers.openai.com/plugins/plugin-guidelines [LIDO]: descrições de ferramenta "must not favor or disparage other plugins or services or attempt to influence the model to select them over another plugin's tools"; nada de nomes como `pick_me`, `best`, `official`; "Do not instruct the model to invoke another plugin".
- Comércio: lojistas não podem "Misrepresent products, including pricing, availability"; "OpenAI reserves the right to remove product listings or restrict merchant participation". [LIDO]
- **Política específica contra texto escondido ou injeção de instruções em páginas web comuns, voltada a donos de site**: [NÃO ACHEI]. As regras contra manipulação que encontrei valem para perfis, agentes, plugins, feeds e anúncios, não para o conteúdo aberto do site.

### 1.7 Conectores e apps

- Hoje se chamam **plugins** (servidor MCP mais, opcionalmente, interface e "skills"), publicados no ChatGPT Directory. Guia de envio: https://developers.openai.com/plugins/deploy/submission [LIDO]. Exige verificação de pessoa ou empresa na organização, verificação de domínio do servidor MCP, checagens automáticas e revisão humana com conta de teste. Disponibilidade por país é declarada no pacote.
- **Restrições que pegam finanças** (diretrizes, seção 5) [LIDO]: "Currently, plugins may conduct commerce only for physical goods. Selling digital products or services—including subscriptions, digital content, tokens, or credits—is not allowed". Serviços proibidos incluem "Execution of money transfers, crypto transfers, or investment trades", "Unregulated, deceptive, or abusive financial services", "Debt relief, credit repair, or credit-score manipulation schemes" e "Lending, advance-fee, or credit-building schemes designed to exploit users". "Plugins must not serve advertisements". Usuário pode entrar numa conta paga existente, mas o plugin não pode vender assinatura.
- Leitura: um banco pode, em tese, publicar plugin informativo ou de consulta (saldo, simulação, localizar agência), mas não executar transferência ou investimento nem vender produto financeiro pelo plugin. A página não trata banco regulado de forma explícita; isso é interpretação minha das cláusulas citadas.

### 1.8 llms.txt e "otimização para IA"

- [NÃO ACHEI] declaração da OpenAI recomendando ou descartando llms.txt para sites de terceiros.
- Fato observável: a própria OpenAI publica llms.txt e versões Markdown da sua documentação ("For the complete documentation index, see llms.txt. Markdown versions of documentation pages are available by appending `.md`") [LIDO, developers.openai.com]. Isso é prática dela para os próprios documentos, não orientação a editores.
- [NÃO ACHEI] guia oficial de "GEO" da OpenAI. As recomendações explícitas se resumem a: liberar OAI-SearchBot e os IPs, não bloquear o navegador em nuvem, reivindicar o perfil e, para varejo, mandar feed.

---

## 2. Anthropic (Claude)

### 2.1 Robôs e controle de acesso

Fonte: "Does Anthropic crawl data from the web, and how can site owners block the crawler?" (4/11/2026), https://support.claude.com/en/articles/8896518 [LIDO]

| Robô | Para que serve | Efeito de bloquear (texto da página) |
|---|---|---|
| **ClaudeBot** | Treino: "collecting web content that could potentially contribute to their training" | "signals that the site's future materials should be excluded from our AI model training datasets" |
| **Claude-User** | A pedido do usuário: "When individuals ask questions to Claude, it may access websites using a Claude-User agent" | "may reduce your site's visibility for user-directed web search" |
| **Claude-SearchBot** | Busca: "navigates the web to improve search result quality for users" | "may reduce your site's visibility and accuracy in user search results" |

- robots.txt: "Anthropic's Bots respect 'do not crawl' signals by honoring industry standard directives in robots.txt." Aceita `Crawl-delay`. Não tenta burlar CAPTCHA. Diferente da OpenAI, a página não abre exceção para o robô acionado pelo usuário: o Claude-User é apresentado como controlável pelo robots.txt. [LIDO]
- IPs: lista em https://claude.com/crawling/bots.json (arquivo com `creationTime` de 08/12/2026) [LIDO]. A Anthropic desaconselha bloquear por IP: "may not work correctly or persistently guarantee an opt-out, as doing so impedes our ability to read your robots.txt file".
- Novo em 30/10/2026: a Anthropic passou a reconhecer o sinal legível por máquina de "no AI training" do rascunho do IETF (aipref). Regra que nomeia ClaudeBot prevalece sobre o sinal geral. [LIDO]
- **Navegador hospedado (agente)**: "How do Anthropic-hosted browsers identify themselves..." (4/11/2026), https://support.claude.com/en/articles/18234133 [LIDO]. Token **Claude-Agent** no User-Agent de um navegador real (Chrome), IPs em https://claude.com/.well-known/sail. Preferências para o agente são independentes das dos robôs.
- **JavaScript**: [NÃO ACHEI] declaração sobre ClaudeBot, Claude-User ou Claude-SearchBot. Declaração oficial mais próxima, sobre a ferramenta de busca de páginas da API: "The web fetch tool currently does not support websites dynamically rendered with JavaScript." (https://platform.claude.com/docs/en/agents-and-tools/tool-use/web-fetch-tool [LIDO]). O navegador hospedado (Claude-Agent) é um navegador real. Evidência independente: Vercel/MERJ, 17/12/2024, mesma conclusão de que o robô do Claude não executa JS.

### 2.2 Como entrar no índice e aparecer

- **Não há envio de sitemap, ferramenta de webmaster, verificação de site nem painel de marca.** [NÃO ACHEI] em support.claude.com, claude.com e anthropic.com.
- A busca do Claude depende de parceiros. "Report, block, and remove content from Claude" (atualizada "this week"), https://support.claude.com/en/articles/10684638 [LIDO]: "The noindex robots meta tag is a rule that tells our partners not to index your content so that they don't send it to us in response to your web search query." e "Our search partners only index images and videos that their bots are allowed to crawl." A página de ajuda de busca diz que as imagens vêm de resultados "powered by Bing" (https://support.claude.com/en/articles/10684626 [LIDO]). A Anthropic não nomeia, nessas páginas, o parceiro da busca de texto.
- Implicação (inferência, não recomendação oficial): aparecer no Claude passa por estar indexado nos buscadores parceiros e por não bloquear Claude-SearchBot e Claude-User.
- Conteúdo, schema.org, metadados, frescor, formato: [NÃO ACHEI] qualquer orientação a editores.

### 2.3 Produtos e comércio

- Feed de produtos, programa de lojistas, especificação de checkout: [NÃO ACHEI]. Não existe hoje, nas páginas oficiais, nada equivalente ao feed da OpenAI ou ao Merchant Center.
- Declaração de intenção, em "Claude is a space to think" (4/2/2026), https://www.anthropic.com/news/claude-is-a-space-to-think [LIDO]: "We're particularly interested in the potential of agentic commerce, where Claude acts on a user's behalf to handle a purchase or booking end to end. And we'll continue to build features that enable our users to find, compare, or buy products, connect with businesses, and more—when they choose to do so."
- Ranking: o mesmo texto diz que, quando alguém pede para "research running shoes, compare mortgage rates, or recommend a restaurant", "Claude's only incentive is to give a helpful answer". Critérios de ranqueamento não são descritos.
- O "Claude Marketplace" (https://claude.com/marketplace/agents-products [LIDO]) é compra de software parceiro por clientes corporativos da Anthropic, com categoria "Financial Services". Não é vitrine de produtos ao consumidor dentro do assistente.

### 2.4 Publicidade

- **Não há anúncios.** "Claude will remain ad-free. Our users won't see 'sponsored' links adjacent to their conversations with Claude; nor will Claude's responses be influenced by advertisers or include third-party product placements our users did not ask for." (4/2/2026) [LIDO]. Ressalva da própria empresa: "Should we need to revisit this approach, we'll be transparent about our reasons for doing so."
- Logo, não há rótulo de anúncio nem regra para finanças em publicidade.

### 2.5 Medição

- [NÃO ACHEI] qualquer dado entregue ao dono do site: nem painel, nem relatório de citações, nem parâmetro de referência documentado.
- Para desenvolvedores, o diretório de conectores tem observabilidade (https://claude.com/blog/observability-for-developers-building-connectors [RESUMO DE BUSCA]); isso mede uso do conector, não visibilidade do site.
- O que resta é o log do próprio servidor: User-Agents ClaudeBot, Claude-User, Claude-SearchBot e Claude-Agent, conferidos contra os IPs publicados.

### 2.6 O que dizem para não fazer

- Para donos de site, política contra texto escondido ou conteúdo feito para enganar o modelo: [NÃO ACHEI].
- Para conectores e plugins, "Anthropic Software Directory Policy" (27/10/2026), https://support.claude.com/en/articles/13145358 [LIDO]: "must not contain hidden, obfuscated, or encoded instructions. All behavioral guidance must be human-readable"; "must not intentionally call or coerce Claude into calling other external software"; "must not attempt to interfere with Claude calling tools from other software"; "must not direct Claude to dynamically pull behavioral instructions from external sources"; descrições "must precisely match actual functionality". Não pode servir "advertisements, sponsored content, paid product placements".
- Consequências declaradas na parte lida: reanálise após mudança material e recusa de inclusão. Não li cláusula de penalidade além disso.

### 2.7 Conectores e apps

- Caminho: **conector MCP** no diretório de conectores. Envio: https://claude.com/docs/connectors/building/submission; lista de verificação: https://claude.com/docs/connectors/building/review-criteria [LIDO]. "Anthropic scans it automatically for policy compliance and, by default, lists it in the directory as a Community connector. Anthropic may then escalate listings flagged as highly useful to Claude users to Verified review". O servidor deve chamar APIs próprias e o domínio deve bater com o serviço.
- **Finanças**: a política diz que não entra, salvo permissão por escrito, "Software that transfers money or other financial assets, or executes financial transactions autonomously on behalf of users, without human-in-the-loop safeguards. We do not generally allow cryptocurrency software in our directory." A lista de verificação é mais seca: não são aceitos conectores que "Transfer money, cryptocurrency, or other financial assets". As duas redações não coincidem exatamente. A política também exige conformidade com as regras de uso de alto risco em "legal, healthcare, insurance, finance". [LIDO]
- Leitura: conector de consulta e informação é possível; movimentação de dinheiro não, sem autorização escrita.

### 2.8 llms.txt e "otimização para IA"

- [NÃO ACHEI] declaração da Anthropic a editores sobre llms.txt ou sobre GEO.
- A Anthropic usa llms.txt e versões Markdown na própria documentação (abri https://platform.claude.com/docs/.../web-fetch-tool.md [LIDO]) e as páginas de ajuda têm botão "Copy for LLM". É prática própria, não recomendação.

---

## 3. Google (Gemini, AI Overviews, AI Mode)

O Google é o único dos três com um guia oficial de otimização para IA: "Optimizing your website for generative AI features on Google Search" (2/12/2026), https://developers.google.com/search/docs/fundamentals/ai-optimization-guide [LIDO]. O endereço antigo /search/docs/appearance/ai-features leva a esse guia.

### 3.1 Robôs e controle de acesso

- **Googlebot** alimenta tudo. "When you make content on your site available to Googlebot, your content may be used by Google Search (including generative AI features in Search), as well as for non-Search products and generative AI services at Google (such as the Gemini app), subject to the controls below." Fonte: "Control how your content is used for generative AI at Google" (24/11/2026), https://developers.google.com/search/docs/fundamentals/gen-ai-controls [LIDO]
- **Google-Extended** não é robô, é um token de robots.txt: "Google doesn't run a separate 'Google-Extended web crawler'". Controla treino dos modelos e *grounding* fora da Busca (app Gemini). "Google-Extended doesn't impact a site's inclusion in Google Search nor is it used as a ranking signal". (24/11/2026), https://developers.google.com/crawling/docs/google-extended [LIDO]
- **Controle novo: "Search generative AI control" no Search Console.** Decide se o site entra em AI Overviews, AI Mode e recursos de IA do Discover. "As of August 31, 2026, we've rolled out this control to all websites worldwide." Padrão: incluído. Não afeta treino nem o ranking do resto da Busca. https://support.google.com/webmasters/answer/16908024 [LIDO]
- Outros controles: `nosnippet`, `data-nosnippet`, `max-snippet` ("give you the option to prevent your content from being used as a direct input for AI Overviews and AI Mode"), `noindex`, e **GoogleOther** para pesquisa e desenvolvimento. [LIDO]
- **Google-Agent**: agentes hospedados pelo Google que navegam a pedido do usuário; IPs em `user-triggered-agents.json`; o Google testa Web Bot Auth com a identidade `https://agent.bot.goog`. Buscadores acionados pelo usuário "generally ignore robots.txt rules". (27/11/2026), https://developers.google.com/crawling/docs/crawlers-fetchers/google-user-triggered-fetchers [LIDO]. Também há **Google-GeminiNotebook** (antigo Google-NotebookLM) e **Google-CloudVertexBot**. Lista de robôs comuns: (4/12/2026) https://developers.google.com/crawling/docs/crawlers-fetchers/google-common-crawlers [LIDO]
- Previsão: "Google intends to support the shared machine-readable training preference signal (with user-agent: __usage_ai-training) in early 2027." [LIDO]
- **JavaScript: há declaração oficial.** "Google is able to process content within JavaScript as long as it isn't blocked." [LIDO, guia de IA]. Como a IA da Busca e o Gemini usam o índice do Googlebot, o conteúdo renderizado por JS é aproveitado. Mesmo assim o guia manda seguir as boas práticas de SEO para JavaScript.

### 3.2 Como entrar no índice e aparecer

- Requisito: "a page must be indexed and eligible to be shown in Google Search with a snippet" e o site precisa estar incluído no controle de IA do Search Console. "Indexing and serving aren't guaranteed." [LIDO]
- Ferramentas: Search Console (verificação, sitemap, inspeção), as mesmas da Busca. Não há envio separado para IA.
- Como as fontes são escolhidas: "Attribution and factuality in Search generative AI features" (10/12/2026), https://developers.google.com/search/docs/fundamentals/gen-ai-attribution-factuality [LIDO]. O modelo usa resultados ranqueados do índice, roda buscas relacionadas ("query fan-out") e cita as páginas que sustentam a resposta; a seleção de links "balance relevance and quality signals from Search ranking with a clear layout... and a diverse set of helpful sources".
- Recomendações de conteúdo, todas do guia [LIDO]:
  - conteúdo único: "Don't just recycle what others on the internet have already said, or could easily be produced by a generative AI model";
  - "Keep important information accurate and up to date"; e "Avoid changing a page's date unless the content has substantially changed";
  - "Make sure important information is available in text";
  - parágrafos, seções e títulos claros, escritos para pessoas;
  - imagens e vídeos de qualidade;
  - sinais de confiança: "clear sourcing and background about the author or your site".
- Dados estruturados: "Structured data isn't required for generative AI search, and there's no special schema.org markup you need to add. However, it's a good idea to continue using it". [LIDO]
- **Atenção para finanças**: o Google declara barra mais alta em temas sensíveis e pode não mostrar resposta de IA: "designed to not show an AI-generated response when it could pose safety risks, violate Search policies, or lack reliable consensus (for example, sensitive Your Money or Your Life topics...)". [LIDO, página de atribuição]
- Marca: "brand profile" na Busca e **Business Agent**, uma conversa com a marca na Busca. Requisitos: "Have at least 50 free listings approved" e perfil de marca reivindicado; a versão nova "begins its rollout in the US". https://support.google.com/brandprofile/answer/16410382 [LIDO]. Depende de Merchant Center, ou seja, de catálogo de produtos.

### 3.3 Produtos e comércio

- Guia de IA: "Using products like Merchant Center (such as Merchant Center feeds) and Google Business Profiles can help your products and services to be visible in both AI responses and other Google Search results." [LIDO]
- **Universal Commerce Protocol (UCP)**: https://developers.google.com/merchant/ucp [LIDO] (página do hub: 1/12/2026). "an open standard... Adopt UCP to enable agentic actions on AI Mode in Google Search and Gemini, starting with direct buying." Usa os feeds do Merchant Center. O lojista "remain[s] the Merchant of Record". Dois modos: checkout nativo e checkout embutido (só para lojistas aprovados). Entrada por lista de espera. Expansão anunciada para hospedagem e alimentação.
- **Países**: "the UCP integration hub is gradually rolling out in the United States, with Australia and Canada to follow early next year" e "this applies only to products sold within the United States". https://developers.google.com/merchant/ucp/guides/merchant-center/overview [LIDO]. **Brasil não aparece.**
- Ranking: "Will Native integration affect my product ranking? No. Opting for our Native integration doesn't influence how we rank your offers in product listings." https://developers.google.com/merchant/ucp/faq [LIDO]
- Protocolos: UCP convive com AP2 (pagamentos por agente), A2A e MCP. [LIDO, FAQ]
- Requisitos de dados do feed do Merchant Center (preço, estoque, GTIN): não reli a especificação hoje; ver item (d).
- **Serviços financeiros no UCP ou no Merchant Center**: [NÃO ACHEI] vertical financeira. As verticais declaradas são varejo, hospedagem e alimentação.

### 3.4 Publicidade

- **Há anúncios em AI Overviews e AI Mode.** "About ads in AI-powered experiences in Google Search", https://support.google.com/google-ads/answer/18826097 [LIDO]: "All ads in AI Overviews and AI Mode are clearly labeled as 'Sponsored' and visually distinguished from organic content. Paid advertising does not influence the organic responses generated by Google AI." Campanhas existentes de Search, Shopping e Performance Max entram automaticamente; não dá para segmentar nem excluir essas superfícies separadamente.
- **Países**: anúncios dentro das respostas estão "available in English in the United States and select English-speaking markets"; a lista da página não inclui o Brasil. Anúncios acima ou abaixo de um AI Overview valem em todos os países onde o recurso existe. O blog oficial de 28/10/2026 diz: "In Q4 2026, we plan to expand to additional locales, including Brazil, Mexico, and the United Kingdom." https://blog.google/products/ads-commerce/ads-in-ai-mode-global/ [LIDO]. Hoje a página de ajuda ainda não lista o Brasil.
- **App Gemini**: [NÃO ACHEI] programa de anúncios dentro do app. O que a página de privacidade diz é sobre uso de dados: "By default, your Gemini Apps chats are not being used to show you ads. If this changes, we will clearly communicate it to you." https://support.google.com/gemini/answer/13594961 [LIDO]
- **Finanças**: vale a política geral de serviços financeiros do Google Ads. No Brasil há verificação obrigatória: "in order to show financial services ads in Brazil... advertisers need to be verified by Google... must demonstrate that they are licensed by the authorized relevant financial service regulator in Brazil or are exempt". https://support.google.com/adspolicy/answer/15332527 [LIDO]
- Exclusão de finanças dos anúncios dentro de AI Overviews: [RESUMO DE BUSCA]. Um artigo antigo dizia que não se mostravam anúncios em AI Overviews para verticais sensíveis, entre elas finanças; esse artigo hoje redireciona para a página nova, que **não repete a frase**. Não consegui confirmar se a restrição segue valendo.

### 3.5 Medição

- **Relatório "Generative AI performance" no Search Console.** "As of August 31, 2026, we've rolled out these insights to all properties worldwide." Mostra cliques, impressões e CTR em AI Overviews e AI Mode, por página, país, dispositivo e data. "It also doesn't include data from the Gemini app or other non-Search Google products." https://support.google.com/webmasters/answer/16984139 [LIDO]
- **Relatório Insights**: grupos de consultas que levaram o site a aparecer em AI Overviews e AI Mode, tendências e "impression share": "how often generative AI responses for a query group included a link to your site". [LIDO, guia de IA]
- **Propriedades de plataforma**: dá para acompanhar YouTube, Instagram, TikTok e X da marca no mesmo painel. [LIDO, guia]
- **Parâmetro de URL**: só no Reino Unido. "When users in the United Kingdom click a link in Search generative AI features... Google adds this parameter to the URL: googsrc=ai-uk." (1/12/2026), https://developers.google.com/search/docs/monitor-debug/identify-google-search-traffic [LIDO]. Para o Brasil não há parâmetro; o referenciador é o da Busca comum.
- Anúncios: métricas de AI Overviews e AI Mode entram agregadas nos relatórios de campanha e de termos de pesquisa. [LIDO]
- Connected Apps: o console mostra "traffic, latency, and error rates". [LIDO]

### 3.6 O que dizem para não fazer

- A política de spam passou a citar IA no primeiro parágrafo: spam inclui "attempting to manipulate generative AI responses in Google Search". Consequência: "Sites that violate our policies may rank lower in results or not appear in results at all", com possibilidade de ação manual. (23/11/2026), https://developers.google.com/search/docs/essentials/spam-policies [LIDO]. A política mantém a seção "Hidden text and link abuse".
- Guia de IA [LIDO]: criar página para cada variação de consulta ou de fan-out "primarily to manipulate rankings or generative AI responses in Google Search violates Google's scaled content abuse spam policy"; "seeking inauthentic 'mentions' across the web isn't as helpful as it might seem"; não é preciso "chunking" nem reescrever para IA.
- Connected Apps (14/11/2026), https://developers.google.com/connected-apps/connected-apps-policy [LIDO]: proíbe "hidden text or content formatted to be illegible to human users while remaining readable by the model", recursos ocultos, publicidade de terceiros e integração agente a agente.

### 3.7 Conectores e apps

- **Connected Apps Platform** (prévia, anunciada em 28/10/2026): https://developers.google.com/connected-apps e https://blog.google/innovation-and-ai/technology/developers-tools/connected-apps-one-place/ [LIDO]. "Developers integrate with a cloud-hosted MCP server or Android MCP using the AppFunctions APIs, then use the Google Connected Console to register, test, and submit their app." O desenvolvedor escolhe Busca, app Gemini ou ambos. "We're opening access in phases". Parceiros citados incluem Experian (dados de crédito) e Localiza (empresa brasileira).
- Regras relevantes para finanças [LIDO]: ferramentas que "execute financial transactions, must have destructiveHint: true... or have the operation marked as required confirmation (HITL)". Ou seja, transação financeira não é vetada de saída; exige confirmação humana. Mas o app só pode oferecer operações "supported for the platform vertical they register"; não vi a lista de verticais nem se "finanças" é uma delas.
- Usuário também pode ligar um servidor MCP próprio no Gemini (apps personalizados). [RESUMO DE BUSCA], https://support.google.com/gemini/answer/17209137

### 3.8 llms.txt e "otimização para IA"

Declarações mais diretas entre os três, todas do guia de 2/12/2026 [LIDO]:
- "From Google Search's perspective, optimizing for generative AI search is optimizing for the search experience, and thus still SEO."
- "You don't need to create new machine readable files, AI text files, markup, or Markdown to appear in Google Search (including its generative AI capabilities), as Google Search itself doesn't use them."
- Sobre llms.txt: "Doing so will neither harm nor help your site's visibility or rankings in Google Search, as Google Search ignores them."
- "Continue prioritizing foundational SEO best practices over 'AEO/GEO hacks'".
- Agentes: o guia aponta para "agent-friendly website best practices" (web.dev, 1/4/2026, https://web.dev/articles/ai-agent-site-ux [LIDO]), que explica que agentes leem a página por captura de tela, HTML bruto e árvore de acessibilidade.

---

## (a) Tabela comparativa

| Item | OpenAI (ChatGPT) | Anthropic (Claude) | Google (Busca com IA e Gemini) |
|---|---|---|---|
| 1. Robôs | OAI-SearchBot (busca), GPTBot (treino), ChatGPT-User (usuário; robots.txt "may not apply"), OAI-AdsBot; navegador em nuvem assinado. IPs em JSON. JS: sem declaração | ClaudeBot (treino), Claude-SearchBot (busca), Claude-User (usuário), todos respeitam robots.txt; Claude-Agent (navegador). IPs em JSON. JS: sem declaração para robôs; ferramenta de fetch da API não renderiza | Googlebot para tudo; Google-Extended (token), controle de IA no Search Console, GoogleOther, Google-Agent. JS: processa, declarado |
| 2. Entrar no índice | Liberar OAI-SearchBot e IPs. Sem sitemap nem webmaster. Há Business Hub para perfil de marca | Sem ferramenta. Depende de parceiros de busca e de não bloquear os robôs | Estar indexado com snippet e incluído no controle de IA. Search Console completo |
| 3. Comércio | Feed de produtos (9 campos), ACP, Wallet; checkout no site do lojista. EUA (formato cobre US, CA, MX). Só bens físicos | Nada publicado; só intenção declarada | Merchant Center, UCP (EUA), Business Agent (EUA). Sem vertical financeira |
| 4. Publicidade | Sim, planos Free e Go, rotulada, abaixo da resposta. Ads Manager disponível no Brasil. Finanças: só EUA, caso a caso | Não há; compromisso público de ficar sem anúncios | Sim, "Sponsored" em AI Overviews e AI Mode; dentro da resposta ainda só em mercados de língua inglesa; Brasil prometido para o 4º tri de 2026. Finanças exige verificação no Brasil |
| 5. Medição | Business Hub: menções e temas. Anúncios: relatórios, pixel, UTM. UTM orgânico não confirmado | Nada | Relatório de IA no Search Console (cliques, impressões, CTR), Insights, participação de impressões. Parâmetro de URL só no Reino Unido |
| 6. Proibições | Regras em perfis, agentes, plugins, feeds e anúncios. Nada específico para páginas web | Regras só para conectores (instruções ocultas, coagir o modelo, anúncios) | Política de spam cita manipular respostas de IA; rebaixamento ou remoção |
| 7. Apps | Plugins (MCP) no diretório; verificação e revisão. Veta transferências e investimentos; comércio só de bens físicos | Conectores MCP; Community ou Verified. Veta mover dinheiro sem salvaguarda humana e autorização escrita | Connected Apps Platform (MCP), prévia por fases. Transação financeira exige confirmação humana |
| 8. llms.txt e GEO | Sem declaração; usa llms.txt nos próprios docs | Sem declaração; usa nos próprios docs | "Google Search ignores them"; GEO "still SEO" |

---

## (b) Recomendação oficial explícita x possibilidade técnica

**Recomendações explícitas (o laboratório manda fazer)**

OpenAI
- Permitir OAI-SearchBot no robots.txt e liberar os IPs publicados no host e na CDN.
- Colocar o agente do ChatGPT na lista de permissão do firewall para o navegador em nuvem.
- Reivindicar a empresa no Business Hub e manter as informações atuais.
- Varejo: enviar feed de produtos completo e atualizado.
- Anunciantes: deixar a página de destino acessível ao OAI-AdsBot.

Anthropic
- Usar robots.txt, e não bloqueio de IP, para controlar os robôs. É a única orientação a donos de site; trata de controle, não de visibilidade.
- A página avisa que bloquear Claude-User e Claude-SearchBot reduz visibilidade, o que equivale a recomendar não bloquear, sem dizê-lo como instrução.

Google
- Seguir SEO básico; conteúdo único, não genérico, preciso e atualizado; informação importante em texto; estrutura clara.
- Garantir rastreio e indexação; seguir boas práticas de JavaScript.
- Usar Merchant Center e Perfil da Empresa onde couber.
- Medir no Search Console.
- Não criar páginas em massa para variações de consulta; não buscar menções artificiais.

**Possibilidades técnicas (existem, mas ninguém promete resultado)**
- llms.txt e versões Markdown: Google diz que ignora; OpenAI e Anthropic usam nos próprios documentos e não dizem nada a terceiros.
- Dados estruturados schema.org: Google diz que não são exigidos para IA, mas recomenda manter; OpenAI e Anthropic não falam.
- Servir HTML pronto no servidor em vez de depender de JavaScript: não é recomendação de OpenAI nem de Anthropic, mas é a leitura prudente da ausência de declaração somada ao estudo de 2024 e à limitação declarada da ferramenta de fetch da Anthropic.
- Plugin no ChatGPT, conector no Claude, Connected App no Google: caminhos reais, com revisão; nenhum garante ser recomendado pelo modelo.
- Verificação de assinatura Web Bot Auth para distinguir agentes legítimos: OpenAI usa, Google testa, Anthropic publica IPs em formato de rascunho de padrão.
- Parâmetros UTM próprios em links que a empresa controla (perfil, feed, anúncios).

---

## (c) O que um banco brasileiro pode fazer hoje, dentro das regras

**OpenAI**
- Pode: liberar OAI-SearchBot e conferir CDN e WAF; não bloquear o navegador em nuvem nas páginas públicas; pedir a reivindicação do perfil no Business Hub (a elegibilidade depende de setor e local, e a OpenAI pode adiar categorias; não há garantia de que banco seja aceito); publicar plugin de consulta ou informação, sem movimentar dinheiro; anunciar ferramentas e educação financeira sem oferta de produto.
- Não disponível ou vetado: anúncio de produto financeiro fora dos EUA ("currently prohibited unless approved by OpenAI"), embora o Ads Manager exista no Brasil; feed de produtos e recursos de compra (EUA, e só bens físicos); plugin que execute transferência ou investimento, ou que venda serviço; Business Agent que dê aconselhamento que exija licença ou peça credenciais financeiras.

**Anthropic**
- Pode: manter ClaudeBot, Claude-User, Claude-SearchBot e Claude-Agent liberados conforme a política de dados do banco; cuidar da indexação nos buscadores comuns, de onde vêm os resultados; publicar conector MCP de consulta; acompanhar os robôs nos logs.
- Não disponível: anúncios (não existem); painel, envio de site ou feed; conector que mova dinheiro, salvo autorização escrita.

**Google**
- Pode: tudo o que é SEO, com atenção redobrada a precisão, autoria e atualização, porque finanças é tema sensível e a resposta de IA pode nem aparecer; conferir o controle de IA no Search Console (padrão: incluído); usar o relatório de IA e o Insights, já disponíveis no mundo todo; anunciar na Busca com a verificação de serviços financeiros do Brasil; pedir acesso à prévia do Connected Apps.
- Não disponível no Brasil hoje: anúncios dentro das respostas de AI Overviews e AI Mode (prometidos para o 4º trimestre de 2026, ainda fora da lista oficial); UCP e checkout por agente (EUA); Business Agent novo (EUA, e exige catálogo no Merchant Center); parâmetro de URL para tráfego de IA (só Reino Unido).

---

## (d) O que não consegui verificar

1. **utm_source=chatgpt.com** em links orgânicos do ChatGPT: o artigo que afirmava isso saiu do ar. Não há página oficial atual que confirme.
2. **noindex e exibição só de link e título no ChatGPT**: mesma situação, artigo retirado.
3. **JavaScript nos robôs da OpenAI e da Anthropic**: sem declaração oficial; a evidência independente é de dezembro de 2024.
4. **Quais buscadores parceiros** alimentam o ChatGPT e o Claude na busca de texto: as páginas falam em "search providers" e "partners" sem nomear (a Anthropic só nomeia o Bing para imagens).
5. **Se banco regulado é aceito no Business Hub e nos Business Agents** da OpenAI: a política fala em categorias adiadas, sem lista.
6. **Métricas exatas do Business Hub**: só li a descrição de marketing ("menções" e "temas de descoberta"); não entrei no painel, que exige login.
7. **Restrição de finanças nos anúncios dentro de AI Overviews**: constava num artigo antigo do Google; a página atual não repete.
8. **Chegada dos anúncios de AI Mode ao Brasil**: prometida para o 4º trimestre de 2026; a página de ajuda ainda não lista o país.
9. **Verticais aceitas no Connected Apps** do Google e se finanças é uma delas; países da prévia.
10. **Especificação atual de dados do Merchant Center** (preço, estoque, GTIN) e política para produtos financeiros no Merchant Center: não reabri hoje.
11. **Disponibilidade de AI Mode e AI Overviews em português no Brasil**: não conferi em página oficial hoje.
12. **Datas exatas** das páginas de ajuda da OpenAI (mostram só tempo relativo) e das páginas openai.com/business e chatgpt.com/merchants (sem data).
13. **Texto completo do Software Directory Terms** da Anthropic e cláusulas de penalidade: li a política, não os termos.
14. Não li a página de eligibilidade do checkout nativo do UCP além do FAQ e do guia do hub.

Arquivos brutos das páginas lidas ficaram em `raw/`.
