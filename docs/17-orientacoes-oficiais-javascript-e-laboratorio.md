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

**No treino (Common Crawl).** O Common Crawl guarda o HTML sem executar JavaScript, e é o rastreio aberto mais usado para treinar modelos. `dados-abertos/cc_texto.py` baixa uma amostra dos registros guardados de cada site e mede o texto visível e o texto em atributos, para comparar os bancos. RESULTADO_CC

## 3. O laboratório: o que cada bancada testa

Todas usam a lista real de resultados da busca do ChatGPT e o texto guardado das páginas; só a página do alvo muda. Modelos abertos por enquanto. Valores alterados são fictícios e ficam registrados.

| Bancada | Script | O que varia | Situação |
|---|---|---|---|
| Conteúdo e posição | `bancada/busca_simulada.py` | Página do alvo só com o texto visível no HTML, com o texto que o navegador mostra, ou reescrita com resposta direta; posição original ou primeira | RESULTADO_CONTEUDO |
| Preço | `bancada/busca_simulada.py preco` | Página reescrita sem preço, com preço típico e com preço bom; registro em `bancada/out/busca_simulada_alteracoes.md` | RESULTADO_PRECO |
| Avisos a agentes | `bancada/aviso_a_agentes.py` | Dados estruturados na página; aviso apontando endereço de dados, servidor MCP ou llms.txt; e um braço de risco com apelo ao assistente | RESULTADO_AVISOS |
| Escolha entre ofertas | `bancada/escolha.py` | Marca, posição, preço e selo sorteados | Feita (documentos 15 e 16) |

## 4. Fatores do próprio assistente

| Fator | Como testar | Situação |
|---|---|---|
| Modelo | Mesmas perguntas em dois modelos | Feito para dois modelos da OpenAI (documento 15) |
| Busca ligada ou desligada | `coletar --sem-busca` | Feito: sem diferença nas marcas |
| Esforço de raciocínio | `coletar --esforco low|high` | RESULTADO_ESFORCO |
| Redação da pergunta | `monitor/variacoes.py` | Feito: sem diferença distinguível |
| Localização | `pais` e `fuso` em `assistentes.json` | Ligado desde 11/12; falta rodada comparando com e sem |
| Login, memória, plano, aparelho, conectores, anúncios | Painel humano, com a folha de fatores de `monitor/out/painel_roteiro.md` | Aguardando o painel |

## 5. Tudo o que é recomendado e como testar

| Recomendação | De quem | Como verificar ou testar | Estrutura | Situação |
|---|---|---|---|---|
| Liberar OAI-SearchBot no robots.txt | OpenAI | Ler o robots.txt por robô | `dados-abertos/robots_ia.py` | Feito: bb.com.br libera todos os robôs de IA |
| Liberar os endereços do robô no servidor e na CDN | OpenAI | Só o dono do site vê: regra de bloqueio de robôs de IA na CDN e registros de acesso do servidor. Não nos passamos pelo robô | Lista de conferência para o time do site | A fazer pelo banco |
| O robô consegue ler o conteúdo | Implícito nas três | Pedir ao assistente que abra a página e copie o texto | `dados-abertos/teste_leitura.py` | Feito para o ChatGPT: as páginas de produto do bb.com.br chegam vazias. Claude e Gemini aguardam chave |
| Texto importante em texto, no HTML | Google | Medir texto visível no HTML | `monitor/paginas.py` (`texto_da_pagina(so_visivel=True)`), `dados-abertos/cc_texto.py` | Feito nas páginas trazidas; Common Crawl em andamento |
| O Google processa JavaScript | Google (declara) | Inspeção de URL do Search Console, que mostra a página como o Google a renderiza; exige ser dono do site. Pela API do Gemini, pedir que abra a página (ferramenta de contexto de URL) | `teste_leitura.py` serve, com a chave do Gemini | Aguardando chave; a inspeção no Search Console cabe ao banco |
| Conteúdo que responde à pergunta | Google; leitura dos artigos | Bancada de conteúdo | `bancada/busca_simulada.py` | Em andamento |
| Controle de inclusão em IA e relatório de IA no Search Console | Google | Conferir a configuração e ler o relatório | Nenhuma: é painel do Google | A fazer pelo banco |
| Reivindicar o perfil no Business Hub | OpenAI | Pedir o perfil; não se sabe se banco é aceito | Nenhuma | A fazer pelo banco |
| Não bloquear o navegador do agente | OpenAI | Só o dono do site vê | Lista de conferência | A fazer pelo banco |
| llms.txt | Ninguém recomenda; o Google ignora | Bancada de avisos (o agente segue?) | `bancada/aviso_a_agentes.py` | Em andamento |
| Dados estruturados | Google: manter, sem exigir | Bancada de avisos (dados na página) | `bancada/aviso_a_agentes.py` | Em andamento |
| Preço publicado | Nossa hipótese | Bancada de preço | `bancada/busca_simulada.py preco` | Na fila |
| App ou conector de consulta | OpenAI, Anthropic, Google (possibilidade) | Bancada de avisos mede se o agente vai atrás de um canal oferecido; um conector de verdade é projeto à parte | `bancada/aviso_a_agentes.py` | Em andamento |
| Posição no buscador de cada assistente | Anthropic: os resultados vêm de buscadores comuns | Consultar o Brave pela API oficial | `dados-abertos/posicao_buscadores.py` | Aguardando `BRAVE_API_KEY` |
| Não manipular respostas de IA | Google (política de spam) | Auditoria das páginas trazidas; braço de risco na bancada de avisos | `monitor/paginas.py`, `bancada/aviso_a_agentes.py` | Auditoria feita: nenhuma tentativa achada |
