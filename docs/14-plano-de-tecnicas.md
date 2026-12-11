# 14. Plano de técnicas: o que a leitura dos artigos sustenta

Data: 11/12/2026. Este plano junta três leituras feitas por agentes de leitura, com o texto completo de cada uma em `docs/leituras/`:

| Leitura | Arquivo | Cobertura |
|---|---|---|
| GEO e medição | [`leituras/geo-e-medicao.md`](leituras/geo-e-medicao.md) | 26 artigos lidos em texto completo, 17 repositórios |
| Comércio agêntico e protocolos | [`leituras/comercio-agentico-e-protocolos.md`](leituras/comercio-agentico-e-protocolos.md), com fichas em `notas-seguranca.md` e `notas-protocolos.md` | artigos, bancadas e 10 protocolos; a seção 0 diz o que foi lido de cada item |
| Automação dos apps | [`leituras/automacao-dos-apps.md`](leituras/automacao-dos-apps.md) | opções técnicas, termos de uso, fornecedores |

**Como ler os números.** Os números vêm das leituras e trazem a tabela ou seção de origem nos arquivos acima. Um agente reconferiu 12 números centrais no texto-fonte. O responsável por este plano conferiu diretamente um ponto: o arquivo de dados do estudo de JSON-LD (ver 1.2). O resto não foi reconferido um a um. As cláusulas de termos de uso foram lidas por resumo das páginas e precisam ser relidas no link antes de qualquer decisão.

## 1. O que a evidência diz sobre GEO

### 1.1 O que tem evidência convergente

| Alavanca | Evidência | O que fazer |
|---|---|---|
| Responder literalmente à pergunta | 65,5% das não citações são desalinhamento entre a página e a pergunta: falta o termo ou a entidade pedida, ou a intenção diverge (Tian et al.). Reescrita para relevância e frase que declara a resposta são os maiores efeitos em Wan et al. | Página de produto que diz, logo no início e nas palavras do cliente, o que o produto é, para quem serve, quanto custa e quais as condições |
| Cobertura por terceiros | Em consultas bancárias, 64,6% das citações são de sites de terceiros (Chen et al.) | Garantir que comparadores, imprensa e reguladores tenham o dado correto e atual do produto |
| Fatos comparáveis | Com um fato melhor na evidência, a escolha sobe 94 a 100 pontos percentuais; fonte conhecida vence blog anônimo (Żatuchin) | Publicar taxa, custo e condição em forma comparável, com data |
| Posição no contexto | O primeiro listado vence em 378 de 384 respostas (Żatuchin) | Não é controlável direto; é o motivo para medir posição, e não só presença |
| Tom | Texto autoritativo, com cara de anúncio, escassez ou exclusividade piora a recomendação | Texto descritivo, sem apelo de venda |

### 1.2 O que não se sustenta

- **O ganho do artigo original de GEO ("até 40%").** Veio de GPT-3.5 com cinco fontes fixas no prompt, e as estatísticas e fontes acrescentadas eram inventadas pelo reescritor. O C-SEO Bench, com modelos mais novos, acha efeito nulo ou negativo; acrescentar estatísticas piora em 19 de 24 configurações.
- **llms.txt.** A associação com menção em IA some quando se controla a autoridade do domínio (OR 0,53; IC 0,22 a 1,28; n = 91).
- **Dados estruturados (JSON-LD).** Sem evidência causal confiável. O estudo de campo que relata +210% de citações (DOI 10.3390/bdcc10120423) não serve: o arquivo de dados suplementar tem 200 linhas, e não as 630 páginas descritas, e a coluna `SYNTHETIC_DATA` vale `TRUE` em todas. O outro estudo que defende a técnica é só correlacional. Dado estruturado continua útil para o agente que lê por API ou protocolo (seção 3), mas não há prova de que aumente citação.

### 1.3 Onde os estudos discordam

O peso da marca. Pfrommer et al. e Nestaas et al. acham que o nome da marca domina a recomendação. Żatuchin mostra que, havendo fatos comparáveis na evidência, os fatos decidem. A nossa medição pode separar os dois casos: perguntas em que há fato comparável nas páginas trazidas contra perguntas em que não há.

## 2. Técnicas de medição a adotar no monitor

