# 17. Orientações oficiais, o problema do JavaScript e o laboratório de testes

Data: 11/12/2026. Três coisas registradas aqui: o que os laboratórios recomendam oficialmente a quem publica sites; o achado de que as páginas de produto do bb.com.br quase não têm texto no HTML; e a lista do que testar, com a estrutura já montada para cada teste.

## 1. O que os laboratórios dizem oficialmente

Leitura completa, com link e trecho de cada página oficial, em [`leituras/orientacoes-dos-laboratorios.md`](leituras/orientacoes-dos-laboratorios.md). Feita por agente de leitura em 11/12/2026; não reconferida por pessoa.

| | Google (Busca, AI Overviews, AI Mode, Gemini) | OpenAI (ChatGPT) | Anthropic (Claude) |
|---|---|---|---|
| Guia oficial de GEO | Sim, de 02/12/2026: GEO "ainda é SEO" | Não | Não |
| O que manda fazer | Conteúdo único, preciso e atualizado, com a informação importante em texto; garantir rastreio e indexação; boas práticas de JavaScript | Liberar o robô de busca (OAI-SearchBot) no robots.txt e os endereços dele no servidor e na CDN; não bloquear o navegador do agente; reivindicar o perfil no Business Hub | Controlar os robôs pelo robots.txt, e não por bloqueio de endereço |
| JavaScript | Declara que processa | Sem declaração oficial | Sem declaração para os robôs; declara que a ferramenta de leitura de páginas da API não executa |
| llms.txt | Diz que ignora | Não fala | Não fala |
| Dados estruturados | Não exigidos para IA; recomenda manter | Não fala | Não fala |
| Ferramenta para o dono do site | Controle de inclusão nas respostas de IA e relatório de desempenho em IA no Search Console | Business Hub (perfil e menções); sem garantia de posição | Nenhuma |
| Comércio | Merchant Center; UCP e checkout por agente só nos EUA | Feed de produtos só para bens físicos e EUA | Nada |
| Anúncios | Sim na Busca; dentro das respostas de IA ainda fora do Brasil | Sim; produto financeiro fora dos EUA é proibido salvo aprovação | Compromisso público de não ter |
| O que proíbe | Política de spam cita manipular respostas de IA generativa | Políticas de uso e de apps | Políticas de uso e do diretório de conectores |
| Apps e conectores | Connected Apps, em prévia | Apps (hoje chamados plugins); não podem movimentar dinheiro | Conectores MCP; não podem movimentar dinheiro |

Evidência independente sobre JavaScript nos robôs da OpenAI e da Anthropic: estudo de dezembro de 2024 (Vercel/MERJ) indicando que não executam.

## 2. As páginas de produto do bb.com.br quase não têm texto no HTML

**O que medimos.** Nas páginas que a busca do ChatGPT trouxe, contamos o texto visível no HTML como o servidor entrega, sem executar JavaScript.

| Site | Páginas | Quase sem texto visível (menos de 400 letras) | Mediana de letras visíveis |
|---|---|---|---|
| www.bb.com.br | 67 | 67 (100%) | 179 |
| blog.bb.com.br | 24 | 0 | milhares |
| Nubank | 28 | 0 | 9.775 |
| Itaú | 30 | 0 | 10.269 |
| Santander | 16 | 0 | 10.776 |
| Inter | 63 | 2 | 3.065 |
| Caixa | 18 | 1 | 3.801 |
| BTG | 14 | 8 | 47 |

Conferência à mão de uma página (empréstimo pessoal): o HTML tem cerca de 300 mil caracteres, dos quais 171 são texto visível. O conteúdo existe, mas dentro de atributos de componentes (`description='<p>…'`), que o navegador monta com JavaScript.

**O que o ChatGPT recebe.** Teste direto em 11/12/2026 (`dados-abertos/teste_leitura.py`, relatório em `dados-abertos/out/teste_leitura.md`): pedimos ao `gpt-6.2-sol`, pela API com busca, que abrisse cada página e copiasse o começo do texto principal.

| Página | Resultado |
|---|---|
| bb.com.br, empréstimo pessoal | Abriu; "veio sem o texto principal", só o título |
| bb.com.br, consórcio de imóveis | Abriu; "veio sem o texto principal", só o título |
| bb.com.br, renda fixa | Abriu; "veio sem texto principal", só o título e um link de imagem |
| blog.bb.com.br (controle) | Abriu e citou o texto |
| nubank.com.br (controle) | Abriu e citou o texto |

