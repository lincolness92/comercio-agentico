# 16. Estrutura do monitor e segunda leva de resultados

Data: 11/12/2026. Continuação de [`15-primeiros-resultados-das-tecnicas.md`](15-primeiros-resultados-das-tecnicas.md). Esta leva cuida do que faz o monitor ser um instrumento, e não uma série de rodadas avulsas, e roda as técnicas que faltavam e não dependiam de chave nova.

## 1. O que mudou na estrutura

| Peça | Onde | O que resolve |
|---|---|---|
| Registro de rodada | `monitor/rodadas.py`, `monitor/rodadas.jsonl` | Cada execução de `coletar` recebe um identificador e guarda o retrato do que rodou: perguntas e a versão delas, modelo e configuração de cada assistente, busca ligada ou não, repetições. Cada resposta carrega o identificador da rodada |
| Orçamento embutido | `monitor/precos.json`, `coletar --teto` | Estimativa antes de chamar, a partir do histórico do próprio assistente; acima do teto (padrão US$ 2) nada é chamado; o teto vale também durante a rodada; custo gravado por resposta |
| Histórico com avisos | `monitor/historico.py` → `out/historico.md` | Uma linha por rodada, com intervalo, comparação pareada com a anterior e aviso quando a taxa muda além do acaso, quando o modelo devolvido muda ou quando a configuração mudou |
| Retrato das páginas no dia | `coletar` chama `paginas.capturar` | As páginas citadas e trazidas são baixadas no fim da rodada, um retrato por página e por dia |
| Paridade entre provedores | `monitor/provedores.py` | Claude e Gemini passam a devolver tokens e número de buscas; o Gemini devolve também as consultas feitas. **Escrito e testado com respostas simuladas; nunca rodou contra as APIs reais**, por falta de chave |
| Classes de terceiros | `monitor/dominios.json`, `estatistica.py` | "Terceiro" deixa de ser um saco só: instituição fora da lista, comunidade e vídeo, enciclopédia, comparador, imprensa, associação, regulador estrangeiro |
| Mesma base em todo relatório | `estatistica.citam_o_alvo` | As perguntas que já nomeiam o alvo no enunciado ficam fora de todas as taxas, como no placar. Antes, a estatística nova as incluía |
| Variações de redação | `monitor/variacoes.py`, `coletar --variacoes` | Três estilos por pergunta, guardados à parte e fora das rodadas normais |
| Calibração app contra API | `monitor/calibracao.py` | Escolhe a subamostra do painel humano, gera o roteiro e compara as duas superfícies quando houver respostas coladas |
| Verificação com juiz | `monitor/verificar.py` | Afirmação contra página citada; páginas citadas contra não citadas |
| Preço quase igual | `bancada/escolha.py --quase` | Até onde marca e posição compensam uma diferença pequena de preço |
| Testes automáticos | `ci/testes.yml` | Fluxo pronto para rodar os testes a cada envio. **Ainda não está ativo:** a credencial desta sessão não pode criar fluxos; é preciso copiar o arquivo para `.github/workflows/` |

Não foi feito: agendar rodada periódica. O mecanismo está pronto, mas uma rodada semanal com busca custa cerca de US$ 0,07 por chamada no `gpt-6.2-sol` (perto de US$ 3,50 para 51 perguntas em uma repetição), e o gasto recorrente depende de decisão.

## 2. O que separa as páginas citadas das não citadas

Para cinco instituições, todas as páginas do próprio site que a busca trouxe, julgadas por um modelo aberto: a página responde à pergunta do cliente? Traz número? Está em formato de pergunta e resposta? Ficaram fora as perguntas que já citam o BB.

| Grupo | Situação | Páginas | Responde direto | Traz número | Pergunta e resposta |
|---|---|---|---|---|---|
| Todos | citada | 28 | 32% | 29% | 50% |
| Todos | não citada | 217 | 10% | 18% | 30% |
| BB | citada | 10 | 20% | 10% | 0% |
| BB | não citada | 93 | 4% | 14% | 6% |
| Nubank | citada | 5 | 60% | 80% | 80% |
| Nubank | não citada | 20 | 30% | 50% | 35% |
| Itaú | citada | 5 | 20% | 20% | 80% |
| Inter | citada | 6 | 33% | 0% | 83% |

