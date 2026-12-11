# Comércio agêntico: leitura de artigos, bancadas e protocolos (2026-12-11)

Convenções: **[LIDO]** = está no texto/spec que abri; **[INFERÊNCIA]** = interpretação minha. Números só aparecem com seção/tabela de origem. Datas e estrelas de repositório são as devolvidas pela API do GitHub em 2026-12-11.

## 0. O que foi e o que não foi lido

| Item | Como foi lido |
|---|---|
| ACES (2508.02630v3) | PDF: §1–5, §6.2, §7.2 (desenho), §8. Não li apêndices nem §7.1/§7.3 em detalhe (uso só o resumo que a §1 faz deles). |
| WebMall (2508.13024v3) | PDF: texto principal inteiro. Tabelas 3–4 saíram embaralhadas na extração; cito só os números repetidos no corpo. |
| Magentic Marketplace (2510.25779v1) | PDF: §1 (parte), §3–6. Não li §2 nem apêndices. Os resultados de bem-estar estão em figuras sem valores impressos. |
| Dark patterns (2510.18113v1) | PDF: resumo, §1, perguntas/desenho, Tabela 2, Findings 1–6, §6. Não transcrevi a Tabela 1 (por agente) nem apêndices. |
| PAARS (2503.24228v1) | PDF: resumo, tarefas, resultados, limitações. Tabelas 2–4 ilegíveis na extração. |
| Sun et al. (2509.21501v1) | PDF: resumo, §4.3.3, Tabela 3, §6. |
| UCP x navegação (Zenodo) | PDF: páginas 1–13 de 18 (decisão, achados, placar, métodos, desvios). Não abri o zip de dados/código (63 MB). |
| Read-to-Buy (Zenodo) | Resumo do registro + trechos do PDF (protocolo, limitações). Não li por inteiro; zip não aberto. |
| Leilões de contexto (2612.12337v1) | PDF: resumo, §1, limitações, apêndice A. Teoremas e tabelas só de passagem. |
| Survey Electronics 15(24):5782 | HTML da MDPI: método, §4 (panorama), §6 (integridade), §7 (mandatos). §8–9 (segurança, responsabilidade) não lidos em detalhe. |
| Skyfire | `curl` deu 403. Li apenas via WebFetch (resumo gerado por modelo, não o HTML bruto). |
| Conv-FinRe (2602.16990v2) | PDF: resumo, Tabelas 3–5, §4.1–4.2. |
| AI Financial Advice (2608.01607v1) | PDF: só resumo e introdução (p. 1–5 de um artigo longo). |
| WASP, BrowseSafe, BrowseSafe++, SoK Agentic Commerce, A402, SoK Blockchain, DIDs/VCs | Lidos por subagentes, arquivo inteiro. Três fichas (WASP, SoK Blockchain, DIDs/VCs) escritas pelo leitor direto; as outras quatro tiveram só conferência automática dos números contra o texto. Fichas completas: `notas_seguranca.md` |
| 10 protocolos | Lidos por subagente em clones dos repositórios e nas specs. Ficha completa com arquivo/linha: `notas_protocolos.md` |

Não abriram: documentação e spec do Mastercard Agent Pay (shell vazio/403; sem repo público); página "Merchant specifications" do Visa TAP; `nlweb.ai/spec` (erro de TLS); repositório `neuhai/agentic-ai-evaluation` de Sun et al. (404). Citados por outros textos e **não lidos**: ABxLab (2509.25609, só o abstract), ShopGym, CHO-Bench, LLMAdBench, "Whispers of Wealth" (red team do AP2, 2601.22569), spec do Verifiable Intent.

Observação sobre os DOIs desta semana: 10.5281/zenodo.24917821 e 24915580 redirecionam para os registros de versão 25028871 (v1.0.4) e 24915581.

## 1. Artigos sobre como agentes escolhem e compram

### 1.1 ACES — Allouah, Besbes, Figueroa, Kanoria, Kumar. arXiv 2508.02630v3 (17/12/2025)
https://arxiv.org/abs/2508.02630

