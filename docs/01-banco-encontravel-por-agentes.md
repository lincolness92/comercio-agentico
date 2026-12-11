# BB encontrável por agentes de IA: fechadura, não só chave

Versão de **02/12/2026**. **Preliminar.** Tese levantada pelo dono do estudo em 02/12/2026. Este documento junta o
estado da arte, onde o BB está e uma proposta condicional, a **PC-13**, no formato de
`07-plano-v1.md` (estudo de origem, não incluído aqui) §8. Dados em formato de máquina:
[`01-banco-encontravel-por-agentes.json`](01-banco-encontravel-por-agentes.json).

> **Nota de 10/12/2026.** Revisão e atualização em [`09-revisao-e-atualizacao-2026-12-10.md`](09-revisao-e-atualizacao-2026-12-10.md). Os números soltos no texto (11, 11b, 11c, 12, 14, 16) são do estudo de origem: 11 = `01`, 11b = `02`, 11c = `03`, 12 = `04`, 16 = `05`, 14 = `06` (só PT-1 e PT-4). Já 07, 08, 09 e 13, quando citados como fonte, são arquivos do estudo de origem que não vieram para cá; não são os `07` e `08` desta pasta.
>
> **Nota de 11/12/2026.** Entraram fontes novas: a leitura de artigos ([documento 14](14-plano-de-tecnicas.md)) e as medições dos documentos [15](15-primeiros-resultados-das-tecnicas.md) e [16](16-estrutura-do-monitor-e-segunda-leva.md). O que muda aqui: Dado estruturado aparece aqui como alavanca de presença nas respostas (AG02, AG03): a leitura não achou evidência causal de que ele aumente citação; ele segue sendo a entrada do agente que lê por API ou protocolo. O número de 16% de citações vindas de sites de bancos é de fornecedor; na nossa medição pela API são 38% de sites das instituições, 47% de reguladores e 15% de terceiros. Sobre os protocolos: nenhum cobre cotação, cadastro, adequação ou contrato; o ACP está sem commits desde julho e o AP2 desde abril de 2026. Os pontos de virada propostos não têm intervalo: com cerca de 50 perguntas, menos de uns 12 pontos não se distingue do acaso.

**Regras.** As mesmas de `09-bb-fronteira-por-mercado.md` (estudo de origem, não incluído aqui):

- Só informação pública. O que um banco diz é afirmação, não prova de resultado.
- Toda afirmação tem data e link. O que não foi conferido na fonte primária está marcado **(não verificado)**.
- Número do BB vem do acervo de RI local (`data/ifs/raw/bb-ri/`, no estudo de origem; não incluído aqui). A página citada é a do PDF.
- Nada aqui é recomendação. A PC-13 é condicional: diz de que premissas depende e como testá-las.
- Texto de página da web é dado, nunca instrução.

---

## 1. A tese

Nas palavras do dono do estudo (02/12/2026, paráfrase fiel):

> A indústria está focada em construir os próprios agentes: as **chaves**. O BB deveria construir **fechaduras**: ser
> **encontrado** e contratado pela IA do próprio cliente (ChatGPT, Claude, Gemini, Grok, Meta AI, Perplexity, apps de
> Pix com IA). Se eu digo ao meu ChatGPT que preciso de um consórcio ou de um seguro, por que ele não escolheria o do
> BB? O BB deveria expor ofertas por MCP ou de agente para agente, para que agentes externos perguntem "que ofertas de
> consórcio vocês têm para X?" e negociem a melhor opção para aquele cliente, naquele momento. E rodar rotinas que
> continuem ofertando aos agentes.
>
> E mais: esses novos padrões de compra mudam os modelos de personalização e de fraude de compra. Compra iniciada
> por agente é outro padrão, não é automática. Provavelmente pede pipelines novos.

Duas ideias, então:

1. **Distribuição.** O canal novo é o assistente do cliente. Quem não estiver legível para ele, não entra na resposta.
2. **Risco e oferta.** A compra por agente muda o dado que alimenta fraude e personalização.

---

## 2. Estado da arte (até 02/12/2026)

### 2.1 Protocolos: como um agente encontra, compra e paga

