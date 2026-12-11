# Seguradoras no ChatGPT: como funcionou

Versão de **02/12/2026**. Complemento de [`01-banco-encontravel-por-agentes.md`](01-banco-encontravel-por-agentes.md)
§2.2. Pergunta do dono do estudo: "traz mais info sobre essas seguradoras (que oferecem cotação dentro do ChatGPT),
como funcionou?".

> **Nota de 10/12/2026.** Revisão e atualização em [`09-revisao-e-atualizacao-2026-12-10.md`](09-revisao-e-atualizacao-2026-12-10.md). Os números soltos no texto (11, 11b, 11c, 12, 14, 16) são do estudo de origem: 11 = `01`, 11b = `02`, 11c = `03`, 12 = `04`, 16 = `05`, 14 = `06` (só PT-1 e PT-4). Já 07, 08, 09 e 13, quando citados como fonte, são arquivos do estudo de origem que não vieram para cá; não são os `07` e `08` desta pasta.
>
> **Nota de 11/12/2026.** Entraram fontes novas: a leitura de artigos ([documento 14](14-plano-de-tecnicas.md)) e as medições dos documentos [15](15-primeiros-resultados-das-tecnicas.md) e [16](16-estrutura-do-monitor-e-segunda-leva.md). O que muda aqui: O WebMCP é um rascunho do W3C, e não um produto da WaniWani (corrigido no texto). O número de 4,5% da BB Seguros no ChatGPT é de fornecedor; na nossa medição o BB aparece em 4% das respostas de seguro com busca e 14% sem busca, com poucas perguntas. A lista de marcas do ChatGPT foi a mesma com a busca ligada e desligada: a descoberta orgânica depende do que o modelo aprendeu no treino.

**Regras.** As mesmas do documento 11. Só informação pública. O que uma empresa diz é afirmação, não prova. Toda
afirmação tem data e link. O que não foi conferido numa fonte lida aqui está marcado **(não verificado)**. As páginas
da Aviva (aviva.com, aviva.co.uk) e da Insurify bloquearam a leitura automática; nesses casos a fonte é a imprensa
especializada que reproduz o comunicado.

---

## 1. Resumo

- **O padrão é o mesmo em todos os casos.** O cliente abre o app da seguradora dentro do ChatGPT. Responde poucas
  perguntas. Recebe um preço. **Compra fora**, no site da seguradora, por um botão ou link. Pagamento, identidade e
  emissão da apólice ficam no site.
