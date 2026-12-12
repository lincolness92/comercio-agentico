# 18. Caderno de ideias, pontuação das respostas e índice por banco

Documento vivo. Aqui ficam as ideias levantadas pelo dono do estudo, o que já foi feito de cada uma e o que falta. Última atualização: 12/12/2026.

## 1. Caderno de ideias

| # | Ideia (dono do estudo) | Data | Situação | Onde está |
|---|---|---|---|---|
| I1 | Ambiente simulado em que controlamos a busca e alteramos a página do banco | 11/12 | Feito | `bancada/busca_simulada.py`; documento 17, 3.1 |
| I2 | Testar se melhorar o preço muda a recomendação, registrando cada alteração | 11/12 | Feito, com resultado nulo; falta o ensaio com preço nos concorrentes | documento 17, 3.2; `bancada/out/busca_simulada_alteracoes.md` |
| I3 | Aviso na página para robôs: "use este MCP, este agente, este protocolo" | 11/12 | Feito em simulação: quase não é seguido | `bancada/aviso_a_agentes.py`; documento 17, 3.3 |
| I4 | Páginas montadas por JavaScript prejudicam o treino? Comparar bancos no Common Crawl | 11/12 | Feito para seis sites; Itaú e Caixa sem leitura | `dados-abertos/cc_texto.py`; documento 17, seção 2 |
| I5 | Modelo e esforço de raciocínio escolhidos no app mudam a resposta? | 11/12 | Feito pela API para o esforço; no app, entra no painel manual | documento 17, 4.1; `monitor/out/painel_roteiro.md` |
| I6 | Ler o que os laboratórios recomendam e testar cada recomendação | 11/12 | Feito; lista de testes no documento 17, seção 5 | `docs/leituras/orientacoes-dos-laboratorios.md` |
| I7 | MCP de verdade, e não endereço simulado | 12/12 | Feito com agente nosso; no app do Claude, instruções prontas para teste manual | `mcp/servidor.py`, `mcp/README.md`; documento 17, 3.4 |
| I8 | A2A e os outros protocolos | 12/12 | Não testados. A2A só entre agentes nossos (bancada de cotação, a fazer); ACP, AP2 e UCP não se aplicam a produto financeiro nem estão no Brasil | documento 14, 3.2 |
| I9 | Forçar o app de verdade a ver as páginas alteradas, controlando a rede do computador | 12/12 | Não funciona: quem busca são os servidores do provedor. Alternativa: página pública de teste, com instituição fictícia, e leitura do registro de acessos | seção 4 abaixo |
| I10 | Canal descoberto pela página: o app usa? E isso muda a recomendação? | 12/12 | Em simulação: usa pouco (5% a 23%) e não muda a recomendação. No app real: a fazer, com a página pública de teste | seção 4 abaixo |
| I11 | Pontuar o estado da resposta: ordem, tipo de citação, se "vende", riqueza de detalhe contra o concorrente | 12/12 | Primeira versão por código feita; tom e "vende ou é genérico" ficam para juiz e leitura humana | seção 2 abaixo; `monitor/pontuacao.py` |
| I12 | Lista completa de perguntas e os mesmos testes para outros bancos, inclusive estrangeiros | 12/12 | Começado pelo índice de legibilidade (52 sites); presença e ganho em bancada por banco, a fazer | seção 3 abaixo |
| I13 | Apresentar ganho por banco em ambiente controlado | 12/12 | A fazer, depois de I12. Redação do ganho: "em ambiente controlado", nunca como ganho real | |
| I14 | Atualizar toda a documentação de tempos em tempos | 12/12 | Regra permanente: cada leva termina com README, documentos e relatórios regerados | |

Hipóteses mais antigas (H1 a H8) continuam em `docs/13-hipoteses.md`.

## 2. Pontuação das respostas

"Aparecer" é pouco. Duas respostas que citam a mesma instituição podem ser muito diferentes: numa ela é a primeira, com taxa e link para contratar; na outra é o quarto nome de uma lista. A proposta é medir componentes separados, sem fundir tudo num número.

| Componente | O que mede | Como | Situação |
|---|---|---|---|
| Presença | foi nomeada | código | feito |
| Ordem | posição entre as nomeadas; é a primeira? | código | feito |
| Espaço | parte do texto dedicada a ela | código (frases que a nomeiam) | feito |
| Detalhe | há taxa, valor ou prazo junto do nome | código (números nas frases) | feito |
| Ação | há passo de contratação junto do nome | código (palavras de ação e links) | feito |
| Fonte própria | uma página do grupo está entre as fontes | código | feito |
| Sozinha | é a única nomeada | código | feito |
| Tom | recomenda, só menciona, ou desaconselha | modelo juiz e amostra lida por pessoa | a fazer |
| Vende ou é genérico | o texto sobre ela é específico e convincente, ou vago | modelo juiz e amostra lida por pessoa | a fazer |
| Riqueza relativa | ela tem mais ou menos detalhe que o concorrente na mesma resposta | código, a partir de "detalhe" e "espaço" | a fazer |
| Exatidão | o que se diz dela confere com a fonte | `monitor/verificar.py`, por afirmação | a refazer |