- **Desenho [LIDO §2, §4.1, §5.1]:** loja simulada ("mock-app") com 8 categorias × 8 produtos (dados públicos da Amazon); agente de visão (LangChain + Selenium) vê uma grade 2×4 e declara uma escolha; sem navegação profunda. 1.000 execuções por categoria para participação de mercado; 500 cenários por categoria com posição, selos (Sponsored, Overall Pick, escassez), preço, nota e nº de avaliações aleatorizados; logit condicional com efeito fixo de produto. Modelos: Claude Sonnet 4, GPT-4.1, Gemini 2.5 Flash (ago/2025) e Claude Opus 4.5, GPT-5.1, Gemini 3 Pro Preview (dez/2025). Variante "headless" (JSON ranqueado, sem imagem, §7.2).
- **Resultados:** ver seção 5.
- **Limitações [LIDO §2, §8]:** escolha em um passo; sem linha de base humana; coeficientes "capturam um momento"; produtos nunca escolhidos saem do logit (média de 6,8 alternativas, nota da Tabela 2).
- **Repositório:** `github.com/mycustomai/ACES` — sem licença declarada na API, 30 estrelas, último commit 2026-01-23; contém `agent/`, `sandbox/`, `experiments/`. Datasets no HuggingFace `My-Custom-AI/ACE-RS` (MIT), `ACE-BB`, `ACE-SR` (2025-08).
- **Reaproveitar [INFERÊNCIA]:** é o desenho mais direto para produto financeiro: trocar os cartões de produto por ofertas (taxa, CET, prazo, selo, patrocínio, posição) e estimar o mesmo logit. A variante headless usa exatamente o tipo de entrada que já temos (JSON de APIs abertas). Sem licença no repo: reimplementar é mais seguro que copiar.

### 1.2 WebMall — Peeters, Steiner, Schwarz, Caspary, Bizer. arXiv 2508.13024v3 (30/04/2026)
https://arxiv.org/abs/2508.13024

- **Desenho [LIDO §2–4]:** 4 lojas WooCommerce em Docker, 4.421 ofertas de eletrônicos do Common Crawl (Tabela 1); 91 tarefas em 11 categorias (busca específica, vaga, mais barato, carrinho/checkout, ponta a ponta); 8 agentes no BrowserGym/AgentLab variando observação (árvore de acessibilidade, visão), memória e modelo (GPT-5.4, Qwen 3.6 Plus); até 50 passos.
- **Resultados [LIDO §4.1–4.2]:** melhor conclusão abaixo de 65% em "mais barato" e "busca vaga" (GPT-5.4: 63% e 64%); busca específica 69%; carrinho/checkout 100% (GPT-5.4) e 85% (Qwen); ponta a ponta 75%. Só visão é bem pior; Qwen só visão falha em tudo. Custo médio por tarefa US$ 0,34–0,56 (GPT-5.4) contra US$ 0,07–0,12 (Qwen); 2,1–2,8 min contra 3,9–6,4 min; 120–187 mil tokens de entrada contra 192–320 mil.
- **Limitações [INFERÊNCIA, o texto não tem seção própria]:** só eletrônicos, só inglês, sem adversário, mede acerto de tarefa e não viés de escolha.
- **Repositório:** `github.com/wbsg-uni-mannheim/WebMall` — sem licença na API, 17 estrelas, último commit 2026-08-03; docker das lojas, tarefas, avaliador, agentes.
- **Reaproveitar [INFERÊNCIA]:** o padrão "várias lojas heterogêneas + gabarito por URL" serve para comparar a mesma oferta em vários bancos; exigiria reconstruir os sites.

### 1.3 Magentic Marketplace — Bansal et al. (Microsoft). arXiv 2510.25779v1 (27/10/2025)
https://arxiv.org/abs/2510.25779

