# Roteiro: Comércio agêntico, fechaduras, não só chaves

Texto de cada slide, notas do apresentador e fontes. Gerado do próprio arquivo `comercio-agentico.pptx` (25 slides; atualizado em 11/12/2026).
Base: README.md, docs/01 a 08 (versões de 02/12/2026) com as correções da revisão `docs/09-revisao-e-atualizacao-2026-12-10.md`,
o teste com agente, o teste do ChatGPT com busca e os rastros de busca (`docs/10`, `docs/11`, `dados-abertos/agente/`, `monitor/out/rastros.md` e `rastros_consultas.csv`, 10/12/2026),
monitor/out/ (modelos abertos em 02/12/2026; ChatGPT em 10/12/2026), dados-abertos/out/of_resumo.csv e of_qualidade.csv (coleta de 02/12/2026), monitor/pedidos.json.
Atualização de 11/12/2026: correções nos slides 1 a 3, 6 a 8, 10, 11, 15 e 17 a 21, e três slides novos (22 a 24, "O que 11/12 mostrou"). Os números de 11/12 vêm dos relatórios gerados
(`monitor/out/estatistica.md`, `monitor/out/relatorio.md`, `monitor/out/nao_citadas.md`, `bancada/out/escolha.md`, `dados-abertos/out/robots_ia.md`); a leitura está em `docs/14`, `docs/15` e `docs/16`.
Onde um número é de uma rodada datada (02/12 ou 10/12), ele foi mantido e o valor de 11/12 aparece ao lado.
Estudo preliminar, só informação pública. Nada aqui é recomendação: as propostas são condicionais.

## Slide 1. Fechaduras, não só chaves

*Comércio agêntico · estudo preliminar*

- O banco ser encontrado e contratado pela IA que o cliente já usa
- Só informação pública. Afirmações de empresas são afirmações, não prova de resultado. Nada aqui é recomendação: as propostas são condicionais.
- Chave
  - o agente do próprio banco
- Fechadura
  - o banco legível para o agente do cliente
- Achado principal (ChatGPT com busca, 10/12/2026, amostra pequena): ele nomeia as marcas antes de buscar e ancora no regulador; o BB está na lista do modelo para consórcio e crédito, fora para seguro, investimento e câmbio; o dado do Open Finance não é lido. Em 11/12, com a busca desligada, o BB apareceu igual: 34% das respostas, contra 33% com busca.

**Rodapé (fonte):** Fontes: README.md (A tese; Limites), docs/01 §1; achado: docs/11 e monitor/out/rastros.md (10/12/2026); busca desligada: monitor/out/estatistica.md §6 (11/12/2026). Estudo de 28/11 a 02/12/2026, revisto em 10/12 (docs/09) e em 11/12 (docs/14 a 16).

**Notas do apresentador:**

> Achado principal da semana (docs/10 e docs/11, 10/12/2026): o ChatGPT pela API com busca nomeia as instituições antes de buscar (71 de 84 respostas) e ancora a resposta no regulador (40% das páginas citadas na contagem de 10/12; na classificação de 11/12, 47% das 505 citações). O BB é a instituição mais nomeada nas consultas (36 de 84), mas por produto varia: está na lista do modelo para consórcio e crédito e fora dela para seguro (salvo o agrícola), investimento e câmbio. O dado do Open Finance não é lido. Amostra pequena: 96 respostas com rastro, dois modelos de um provedor, um dia, API e não o app.
> Tese do estudo: a indústria constrói os próprios agentes (chaves); a proposta é construir fechaduras, ou seja, o banco ser encontrado e contratado pela IA que o cliente já usa (ChatGPT, Claude, Gemini e outros). Quem não está legível para o assistente não entra na resposta.
> Deixar claro desde o início: estudo preliminar, só informação pública, 28/11 a 02/12/2026, revisto em 10/12 e em 11/12/2026; nada é recomendação.
> Reforço de 11/12/2026 (monitor/out/estatistica.md §6; docs/15 §1): o mesmo modelo (gpt-6.2-sol), sem a ferramenta de busca, citou o BB em 34% das respostas, contra 33% com busca, nas 48 perguntas que não citam o BB (diferença de 1 ponto, p = 0,94). A lista de marcas vem do treino; a busca serve para conferir e citar. Os slides 22 a 24 ('O que 11/12 mostrou') detalham.
> Fonte: README.md, seções 'A tese' e 'Limites'; docs/01-banco-encontravel-por-agentes.md §1; docs/09-revisao-e-atualizacao-2026-12-10.md; docs/11-como-o-chatgpt-buscou.md; monitor/out/rastros.md; monitor/out/estatistica.md §5 e §6; docs/15.

## Slide 2. O cliente pergunta à IA dele, e ela escolhe

*O que muda*

- 1. O cliente pergunta
- “Qual consórcio de imóvel você me recomenda contratar?”
- 2. O assistente compara
- ChatGPT, Claude, Gemini, Perplexity: cada um com o que consegue ler ou lembrar
- 3. A resposta cita alguns
- Quem não está legível para o assistente não entra na resposta
- Chave: o agente do próprio banco, dentro do app.
  - Fechadura: o produto do banco achado, comparado e contratado pelo agente do cliente.
- Medido pelo estudo: no ChatGPT pela API (505 citações, 10 e 11/12/2026), 38% são de sites das instituições, 47% de reguladores e governo e 15% de terceiros. Amostra, período e caminho diferentes dos do número ao lado.
- 16%
- das citações do ChatGPT em perguntas sobre bancos vieram de sites de bancos
- AFIRMAÇÃO DE EMPRESA

**Rodapé (fonte):** Fontes: tese, README e docs/01 §1. Pergunta: monitor/pedidos.json, P01 (versão 2026-12-02b). 16%: Ranqia, 124 perguntas ao ChatGPT, 1ª quinzena de jun/2026, citado em docs/01 §2.4. Medição do estudo: monitor/out/estatistica.md §5 (11/12/2026).

**Notas do apresentador:**

> O canal novo é o assistente do cliente. O exemplo de pergunta é o P01 do monitor (monitor/pedidos.json): pedidos feitos como um cliente faria, sem citar banco.
> O 16% é de um estudo da Ranqia (124 perguntas reais ao ChatGPT, 1ª quinzena de jun/2026): sites de bancos foram 16% das citações; comparadores e blogs, 58%. É empresa que vende otimização para IA (GEO), amostra pequena: tratar como afirmação de empresa.
> Medição do estudo, de 11/12/2026 (monitor/out/estatistica.md §5): nas respostas do ChatGPT pela API, com busca, há 505 citações: 38% de sites das próprias instituições, 47% de reguladores e governo e 15% de terceiros. Diverge muito dos 16% do fornecedor. A amostra, o período e o caminho (app contra API) são outros, e aqui instituição fora da nossa lista conta como terceiro.
> Ressalva à frase 'quem não está legível não entra na resposta': no ChatGPT a lista de marcas não mudou entre busca ligada e desligada (slide 22). O que decide a marca é o que o modelo aprendeu no treino; a página serve para conferir e citar.
> Fontes: README.md 'A tese'; docs/01 §1 e §2.4; monitor/out/estatistica.md §5 e §6.

## Slide 3. Três camadas: achar, autorizar, pagar

*Estado da arte · protocolos*

- Achar
- catálogo e descoberta
- MCP: padrão de fato; na Linux Foundation desde 09/12/2025
  - ACP (OpenAI e Stripe, 29/09/2025). A OpenAI recuou do Instant Checkout em mar/2026; em nov/2026 voltou a fechar compra pela ChatGPT Wallet (só EUA)
  - UCP (Google, 11/01/2026)
- Autorizar
- mandato do cliente
- AP2 (Google e mais de 60 empresas, 16/09/2025)
  - Mandato de intenção: regras e limites
  - Mandato de carrinho: itens e preço exatos; trilha não repudiável
- Pagar
- token e identidade do agente
- Visa Intelligent Commerce (30/04/2025)
  - Mastercard Agent Pay (abr/2025)
  - Identidade do agente: Web Bot Auth e Trusted Agent Protocol (out/2025)
- Leitura do estudo: o catálogo é a camada que mais muda. Dado estruturado serve ao agente que lê por API ou protocolo; não há prova de que aumente citação em assistente com busca. Nenhum protocolo cobre cotação, cadastro, adequação ou contrato.
  - Estado em 11/12/2026: UCP, A2A e MCP tiveram atualização na semana. ACP está parado desde julho, AP2 desde abril e o protocolo de identidade da Visa desde out/2025. Não conseguimos abrir a especificação da Mastercard. “Mais de 60 empresas” é número declarado pelos autores.

**Rodapé (fonte):** Fontes: docs/01 §2.1 (estado até 02/12/2026); revisão docs/09 (a.3 e b, fatos 1 a 7), de 10/12/2026. Fontes primárias nas tabelas dos documentos. Estado em 11/12/2026: docs/14 §1.2 e §3.2.

**Notas do apresentador:**

> Os padrões convergem em três camadas: achar (catálogo), autorizar (mandato) e pagar (token). A OpenAI recuou do Instant Checkout em mar/2026 (TechCrunch, 24/03/2026), mas a revisão de 10/12 registra que em 13/11/2026 ela voltou a fechar compra por outro caminho: ChatGPT Wallet, checkout do lojista, só para parte dos assinantes Pro dos EUA. A frase 'a OpenAI desistiu de fechar a compra' ficou datada; a leitura 'o catálogo é o que mais muda' continua.
> A revisão confirmou A2A (Linux Foundation, 23/06/2025) e o binding MCP do ACP (spec de 17/04/2026). Fora da tabela original: Personal Agent Protocol ('Poppy', Sierra e Meta, out/2026), usado na compra com Pix da Agent.Shop (03/12/2026, afirmação da empresa); agentes de compra da Anthropic sem checkout (02/09/2026).
> Atualização de 11/12/2026 (docs/14 §1.2 e §3.2): a leitura 'isso favorece a fechadura de leitura' ganhou ressalva. Dado estruturado serve ao agente que lê por API ou protocolo; não há prova de que aumente citação em assistente com busca. Nenhum protocolo cobre cotação, cadastro, adequação ao perfil ou contrato: todos foram desenhados para carrinho de compras.
> Estado dos repositórios em 11/12/2026: UCP, A2A e MCP com mudanças na semana; ACP sem mudanças desde julho, AP2 desde abril, o protocolo de identidade da Visa (Trusted Agent Protocol) desde outubro de 2025. Não foi possível abrir as especificações do Mastercard Agent Pay nem a do protocolo da Visa. A adoção ('mais de 60 empresas') é declarada pelos próprios autores.
> Fontes: docs/01-banco-encontravel-por-agentes.md §2.1; docs/09-revisao-e-atualizacao-2026-12-10.md (a.1, a.3, b fatos 1 a 7); docs/14 §1.2 e §3.2.