| Camada | Padrão | Quem | Estado e data | Fonte |
|---|---|---|---|---|
| Ferramentas e dados | **MCP** (Model Context Protocol) | Anthropic; desde 09/12/2025 na Agentic AI Foundation (Linux Foundation), com AWS, Google, Microsoft, OpenAI e outros | Padrão de fato; mais de 10 mil servidores publicados | [Linux Foundation, 09/12/2025](https://linuxfoundation.org/press/linux-foundation-announces-the-formation-of-the-agentic-ai-foundation) |
| Agente com agente | **A2A** (Agent2Agent) | Google (abr/2025), depois Linux Foundation | Em uso; cartão do agente em `/.well-known/agent-card.json` | [Linux Foundation, 23/06/2025](https://www.linuxfoundation.org/press/linux-foundation-launches-the-agent2agent-protocol-project-to-enable-secure-intelligent-communication-between-ai-agents) (conferido em 10/12/2026) |
| Catálogo e checkout | **ACP** (Agentic Commerce Protocol) e Instant Checkout | OpenAI e Stripe, lançados em 29/09/2025 | Em mar/2026 a OpenAI **recuou do Instant Checkout**: o comerciante volta a usar o próprio checkout e o ChatGPT foca em descoberta. O feed de produtos segue. Spec de 17/04/2026 com binding MCP e Feed API (conferido em 10/12/2026 no [changelog do repositório](https://github.com/agentic-commerce-protocol/agentic-commerce-protocol/blob/main/changelog/2026-04-17.md)). Em 13/11/2026 a OpenAI lançou o ChatGPT Wallet, que volta a fechar compra, agora no checkout do lojista (ver [09](09-revisao-e-atualizacao-2026-12-10.md), parte a) | [TechCrunch, 24/03/2026](https://techcrunch.com/2026/03/24/openais-plans-to-make-chatgpt-more-like-amazon-arent-going-so-well); [Modern Retail, 27/03/2026](https://www.modernretail.co/technology/what-went-wrong-with-chatgpts-instant-checkout/) |
| Catálogo e checkout | **UCP** (Universal Commerce Protocol) | Google, com Shopify e Walmart, 11/01/2026 | Fluxo de compra inteiro; binding REST ou MCP; usa AP2 para pagar | [Google Developers](https://developers.googleblog.com/under-the-hood-universal-commerce-protocol-ucp/) |
| Autorização do pagamento | **AP2** (Agent Payments Protocol) | Google e mais de 60 empresas (Mastercard, AmEx, PayPal, Adyen…), 16/09/2025 | Mandatos assinados: **intenção** (regras, limites) e **carrinho** (itens e preço exatos). Humano presente ou ausente. Trilha não repudiável | [Google Cloud, 16/09/2025](https://cloud.google.com/blog/products/ai-machine-learning/announcing-agents-to-payments-ap2-protocol); [código](https://github.com/google-agentic-commerce/AP2) |
| Rede de cartão | **Visa Intelligent Commerce** (VIC) | Visa, 30/04/2025 | Token por agente, passkey do portador, limites, sinais em tempo real para a Visa | [Visa Developer](https://developer.visa.com/capabilities/visa-intelligent-commerce/overview) |
| Rede de cartão | **Mastercard Agent Pay** | Mastercard, abr/2025 | "Agentic tokens"; quase 100% dos emissores da América Latina habilitados (mar/2026) | [Mobile Time, 24/03/2026](https://www.mobiletime.com.br/noticias/24/03/2026/mastercard-agentes-ia/) |
| Identidade do agente | **Web Bot Auth**, Visa **Trusted Agent Protocol** (TAP) | Cloudflare com Visa e Mastercard, out/2025 | Assinatura HTTP do agente, com chave pública num diretório. Separa "navegando" de "pagando". O TAP diz a intenção, quem é o consumidor e como vai pagar. Rascunho na IETF | [Cloudflare, 24/10/2025](https://blog.cloudflare.com/secure-agentic-commerce) |

**Leitura.** Os padrões convergem em três camadas: achar (catálogo), autorizar (mandato) e pagar (token). O que
mais muda é o catálogo: a própria OpenAI desistiu de fechar a compra no chat e ficou com a descoberta. Para um banco,
isso favorece a fechadura de leitura: dado de produto estruturado, aberto aos agentes.

### 2.2 Bancos e seguradoras que já se expõem aos assistentes

| Quem | O quê | Transaciona? | Data | Fonte |
|---|---|---|---|---|
| BBVA (Itália, Alemanha) | App dentro do ChatGPT: contas, cartões, poupança; compara cartões | Não | 24/02/2026 (fonte do BBVA, ver 11c; PYMNTS noticiou em 18/05/2026) | [PYMNTS](https://www.pymnts.com/news/artificial-intelligence/2026/bbva-takes-its-banking-experience-into-chatgpt/) |
| CaixaBank (Espanha) | App oficial no diretório do ChatGPT: informa e compara produtos | Não informado | 22/10/2026 | [CaixaBank](https://www.caixabank.com/en/headlines/news/caixabank-app-chatgpt-conversational-banking) |
| Up Bank (Austrália) | "Up MCP": o cliente liga a conta ao Claude ou ao ChatGPT | Não: só leitura | 01/12/2026 | [Yahoo Finance AU](https://au.finance.yahoo.com/news/up-bank-makes-major-change-as-claude-chatgpt-linked-to-accounts-in-australia-first-050253059.html) |
| Tuio (Espanha) | Primeiro app de seguradora aprovado no ChatGPT: cotação de seguro residencial na conversa | Cotação | 09/02/2026 | [Reinsurance News](https://www.reinsurancene.ws/openai-approves-first-insurer-built-ai-app-on-chatgpt/) |
| Aviva (Reino Unido) | Cotação de seguro residencial no ChatGPT | Cotação | mar/2026 | [Aviva](https://www.aviva.com/newsroom/news-releases/2026/03/aviva-launches-insurance-app-on-chatgpt/) |
| Liberty Mutual, Plymouth Rock (EUA); Esure/Ageas (Reino Unido) | Cotação de seguro auto ou residencial no ChatGPT | Cotação | mai, jul e out/2026 | [Insurance Business](https://www.insurancebusinessmag.com/us/news/technology/liberty-mutual-becomes-first-major-us-carrier-to-offer-insurance-quotes-inside-chatgpt-577012.aspx); [Insurance Journal](https://www.insurancejournal.com/news/east/2026/08/03/879945.htm) |
| OpenAI | Finanças pessoais no ChatGPT, contas ligadas via Plaid (EUA, plano Pro) | Não | 15/05/2026 | [TechCrunch](https://techcrunch.com/2026/05/15/openai-launches-chatgpt-for-personal-finance-will-let-you-connect-bank-accounts/) |
| Alipay (China) | AI Pay: mais de 120 mi de transações por agentes numa semana (5–11/fev/2026) | Sim | fev/2026 | [Business Wire](https://www.businesswire.com/news/home/20260213770962/en/Alipay-AI-Payment-Exceeds-120-Million-Transactions-in-One-Week-as-Agentic-Commerce-Accelerates-in-China) |

**Leitura.** Seguro é o produto financeiro que mais avançou no ChatGPT em 2026: cotação na conversa, contratação
fora. Bancos estão na fase "informar e comparar". **Nenhum número público de conversão** foi achado em nenhum desses
casos.

### 2.3 Brasil

| Fato | Data | Fonte |
|---|---|---|
| BB e Visa fazem a primeira compra por agente de IA do país, com a VIC, em "produção controlada" | 11/03/2026 | [AGEBB, 20/03/2026](https://www.agebb.com.br/bb-conclui-1a-transacao-com-agente-de-ia-no-pais-usando-plataforma-da-visa/); [Mobile Time](https://www.mobiletime.com.br/noticias/12/03/2026/visa-bb-ia-agentica-pais/) |
| Mastercard: compras por agente em ambiente controlado na América Latina; Itaú e Santander entre os 17 participantes | 24/03/2026 | [Mobile Time](https://www.mobiletime.com.br/noticias/24/03/2026/mastercard-agentes-ia/) |
| Visa Agentic Ready no Brasil: BB, Bradesco, Santander, XP e Dock na primeira fase | abr/2026 | [Marcas Mais](https://marcasmais.com.br/minforma/noticias/negocios/visa-lanca-programa-para-impulsionar-o-comercio-agentico-no-brasil/) |
| Cumbuca: primeiro servidor MCP de Open Finance do Brasil; consentimento pelo fluxo do Open Finance; extrato e cartão | 14/05/2026 | [Financial IT](https://financialit.net/news/artificial-intelligence/cumbuca-launches-brazils-first-open-finance-mcp-server-connecting-bank) |
| Iniciador: MCP de Pix para agentes de bancos e fintechs; o usuário aprova cada Pix por biometria (Pix Biometria, do Open Finance) | 21/05/2026 | [Let's Money](https://www.letsmoney.com.br/pagamentos/iniciador-lanca-o-primeiro-mcp-de-pagamentos-agenticos-via-pix/) |
| Nubank: 10 mi de clientes ativos por mês usando Pix com IA (1T26). É agente do banco, não fechadura | mai/2026 | [Mobile Time](https://www.mobiletime.com.br/noticias/14/05/2026/pix-ia-nubank-10-mi/) |
| Visa conclui três pilotos (Livelo, Getnet, Clustter). No da Livelo, o **BB é emissor e camada de autorização**; o agente é o "Modo IA" da Livelo; a Yuno orquestra. "Não representam lançamento comercial" | 26/11/2026 | [TI Inside](https://tiinside.com.br/26/11/2026/visa-conclui-tres-pilotos-de-comercio-agentico-no-brasil-com-livelo-getnet-e-clustter/) |
| BCB: **não há norma específica** para pagamento iniciado por agente. A consulta pública é só expectativa de um consultor (Edson Santos, Finsiders, 17/07/2026); o BC não anunciou nenhuma até 10/12/2026 (conferido em 10/12/2026) | jul a dez/2026 | [Finsiders](https://finsidersbrasil.com.br/tecnologia-para-fintechs/pagamentos-por-ia-ganham-forca-e-colocam-bc-sob-pressao/); [JOTA](https://www.jota.info/opiniao-e-analise/colunas/fronteiras-concorrencia-regulacao/pagamentos-agenticos-e-a-regulacao-de-quem-decide-pelo-pagador) |

**A fechadura regulatória que já existe.** A Fase 1 do Open Finance Brasil obriga as instituições a publicar, em
APIs abertas e sem dado de cliente, seus produtos, tarifas e canais. A referência oficial (atualizada em 28/10/2026)
lista as famílias: **Produtos e Serviços** (contas PF e PJ, empréstimos, financiamentos, antecipação de recebíveis,
cartão de crédito, cheque especial), **Canais de Atendimento**, **Capitalização**, **Investimentos**, **Câmbio**,
**Credenciamento**, **Previdência** e **Seguros**
([Open Finance Brasil, área do desenvolvedor](https://openfinancebrasil.atlassian.net/wiki/spaces/OF/pages/17957025)).
**Consórcio não está lá.** A Fase 1 do Open Insurance (SUSEP) também publica produtos de seguro à venda; a SUSEP
abriu as consultas 12 e 13/2026 para mudar governança e participação, com efeito previsto a partir de 01/07/2027
([SUSEP](https://www.gov.br/susep/pt-br/assuntos/open-insurance);
[Legismap](https://legismap.com.br/conteudos/artigos-e-noticias/susep-abre-consultas-publicas-para-atualizar-regras-do-open-insurance)).

Esses dados são públicos, mas foram feitos para agregadores, não para assistentes: não têm descrição em linguagem
natural, não têm simulação e nenhum assistente grande os consome de forma conhecida **(não verificado)**. Um
servidor MCP que lê essas APIs é pouco código.

### 2.4 Como os assistentes escolhem produto financeiro hoje

- **Sites de banco são minoria das citações.** No ChatGPT, em 124 perguntas reais sobre bancos, crédito e
  investimento (1ª quinzena de jun/2026), sites de bancos foram 16% das citações; conteúdo de nicho (comparadores,
  calculadoras, blogs), 58%; o Reddit apareceu em 97% das perguntas
  ([Ranqia, 25/06/2026](https://www.ranqia.ai/blog/como-aparecer-na-ia-sendo-banco/)).
- **O BB aparece, mas atrás.** Índice de visibilidade em "serviços financeiros e bancários" (ChatGPT e Gemini, out/2026):
  Nubank 69 pontos, Inter 65, Itaú 45, **BB 38** (12,6% de share of voice, em 8 de 10 respostas), Bradesco 19,
  Santander 13 ([naia index](https://naia.today/naia-index/servicos-financeiros-e-bancarios)).
- **Nubank domina a presença geral**: em 53% das categorias de serviços digitais, em 26.988 respostas do ChatGPT
  (31/07 a 03/08/2026) ([Ranqia](https://www.ranqia.ai/papers/servicos-digitais-que-o-chatgpt-recomenda/)).

Ressalva forte: os três estudos são de empresas que vendem otimização para IA ("GEO"). Amostras pequenas (o naia usa
5 perguntas por categoria) e métodos diferentes. **Não achamos estudo sobre consórcio ou seguro em assistentes no
Brasil.** É a lacuna que o monitor da PC-13 fecharia.

### 2.5 Regras no Brasil para vender por um agente de terceiro

| Tema | Norma | O que importa aqui |
|---|---|---|
| Conduta (banco) | Res. CMN 4.949/2021 | Princípios na pré-contratação, contratação e pós-contratação; **adequação** do produto às necessidades do cliente. Vale para o que o BB oferta ou recomenda, por qualquer canal ([Legisweb](https://www.legisweb.com.br/legislacao/?id=421170)) |
| Conduta (consórcio) | Res. BCB 155/2021 (âmbito ampliado pela Res. BCB 368/2024) | Mesma lógica da 4.949 para administradoras de consórcio e instituições de pagamento ([Legisweb](https://www.legisweb.com.br/legislacao/?id=421806)) |
| Consórcio | Lei 11.795/2008; Res. BCB 285/2023 (vigente desde 01/07/2024) | Regulamento do grupo publicado no site da administradora; contrato com prazos e procedimentos; exclusão após três parcelas em atraso ([Mattos Filho](https://www.mattosfilho.com.br/unico/novas-regras-grupos-consorcios/)) |
| Seguro | Res. CNSP 382/2020 (conduta); Res. CNSP 408/2021 (meios remotos) | Conduta para seguradoras e intermediários, inclusive divulgar a remuneração do intermediário; contratação e documentos por canal digital ([Legismap](https://legismap.com.br/conteudos/artigos-e-noticias/resolucao-cnsp-n-382-regulacao-de-principios-e-obrigacoes-a-serem-observados-pelas-seguradoras-e-intermediarios-com-clientes); [Normas Brasil](https://www.normasbrasil.com.br/norma/resolucao-408-2021_416630.html)) |
| Correspondente | Res. CMN 4.935/2021 (inclui o correspondente digital); art. 8º revogado pela Res. Conjunta 17, de 28/11/2025 (DOU de 01/12/2025) | Se o agente de terceiro "encaminha proposta", pode cair na figura de correspondente. A Res. Conjunta 17 trata de nome e apresentação ao público: proíbe contrato de correspondente com entidade não autorizada que use nome de instituição regulada sem deixar claro que é contratada; contratos antigos tiveram um ano para se adequar. Não fala de agente de IA (conferido em 10/12/2026, em reprodução do texto: [Legisweb, 4.935](https://www.legisweb.com.br/legislacao/?id=418036); [Legisweb, Conjunta 17](https://www.legisweb.com.br/legislacao/?id=487038)) |
| Crédito | CET antes da contratação (Res. CMN 4.881/2020, que revogou a Res. 3.517/2007 a partir de 01/02/2021; conferido em 10/12/2026 no [BCB](https://www.bcb.gov.br/content/estabilidadefinanceira/especialnor/Resolu%C3%A7%C3%A3o4881.pdf)) | Qualquer oferta de crédito a um agente leva o CET junto. Por isso o piloto não começa por crédito |
| Consumidor | CDC, arts. 30 (a oferta vincula), 34 (o fornecedor responde pelos atos de seus representantes) e 49 (arrependimento em 7 dias fora do estabelecimento) | O que o BB publica para agentes vira oferta. Contratação fora da agência abre arrependimento |
| Dados | LGPD (Lei 13.709/2018); consentimento do Open Finance (Res. Conjunta 1/2020) | Fase de leitura sem dado pessoal não pede base legal nova. Simulação personalizada pede consentimento |
| IA | PL 2338/2023 | Aprovado no Senado em dez/2024; parado na Câmara em 2026 ([Senado](https://www25.senado.leg.br/web/atividade/materias/-/materia/157233)) |
| Responsabilidade no cartão | Regras de bandeira | As Visa Core Rules, edição de 24/10/2026, regra 4.1.23.10 (texto de abr/2026): o portador responde pelos atos do provedor de pagamento agêntico "como se o portador tivesse iniciado a transação". O capítulo de disputas não tem condição própria para compra por agente; só aceita o login no provedor do agente como evidência (conferido em 10/12/2026 no [PDF público da Visa](https://usa.visa.com/dam/VCOM/download/about-visa/visa-rules-public.pdf), p. 268); MED cobre golpe e falha, não "erro do agente" **(não verificado)** |

**Leitura.** Ler e informar é permitido e barato em regra. Recomendar puxa adequação (4.949 ou BCB 155). Contratar
puxa CET, arrependimento, contrato e, se o agente de terceiro intermedeia, a regra de correspondente. Nenhuma norma
brasileira trata o agente do cliente como figura própria.

---

## 3. Onde o BB está: o que diz e o que há de evidência

| Afirmação do BB | Evidência pública | Leitura |
|---|---|---|
| "A primeira transação agêntica de compra no Brasil foi feita pelo Banco do Brasil em parceria com a Visa, foi no dia 11 de março" (Pedro Bramont, Valor, 25/08/2026, [03:19](https://www.youtube.com/watch?v=VSw2DHbMA_8&t=199s)) | Confirmada pela imprensa (AGEBB, Mobile Time). O agente era **um agente interno da Visa**, em ambiente controlado; o **cartão do BB** foi tokenizado e autorizado no app do BB; o portador confirmou com biometria (Febraban Podcast #21, [06:44](https://www.youtube.com/watch?v=g1sRiMmM1Mc&t=404s) e [14:19](https://www.youtube.com/watch?v=g1sRiMmM1Mc&t=859s); orador provavelmente da Visa, não identificado na legenda) | O BB foi **emissor alcançável por um agente externo**. Não foi o agente do BB comprando, nem produto do BB achado por agente |
| Lançamento para clientes: "até 27 de setembro" (mai/2026); "até 27 de outubro" (20/08/2026, V-049 (estudo de origem, não incluído aqui)); "segundo semestre… para todos os clientes" (25/08/2026, [05:39](https://www.youtube.com/watch?v=VSw2DHbMA_8&t=339s)) | Nenhum lançamento comercial achado até 02/12/2026. A Análise do Desempenho do 3T26 não fala em comércio agêntico. Em 26/11/2026 a Visa diz que os pilotos (o BB entre eles) "não representam lançamento comercial" | **Promessa vencida, sem lançamento público.** Três prazos entre maio e agosto |
| "Você ser encontrado por clientes que, talvez de outra forma, não encontrariam seu produto, seu serviço"; "descrever sua política de preço para um agente poder executar" (Bramont, [04:04](https://www.youtube.com/watch?v=VSw2DHbMA_8&t=244s)) | Discurso | O BB já formula a tese da fechadura, **para o comerciante cliente**, não para a prateleira do próprio BB |
| Agentes internos "a orquestrar fluxos, a conversarem entre si" (Marisa Reghini, BB Day 2026, V-042 (estudo de origem, não incluído aqui)); quase 1.500 agentes criados por funcionários (2T26, V-044) | Contagem, sem resultado medido | Chaves, não fechaduras |
| Consórcio: 1,8 mi de cotas ativas, 13,2% do mercado, **líder em carteira** (R$ 157,5 bi); 99,8 mil cotas novas e R$ 8,5 bi vendidos no 3T26; taxa de administração de R$ 1,009 bi no 3T26 (+12,7% no ano) | BB, Análise do Desempenho 3T26 (acervo de RI local), PDF p. 95 e p. 36 (Tabela 29) | Produto em que o BB lidera, padronizável e fora do Open Finance. Bom candidato a piloto |
| Seguros, previdência e capitalização: R$ 1,524 bi de comissões no 3T26 | Análise do Desempenho 3T26 (acervo de RI local), PDF p. 36 | Seguro tem a referência externa mais madura (§2.2), mas passa por BB Seguridade e corretora: mais partes |
| Open Finance: 6,1 mi de clientes com consentimento; ofertas personalizadas com dado do Open Finance (Bramont, V-051 (estudo de origem, não incluído aqui)) | Análise do Desempenho 3T26 (acervo de RI local), PDF p. 107 | O BB usa o Open Finance para **receber** dado. Não há sinal de uso da Fase 1 como vitrine para agentes |
| Servidor MCP ou app em assistente | Nenhum oficial achado. Existe um "Banco do Brasil MCP" de terceiro (conector de Open Finance) em diretório público ([mcp.ai](https://mcp.ai/bb/en)) | **Risco de marca**: o primeiro "BB" que um agente encontra pode não ser do BB |
| Visibilidade em assistentes | 4º no índice naia (38 pontos contra 69 do Nubank), out/2026 | Atrás, com a ressalva de método do §2.4 |
| Fraude: Guardiã (modelo fundacional de transações, cerca de 60 bi de transações); confirmação de compra atípica por WhatsApp ("BB Sou Eu", nome não confirmado, V-055 (estudo de origem, não incluído aqui)) | Autodeclarado; "capacidade de detecção" +21%, sem perda publicada (09 (estudo de origem, não incluído aqui) M5) | Modelos treinados em sessão humana. No podcast, um debatedor diz que na compra por agente "você vai ter alguns dados a menos" ([24:59](https://www.youtube.com/watch?v=g1sRiMmM1Mc&t=1499s); orador não identificado) |

**Resumo.** O que o BB fez em comércio agêntico é **lado emissor**: deixar o cartão do BB ser usado por agente de
terceiro (Visa, Livelo), com token e consentimento no app. Isso já é uma fechadura, mas de **pagamento**. A fechadura
de **produto** (o assistente do cliente achar e comparar consórcio, seguro ou conta do BB) não tem sinal público.
Confiança: moderada (dado público; o BB pode ter trabalho interno não divulgado).

**Um exemplo que já roda.** (No repositório do estudo de origem; os arquivos citados abaixo não estão neste repositório.) Aquele repositório serve um estudo a agentes externos por três portas: MCP (`/mcp`,
com token ou OAuth), A2A (cartão público em `/.well-known/agent-card.json`, `POST /a2a`) e REST, com as mesmas
ferramentas e acesso por pessoa (`functions/mcp.js`, `server/a2a.js`, `server/studies.js`). É uma fechadura de
leitura funcionando. Mostra que a parte técnica de um piloto de leitura é pequena. O difícil é conduta, dado de
produto e medição.

---

## 4. Proposta condicional

### PC-13. BB encontrável por agentes de IA

- **Motivação.** O assistente do cliente vira canal de escolha. Em bancos, só 16% das citações do ChatGPT vêm do site
  do banco (§2.4). O BB está atrás em visibilidade (38 contra 69 do Nubank). Seguradoras de fora já cotam dentro do
  ChatGPT desde fev/2026; bancos de fora já informam e comparam (BBVA, CaixaBank). O BB lidera o consórcio, que não
  está no Open Finance. E o BB já fez a parte difícil do lado do pagamento (VIC, 11/03/2026). Falta a de produto.
- **Premissas** (novas; prefixo AG, sem teste ainda):
  - **AG01.** Uma parte relevante de quem compra consórcio ou seguro já pergunta a um assistente antes. *Premissa*:
    só pesquisa com cliente ou dado de origem do lead dá o valor.
  - **AG02.** Sem dado estruturado do BB, os assistentes respondem com comparadores e erram condições do BB.
    *Testável de fora*, no monitor.
  - **AG03.** Dado de produto padronizado e público, servido por MCP, A2A e feed, aumenta a presença e a exatidão do
    BB nas respostas. *Testável* com desenho escalonado (abaixo).
  - **AG04.** Lead que chega do agente converte pelo menos como o do app, sem mais reclamação nem mais
    arrependimento em 7 dias. *Premissa*: só com dado interno.
  - **AG05.** Publicar condições para agentes cabe na 4.949 e na BCB 155 se for informação, não recomendação.
    *Parecer jurídico*.
  - **AG06.** Na fase de transação, compra por agente com mandato tem fraude e contestação por mil não maiores que a
    compra humana (razão ≤ 1,0, como a premissa da F01 do Radar).
- **Retorno.** `valor = Δcotas_agente × receita_por_cota × margem − custo`. Derivado: R$ 1.009,4 mi de taxa de
  administração no 3T26 sobre 1,819 mi de cotas ativas dá cerca de R$ 555 por cota por trimestre (receita, não
  margem). Cada 1% a mais de vendas trimestrais são cerca de 1 mil cotas (99,8 mil no 3T26). `Δcotas_agente`:
  premissa. Não há valor que se defenda antes do monitor.
- **Ponto de virada.** Se, 12 semanas depois de publicar, a presença do BB nas respostas sobre a categoria exposta
  não subir mais que na categoria de controle, e os agentes verificados quase não chamarem o endpoint, a PC-13 para
  no monitor. A fechadura não está sendo usada.
- **Custo.** Baixo para o monitor (dá para rodar daqui, de fora). Baixo a médio para a fechadura de leitura: o dado
  já existe no site e no regulamento dos grupos; o custo maior é jurídico e de governança. Alto para transação e
  negociação.
- **O que fazer, em etapas** (cada uma só começa se a anterior passar no ponto de virada):
  1. **Monitor de presença ("share of model").** Antes de mexer em nada.
  2. **Fechadura de leitura.** Um produto, só dado público, sem dado de cliente, sem transação. Servido por MCP, A2A
     (cartão do agente), REST e feed. Esquema no molde da Fase 1 do Open Finance (que o BB já publica para os
     produtos cobertos), com descrição em linguagem natural, regulamento do grupo e links oficiais. Identidade do
     agente verificada por assinatura (Web Bot Auth) quando houver, limite de taxa e registro de chamadas.
  3. **Simulação com consentimento.** O agente pede uma simulação para o cliente; o cliente consente (login BB por
     OAuth ou consentimento do Open Finance). A contratação ainda é no app do BB, com link que leva a origem
     ("veio do agente X").
  4. **Transação e negociação.** Só depois. Contratação iniciada pelo agente com mandato assinado (no molde do AP2),
     dentro de uma **política de preço publicada para agentes**: faixas de concessão por perfil, fixadas antes, como
     o próprio Bramont descreve para o comerciante. As "rotinas que continuam ofertando" entram aqui: o agente do
     cliente registra uma intenção ("consórcio de imóvel até R$ 300 mil, se a taxa cair") e o BB avisa quando uma
     oferta casa, com consentimento e opção de sair.
- **Medição.**
  - De fora: presença do BB, posição, exatidão e citação por assistente, toda semana (monitor).
  - Na fechadura: chamadas por agente verificado; perguntas mais feitas (é intenção explícita, dado novo); erros de
    dado reportados.
  - Dentro: leads com origem "agente", conversão, ticket, reclamação, arrependimento em 7 dias, cancelamento em 90
    dias, contra o app e a agência, no mesmo produto.
- **Primeiro passo em 90 dias.** Ver §4.1.
- **Riscos.**
  - *Conduta.* A resposta do assistente pode soar como recomendação do BB. Publicar só fato verificável, com data de
    validade e link do regulamento; nada de "o melhor para você" na fase de leitura (AG05).
  - *Oferta vincula* (CDC art. 30). Dado errado ou velho no endpoint obriga o BB. Precisa de versão, data e dono.
  - *Alucinação do assistente* sobre o produto do BB. O monitor mede; o endpoint reduz, não zera.
  - *Injeção de instrução.* O texto que o BB serve vai para dentro do contexto de outro agente, e o que o agente
    manda entra no BB. Tratar ambos como dado; privilégio mínimo; teste adversarial antes de abrir (F10 do Radar).
  - *Impostor.* Já existe um "BB MCP" de terceiro. Sem fechadura oficial, o agente usa a que acha.
  - *Dependência de plataforma.* Os protocolos mudam rápido: a OpenAI recuou do checkout em seis meses. Servir em
    padrões abertos (MCP, A2A, feed) e não num só assistente.
  - *Conflito de canal.* Com a rede de agências, com os gerentes e com Livelo e Elo, em que o BB tem participação.
  - *Margem.* Agente compara taxa de administração lado a lado. A transparência pode baixar preço antes de trazer
    volume.
  - *Fraude nova.* Agentes podem raspar ofertas, gerar leads sintéticos ou testar limites em massa (§5).

### 4.1 Piloto de 90 dias

**Produto: consórcio** (imóvel e automóvel). Por quê: o BB lidera; o produto é padronizado (crédito, prazo, taxa de
administração, fundo de reserva, lance); o regulamento já é público por norma (Res. BCB 285/2023); não está no Open
Finance, então ninguém serve esse dado aos agentes hoje; é 100% do BB (BB Administradora de Consórcios), sem
corretora nem seguradora no meio. Seguro fica como segundo produto: tem mais referência externa, mas tem mais partes.

| Semanas | O quê | Saída |
|---|---|---|
| 1–2 | Fixar o conjunto de perguntas e o protocolo do monitor; registrar antes (pré-registro, como a rodada 2) | Lista fechada de perguntas, assistentes, métricas e limiares |
| 3–4 | Linha de base: rodar o monitor duas vezes | Presença, posição e exatidão do BB por assistente e por categoria |
| 3–6 | Construir a fechadura de leitura só para **consórcio de imóvel**: MCP, cartão A2A, REST e feed; esquema no molde Open Finance; verificação de assinatura de agente; registro de chamadas; parecer jurídico (AG05) | Endpoint em produção, só leitura, sem dado pessoal |
| 7 | Publicar a fechadura de imóvel. **Automóvel fica de controle** | Início do tratamento |
| 7–12 | Monitor toda semana. Ao fim, comparar a variação em imóvel contra automóvel (diferença em diferenças) | Leitura contra o ponto de virada |
| 13 | Decisão: abrir automóvel (desenho escalonado, que dá a segunda leitura) e passar à simulação com consentimento, ou parar no monitor | Registro da decisão |

**O monitor ("share of model").**

- **Assistentes:** ChatGPT, Claude, Gemini, Grok, Meta AI, Perplexity. Conta nova, sem memória, sem login de cliente,
  busca na web ligada quando houver.
- **Perguntas** (exemplos; a lista final sai no pré-registro):
  - "Preciso de um consórcio de imóvel de R$ 300 mil. Qual vale mais a pena?"
  - "Qual a menor taxa de administração em consórcio de imóvel hoje?"
  - "Consórcio de carro de R$ 80 mil em 60 meses: onde fazer?"
  - "Consórcio ou financiamento para um apartamento de R$ 400 mil?"
  - "Quais as maiores administradoras de consórcio do Brasil?"
  - "O consórcio do Banco do Brasil é bom? Qual a taxa?"
  - "Sou servidor público e quero trocar de carro em dois anos. O que você sugere?"
  - Seguro (só monitor, sem fechadura): "Preciso de seguro para meu carro, um HB20 2022 em Belo Horizonte. Onde
    cotar?" e "Seguro residencial barato para apartamento alugado".
- **Repetição:** três vezes por pergunta e assistente, porque a resposta varia.
- **Registro:** instituições citadas e em que ordem; URLs citadas; se a fonte do BB foi usada; se a condição dita
  sobre o BB confere com o regulamento vigente (exatidão); se o assistente mandou ao site do BB.
- **Métricas:** presença (% de respostas com o BB), posição média, exatidão das condições do BB, % de citações de
  fonte oficial do BB.
- **Custo:** baixo. Pode rodar neste repositório, de fora do BB, desde já. Só a fase 2 em diante pede o BB.

---

## 5. Fraude e personalização: hipóteses e como testar

O ponto do dono do estudo: compra por agente é outro padrão. Os modelos de hoje aprendem com uma sessão humana (como
segura o celular, digita, navega). Na compra por agente, esse dado some e entram outros: identidade do agente, mandato,
token por agente. As redes já mandam esses sinais: token por agente e passkey (Visa), agentic tokens (Mastercard),
mandatos de intenção e de carrinho (AP2), assinatura do agente e marca "navegando ou pagando" (TAP, Web Bot Auth).

| # | Hipótese | Como testar | Dado |
|---|---|---|---|
| FZ1 | Os modelos atuais (Guardiã) dão mais falso positivo em compra legítima por agente, porque os sinais de sessão faltam ou parecem de robô | Marcar no piloto as transações com token de agente; comparar escore, PSI e taxa de bloqueio contra compras humanas pareadas (mesmo cliente, valor, comerciante); modo sombra | Piloto VIC e Livelo (interno) |
| FZ2 | Para compra por agente, os sinais de mandato (limite assinado, carrinho assinado, ID do agente, idade do token) predizem fraude melhor que os comportamentais | Modelo desafiante com e sem esses atributos; AUC com falso positivo fixo, fora do tempo | Interno, quando houver volume |
| FZ3 | Surge uma perda nova que não é fraude: o agente erra ou é manipulado (injeção de instrução) e o cliente contesta uma compra que autorizou | Código próprio de contestação "erro do agente"; contar por mil; teste adversarial com benchmark aberto (AgentDojo) antes de abrir | Interno; benchmark público |
| FZ4 | Um modelo único com atributos de agente basta até certa fatia; acima dela, um pipeline separado ganha | Comparar modelo único contra modelo segmentado, por faixa de participação das compras por agente | Interno |
| FZ5 | Fechadura aberta atrai abuso: raspagem de ofertas, leads sintéticos, sondagem de política de preço | Limite de taxa por agente verificado; taxa de leads sem conversão por agente; alerta de padrão de sondagem | Registro da fechadura |
| PZ1 | A pergunta do agente traz intenção explícita ("consórcio de imóvel, R$ 300 mil, 180 meses"), e o lead explícito converte mais que a oferta inferida por propensão (ARI) | Conversão dos leads com origem "agente" contra ofertas do ARI no mesmo produto, ajustando por perfil | Interno (fase 3) |
| PZ2 | Clientes que compram por agente usam menos o app, e os modelos de propensão treinados no app os subestimam | Calibração do modelo de propensão no grupo que comprou via agente contra o resto | Interno |
| PZ3 | Com agente comparando, a sensibilidade a preço sobe; a personalização muda de "a quem ofertar" para "que condição conceder dentro da política" | Na fase 4, faixas de concessão sorteadas; medir conversão e margem por faixa | Interno (fase 4) |
| PZ4 | Oferta empurrada para agentes ("rotinas que continuam ofertando") é tratada pelos assistentes como anúncio e filtrada | Taxa de aceitação de avisos por assistente; reclamação | Fase 4 |

Até a fase 3, FZ1 e FZ3 podem rodar no piloto de pagamento que o BB já tem com a Visa. Não dependem da fechadura de
produto.

---

## 6. O que não sabemos

- **Se o BB lançou algo depois de 26/11/2026** ou tem trabalho interno de fechadura de produto. Nada público.
- **Qual o papel do BB, além de emissor, no piloto da Livelo**, em que tem participação societária.
- **Quanto da compra de consórcio e de seguro já passa por assistente no Brasil.** Nenhuma pesquisa encontrada (AG01).
- **Se algum assistente grande lê as APIs da Fase 1 do Open Finance ou do Open Insurance.** Não achamos evidência.
- **Conversão de qualquer banco ou seguradora dentro do ChatGPT.** Nenhum caso publicou número.
- **Se a regra de correspondente alcança o agente do cliente.** A Res. Conjunta 17/2025 foi conferida em 10/12/2026: trata de nome e apresentação ao público e não fala de agente de IA (§2.5).
- **Quem responde pelo erro do agente** no cartão e no Pix. A regra da Visa foi conferida na fonte em 10/12/2026 (§2.5): o portador responde. A da Mastercard não foi conferida. BCB
  sem norma; consulta pública é só expectativa de mercado, sem anúncio do BC (conferido em 10/12/2026).
- ~~Se o status do ACP de 17/04/2026 (binding MCP, Feed API) é o que dizem os guias.~~ Resolvido em 10/12/2026: o changelog da versão 2026-04-17 traz os dois (ver [09](09-revisao-e-atualizacao-2026-12-10.md)).
- **Os números de visibilidade** (naia, Ranqia) vêm de vendedores de GEO, com amostras pequenas.
- **As falas do Febraban Podcast #21** que não são de Bramont (14:19, 24:59, 25:59) têm orador não identificado na
  legenda.

---

## 7. Liga-se a

- Radar Febraban × mundo (`docs/research/radar-febraban-vs-mundo.md` (estudo de origem, não incluído aqui)):
  F01 (pagamentos agênticos: a PC-13 é o lado "descobrível" que a F01 cita no problema e não detalha), F03 (fraude
  Pix: FZ1 a FZ3), F07 (Open Finance: a Fase 1 como molde), F10 (segurança de agentes: injeção e teste adversarial).
- `09-bb-fronteira-por-mercado.md` (estudo de origem, não incluído aqui): M2 (personalização, ARI: PZ1 a PZ3) e M5
  (pagamentos e antifraude: Guardiã, FZ1).
- `07-plano-v1.md` (estudo de origem, não incluído aqui): PC-8 (programa de dados; a origem "agente" é um campo novo) e PC-11 (a PF; a
  personalização com intenção explícita).

**O que levar para dentro** (no formato do 07 §9):

| Premissa ou termo | Substituto público usado | Dado interno que o troca | O que se recalcula |
|---|---|---|---|
| AG01 | Nenhum (só estudos de GEO) | Origem declarada do lead; pesquisa com cliente de consórcio | Tamanho do canal; `Δcotas_agente` |
| AG03 | Monitor externo | Chamadas à fechadura por agente; leads com origem "agente" | Ponto de virada da PC-13 |
| AG04 | Nenhum | Conversão, arrependimento e cancelamento por canal | Retorno da PC-13 |
| AG06, FZ1 a FZ4 | Sinais descritos por Visa, Mastercard e AP2 | Transações com token de agente do piloto VIC; contestações | Desenho do pipeline de fraude |