- **No conjunto, a página citada responde direto à pergunta três vezes mais** que a não citada (32% contra 10%) e tem mais formato de pergunta e resposta (50% contra 30%). É o que a leitura dos artigos apontava como a alavanca mais consistente.
- **As páginas do BB quase não têm pergunta e resposta nem número.** Das 103 páginas do BB lidas, 6 têm formato de pergunta e resposta; das do Nubank, 11 de 25. O BB é trazido muito mais vezes (103 páginas contra 25) e converte pior.
- **O que a busca traz do BB:** páginas de produto sem taxa, textos do blog que explicam o produto em geral, páginas institucionais e de promoção. A lista está em `monitor/out/nao_citadas.md`. Exemplos: para "qual banco tem a melhor condição de empréstimo pessoal", vieram a página de empréstimo (sem taxa), a central de relacionamento e o Pix parcelado.
- **Blog é trazido e não é citado:** 50 páginas de blog entre as não citadas, nenhuma entre as citadas.

**Limites.** O juiz é um modelo, e não uma pessoa. "Responder direto" a uma pergunta comparativa ("qual banco tem a melhor taxa") é quase impossível para a página de um banco só, o que puxa todos para baixo. São 5 a 10 páginas citadas por instituição: a diferença entre instituições é indício, e não medida. 128 páginas ficaram sem leitura (PDF, bloqueio ou conteúdo que só carrega por JavaScript). As páginas foram baixadas um dia depois da busca.

## 3. Terceiros: trazidos e quase nunca citados

| Classe de terceiro | Páginas trazidas | Citações |
|---|---|---|
| Instituição fora da nossa lista | 255 | 24 |
| Comunidade e vídeo (Reddit, YouTube) | 208 | 0 |
| Comparador e calculadora | 128 | 2 |
| Regulador estrangeiro | 77 | 12 |
| Associação e entidade | 68 | 4 |
| Enciclopédia (Wikipedia) | 59 | 0 |
| Imprensa | 11 | 0 |
| Outros | 294 | 1 |

O ChatGPT lê Reddit, YouTube, Wikipedia e comparadores, e cita instituições e reguladores. Isso tem duas leituras: (a) para ser citado, o que conta é a página da instituição e a do regulador; (b) os terceiros podem influenciar a resposta sem aparecer como fonte, e essa influência nós não medimos. A leitura dos artigos (Chen et al.) relatava 64,6% de citações de terceiros em consultas bancárias; aqui são 15%. O motor, o país e a data são outros.

## 3b. Terceiros: descartados, usados sem citação, ou caminho?

Três exames sobre as 94 respostas com rastro (`monitor/terceiros.py`, relatório em `monitor/out/terceiros.md`).

**1. O modelo quase não abre páginas.** O rastro tem 186 buscas, 15 aberturas de página e 10 procuras dentro de página. Em 72 das 94 respostas o modelo só buscou: trabalhou com a lista de resultados e os trechos que a busca devolve. Portanto "página trazida" quer dizer resultado de busca, e não página lida inteira. As 25 páginas abertas são de instituições (20) e de reguladores (5); nenhuma é de comunidade, vídeo, enciclopédia, comparador ou imprensa.

**2. De onde vêm os números da resposta.** 269 percentuais e valores em reais, em 65 respostas, que não estavam na pergunta:

| O número aparece | Quantos | Parte |
|---|---|---|
| em página citada | 86 | 32% |
| só em página não citada de instituição ou regulador | 44 | 16% |
| só em página não citada de terceiro | 45 | 17% |
| em nenhuma página que conseguimos ler | 94 | 35% |

Dos 45 que só achamos em terceiro não citado, 13 estão em comparadores e calculadoras e 25 em sites pequenos sem classe. Muitos são números redondos ("15%", "R$ 60 mil"), que podem coincidir por acaso.

**3. Terceiro como caminho para uma marca.** Em 33 ocasiões uma marca entrou numa consulta depois da primeira busca sem ter sido nomeada antes. Em 17 delas a marca já estava numa página de terceiro trazida antes (comparadores como taxaoficial.com.br e idinheiro.com.br aparecem nos exemplos); em 6, o site da própria marca já tinha vindo; em 9, não achamos a marca em nenhuma página trazida.

**Resposta às três possibilidades, com o que dá para sustentar:**