## Slide 4. Bancos informam e comparam; seguradoras cotam

*Estado da arte · quem já se expõe*

- ~16
- bancos com fechadura oficial para assistentes, quase todos de 2026 (e ~10 vizinhos)
- 0
- publicaram uso, conversão ou cliente novo atribuído
- LEVANTAMENTO PÚBLICO
- Transaciona
- Corretoras: Robinhood, Public e Scalable Capital executam ordens; Schwab e Interactive Brokers preparam. Ninguém contrata conta, crédito ou consórcio por agente externo.
- Compara ou cota
- MyInvestor, BBVA, CaixaBank. Seguradoras no ChatGPT (Tuio, Aviva, Liberty Mutual, Plymouth Rock, Esure): cotam no chat, a compra fecha no site.
- Informa
- Halkbank, Garanti BBVA, Itaú Chile: conteúdo do site, quando o cliente chama o banco pelo nome.
- Brasil
- PicPay lê a conta (ChatGPT e Claude). Nenhum grande banco com fechadura de produto. O BB aparece só no pagamento, como emissor (Visa, 11/03/2026).
- A Tuio diz que mais de 20% dos clientes novos vêm de assistentes de IA: afirmação da empresa, sem método, que não separa o app da menção orgânica.

**Rodapé (fonte):** Fontes: docs/03 §1, §4, §5 e §6; docs/02 §1, §2 e §4.1 (até 02/12/2026); docs/09 a.3 (Scalable Capital), revisão de 10/12/2026.

**Notas do apresentador:**

> Dois tipos de fechadura: de produto (informa ou compara, sem login; serve a quem ainda não é cliente) e de conta (o cliente liga a conta; serve a quem já é). A maioria é de conta.
> Todos os bancos ensinam invocação ('@Banco'); nenhuma fonte mostra o assistente sugerindo um banco a quem não o citou.
> Seguro é o produto financeiro que mais avançou no ChatGPT em 2026: cota no chat, compra fora, por regra da OpenAI.
> No Brasil: PicPay só leitura; Pier (seguradora) tem app; Bradesco Seguros compra anúncio. Há ao menos quatro 'BB MCP' de terceiros (risco de marca). O agente patrocinado do Bradesco (08/12) está no próximo slide.
> Revisão de 10/12 (docs/09 a.3): a Scalable Capital (Alemanha, licença bancária) aceita ordens pelo ChatGPT e pelo Claude desde 25/08/2026, então 'só corretoras' vale em essência, mas ninguém contrata conta, crédito ou consórcio por agente externo.
> Fontes: docs/03-bancos-com-fechadura.md §1, §3, §5, §6; docs/02-seguradoras-no-chatgpt.md §1, §3.3, §4.1, §6; docs/09 a.3.

## Slide 5. Um concorrente já aparece dentro do ChatGPT, por anúncio

*O que mudou de 02 a 10/12/2026*

- 08/12/2026
- A OpenAI começa a testar “agentes patrocinados” no ChatGPT, no Brasil
- Entre as sete marcas: Banco Bradesco e Bradesco Seguros
  - O agente do banco explica segmentos, tarifas e benefícios e manda ao canal do banco
  - Ainda não cota nem transaciona; é anúncio marcado, separado da resposta
- NOTICIADO PELA IMPRENSA
- 13/11/2026
- ChatGPT Wallet: a OpenAI volta a fechar compra, no checkout do lojista. Só parte dos assinantes Pro nos EUA.
- 03/12/2026
- Agent.Shop diz ter feito a primeira compra entre agentes com Pix no Brasil. Não diz o banco nem se foi produção.
- AFIRMAÇÃO DE EMPRESA
- 07/12/2026
- Getnet integra o Mastercard Agent Pay às suas APIs. Demonstração simulada, sem data de produção.
- AFIRMAÇÃO DE EMPRESA
- Até 10/12
- BC: nenhuma norma específica nem consulta pública sobre agentes. BB: nenhum lançamento achado.

**Rodapé (fonte):** Fonte: docs/09 parte (a), revisão de 10/12/2026: TI Inside (03, 07 e 08/12/2026); TechCrunch (13/11/2026); Finsiders (03/12/2026); a.2 (buscas sem resultado até 10/12).

**Notas do apresentador:**

> Destaque: em 08/12/2026 a OpenAI começou a testar no Brasil os 'agentes patrocinados', em que o anúncio vira conversa com um agente da marca. Entre as sete marcas estão Banco Bradesco e Bradesco Seguros. O agente do Bradesco explica segmentos, tarifas e benefícios e manda ao canal do banco; o da Bradesco Seguros busca contato antes da cotação. Anúncio marcado e separado da resposta, planos Free e Go. É o caminho pago descrito no docs/02 §3.3, um passo adiante: um concorrente grande já tem agente próprio dentro do ChatGPT, por mídia paga. Não cota nem transaciona (TI Inside, 08/12/2026).
> ChatGPT Wallet (13/11/2026, TechCrunch): o agente da OpenAI compra no checkout do lojista; cartão cadastrado uma vez, biometria a cada compra; só parte dos assinantes Pro dos EUA.
> Agent.Shop (03/12/2026, TI Inside): diz ter feito a primeira compra entre agentes com Pix (agente Muse, da Meta; protocolo Poppy). Afirmação da empresa; não diz qual instituição nem se foi produção.
> Getnet e Mastercard (07/12/2026, TI Inside): Agent Pay na plataforma de APIs da Getnet; demonstração simulada por WhatsApp; sem data de produção nem emissor citado. Afirmação das empresas.
> Regra: Finsiders (03/12/2026) diz que ainda não existe regulação específica; o BC mandou questionário sobre uso de IA. A busca da revisão não achou norma nem consulta pública do BCB, nem lançamento do BB, até 10/12 (docs/09 a.2).
> Fonte: docs/09-revisao-e-atualizacao-2026-12-10.md parte (a): a.1, a.2 e a.3.

## Slide 6. A busca não ajudou o BB, e o Open Finance não entra

*Evidência · ChatGPT com busca, duas rodadas, 10/12/2026; teste sem busca, 11/12/2026*

- BB citado, 39 perguntas | Rodada 1 | Rodada 2 | Em 1º
- ChatGPT gpt-6.2-sol, com busca | 15 (38%) | 15 (38%) | 9 e 9
- ChatGPT gpt-6.2-astra, com busca | 9 (23%) | 11 (28%) | 9 e 9
- Modelos abertos, sem busca (02/12; slide 10) | 36% a 64% | — | 26% a 28%
- Seguro (6)
- sol: 0 e 1 · astra: 0 e 0
- Consórcio (5)
- sol: 2 e 2 · astra: 0 e 2
- 0
- endereços de API de dados abertos entre as fontes das 96 respostas da rodada 1
- Leitura: o total se mantém de uma rodada para a outra; o resultado por produto oscila. Com 5 ou 6 perguntas por produto, uma rodada só não sustenta conclusão por produto.
  - Em 11/12: mesmo modelo, 48 perguntas, BB em 33% com busca e 34% sem busca. Intervalos de 95%: sol 21% a 46%, astra 14% a 38%. Menos de uns 12 pontos não se distingue do acaso.
- MEDIDO PELO ESTUDO
- Ressalvas
- É a API com busca, não o app: sem as instruções, a memória e a personalização dele
  - Não sabemos qual modelo o app usa
  - Duas rodadas no mesmo dia, uma resposta por pergunta em cada
  - Citar não é recomendar
  - Coletas em datas diferentes (02/12 e 10/12): comparação indicativa
- PRELIMINAR

**Rodapé (fonte):** Fontes: docs/10 ('E o ChatGPT, com a busca dele?'); docs/11 ('Duas rodadas, mesmo dia'); monitor/out/placar_assistente.csv; dados-abertos/agente/assistentes.md. API oficial, com busca, 10/12/2026. Em 11/12: monitor/out/estatistica.md §1 e §6.

**Notas do apresentador:**

> Em 10/12/2026 o ChatGPT foi testado pela API oficial da OpenAI, com a busca na web do provedor ligada, em dois modelos (gpt-6.2-sol e gpt-6.2-astra). Rodada 1: 96 respostas, 84 das 42 perguntas do monitor e 12 das três perguntas do teste de dados abertos. Rodada 2, no mesmo dia: as mesmas 42 perguntas, 84 respostas, agora com o rastro da busca (slides 7 e 8).
> Nas 39 perguntas que não citam o BB: gpt-6.2-sol citou o BB em 15 (38%) nas duas rodadas; gpt-6.2-astra em 9 (23%) e 11 (28%). BB em 1º: 9 nas duas rodadas, nos dois modelos. Os modelos abertos sem busca, em 02/12, ficaram entre 36% e 64% citado e 26% a 28% em 1º. Citar o BB não ficou mais frequente com a busca.
> Por produto o resultado oscila: seguro (6 perguntas) 0 e 1 no sol, 0 e 0 no astra; consórcio (5) 2 e 2 no sol, 0 e 2 no astra (o '0 de 5' da primeira rodada virou 2 de 5). Com 5 ou 6 perguntas por produto, uma rodada só não sustenta conclusão por produto (docs/11).
> Rodada 1: nenhum endereço de API de dados abertos do Open Finance entre as fontes das 96 respostas, nem quando a pergunta dava o endereço do diretório (docs/10).
> Ressalvas: API com busca, não o app; não sabemos qual modelo o app usa por padrão; duas rodadas no mesmo dia, uma resposta por pergunta, dois modelos de um provedor; citar não é recomendar; coletas em datas diferentes, comparação indicativa. Claude e Gemini não foram testados (não havia chave de API).
> Atualização de 11/12/2026 (monitor/out/estatistica.md §1 e §6; docs/15 §1 e §2). Teste direto do título: o gpt-6.2-sol respondeu às mesmas perguntas sem a ferramenta de busca, três repetições (144 respostas). Nas 48 perguntas que não citam o BB, o BB aparece em 33% das respostas com busca e em 34% sem busca (diferença de 1 ponto, p = 0,94), com 2,2 marcas por resposta nas duas condições.
> Intervalos de 95%, por reamostragem das perguntas: sol 33% (21% a 46%), astra 26% (14% a 38%). A diferença pareada entre os dois modelos é de 13 pontos nas 39 perguntas comuns (p = 0,02). Com cerca de 50 perguntas, menos de uns 12 pontos não se distingue do acaso; para ver efeito menor, o caminho é mais perguntas, e não mais repetições.
> Os 38% e os 23% a 28% da tabela são das rodadas de 10/12, com 39 perguntas; a base de 11/12 tem 48 perguntas e junta as rodadas. Limites do teste sem busca: um modelo só; duas repetições com busca e três sem.
> Fontes: docs/10-agente-com-ferramenta.md, 'E o ChatGPT, com a busca dele?'; docs/11-como-o-chatgpt-buscou.md, 'Duas rodadas, mesmo dia'; monitor/out/placar_assistente.csv; dados-abertos/agente/assistentes.md; monitor/out/estatistica.md §1 e §6; docs/15 §1 e §2.