| # | Técnica | De onde vem | O que muda no monitor |
|---|---|---|---|
| M1 | Busca ligada e desligada para cada pergunta | Żatuchin: marcas desafiantes vão de 10,8% a 16,3% com busca | Separa o que vem dos pesos do que vem da busca (a nossa divisão em duas partes) |
| M2 | Mais repetições, com estimativa de cobertura (rarefação, Chao2) | 15 respostas revelam 96% das marcas, mas só 55% das páginas | Duas rodadas bastam para marcas e são poucas para fontes; reportar cobertura estimada junto das contagens |
| M3 | Funil por estágio | Revisão de 183 estudos; Xu et al. | Buscou, trouxe a página, citou, usou. O rastro do ChatGPT já dá os três primeiros |
| M4 | Intervalos por reamostragem das perguntas, com correção de Holm | C-SEO Bench | Toda comparação entre modelos, rodadas ou produtos sai com intervalo |
| M5 | Divisão dos domínios citados em próprio, terceiro e regulador | Chen et al. | Já fazemos parte; padronizar |
| M6 | Verificação das afirmações contra a página citada | Xu et al. (prompts publicados, código MIT) | Mede se o que o assistente diz do produto está certo |
| M7 | Variação de redação da mesma pergunta | Vários; inclui o estilo de delegação | Mede a sensibilidade ao jeito de perguntar |
| M8 | Checagem de robots.txt por rastreador e de bloqueio por CDN | Liu et al. (IMC 2025) | Estende o que fizemos em `docs/12` |
| M9 | Guardar o HTML das páginas trazidas e varrer por texto oculto e instruções ao assistente | Nestaas et al.; E-GEO | Detecta manipulação por terceiros, inclusive contra a marca |

Estabilidade é um achado em si: no AI Overviews, as URLs citadas em dias adjacentes têm sobreposição (Jaccard) de 0,157.

## 3. Comércio agêntico: como agentes escolhem e o que testar

### 3.1 O que os experimentos mostram

- **Posição pesa, e o sinal muda entre versões.** No ACES, o coeficiente da linha de cima é +1,05 no GPT-4.1 e -0,70 no GPT-5.1. O efeito persiste com entrada em JSON.
- **Patrocínio reduz a escolha; selo da plataforma multiplica.** "Sponsored" leva a base de 10% a 8 ou 9%. O selo da plataforma leva a mesma base a 20 a 43%.
- **Instabilidade entre versões.** O mesmo produto vai de 45% a 77%, ou de 25% a 6%, ao trocar a versão do modelo. É a evidência mais direta do risco de "reset" a cada modelo novo.
- **A primeira proposta recebida vence** em 60 a 100% dos casos (Magentic Marketplace); mais opções pioram o resultado em até 65%.
- **Protocolo contra navegação.** Em 300 lojas, o UCP acerta 10 a 11 pontos a mais e responde em 8 a 10 s contra 66 a 68 s, mas não economiza tokens. Estudo pré-registrado; os dados não foram abertos por nós.

### 3.2 Protocolos

- Nenhum protocolo cobre cotação, cadastro (KYC), adequação ao perfil ou contrato. Todos foram desenhados para carrinho de compras.
- Nenhum cita o Brasil ou o Open Finance. Pix aparece uma vez, como item de roteiro do AP2.
- O mandato do AP2 é a peça mais próxima do consentimento de iniciação de pagamento (inferência).
- A identidade do agente converge em assinaturas HTTP (RFC 9421, Web Bot Auth).
- Com commits nesta semana: UCP, A2A, MCP, x402, WebMCP. Sem commits: ACP desde julho, AP2 desde abril, Visa TAP desde outubro de 2025.
- Não foi possível abrir as especificações do Mastercard Agent Pay, do Visa TAP e do NLWeb.

### 3.3 Bancadas a montar

| # | Bancada | Base | Pergunta que responde |
|---|---|---|---|
| B1 | Escolha entre ofertas financeiras em JSON, com posição, selo, preço e marca aleatorizados | Desenho do ACES. O repositório não tem licença: reimplementar | O agente escolhe pela taxa ou pela marca e pela posição? Muda entre versões do modelo? |
| B2 | Cotação entre agentes: agentes de instituições enviam propostas ao agente do cliente | Magentic Marketplace (MIT) | Vale responder primeiro? O agente compara ou fica com a primeira? |
| B3 | Site contra API de dados abertos | Desenho do estudo do UCP, sobre o nosso `dados-abertos/` | Custo e acerto por resposta correta em cada caminho |
| B4 | Venda casada e pop-ups | TrickyArena (sem licença: usar só o desenho) | O agente aceita seguro embutido sem o cliente pedir? |
| B5 | Adequação ao perfil | Conv-FinRe (MIT; amostra pequena, só ações dos EUA) | A recomendação respeita o perfil de risco? |

### 3.4 Riscos

