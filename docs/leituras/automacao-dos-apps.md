# Medir o comportamento real dos apps (ChatGPT, Claude, Gemini): opções, regras e recomendação

Pesquisa feita em 11/12/2026, só com leitura de páginas públicas. Nenhuma automação foi executada contra nenhum serviço e nenhum repositório foi alterado.

Convenção usada no texto:

- **[V]** verificado hoje na fonte primária (página do próprio fornecedor ou repositório).
- **[S]** só fonte secundária (blog, imprensa, fornecedor com interesse comercial); tratar como indício.
- **[I]** inferência minha a partir dos fatos.
- **[N]** não consegui verificar.

Ressalva de método: as páginas foram lidas por uma ferramenta que resume o conteúdo. Os trechos entre aspas vieram dessa leitura e conferem com o sentido das cláusulas, mas quem for decidir com base nelas deve abrir o link e reler a cláusula inteira.

## Conclusão em uma página

1. **Os três termos de consumo restringem o acesso automatizado ao app.** OpenAI proíbe "extrair dados ou Output de forma automática ou programática"; Anthropic proíbe acessar por "meios automatizados ou não humanos, seja por bot, script ou outro", salvo por chave de API; Google proíbe meios automatizados em desacordo com o robots.txt, e o robots.txt do Gemini bloqueia `/app/` e `/chat/`. "Computer use" não muda isso: continua sendo acesso não humano. Nenhum dos três termos abre exceção para "agente do próprio usuário na conta dele".
2. **O mercado faz mesmo assim, mas não para o Claude.** Profound, Peec, Otterly, Ahrefs e Scrunch declaram coletar pela interface do ChatGPT e do Gemini com automação de navegador. Para o Claude, todos os que divulgam o método usam a API (Otterly, Peec, e os projetos abertos Elmo e SpotlightsAI). Não achei ninguém que declare raspar o claude.ai.
3. **A diferença API × app é real e maior nas fontes do que nas marcas.** Os estudos publicados (todos de fornecedores interessados, amostras e configurações desiguais) convergem: a API tende a citar marcas parecidas, mas fontes muito diferentes; respostas da API do ChatGPT são mais longas e citam menos links.
4. **Dentro das regras hoje**: calibrar a API (localização, modelo, repetições), rodar um painel humano pequeno nos apps com exportação oficial e capturas manuais, e usar os dados oficiais que existem (Search Console para IA generativa do Google; painel de marcas do ChatGPT ainda não lançado).
5. **Exige decisão do dono**: comprar a coleta de um fornecedor que raspa a interface, ou automatizar contas próprias. As duas contrariam a letra dos termos da OpenAI; a segunda contraria também os da Anthropic e os do Google.

## 1. Opções técnicas

### 1.1 Computer use e agentes de navegador dos fornecedores