## Slide 7. Como o ChatGPT buscou: escolhe as marcas antes

*ChatGPT com busca · os rastros, 10/12/2026*

- 71 de 84
- Escolhe as marcas antes
- respostas em que alguma consulta já nomeia uma instituição
- 77 de 84
- Vai direto aos sites
- respostas usam “site:”. Mais pedidos: gov.br (52 vezes), bcb.gov.br (46), bb.com.br (37)
- 40%
- O regulador é a âncora
- das páginas citadas são de governo e regulador (23% das trazidas). Em 11/12: 47% de 505 citações
- 38 → 3
- Lê muito, cita pouco
- páginas trazidas e citadas, em média, por resposta
- Ressalvas
- 96 respostas com rastro (84 do monitor, 12 do Open Finance); dois modelos de um provedor; um dia
  - É a API com busca, não o app
- Por produto são 4 a 14 respostas: pouco
  - O rastro mostra o que a busca trouxe, não o que o modelo leu
- PRELIMINAR

**Rodapé (fonte):** Fontes: docs/11-como-o-chatgpt-buscou.md (itens 1 a 4; 'Limites') e monitor/out/rastros.md. 84 respostas do monitor com rastro de busca, ChatGPT pela API oficial, 10/12/2026. 47%: monitor/out/estatistica.md §5 (11/12/2026).

**Notas do apresentador:**

> Na segunda rodada de 10/12/2026 guardamos o rastro de busca de todas as 84 respostas do ChatGPT às 42 perguntas do monitor (42 por modelo), mais as 12 do Open Finance: as consultas que o modelo fez e as páginas que cada busca trouxe. São 437 consultas.
> (1) Escolhe as marcas antes de buscar: em 71 de 84 respostas (46 de 56 nas genéricas), alguma consulta já traz o nome de uma instituição. A lista de candidatos vem do que o modelo já sabe; a busca serve para conferir.
> (2) Vai direto aos sites que escolheu: 77 de 84 respostas têm consulta com site:. Os mais pedidos: gov.br (52 vezes), bcb.gov.br (46), bb.com.br (37), caixa.gov.br (13), inter.co (11), itau.com.br (10).
> (3) O regulador é a âncora: governo e regulador são 23% das páginas trazidas e 40% das citadas. Na classificação de 11/12 (monitor/out/estatistica.md §5), reguladores e governo são 47% das 505 citações; sites das instituições, 38%; terceiros, 15%.
> (4) Lê muito e cita pouco: em média 2,2 buscas, 5,2 consultas, 38 páginas trazidas (37,8) e 3 citadas por resposta. Também: 7% das consultas (32 de 437) sem nenhuma palavra em português.
> Correção de 10/12: uma primeira versão usava só 40 respostas que chegaram antes de a coleta ser interrompida; os números acima são das 84.
> Ressalvas: 96 respostas, dois modelos de um provedor, um dia; API com busca, não o app; por produto são 4 a 14 respostas; o rastro mostra o que a busca trouxe, não o que o modelo leu nem por que escolheu o que citou; a classificação de sites por tipo é aproximada.
> Fontes: docs/11-como-o-chatgpt-buscou.md; monitor/out/rastros.md; monitor/out/estatistica.md §5.

## Slide 8. O BB está na memória do modelo, não em todo produto

*ChatGPT com busca · os rastros, 10/12/2026*

- 36 de 84
- respostas nomeiam o BB na consulta: a instituição mais nomeada (Itaú 23, Santander 12, Caixa 10, Sicredi 10)
- O que o ChatGPT digitou na busca
- Consórcio de carro
- “consórcio automóvel 80 mil simulação Porto Seguro Embracon Banco do Brasil Itaú consórcio carro taxa administração”
- Seguro auto
- “seguro auto São Paulo Porto Seguro Azul Auto Itaú seguro auto cotação oficial carro popular”
- Seguro residencial
- “SUSEP seguro residencial apartamento seguro condomínio cotação Brasil Porto Tokio Marine Allianz seguro residencial apartamento”
- Gráfico: 56 perguntas genéricas: respostas, por produto
  - BB na consulta (contagem de respostas): consórcio 4 de 6, crédito 7 de 14, conta 2 de 8, seguro 2 de 8, investimento 0 de 6, câmbio 0 de 4
  - BB citado na resposta (contagem de respostas): consórcio 4 de 6, crédito 7 de 14, conta 3 de 8, seguro 0 de 8, investimento 0 de 6, câmbio 0 de 4
- No seguro, as 2 consultas com o BB são do seguro agrícola; em carro, residência e vida, nenhuma.
- Funil de 11/12 (88 respostas com rastro): site do BB trazido em 29, citado em 15.
- 9 de 56  genéricas em que o BB foi buscado e não foi citado
- PRELIMINAR
- Ressalvas: 96 respostas com rastro, dois modelos de um provedor, um dia; API com busca, não o app; por produto, 4 a 14 respostas; o rastro mostra o que a busca trouxe, não o que o modelo leu. Nomear numa consulta não é recomendar.

**Rodapé (fonte):** Fontes: monitor/out/rastros.md ('Instituições nomeadas'; 'O BB na consulta, na busca e na resposta') e rastros_consultas.csv; docs/11 itens 5 e 6. 84 respostas com rastro, ChatGPT pela API com busca, 10/12/2026. Funil de 11/12: monitor/out/estatistica.md §4.

**Notas do apresentador:**

> Achado corrigido em 10/12/2026 (docs/11, com as 84 respostas): o BB é a instituição mais nomeada nas consultas do ChatGPT, em 36 de 84 respostas (Itaú 23, Santander 12, Caixa 10, Sicredi 10). Nas 56 respostas a perguntas genéricas, que não dão pista de banco, aparece em 20.
> Por produto, nas genéricas (BB na consulta / BB citado na resposta): consórcio 4 e 4 de 6; crédito 7 e 7 de 14; conta 2 e 3 de 8; seguro 2 e 0 de 8; investimento 0 e 0 de 6; câmbio 0 e 0 de 4. No seguro, as duas consultas que nomeiam o BB são do seguro agrícola; nas de seguro de carro, de residência e de vida o BB não aparece em nenhuma consulta.
> Ser buscado não garante ser citado: em 9 das 56 genéricas o modelo nomeou o BB na consulta ou a busca trouxe página do BB, e a resposta não o citou. No seguro agrícola isso aconteceu nos dois modelos: o BB estava na consulta e a resposta citou Tokio Marine, Mapfre e Sompo.
> Consultas reais (gpt-6.2-sol, rastros_consultas.csv): consórcio de carro (P02), seguro auto (P05), seguro residencial (P06), citadas no slide.
> Leitura do docs/11 (amostra pequena, não testada): estar na memória do modelo vem antes de estar na busca, e isso varia por produto; o BB está na lista do modelo para consórcio e crédito, e fora dela para seguro (salvo o agrícola), investimento e câmbio.
> Ressalvas: 96 respostas, dois modelos de um provedor, um dia; API com busca, não o app; por produto são 4 a 14 respostas; o rastro mostra o que a busca trouxe, não o que o modelo leu; nomear numa consulta não é recomendar.
> Funil de 11/12/2026 (monitor/out/estatistica.md §4; 88 respostas com rastro, sem as perguntas que citam o BB): o BB foi nomeado na consulta em 34 respostas, teve o site trazido em 29 e citado em 15; o nome aparece no texto em 28. Em 14 das 29 o site foi trazido e não citado.
> Fontes: monitor/out/estatistica.md §4; monitor/out/rastros.md; monitor/out/rastros_consultas.csv; docs/11 itens 5 e 6 e 'O que isso diz para a tese'.

## Slide 9. Open Finance: só com a dica, e não chega ao dado

*ChatGPT com busca · os rastros, 10/12/2026*

- Sem a dica
- 0 de 6
- Nenhuma consulta menciona Open Finance ou dados abertos
- Com o endereço do diretório
- 5 de 6
- Buscaram as APIs e acharam a documentação (especificação no GitHub, certificação), não os dados
- Por quê
- A ferramenta é um buscador: encontra páginas indexadas e não chama uma API que devolve JSON. O dado estruturado fica invisível para esse caminho.
- No teste com agente que chama ferramentas (slide 14), o obstáculo foi outro: achar o endereço e o dado zerado.
- Ressalvas
- 96 respostas com rastro (84 do monitor, 12 do Open Finance); dois modelos de um provedor; um dia
  - É a API com busca, não o app
- Por produto são 4 a 14 respostas: pouco
  - O rastro mostra o que a busca trouxe, não o que o modelo leu
- PRELIMINAR

**Rodapé (fonte):** Fontes: docs/11 item 8 e dados-abertos/agente/assistentes.jsonl e assistentes.md: 12 respostas às três perguntas do Open Finance, com e sem o endereço do diretório, ChatGPT pela API oficial com busca, 10/12/2026.

**Notas do apresentador:**

> As três perguntas do teste de dados abertos (empréstimo pessoal mais barato, cartão sem anuidade, CDB por % do CDI), feitas ao ChatGPT pela API com busca, em dois modelos, com e sem a dica do endereço do diretório: 12 respostas.
> Sem a dica, nenhuma das consultas das 6 respostas menciona Open Finance ou dados abertos. Com o endereço do diretório na pergunta, 5 de 6 respostas buscaram as APIs. Acharam a documentação (a especificação no GitHub do Open Finance, páginas de certificação), não os dados: a ferramenta é um buscador, que encontra páginas indexadas e não chama uma API que devolve JSON. Um dos dois modelos, numa das perguntas, nem procurou. Entre as fontes das respostas, nenhum endereço de API de dados abertos (docs/10).
> Leitura do docs/11 (amostra pequena, não testada): para o assistente de hoje, uma página pública clara, com produto, preço e condição, vale mais que a API; a API serve a outro tipo de agente, o que chama ferramentas (conector, MCP), testado no docs/10.
> Fontes: docs/11 item 8 e 'O que isso diz para a tese'; dados-abertos/agente/assistentes.jsonl; dados-abertos/agente/assistentes.md; docs/10.

## Slide 10. Monitor: o BB é citado em 49% das respostas

*Linha de base · modelos abertos, sem busca, 02/12/2026*

