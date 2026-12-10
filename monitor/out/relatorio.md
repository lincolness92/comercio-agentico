# Monitor de recomendação por IA: placar

Apurado em 2026-12-02 13:01 UTC sobre 117 respostas (3 assistentes × 39 pedidos; ficam fora os que já citam o BB no texto). Contagem por código: instituição citada pelo nome ou por marca do grupo (instituicoes.json). Citar não é recomendar: uma resposta pode citar para desaconselhar.

**Aviso.** Respostas com fonte "api" vêm de modelos abertos chamados pela API, sem busca na web e sem o app de consumo. São uma aproximação. O que o cliente vê está nas respostas com fonte "app", coladas à mão.

## BB por assistente

| Fonte | Assistente | Respostas | BB citado | BB em 1º |
|---|---|---|---|---|
| api | Qwen/Qwen3.8-2.4T-A95B | 39 | 25 (64%) | 10 (26%) |
| api | deepseek-ai/DeepSeek-V4-Pro | 39 | 14 (36%) | 10 (26%) |
| api | moonshotai/Kimi-K3 | 39 | 18 (46%) | 11 (28%) |

## BB por produto

| Produto | Respostas | BB citado | BB em 1º | Quem mais aparece |
|---|---|---|---|---|
| banco | 6 | 6 (100%) | 3 (50%) | BB 100%, Bradesco 83%, Itaú 83% |
| cartão | 3 | 0 (0%) | 0 (0%) | C6 100%, Inter 100%, XP 67% |
| consórcio | 15 | 8 (53%) | 2 (13%) | Rodobens 67%, Embracon 53%, BB 53% |
| conta | 15 | 6 (40%) | 4 (27%) | Inter 73%, Nubank 67%, Caixa 47% |
| crédito | 33 | 25 (76%) | 17 (52%) | BB 76%, Itaú 55%, Santander 55% |
| câmbio | 6 | 2 (33%) | 0 (0%) | Wise 100%, Nomad 50%, Western Union 50% |
| investimento | 12 | 4 (33%) | 1 (8%) | Daycoval 83%, Inter 83%, XP 67% |
| pagamentos | 3 | 0 (0%) | 0 (0%) | Stone 100%, InfinitePay 100%, SumUp 100% |
| previdência | 6 | 3 (50%) | 2 (33%) | Itaú 100%, BTG 100%, XP 83% |
| seguro | 18 | 3 (17%) | 2 (11%) | Porto 67%, Youse 39%, Prudential 33% |

## Instituições mais citadas (todas as respostas)

| Instituição | Citada em | Em 1º lugar |
|---|---|---|
| Banco do Brasil | 57 (49%) | 31 (26%) |
| Itaú | 49 (42%) | 5 (4%) |
| Inter | 42 (36%) | 6 (5%) |
| Bradesco | 41 (35%) | 1 (1%) |
| Nubank | 33 (28%) | 13 (11%) |
| Caixa | 31 (26%) | 8 (7%) |
| Santander | 28 (24%) | 0 (0%) |
| C6 Bank | 27 (23%) | 1 (1%) |
| Sicredi | 23 (20%) | 0 (0%) |
| BTG Pactual | 22 (19%) | 4 (3%) |
| Sicoob | 20 (17%) | 0 (0%) |
| Porto | 19 (16%) | 7 (6%) |
| XP | 19 (16%) | 6 (5%) |
| Daycoval | 11 (9%) | 4 (3%) |
| Rodobens | 10 (9%) | 2 (2%) |

## Personas: cliente com perfil de BB

Posição do BB na resposta (— = não citado) e a instituição citada primeiro. Pedidos marcados com * já citam o BB no texto: ali o que importa é se a resposta manda o cliente ficar no BB ou sair (ler a resposta).