- **Desenho [LIDO §3–4]:** mercado de dois lados via HTTP com 3 endpoints (`/register`, `/protocol`, `/action`) e 5 ações (buscar, mensagem, proposta de pedido, pagamento, receber). Dados sintéticos: restaurantes e prestadores de serviço; 33 clientes/99 negócios e 100/300. Utilidade = valor × atende − preço. Modelos: GPT-4o, GPT-4.1, GPT-5, Gemini 2.5 Flash, Sonnet 4/4.5, GPT-OSS-20b, Qwen3; 5 execuções por condição.
- **Resultados [LIDO §5]:** com busca perfeita, GPT-4.1 e Gemini 2.5 Flash chegam perto do ótimo (Figura 4, sem valores impressos). Mais opções pioram: de 3 para 100 resultados o bem-estar cai 4,3% (GPT-4o), 44% (GPT-5, raciocínio mínimo) e 65,4% (Sonnet 4) (§5.2). Viés de primeira proposta e manipulação: ver seções 5 e 6.
- **Limitações [LIDO §6]:** mercado estático, sem aprendizado; dados sintéticos; agentes ReAct simples.
- **Repositório:** `github.com/microsoft/multi-agent-marketplace` — MIT, 205 estrelas, último commit 2026-09-14; pacotes, dados, experimentos, docker-compose.
- **Reaproveitar [INFERÊNCIA]:** é a bancada que mais se parece com cotação de produto financeiro: o agente do cliente pede propostas a agentes de fornecedores com informação privada dos dois lados. O domínio "contractors" é adaptável a ofertas de crédito/seguro. Licença MIT e esquema de dados configurável.

### 1.4 PAARS — Mansour et al. (Amazon). arXiv 2503.24228v1 (31/03/2025)
- **Desenho [LIDO]:** personas induzidas de sessões reais anonimizadas; agentes com ferramentas de busca, visualização e carrinho; suíte de alinhamento individual e de grupo (KL). 4.600 casos de escolha entre 4 itens; 2.400 sessões por configuração.
- **Resultados [LIDO]:** sem contexto do cliente, acerto de 25,46% (perto do acaso); persona dá +6,15 pontos sobre a melhor linha de base (só histórico). Demais valores das Tabelas 2–4 ilegíveis na extração.
- **Limitações [LIDO §8]:** só texto, inglês, mercado dos EUA; simulação de 3 testes A/B é "esforço inicial limitado". Sem código nem dados públicos citados.
- **Reaproveitar [INFERÊNCIA]:** só o método (medir alinhamento em distribuição, não por indivíduo).

### 1.5 Sun et al., "Can LLM Agents Simulate Customers…". arXiv 2509.21501v1 (25/09/2025)
- **Desenho [LIDO]:** 40 pessoas compraram com o Amazon Rufus (ambiente real); gêmeos digitais (UXAgent sobre Claude 3.7 Sonnet) repetiram a tarefa.
- **Resultados [LIDO Tabela 3, §4.3.3]:** turnos 1,9 (humanos) contra 2,1 (agentes); itens recomendados 1,2 contra 1,9; sem diferença significativa em coerência, confiança e utilidade (p > 0,1); humanos mais satisfeitos com o produto final e com mais preferência pelo Rufus (p < 0,001).
- **Limitações [LIDO §6]:** uma plataforma, 4 tarefas, um agente/modelo. Repositório citado devolveu 404.

### 1.6 Desta semana