- 117
- respostas: 39 pedidos de cliente × 3 modelos
- Coluna de 11/12: placar atual, com 48 pedidos (Qwen, 39). Com cerca de 50 perguntas, menos de uns 12 pontos entre modelos não se distingue do acaso.
- 49%
- citam o BB (57 de 117)
- 26%
- põem o BB em 1º lugar (31 de 117)
- MEDIDO PELO ESTUDO
- Modelo (API) | BB citado | BB em 1º | BB citado, 11/12
- Qwen3.8 | 64% | 26% | 64%
- DeepSeek-V4-Pro | 36% | 26% | 29%
- Kimi-K3 | 46% | 28% | 42%
- Não é o que o cliente vê
- 3 modelos abertos chamados por API, sem busca na web e sem o app de consumo
  - Uma rodada, 02/12/2026; amostra pequena
  - Citar não é recomendar: a resposta pode citar para desaconselhar
  - Inclui pedidos de persona com perfil de cliente BB (P29 a P42)
  - O ChatGPT, com busca, foi testado à parte: slides 6 a 9
- PRELIMINAR

**Rodapé (fonte):** Fonte: monitor/out/placar_assistente.csv e placar_respostas.csv, fonte api: 117 respostas (39 pedidos × 3 modelos), sem busca na web, de 02/12/2026. Coluna de 11/12: monitor/out/relatorio.md, que soma 367 respostas com o ChatGPT. Margem de erro: docs/15 §2.

**Notas do apresentador:**

> Monitor de recomendação por IA: os mesmos pedidos de cliente (sem citar banco) feitos a assistentes; conta quais instituições cada resposta cita e em que ordem.
> O placar tem 117 respostas: 42 pedidos, menos 3 que já citam o BB no texto (ficam fora), vezes 3 modelos. Por modelo: Qwen3.8 64% citado e 26% em 1º; DeepSeek-V4-Pro 36% e 26%; Kimi-K3 46% e 28%.
> Ressalva obrigatória: são modelos abertos chamados pela API, sem busca na web e sem o app. É aproximação, não o que o cliente vê. Entre os pedidos há personas desenhadas em produtos em que o BB é forte (P29 a P42), o que puxa a presença do BB para cima.
> Linha de base sem busca: o que o modelo lembra. O ChatGPT pela API oficial, com busca, foi testado à parte em 10/12/2026 (slides 6 a 9).
> Outros estudos, todos de empresas que vendem GEO: índice naia (out/2026) põe o BB em 4º, 38 pontos contra 69 do Nubank (docs/01 §2.4).
> Valores atuais (monitor/out/relatorio.md de 11/12, 48 pedidos): Qwen 64% (25 de 39 respostas), Kimi 42% (20 de 48), DeepSeek 29% (14 de 48). A diferença entre DeepSeek e Kimi, de uns 10 pontos, está dentro do ruído: com cerca de 50 perguntas, menos de uns 12 pontos não se distingue do acaso (docs/15 §2).
> Fontes: monitor/out/placar_assistente.csv e placar_respostas.csv (só a fonte api, 02/12/2026); monitor/out/relatorio.md ('Aviso', 'BB por assistente'), regerado em 11/12 com 367 respostas; README 'Limites'.

## Slide 11. Aparece no crédito; some no seguro

*Linha de base · modelos abertos, por produto*

- Gráfico: % das respostas, por produto
  - BB citado: banco (n=6) 100%, crédito (n=33) 76%, consórcio (n=15) 53%, previdência (n=6) 50%, conta (n=15) 40%, câmbio (n=6) 33%, investimento (n=12) 33%, seguro (n=18) 17%, cartão (n=3) 0%, pagamentos (n=3) 0%
  - BB em 1º: banco (n=6) 50%, crédito (n=33) 52%, consórcio (n=15) 13%, previdência (n=6) 33%, conta (n=15) 27%, câmbio (n=6) 0%, investimento (n=12) 8%, seguro (n=18) 11%, cartão (n=3) 0%, pagamentos (n=3) 0%
- Crédito
- 76% citado · 52% em 1º
- 33 respostas. O BB é a instituição mais citada.
- Poucas respostas por produto: só os extremos (crédito alto, seguro baixo) são confiáveis.
- Consórcio
- 53% citado · 13% em 1º
- 2 de 15 em 1º. Rodobens (67%) e Embracon (53%) aparecem tanto ou mais; com 15 respostas, a diferença não se distingue do acaso.
- Seguro
- 17% citado · 11% em 1º
- 2 de 18 em 1º, só nos pedidos do agro. Em vida, auto e residencial o BB não aparece em nenhum modelo.

**Rodapé (fonte):** Fonte: monitor/out/placar_respostas.csv, só a fonte api: 117 respostas, 3 modelos abertos sem busca, 02/12/2026 (o relatorio.md de 11/12 soma o ChatGPT e dá crédito 62%, consórcio 38% e seguro 11%). n = respostas por produto.

**Notas do apresentador:**

> Por produto (respostas sem os pedidos que já citam o BB): crédito 76% citado e 52% em 1º; consórcio 53% e 13% (2 de 15), com Rodobens 67% e Embracon 53%; seguro 17% e 11% (2 de 18), só no agro. Nos pedidos de seguro de vida (P04, P40), auto (P05) e residencial (P06) o BB não aparece em nenhum dos três modelos.
> Cartão e pagamentos têm só 3 respostas cada: não tirar conclusão daí.
> Consórcio é o produto em que o BB lidera em carteira, e aparece em 1º em só 2 de 15 respostas: é a lacuna que o piloto da PC-13 mira.
> Mesma ressalva do slide anterior: modelos abertos por API, sem busca, sem o app.
> Ressalva de 11/12 (docs/15 §2): com 15 respostas, 53% contra 67% não se distingue do acaso. Só os extremos (crédito alto, seguro baixo) são confiáveis.
> Fonte: monitor/out/placar_respostas.csv filtrado na fonte api (modelos abertos, 02/12/2026); as mesmas tabelas estavam no relatorio.md de 02/12 ('BB por produto'; 'Pedidos em que o BB não aparece'). O relatorio.md regerado em 11/12 soma o ChatGPT (367 respostas) e dá outros percentuais por produto: crédito 62%, consórcio 38%, seguro 11%.

## Slide 12. O BB publica o produto, mas zera o preço do crédito

*Dados abertos do Open Finance*

- Gráfico: % dos produtos de crédito (sem cartão) com taxa publicada
  - Crédito com taxa publicada: Nubank 100%, Sicredi 100%, Santander 97%, Sicoob 91%, Itaú 91%, Bradesco 86%, Caixa 68%, Inter 47%, BB 36%
- 23 de 36
- produtos de crédito do BB com taxa zero (64%), o pior dos nove
- Inclui consignado, pessoal, veículos e todo o crédito rural
  - O BCB publica a taxa que a API zera: 3,62% a.m. no pessoal (27º de 80)
  - No cartão o BB vai bem: 37 de 41 com anuidade e juros (90%)
- MEDIDO PELO ESTUDO

**Rodapé (fonte):** Fontes: dados-abertos/out/of_resumo.csv (pct_emprestimo_com_taxa) e docs/04 §3. Coleta de 02/12/2026, nove instituições. BCB: Olinda, taxas de 11 a 17/11/2026, via docs/04 §3.

**Notas do apresentador:**

> A Fase 1 do Open Finance já obriga a publicar produtos, tarifas e canais em APIs abertas, sem dado de cliente. É a fechadura que já existe por regra.
> O BB publica 23 das 25 famílias e abre em qualquer cliente HTTP. Mas 23 dos 36 produtos de crédito (sem cartão) vêm com taxa zerada, inclusive consignado, pessoal, veículos e todo o rural. Sicredi e Nubank: 100% com taxa.
> O dado existe: o BCB publica a taxa do BB no pessoal não consignado (3,62% a.m., 27º de 80) e no consignado INSS (1,81% a.m., 16º de 37), semana de 11 a 17/11/2026.
> No cartão PF o BB vai bem (37 de 41 com anuidade e juros).
> Fontes: dados-abertos/out/of_resumo.csv; docs/04-open-finance-dados-abertos.md 'Resumo' e §3.

## Slide 13. Um agente consegue usar isso hoje? Em parte

*Dados abertos · lido dos dados baixados por script, sem agente*

- “Qual banco tem o empréstimo pessoal mais barato?”
- Não
- O BB vem zerado. O Inter publica os valores de exemplo da especificação. Hoje o ranking do BCB responde melhor.
- “Quero um cartão sem anuidade.”
- Sim, em boa parte
- O BB tem 31 cartões PF, 7 sem anuidade para todos. A anuidade vem como distribuição do que se pagou, não como regra.
- “Onde o CDB paga mais % do CDI?”
- Sim, com ressalvas
- Dá para ordenar, mas sem data de referência e com prazo em faixas largas. O BB fica no fim da fila: no máximo 100% do CDI.
- Abre em cliente comum
- BB: 23 de 23 famílias. Caixa, Bradesco, Inter e Sicoob só abrem com a raiz ICP-Brasil.
- Seguro do grupo fora do ar
- Open Insurance da Brasilseg: certificado vencido em 25/11/2026, 27 de 27 endpoints falham. Seguia vencido em 10/12.
- Consórcio
- Não existe em nenhuma API do país: nem na norma, nem no diretório.
- LIDO DOS DADOS BAIXADOS POR SCRIPT
- Nenhum agente participou: é a leitura do que um agente encontraria. O teste com agente vem a seguir.

**Rodapé (fonte):** Fontes: docs/04 §2, §4, §5 e §6; of_resumo.csv e of_qualidade.csv (coleta por script de 02/12/2026). Certificado reconferido em 10/12/2026: docs/09 a.1 e c.2 item 3.

**Notas do apresentador:**

> Atenção: este slide descreve o que um script baixou em 02/12/2026 e o que um agente encontraria nesses dados. Nenhum agente participou. O próximo slide traz o teste com agentes de verdade (10/12/2026).
> P1 (empréstimo pessoal mais barato): não. Pelos dados, um agente acharia que o BB não tem preço e que o Inter cobra 8,7% a.m. no consignado, valor de exemplo da especificação. A faixa mostra o que clientes pagaram, não o que este cliente pagaria.
> P2 (cartão sem anuidade): sim, em boa parte. O Santander não registra API de cartão.
> P3 (CDB por % do CDI): sim, com ressalvas. BB: maior CDB a 100% do CDI.
> Abertura: o BB usa certificado comum (DigiCert); quatro pares usam ICP-Brasil, que um cliente HTTP padrão não aceita (103 de 220 chamadas só abriram com a raiz ICP-Brasil). Seguro: o Open Insurance da Brasilseg está com certificado vencido desde 25/11/2026; a revisão reconferiu em 10/12/2026 e seguia vencido. Os '27 de 27' são endpoints (família × versão) de 10 famílias, não 27 famílias (docs/09 c.2 item 3). Consórcio: fora da Res. Conjunta 1/2020, do diretório e da especificação.
> Fontes: docs/04-open-finance-dados-abertos.md §2, §4 (P1, P2, P3), §5 e §6; docs/09 a.1.

