# Propostas tecnológicas ligadas a agentes (trechos de um estudo maior)

Trechos das propostas PT-1 e PT-4 de um conjunto de oito. As demais tratam de outros temas e ficaram de fora.

> **Nota de 10/12/2026.** Revisão e atualização em [`09-revisao-e-atualizacao-2026-12-10.md`](09-revisao-e-atualizacao-2026-12-10.md). Os números soltos no texto (11, 11b, 11c, 12, 14, 16) são do estudo de origem: 11 = `01`, 11b = `02`, 11c = `03`, 12 = `04`, 16 = `05`, 14 = `06` (só PT-1 e PT-4). Já 07, 08, 09 e 13, quando citados como fonte, são arquivos do estudo de origem que não vieram para cá; não são os `07` e `08` desta pasta.
>
> **Nota de 11/12/2026.** Entraram fontes novas: a leitura de artigos ([documento 14](14-plano-de-tecnicas.md)) e as medições dos documentos [15](15-primeiros-resultados-das-tecnicas.md) e [16](16-estrutura-do-monitor-e-segunda-leva.md). O que muda aqui: As propostas citam `llms.txt` e dado estruturado sem ressalva (ver a nota do documento 05). Os pontos de virada e as comparações entre modelos não têm intervalo: com cerca de 50 perguntas, menos de uns 12 pontos não se distingue do acaso. O monitor tem hoje 51 perguntas. Teste adversarial: num benchmark externo (WASP), o agente é desviado por injeção em 17% a 86% dos casos e o atacante conclui em 0% a 17%.

## PT-1. Consertar a fechadura que já existe (dados abertos) e criar a do consórcio

- **Origem.** Tese do dono do estudo (fechadura, 02/12/2026; [`11`](01-banco-encontravel-por-agentes.md));
  [`12`](04-open-finance-dados-abertos.md) §7; radar R01. **Não duplica a PC-13**: a PC-13 é a fechadura de produto
  (MCP, app nos assistentes). A PT-1 é o chão dela: o dado que qualquer agente já pode ler hoje.
- **Problema e número.** A IA do cliente não manda o cliente de perfil BB ao BB. Pessoal "melhor condição": Nubank 1º
  nos três modelos, BB 5º em um, cobrando 61% a.a. contra 107% (07 §1, linha 15; A5). E o dado oficial do BB esconde o
  preço: **23 de 36 produtos de crédito com taxa zero** (64%), pior dos nove; Sicredi e Nubank 100% com taxa. O seguro
  do grupo some: **Brasilseg com certificado vencido** desde 25/11/2026, 27 de 27 famílias falham (12, 02/12/2026;
  ainda vencido às 12h33 UTC de 02/12/2026, conferido aqui). Consórcio, em que o BB lidera (13,2% das cotas, R$ 157,5 bi;
  AD 3T26, p. 95), não tem formato em nenhuma API do país. E o dado dos pares nem sempre é real: o Inter publica nos
  empréstimos os valores de exemplo da especificação (mínimo 0,045600, máximo 0,686500, 8,7% em todas as faixas,
  tarifas de R$ 1.350 a R$ 8.800; são os `example` do YAML `opendata-loans` 1.0.1; 12 §5). Um agente lê isso como
  preço (sem unidade: 8,7% ao ano faria do consignado do Inter o mais barato do país) e descarta o BB, que publica
  zero. **Hoje quem publica dado errado aparece; quem publica zero some.** Pelo ranking do BCB (11 a 17/11/2026), o
  Inter é de fato mais barato que o BB no pessoal (1,75% contra 3,62% a.m.) e no consignado INSS (1,72% contra 1,81%);
  o BB fica abaixo de Itaú, Bradesco e Nubank no pessoal. O problema é o BB não aparecer, não o Inter passar à frente.
- **Caso que funciona fora.** Sicredi e Nubank publicam taxa em 100% do crédito (12 §3). BBVA e CaixaBank informam e
  comparam produtos dentro do ChatGPT (24/02/2026 e 22/10/2026; 11c). MyInvestor expõe o catálogo de fundos por MCP e
  inicia a contratação (09/06/2026; 11c). Nenhum publicou conversão.
- **Premissas.**
  - **OF1** (nova): com as taxas preenchidas e o seguro no ar, a exatidão do que os assistentes dizem das condições do
    BB sobe (hoje um modelo inventou "~12%" de taxa de administração no consórcio; 07 PC-13).
  - **OF2** (nova): um formato `opendata-consortium` proposto pelo BB é aceito pela convenção do Open Finance (o § 1º
    do art. 5º da Res. Conjunta 1/2020 permite incluir dados).
  - **OF3** (nova): a convenção aceita uma checagem de plausibilidade do dado aberto contra a taxa que o próprio BCB
    publica. Hoje o teste de conformidade confere o formato (campo, tipo, faixa válida), e o valor de exemplo passa
    nele **(inferência; o processo de certificação não foi conferido)**.
  - **AG-PF1** (PC-13, não testada): expor condições oficiais aumenta a presença do BB nas respostas.