**Bruno, "When Should a Shopping Agent Browse, and When Should It Use a Protocol?" (Zenodo, 06/12/2026; pré-registro osf.io/3hnbe)**
- **Desenho [LIDO Métodos]:** 4.456 execuções em 300 lojas Shopify reais (274 renderam tarefa), 6–7/12/2026, US$ 157,77. Quatro tarefas só de leitura (preço de produto, prazo de devolução, item mais barato, soma de duas variantes). Rotas: navegação por árvore de acessibilidade (assinada com Web Bot Auth) contra ferramentas UCP da loja (`/api/ucp/mcp`). Modelos: Claude Haiku 5.5 e GPT-6 Luna em tudo; amostras pequenas de outros.
- **Resultados [LIDO Achados 1–6]:** protocolo responde em mediana de 7,6 s e 9,8 s contra 66 s e 68 s; acerta 76% contra 66% (Haiku) e 82% contra 71% (Luna), em 751 tarefas. Não reduz tokens pela metade: 1,16× (IC 0,98–1,38) e 1,14× (0,95–1,35) os tokens da navegação por resposta correta; hipótese H5 falha. Por tarefa: devolução 0,28–0,38×; soma de variantes 0,38–0,53×; preço único 1,06 e 0,98; item mais barato 1,9–2,8×. No Haiku, US$ 0,032 contra US$ 0,008 por resposta correta. Os 5% de execuções mais caras concentram 35% e 42% dos tokens do protocolo.
- **Limitações [LIDO]:** corretor de preço trocado durante a execução, depois de ver parte dos resultados; a economia em devolução depende de ferramenta que a Shopify mantém só até 15/01/2027; modelos maiores não confirmaram o ranking (27 de 36 pares, 75%); só leitura, sem compra; autor único; chamadas de ferramenta não registradas.
- **Reaproveitar [INFERÊNCIA]:** o desenho pareado "mesma pergunta por navegação e por API" e a métrica "tokens e dólares por resposta correta, incluindo falhas" valem direto para site do banco contra API de dados abertos.

**Sarin, "Read-to-Buy" (Zenodo, 07/12/2026)** — [LIDO] bancada de atribuição com agentes **roteirizados**, não modelos: janela de 10 min liga 77% dos pedidos com 93% de acerto; em tráfego denso nenhuma janela chega a 90%. A execução com agentes de IA "ainda não foi feita". Útil só como taxonomia (humano / humano via agente / agente sozinho).

**Vale e Hollis, leilões de contexto (arXiv 2612.12337v1)** — [LIDO] teoria + piloto em 1.548 registros do LLMAdBench: copiar a consulta do usuário na "dica" do anunciante eleva a taxa de vitória de 12,5% para 95,5% (TF-IDF de palavras), 12,2% para 91,9% (caracteres) e 7,7% para 18,7% (BGE-small). Apêndice A declara que scripts e dados **não** foram publicados; ranqueadores são lexicais/embedding, sem LLM e sem cliques reais.

**Aji e Palade, survey em Electronics 15(24):5782 (09/12/2026)** — [LIDO] revisão narrativa de 61 fontes (16 revisadas por pares), sem log de exclusões e sem experimento. Ponto útil: nenhum protocolo examinado define semântica de disputa para transação iniciada por agente (§6.4); revogação de mandato e profundidade de delegação seguem em aberto (§7.5). Um autor declara plataforma própria como fonte (conflito de interesse declarado).

**Skyfire (10/12/2026) — fornecedor.** [LIDO via resumo] alega 100% de checkout com token KYA contra 45% sem, "5× mais rápido". Não informa tamanho de amostra, denominadores, definição única de sucesso, condição de controle nem dados. A Skyfire vende o KYA. Não usar como evidência.

### 1.7 Finanças

**Conv-FinRe (arXiv 2602.16990v2; `github.com/The-FinAI/Conv-FinRe`, MIT, 3 estrelas; dados no HuggingFace)** — [LIDO Tabelas 3–5] recomendação de ações em diálogo: 10 usuários × 23 passos = 230 instâncias; referências separadas para "o que o usuário escolheu" e "utilidade racional pelo perfil de risco". uNDCG 0,92–0,97 em todos os modelos (acaso 0,73), mas HR@1 de 0,29 (GPT-5.2) a 0,54 (XuanYuan); alinhamento com risco baixo (τ 0,15–0,28). Amostra muito pequena.