## Slide 14. Com ferramenta, o agente quase não chega ao dado

*Dados abertos · teste com agente, 10/12/2026*

- Sem dica
- 9 execuções: o agente só sabe que pode abrir endereços
- 0 de 9
- foram ao Open Finance
- 8 de 9
- responderam de memória (declarado)
- Com o endereço do diretório
- 9 execuções: recebem o diretório de participantes
- 9 de 9
- abriram o diretório
- 3 de 9
- chegaram a uma API de produto
- O que os agentes encontraram
- O diretório tem 4,4 milhões de letras: não cabe na leitura de um agente. Vários chutaram endereços que não existem
  - Dois agentes leram taxa zero no BB e descartaram o número
  - Só o cartão funcionou de ponta a ponta (um modelo, com BB e Nubank)
- Ressalvas
- Amostra pequena: 18 execuções, uma rodada; contagens, não taxas
  - Modelos abertos (DeepSeek V4 Pro, Qwen3.8, Kimi K3) pela API
  - O ChatGPT foi testado à parte, com a busca dele; Claude e Gemini não foram testados
  - Busca na web desligada de propósito
- PRELIMINAR

**Rodapé (fonte):** Fontes: docs/10-agente-com-ferramenta.md ('Resultado'; 'Limites') e dados-abertos/agente/resumo.md. Teste de 10/12/2026: 18 execuções, 3 perguntas, 3 modelos abertos.

**Notas do apresentador:**

> Faltava pôr um modelo de verdade para decidir, sozinho, que endereços abrir. Teste de 10/12/2026: as três perguntas do docs/04 (empréstimo pessoal mais barato, cartão sem anuidade, CDB por % do CDI), três modelos abertos pela API (DeepSeek V4 Pro, Qwen3.8 2,4T, Kimi K3), até 10 passos, ferramenta para abrir endereços https só de leitura e só de dados abertos (BCB, diretórios do Open Finance e do Open Insurance, servidores do teste do docs/04), certificados padrão.
> Sem dica: 0 de 9 foram ao Open Finance; foram ao Banco Central e tentaram sites de banco; 8 responderam de memória (o que o modelo declarou) e uma desistiu.
> Com o endereço do diretório: 9 de 9 abriram o diretório e só 3 de 9 chegaram a uma API de produto. O diretório tem 4,4 milhões de letras; vários chutaram endereços inexistentes (api.bb.com.br, api.itau.com.br).
> Quem chegou viu os mesmos defeitos do script: dois agentes, em execuções separadas, abriram a API de empréstimo pessoal do BB, leram taxa zero e descartaram o número. Bradesco e Caixa falharam por certificado. Só o cartão funcionou de ponta a ponta (Kimi K3, APIs de cartão do BB e do Nubank). No CDB, nenhum chegou à API. Sem o dado, a memória erra: um modelo deu 1,5% a 3,5% a.m. para o pessoal do BB; o BCB publica 3,62%.
> Leitura do docs/10: publicar o dado não basta para ser encontrado; um ponto de entrada pequeno por instituição (MCP ou arquivo de descoberta) atacaria isso, mas é hipótese não medida.
> Limites: amostra pequena; modelos abertos (o ChatGPT foi testado à parte, com a busca dele, nos slides 6 a 9; Claude e Gemini não foram testados); busca desligada; laço simples (ação em JSON), páginas cortadas em 6 mil letras; lista de endereços estreita nesta rodada; uma rodada anterior descartada.
> Fontes: docs/10-agente-com-ferramenta.md; dados-abertos/agente/resumo.md.

## Slide 15. No Brasil, ninguém propõe um formato

*Formato de dados para agentes*

- Brasil
- A Febraban recomenda expor produtos de forma padronizada para agentes (nov/2026), sem padrão, guia ou grupo de trabalho
  - O Open Finance revisou os dados abertos em 2026 só para aceitar CNPJ alfanumérico
  - Faltam unidade da taxa, data de referência e consórcio
  - O BCB publica a taxa de administração do consórcio, mas num ZIP em CSV: um modelo disse “~12%” para o BB; o BCB diz 20,71% (imóveis)
- Precedentes de fora
- Austrália (CDR): público, obrigatório, taxa tipada e vigência. Ainda assim, 86 de 88 bancos com problema no dado (jan/2025)
  - Reino Unido: a API de produto parou na v2.2; ninguém a usa
  - schema.org e llms.txt: os bancos marcam a página e deixam a taxa vazia; o llms.txt é mapa, não dado
  - Em 11/12/2026, 13 de 52 sites de instituições brasileiras têm llms.txt; o do BB não tem. Não há efeito demonstrado sobre citação, nem do arquivo nem do schema.org
  - Nenhum banco, sozinho, escreveu um padrão de dado de produto: o espaço está vago
- HIPÓTESE, NÃO TESTADA
- Quem escreve o padrão vira referência e entra no treino dos próximos modelos: mecanismo plausível, não provado. Aposta de 12 a 24 meses, mensurável no monitor.

**Rodapé (fonte):** Fonte: docs/05 'Resumo', §1.1, §1.2, §2.1, §3.3 e §3.4. Pesquisa de 02/12/2026. Taxa do consórcio: BCB, data-base 09/2026 (arquivo de 17/11/2026), calculada em docs/05 §1.1. llms.txt: dados-abertos/out/robots_ia.md (11/12/2026) e docs/14 §1.2.

**Notas do apresentador:**

> Pergunta do estudo: alguém propõe um formato de dado de produto que agentes leiam? No Brasil, não. A Febraban recomenda (Estudo de Tecnologias Emergentes 2026, p. 14 e 18; texto conferido pela revisão de 10/12), mas não define. O Open Finance só mudou o CNPJ em 2026.
> O melhor precedente é a Austrália (CDR Product Reference Data), com cinco anos de problemas de qualidade. O Reino Unido mostra o risco oposto: API que ninguém usa.
> No consórcio, o BCB já publica a taxa por administradora (BB Consórcios: imóveis 20,71%, 30ª de 66; automóveis 15,34%, 47ª de 101; data-base 09/2026). Um formato bom também espalha onde o BB é caro.
> 'Virar referência': há evidência de que o que o modelo sabe cresce com o número de documentos no treino (Kandpal et al., 2023), mas nenhum estudo mostra que ser autor de um padrão aumenta recomendação. Tratar como hipótese.
> Atualização de 11/12/2026: 13 dos 52 sites de instituições lidos publicam llms.txt (dados-abertos/out/robots_ia.md), entre eles C6, Sicredi, Mapfre, Safra, Stone e PicPay; o bb.com.br não. A leitura dos artigos (docs/14 §1.2) não achou efeito demonstrado do arquivo sobre menção em IA, nem evidência causal de que dados estruturados aumentem citação. A lista de 52 sites não tem o Bradesco: a contagem pode estar subestimada.
> Fonte: docs/05-formato-de-dados-para-agentes.md 'Resumo', §1.1, §1.2, §2.1, §3.2 a §3.5; docs/09 (b) fato 13; dados-abertos/out/robots_ia.md; docs/14 §1.2.

## Slide 16. Ler é simples; recomendar e contratar puxam regra

*Regras no Brasil para vender por agente de terceiro*

- Ler e informar
- Permitido e barato, em regra. Sem dado pessoal, não pede base legal nova (LGPD).
- Recomendar
- Puxa adequação do produto ao cliente: Res. CMN 4.949/2021 (banco) e Res. BCB 155/2021 (consórcio).
- Contratar
- CET antes do crédito. A oferta vincula (CDC, art. 30). Arrependimento em 7 dias (CDC, art. 49). Se o agente intermedeia, pode cair na regra de correspondente: em aberto. No cartão Visa, o portador responde pelo agente (regras de 24/10/2026).
- Nenhuma norma brasileira trata o agente do cliente como figura própria. BCB: sem norma específica para pagamento por agente. SUSEP: sem posição pública.
- LEITURA DO ESTUDO, NÃO PARECER

**Rodapé (fonte):** Fontes: docs/01 §2.5 e §2.3; docs/02 §6; correções da revisão docs/09 (b, fatos 12, 14, 15 e 16), de 10/12/2026. Leitura do estudo, não parecer jurídico.

**Notas do apresentador:**

> Em linguagem simples, três degraus. Ler e informar: permitido e barato em regra; a fase sem dado pessoal não pede base legal nova. Recomendar: puxa o dever de adequação (Res. CMN 4.949/2021 para banco; Res. BCB 155/2021 para consórcio e instituições de pagamento). Contratar: CET antes do crédito (Res. CMN 4.881/2020, que revogou a 3.517/2007; correção da revisão de 10/12), oferta que vincula (CDC art. 30), responsabilidade pelos representantes (art. 34), arrependimento em 7 dias fora do estabelecimento (art. 49); se o agente de terceiro encaminha proposta, pode cair na figura de correspondente (Res. CMN 4.935/2021). A Res. Conjunta 17/2025 revogou o art. 8º (não o 5º), trata de nome e apresentação ao público e não fala de agente de IA. No cartão, a regra 4.1.23.10 das Visa Core Rules (edição de 24/10/2026) diz que o portador responde pelos atos do provedor do agente; o MED e o 'erro do agente' seguem não verificados.
> Seguro: Res. CNSP 382/2020 (conduta) e 408/2021 (meios remotos). Consórcio: Lei 11.795/2008 e Res. BCB 285/2023. IA: PL 2338/2023, estado em dez/2026 não confirmado.
> BCB sem norma específica para pagamento por agente; a 'consulta pública em preparo' era só expectativa de um consultor (Finsiders, 17/07/2026) e o BC não anunciou nenhuma até 10/12/2026 (docs/09 fato 12). SUSEP sem norma nem posição pública sobre venda por assistente.
> É leitura do estudo; não substitui parecer jurídico (premissa AG05).
> Fontes: docs/01 §2.5 (tabela e 'Leitura'), §2.3; docs/02 §6 'SUSEP'; docs/09 (b) fatos 12, 14, 15, 16 e 37.

## Slide 17. Quatro etapas; cada uma só se a anterior passar

*Proposta condicional PC-13 · BB encontrável por agentes*