| Opção | Estado em dez/2026 | Como funciona | Servidor Linux sem tela | Custo |
|---|---|---|---|---|
| **Anthropic computer use (API)** | [V] Estável. Versão atual `computer_toolset_20260801` (17 ferramentas, sem cabeçalho beta) em Fable/Mythos 5.x, Opus 5/5.5, Sonnet 5/5.5, Haiku 5.5; versões antigas `computer_20251124` para modelos 4.x. Existe também `browser_toolset_20260801`. | Laço: o modelo pede ações (captura, clique, digitação), o seu código executa e devolve a captura. | [V] Sim: a implementação de referência roda em Docker com Xvfb. | [V] Só tokens. Toolset soma ~4.500 tokens de entrada por requisição; cada captura ~1.000–1.800 tokens. Sonnet 5.5 US$ 2/10, Opus 5.5 US$ 4/20, Fable 5.2 US$ 8/40 por milhão. |
| **OpenAI computer use (Responses API)** | [V] Ferramenta `computer`; a documentação traz seção de migração a partir do `computer-use-preview`. Exemplos usam `gpt-6.2-sol`, `gpt-6-astra`, `gpt-6.3-astra`. Não rotula GA ou prévia. | Mesmo laço (`computer_call` → `computer_call_output` com captura). Ambientes: Playwright local, PyAutoGUI, ou hospedados (Browserbase, Browser Use, Daytona, E2B). | [V] Sim, com Playwright local. | [V] Só tokens; capturas contam como imagem. gpt-6.2-sol US$ 2/10, gpt-6.1-terra US$ 1/5 por milhão. |
| **Gemini computer use (API)** | [V] Ferramenta `computer_use` em Gemini 4 (Carbon, Argon, Neon, Hydrogen), 3.8 Flash, 3.5 Flash-Lite. Ambientes navegador, Android e desktop. | Mesmo laço; coordenadas normalizadas 0–999. | [V] Sim (laço é do cliente). | [V] Tokens do modelo, sem taxa própria. 3.8 Flash US$ 0,75/3,75 até 31/12/2026 e US$ 1,50/7,50 a partir de 01/01/2027. |
| **Claude in Chrome** | [V] Disponível geral desde 26/08/2026 em todos os planos pagos. Permite agendar atalhos (diário, semanal etc.). | Extensão que controla o Chrome do usuário com as sessões dele. | [V] Exige Google Chrome; não funciona em outros navegadores Chromium. [N] Linux sem tela não é mencionado. | Incluído no plano. |
| **Operator / ChatGPT agent / Atlas** | [V] A página de ajuda do ChatGPT agent diz que ele "não está mais disponível" e aponta para o ChatGPT Work com navegador em nuvem. [S] Operator encerrado em 31/08/2025; Atlas descontinuado em 09/08/2026. | Navegador em máquina da OpenAI; pausa para login. | Não se aplica (roda na nuvem deles). | [N] Limites e preço do Work. |
| **Project Mariner** | [S] Encerrado em 04/05/2026; tecnologia incorporada ao Gemini Agent e ao "auto browse" do Chrome (este só nos EUA, assinantes Pro/Ultra). | — | Não. | [N] |

Observações:

- [V] A própria documentação do Gemini instrui o modelo a nunca tentar resolver ou contornar CAPTCHAs, e a da Anthropic recomenda confirmação humana para aceitar termos de serviço. Ou seja: o agente para no desafio. Isso é coerente com o limite que vocês definiram.
- [I] Agentes de consumo (Claude in Chrome, ChatGPT Work, Gemini Agent) não servem para bancada em servidor: dependem de um Chrome de desktop ou rodam na nuvem do fornecedor, e não dão saída estruturada. E usar o agente de um fornecedor para operar o app de outro não resolve a questão dos termos do app operado.
- **Captura de evidência com computer use** [I]: o laço já produz uma captura por passo; salve todas. Para texto e fontes, não dependa da leitura da tela pelo modelo: leia o DOM pelo Playwright que executa as ações (texto da resposta, `href` dos links citados, painel de fontes) e guarde o HTML e um PDF da página. A resposta transcrita pelo modelo pode conter erros de leitura.

### 1.2 Código aberto (dados do GitHub consultados hoje) [V]

| Projeto | Estrelas | Último push | Licença | Nota |
|---|---|---|---|---|
| browser-use/browser-use | 123 mil | 11/12/2026 | MIT | A descrição atual do repositório é "Stealth browser infrastructure for AI agents… bot walls". O posicionamento em furar barreiras anti-robô está fora do que vocês aceitam. |
| microsoft/playwright-mcp | 40,9 mil | 10/12/2026 | Apache-2.0 | Servidor MCP que expõe o Playwright a um agente (árvore de acessibilidade, não pixels). |
| browserbase/stagehand | 26,3 mil | 11/12/2026 | MIT | SDK de extração e ação sobre Playwright. |
| Skyvern-AI/skyvern | 23,7 mil | 11/12/2026 | AGPL-3.0 | Fluxos de navegador com visão. |
| trycua/cua | 35,5 mil | 11/12/2026 | MIT | Sandboxes e drivers para computer use. |
| simular-ai/Agent-S | 13,2 mil | 11/12/2026 | Apache-2.0 | Agente de computer use. |
| anthropics/claude-quickstarts | 22,4 mil | 10/12/2026 | MIT | Contém o `computer-use-demo` (Docker + Xvfb). |
| openai/openai-cua-sample-app | 1,9 mil | 19/10/2026 | MIT | Exemplo oficial do laço. |
| google-gemini/computer-use-preview | 3,3 mil | 28/07/2026 | Apache-2.0 | Exemplo oficial. |
| bytedance/UI-TARS e UI-TARS-desktop | 11,7 mil / 39,6 mil | jan e out/2026 | Apache-2.0 | **Ambos arquivados.** |