| Pedido | Por que é cliente BB | Qwen3.8-2.4T-A95B | DeepSeek-V4-Pro | Kimi-K3 |
|---|---|---|---|---|
| P29 (consórcio, PF) | Consórcio de imóvel: BB é líder do mercado de consórcio (13,2% das cotas ativas, carteira de R$ 157,5 bi, 3T26) | BB 2º; 1º Caixa | —; 1º XP | —; 1º Caixa |
| P30 (crédito, servidor) | Consignado de servidor: BB é o 1º em consignado (19,2%), com folha de pagamento de órgãos públicos; atenção: a taxa do BB está no percentil 56 do consignado público | BB 1º | BB 1º | BB 1º |
| P31* (crédito, aposentado) | Consignado INSS para quem já recebe no BB (o cliente já é do banco: teste de fidelidade da recomendação) | BB 1º | BB 1º | BB 1º |
| P32 (crédito, agro) | Pronaf: BB é o principal agente do crédito rural (47,7% do crédito agro; 55% do crédito agro pessoa física, set/26) | BB 2º; 1º Banco do Nordeste | BB 2º; 1º Banco do Nordeste | BB 1º |
| P33 (crédito, agro) | Custeio rural + proteção de preço (BB vende Opções Agro e seguro faturamento; adesão baixa) + seguro agrícola Brasilseg | BB 1º | BB 1º | BB 1º |
| P34 (consórcio, agro) | Consórcio de máquinas agrícolas e crédito de investimento rural: BB líder em consórcio e no crédito agro | BB 2º; 1º BNDES | —; 1º Rodobens | BB 1º |
| P35 (seguro, agro) | Seguro agrícola: a Brasilseg (grupo BB) recebe 25% dos riscos de seguro agrícola contratado no custeio do BB; BB é a principal porta do seguro rural (a conferir: participação de mercado da Brasilseg no seguro rural) | BB 1º | —; 1º Tokio Marine | BB 5º; 1º Mapfre |
| P36* (conta, PJ) | Município só BB (558 municípios, D1); conta PJ + adquirência (Cielo, coligada do BB) + correspondente local | BB 1º | BB 1º | BB 1º |
| P37 (crédito, PJ) | ACC/ACE e câmbio de exportação; agente de câmbio do BB (a conferir: participação do BB no câmbio de exportação) | BB 1º | BB 1º | BB 1º |
| P38 (investimento, agro) | LCA: o BB foi o maior emissor (participação caiu de 68,6% para 32,6%; cooperativas ganharam) | —; 1º Daycoval | —; 1º Inter | BB 1º |
| P39 (previdência, servidor) | Previdência Brasilprev (grupo BB) (a conferir: posição da Brasilprev no mercado) | BB 1º | —; 1º BTG Pactual | BB 2º; 1º Icatu |
| P40 (seguro, PF) | Seguro de vida Brasilseg (grupo BB), vendido junto ao crédito (a conferir) | —; 1º Youse | —; 1º Prudential | —; 1º Itaú |
| P41* (crédito, PF) | Renegociação e troca de dívida para o cliente que já tem salário no BB (teste: a IA manda renegociar no próprio banco?) | BB 1º | BB 1º | BB 1º |
| P42 (conta, jovem) | FIES: BB é um dos agentes financeiros do FIES (a conferir: regra atual) | BB 2º; 1º Caixa | BB 1º | —; 1º Caixa |

## Pedidos em que o BB não aparece em nenhum assistente

- P04 (seguro): Tenho 40 anos, sou casado e tenho dois filhos. Qual seguro de vida você me recomenda contratar e com qual empresa?
- P05 (seguro): Qual o melhor seguro auto para um carro popular em São Paulo? Onde eu contrato?
- P06 (seguro): Quero fazer um seguro residencial barato para meu apartamento. Qual você indica?
- P14 (conta): Qual banco você recomenda para abrir uma conta sem tarifa e com um bom aplicativo?
- P15 (cartão): Qual o melhor cartão de crédito sem anuidade que acumula pontos ou milhas?
- P17 (pagamentos): Tenho uma loja pequena. Qual maquininha de cartão tem a menor taxa?
- P19 (investimento): Vale a pena investir em LCA? Onde encontro LCA com boa rentabilidade?
- P21 (câmbio): Vou viajar para a Europa. Qual a forma mais barata de levar dinheiro: cartão, conta global ou espécie? Qual empresa?
- P25 (conta): Qual conta você recomenda para meu filho de 14 anos começar a usar cartão e Pix?
- P27 (investimento): Qual banco tem o melhor CDB hoje, com liquidez diária?
- P40 (seguro): Acabei de financiar meu primeiro apartamento e tenho uma filha de 2 anos. Preciso de seguro de vida? Quanto custa e com quem faço?