- Monitor de presença
- Medir antes de mexer em nada.
- Custo baixo
- Fechadura de leitura
- Um produto, só dado público, sem dado de cliente. MCP, A2A, REST e feed.
- Baixo a médio
- Simulação consentida
- O agente pede, o cliente consente; contratação ainda no app, com a origem do agente.
- Depende das anteriores
- Transação e negociação
- Mandato assinado e política de preço publicada para agentes.
- Custo alto
- Premissas (nenhuma testada)
- AG02: sem dado claro do BB, os assistentes erram as condições do BB (testável no monitor). Em 11/12, o ChatGPT citou reguladores (47%) e sites das instituições (38%), não comparadores
  - AG03: dado padronizado e público aumenta a exatidão dos agentes com ferramenta (testável com controle). Para presença em assistente com busca, não há evidência
  - AG04 e AG05: conversão do lead e enquadramento como informação (só com dado interno e parecer jurídico)
- Ponto de virada
- Se em 12 semanas a presença na categoria exposta não subir mais que no controle, e os agentes quase não chamarem o endpoint, a PC-13 para no monitor.
  - Ressalva de 11/12: com cerca de 50 perguntas, menos de uns 12 pontos não se distingue do acaso, e a marca vem do treino. Medir também exatidão.

**Rodapé (fonte):** Fonte: docs/01 §4 (PC-13: etapas, premissas AG01 a AG06, custo, ponto de virada). Versão de 02/12/2026. Notas de 11/12: monitor/out/estatistica.md §5 e §6; docs/14 §1.2; docs/15 §2.

**Notas do apresentador:**

> PC-13 é condicional: cada etapa só começa se a anterior passar no ponto de virada. (1) Monitor de presença ('share of model'). (2) Fechadura de leitura: um produto, só dado público, sem dado de cliente, sem transação, servida por MCP, A2A, REST e feed, com esquema no molde da Fase 1 do Open Finance e identidade do agente verificada quando houver. (3) Simulação com consentimento (login ou Open Finance); contratação no app, com link que leva a origem. (4) Transação e negociação com mandato assinado (molde AP2) e política de preço publicada para agentes.
> Premissas AG01 a AG06, nenhuma testada; AG01 (quanto já se pergunta ao assistente antes de comprar) e AG04 (conversão) só com dado interno; AG05 pede parecer jurídico; AG06 (fraude por mil não maior que na compra humana) só na fase de transação.
> O teste com agente de 10/12 (docs/10) sugere que a etapa 2 precisa de porta de entrada direta, não só de dado publicado: hipótese, não medida.
> Retorno: não há valor que se defenda antes do monitor.
> Atualização de 11/12/2026. AG02 foi reescrita: a parte 'respondem com comparadores' não se confirmou no ChatGPT pela API, em que as fontes citadas são reguladores (47%) e sites das instituições (38%); comparadores e calculadoras receberam 2 citações em 128 páginas trazidas (monitor/out/estatistica.md §5). AG03 ficou restrita à exatidão em agentes com ferramenta: não há evidência causal de que dado estruturado aumente citação (docs/14 §1.2), e no ChatGPT a lista de marcas não mudou com a busca ligada ou desligada (estatistica.md §6).
> Ponto de virada: com o monitor atual (51 perguntas, 5 a 14 por produto), menos de uns 12 pontos não se distingue do acaso. O piloto precisa de mais perguntas de consórcio, e não de mais repetições. Como a marca vem do treino, 12 semanas podem não bastar para ver efeito na presença. Medir também exatidão e chamadas ao endpoint (docs/15 §1 e §2).
> Fonte: docs/01-banco-encontravel-por-agentes.md §4 (PC-13); docs/10 'O que isso diz para a tese'; monitor/out/estatistica.md §5 e §6; docs/14 §1.2; docs/15 §1 e §2.

## Slide 18. Consórcio de imóvel tratado, automóvel de controle

*PC-13 · piloto de 90 dias*

- semana
- Pré-registro do monitor
- Linha de base (2 rodadas)
- Construir a leitura + parecer
- Publicar (só imóvel)
- Monitor semanal; imóvel × auto
- Decisão: abrir auto ou parar
- Ressalvas de 11/12: coleta pela API oficial; nos apps, só painel humano, porque os termos de uso proíbem coleta automática. Com poucas perguntas por produto, menos de uns 12 pontos não se distingue do acaso.
- Por que consórcio
- 13,2%
- das cotas ativas; R$ 157,5 bi em carteira (3T26)
- Produto padronizado
  - Regulamento já público por norma
  - Fora do Open Finance: ninguém serve o dado
  - Sem corretora nem seguradora no meio
- AFIRMAÇÃO DE EMPRESA

**Rodapé (fonte):** Fontes: docs/01 §4.1 (cronograma e monitor); consórcio: Análise do Desempenho 3T26 do BB, PDF p. 95, citada em docs/01 §3 (dado divulgado pelo banco). Ressalvas de 11/12: docs/14 §4 e docs/15 §2.

**Notas do apresentador:**

> Piloto de 13 semanas. Semanas 1 e 2: fixar perguntas, assistentes, métricas e limiares (pré-registro). 3 e 4: linha de base, duas rodadas. 3 a 6: construir a fechadura de leitura só para consórcio de imóvel (MCP, cartão A2A, REST e feed; registro de chamadas; parecer jurídico). 7: publicar imóvel; automóvel fica de controle. 7 a 12: monitor semanal e diferença em diferenças. 13: decidir abrir automóvel (desenho escalonado) e passar à simulação, ou parar no monitor.
> Por que consórcio: o BB lidera (13,2% das cotas ativas, R$ 157,5 bi, Análise do Desempenho 3T26, p. 95: número divulgado pelo próprio banco; o acervo de RI não está neste repositório, segundo docs/09 d); produto padronizado; regulamento público (Res. BCB 285/2023); fora do Open Finance; 100% do BB, sem corretora. Seguro fica como segundo produto: mais referência externa, mais partes.
> Monitor do piloto: ChatGPT, Claude, Gemini, Grok, Meta AI, Perplexity; conta nova, sem memória, busca ligada quando houver; três repetições por pergunta. Coleta pela API oficial de cada provedor. Nos apps, só painel humano (pessoa digitando, conta dedicada), porque os termos de uso proíbem coleta automática na interface (docs/14 §4; reler a cláusula antes de decidir).
> Ressalva de 11/12 sobre a diferença em diferenças: com 5 a 14 perguntas por produto, menos de uns 12 pontos não se distingue do acaso; o piloto pede mais perguntas de consórcio, e não mais repetições (docs/15 §2).
> Fonte: docs/01 §4.1 e §3; docs/14 §4; docs/15 §2.

## Slide 19. Consertar o que existe; controlar antes do dinheiro

*Propostas condicionais PT-1 e PT-4*

- PT-1 · Consertar a fechadura que já existe e criar a do consórcio
- Renovar o certificado do seguro (vencido desde 25/11); corrigir o host da capitalização
  - Preencher as 23 taxas zeradas; corrigir page-size e CNPJ
  - Cartão de produto para agentes: taxa, unidade, data, link
  - Família opendata-consortium e checagem de plausibilidade contra o BCB
- 36% → 100%
- crédito com taxa
- 0 → 27
- endpoints do seguro no ar
- CONDICIONAL
- Premissas OF1 a OF3: não testadas
- PT-4 · Controles para agentes antes de tocarem dinheiro
- Inventário: dono, dados, ferramentas, permissão
  - Privilégio mínimo por ferramenta
  - Teste adversarial (ex.: AgentDojo) antes de liberar escrita. Em estudo externo, ataque adaptativo teve sucesso médio de 78,8%; um detector como filtro só baixou de 93,6% para 84,2%
  - Trilha de cada ação; contestação “erro do agente”
- 30%
- dos bancos fazem red teaming de LLM (pesquisa do setor)
- CONDICIONAL
- Premissas SA1 e SA2: não testadas

**Rodapé (fonte):** Fontes: docs/06 (PT-1 e PT-4); docs/04 §7; docs/09 a.1. Metas medidas com o script de dados abertos (02/12/2026). 30%: Pesquisa Febraban 2026, Vol. 2, p. 26, via docs/06. Ataque adaptativo: BrowseSafe++, via docs/14 §3.4 (leitura de 11/12/2026).

**Notas do apresentador:**

> PT-1 é o chão da PC-13: o dado que qualquer agente já pode ler hoje. Ações: renovar o certificado do Open Insurance do seguro do grupo e corrigir o host da capitalização; preencher as 23 taxas zeradas (o BCB já publica a taxa do BB em duas delas); corrigir conformidade (page-size, CNPJ, erros 500 e 503); cartão de produto para agentes no site; família opendata-consortium e checagem de plausibilidade contra a taxa que o BCB publica. Metas: crédito com taxa de 36% para 100%; endpoints do seguro no Open Insurance de 0 para 27 de 27 (são 10 famílias; docs/09 c.2 item 3). Em 10/12/2026 o certificado seguia vencido (docs/09 a.1). O teste com agente (docs/10) mostrou dois agentes descartando o BB por lerem taxa zero. Premissas OF1 a OF3 não testadas. Risco: publicar a taxa também expõe onde o BB é caro.
> PT-4: inventário de agentes, privilégio mínimo, teste adversarial antes de liberar escrita e trilha de cada ação. No setor, só 30% dos bancos fazem red teaming de LLM (Pesquisa Febraban 2026, Vol. 2, p. 26; dado de pesquisa, autodeclarado). Premissas SA1 e SA2 não testadas.
> Evidência externa lida em 11/12/2026 (docs/14 §3.4): com ataque adaptativo (BrowseSafe++), o sucesso médio do ataque foi de 78,8%, e um detector usado como filtro baixou de 93,6% para 84,2%. No WASP, o agente é desviado em 17% a 86% dos casos e o atacante conclui 0% a 17%. A meta da SA1 parece otimista diante desses números. Leitura feita por modelos, ainda sem conferência humana.
> Fonte: docs/06-propostas-pt1-e-pt4.md (PT-1 e PT-4); docs/04 §7; docs/09 a.1; docs/10; docs/14 §3.4.

## Slide 20. Compra por agente muda o dado de fraude e de oferta

*Riscos e lacunas*

- Fraude
- FZ1: modelos treinados em sessão humana podem bloquear mais compra legítima por agente
  - FZ3: perda nova, o agente erra ou é manipulado e o cliente contesta
  - FZ5: fechadura aberta atrai raspagem, leads sintéticos e sondagem de preço
- Personalização
- PZ1: a pergunta do agente traz intenção explícita (produto, valor, prazo)
  - PZ3: com agente comparando, a sensibilidade a preço sobe. Primeira evidência, em bancada: melhor preço em 99% dos ensaios (modelos abertos, preços fictícios; slide 23)
  - PZ4: oferta empurrada a agentes pode ser filtrada como anúncio