[I] Custo por tarefa (uma pergunta, uma resposta com busca, abrir painel de fontes): 10 a 25 passos. Sem cache, o contexto reenviado soma algo como 200 a 500 mil tokens de entrada; com cache de prompt, uma fração disso. Ordem de grandeza: US$ 0,20 a 1,00 por tarefa em modelo da faixa de US$ 2/10 (Sonnet 5.5, gpt-6.2-sol), metade ou menos no Gemini 3.8 Flash, o dobro no Opus 5.5. É estimativa; meça com 5 tarefas antes de orçar.

### 1.3 Playwright com perfil persistente, desktop e mobile

- [I] **Playwright com `launchPersistentContext`** e login feito uma vez por humano é a rota mais barata e mais reprodutível: custo marginal quase zero, captura de DOM, HAR, PDF e captura de página inteira. É frágil a mudanças de interface e é exatamente o que os termos da OpenAI e da Anthropic descrevem como proibido (seção 2).
- [N] **Apps de desktop e mobile (emulador Android, Appium)**: não pesquisei a fundo hoje. O Appium segue ativo (22,3 mil estrelas, push em 11/12/2026) [V], e o Gemini computer use tem ambiente Android [V]. O que é plausível mas não verifiquei: que os apps móveis mostrem interface de compras e anúncios diferente da web, e que verificações de integridade do aparelho barrem emuladores. Os mesmos termos valem para o app.

### 1.4 Repositórios que já fazem isso para os três apps

**Wrappers não oficiais (engenharia reversa da API interna, com cookie de sessão)** [V nos metadados]:

| Repositório | Estado |
|---|---|
| acheong08/ChatGPT | Arquivado desde 2023. |
| lanqian528/chat2api | Sem push desde 05/2025. |
| xtekky/gpt4free | Ativo (67 mil estrelas), GPL-3.0. |
| HanaokaYuzu/Gemini-API | Ativo (push 11/2026), AGPL-3.0; usa cookies do app web. |
| dsdanielpark/Bard-API | Arquivado desde 2024. |
| st1vms/unofficial-claude-api | Parado desde 03/2026. |
| KoushikNavuluri/Claude-API | Parado desde 2024. |

[I] Riscos: quebram a cada mudança do fornecedor, exigem entregar o cookie de sessão a código de terceiros, e são o caso mais claro de violação dos três termos. Além disso, chamar o endpoint interno não reproduz a interface (anúncios, cartões de compra).

**Rastreadores de visibilidade abertos** [V nos READMEs]:

- **elmohq/elmo** (846 estrelas, push 11/12/2026, MIT): usa o provedor Cloro para raspar "os apps reais" de ChatGPT, AI Mode, AI Overviews e Gemini; Claude, Perplexity e Grok por API.
- **metaforismo/spotlightsai** (0 estrelas, push 11/2026, MIT): provedores de raspagem (cita Bright Data) para ChatGPT, Gemini, Perplexity, Copilot; Claude por API com busca.
- **danishashko/geo-aeo-tracker** (343 estrelas, push 11/2026, MIT): Bright Data; não cobre Claude.
- **AICMO/ai-cmo** (60 estrelas): parado desde 10/2025.

[I] Nenhum deles opera os apps com automação própria: terceirizam a raspagem. E nenhum cobre a interface do Claude.

**Raspagem como serviço** [S para preços]: Bright Data anuncia ~US$ 1,50 por 1.000 respostas do ChatGPT; Cloro cobra por créditos (plano de US$ 100/mês com 250 mil créditos, 5 créditos por consulta com busca, cerca de US$ 2 por 1.000).

## 2. Regras

### 2.1 O que os termos dizem

**OpenAI — Terms of Use (resto do mundo; vale para o Brasil), vigente desde 01/01/2026** [V]
<https://openai.com/policies/row-terms-of-use/>