- **Isso não é escolha das seguradoras: é regra da OpenAI.** As diretrizes atuais dizem que o app "pode fazer comércio
  só de bens físicos" e deve usar "checkout externo, no seu próprio domínio". Também proíbem coletar dado de cartão,
  dado de saúde protegido e documento de identidade emitido pelo governo
  ([OpenAI, diretrizes de submissão](https://developers.openai.com/apps-sdk/app-submission-guidelines), lidas em
  02/12/2026).
- **Quase sempre o cliente chega porque chamou a seguradora.** Pelo nome (@tuio), pelo menu "+" ou pelo diretório.
  **Nenhuma fonte mostra o ChatGPT recomendando o app de uma seguradora a quem não pediu por ela.** A OpenAI testou
  sugestões espontâneas de apps em dez/2025, apanhou porque pareciam anúncio, e hoje as trata como um prêmio de
  distribuição que ela concede ("sugestões proativas"). Ver §3.
- **Resultados publicados são poucos e são da própria empresa.** Tuio: mais de 20% dos clientes novos vêm de
  assistentes de IA (Mapfre, 30/07/2026). Insurify (comparador, não seguradora): tráfego vindo do ChatGPT +151% e
  receita +212% em seis meses. Aviva, Liberty Mutual, Plymouth Rock e Esure **não publicaram nenhum número** de uso,
  cotação ou conversão. Ninguém publicou custo de aquisição.
- **Brasil.** A **Pier** é a única seguradora brasileira com app no ChatGPT achada (mai/2026). A **Bradesco Seguros**
  compra **anúncios** no ChatGPT (set/2026), sem app. **PicPay** tem app no ChatGPT (ago/2026) e no Claude (set/2026),
  só leitura. A SUSEP **não tem norma nem posição pública** sobre venda por assistente de IA.

---

## 2. Os cinco casos lado a lado

| | Tuio (Espanha) | Aviva (Reino Unido) | Liberty Mutual (EUA) | Plymouth Rock (EUA) | Esure / Ageas (Reino Unido) |
|---|---|---|---|---|---|
| Produto | Residencial; depois auto | Residencial (Signature); vida desde jun/2026 | Auto | Residencial | Auto |
| No ar | 09–10/02/2026 | Anúncio 24–25/03/2026; no ar em abr/2026 | Teste 21/05; lançamento 28/05/2026 | 30/07/2026 | out/2026 |
| Como o cliente chega | @tuio ou "Explore Apps" | Conecta o app na loja do ChatGPT | Conecta o app | Busca nos plugins, conecta, abre pelo "+" | Prompts sugeridos ("Help me get a car insurance quote") |
| O que pede | Descrição da casa em linguagem natural (campos não publicados) | Nome, endereço, contato, tipo de cobertura | "Poucas perguntas" sobre motorista e veículo | Endereço e "algumas perguntas" | Perguntas para elegibilidade e preço (campos não publicados) |
| Preço | Personalizado, motor da seguradora | "Cotação inicial" em minutos | Motor de tarifação próprio, não faixa estimada | Personalizado, em tempo real | Cotação Esure |
| Onde compra | App ou site da Tuio (Rankia, nov/2026) | Site da Aviva | LibertyMutual.com, onde se emite a apólice | Botão "Continue to purchase" | Site da Esure |
| Quem construiu | Tuio com a WaniWani | Aviva com a OpenAI (parceria) | Liberty Mutual (parceiro não dito) | Não dito | Ageas, internamente |
| Resultado publicado | Mais de 20% dos clientes novos vêm de assistentes de IA (não auditado) | Nenhum | Nenhum | Nenhum | Nenhum; só "feedback inicial" qualitativo |

---

## 3. A plataforma e a questão da descoberta

### 3.1 Base técnica

- O app é um servidor **MCP** registrado no ChatGPT pelo **Apps SDK** da OpenAI. O servidor expõe ferramentas (por
  exemplo, "cotar") e pode desenhar componentes visuais dentro da conversa. Em 2026 o diretório de apps virou
  "diretório de plugins" (data de 09/07/2026 **(não verificado)**); o nome "app" ainda aparece em versões antigas
  ([OpenAI Help Center](https://help.openai.com/en/articles/11487775)).
- **Nenhuma seguradora publicou a lista de ferramentas do seu app.** O que se vê de fora: um bloco com a marca da
  seguradora (Esure), botões (Plymouth Rock: "Continue to purchase"), planos para comparar (Plymouth Rock) e dados
  que seguem pré-preenchidos para o site (Aviva vida).
- O ChatGPT decide chamar uma ferramenta pelos metadados que o app declara: nome, descrição, parâmetros. A OpenAI
  separa "prompts diretos" (o usuário nomeia o produto) de "prompts indiretos" (o usuário descreve o que quer sem
  nomear) ([OpenAI, otimizar metadados](https://developers.openai.com/apps-sdk/guides/optimize-metadata)).

### 3.2 Regras da OpenAI que moldam o desenho

Das [diretrizes de submissão](https://developers.openai.com/apps-sdk/app-submission-guidelines) (lidas em
02/12/2026; a página não tem data):

- Comércio dentro do chat só para **bens físicos**. Seguro não é bem físico. Daí a cotação no chat e a compra fora.
- Checkout **externo, no domínio da empresa**. O Instant Checkout é beta, só para marketplaces escolhidos.
- **Proibido coletar**: dado de cartão (escopo PCI), dado de saúde protegido, identificador emitido pelo governo
  (o exemplo é o SSN americano; o CPF provavelmente entra aqui **(inferência)**), senhas e códigos de MFA.
- **Mínimo de dados**: só o necessário à função; nada "por via das dúvidas".
- Proibidos serviços financeiros "não regulados, enganosos ou abusivos" e esquemas de crédito "feitos para explorar o
  usuário". Seguradora regulada passa.
- O app **não pode** manipular a escolha do modelo nem pedir que o ChatGPT o prefira a outros.

### 3.3 Descoberta ou invocação

Isto pesa para a tese do documento 11 ("ser encontrado pela IA do cliente").

- **Lançamento (06/10/2025).** A OpenAI disse que o ChatGPT poderia "sugerir apps quando relevantes para a conversa",
  com o exemplo do Zillow numa conversa sobre comprar casa
  ([OpenAI](https://openai.com/index/introducing-apps-in-chatgpt/)).
- **Teste e recuo (dez/2025).** Usuários viram sugestões de instalar Peloton e Spotify fora de contexto e acharam que
  eram anúncio. A OpenAI disse que era "teste de exibir apps nas conversas" e que a falta de relevância tornava a
  experiência "ruim/confusa" ([TechCrunch, 02/12/2025](https://techcrunch.com/2025/12/02/openai-slammed-for-app-suggestions-that-looked-like-ads)).
- **Hoje.** O diretório mostra apps em destaque e permite busca. Os apps são chamados por @menção ou pelo menu de
  ferramentas. Recomendação espontânea pelo ChatGPT é "experimento" e "talvez no futuro"
  ([OpenAI, 17/12/2025](https://openai.com/index/developers-can-now-submit-apps-to-chatgpt/)). As diretrizes atuais
  dizem que apps com boa utilidade e satisfação "podem ser elegíveis" a "posição no diretório ou sugestões proativas".
  Quem decide é a OpenAI, sem critério público.
- **Nos cinco casos, todas as descrições começam com o cliente chamando a seguradora.** Nenhuma reportagem mostra o
  ChatGPT oferecendo o app da Tuio, Aviva, Liberty, Plymouth Rock ou Esure a quem só pediu "um seguro".
- **Os números de "clientes vindos da IA" misturam duas coisas.** A Tuio dizia, já no lançamento, que chats de IA
  traziam mais de 15% do tráfego de clientes novos ([Roams, 10/02/2026](https://roams.es/actualidad/seguros/tuio-primera-aseguradora-mundo-operar-directamente-chatgpt/)).
  Isso é recomendação orgânica na resposta, antes do app. Os 20% de jul/2026 não separam app de menção orgânica.
- **Há um caminho pago.** Os anúncios do ChatGPT chegaram ao Brasil em ago/2026. Aparecem separados da resposta,
  marcados como patrocinados, escolhidos pelo contexto da conversa. A Bradesco Seguros e o PicPay estão no piloto
  ([Propmark, 29/09/2026](https://propmark.com.br/anunciantes/bradesco-seguros-estreia-anuncios-no-chatgpt-com-seguro-auto/)).

**Leitura.** Hoje o app no ChatGPT é **canal de conversão para quem já pensou na marca**, não motor de descoberta. Ser
citado na resposta (recomendação orgânica) e aparecer no anúncio são os caminhos de descoberta. O app entra depois.

---

## 4. Caso a caso

### 4.1 Tuio (Espanha): a primeira

- **O que é.** Seguradora digital espanhola. Mais de 100 mil clientes ativos. Residencial, auto e vida
  ([Mapfre, 30/07/2026](https://www.mapfre.com/en/communicate/corporate-communicate/innovation-digital-business-development-tuio/)).
- **Quando.** OpenAI aprovou o app em 09/02/2026, primeiro app de seguradora no ChatGPT
  ([Reinsurance News, 09/02/2026](https://www.reinsurancene.ws/openai-approves-first-insurer-built-ai-app-on-chatgpt/)).
  A Insurify, comparador americano, entrou na mesma semana; quem foi "primeiro" é disputa de comunicado.
- **Fluxo.** O cliente menciona @tuio ou acha o app em "Explore Apps". Descreve a casa em linguagem comum. O app
  extrai as características e devolve o preço na hora. Exemplo citado: residencial em Madri desde 10,90 €/mês
  ([Roams, 10/02/2026](https://roams.es/actualidad/seguros/tuio-primera-aseguradora-mundo-operar-directamente-chatgpt/)).
- **Compra.** O lançamento prometia fechar o contrato no chat. Em nov/2026 a cotação de residencial e auto acontece no
  ChatGPT, e a contratação "por ora" termina no app ou no site da Tuio
  ([Rankia, 10/11/2026](https://www.rankia.com/blog/mejores-seguros/7546107-contratar-seguro-chatgpt)). Pagamento e
  identificação não são descritos em nenhuma fonte.
- **Técnica.** A WaniWani, startup de infraestrutura de distribuição por IA, fez a ponte entre a conversa e o motor de
  preços da Tuio: transforma o texto do chat em dado estruturado de subscrição. Disse que a mesma infraestrutura
  serve ao Claude. Depois passou a usar WebMCP (um rascunho do W3C, e não um produto da WaniWani; correção de 11/12/2026): o mesmo servidor MCP do app exposto no site da seguradora para agentes
  visitantes ([fintech.global, 10/02/2026](https://fintech.global/2026/02/10/tuio-and-waniwani-bring-real-time-home-insurance-quoting-to-chatgpt/)).
  WebMCP: **(não verificado)** na fonte primária.
- **Regulação.** Nenhuma fonte descreve tratamento específico com a DGSFP. A frase pública é "cotação de uma seguradora
  regulada".
- **Resultado.** "Desde a integração de fevereiro, a Tuio gera mais de 20% dos clientes novos por assistentes de IA"
  (Mapfre, 30/07/2026, mesmo dia em que anunciou a compra de 38,9% da Tuio). Sem método. Não separa app de menção
  orgânica. Taxa de conversão "3 a 4 vezes" a dos canais tradicionais: afirmação da Tuio, sem base publicada (Roams).

### 4.2 Aviva (Reino Unido): seguradora grande, escopo estreito

- **Quando.** Anunciado em 24–25/03/2026 como o primeiro projeto da parceria Aviva–OpenAI. No ar em abr/2026
  ([Insurance Business UK, 24/03/2026](https://www.insurancebusinessmag.com/uk/news/property-insurance/aviva-launches-on-chatgpt-app-569609.aspx);
  [fintech.global, 25/03/2026](https://fintech.global/2026/03/25/aviva-pilots-chatgpt-app-for-home-insurance-quotes/)).
- **Escopo.** Um produto: residencial **Signature**, que já era vendido só direto (site e telefone). Escolha deliberada:
  não mexe com corretores nem comparadores.
- **Fluxo.** O cliente conecta o app pela loja do ChatGPT. Informa nome, endereço, contato e tipo de cobertura
  (prédio, conteúdo ou ambos). Recebe uma **cotação inicial** em minutos. Para comprar, um link leva ao site da Aviva,
  onde escolhe limites, adicionais, lê documentos e paga.
- **Vida (02/06/2026).** O app passou a dar cotação inicial de seguro de vida. O que o cliente digitou segue
  **pré-preenchido** na jornada de proposta do site
  ([Insurance Business UK, 02/06/2026](https://www.insurancebusinessmag.com/uk/news/life-insurance/aviva-adds-life-cover-to-chatgpt-app-577375.aspx)).
- **Regulação.** A imprensa lembra que a seguradora segue responsável por informação, adequação e proteção do
  consumidor. Por isso o passo final fica no canal digital próprio. A Aviva não publicou como trata a Consumer Duty no
  app **(não verificado)**.
- **Resultado.** Nenhum número. A Aviva diz que vai "acompanhar o uso" antes de levar a outros produtos. A diretora de
  proteção chamou os LLMs de "canal ainda emergente".

### 4.3 Liberty Mutual (EUA): o motor de tarifação no chat

- **Quando.** Um teste apareceu e foi retirado em maio; lançamento em 28/05/2026
  ([Insurance Business US, 28/05/2026](https://www.insurancebusinessmag.com/us/news/technology/liberty-mutual-becomes-first-major-us-carrier-to-offer-insurance-quotes-inside-chatgpt-577012.aspx)).
- **Fluxo.** O cliente conecta o app, responde perguntas curtas e recebe a cotação. Depois vai a LibertyMutual.com para
  ajustar coberturas e **emitir a apólice** ([Reinsurance News, 29/05/2026](https://www.reinsurancene.ws/liberty-mutual-launches-carrier-backed-conversational-ai-auto-insurance-quoting-app-in-chatgpt/)).
- **O diferencial dito.** O preço sai do **motor de tarifação da própria Liberty**, a partir das respostas. Não é faixa
  estimada como nos comparadores. Isso responde à crítica de que o modelo "inventa" preço.
- **Alcance.** 7 estados no lançamento (AZ, KY, OH, MO, NM, UT, WI). Meta: mais de 40 até o fim de 2026. Estado atual
  **(não verificado)**.
- **Regulação e dados.** O aviso do app diz que os dados da conversa podem ir à Liberty, afiliadas e prestadores para
  gerar a cotação. A imprensa nota que os reguladores estaduais ainda não testaram regras de transparência e
  reclamação quando a plataforma de um terceiro controla a frente.
- **Resultado.** Nenhum número publicado.

### 4.4 Plymouth Rock (EUA): residencial, com botão de compra

- **Quando.** 30/07/2026. Diz ser a primeira seguradora americana com cotação de residencial no ChatGPT
  ([Plymouth Rock, 30/07/2026](https://www.plymouthrock.com/about/press-releases/plymouth-rock-assurance-is-the-first-u-s-carrier-to-offer-home-insurance-quoting-through-chatgpt)).
- **Fluxo, pelo guia da própria seguradora.** Procurar "Plymouth Rock Home Assurance" nos plugins do ChatGPT e
  conectar. Abrir uma conversa, escolher o app no "+" e digitar o endereço. Responder "algumas perguntas simples".
  Ver a cotação, comparar planos, fazer perguntas. Comprar pelo botão **"Continue to purchase"**
  ([Plymouth Rock, guia](https://www.plymouthrock.com/resources/home-insurance-quote-on-chatgpt)).
- **Avisos.** "Cotação instantânea não disponível para todos os solicitantes." Descontos, coberturas e formas de
  pagamento variam por estado e por canal.
- **Contratação.** A Insurance Business diz que o cliente pode "fechar" a cotação; o guia só mostra o botão que leva à
  compra. Pagamento e emissão não são descritos **(não verificado onde acontecem)**.
- **Questão de canal.** A imprensa pergunta se a cotação vinda do ChatGPT vai para um agente ou vira venda direta sem
  comissão. Não houve resposta pública
  ([Insurance Business US, 03/08/2026](https://www.insurancebusinessmag.com/us/news/property/plymouth-rocks-chatgpt-quoting-plugin-puts-the-agent-channel-on-notice-584598.aspx)).
- **Resultado.** Nenhum número.

### 4.5 Esure / Ageas (Reino Unido): feito em casa, com avisos claros

- **Quando.** out/2026. A Ageas está comprando a Esure
  ([Insurance Times, out/2026](https://www.insurancetimes.co.uk/news/ageas-to-offer-car-quotes-through-chatgpt-via-esure/1460120.article);
  página bloqueou a leitura, conteúdo via busca).
- **Fluxo.** Prompts sugeridos ("Help me get a car insurance quote"). O app manda o pedido à Esure e mostra a resposta
  num **bloco com a marca Esure, claramente identificado**. Depois o cliente vai ao site da Esure para comprar, mudar
  coberturas ou escolher adicionais
  ([Coverager](https://coverager.com/esure-offers-car-insurance-quotes-through-chatgpt/)).
- **Avisos, o melhor modelo achado.** O app diz quem faz o quê:
  - Esure Services Limited fornece o app, arranja e administra o seguro.
  - Esure Insurance Limited subscreve o risco e é a **controladora dos dados** de cotação e compra.
  - A OpenAI fornece o chat e a IA.
  - A Esure responde pelo conteúdo do bloco com sua marca.
  - O app "ajuda com perguntas sobre seguro, mas **não dá aconselhamento**".
- **Técnica.** Plugin feito pela própria Ageas, tratado como laboratório de comportamento do cliente.
- **Resultado.** Só qualitativo. O diretor de vendas diretas, Jonathan Price, diz que o retorno inicial destaca o
  caráter conversacional, "mais envolvente e intuitivo"
  ([Insurance Times](https://www.insurancetimes.co.uk/news/ageas-reveals-early-feedback-after-launching-new-chatgpt-proposition/1460254.article)).
  Nenhum número.

### 4.6 Outros que ajudam a entender

- **Insurify (EUA, comparador).** No ar em 09/02/2026. O cliente conecta pelo diretório e chama @Insurify. Começou
  com **estimativas** (por privacidade, não cotação real) e mandava ao site para a cotação firme
  ([Insurance Journal, 10/03/2026](https://www.insurancejournal.com/news/national/2026/03/10/861194.htm)). Depois
  passou a cotação em tempo real. É o **único com números de resultado**: tráfego vindo do ChatGPT +151% e receita
  desses visitantes +212% em seis meses; clientes novos que dizem ter descoberto a marca por IA de 0,15% (1º sem/2025)
  para 5,7% (1º sem/2026). Base absoluta não divulgada. Comunicado da própria empresa
  ([Insurance Business UK, 04/09/2026](https://www.insurancebusinessmag.com/uk/news/technology/chatgpt-is-becoming-a-front-door-for-insurance--without-brokers-588694.aspx)).
  No lançamento, ações de corretoras caíram (Gallagher −9,9%, Aon −9,3%).
- **Reino Unido, comparadores e nicho.** MoneySuperMarket (fev/2026), Go.Compare (mai/2026), Simply Business (PME,
  abr/2026), ManyPets (pet). Todos mostram preço indicativo, avisam que não é recomendação e mandam comprar fora.
- **Espanha.** Europea Seguros (funeral) diria permitir contratar dentro do chat
  ([Roams, 24/06/2026](https://roams.es/actualidad/seguros/europea-seguros-seguro-decesos-chatgpt-cotizar-contratar/)).
  Choca com a regra de "só bens físicos" da OpenAI **(não verificado)**. Allianz Direct mostra só preço indicativo.
- **Escala.** A WaniWani dizia em mai/2026 que só 15 apps de seguro geral estavam no ar e "centenas" na fila
  ([Insurance Post, 07/05/2026](https://www.postonline.co.uk/news/7960260/hundreds-of-chatgpt-insurance-apps-set-to-go-live-soon)).
  Contagens posteriores de 74 apps de seguro **(não verificado)**.

---

## 5. Regulação

- **Reino Unido.** A FCA **não regula** ChatGPT, Claude ou Gemini; a fronteira entre orientação de IA e aconselhamento
  regulado é "nebulosa" (David Geale, FCA, Câmara dos Lordes, set/2026)
  ([Browne Jacobson, 30/09/2026](https://www.brownejacobson.com/insights/the-word-september-2026/chatgpt-and-fca-regulation)).
  A Mills Review (jul/2026) pediu à FCA que decida em 3 a 6 meses se esses assistentes ficam fora do perímetro
  ([Insurance Business UK, 14/07/2026](https://www.insurancebusinessmag.com/uk/news/technology/fca-review-questions-regulatory-perimeter-as-ai-blurs-the-line-between-insurers-and-tech-firms-582303.aspx)).
  A seguradora segue responsável pela Consumer Duty, regras de distribuição e promoção financeira. Na prática: venda
  **sem aconselhamento**, aviso de "não é recomendação", compra no site regulado.
- **Espanha.** A DGSFP não se manifestou sobre apps no ChatGPT. Nas prioridades de supervisão 2026–2028 (29/04/2026)
  cita "uso responsável da tecnologia na distribuição", governança de IA, clareza da informação pré-contratual
  ([finreg360, 29/04/2026](https://finreg360.com/alerta/la-direccion-general-de-seguros-y-fondos-de-pensiones-publica-sus-prioridades-de-supervision-para-el-periodo-2026-2028/)).
  Desistência: 14 dias na maioria dos seguros, 30 em vida (Rankia).
- **EUA.** Sem ação estadual específica. O boletim-modelo da NAIC sobre IA (dez/2023), adotado por mais de 25 estados,
  responsabiliza a seguradora por ferramenta de IA de terceiro (Insurance Business US, 03/08/2026). Cotação vale por
  estado; por isso Liberty e Plymouth Rock liberam estado a estado.
- **Brasil.** Ver §6.

---

## 6. Brasil (até 02/12/2026)

**Seguradoras**

- **Pier.** Seguradora digital. App no ChatGPT desde mai/2026: tirar dúvidas de cobertura, comparar produtos e
  **iniciar** cotação. Produtos, dados pedidos e onde se compra não foram publicados
  ([Let's Money, 19/05/2026](https://www.letsmoney.com.br/ia/pier-integra-seguros-chatgpt-distribuicao/);
  [InfoMoney, 17/06/2026](https://www.infomoney.com.br/?p=3375172)). Sem números do canal.
- **Bradesco Seguros.** Sem app. Piloto de **anúncios** no ChatGPT com Seguro Auto, pela AlmapBBDO, depois da chegada
  dos anúncios ao Brasil em ago/2026 ([Propmark, 29/09/2026](https://propmark.com.br/anunciantes/bradesco-seguros-estreia-anuncios-no-chatgpt-com-seguro-auto/)).
- **Porto, Youse, SulAmérica, Caixa Seguridade, Brasilseg/BB Seguros.** Nenhum app ou MCP achado.
- **Como a IA cita seguradoras hoje.** Estudo da Ahrefs (out/2026, 3.864 respostas de seis assistentes a perguntas com
  "seguradora" e "seguro auto"): Porto 23,1%, Tokio Marine 14,5%, Allianz 10,9%, Bradesco 8,6%, **BB Seguros 6,6%
  (5º)**. No ChatGPT a BB Seguros cai para 4,5% (8º)
  ([Ahrefs, 23/10/2026](https://ahrefs.com/pt/blog/seguradoras-recomendadas-ia/)).

**Bancos e crédito**

- **PicPay.** App no ChatGPT desde ago/2026 (TI Inside noticiou em 13/08/2026; o comunicado em inglês é de 17/08/2026): saldo, contas a pagar, investimentos, cartões, contatos Pix.
  **Só leitura.** Login por OAuth que redireciona ao app do PicPay
  ([GlobeNewswire via FinancialContent, 17/08/2026](https://www.financialcontent.com/article/gnwcq-2026-8-17-picpay-transforms-how-customers-access-their-financial-information-through-integration-with-chatgpt)).
  Conector no Claude desde 03/09/2026 (data do anúncio; a FF News noticiou em 07/09/2026), com biometria facial no login
  ([FF News, 07/09/2026](https://ffnews.com/news/picpay-announces-integration-with-claude-expanding-customer-access-to-financial--9b6e23b3)).
  Também anuncia no ChatGPT.
- **Serasa.** App no ChatGPT desde 23/04/2026 (@serasa): só educação financeira. Não consulta CPF, score nem dívida;
  para isso manda ao ambiente da Serasa com autenticação
  ([Serasa](https://www.serasa.com.br/imprensa/serasa-lanca-app-no-chatgpt-e-lidera-ia-no-setor-financeiro/)).
- **Nubank.** Sem app. Parceria comercial: ChatGPT Go grátis para clientes (desde out/2025)
  ([Nubank](https://nubank.com.br/chatgpt-go)).
- **Inter.** Assistente próprio (Seven). Em entrevista, diz ter integrações com Alexa e ChatGPT; escopo
  **(não verificado)**.
- **Itaú, Bradesco, Caixa, Mercado Pago, BB.** Nenhum app em ChatGPT, Claude ou Gemini achado. Itaú e Mercado Pago
  anunciaram assistentes próprios. O BB lançou IA conversacional no app e no WhatsApp (jul/2026)
  ([TI Inside, 10/07/2026](https://tiinside.com.br/10/07/2026/banco-do-brasil-lanca-plataforma-de-ia-conversacional-integrada-ao-app-e-whatsapp/)).
- **Sem marca de banco:** Cumbuca e Iniciador (MCP de Open Finance e Pix), já no documento 11 §2.3.

**SUSEP**

- **Não há norma nem posição pública** sobre distribuição por assistente de IA. Buscas na SUSEP e na imprensa não acharam
  nada.
- O que se aplica hoje: a **Resolução CNSP 408/2021** (meios remotos). Permite contratar por meio remoto, inclusive
  bilhete. Exige instruções de acesso seguro aos documentos, de preferência pelo mesmo meio, e data e hora nos
  documentos. "O uso de meios remotos não isenta" de nenhuma outra regra
  ([Demarest](https://www.demarest.com.br/resolucao-cnsp-no-408-2021-consolidacao-das-normas-para-a-utilizacao-de-meios-remotos-nas-operacoes-de-seguro-previdencia-complementar-aberta-e-capitalizacao/)).
  Texto vigente **(não verificado)** na fonte oficial.
- A **Resolução CNSP 493/2026** (corretores, em vigor em jan/2027) não trata de plataforma digital nem IA, segundo
  resumo de escritório ([Demarest, 27/07/2026](https://www.demarest.com.br/susep-consolida-marco-regulatorio-dos-corretores-de-seguros-e-reforca-autorregulacao-e-educacao-continuada/)).
- Consórcio é regulado pelo BCB, não pela SUSEP. Também sem norma específica sobre assistentes.

---

## 7. Lições para BB Seguros, Brasilseg e BB Consórcios

Inferências deste estudo, não recomendação.

**1. Copiar o desenho que todos convergiram: cotar no chat, fechar em casa.**
- Um produto simples, vendido direto, com motor de preço próprio (Aviva, Liberty). Candidatos: residencial, vida
  simples, simulação de consórcio.
- Perguntar só o necessário para o preço. **Sem CPF, sem dado de saúde, sem cartão no chat**: a OpenAI proíbe.
- Botão que leva ao site ou app do BB com os dados **pré-preenchidos** (Aviva vida). Identidade, KYC, pagamento e
  emissão ficam no canal BB, que já cumpre a CNSP 408.
- Um servidor MCP serve ChatGPT, Claude e o próprio site (Tuio/WaniWani; PicPay em dois assistentes).

**2. Não confundir app com descoberta.**
- O app não faz o ChatGPT recomendar o BB a quem não pediu. Ninguém mostrou isso.
- Descoberta vem de ser citado na resposta (hoje BB Seguros tem 4,5% no ChatGPT, atrás de Porto, Tokio, Allianz e
  Mapfre) e, se o BB quiser pagar, de anúncio (Bradesco Seguros já está lá).
- Medir separado, como a Insurify: tráfego vindo do ChatGPT, uso do app, cotação e conversão. A Tuio não separa, e
  o número dela não diz o que o app fez.
- O monitor de recomendação do estudo ([`monitor/`](../monitor/)) é o instrumento para a parte orgânica.

**3. Escrever a conformidade no próprio app.**
- Bloco com marca BB, identificado. Quem é a seguradora, quem distribui (BB Corretora?), quem é controlador LGPD.
  "Não é aconselhamento". Modelo: Esure.
- Definir antes o papel do corretor na venda que nasce no chat. Nos EUA a dúvida ficou sem resposta pública
  (Plymouth Rock).

**Evitar.**
- Prometer contratação dentro do chat. A Tuio anunciou e recuou; a regra da OpenAI não deixa.
- Preço "estimado" que muda no site. A Insurify começou assim; Liberty e Aviva venderam o contrário.
- Lançar e tirar do ar. O teste da Liberty sumiu antes do lançamento e virou notícia.
- Esperar número público como prova. Nenhuma seguradora grande publicou resultado em dez meses.

---

## 8. Lacunas

- Nenhuma seguradora publicou as ferramentas MCP do app, nem volume de cotações, conversão ou custo por venda.
- Não foi possível testar os apps (exigem conta e, em geral, região).
- Não se achou estudo independente sobre o ChatGPT sugerir apps de seguro sem ser chamado.
- Páginas da Aviva, Insurify e Insurance Times bloquearam a leitura; conteúdo via imprensa que as reproduz.