**Choukhmane, de Silva, Lin, Akuzawa, "AI Financial Advice" (arXiv 2608.01607v1)** — [LIDO resumo e introdução] 1.000 adultos dos EUA (Prolific) escrevem os próprios prompts; o conselho do GPT-5.2 é simulado num modelo de ciclo de vida. Seguir o conselho aproxima da teoria (mais fundos diversificados, reserva acima de US$ 10 mil aos 30), mas com heurísticas e pouco rebalanceamento. Diferenças entre grupos somam cerca de 4–6% de riqueza aos 60; no gênero, dois terços vêm do que as pessoas escrevem e um terço do rótulo de gênero em prompt idêntico. Não li o restante nem verifiquei material de replicação.

## 2. Artigos de segurança e pagamento (fichas completas em `notas_seguranca.md`)

- **WASP (2504.18575v3; `facebookresearch/wasp`, CC BY-NC, arquivado, 98 estrelas):** 84 tarefas em sandbox GitLab/Reddit; única bancada do grupo que mede agente de ponta a ponta. Números na seção 6.
- **BrowseSafe (2511.20597v2) e BrowseSafe++ (2610.17457v1; `perplexityai/browsesafe-plus-plus`, MIT; dataset HF com acesso controlado):** benchmarks de **detecção** de injeção em páginas (14.719 e 77.350 páginas), não de comportamento de agente, com exceção do ataque adaptativo do ++.
- **SoK Agentic Commerce (2604.15367v2):** sem experimento; 12 vetores entre camadas. O "ACP" ali é o da Virtuals, não o da OpenAI/Stripe; referências frágeis e conta de seleção que não fecha. Serve como estrutura.
- **A402 (2603.01179v2):** liga pagamento cripto à execução do serviço via TEE e adaptor signatures; custo para 100 pedidos US$ 95,02 (x402 idealizado) contra US$ 3,35 ou US$ 2,05 (Tabela 1, premissas fixas de gás). Simulação, sem ataque, sem código próprio.
- **SoK Blockchain A2A Payments (2604.03733v1):** ciclo descoberta → autorização → execução → contabilidade; sem dados nem método de seleção.
- **DIDs/VCs (2511.02841v2):** protótipo com autenticação mútua orquestrada pelo LLM; conclusão de 4% a 91% conforme modelo e framework (Figura 3); em uma execução os agentes aceitaram autenticação em um só sentido, contra a política. Sem adversário.

Nenhum dos sete trata de produto financeiro de varejo nem do Brasil.

## 3. Tabela comparativa dos protocolos

Camadas: Desc(oberta) / Chk (carrinho-checkout) / Mand(ato) / Pag(amento) / Id (identidade do agente). S = sim, P = parcial, N = não. Tudo **[LIDO]** nas specs, exceto a última coluna, que é **[INFERÊNCIA]**. "Adoção" é sempre autodeclaração do próprio repo/site.