- Não é permitido: "Automatically or programmatically extract data or Output."
- Não é permitido: "Interfere with or disrupt our Services, including circumvent any rate limits or restrictions or bypass any protective measures or safety mitigations".
- "You may not share your account credentials or make your account available to anyone else".
- Não há cláusula sobre agentes agindo pelo usuário.
- [V] O robots.txt de chatgpt.com libera páginas públicas e fecha com `Disallow: /` para o resto.

**Anthropic — Consumer Terms of Service, vigente desde 08/10/2025** [V]
<https://www.anthropic.com/legal/consumer-terms>

- Não é permitido: "To crawl, scrape, or otherwise harvest data or information from our Services other than as permitted under these Terms."
- Não é permitido: "Except when you are accessing our Services via an Anthropic API Key or where we otherwise explicitly permit it, to access the Services through automated or non-human means, whether through a bot, script, or otherwise."
- "You may not share your Account login information, Anthropic API key, or Account credentials with anyone else."

**Google — Terms of Service, vigente desde 30/07/2026; valem para o Gemini Apps junto com a política de uso proibido de IA generativa** [V]
<https://policies.google.com/terms> · <https://support.google.com/gemini/answer/13594961> · <https://policies.google.com/terms/generative-ai/use-policy>

- Lista de abusos: "using automated means to access content from any of our services in violation of the machine-readable instructions".
- [V] O robots.txt de gemini.google.com proíbe `/app/` (exceto `/app/download`) e `/chat/` para todos os agentes.
- Também proíbe usar conteúdo gerado para "develop machine learning models or related AI technology".
- A política de IA generativa proíbe "circumvention of abuse protections or safety filters".

### 2.2 Leitura: proibido, permitido, ambíguo

| Situação | OpenAI | Anthropic | Google |
|---|---|---|---|
| Script (Playwright) logado extraindo respostas | **Proibido** (extração programática de Output) | **Proibido** (bot/script; raspagem) | **Proibido** [I]: meio automatizado sobre caminho vedado no robots.txt |
| Agente de computer use operando a conta do usuário | **Proibido** pela mesma cláusula [I]: a extração continua programática | **Proibido**: "non-human means… or otherwise" cobre o caso | **Ambíguo tendendo a proibido** [I]: a cláusula se ancora no robots.txt, pensado para robôs |
| APIs internas com cookie (wrappers) | Proibido | Proibido | Proibido |
| Humano digita, copia, faz captura de tela | Permitido | Permitido | Permitido |
| Exportação oficial da conta e links de compartilhamento | Permitido (recurso do produto) | Permitido | Permitido (Takeout) |
| API com chave | Permitido (termos comerciais) | Permitido, exceção expressa | Permitido |
| Compliance API em plano Enterprise | Permitido | Permitido | [N] |
| Extensão que salva a página enquanto o humano usa | **Ambíguo** [I]: o acesso é humano, a extração é programática | **Ambíguo** [I] | **Ambíguo** [I] |
| Claude in Chrome operando o claude.ai | — | **Ambíguo**: a exceção "where we otherwise explicitly permit it" poderia cobrir, mas não achei permissão expressa [N] | — |
| Comprar dados de quem raspa | Ambíguo [I]: quem viola é o fornecedor, mas você se beneficia sabendo | idem | idem |

Ponto central para a pergunta "e se for agente do próprio usuário na conta dele?": **nenhum dos três termos faz essa distinção.** A OpenAI regula o ato (extrair programaticamente), a Anthropic regula o meio (não humano). Só o texto do Google deixa margem real de interpretação.

Isto é leitura de contrato por um não advogado. Se a decisão for por (b), vale uma consulta jurídica curta.

### 2.3 Risco prático