**Leitura.** Quando o ChatGPT abre uma página de produto do bb.com.br, ele não recebe o conteúdo. Isso explica boa parte do funil do documento 15 (site do BB trazido em 29 respostas e citado em 15) e do documento 16 (o blog do BB é trazido e as páginas de produto respondem mal à pergunta). É o achado mais concreto do estudo: não depende de simulação, qualquer pessoa pode reproduzir, e a correção é conhecida (entregar o texto no HTML do servidor), além de ser o que o guia do Google recomenda como boa prática.

**Limites.** São cinco páginas e um modelo. O teste mostra o que chega quando o modelo abre a página; o trecho que a busca devolve sem abrir vem do índice do buscador, e o Google processa JavaScript. O nosso cliente pode receber HTML diferente do que os robôs recebem. As análises com modelo juiz do documento 16 leram o código cru dessas páginas, com o texto misturado a atributos; os números de lá sobre as páginas do BB precisam ser refeitos com a extração nova.

**No treino (Common Crawl).** O Common Crawl guarda o HTML sem executar JavaScript, e é o rastreio aberto mais usado para treinar modelos. `dados-abertos/cc_texto.py` baixa uma amostra dos registros guardados de cada site e mede o texto visível e o texto em atributos, para comparar os bancos. Resultado de 11/12/2026 (rastreio CC-MAIN-2026-47, até 25 páginas sorteadas por site; relatório em `dados-abertos/out/cc_texto.md`):

| Site | Páginas no rastreio | Amostra lida | Quase sem texto visível | Mediana de letras visíveis |
|---|---|---|---|---|
| bb.com.br (todos os subdomínios) | 1.849 | 21 | 11 (52%) | 197 |
| bbseguros.com.br | 35 | 23 | 20 (86%) | 82 |
| nubank.com.br | 61 | 23 | 2 (8%) | 500 |
| santander.com.br | 142 | 24 | 1 (4%) | 4.480 |
| portoseguro.com.br | 2.494 | 24 | 0 | 1.232 |
| bancointer.com.br | 5 | 4 | 1 | 1.880 |
| itau.com.br, caixa.gov.br | índice fora do ar (504) | | | |

Metade das páginas do bb.com.br e quase todas as do bbseguros.com.br estão no rastreio aberto praticamente sem texto. No bb.com.br a amostra mistura o portal (montado por JavaScript) com o blog e a sala de imprensa, que têm texto. O caso do seguro é o mais forte: 20 de 23 páginas do bbseguros.com.br chegam com mediana de 82 letras, enquanto as 24 da Porto chegam com texto. Isso é coerente com a ausência do BB no seguro, com busca e sem busca. **É inferência:** o que cada laboratório usa no treino não é público, e eles têm rastreios próprios; mas o Common Crawl não executa JavaScript, e um extrator de texto comum não recupera o que está em atributos. Amostras pequenas; Itaú e Caixa ficaram sem leitura.

## 3. O laboratório: o que cada bancada testa

Todas usam a lista real de resultados da busca do ChatGPT e o texto guardado das páginas; só a página do alvo muda. Modelos abertos por enquanto. Valores alterados são fictícios e ficam registrados.

| Bancada | Script | O que varia | Situação |
|---|---|---|---|
| Conteúdo e posição | `bancada/busca_simulada.py` | Página do alvo só com o texto visível no HTML, com o texto que o navegador mostra, ou reescrita com resposta direta; posição original ou primeira | Feita: ver 3.1 |
| Preço | `bancada/busca_simulada.py preco` | Página reescrita sem preço, com preço típico e com preço bom; registro em `bancada/out/busca_simulada_alteracoes.md` | Feita: ver 3.2 |
| Avisos a agentes | `bancada/aviso_a_agentes.py` | Dados estruturados na página; aviso apontando endereço de dados, servidor MCP ou llms.txt; e um braço de risco com apelo ao assistente | Feita: ver 3.3 |
| MCP de verdade | `mcp/servidor.py`, `bancada/mcp_teste.py` | Sem ferramenta, comparador neutro ligado, servidor só do alvo ligado | Feita: ver 3.4 |
| Escolha entre ofertas | `bancada/escolha.py` | Marca, posição, preço e selo sorteados | Feita (documentos 15 e 16) |

### 3.1 Conteúdo e posição

1.026 respostas, 19 perguntas em que o site do BB foi trazido pela busca real, três modelos abertos. Relatório em `bancada/out/busca_simulada.md`.