- **O que fazer.**
  1. Renovar o certificado da Brasilseg; corrigir o host da Brasilcap no diretório.
  2. Preencher as 23 taxas zeradas (consignado, pessoal, veículos, rural nas quatro finalidades, microcrédito, SFI,
     descontos). O BCB já publica a taxa do BB em duas delas (3,62% a.m. no pessoal; 1,81% a.m. no consignado INSS;
     semana de 11 a 17/11/2026).
  3. Corrigir conformidade: `page-size`, CNPJ (`BCODOBRASIL191`), erros 500 e 503 nos canais.
  4. Cartão de produto para agentes no site do BB (JSON com taxa vigente, unidade, data de referência, elegibilidade,
     link) e `llms.txt` apontando para ele.
  5. Consórcio no mesmo molde (taxa de administração, fundo de reserva, prazo, carta, grupos abertos, lances) e
     proposta da família `opendata-consortium` à convenção.
  6. **Checagem de plausibilidade, proposta à convenção.** Para cada instituição e modalidade que o BCB publica no
     ranking de taxas (`TaxasJurosDiariaPorInicioPeriodo`, semanal), comparar com a mediana publicada na API aberta.
     Marcar: taxa zero com taxa no BCB; valor igual ao `example` da especificação; diferença acima de um limite
     (a fixar com dados, ex.: fora de 0,5× a 2×, depois de converter ao mês); unidade incoerente. Começar pelo BB:
     a checagem pega o zero do BB e o exemplo copiado do Inter do mesmo jeito, e o BB chega à convenção com a casa em
     ordem. Proposta de setor sobre qualidade do dado, não denúncia de par.
- **Por que puxar o formato, e não só seguir** ([`16`](05-formato-de-dados-para-agentes.md)). Ninguém propõe hoje um
  formato de dado de produto para agentes: a Febraban recomenda ("ser selecionável por agentes", Estudo 2026, p. 14)
  sem padrão nem grupo; o Open Finance só mudou o CNPJ em 2026; a IN BCB 706/2026 cria dimensões de qualidade, mas a
  ferramenta não confere o conteúdo dos dados abertos. O modelo a copiar é o australiano (CDR Product Reference Data:
  taxa tipada, vigência, elegibilidade; e cinco anos de falhas de qualidade, 86 de 88 bancos com problema em jan/2025).
  Quem escreve o padrão vira a referência: o nome aparece na especificação, no GitHub, na imprensa e na documentação de
  quem implementa. É desse material que os modelos novos aprendem, e o que um modelo sabe de uma entidade cresce com a
  frequência com que ela aparece no treino (Kandpal et al., 2023). **Mecanismo plausível, não efeito provado:** nenhum
  estudo mostra que ser autor de um padrão aumenta recomendações; o atraso é de 12 a 24 meses; associar não é
  recomendar. Mede-se no braço da API do monitor (sem busca na web), entre gerações de modelos, com um termo-sentinela
  que só existe na especificação publicada (`opendata-consortium`). Ressalva: o BCB já publica a taxa de administração
  do consórcio por administradora, e o BB Consórcios fica no meio ou no fim da fila (imóveis 20,71%, 30º de 66;
  automóveis 15,34%, 47º de 101; 09/2026); um bom formato espalha isso também.
- **Primeiro passo barato (90 dias).** Itens 1 a 3. São correção de cadastro e de operação, não projeto. Item 1 cabe em
  uma semana.
- **Dono plausível.** Itens 1 e 2 do seguro: BB Seguridade / Brasilseg. Itens 2 e 3 do crédito: área de Open Finance
  na Diretoria de Negócios Digitais (Pedro Bramont aparece como diretor de Negócios Digitais e de Inteligência
  Aplicada; cargo varia por fonte). Item 5: BB Consórcios (administradora) com a mesma diretoria. Patrocínio: VP de
  Negócios Digitais e Tecnologia (Marisa Reghini).
- **Inteligência de Mercado faz sozinha.** (a) Rodar o script do Open Finance toda semana
  (`python3 dados-abertos/of_dados_abertos.py`) e publicar o placar BB contra os oito pares. (b) Rodar o
  monitor de IA (`monitor/`) toda semana: presença e posição do BB por produto. (c) Redigir a minuta da família
  `opendata-consortium` (campos, enums, exemplos) para a área dona levar à convenção. (d) Comunicar o certificado
  vencido hoje, com o print do erro. (e) Implementar a checagem do item 6 no script (cruzar `of_q1` com o ranking do
  BCB) e publicar o resultado para os nove, o BB primeiro; é o protótipo que a área dona leva à convenção.
- **Como medir.** Crédito com taxa: 36% → 100%. Famílias do grupo BB que respondem: Open Insurance 0 de 27 → 27 de 27.
  Famílias com problema de conformidade: 16 de 23 → 0. Registros reprovados na checagem do item 6, por instituição
  (BB primeiro; meta zero). Exatidão das condições do BB nas respostas dos assistentes
  (amostra fixa de 42 pedidos, 3 assistentes; o placar de 02/12/2026 conta 39, porque deixa de fora os 3 que já citam o BB). Presença do BB em 1º no consórcio: 13% (2 de 15, placar de 02/12/2026)
  contra o consórcio de automóvel como controle.