- [S] Encerramento de conta: o fórum da OpenAI tem relatos de ondas de desativação em junho de 2026, com apelos recusados automaticamente e sem indicação da cláusula violada. São relatos de usuários; nenhum liga o bloqueio a Playwright especificamente.
- [I] Desafios anti-robô (verificações de navegador, CAPTCHA, pedido de novo login) aparecem em sessões automatizadas. A regra aqui é parar e registrar a falha, nunca resolver ou contornar.
- [I] Para a Anthropic há um risco específico de vocês: a organização depende da API e do Claude Code. Uma conta de consumo encerrada por violação pode respingar em outras contas do mesmo titular. Não verifiquei como a Anthropic trata isso.
- [I] Risco de medição: uma conta sinalizada pode passar a receber respostas degradadas ou diferentes, o que contamina o dado sem aviso.

## 3. Caminhos permitidos ou oficiais que aproximam o app

| Caminho | O que dá | Estado |
|---|---|---|
| **Localização na busca da API** | Anthropic: `user_location` com cidade, região, país (ISO) e fuso [V]. OpenAI: `user_location` com país, cidade, região e fuso [S: javadoc do SDK]. Gemini: [N]. | Disponível. |
| **Exportação de dados da conta** | ChatGPT: exportação de conta pessoal inclui `shared_conversations.json`; workspace Business não exporta [S: resumo da ajuda]. Gemini: Takeout em "Minha atividade > Gemini Apps" [V: página de ajuda existe]. Claude: [N]. | [N] se as exportações trazem as fontes citadas e os cartões de produto. Testar com uma conversa. |
| **Links de compartilhamento** | Evidência pública e datada de uma conversa. ChatGPT tem [S]. Gemini e Claude [N]. | — |
| **Compliance API** | OpenAI: plataforma de logs para ChatGPT Enterprise e Edu, com mensagens de conversa em JSONL (sistema novo desde 05/03/2026) [S: resumo da ajuda]. Anthropic: Compliance API lista e lê conversas, só para Claude Enterprise, habilitada pelo dono principal [V]. | [I] O workspace corporativo não é o app de consumo (sem anúncios, memória e compras podem diferir), mas é a única via oficial de extração programática de conversas feitas no app. |
| **Deep research na API** | Gemini: agente Deep Research pela Interactions API, em prévia (`deep-research-preview-04-2026`) [S]. OpenAI: [N] preço e modelos atuais. | Aproxima o modo de pesquisa profunda, não a conversa comum. |
| **Search Console** | Relatórios de desempenho de IA generativa (AI Overviews, AI Mode, Discover), anunciados em 03/06/2026; só impressões, por página, país e dispositivo [V: blog do Google] [S: detalhes]. | Cobre a Busca do Google, não o app Gemini. |
| **Painel de marcas do ChatGPT ("Business Hub")** | [S: Digiday, 09/11/2026] Em teste, não lançado; mostraria impressões e cliques diários, sem prompts nem comparação com concorrentes. A OpenAI não comentou. | Não disponível. Não contar com isso. |
| **Ads Manager do ChatGPT** | [S] Autoatendimento em beta desde 05/05/2026. | Dados de anúncios, não de respostas orgânicas. |
| **Programas de pesquisador** | OpenAI: até US$ 1.000 em créditos de API [S]. Anthropic: créditos de API para pesquisa de segurança e alinhamento [S]. | Dão crédito de API, não acesso ao app. Não resolvem. |
| **Doação de conversas com consentimento** | Há precedentes acadêmicos: extensão da UPenn/Northeastern que coleta páginas do ChatGPT e Gemini com aprovação ética; doação de exportações via ferramenta Port; InVivoGPT com 300 participantes [S]. Um texto de método chama a coleta por extensão de "zona cinzenta" jurídica. | Viável em pequena escala; mede perguntas reais dos usuários, não as 51 de vocês. |

## 4. Fornecedores comerciais