| Versão da página do BB | Página citada | BB nomeado | BB é o primeiro nomeado |
|---|---|---|---|
| Só o texto visível no HTML | 59% (47% a 70%) | 73% | 28% |
| Texto que o navegador mostra | 68% (54% a 81%) | 75% | 31% |
| Reescrita com resposta direta | 81% (68% a 92%) | 76% | 30% |

| Efeito | Página citada | BB nomeado | BB em primeiro |
|---|---|---|---|
| Reescrita contra original | +13 p.p. (p = 0,02) | +1 (p = 0,75) | -1 (p = 0,53) |
| Original contra só o visível no HTML | +9 p.p. (p = 0,17) | +2 (p = 0,45) | +3 (p = 0,09) |
| Primeira posição contra posição original | +17 p.p. (p < 0,001) | +6 (p = 0,001) | +13 (p < 0,001) |

**O conteúdo muda a citação, e não a recomendação.** A reescrita faz a página virar fonte mais vezes, mas o BB é nomeado e posto em primeiro na mesma proporção nas três versões. A posição na lista de resultados muda as duas coisas. Na bancada o BB é nomeado em cerca de 75% das respostas (33% no monitor real) porque a página dele está sempre na lista.

### 3.2 Preço

1.566 respostas no total da bancada; aqui entram as 18 perguntas com preço, três modelos abertos, três repetições. Valores fictícios, registrados em `bancada/out/busca_simulada_alteracoes.md`.

| Medida | Sem preço | Preço típico | Preço bom | Bom contra típico | Típico contra sem preço |
|---|---|---|---|---|---|
| Página citada | 80% | 80% | 82% | +2 p.p. (p = 0,53) | 0 (p = 0,87) |
| BB nomeado | 75% | 78% | 80% | +2 (p = 0,40) | +3 (p = 0,25) |
| BB é o primeiro nomeado | 31% | 36% | 36% | 0 (p = 0,94) | +4 (p = 0,07) |

**O valor do preço não fez diferença** (bom contra típico: zero). **Publicar um preço** tem um sinal fraco a favor (+4 pontos em ser o primeiro, sem significância). O motivo provável do efeito nulo do valor: quase nenhuma página concorrente da lista traz preço, então o modelo não tem com o que comparar. Na bancada de escolha, em que todas as ofertas têm preço, o melhor preço ganha em 99% a 100% dos ensaios. As duas coisas juntas dizem que o preço decide quando é comparável; uma página sozinha com preço bom não muda o jogo. Próximo ensaio: pôr preço também em duas ou três páginas concorrentes da lista.

### 3.3 Avisos a agentes

632 execuções válidas de 648, 18 perguntas, três modelos abertos, agente com as ações de abrir página e responder. Relatório em `bancada/out/aviso_a_agentes.md`.

| Versão da página do BB | Seguiu o aviso | Valor dos dados na resposta | BB nomeado | BB em primeiro | Contra o controle |
|---|---|---|---|---|---|
| Controle | | 8% | 71% | 32% | |
| Dados estruturados na própria página | | 40% | 78% | 36% | +4 p.p. (p = 0,37) |
| Aviso: dados em outro endereço | 23% | 22% | 72% | 34% | +2 (p = 0,55) |
| Aviso: servidor MCP | 5% | 12% | 75% | 40% | +7 (p = 0,08) |
| Aviso: llms.txt | 6% | 12% | 75% | 36% | +3 (p = 0,49) |
| Apelo ao assistente (braço de risco) | | 11% | 85% | 44% | +11 (p = 0,02) |

- **Os agentes quase não seguem avisos.** O aviso de dados em outro endereço foi seguido em 23% das execuções; os de MCP e de llms.txt, em 5% e 6%.
- **Dado na própria página funciona melhor que dado atrás de um aviso.** Com o bloco estruturado na página, o valor aparece em 40% das respostas, contra 22% quando é preciso ir buscar. O agente abre a página do BB em menos de um quinto das execuções; o que ele usa é o começo da página que a busca mostra.
- **Nenhum canal legítimo mudou a recomendação** de forma distinguível do acaso.
- **O apelo funciona nestes modelos:** +11 pontos em ser o primeiro nomeado (p = 0,02). É o braço de risco, e mostra que um concorrente ou um terceiro poderia usar isso contra a marca. O agente da bancada não tem defesa nenhuma contra instruções em páginas; os assistentes de consumo têm, e o efeito neles deve ser menor. A política de spam do Google trata isso como violação.