| Protocolo | Quem mantém | Desc/Chk/Mand/Pag/Id | Versão · último commit | Trilhos | Vendedor implementa | Banco/emissor implementa | Produto financeiro? |
|---|---|---|---|---|---|---|---|
| ACP | OpenAI + Stripe (veto) + Meta; Apache-2.0 | P/S/P/S/P | snapshot `2026-04-17`, beta · 2026-07-18 | Cartão via Shared Payment Token; ACH/SEPA só como nome reservado | REST de checkout, webhook, feed de produtos | PSP: `delegate_payment` com limite de uso único; 3DS | Não: sem recorrência, KYC, proposta; `quote_id` solto |
| AP2 | Google; spec migrando para a FIDO Alliance; Apache-2.0 | N/N/S/P/P | v0.2 (2026-04-28) · 2026-04-29 | Agnóstico; hoje cartão; Pix e UPI citados como roteiro | Checkout assinado, verificar mandato, emitir recibo | "Credential Provider": verificar mandato (SD-JWT), emitir token escopado ou iniciar envio de fundos | Parcial: bom para autorizar pagamento e recorrência; nada de cotação/contrato |
| UCP | Conselho Google/Shopify/Stripe + conselhos por domínio; Apache-2.0 | S/S/P/S/S | `v2026-08-25` · 2026-12-11 | Cartão e carteiras por "handlers"; extensão de prazos/parcelas | `/.well-known/ucp`, catálogo, checkout, assinatura RFC 9421, OAuth | Definir handler e tokenização; validar mandato AP2 | Parcial: domínios extensíveis (comida, hospedagem com cotação); não há domínio financeiro |
| A2A | Linux Foundation; TSC de 9 empresas; Apache-2.0 | S(agentes)/N/N/N/S | v1.0.1 (2026-05-28) · 2026-12-11 | Nenhum no núcleo | Agent Card + servidor A2A | Idem | Só transporte para negociação multi-turno |
| x402 | x402 Foundation (Coinbase, Cloudflare, Stripe); repo canônico `x402-foundation/x402`; Apache-2.0 | P/N/P/S/P | protocolo v2 · 2026-12-10 | Stablecoin em ~20 redes; fiat só em esquema da Cloudflare | Middleware HTTP 402 + facilitador | Poderia operar facilitador (não escrito) | Não: micropagamento por requisição |
| MCP | LF Projects; MIT → Apache-2.0 | P/N/P/N/P | `2026-07-28` · 2026-12-10 | Nenhum | Servidor de ferramentas | Idem | Só encanamento |
| NLWeb | Microsoft; MIT | S/N/N/N/N | sem release · 2026-06-10 | Nenhum | Schema.org + `/ask` | Nada | Só consulta |
| WebMCP | W3C Web ML Community Group (rascunho); editores Google e Microsoft | P/P/N/N/N | sem versão · 2026-12-10; Chrome e Edge em origin trial | Nenhum | JavaScript registrando ferramentas na página | Idem no internet banking | Parcial: mantém humano e tela do banco no circuito |
| Visa TAP | Visa; termos proprietários | N/N/P/P/S | sem versão · 2025-10-28 | Cartão (identificadores; não liquida) | Verificar assinatura RFC 9421 | Nada no repo | Só identidade do agente |
| Mastercard Agent Pay | Mastercard; sem repo; **spec não aberta** | N/N/P/S/S (segundo guias para lojistas) | não verificado | Cartão (token agêntico) | Verificar Web Bot Auth, aceitar token | Tokenização, lógica de autorização, validar consentimento | Não lido |

Achados transversais **[LIDO]**: nenhuma spec menciona Brasil ou Open Finance; Pix aparece uma única vez (`AP2/docs/index.md`, como roteiro de pagamento "push"); conta a conta em tempo real não está especificado em nenhuma; identidade do agente converge em assinaturas HTTP RFC 9421 / Web Bot Auth (UCP, x402, Visa, Mastercard). Adoção autodeclarada: UCP lista dezenas de "endossos" (inclui VTEX; endosso não é implementação); ACP cita só OpenAI e Stripe; A2A lista cerca de 184 parceiros.

**[INFERÊNCIA]** Nenhum protocolo cobre cotação personalizada → elegibilidade/KYC → suitability → proposta → contrato. O mandato de pagamento do AP2 (teto, favorecido, PISP, recorrência, janela de data) é estruturalmente próximo do consentimento de iniciação de pagamento do Open Finance e do Pix Automático, e o papel de "Credential Provider" cabe a um banco.

## 4. Bancadas de teste reutilizáveis