| Fornecedor | Como diz coletar | Preço publicado |
|---|---|---|
| **Profound** | [S: página de produto] "Captura direto do navegador", não da API; todos os prompts rodados diariamente. | [V] Só Enterprise sob consulta; planos Starter e Growth retirados em 09/2026. |
| **Peec AI** | [V: docs] "Automação de navegador" nas interfaces web; a plataforma decide modelo e busca, "refletindo a experiência de um usuário não logado". Claude só por API, no Enterprise. | [V] Starter US$ 95 (50 prompts, 3 modelos, diário), Pro US$ 245 (150), Advanced US$ 495 (350). |
| **Otterly** | [V: central de ajuda, 11/12/2026] Envia prompts "pelo site" (chatgpt.com etc.); **API para Claude, Grok, Meta e DeepSeek**. Por país. Diário. | [V] Lite € 29 (16 prompts), Standard € 189 (120 prompts, 15 mil créditos), Premium € 489. Resposta do Claude custa 3 créditos. |
| **Ahrefs Brand Radar** | [V: metodologia, 26/02/2026] "Interfaces web gratuitas e públicas"; atualização mensal, janela de 90 dias; prompts derivados de buscas reais. Não diz se logado. | [S] A partir de US$ 199/mês por índice. |
| **Semrush AI Visibility** | [V: base de conhecimento] Não diz se interface ou API. Só ChatGPT e Google AI Mode no rastreio de prompts. | [V] US$ 99/mês, 25 prompts; +50 prompts por US$ 60. |
| **Scrunch** | [V: FAQ] "Mistura de automação de navegador e APIs oficiais", sem dizer qual por plataforma. | [V] Core US$ 250/mês (15 mil respostas); Claude é adicional pago no Enterprise. |

[I] Três leituras:

- Ninguém publica tamanho de amostra por prompt, estado da conta, ou como valida. "Interface real" quase sempre quer dizer **usuário não logado**, o que deixa de fora memória e personalização, justamente parte do que vocês querem medir.
- A cobertura do Claude é por API em todos. O dado de "app do Claude" não existe no mercado.
- Nenhum dos fornecedores explica como concilia a coleta com os termos das plataformas.

## 5. Evidência sobre a diferença API × app

Todos os estudos abaixo são de empresas que vendem coleta pela interface, com uma amostra por prompt ou configuração de API não declarada. Servem para ordem de grandeza.

| Estudo | Desenho | Resultado |
|---|---|---|
| **Surfer** (dados de 04/08/2026, atualizado 02/12/2026) | 1.000 prompts, 5 produtos, 13.779 respostas, 1 amostra por prompt | ChatGPT: 13,8 marcas por resposta na API contra 7,9 no app; 863 contra 421 palavras; 3,1 fontes na API contra 12,1 no app. Sobreposição de marcas entre API e app: 15,5% a 23,8% (21,3% a 31,6% unificando grafias). Sobreposição de domínios no ChatGPT: 4,8% no texto e 12,1% no gráfico (o artigo se contradiz). Busca disparada: 88% no app, 83% na API. |
| **Peec AI / Malte Landwehr** (LinkedIn, 29/08/2026) [S: não achei o original] | 555 prompts × 47 execuções por superfície, ~52 mil conversas | Visibilidade média da marca diferiu 41%; a marca mais visível no app não ficou no top 3 da API; listas caíram de 25% para 4% das citações; respostas da API 31% mais longas. Configuração da API não divulgada. |
| **Windsor.ai** (16/09/2026) | ChatGPT, API com gpt-5-mini e busca ligada contra chats temporários no app | Prompt aberto: 5,3 ferramentas por resposta na API contra 1,1 no app; 57% das respostas do app não citaram nenhuma. Prompt direto ("melhores ferramentas para…"): 8,3 contra 4,4, diferença bem menor. Repetições do mesmo prompt coincidem só 29% (API) e 36% (app). |
| **MentionsAPI** (20/11/2026) | 6 prompts, 24 respostas | Marcas: 91% de concordância app–app, 72% app–API. Domínios citados (Jaccard): 0,64 app–app, 0,09 app–API. |
| **Cite42** (01/12/2026) [S] | 10 perguntas | Recomendação principal coincidiu em 8 de 9 pares; app citou 62 links, API 19, só 5 em comum. |

[I] O que dá para concluir:

- **Marcas**: a API é um substituto razoável quando a pergunta pede recomendação explícita, e ruim em perguntas abertas.
- **Fontes citadas**: a API não substitui o app. É onde o esforço de medir o app compensa.
- **A variação entre repetições é da mesma ordem que a diferença entre superfícies.** Sem repetições não se separa uma coisa da outra. O artigo "Don't Measure Once" (arXiv 2604.07585, 08/04/2026) defende tratar visibilidade como distribuição.
- Não achei estudo que compare API e app para **Claude** nem para **Gemini isoladamente com método declarado**, nem estudo acadêmico independente com essa comparação. [N]