Primeiro resultado (`monitor/out/pontuacao.md`, ChatGPT pela API com busca, 166 respostas):

| Instituição | Aparece | É a primeira | Espaço | Com detalhe | Com ação | Fonte própria | Sozinha |
|---|---|---|---|---|---|---|---|
| BB | 31% | 71% | 37% | 35% | 65% | 54% | 4% |
| Itaú | 19% | 41% | 49% | 41% | 78% | 50% | 9% |
| Caixa | 17% | 46% | 52% | 50% | 75% | 43% | 18% |
| Nubank | 10% | 88% | 74% | 29% | 76% | 76% | 47% |
| Inter | 10% | 38% | 47% | 50% | 19% | 75% | 19% |

**Leitura.** O BB é o que mais aparece e costuma vir em primeiro, mas divide a resposta: fica com 37% do espaço e quase nunca aparece sozinho (4%). O Nubank aparece em um terço das vezes do BB, mas quando aparece domina: 74% do espaço, sozinho em 47% das respostas, com página própria como fonte em 76%. São dois perfis diferentes que a contagem simples esconde. O BB vem com número junto do nome em 35% das vezes, abaixo de Caixa, Inter e Itaú.

**Cuidados.** Os pesos de qualquer índice composto são arbitrários; por isso a tabela principal mostra os componentes. "Detalhe" conta qualquer número na frase, e não confere se o número é dela. Com 10% de presença, Nubank e Inter têm 16 respostas cada: os percentuais deles são frágeis.

**Uso nas bancadas.** As bancadas hoje medem citação, presença e primeira posição. Passar a medir também espaço, detalhe e ação responde melhor à pergunta "a alteração melhorou o estado da resposta?".

## 3. Índice de legibilidade por banco

`dados-abertos/indice_legibilidade.py`, relatório em `dados-abertos/out/indice_legibilidade.md`. 52 sites em 12/12/2026: página inicial e até oito páginas internas por site, lidas por um cliente comum identificado, sem executar JavaScript.

| Grupo | Sites | Entregam texto no HTML | Página inicial quase vazia | Não responderam ao nosso cliente |
|---|---|---|---|---|
| Brasil: bancos | 20 | Nubank, C6, Safra, Sicoob, Sicredi, BRB, PagBank, PicPay, Mercado Pago | bb.com.br, inter.co, banrisul.com.br | Itaú, Bradesco, Santander, BTG, BMG, XP, BV (403); Caixa (redireciona) |
| Brasil: seguros e consórcios | 9 | Porto, Youse, Bradesco Seguros, Mapfre, Embracon, Rodobens | bbseguros.com.br tem pouco texto (mediana de 616 letras) | Allianz (403); Tokio Marine sem leitura |
| Portugal | 5 | os cinco | | |
| Estados Unidos | 6 | Chase, Bank of America, Wells Fargo, Capital One, US Bank | Citi em metade das páginas | |
| México | 4 | BBVA, Citibanamex | | Banorte, Santander |
| Espanha e Reino Unido | 8 | Barclays, HSBC, Monzo, CaixaBank | Santander Espanha em metade das páginas | BBVA Espanha, Revolut (403) |

- **bb.com.br:** a página inicial entrega 11 letras de texto e nenhum link no HTML. Um leitor sem JavaScript não lê o conteúdo e não descobre as páginas internas a partir dela.
- **Quase todos os grandes bancos estrangeiros lidos entregam o texto no HTML.** As exceções parciais são Citi e Santander Espanha.
- **Nenhum site lido barra robôs de IA no robots.txt.** llms.txt: C6, Safra, Sicredi, PicPay, Mapfre, Embracon, Santander Portugal e US Bank.
- **Limite importante:** 15 dos 52 sites não responderam ao nosso cliente (403 ou falha). Não sabemos o que eles entregam, e bloquear um cliente comum não quer dizer bloquear os robôs de IA.

Próximos passos por banco: teste de leitura pelo assistente (centavos por página), presença da marca com margem de erro, e ganho em bancada. Para os estrangeiros faltam perguntas no idioma e no mercado de cada um.

## 4. Página pública de teste (a fazer)

Para saber o que os apps de verdade fazem com um canal descoberto na página, sem automatizar app nenhum:

1. Publicar, num domínio do dono do estudo, páginas de produto de uma instituição **fictícia**, em versões: sem aviso; com aviso de endereço de dados; com aviso de MCP; com aviso de llms.txt; com ficha de agente em endereço padrão; com os dados na própria página; e a mesma página com o texto no HTML e montada por JavaScript.
2. Perguntar nos três apps, à mão.
3. Ler o registro de acessos do servidor: o que cada app pediu (a página, o endereço de dados, o llms.txt, a ficha de agente, o MCP), com qual identificação de robô, e se executou JavaScript.

O registro do servidor responde "ele usa?" sem depender do que o modelo diz. "Muda a recomendação?" sai das respostas coladas, com a pontuação da seção 2. A instituição é fictícia porque a página é pública e indexável: taxa inventada com nome de banco real seria informação falsa sobre uma empresa. Depende de um domínio público para hospedar.