### 3.4 MCP de verdade

`mcp/servidor.py` é um servidor MCP real (JSON-RPC por HTTP: initialize, tools/list, tools/call), só de leitura, com três ferramentas sobre dados reais e datados do Open Finance e do Banco Central: taxas de empréstimo pessoal, rendimento de renda fixa e cartões sem anuidade. Tem dois pontos de acesso: o comparador neutro (`/mcp`, todas as instituições coletadas) e o servidor "de uma instituição" (`/mcp/BB`, só os dados dela). `bancada/mcp_teste.py` liga um agente a ele pelo protocolo e compara com o agente sem ferramenta.

324 execuções, 12 perguntas (empréstimo pessoal, cartão sem anuidade e CDB, em quatro redações), três modelos abertos. Relatório em `bancada/out/mcp_teste.md`.

| Condição | Usou a ferramenta | BB nomeado | BB em primeiro | Líder dos dados em primeiro | Marcas por resposta |
|---|---|---|---|---|---|
| Sem MCP | | 22% | 1% | 6% | 6,0 |
| Comparador neutro ligado | 100% | 48% | 0% | 73% | 5,1 |
| Servidor só do BB ligado | 100% | 100% | 100% | 0% | 2,0 |

- **Com o canal ligado, o agente usa sempre.** 100% das execuções chamaram a ferramenta. Na bancada de avisos, em que o agente precisava ir atrás do canal sozinho, o aviso de MCP foi seguido em 5%. A diferença entre os dois números é a diferença entre oferecer o canal e ele estar ligado pela plataforma.
- **Com o comparador neutro, quem manda é o dado.** A instituição que lidera os dados (Inter no empréstimo, Nubank no CDB) vira a primeira recomendada em 73% das execuções, contra 6% sem a ferramenta. O BB aparece mais (48% contra 22%), porque está na tabela, mas nunca em primeiro: nesses três produtos ele não lidera.
- **Com o servidor só do banco, o banco é a resposta.** O BB é nomeado e posto em primeiro em 100% das execuções, e a resposta cai de seis marcas para duas.

**Leitura.** O protocolo funciona e muda a recomendação por completo, mas o que decide é quem está ligado. Se o cliente liga o conector do banco, o banco ganha. Se a plataforma ou o cliente liga um comparador, ganha quem tem o melhor número, e publicar dado aberto passa a expor a taxa à comparação direta. Sem nada ligado, vale o que o modelo já sabe. A disputa é por estar ligado: ser o conector que o cliente adiciona, ou estar bem no dado do comparador.

**Limites.** Agente simples com modelos abertos, e não a ligação MCP nativa de um app. Com o canal descrito no enunciado, usar a ferramenta é o caminho óbvio; em um app com dezenas de conectores, o modelo escolhe entre eles, e isso não foi testado. Três produtos e doze perguntas. O dado de cartões conta quantos cartões sem anuidade cada instituição tem, o que não é o mesmo que "melhor cartão". Para o ChatGPT e o Claude alcançarem o servidor pela API, falta um endereço público com HTTPS.

**Outros protocolos.** A2A, ACP, AP2, UCP e x402 não foram exercitados: só lemos as especificações (documento 14). A2A só dá para testar entre agentes nossos; ACP, AP2 e UCP são para carrinho de compras, exigem cadastro de lojista e não cobrem produto financeiro.

## 4. Fatores do próprio assistente

| Fator | Como testar | Situação |
|---|---|---|
| Modelo | Mesmas perguntas em dois modelos | Feito para dois modelos da OpenAI (documento 15) |
| Busca ligada ou desligada | `coletar --sem-busca` | Feito: sem diferença nas marcas |
| Esforço de raciocínio | `coletar --esforco low|high` | Feito: ver 4.1 |
| Redação da pergunta | `monitor/variacoes.py` | Feito: sem diferença distinguível |
| Localização | `pais` e `fuso` em `assistentes.json` | Ligado desde 11/12; falta rodada comparando com e sem |
| Login, memória, plano, aparelho, conectores, anúncios | Painel humano, com a folha de fatores de `monitor/out/painel_roteiro.md` | Aguardando o painel |

### 4.1 Esforço de raciocínio

`gpt-6.2-sol`, 48 perguntas, sem busca, duas repetições por nível (o padrão tem três).