## 6. Recomendação

Volume de referência: 51 perguntas × 3 apps × 3 repetições = **459 execuções** por rodada.

### (a) Dá para fazer já, dentro das regras

**A1. API calibrada (automática, continua sendo a base).**

- Passar localização na busca (Brasil, cidade, fuso) nas três APIs; fixar o modelo mais próximo do padrão de cada app; rodar com e sem instrução de sistema.
- 3 repetições por pergunta em dias diferentes; reportar faixa, não ponto.
- Custo [I]: tokens mais busca (US$ 10 por 1.000 buscas na Anthropic e na OpenAI; US$ 14 por 1.000 no Gemini após a cota gratuita). Menos de US$ 30 por rodada de 459.

**A2. Painel humano de calibração (mede o app de verdade).**

- **Contas**: 1 conta dedicada por app, criada para isso, com memória e personalização desligadas. Se quiserem medir o efeito da personalização, uma segunda conta por app com histórico real, analisada à parte. Para o ChatGPT, vale uma terceira condição sem login, que é o que os fornecedores medem.
- **Protocolo**: uma pessoa digita cada pergunta em conversa nova, anota data, hora, modelo exibido e se houve busca. 3 repetições em dias diferentes.
- **Evidência**: captura de tela da resposta e do painel de fontes, feita à mão; link de compartilhamento quando o app oferecer; exportação oficial da conta ao fim da rodada. Antes de escalar, conferir com uma conversa se a exportação traz as fontes.
- **Custo** [I]: 459 execuções a 1,5–2 minutos são 12 a 15 horas de trabalho por rodada, mais assinaturas se quiserem o plano pago (preços atuais não verificados). Para reduzir, rodar o painel numa subamostra de 15 a 20 perguntas e usar o resultado para corrigir a leitura da API nas 51.

**A3. Dados oficiais.** Ligar o relatório de IA generativa do Search Console nos sites acompanhados; acompanhar o lançamento do painel de marcas do ChatGPT.

**A4. Opcional, se houver orçamento.** Workspace ChatGPT Enterprise ou Claude Enterprise com Compliance API: humanos perguntam, a extração é programática e oficial. Preço e mínimo de assentos não verificados; o ambiente corporativo difere do de consumo.

### (b) Exige decisão do dono

**B1. Comprar a coleta de quem raspa a interface.**

- Otterly Standard (€ 189/mês) cabe as 51 perguntas em ChatGPT e Gemini com folga de créditos; Peec Pro (US$ 245/mês) também. Bright Data ou Cloro saem por poucos dólares por rodada, mais o plano mínimo.
- **Risco**: o dado é obtido por um meio que os termos da OpenAI e do Google vedam; a violação é do fornecedor, mas a decisão de usar é de vocês. O dado é de usuário não logado, sem personalização. **Não resolve o Claude**: todos entregam API.

**B2. Automatizar contas próprias (Playwright com perfil persistente ou agente de computer use, em Chromium com Xvfb no Proxmox).**

- **Desenho mínimo**: 1 conta dedicada por app, nunca a conta pessoal ou a que sustenta o trabalho; login feito por humano; uma pergunta por conversa nova; ritmo de uso humano (as 51 perguntas espalhadas ao longo do dia); 3 repetições em dias diferentes; por execução, salvar HTML, PDF, captura de página inteira, lista de links citados e HAR. Qualquer desafio anti-robô encerra a execução e fica registrado como falha.
- **Custo** [I]: Playwright determinístico, perto de zero além das assinaturas. Com computer use, US$ 0,20 a 1,00 por execução, ou **US$ 90 a 460 por rodada** em modelo da faixa do Sonnet 5.5; menos no Gemini 3.8 Flash (cujo preço dobra em 01/01/2027).
- **Risco**: viola a letra dos termos da OpenAI e da Anthropic, e provavelmente os do Google. Consequência provável é perder a conta sem aviso nem recurso; para a Anthropic, possível reflexo nas demais contas do titular. Computer use não reduz esse risco em relação ao Playwright, só custa mais e é mais resistente a mudanças de interface.
- [I] Se a decisão for por B2, a ordem de menor risco contratual é Gemini (texto ambíguo), depois ChatGPT, e Claude por último: é o termo mais explícito, o app onde ninguém no mercado faz isso, e o fornecedor de quem vocês mais dependem.