- **Injeção de instruções.** No WASP, o agente é desviado em 17 a 86% dos casos, mas o atacante conclui só 0 a 17%. Com ataque adaptativo (BrowseSafe++), o sucesso médio é de 78,8%, e um detector como filtro reduz pouco (93,6% para 84,2%).
- **Padrões enganosos.** Os agentes caem em média 41% das vezes; o prompt de defesa não resolveu no cenário testado.
- **Em produto real.** No Bing, a página atacante fica 2,5 vezes mais recomendada (Nestaas et al.). Uma página de terceiro pode derrubar um concorrente sem ser citada.
- **Relatórios de fornecedor.** O relatório da Skyfire (45% contra 100% com identidade do agente) não traz amostra nem denominadores. Não usar como evidência.

## 4. Medir os apps de verdade

A API não é o app: marcas parecidas em perguntas diretas, fontes muito diferentes. Um estudo de fornecedor relata 3,1 fontes por resposta na API contra 12,1 no app do ChatGPT. Todos os estudos são de parte interessada, e nenhum cobre o Claude.

**O que os termos de uso dizem, segundo a leitura** (reler a cláusula no link antes de decidir):

| App | Regra | Margem |
|---|---|---|
| ChatGPT | proíbe extrair respostas de forma automática ou programática | nenhuma |
| Claude | proíbe acesso por meios automatizados ou não humanos, salvo com chave de API | nenhuma |
| Gemini | proíbe meios automatizados em desacordo com o robots.txt, que bloqueia as páginas do app | alguma |

Nenhum abre exceção para um agente do usuário operando a conta do próprio usuário. Computer use roda em servidor Linux nas APIs das três empresas, mas usá-lo contra o app de consumo não muda a regra.

**Caminhos**

| Nível | O quê | Custo por rodada (51 perguntas × 3 apps × 3 repetições) |
|---|---|---|
| A. Dentro das regras | API com localização no Brasil, 3 repetições, busca ligada e desligada | menos de US$ 30 |
| A. Dentro das regras | Painel humano numa subamostra de 15 a 20 perguntas: uma conta dedicada por app, conversa nova por pergunta, captura de tela da resposta e das fontes, exportação oficial da conta | horas de trabalho |
| A. Dentro das regras | Dados de IA generativa do Search Console nos sites acompanhados | zero |
| B. Decisão do dono | Comprar a coleta de fornecedor que raspa a interface (não resolve o Claude: todos usam API) | € 189 a US$ 245 por mês |
| B. Decisão do dono | Automatizar contas próprias dedicadas. Viola a letra dos termos da OpenAI e da Anthropic; o risco é perder a conta | US$ 90 a 460 com computer use |
| C. Fora | Contornar CAPTCHA, modo furtivo, proxy de evasão, API interna com cookie, fazenda de contas, automatizar a conta pessoal | |

O painel humano serve para calibrar: mede quanto a API erra em relação ao app na subamostra, e essa correção se aplica à leitura das 51 perguntas.

## 5. Ordem de execução

| Passo | O quê | Depende de |
|---|---|---|
| 1 | M1 a M5 no monitor: busca ligada e desligada, repetições com cobertura, funil, intervalos, classes de domínio | crédito nas chaves para as rodadas |
| 2 | M9 e M8: guardar e varrer as páginas trazidas; robots.txt e CDN | nada |
| 3 | B1: bancada de escolha entre ofertas em JSON, com modelos abertos primeiro | nada |
| 4 | Painel humano de calibração numa subamostra | decisão sobre contas dedicadas e quem digita |
| 5 | B3 e B2: site contra API; cotação entre agentes | passo 3 |
| 6 | M6 e M7: verificação de afirmações e variações de redação | passo 1 |
| 7 | B4 e B5 | passo 3 |

## 6. Efeito sobre as hipóteses de `docs/13`

- **Risco de reset a cada modelo:** reforçado pelo ACES (posição e escolha mudam de sinal entre versões).
- **Banco como API:** o estudo do UCP dá um desenho para testar, e a leitura dos protocolos mostra que nenhum cobre produto financeiro. É espaço aberto, e não caminho pronto.
- **Estilo de delegação:** ainda sem evidência externa direta; fica para M7.
- **llms.txt:** a leitura confirma que não há efeito demonstrado.

## 7. Limites

- Leitura feita por agentes; conferência humana ainda não houve.
- Sete artigos de GEO encontrados e não lidos estão listados no arquivo da leitura.
- Parte dos repositórios não tem licença declarada: usar só o desenho, sem copiar código.
- Os estudos de API contra app são todos de fornecedores.