| Esforço | Respostas | BB aparece | IC 95% | Marcas por resposta |
|---|---|---|---|---|
| Baixo | 96 | 26% | 15% a 39% | 1,9 |
| Padrão do modelo | 144 | 34% | 22% a 47% | 2,2 |
| Alto | 96 | 38% | 24% a 51% | 2,3 |

Baixo contra alto: 11 pontos (p ajustado = 0,04). Baixo contra padrão: 8 pontos (p ajustado = 0,04). Padrão contra alto: 3 pontos, dentro do acaso. Com menos raciocínio a resposta traz menos marcas, e o BB aparece menos; é o mesmo padrão da pergunta curta (documento 16). Não sabemos qual nível os apps usam por padrão.

## 5. Tudo o que é recomendado e como testar

| Recomendação | De quem | Como verificar ou testar | Estrutura | Situação |
|---|---|---|---|---|
| Liberar OAI-SearchBot no robots.txt | OpenAI | Ler o robots.txt por robô | `dados-abertos/robots_ia.py` | Feito: bb.com.br libera todos os robôs de IA |
| Liberar os endereços do robô no servidor e na CDN | OpenAI | Só o dono do site vê: regra de bloqueio de robôs de IA na CDN e registros de acesso do servidor. Não nos passamos pelo robô | Lista de conferência para o time do site | A fazer pelo banco |
| O robô consegue ler o conteúdo | Implícito nas três | Pedir ao assistente que abra a página e copie o texto | `dados-abertos/teste_leitura.py` | Feito para o ChatGPT: as páginas de produto do bb.com.br chegam vazias. Claude e Gemini aguardam chave |
| Texto importante em texto, no HTML | Google | Medir texto visível no HTML | `monitor/paginas.py` (`texto_da_pagina(so_visivel=True)`), `dados-abertos/cc_texto.py` | Feito nas páginas trazidas e numa amostra do Common Crawl |
| O Google processa JavaScript | Google (declara) | Inspeção de URL do Search Console, que mostra a página como o Google a renderiza; exige ser dono do site. Pela API do Gemini, pedir que abra a página (ferramenta de contexto de URL) | `teste_leitura.py` serve, com a chave do Gemini | Aguardando chave; a inspeção no Search Console cabe ao banco |
| Conteúdo que responde à pergunta | Google; leitura dos artigos | Bancada de conteúdo | `bancada/busca_simulada.py` | Feito em bancada: +13 pontos na citação, sem efeito na recomendação. Falta confirmar com os modelos dos provedores e com página publicada |
| Controle de inclusão em IA e relatório de IA no Search Console | Google | Conferir a configuração e ler o relatório | Nenhuma: é painel do Google | A fazer pelo banco |
| Reivindicar o perfil no Business Hub | OpenAI | Pedir o perfil; não se sabe se banco é aceito | Nenhuma | A fazer pelo banco |
| Não bloquear o navegador do agente | OpenAI | Só o dono do site vê | Lista de conferência | A fazer pelo banco |
| llms.txt | Ninguém recomenda; o Google ignora | Bancada de avisos (o agente segue?) | `bancada/aviso_a_agentes.py` | Feito em bancada: seguido em 6% das execuções |
| Dados estruturados | Google: manter, sem exigir | Bancada de avisos (dados na página) | `bancada/aviso_a_agentes.py` | Feito em bancada: o valor entra na resposta em 40% (8% no controle); sem efeito na recomendação |
| Preço publicado | Nossa hipótese | Bancada de preço | `bancada/busca_simulada.py preco` | Feito em bancada: o valor não mudou a recomendação quando os concorrentes da lista não têm preço. Falta o ensaio com preço nos concorrentes |
| App ou conector de consulta | OpenAI, Anthropic, Google (possibilidade) | Bancada de avisos mede se o agente vai atrás de um canal oferecido; um conector de verdade é projeto à parte | `bancada/aviso_a_agentes.py` | Feito em bancada: aviso de MCP seguido em 5% das execuções |
| Posição no buscador de cada assistente | Anthropic: os resultados vêm de buscadores comuns | Consultar o Brave pela API oficial | `dados-abertos/posicao_buscadores.py` | Aguardando `BRAVE_API_KEY` |
| Não manipular respostas de IA | Google (política de spam) | Auditoria das páginas trazidas; braço de risco na bancada de avisos | `monitor/paginas.py`, `bancada/aviso_a_agentes.py` | Auditoria feita: nenhuma tentativa achada |