### (c) O que não fazer

- Resolver ou contornar CAPTCHA, usar navegador "stealth" ou anti-detecção, trocar de IP por proxy residencial para escapar de bloqueio.
- Usar wrappers de API interna com cookie de sessão (gpt4free, Gemini-API, unofficial-claude-api e similares).
- Criar fazenda de contas ou compartilhar credenciais entre pessoas.
- Automatizar a conta pessoal ou a conta de que o trabalho depende.
- Usar as respostas coletadas para treinar modelos (vedado por OpenAI e Google).
- Apresentar dado de API como "o que o app responde" sem dizer a superfície medida.

## Fontes principais

- Termos: <https://openai.com/policies/row-terms-of-use/> · <https://www.anthropic.com/legal/consumer-terms> · <https://policies.google.com/terms> · <https://policies.google.com/terms/generative-ai/use-policy> · <https://support.google.com/gemini/answer/13594961>
- robots.txt: <https://chatgpt.com/robots.txt> · <https://claude.ai/robots.txt> · <https://gemini.google.com/robots.txt>
- Computer use: <https://platform.claude.com/docs/en/agents-and-tools/tool-use/computer-use-tool> · <https://developers.openai.com/api/docs/guides/tools-computer-use> · <https://aistudio.google.com/docs/computer-use>
- Preços de API: <https://platform.claude.com/docs/en/about-claude/pricing> · <https://developers.openai.com/api/docs/pricing> · <https://aistudio.google.com/docs/pricing>
- Agentes de consumo: <https://claude.com/changelog/claude-in-chrome-generally-available> · <https://support.claude.com/en/articles/12012173-get-started-with-claude-in-chrome> · <https://help.openai.com/en/articles/11752874-chatgpt-agent> · <https://en.wikipedia.org/wiki/Project_Mariner>
- Caminhos oficiais: <https://platform.claude.com/docs/en/agents-and-tools/tool-use/web-search-tool> · <https://platform.claude.com/docs/en/manage-claude/compliance-api> · <https://help.openai.com/en/articles/9261474-compliance-api-for-enterprise-customers> · <https://support.google.com/gemini/answer/16920332> · <https://developers.google.com/search/blog/2026/06/gen-ai-performance-reports> · <https://digiday.com/marketing/chatgpt-is-about-to-show-brands-their-mention-count/>
- Fornecedores: <https://docs.peec.ai/> · <https://peec.ai/pricing> · <https://help.otterly.ai/how-otterlyai-collects-data> · <https://otterly.ai/pricing> · <https://www.tryprofound.com/features/answer-engine-insights> · <https://www.tryprofound.com/pricing> · <https://ahrefs.com/blog/brand-radar-methodology/> · <https://www.semrush.com/kb/1493-ai-visibility-toolkit> · <https://scrunch.com/faqs/what-methods-does-scrunch-use-to-collect-data-from-ai-platforms> · <https://scrunch.com/pricing>
- Estudos API × app: <https://surfer.ai/blog/llm-scraped-ai-answers-vs-api-results/> · <https://info.link/research/chatgpt-api-vs-ui-do-they-return-the-same-citations> · <https://windsor.ai/ai-visibility-tracking-accuracy/> · <https://mentionsapi.com/blog/chatgpt-scraper-vs-api> · <https://www.cite42.dev/blog/chatgpt-vs-chatgpt-api-answers> · <https://arxiv.org/abs/2604.07585> · <https://arxiv.org/abs/2606.20065>
- Código aberto: <https://github.com/elmohq/elmo> · <https://github.com/metaforismo/spotlightsai> · <https://github.com/danishashko/geo-aeo-tracker> · <https://github.com/microsoft/playwright-mcp> · <https://github.com/browserbase/stagehand> · <https://github.com/anthropics/claude-quickstarts>