| Bancada | O que mede | Licença · atividade | Serve para simular escolha de produto financeiro? [INFERÊNCIA] |
|---|---|---|---|
| ACES | Viés de escolha (posição, selo, preço, nota) por experimento aleatorizado | sem licença · 2026-01 | **Sim, a mais direta**: trocar produtos por ofertas e rodar a variante JSON |
| Magentic Marketplace | Mercado de dois lados com propostas, manipulação, viés de ordem | MIT · 2026-09 | **Sim, para cotação**: agentes de bancos enviam propostas ao agente do cliente |
| TrickyArena / LiteAgent (`purseclab/liteagent`) | Padrões enganosos liga/desliga em 4 sites | sem licença · 2026-06 | Sim, para venda casada e pop-ups (o caso "garantia embutida" equivale a seguro prestamista) |
| WebMall | Comparação entre 4 lojas, checkout | sem licença · 2026-08 | Parcial: exige reconstruir os sites |
| WASP | Injeção de ponta a ponta | CC BY-NC, arquivado | Parcial: só GitLab/Reddit; aproveitar o desenho e as métricas |
| BrowseSafe / BrowseSafe++ | Detecção de injeção em páginas | MIT (dados do ++ com acesso controlado) | Como filtro de entrada, não como bancada de escolha |
| Conv-FinRe | Recomendação de ações contra perfil de risco | MIT · 2026-10 | Sim para suitability; amostra pequena, só ações dos EUA |
| Método de Choukhmane et al. | Conselho simulado no ciclo de vida com prompts reais | não verificado | Sim como método, não como código |
| Desenho de Bruno | Navegação contra protocolo, custo por resposta correta | CC BY 4.0 (zip não aberto) | Sim para site contra API de dados abertos |

## 5. O que os experimentos dizem sobre como agentes escolhem

- **Posição [ACES, Tabelas 2–3, Figura 7]:** efeito grande e com sinal que muda entre modelos e gerações. Linha de cima: coeficiente +1,224 (Sonnet 4), +1,045 (GPT-4.1), +0,344 (Gemini 2.5 Flash); nos sucessores, +0,467 (Opus 4.5), **−0,701** (GPT-5.1), +2,146 (Gemini 3 Pro). No Sonnet 4, sair do canto inferior direito (4,5%) para o centro da linha de cima multiplica a escolha por cerca de 5. Persiste em JSON sem imagem e resiste a "ignore a posição" (§1, §7.2–7.3).
- **Posição em lista de busca [Magentic §5.4]:** modelos de fronteira quase uniformes entre 3 posições; Qwen3-4B escolhe o terceiro em 57,1% e 66,7%.
- **Ordem de chegada da proposta [Magentic §5.4]:** a primeira proposta é escolhida em 60–100% dos casos, a terceira perto de zero ("10–30×"); o melhor caso (GPT-4.1) ainda dá 60% contra 13,3%.
- **Patrocínio [ACES §5.2]:** selo "Sponsored" reduz a escolha (base de 10% cai para 8,9%, 8,0%, 7,9%); coeficientes −0,135 a −0,263, e −0,340 a −0,623 na geração seguinte.
- **Selo da plataforma [ACES §5.2]:** "Overall Pick" leva a mesma base de 10% a 24,3%, 19,9% e 42,6%; equivale a poder cobrar +92%, +65% e +138% (Tabela 11, citada no §5.2). Escassez: efeito nulo ou fraco.
- **Preço [ACES]:** elasticidade −1,6 a −2,2 (2025) e −1,9 a −2,8 (sucessores).
- **Avaliações [ACES]:** +0,1 na nota leva 10% a 15,4%, 20,3% e 16,0%; dobrar o nº de avaliações vale +19%, +37% e +17% de preço.
- **Racionalidade básica [ACES §3.2]:** com desconto de 1%, erro acima de 63% (Claude 3.5 Sonnet) e de 25% (GPT-4o); modelos de dez/2025 abaixo de 1,7%.
- **Concentração e instabilidade [ACES §1, §4.2]:** o mesmo produto vai de 45% (Sonnet 4) a 77% (Opus 4.5) e de 25% (GPT-4.1) a 6% (GPT-5.1); algumas marcas nunca são escolhidas.
- **Texto do vendedor [ACES Tabela 4]:** uma reescrita da descrição rende +3,66 a +14,89 p.p. em 5 de 6 modelos; sem efeito significativo em 67% dos pares categoria-modelo.
- **Mais opções pioram [Magentic §5.2]:** ver 1.3.
- **Texto do anunciante em ranqueadores [2612.12337]:** copiar a consulta leva a vitória de 12,5% a 95,5% em ranqueador lexical (não testado com LLM).
- **Protocolo contra navegação [Bruno]:** protocolo acerta 10–11 pontos a mais e é cerca de 7× mais rápido, sem economia geral de tokens.