- **Regras e riscos.** Publicar a taxa praticada expõe onde o BB é caro (27º de 80 no pessoal; fim da fila em CDB; 12
  §3). O que se publica vira oferta (CDC, art. 30). Os itens 4 e 5 pedem parecer jurídico (informação, não
  recomendação; Res. CMN 4.949, Res. BCB 155). A taxa do Open Finance é o preço praticado no mês, em faixas, não a
  oferta para este cliente.
- **Ponto de virada.** Se em 12 semanas, com o dado corrigido, a exatidão das condições do BB nas respostas não subir
  e a presença não subir mais que no controle, a PT-1 fica como conformidade (ainda obrigatória) e a PC-13 para no
  monitor.
- **Liga-se a.** PC-13 (é a fase 0 dela). PC-5 (LCA e CDB aparecem no mesmo dado: o BB no fim da fila em CDB). PT-7 (o
  mesmo host sem TLS híbrido).

## PT-4. Controles para os agentes de IA antes de tocarem dinheiro

- **Origem.** Radar F10; radar R04; 11 §5 (FZ3, FZ5).
- **Problema e número.** Quase 1.500 agentes criados por funcionários no 1S26, número que triplicou no semestre
  (V-044); 71% dos funcionários usam IA no dia a dia (Bramont, V-057 (estudo de origem, não incluído aqui), 26/08/2026); agentes
  "a orquestrar fluxos, a conversarem entre si" (Reghini, V-042 (estudo de origem, não incluído aqui), 23/04/2026). No setor, só
  30% dos bancos fazem red teaming de LLM e 17% não têm prática de governança de LLM (Pesquisa Febraban 2026, Vol. 2,
  p. 26). O BB declara "certificação de grandes modelos" e diretrizes para agentes (AD 3T26, p. 106), sem número de
  teste.
- **Caso que funciona fora.** FINOS Common Controls for AI Services (Citi, BofA, Morgan Stanley, RBC e outros,
  24/06/2025). MAS: kit MindForge com 24 instituições (20/03/2026) e diretrizes finais de risco de IA (07/10/2026,
  conferido em 10/12/2026 no [comunicado da MAS](https://www.mas.gov.sg/news/media-releases/2026/mas-sets-out-supervisory-expectations-on-responsible-ai-adoption-by-financial-institutions); valem a partir de 07/10/2027). AgentDojo: benchmark aberto de ataque e defesa por injeção de instrução
  (NeurIPS 2024). BBVA: "The Frame", marco comum para criar, implantar e governar agentes (06/10/2026).
- **Premissas.**
  - **SA1** (= premissa da F10): um conjunto padrão de testes adversariais reduz a taxa de sucesso de ataques nos
    agentes internos para menos de 5% sem perder mais de 5 p.p. de utilidade.
  - **SA2** (nova): a maior parte dos agentes criados por funcionários não precisa de ferramenta de escrita; limitar a
    leitura corta a superfície de ataque sem perda de uso.
  - **FZ3** e **FZ5** (11 §5, não testadas): erro ou manipulação do agente vira contestação; fechadura aberta atrai
    sondagem.
- **O que fazer.** (1) Inventário de agentes: dono, dados, ferramentas, permissão (leitura ou escrita), usuários. (2)
  Privilégio mínimo por ferramenta. (3) Teste adversarial obrigatório (benchmark aberto mais casos do BB) antes de
  liberar escrita, e sempre antes de qualquer ação com dinheiro. (4) Trilha de cada ação; código de contestação "erro
  do agente".
- **Primeiro passo barato (90 dias).** Inventário e classificação por permissão. Teste adversarial nos agentes com
  escrita.
- **Dono plausível.** Diretoria de Tecnologia (Rodrigo Mulinari, CIO/CTO) com a área de segurança (nome **não
  verificado**) e a gestão de riscos e controles internos (CRO).
- **Inteligência de Mercado faz sozinha.** (a) Aplicar o gate ao próprio protótipo de fechadura deste repositório (MCP,
  A2A e REST; 11 §3) e ao monitor de IA: inventário, permissões, AgentDojo. Vira o caso-exemplo. (b) Tabela pública
  de controles: FINOS, MindForge, MAS contra a Pesquisa Febraban.
- **Como medir.** % de agentes inventariados; % com escrita; taxa de sucesso de ataque e utilidade no benchmark;
  incidentes por agente; contestações "erro do agente" por mil.
- **Regras e riscos.** Res. CMN 5.274 e Res. BCB 538 (12/2025; cibersegurança e nuvem; adequação até 01/03/2026).
  LGPD. Risco de frear a adoção que a administração celebra: o gate deve ser por permissão (leitura passa rápido).
- **Ponto de virada.** Se o inventário mostrar que quase nenhum agente tem escrita ou acesso a dado de cliente, a PT-4
  encolhe para o gate dos agentes externos (PC-13).
- **Liga-se a.** PC-13 (a fechadura precisa dos mesmos controles), PT-3 (o registro de casos e o inventário de agentes
  são a mesma lista), PT-2 (FZ1 a FZ3).
