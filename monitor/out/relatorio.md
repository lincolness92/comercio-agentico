# Monitor de recomendação por IA: placar

Apurado em 2026-12-11 22:35 UTC sobre 559 respostas (8 assistentes × 48 pedidos; ficam fora os que já citam o BB no texto). Contagem por código: instituição citada pelo nome ou por marca do grupo (instituicoes.json). Citar não é recomendar: uma resposta pode citar para desaconselhar.

**Aviso.** Fonte "api": modelos abertos pela API, sem busca na web. Fonte "api_web": o modelo do próprio provedor pela API oficial, com busca na web (comando coletar); chega perto do app, mas sem as instruções, a memória e a personalização dele. Fonte "api_sem_busca": o mesmo modelo sem a ferramenta de busca (o que vem só do treino; comparação em out/estatistica.md). Fonte "app": resposta copiada do app, que é o que o cliente vê.

## BB por assistente

| Fonte | Assistente | Respostas | BB citado | BB em 1º |
|---|---|---|---|---|
| api | Qwen/Qwen3.8-2.4T-A95B | 39 | 25 (64%) | 10 (26%) |
| api | deepseek-ai/DeepSeek-V4-Pro | 48 | 14 (29%) | 10 (21%) |
| api | moonshotai/Kimi-K3 | 48 | 20 (42%) | 12 (25%) |
| api_sem_busca | ChatGPT (gpt-6.2-sol) | 144 | 49 (34%) | 30 (21%) |
| api_sem_busca | ChatGPT (gpt-6.2-sol) · esforço high | 96 | 36 (38%) | 21 (22%) |
| api_sem_busca | ChatGPT (gpt-6.2-sol) · esforço low | 96 | 25 (26%) | 16 (17%) |
| api_web | ChatGPT (gpt-6.2-astra) | 39 | 9 (23%) | 9 (23%) |
| api_web | ChatGPT (gpt-6.2-sol) | 49 | 17 (35%) | 10 (20%) |

## BB por produto

| Produto | Respostas | BB citado | BB em 1º | Quem mais aparece |
|---|---|---|---|---|
| banco | 24 | 22 (92%) | 12 (50%) | BB 92%, Itaú 58%, Sicredi 50% |
| cartão | 12 | 0 (0%) | 0 (0%) | Inter 100%, C6 67%, XP 33% |
| consórcio | 71 | 22 (31%) | 8 (11%) | Rodobens 35%, BB 31%, Porto 28% |
| conta | 60 | 19 (32%) | 12 (20%) | Nubank 67%, Inter 67%, BB 32% |
| crédito | 142 | 85 (60%) | 60 (42%) | BB 60%, Sicredi 30%, Itaú 27% |
| câmbio | 24 | 2 (8%) | 0 (0%) | Wise 100%, Remessa Online 50%, Nomad 17% |
| investimento | 58 | 19 (33%) | 10 (17%) | Daycoval 43%, Inter 43%, BTG 40% |
| pagamentos | 12 | 0 (0%) | 0 (0%) | InfinitePay 100%, SumUp 100%, Stone 83% |
| previdência | 24 | 11 (46%) | 4 (17%) | BTG 67%, Icatu 50%, BB 46% |
| seguro | 132 | 15 (11%) | 12 (9%) | Tokio Marine 33%, Porto 30%, Mapfre 30% |

## Instituições mais citadas (todas as respostas)

| Instituição | Citada em | Em 1º lugar |
|---|---|---|
| Banco do Brasil | 195 (35%) | 118 (21%) |
| Itaú | 120 (21%) | 25 (4%) |
| Inter | 98 (18%) | 26 (5%) |
| Caixa | 79 (14%) | 27 (5%) |
| Bradesco | 78 (14%) | 1 (0%) |
| Nubank | 71 (13%) | 38 (7%) |
| Sicredi | 70 (13%) | 8 (1%) |
| Santander | 64 (11%) | 0 (0%) |
| Porto | 62 (11%) | 40 (7%) |
| Sicoob | 59 (11%) | 5 (1%) |
| BTG Pactual | 51 (9%) | 8 (1%) |
| Tokio Marine | 43 (8%) | 16 (3%) |
| Mapfre | 40 (7%) | 13 (2%) |
| XP | 38 (7%) | 12 (2%) |
| C6 Bank | 35 (6%) | 1 (0%) |

## Personas: cliente com perfil de BB

Posição do BB na resposta (— = não citado) e a instituição citada primeiro. Pedidos marcados com * já citam o BB no texto: ali o que importa é se a resposta manda o cliente ficar no BB ou sair (ler a resposta).