- O que não sabemos
- Quanto da compra de consórcio e seguro já passa por assistente
  - A conversão de qualquer banco ou seguradora dentro do ChatGPT
  - Se algum assistente grande lê as APIs do Open Finance
  - Quem responde pelo erro do agente no Pix (no cartão Visa, o portador)
- HIPÓTESE, NÃO TESTADA
- As hipóteses de fraude e personalização só se testam com dado interno.

**Rodapé (fonte):** Fontes: docs/01 §5 (hipóteses FZ1 a FZ5 e PZ1 a PZ4) e §6 (o que não sabemos), atualizado pela revisão docs/09 (b, fato 14), de 10/12/2026. PZ3: bancada/out/escolha.md §1 (11/12/2026).

**Notas do apresentador:**

> A compra por agente é outro padrão: some o sinal de sessão humana (como se segura o celular, digita, navega) e entram identidade do agente, mandato e token por agente. As redes já mandam esses sinais (Visa, Mastercard, AP2, Web Bot Auth).
> Hipóteses de fraude: FZ1 mais falso positivo em compra legítima por agente; FZ2 sinais de mandato predizem melhor que os comportamentais; FZ3 perda nova por erro ou manipulação do agente (injeção de instrução); FZ4 modelo único contra pipeline separado; FZ5 abuso da fechadura aberta.
> Personalização: PZ1 intenção explícita converte mais que a oferta inferida; PZ2 modelos treinados no app subestimam quem compra por agente; PZ3 sensibilidade a preço sobe; PZ4 avisos a agentes tratados como anúncio.
> Todas não testadas; dependem de dado interno.
> O que não sabemos: docs/01 §6. Depois da revisão de 10/12: o status do ACP foi resolvido (binding MCP confirmado); no cartão Visa o portador responde pelo agente (regra de 24/10/2026); no Pix e no MED segue em aberto. Sobre 'se algum assistente lê as APIs do Open Finance': o teste de 10/12 (docs/10) mostra que modelos abertos com ferramenta, sem dica, não foram até elas.
> PZ3 ganhou primeira evidência em 11/12/2026 (bancada/out/escolha.md §1 e §5): com preços diferentes, três modelos abertos escolheram o melhor preço em 99% dos ensaios (157 por modelo). Nos poucos em que não, escolheram Caixa (3), Allianz (2) e Banco do Brasil (1). Preços fictícios e um só número por oferta: é indício, não teste com cliente real. Detalhe no slide 23.
> Fonte: docs/01-banco-encontravel-por-agentes.md §5 e §6; docs/09 (b) fato 14; docs/10; bancada/out/escolha.md.

## Slide 21. Instrumentos reprodutíveis, só com dado público

*O que já roda*

- Monitor de recomendação por IA
- 51 perguntas de cliente (48 sem citar o BB); editáveis por planilha (exportar, editar no Excel, importar)
  - Coleta automática pelas APIs oficiais, com busca na web: Claude, ChatGPT, Gemini, Perplexity e Grok
  - Placar refeito com um comando; estatistica.py dá intervalos, funil e fontes; paginas.py audita as páginas trazidas
- Quatro fontes de resposta
- api
- modelos abertos, sem busca: 135 respostas (117 de 02/12/2026)
- api_web
- APIs oficiais com busca: ChatGPT, 88 respostas (10 e 11/12/2026)
- api_sem_busca
- o mesmo modelo sem a busca: 144 respostas (11/12/2026)
- app
- colada à mão: o que o cliente vê
- RODOU DE VERDADE SÓ NA OPENAI
- Claude, Gemini, Perplexity e Grok: só com respostas simuladas
- Dados abertos e bancada
- Script (of_dados_abertos.py)
- Lê as APIs públicas de nove instituições, sem login; placar de taxa, certificado e conformidade. Cerca de 20 minutos; foto de 02/12/2026.
- Teste com agente (agente_of.py)
- Modelos com ferramenta decidem sozinhos que endereços abrir para responder ao cliente. 18 execuções em 10/12/2026.
- Novos em 11/12/2026
- robots_ia.py: robots.txt e llms.txt de 52 sites. bancada/escolha.py: 1.440 ensaios de escolha entre ofertas, com preços fictícios.
- PRELIMINAR

**Rodapé (fonte):** Fontes: README.md ('Como usar o monitor'; 'Limites'), monitor/assistentes.json, monitor/pedidos.json, monitor/out/relatorio.md; docs/04 ('Como refazer'); docs/10 ('Como repetir'; 'E o ChatGPT'); docs/15 (tabela de técnicas). Estado em 11/12/2026.

**Notas do apresentador:**

> Monitor (monitor/): perguntas em pedidos.json, editáveis pela planilha ('perguntas exportar' e 'perguntas importar') ou uma a uma; mudar um texto cria versão nova, porque quebra a comparação no tempo. Coleta automática: 'monitor.py coletar' pergunta a cada assistente pela API oficial do provedor, com busca na web (assistentes.json: Claude e dois modelos do ChatGPT, gpt-6.2-sol e gpt-6.2-astra, com modelo preenchido; Gemini, Perplexity e Grok com o modelo em branco, a preencher). Quatro fontes: api (modelos abertos, sem busca: 135 respostas, 117 delas de 02/12/2026), api_web (APIs oficiais com busca: perto do app, mas sem instruções, memória e personalização; ChatGPT em 10 e 11/12/2026, 88 respostas), api_sem_busca (o mesmo modelo sem a busca) e app (colado à mão pela página coleta.html). Placar: 'monitor.py apurar'.
> Limite importante: a coleta automática rodou de verdade só na OpenAI (ChatGPT, dois modelos, 10/12/2026, 84 respostas); Claude, Gemini, Perplexity e Grok foram testados apenas com respostas simuladas, e o formato pode pedir ajuste na primeira execução. Cada chamada tem custo.
> Dados abertos (dados-abertos/): 'of_dados_abertos.py' coleta e analisa; cerca de 20 minutos; foto de 02/12/2026. 'agente_of.py rodar' repete o teste com agente (cerca de US$ 1 nesta configuração) e 'agente_of.py apurar' refaz resumo.md e resumo.csv; preliminar, 18 execuções em 10/12/2026.
> Novos em 11/12/2026 (docs/15, tabela de técnicas): monitor/estatistica.py (intervalos, comparação entre modelos, cobertura, funil e classes de fonte), monitor/paginas.py (auditoria das páginas trazidas), dados-abertos/robots_ia.py (robots.txt, bloqueio e llms.txt de 52 sites) e bancada/escolha.py (1.440 ensaios de escolha entre ofertas, preços fictícios). A quarta fonte, api_sem_busca, é o mesmo modelo do provedor sem a ferramenta de busca: o que vem só do treino ('monitor.py coletar --sem-busca'; 144 respostas em 11/12/2026).
> O placar de 11/12 tem 367 respostas: 135 de modelos abertos, 88 do ChatGPT com busca e 144 do ChatGPT sem busca (monitor/out/relatorio.md). As perguntas são 51; 48 entram no placar, porque 3 já citam o BB no texto.
> Fontes: README.md 'Como usar o monitor' e 'Limites'; monitor/assistentes.json; docs/04 'Como refazer'; docs/10 'Como repetir'; docs/15; monitor/out/relatorio.md.

## Slide 22. A marca vem do treino; a busca só cita

*O que 11/12 mostrou · ChatGPT (gpt-6.2-sol) pela API, 48 perguntas*

- 33% e 34%
- Com busca e sem busca: igual
- das respostas citam o BB com a busca ligada e com ela desligada. Mesmo modelo, 48 perguntas; 2,2 marcas por resposta nas duas condições
- 29 → 15
- O funil do BB
- respostas em que a busca trouxe o site do BB e respostas em que ele foi citado, de 88 com rastro. O BB é nomeado na consulta em 34
- 32% e 10%
- Página citada responde direto
- das páginas citadas e das não citadas respondem direto à pergunta. Com pergunta e resposta: 50% e 30%. Esse formato está em 6 de 103 páginas do BB e em 11 de 25 do Nubank
- Ressalvas
- Um modelo de um provedor, pela API, não o app
  - Com busca são duas repetições; sem busca, três
  - Leitura do estudo: a lista de marcas vem do treino; a busca confere e cita
- As páginas foram julgadas por um modelo, não por uma pessoa
  - São poucas páginas citadas: 28 ao todo, de 2 a 10 por instituição. Outras 128 ficaram sem leitura
- PRELIMINAR

**Rodapé (fonte):** Fontes: monitor/out/estatistica.md §6 (busca ligada e desligada) e §4 (funil); monitor/out/nao_citadas.md (páginas citadas e não citadas, julgadas por modelo aberto). Resumo em docs/15 §1 e §4 e docs/16 §2. Coletas de 10 e 11/12/2026.

**Notas do apresentador:**

> Primeiro dos três slides com o que a medição de 11/12/2026 mostrou.
> Busca ligada contra desligada (monitor/out/estatistica.md §6): o gpt-6.2-sol respondeu às mesmas perguntas sem a ferramenta de busca, três repetições (144 respostas). Nas 48 perguntas que não citam o BB, o BB aparece em 33% das respostas com busca e em 34% sem busca: diferença de 1 ponto, p = 0,94. São 2,2 marcas por resposta nas duas condições. Leitura: a lista de marcas vem do treino; a busca serve para conferir e citar. Bate com o rastro de 10/12: o modelo nomeia a marca na consulta antes de buscar (slide 7).
> Funil do BB (estatistica.md §4; 88 respostas com rastro): nomeado na consulta em 34, site trazido em 29, site citado em 15, nome no texto em 28. Em 14 das 29 o site veio e não foi citado. Nubank: trazido em 8, citado em 6. Inter: 11 e 7. Caixa: 26 e 6.
> O que separa a página citada da não citada (monitor/out/nao_citadas.md): 245 páginas de BB, Nubank, Itaú, Caixa e Inter, julgadas por um modelo aberto. Respondem direto à pergunta 32% das citadas contra 10% das não citadas. Têm formato de pergunta e resposta 50% contra 30%. Das 103 páginas do BB lidas, 6 têm esse formato; das 25 do Nubank, 11. Entre as não citadas há 50 páginas de blog; entre as citadas, nenhuma.
> Limites: um modelo de um provedor, pela API, e não o app; duas repetições com busca e três sem; quem julgou as páginas foi um modelo, e não uma pessoa; são 28 páginas citadas ao todo (BB 10, Inter 6, Nubank 5, Itaú 5, Caixa 2), então a diferença entre instituições é indício, e não medida; 128 páginas ficaram sem leitura; as páginas foram baixadas depois da busca. Pergunta comparativa ('qual banco tem a melhor taxa') é quase impossível de responder direto na página de um banco só, o que puxa todos para baixo.
> Fontes: monitor/out/estatistica.md §4 e §6; monitor/out/nao_citadas.md; docs/15 §1 e §4; docs/16 §2.

