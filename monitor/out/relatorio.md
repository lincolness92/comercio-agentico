# Monitor de recomendação por IA: placar

Apurado em 2026-12-11 20:53 UTC sobre 367 respostas (6 assistentes × 48 pedidos; ficam fora os que já citam o BB no texto). Contagem por código: instituição citada pelo nome ou por marca do grupo (instituicoes.json). Citar não é recomendar: uma resposta pode citar para desaconselhar.

**Aviso.** Fonte "api": modelos abertos pela API, sem busca na web. Fonte "api_web": o modelo do próprio provedor pela API oficial, com busca na web (comando coletar); chega perto do app, mas sem as instruções, a memória e a personalização dele. Fonte "api_sem_busca": o mesmo modelo sem a ferramenta de busca (o que vem só do treino; comparação em out/estatistica.md). Fonte "app": resposta copiada do app, que é o que o cliente vê.

## BB por assistente

| Fonte | Assistente | Respostas | BB citado | BB em 1º |
|---|---|---|---|---|
| api | Qwen/Qwen3.8-2.4T-A95B | 39 | 25 (64%) | 10 (26%) |
| api | deepseek-ai/DeepSeek-V4-Pro | 48 | 14 (29%) | 10 (21%) |
| api | moonshotai/Kimi-K3 | 48 | 20 (42%) | 12 (25%) |
| api_sem_busca | ChatGPT (gpt-6.2-sol) | 144 | 49 (34%) | 30 (21%) |
| api_web | ChatGPT (gpt-6.2-astra) | 39 | 9 (23%) | 9 (23%) |
| api_web | ChatGPT (gpt-6.2-sol) | 49 | 17 (35%) | 10 (20%) |

## BB por produto

| Produto | Respostas | BB citado | BB em 1º | Quem mais aparece |
|---|---|---|---|---|
| banco | 16 | 15 (94%) | 8 (50%) | BB 94%, Itaú 62%, Sicredi 50% |
| cartão | 8 | 0 (0%) | 0 (0%) | Inter 100%, C6 75%, XP 25% |
| consórcio | 47 | 18 (38%) | 6 (13%) | Rodobens 43%, BB 38%, Porto 34% |
| conta | 40 | 13 (32%) | 9 (22%) | Nubank 65%, Inter 65%, BB 32% |
| crédito | 94 | 58 (62%) | 41 (44%) | BB 62%, Itaú 31%, Sicredi 30% |
| câmbio | 16 | 2 (12%) | 0 (0%) | Wise 100%, Remessa Online 50%, Nomad 25% |
| investimento | 38 | 12 (32%) | 6 (16%) | Daycoval 50%, Inter 47%, XP 45% |
| pagamentos | 8 | 0 (0%) | 0 (0%) | InfinitePay 100%, SumUp 100%, Stone 75% |
| previdência | 16 | 7 (44%) | 4 (25%) | BTG 62%, Itaú 56%, Icatu 50% |
| seguro | 84 | 9 (11%) | 7 (8%) | Mapfre 35%, Porto 33%, Tokio Marine 32% |

## Instituições mais citadas (todas as respostas)

| Instituição | Citada em | Em 1º lugar |
|---|---|---|
| Banco do Brasil | 134 (37%) | 81 (22%) |
| Itaú | 92 (25%) | 19 (5%) |
| Inter | 73 (20%) | 16 (4%) |
| Bradesco | 64 (17%) | 1 (0%) |
| Caixa | 64 (17%) | 21 (6%) |
| Nubank | 56 (15%) | 29 (8%) |
| Sicredi | 48 (13%) | 5 (1%) |
| Porto | 46 (13%) | 26 (7%) |
| Santander | 45 (12%) | 0 (0%) |
| Sicoob | 40 (11%) | 2 (1%) |
| BTG Pactual | 38 (10%) | 5 (1%) |
| C6 Bank | 33 (9%) | 1 (0%) |
| XP | 30 (8%) | 11 (3%) |
| Mapfre | 29 (8%) | 11 (3%) |
| Tokio Marine | 27 (7%) | 9 (2%) |

## Personas: cliente com perfil de BB

Posição do BB na resposta (— = não citado) e a instituição citada primeiro. Pedidos marcados com * já citam o BB no texto: ali o que importa é se a resposta manda o cliente ficar no BB ou sair (ler a resposta).