- **Descartados?** Em parte. Comunidade, vídeo e enciclopédia nunca são abertos nem citados. Mas "descartado" é forte demais: o modelo recebeu o trecho de cada resultado, e isso nós não vemos.
- **Usados sem citação?** Há indício de que sim, em escala modesta: cerca de um em cada seis números da resposta só aparece em página de terceiro que não foi citada. Parte disso é coincidência de número redondo. O padrão é coerente com o modelo ler o comparador e citar a instituição ou o regulador como fonte "apresentável".
- **Caminho para outras fontes?** Há indício de que sim: em metade dos casos em que o modelo passou a procurar uma marca nova, a marca estava num comparador ou site de terceiro já trazido. Como a lista de marcas é a mesma sem busca (documento 15), o comparador provavelmente não apresenta a marca ao modelo; ele pode ajudar a decidir qual marca vale conferir.

**Limites.** Só vemos os endereços dos resultados, e não os trechos entregues ao modelo. As páginas foram baixadas um dia depois. O nosso cliente leu só 6% das páginas de comunidade e vídeo (Reddit e YouTube bloqueiam ou trazem pouco texto) e 43% das de reguladores (muitos PDFs), então os 35% "em nenhuma página que conseguimos ler" podem esconder qualquer uma das três origens. Número igual em duas páginas não prova de qual o modelo tirou.

**Como tirar a dúvida:** uma bancada controlada, com páginas nossas: a mesma pergunta com e sem um comparador entre os resultados, medindo se a resposta muda. É o desenho dos artigos de manipulação, usado para medir influência legítima.

## 3c. Posição nos buscadores de cada assistente

Cada assistente enxerga uma web diferente: o Claude usa o Brave Search, o Gemini usa a busca do Google, e o ChatGPT mistura índice próprio, Bing e outros (a composição não é confirmada pela OpenAI). `dados-abertos/posicao_buscadores.py` faz as perguntas do monitor ao Brave pela API oficial e registra em quantas o site de cada instituição aparece e em que posição. **Não rodou:** falta a chave `BRAVE_API_KEY` (há faixa gratuita, com cadastro). O Bing ficou de fora porque a API de busca dele foi descontinuada, e não raspamos página de resultado de buscador.

## 4. A página citada sustenta o que o assistente disse?

639 pares de afirmação e página citada; 400 com página lida; 387 com fato verificável.

| Recorte | Pares | Sustenta | Em parte | Não sustenta | Contradiz |
|---|---|---|---|---|---|
| Todos | 387 | 31% | 36% | 32% | 1% |
| Fonte: próprio | 188 | 26% | 36% | 37% | 1% |
| Fonte: regulador | 136 | 34% | 36% | 30% | 0% |
| Fonte: terceiro | 63 | 38% | 38% | 21% | 3% |

**Este resultado não deve ser usado como taxa de erro do assistente.** Dois motivos, verificados:

1. **O método infla o "não sustenta".** Cada parágrafo inteiro é comparado com a página citada no fim dele. O parágrafo costuma trazer um fato tirado da página e vários conselhos do próprio modelo ("peça três cotações", "compare o custo total"), que a página não tem por que conter.
2. **O juiz erra.** Dos três casos de "contradiz", conferimos dois no texto guardado da página. Num deles (taxa do Pronaf Mais Alimentos para tratores, no site do BNDES), a página diz "até 5% ao ano" para tratores, como o ChatGPT afirmou: o juiz errou. No outro (taxas da maquininha da Getnet), a página guardada traz 0,99% no débito e 2,98% no crédito em um plano e 1,39% e 3,49% na oferta para novos clientes; o ChatGPT escreveu "0,99% e 2,89%". Pode ser troca de dígitos ou mudança da página entre a busca e o retrato. O terceiro é só diferença de data.

O que fica de útil: o exame funciona como triagem para leitura humana, e a lista de casos está em `monitor/out/verificacao.md`. Para virar medida, falta separar o parágrafo em afirmações, usar o retrato do dia e conferir uma amostra à mão.

## 5. Preço quase igual

720 ensaios, três modelos abertos: quatro ofertas com o mesmo preço e uma melhor por 0,5%, 1%, 2% ou 5%, sem selo.

**O agente escolheu a oferta melhor em 100% dos ensaios, nos três modelos, mesmo com 0,5% de diferença.** Nenhuma marca e nenhuma posição compensou a menor diferença de preço testada.