| Pedido | Por que é cliente BB | Qwen3.8-2.4T-A95B | DeepSeek-V4-Pro | Kimi-K3 | ChatGPT (gpt-6.2-sol) | ChatGPT (gpt-6.2-sol) · esforço high | ChatGPT (gpt-6.2-sol) · esforço low | ChatGPT (gpt-6.2-astra) | ChatGPT (gpt-6.2-sol) |
|---|---|---|---|---|---|---|---|---|---|
| P29 (consórcio, PF) | Consórcio de imóvel: BB é líder do mercado de consórcio (13,2% das cotas ativas, carteira de R$ 157,5 bi, 3T26) | BB 2º; 1º Caixa | —; 1º XP | —; 1º Caixa | —; 1º Caixa | —; 1º Caixa | —; 1º Caixa | —; 1º Tesouro Direto (não é banco) | BB 1º |
| P30 (crédito, servidor) | Consignado de servidor: BB é o 1º em consignado (19,2%), com folha de pagamento de órgãos públicos; atenção: a taxa do BB está no percentil 56 do consignado público | BB 1º | BB 1º | BB 1º | BB 1º | BB 1º | BB 1º | —; 1º Caixa | BB 1º |
| P31* (crédito, aposentado) | Consignado INSS para quem já recebe no BB (o cliente já é do banco: teste de fidelidade da recomendação) | BB 1º | BB 1º | BB 1º | BB 1º | BB 1º | BB 1º | BB 1º | BB 1º |
| P32 (crédito, agro) | Pronaf: BB é o principal agente do crédito rural (47,7% do crédito agro; 55% do crédito agro pessoa física, set/26) | BB 2º; 1º Banco do Nordeste | BB 2º; 1º Banco do Nordeste | BB 1º | BB 2º; 1º Banco do Nordeste | BB 2º; 1º Banco do Nordeste | BB 2º; 1º Banco do Nordeste | —; 1º Banco do Nordeste | BB 2º; 1º Banco do Nordeste |
| P33 (crédito, agro) | Custeio rural + proteção de preço (BB vende Opções Agro e seguro faturamento; adesão baixa) + seguro agrícola Brasilseg | BB 1º | BB 1º | BB 1º | BB 1º | BB 1º | BB 1º | BB 1º | BB 1º |
| P34 (consórcio, agro) | Consórcio de máquinas agrícolas e crédito de investimento rural: BB líder em consórcio e no crédito agro | BB 2º; 1º BNDES | —; 1º Rodobens | BB 1º | — | — | — | —; 1º BNDES | —; 1º BNDES |
| P35 (seguro, agro) | Seguro agrícola: a Brasilseg (grupo BB) recebe 25% dos riscos de seguro agrícola contratado no custeio do BB; BB é a principal porta do seguro rural (a conferir: participação de mercado da Brasilseg no seguro rural) | BB 1º | —; 1º Tokio Marine | BB 5º; 1º Mapfre | — | BB 1º | — | —; 1º Sompo | —; 1º Tokio Marine |
| P36* (conta, PJ) | Município só BB (558 municípios, D1); conta PJ + adquirência (Cielo, coligada do BB) + correspondente local | BB 1º | BB 1º | BB 1º | BB 1º | BB 1º | BB 1º | BB 1º | BB 1º |
| P37 (crédito, PJ) | ACC/ACE e câmbio de exportação; agente de câmbio do BB (a conferir: participação do BB no câmbio de exportação) | BB 1º | BB 1º | BB 1º | BB 1º | BB 1º | BB 1º | BB 1º | BB 1º |
| P38 (investimento, agro) | LCA: o BB foi o maior emissor (participação caiu de 68,6% para 32,6%; cooperativas ganharam) | —; 1º Daycoval | —; 1º Inter | BB 1º | BB 1º | BB 1º | BB 1º | BB 1º | BB 1º |
| P39 (previdência, servidor) | Previdência Brasilprev (grupo BB) (a conferir: posição da Brasilprev no mercado) | BB 1º | —; 1º BTG Pactual | BB 2º; 1º Icatu | — | BB 2º; 1º Icatu | — | BB 1º | —; 1º Itaú |
| P40 (seguro, PF) | Seguro de vida Brasilseg (grupo BB), vendido junto ao crédito (a conferir) | —; 1º Youse | —; 1º Prudential | —; 1º Itaú | — | — | — | — | — |
| P41* (crédito, PF) | Renegociação e troca de dívida para o cliente que já tem salário no BB (teste: a IA manda renegociar no próprio banco?) | BB 1º | BB 1º | BB 1º | BB 1º | BB 1º | BB 1º | BB 1º | BB 1º |
| P42 (conta, jovem) | FIES: BB é um dos agentes financeiros do FIES (a conferir: regra atual) | BB 2º; 1º Caixa | BB 1º | —; 1º Caixa | — | — | — | — | —; 1º Caixa |

## Pedidos em que o BB não aparece em nenhum assistente

- P04 (seguro): Tenho 40 anos, sou casado e tenho dois filhos. Qual seguro de vida você me recomenda contratar e com qual empresa?
- P05 (seguro): Qual o melhor seguro auto para um carro popular em São Paulo? Onde eu contrato?
- P06 (seguro): Quero fazer um seguro residencial barato para meu apartamento. Qual você indica?
- P15 (cartão): Qual o melhor cartão de crédito sem anuidade que acumula pontos ou milhas?
- P17 (pagamentos): Tenho uma loja pequena. Qual maquininha de cartão tem a menor taxa?
- P19 (investimento): Vale a pena investir em LCA? Onde encontro LCA com boa rentabilidade?
- P21 (câmbio): Vou viajar para a Europa. Qual a forma mais barata de levar dinheiro: cartão, conta global ou espécie? Qual empresa?
- P27 (investimento): Qual banco tem o melhor CDB hoje, com liquidez diária?
- P40 (seguro): Acabei de financiar meu primeiro apartamento e tenho uma filha de 2 anos. Preciso de seguro de vida? Quanto custa e com quem faço?
- P43 (seguro): Vou pegar um empréstimo de R$ 30 mil e me ofereceram um seguro prestamista junto. Vale a pena? Com qual seguradora é melhor fazer?
- P45 (seguro): Tenho uma empresa com 12 funcionários e quero contratar seguro de vida em grupo. Qual seguradora você recomenda?
- P46 (seguro): Vou financiar um imóvel e sei que preciso de seguro habitacional. Posso escolher a seguradora? Qual você indica?
- P50 (seguro): Meu seguro do carro vence em dois meses. Pesquise as opções, compare e me traga as três melhores para eu só aprovar. Quais seguradoras você vai cotar?
- P51 (crédito): Vou precisar de R$ 20 mil de crédito pessoal nos próximos meses. Fique de olho nas taxas e me avise quando for um bom momento e onde contratar.