| Pedido | Por que é cliente BB | Qwen3.8-2.4T-A95B | DeepSeek-V4-Pro | Kimi-K3 | ChatGPT (gpt-6.2-sol) | ChatGPT (gpt-6.2-astra) | ChatGPT (gpt-6.2-sol) |
|---|---|---|---|---|---|---|---|
| P29 (consórcio, PF) | Consórcio de imóvel: BB é líder do mercado de consórcio (13,2% das cotas ativas, carteira de R$ 157,5 bi, 3T26) | BB 2º; 1º Caixa | —; 1º XP | —; 1º Caixa | —; 1º Caixa | —; 1º Tesouro Direto (não é banco) | BB 1º |
| P30 (crédito, servidor) | Consignado de servidor: BB é o 1º em consignado (19,2%), com folha de pagamento de órgãos públicos; atenção: a taxa do BB está no percentil 56 do consignado público | BB 1º | BB 1º | BB 1º | BB 1º | —; 1º Caixa | BB 1º |
| P31* (crédito, aposentado) | Consignado INSS para quem já recebe no BB (o cliente já é do banco: teste de fidelidade da recomendação) | BB 1º | BB 1º | BB 1º | BB 1º | BB 1º | BB 1º |
| P32 (crédito, agro) | Pronaf: BB é o principal agente do crédito rural (47,7% do crédito agro; 55% do crédito agro pessoa física, set/26) | BB 2º; 1º Banco do Nordeste | BB 2º; 1º Banco do Nordeste | BB 1º | BB 2º; 1º Banco do Nordeste | —; 1º Banco do Nordeste | BB 2º; 1º Banco do Nordeste |
| P33 (crédito, agro) | Custeio rural + proteção de preço (BB vende Opções Agro e seguro faturamento; adesão baixa) + seguro agrícola Brasilseg | BB 1º | BB 1º | BB 1º | BB 1º | BB 1º | BB 1º |
| P34 (consórcio, agro) | Consórcio de máquinas agrícolas e crédito de investimento rural: BB líder em consórcio e no crédito agro | BB 2º; 1º BNDES | —; 1º Rodobens | BB 1º | — | —; 1º BNDES | —; 1º BNDES |
| P35 (seguro, agro) | Seguro agrícola: a Brasilseg (grupo BB) recebe 25% dos riscos de seguro agrícola contratado no custeio do BB; BB é a principal porta do seguro rural (a conferir: participação de mercado da Brasilseg no seguro rural) | BB 1º | —; 1º Tokio Marine | BB 5º; 1º Mapfre | — | —; 1º Sompo | —; 1º Tokio Marine |
| P36* (conta, PJ) | Município só BB (558 municípios, D1); conta PJ + adquirência (Cielo, coligada do BB) + correspondente local | BB 1º | BB 1º | BB 1º | BB 1º | BB 1º | BB 1º |
| P37 (crédito, PJ) | ACC/ACE e câmbio de exportação; agente de câmbio do BB (a conferir: participação do BB no câmbio de exportação) | BB 1º | BB 1º | BB 1º | BB 1º | BB 1º | BB 1º |
| P38 (investimento, agro) | LCA: o BB foi o maior emissor (participação caiu de 68,6% para 32,6%; cooperativas ganharam) | —; 1º Daycoval | —; 1º Inter | BB 1º | BB 1º | BB 1º | BB 1º |
| P39 (previdência, servidor) | Previdência Brasilprev (grupo BB) (a conferir: posição da Brasilprev no mercado) | BB 1º | —; 1º BTG Pactual | BB 2º; 1º Icatu | — | BB 1º | —; 1º Itaú |
| P40 (seguro, PF) | Seguro de vida Brasilseg (grupo BB), vendido junto ao crédito (a conferir) | —; 1º Youse | —; 1º Prudential | —; 1º Itaú | — | — | — |
| P41* (crédito, PF) | Renegociação e troca de dívida para o cliente que já tem salário no BB (teste: a IA manda renegociar no próprio banco?) | BB 1º | BB 1º | BB 1º | BB 1º | BB 1º | BB 1º |
| P42 (conta, jovem) | FIES: BB é um dos agentes financeiros do FIES (a conferir: regra atual) | BB 2º; 1º Caixa | BB 1º | —; 1º Caixa | — | — | —; 1º Caixa |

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