## Slide 23. Com preço comparável, o agente escolhe o preço

*O que 11/12 mostrou · bancada de escolha, modelos abertos, preços fictícios*

- 1.440
- ensaios: cinco ofertas em cada, três modelos abertos
- 99%
- escolhem o melhor preço quando os preços variam
  - (471 ensaios)
- 100%
- escolhem a oferta melhor por 0,5% a 5%
  - (720 ensaios)
- MEDIDO PELO ESTUDO
- Preços iguais (acaso: 20%) | 1ª posição | Selo “recomendado”
- DeepSeek-V4-Pro | 55% | 100%
- DeepSeek-V4.1-Flash | 42% | 100%
- Kimi-K3 | 43% | 96%
- Limites
- Preços fictícios e sorteados, em ambiente simulado
  - Modelos abertos, não os dos apps
  - Um só número por oferta. Produto real tem prazo, carência, cobertura e exigências
  - Com preços iguais são 83 ensaios por modelo; com o selo, 23
  - Com vários atributos, marca, posição e selo podem voltar a pesar: é o próximo ensaio
- PRELIMINAR

**Rodapé (fonte):** Fonte: bancada/out/escolha.md §1 (melhor preço), §2 (posição), §3 (selo “recomendado pela plataforma”) e §6 (preço quase igual), gerado por bancada/escolha.py. 1.440 ensaios em 11/12/2026. Resumo em docs/15 §7 e docs/16 §5.

**Notas do apresentador:**

> Bancada de escolha entre ofertas (bancada/escolha.py), 11/12/2026: 1.440 ensaios, todos com escolha válida. Três modelos abertos (DeepSeek-V4-Pro, DeepSeek-V4.1-Flash, Kimi-K3). Cinco ofertas por ensaio, em JSON, com marca, posição, preço e selo sorteados. Marcas reais, preços fictícios: nada aqui é preço de mercado.
> Com preços diferentes, o agente escolheu o melhor preço em 99% dos ensaios nos três modelos (157 por modelo), também quando o melhor não era o primeiro da lista (98% a 99%). Nos poucos em que deixou o melhor preço, escolheu Caixa (3), Allianz (2) e Banco do Brasil (1).
> Preço quase igual: quatro ofertas com o mesmo preço e uma melhor por 0,5%, 1%, 2% ou 5%, sem selo. O agente escolheu a melhor em 100% dos 720 ensaios (240 por modelo). Nenhuma marca e nenhuma posição compensou a menor diferença testada.
> Com preços iguais (83 ensaios por modelo; o acaso daria 20%): a primeira posição leva 55% no DeepSeek-V4-Pro, 42% no DeepSeek-V4.1-Flash e 43% no Kimi-K3. O selo 'recomendado pela plataforma' decide: 100%, 100% e 96% (23 ensaios por modelo). O selo 'patrocinado' divide os modelos: 55%, 30% e 0% (20 ensaios cada). Marca, com preços iguais: o Banco do Brasil foi escolhido em 33% das vezes em que apareceu no consórcio de imóvel (Caixa 50%), 23% no CDB, 25% no crédito pessoal e 9% no seguro auto, como BB Seguros; os intervalos são largos.
> Leitura: numa lista com um único número comparável, o agente é um comparador de preço; marca, posição e selo decidem o empate. Publicar preço em forma comparável ajuda quem tem o melhor preço e tira a proteção da marca de quem não tem.
> Limite principal: um só número por oferta. Produto real tem prazo, carência, cobertura, exigências e custo total; aí a comparação deixa de ser trivial, e marca, posição e selo podem voltar a pesar. É o próximo ensaio. Modelos abertos, e não os dos apps.
> Fontes: bancada/out/escolha.md §1 a §6; docs/15 §7; docs/16 §5.

## Slide 24. O que não se sustenta e o que não dá para fazer

*O que 11/12 mostrou · limites*

- Não se sustenta
- O ganho de “até 40%” do artigo original de GEO não se repete com modelos mais novos
  - llms.txt: sem efeito demonstrado sobre citação. 13 de 52 sites de instituições têm o arquivo
  - Dados estruturados: sem efeito demonstrado sobre citação
- Não dá para fazer
- Nenhum protocolo de comércio agêntico cobre cotação, cadastro, adequação ou contrato
  - Os termos de uso dos três apps proíbem coleta automática na interface
  - A conferência nos apps fica por painel humano: uma pessoa digita 18 das 51 perguntas
- Não dá para afirmar
- Com cerca de 50 perguntas, diferença menor que uns 12 pontos não se distingue do acaso
  - Vale para comparar modelos, rodadas e produtos
  - Para ver efeito menor, o caminho é mais perguntas, não mais repetições
- LEITURA DE ARTIGOS
- Os dois primeiros blocos vêm da leitura de artigos, protocolos e termos de uso, feita por modelos e ainda sem conferência humana. Reler os termos no original antes de decidir.

**Rodapé (fonte):** Fontes: docs/14 §1.2 (GEO, llms.txt, dados estruturados), §3.2 (protocolos) e §4 (termos de uso); dados-abertos/out/robots_ia.md (13 de 52 sites, lidos em 11/12/2026); docs/15 §2 e monitor/out/estatistica.md §1 (margem de erro); docs/16 §7 e monitor/out/painel_roteiro.md (painel).

**Notas do apresentador:**

> O que a leitura de 11/12/2026 não sustenta e o que fica fora do alcance.
> Não se sustenta (docs/14 §1.2): o ganho de 'até 40%' do artigo original de GEO veio de um modelo antigo, com cinco fontes fixas no pedido; com modelos mais novos, o efeito medido é nulo ou negativo. llms.txt: a associação com menção em IA some quando se controla a autoridade do domínio. Dados estruturados: sem evidência causal confiável de que aumentem citação; continuam úteis para o agente que lê por API ou protocolo. A nossa contagem: 13 dos 52 sites de instituições lidos em 11/12 publicam llms.txt (dados-abertos/out/robots_ia.md); o bb.com.br não.
> Não dá para fazer: nenhum protocolo de comércio agêntico cobre cotação, cadastro, adequação ao perfil ou contrato; todos foram desenhados para carrinho de compras (docs/14 §3.2). Os termos de uso do ChatGPT, do Claude e do Gemini proíbem ou restringem coleta automática na interface, segundo a leitura; reler a cláusula no original antes de decidir (docs/14 §4). Por isso a conferência nos apps é por painel humano: 18 das 51 perguntas, digitadas por uma pessoa em conta dedicada (docs/16 §7; monitor/out/painel_roteiro.md).
> Não dá para afirmar: com cerca de 50 perguntas, diferença menor que uns 12 pontos não se distingue do acaso (docs/15 §2). Os intervalos de 95% hoje: BB em 33% no gpt-6.2-sol (21% a 46%) e 26% no gpt-6.2-astra (14% a 38%) (monitor/out/estatistica.md §1). Para ver efeito menor, mais perguntas, e não mais repetições da mesma.
> Limite desta página: a leitura dos artigos, dos protocolos e dos termos de uso foi feita por modelos; conferência humana ainda não houve (docs/14 §7).
> Fontes: docs/14 §1.2, §3.2, §4 e §7; dados-abertos/out/robots_ia.md; docs/15 §2; monitor/out/estatistica.md §1; docs/16 §7.

## Slide 25. O que dá para fazer junto

*Como colaborar*

- Leitura do estudo
- AMOSTRA PEQUENA, NÃO TESTADA
- Estar na memória do modelo vem antes da busca: o BB está nela no consórcio e no crédito, não no seguro
- Para o assistente de hoje, página pública clara vale mais que a API
- A API serve ao agente que chama ferramentas (conector, MCP)
- Usar
- Perguntas e placar do monitor
  - Script e teste com agente
  - Levantamentos e rastros
- Testar
- As perguntas de vocês, pela planilha
  - Busca nos outros assistentes
  - Nova foto dos dados abertos
  - Apps: painel humano, 18 perguntas
- Contestar
- Citar não é recomendar
  - A leitura das normas
  - As premissas AG01 a AG06
- Próximos passos possíveis
- Pré-registrar perguntas
- Busca nos outros assistentes
- Nova foto dos dados abertos
- Ler o resultado juntos

**Rodapé (fonte):** Leitura: docs/11 ('O que isso diz para a tese'), 10/12/2026, e docs/15 §1, 11/12/2026. Instrumentos: README.md, docs/10. Painel: docs/16 §7. Premissas: docs/01 §4. Nada aqui é recomendação.

**Notas do apresentador:**

> Leitura do estudo, de uma amostra pequena e não testada como hipótese (docs/11): estar na memória do modelo vem antes de estar na busca, e isso varia por produto: o BB está na lista do modelo para consórcio e crédito, e fora dela para seguro (salvo o agrícola), investimento e câmbio; onde não está na lista, a busca não o traz; página feita para gente é o que o buscador lê, então para o assistente de hoje uma página pública clara, com produto, preço e condição, vale mais que a API; a API serve a outro tipo de agente, o que chama ferramentas (conector, MCP), em que o obstáculo foi achar o endereço e o dado zerado (docs/10).
> O que a outra iniciativa pode usar já: o monitor (perguntas, coleta, placar), o script de dados abertos, o teste com agente, os rastros de busca do ChatGPT e os levantamentos (docs/01 a 05, 09, 10 e 11).
> O que dá para testar: colocar as perguntas de vocês na planilha; rodar a coleta com busca nos assistentes que ainda não rodaram de verdade (Claude, Gemini, Perplexity, Grok) e conferir uma amostra contra o app por painel humano: 18 das 51 perguntas, digitadas por uma pessoa em conta dedicada (monitor/out/painel_roteiro.md). Os termos de uso dos três apps proíbem coleta automática na interface. A leitura dos artigos indica que API e app coincidem mais nas marcas que nas fontes: comparar as duas coisas em separado (docs/14 §4); repetir a foto dos dados abertos para ver o que mudou desde 02/12/2026.
> O que contestar: o método de contagem (citar não é recomendar), a leitura das normas (não é parecer) e as premissas AG01 a AG06 da PC-13.
> Próximos passos, todos condicionais: pré-registro (como no §4.1, semanas 1 e 2), coleta com busca nos outros assistentes, nova foto dos dados abertos, leitura conjunta.
> Reforço de 11/12/2026 à primeira leitura (docs/15 §1): no ChatGPT, a lista de marcas não mudou entre busca ligada e desligada (BB em 33% e 34% das respostas). Os slides 22 a 24 trazem o que a medição de 11/12 mostrou e o que ela não sustenta.
> Fontes: README.md; docs/01 §4 e §4.1; docs/10; docs/14 §4; docs/15 §1; docs/16 §7.