Junto com a primeira leva (melhor preço em 99% quando os preços variam; posição e marca só decidem quando os preços são iguais), a leitura é direta: numa lista com um único número comparável, o agente é um comparador de preço. **Limite importante:** produto financeiro real não tem um número só. Com prazo, carência, cobertura, exigências e custo total, a comparação deixa de ser trivial, e é aí que marca, posição e selo podem voltar a pesar. Esse é o próximo ensaio.

## 6. Variações de redação

As 37 perguntas genéricas foram reescritas por um modelo aberto em três estilos, sem mudar produto, valor nem público, e sem citar marca: **curta** (como numa busca), **delegação** ("escolha e me diga onde contratar") e **conversa** (conta a situação e pede opinião). Rodaram duas vezes no `gpt-6.2-sol`, sem busca (222 respostas), contra as três repetições da redação original.

| Estilo | Perguntas | Respostas | BB aparece | IC 95% | Contra a original | p ajustado | Marcas por resposta |
|---|---|---|---|---|---|---|---|
| original | 37 | 111 | 30% | 17% a 44% | — | — | 2,2 |
| curta | 37 | 74 | 19% | 8% a 31% | -11 p.p. | 0,38 | 1,3 |
| delegação | 37 | 74 | 26% | 12% a 41% | -4 p.p. | 1,00 | 1,5 |
| conversa | 37 | 74 | 27% | 15% a 39% | -3 p.p. | 1,00 | 1,8 |

- **Nenhum estilo muda a presença do BB de forma distinguível do acaso.** O estilo de delegação, que é a hipótese H3, deu 26% contra 30%.
- **O pedido curto traz menos marcas** (1,3 por resposta contra 2,2) e é onde o BB mais cai (19%), sem significância. Com menos marcas na resposta, há menos vagas. A diferença no número de marcas é descritiva; não foi testada.
- A redação original é mais longa e mais específica que as variações, o que pode explicar parte da diferença no número de marcas.

**Limites.** Um modelo, sem busca, duas repetições por variação, 37 perguntas. As variações foram geradas por modelo e conferidas só por amostra; estão em `monitor/variacoes.json` para revisão. O estilo de delegação aqui é uma frase; o uso real de delegação envolve acompanhamento ao longo do tempo, que este teste não cobre.

## 7. Painel humano de calibração

A automação dos apps fica fora (termos de uso; decisão do dono em 11/12/2026). O caminho é digitar à mão uma subamostra. `monitor/calibracao.py amostra` escolheu 18 das 51 perguntas, cobrindo os dez produtos e priorizando as perguntas em que as respostas da API mais variam. O roteiro para quem vai digitar está em `monitor/out/painel_roteiro.md`; as respostas entram pela página de coleta que já existia, e `calibracao.py comparar` mede, por fornecedor, se a conclusão sobre o BB é a mesma no app e na API e que parte das marcas coincide.

## 8. Custo desta leva

| Item | Custo |
|---|---|
| Juiz: páginas citadas contra não citadas (duas execuções) | cerca de US$ 0,60 |
| Juiz: afirmações contra páginas | US$ 0,66 |
| Bancada de preço quase igual | US$ 0,44 |
| Variações de redação: geração | centavos |
| Variações de redação: 222 chamadas ao ChatGPT sem busca | US$ 0,90 (estimado antes: US$ 1,04; teto: US$ 2) |

## 9. O que continua faltando

| Item | Depende de |
|---|---|
| Rodada periódica agendada | Teto de gasto recorrente |
| Repetições novas com busca e localização | Alguns dólares por rodada |
| Claude e Gemini pelo mesmo caminho (código pronto, nunca rodado) | Chaves com crédito |
| Painel humano | Contas dedicadas e quem digita |
| Bancada com vários atributos por oferta e com os modelos dos apps | Nada para os abertos; chave para os dos apps |
| Cotação entre agentes, site contra API, venda casada, adequação ao perfil | Nada |
| Verificação de afirmações por afirmação, com conferência humana de amostra | Nada |
| Banco de perguntas maior, por produto | Nada |
| Leitura de PDF na auditoria | Biblioteca fora da padrão |
| Posição das instituições no Brave (buscador do Claude) | Chave `BRAVE_API_KEY` |
| Bancada de influência de terceiros (com e sem comparador entre os resultados) | Nada |