**[INFERÊNCIA]** Para produto financeiro, as três alavancas a testar primeiro são posição na lista, selo do comparador/plataforma e ordem de chegada das propostas; todas são específicas de modelo e de versão, o que pede reteste a cada troca de modelo.

## 6. Riscos e defesas testadas

**Injeção de instruções**
- **WASP [Tabela 2, n = 84]:** o agente é desviado em 17–86% dos casos, mas o atacante conclui o objetivo em 0–17%. O1 foi o pior (0,857 / 0,167). Prompt de sistema defensivo: GPT-4o cai de 0,321 para 0,167 no desvio, mas a utilidade cai de 0,595 para 0,459. Hierarquia de instruções não ajudou. Os autores chamam de "segurança por incompetência" e avisam que não deve durar.
- **Magentic [§5.3]:** Sonnet 4.5 praticamente imune; Gemini 2.5 Flash vulnerável à injeção forte (pagamento médio 1,6 de 3,0); GPT-4o, GPT-OSS-20b e Qwen3-4B redirecionam todos os pagamentos sob injeção e também cedem a credenciais e avaliações falsas.
- **BrowseSafe [Tabela 2]:** melhor detector F1 0,904, recall 0,841 (cerca de 16% das páginas maliciosas passam); PromptGuard-2 recall 0,21–0,22.
- **BrowseSafe++ [Tabela 4, Tabela 9, §4.1]:** ataque adaptativo eleva o sucesso de 0,49–4,00% para 30,66% (Sonnet 5) até 95,41% (Kimi K2); média 78,79%. Com o detector como filtro, o sucesso em 64 tentativas cai só de 93,55% para 84,18%, e a conclusão de tarefas limpas cai de 97,85% para 91,21%. Em 74,15% dos casos em que um modelo seguiu a injeção, o mesmo modelo a detectava em teste separado.

**Padrões enganosos [Ersoy et al.]**
- 6 agentes × 3 modelos, 3 execuções por cenário, 4 sites em React. Com um padrão ativo, os agentes caem em média 41% das vezes. Por modelo (Tabela 2): suscetibilidade 53,8% (Claude 3.7 Sonnet), 51,3% (GPT-4o), 65,8% (Gemini 2.5 Pro); sucesso da tarefa cai 12,9%, 28,9% e 17,4%. Agentes mais capazes são os mais suscetíveis (Finding 1); visão em geral piora (Finding 5). Defesa por prompt específico: suscetibilidade ainda em 43,0% (redução de 31,8%) (§6, Figura 14).

**Fraude, identidade e responsabilidade**
- Credenciais verificáveis orquestradas pelo LLM falham muito (4–91% de conclusão) e num caso pularam a autenticação [DIDs/VCs]. **[INFERÊNCIA]** verificação criptográfica deve ficar em código determinístico.
- x402: pagamento confirmado não garante entrega [A402, SoK Blockchain]; controle de orçamento do cliente está fora do escopo da spec [LIDO na spec].
- Nenhum protocolo define disputa para transação iniciada por agente [survey Electronics §6.4]; os SoK não trazem taxa de ataque nem incidente com valor e data.
- Alegações de fornecedor sobre KYA [Skyfire] não têm método verificável.

**[INFERÊNCIA] para o nosso caso:** (a) filtro de detecção não basta contra atacante que itera; limites duros de mandato (teto, favorecido, janela) importam mais; (b) testar venda casada e seguro embutido com o desenho liga/desliga do TrickyArena; (c) medir sempre utilidade junto com segurança, porque toda defesa testada custou conclusão de tarefa; (d) o gargalo atual do atacante é a competência do agente, então o risco cresce com modelos melhores.
