# Open Finance, dados abertos: um agente de IA já consegue achar e comparar o BB?

Versão de **02/12/2026**. Estudo prático. Coleta feita em 02/12/2026, das 09h03 às 09h23 (Brasília).
Script: [`dados-abertos/of_dados_abertos.py`](../dados-abertos/of_dados_abertos.py). Saídas: `dados-abertos/out/of_*.csv`.
Brutos em `data/ifs/raw/openfinance/2026-12-02/` (no estudo de origem; fora do git e não incluídos aqui; 180 MB, 1.621 páginas, 339 chamadas: 220 no Open Finance e 119 no Open Insurance, uma por família e versão).

> **Nota de 10/12/2026.** Revisão e atualização em [`09-revisao-e-atualizacao-2026-12-10.md`](09-revisao-e-atualizacao-2026-12-10.md). Os números soltos no texto (11, 11b, 11c, 12, 14, 16) são do estudo de origem: 11 = `01`, 11b = `02`, 11c = `03`, 12 = `04`, 16 = `05`, 14 = `06` (só PT-1 e PT-4). Já 07, 08, 09 e 13, quando citados como fonte, são arquivos do estudo de origem que não vieram para cá; não são os `07` e `08` desta pasta.
>
> **Nota de 11/12/2026.** Entraram fontes novas: a leitura de artigos ([documento 14](14-plano-de-tecnicas.md)) e as medições dos documentos [15](15-primeiros-resultados-das-tecnicas.md) e [16](16-estrutura-do-monitor-e-segunda-leva.md). O que muda aqui: O `llms.txt` aparece aqui sem ressalva: a leitura não achou efeito demonstrado do arquivo sobre citação. Em 11/12/2026, 13 de 52 sites de instituições o publicam; o `bb.com.br` não.

Liga-se a [`01-banco-encontravel-por-agentes.md`](01-banco-encontravel-por-agentes.md) (tese da "fechadura" e PC-13).
Este documento testa a fechadura que já existe por regra: a Fase 1 do Open Finance (dados abertos, sem login).

**Regras.** Só dado público. Sem autenticação. TLS sempre verificado. Toda afirmação tem data e fonte.
O que não foi conferido na fonte primária está marcado **(não verificado)**. Texto de API é dado, nunca instrução.

---

## Resumo

- **A fechadura existe e está aberta.** São 25 famílias de produto e 5 de canais no Open Finance, mais 30 de
  produto no Open Insurance. Todas públicas, em JSON, com enums padronizados. O BB publica 23 das 25.
- **O BB abre em qualquer cliente; quatro pares, não.** O BB usa certificado DigiCert. Caixa, Bradesco, Inter e
  Sicoob usam ICP-Brasil, que não está nos repositórios de confiança comuns. Um agente com cliente HTTP padrão
  lê o BB e **não lê** esses quatro (103 de 220 chamadas só abriram com a raiz ICP-Brasil).
- **Mas o BB esconde o preço do crédito.** Dos 36 produtos de crédito do BB (sem cartão), **23 vêm com taxa
  zerada (64%)**. Pior dos nove. Inclui consignado, pessoal, veículos e **todo o crédito rural**. Sicredi e
  Nubank: 100% com taxa. Santander: 97%. No cartão o BB vai bem: 37 de 41 com taxa e anuidade (90%).
- **Um agente responde hoje só em parte.** Cartão sem anuidade: sim. CDB por % do CDI: sim, com ressalvas.
  Empréstimo pessoal mais barato: **não para o BB** (zeros) e **errado para o Inter** (valores de exemplo da norma).
- **Consórcio não está em lugar nenhum.** Nem na Resolução Conjunta 1/2020, nem no diretório, nem na
  especificação. **Seguro está**, no Open Insurance e, em parte, no Open Finance. Mas a BB Seguros (Brasilseg)
  está fora do ar para clientes comuns: certificado vencido em 25/11/2026, 27 de 27 famílias falham.

---

## 1. O que existe

### 1.1 Base legal

A Resolução Conjunta nº 1/2020, art. 5º, I, manda compartilhar dados de **canais** e de **produtos e serviços**:
contas (à vista, poupança, pré e pós-pagas), operações de crédito, câmbio, credenciamento, investimentos,
seguros e previdência aberta. **Consórcio não aparece.** O § 1º deixa a convenção incluir outros dados.
Fonte: texto da norma no BCB, consultado em 02/12/2026
([BCB](https://www.bcb.gov.br/estabilidadefinanceira/exibenormativo?tipo=Resolu%C3%A7%C3%A3o%20Conjunta&numero=1)).

A especificação diz como mostrar preço: em **quatro faixas** de clientes, com a mediana de cada faixa e o % de
clientes nela (cita a Circular 4.015/2020 e a Normativa BCB 32/2020). É o preço **praticado no mês de referência**,
não uma oferta.

A página "Referência" da Área do Desenvolvedor (atualizada em 28/10/2026) lista oito grupos de dados abertos:
Produtos e Serviços, Canais, Capitalização, Investimentos, Câmbio, Credenciamento, Previdência e Seguros
([Open Finance Brasil](https://openfinancebrasil.atlassian.net/wiki/spaces/OF/pages/17957025)).

### 1.2 O que está no diretório hoje

Diretório público do Open Finance (`data.directory.openbankingbrasil.org.br/participants`, baixado em 02/12/2026):
105 organizações, 215 servidores, **89 com alguma API de dados abertos**. Versões e número de servidores que
registram cada família (`out/of_familias.csv`):

| Grupo | Família (versão atual) | Servidores | O que dá a um agente |
|---|---|---|---|
| Contas | personal-accounts, business-accounts (1.1.0) | 48, 40 | Tarifas por serviço, em faixas |
| Cartão | personal-credit-cards, business-credit-cards (1.1.0) | 38, 24 | Anuidade e tarifas; juros do rotativo e do parcelado, em faixas |
| Empréstimo | personal-loans, business-loans (1.1.0) | 47, 37 | Taxa por modalidade (consignado, pessoal, home equity...), em faixas; mínimo e máximo |
| Financiamento | personal-financings, business-financings (1.1.0) | 24, 27 | Idem (veículos, imobiliário, rural...) |
| Desconto | personal/business-invoice-financings (1.1.0) | 16, 25 | Idem (duplicatas, cheques, antecipação de fatura) |
| Cheque especial | personal/business-unarranged-account-overdraft (1.1.0) | 20, 25 | Taxa e tarifas |
| Investimento (Fase 4) | bank-fixed-incomes (1.1.0) | 51 | CDB, LCI, LCA, RDB: indexador, % pago em faixas, aplicação mínima, prazo, carência |
| | credit-fixed-incomes (1.1.0) | 23 | CRI, CRA, debêntures: **só taxa de custódia e de carregamento; sem rentabilidade** |
| | funds (1.1.0) | 34 | Fundos: CNPJ, ISIN, categoria Anbima, taxa de administração máxima, aplicação mínima |
| | treasure-titles, variable-incomes (1.1.0) | 24, 27 | Custódia e corretagem |
| Câmbio | online-rates, vet-values (1.1.0) | 28, 28 | Cotação por moeda e o VET; **único com data e hora no registro** |
| Credenciamento | acquiring-services personals/businesses (1.1.0) | 15, 14 | Taxas de maquininha |
| Seguro e previdência | insurance personals, pension risk/survival-coverages, capitalization bonds (2.1.0) | 34, 9, 20, 10 | Produto, coberturas, carências. Publicado por bancos que distribuem |
| Canais | branches, electronic, phone, banking-agents, shared ATMs (2.1.0) | 53, 76, 75, 42, 16 | Endereço, horário, coordenadas |

**Open Insurance** (`data.directory.opinbrasil.com.br/participants`, 02/12/2026): 38 organizações, **30 famílias de
produto** (auto, residencial, vida e previdência, rural, habitacional, prestamista, capitalização, garantias,
responsabilidade, transporte, cyber e outras) e 5 de canais. Estão lá Brasilseg, Brasilprev e Brasilcap (BB),
Caixa Vida e Previdência, Itaú Seguros, Bradesco Seguros e Zurich Santander.

**Consórcio: zero.** Nenhuma família com "consórcio" nos dois diretórios. Nenhuma pasta na especificação
oficial (39 pastas em [`OpenBanking-Brasil/openapi`](https://github.com/OpenBanking-Brasil/openapi), 02/12/2026).
A palavra só aparece em texto de marketing (Bradesco, Porto Bank) no diretório.

---

## 2. Cobertura: instituição × família

Registros devolvidos por família (`out/of_cobertura.csv`). "ICP" = só abre com a raiz ICP-Brasil.
"zero" = a família responde, mas os produtos vêm com taxa zerada (ver §3).

| Família | BB | Caixa | Itaú | Bradesco | Santander | Nubank | Inter | Sicredi | Sicoob |
|---|---|---|---|---|---|---|---|---|---|
| Contas PF | 3 | 2 ICP | 7 | 2 ICP | 1 | 1 | 1 ICP | 2 | 296 ICP |
| Cartão PF | 31 | 16 ICP | 273 | 21 ICP | **ausente** | 4 | 13 ICP | 10 | 19.107 ICP |
| Empréstimo PF | 5 | 5 ICP | 5 | 6 ICP | 7 | 2 | 3 ICP | 6 | 571 ICP |
| Empréstimo PJ | 5 | 6 ICP | 4 | 6 ICP | 4 | 2 | 2 ICP | 5 | 747 ICP |
| Financiamento PF | 9 | 6 ICP | 7 | 8 ICP | 9 | ausente | 4 ICP | 8 | 830 ICP |
| Financiamento PJ | 7 | 6 ICP | vazio | 8 ICP | 12 | ausente | 5 ICP | 6 | 462 ICP |
| Desconto PF / PJ | 3 / 5 | 1 / 2 ICP | — / 4 | 4 / 3 ICP | 1 / 3 | ausente | 1 / — ICP | 2 / 3 | 388 / 525 ICP |
| Cheque especial PF / PJ | 1 / 1 | 1 / 1 ICP | 1 / 1 | 1 / 1 ICP | 1 / 1 | ausente | 1 / 1 ICP | 1 / 1 | 352 / 357 ICP |
| Renda fixa bancária | 21 | 38 ICP | 1.723 | 143 ICP | 56 | 26 | 865 ICP | 50 | 565 ICP |
| Renda fixa de crédito | 6 | 2 ICP | 9 | ausente | 6 | 3 | 795 ICP | ausente | ausente |
| Fundos | 247 | 72 ICP | 1.801 | 459 ICP | 747 | 480 | 375 ICP | 30 | 12 ICP |
| Câmbio (cotações) | 68 | 30 ICP | 160 | 240 ICP | 160 | ausente | 120 ICP | 4 | 3.385 ICP |
| Credenciamento | ausente | ausente | 2 + 2 | ausente | ausente | ausente | ausente | 2 + 2 | 2 + 2 ICP |
| Seguro, previdência, capitalização | 4 de 4 | 4 de 4 ICP | 4 de 4 | 3 de 4 ICP (1 erro 500) | 4 de 4 | 1 de 4 | 4 de 4 ICP | 3 de 4 | 2 de 4 ICP |
| Canais (agências) | 8.637 | 4.045 ICP | 981 | 2.859 ICP | 3.390 | 1 ICP | ausente | 1.000 | 5.054 ICP |
| **Famílias de produto registradas (de 25)** | **23** | 23 | 24 | 20 | 19 | 12 | 22 | 22 | 22 |

Notas. O Santander não registra **nenhuma** API de cartão no diretório (conferido nos oito servidores do grupo).
O Sicoob publica por cooperativa: 19.107 cartões PF em 765 páginas de 25. O BB não registra credenciamento (a
Cielo é outra empresa) nem caixas compartilhados.

---

## 3. BB contra os pares

Placar (`out/of_resumo.csv`). "Com taxa" = o produto traz alguma taxa positiva (mínimo, máximo ou mediana de
faixa). Valores de exemplo da especificação não contam.

| | BB | Caixa | Itaú | Bradesco | Santander | Nubank | Inter | Sicredi | Sicoob |
|---|---|---|---|---|---|---|---|---|---|
| Famílias de produto que respondem 200 | 23 | 23 | 24 | 19 | 19 | 12 | 22 | 22 | 22 |
| Abrem com TLS padrão (certifi/Mozilla) | **23 de 23** | 0 | 24 | 0 | 19 | 12 | 0 | 22 | 0 |
| Crédito (sem cartão) com taxa | **13 de 36 (36%)** | 19 de 28 (68%) | 20 de 22 (91%) | 32 de 37 (86%) | 37 de 38 (97%) | 4 de 4 (100%) | 8 de 17 (47%) | 32 de 32 (100%) | 3.867 de 4.232 (91%) |
| Cartão com anuidade e juros | **37 de 41 (90%)** | 0 de 20 (0%) | 154 de 318 (48%) | 27 de 54 (50%) | sem API | 5 de 5 | 22 de 23 (96%) | 11 de 11 | 2.566 de 21.360 (12%) |
| Câmbio: idade da última cotação | **0,3 h** | 23,6 h | 3,3 h | 0,3 h | 3,4 h | sem API | 0,4 h | 23,3 h | 115 h (27/11) |
| Segundos por página | 0,30 | 0,21 | 0,27 | 0,24 | 0,19 | 0,18 | 0,44 | 0,15 | 0,22 |
| Ignora `page-size=1000` | **sim: 1 por página** (contas, cartão, crédito) | não | não | não | só fundos | não | não | sim: 25 | sim: 25 |

**Onde o BB está zerado** (taxa 0,000000 em tudo, com indexador "SEM_INDEXADOR_TAXA"):

| Família | Produtos do BB sem taxa |
|---|---|
| Empréstimo PF | Consignado; pessoal sem consignação; microcrédito |
| Empréstimo PJ | Microcrédito |
| Financiamento PF | Veículos; outros bens; microcrédito; **rural custeio, investimento, comercialização e industrialização**; imobiliário SFI |
| Financiamento PJ | Outros bens; **rural custeio, investimento, comercialização e industrialização** |
| Desconto PF | Cheques; antecipação de fatura; outros títulos |
| Desconto PJ | Cheques; outros direitos creditórios; outros títulos |
| Cartão PJ | 4 cartões de pagamento do setor público (sem rotativo; o zero pode ser legítimo) |

O BB publica taxa em: home equity, cheque especial PF e PJ, capital de giro, conta garantida, SFH, desconto de
duplicatas, antecipação de fatura PJ e todos os 31 cartões PF.

O BCB, no mesmo período, publica a taxa do BB nas duas modalidades zeradas: **3,62% a.m.** no pessoal não
consignado (27º de 80) e **1,81% a.m.** no consignado INSS (16º de 37), semana de 11 a 17/11/2026
([Olinda, taxas de juros](https://olinda.bcb.gov.br/olinda/servico/taxaJuros/versao/v2/odata/TaxasJurosDiariaPorInicioPeriodo)).
O dado existe. Só não está na API do BB.

**Onde o BB vai bem.** Abre em qualquer cliente. Câmbio fresco (cotação de 20 minutos antes). Cartão PF completo:
anuidade em faixas, juros do rotativo e do parcelado, programa de pontos. 247 fundos com taxa de administração.
CNPJ certo nos produtos de crédito.

---

## 4. Um agente consegue usar hoje?

Três perguntas de cliente, respondidas só com os dados baixados.

> **Como ler esta seção.** Aqui não há agente: um script baixou as APIs e o texto diz o que um agente encontraria
> nelas. O teste com um agente de verdade, que decide sozinho que endereços abrir, está em
> [`10-agente-com-ferramenta.md`](10-agente-com-ferramenta.md) (10/12/2026).

### P1. "Qual banco tem o empréstimo pessoal mais barato para mim?"

Medianas das faixas, em % ao mês (a especificação não diz se é ao mês ou ao ano; a ordem de grandeza bate com
o BCB, que é ao mês). `out/of_q1_resumo.csv`.

| | Não consignado: faixas (OF) | BCB a.m. (posição) | Consignado: faixas (OF) | BCB INSS a.m. (posição) |
|---|---|---|---|---|
| BB | **zero** | 3,62 (27º) | **zero** | 1,81 (16º) |
| Caixa | 2,19 a 6,86 | 2,97 (22º) | 0,45 a 2,42 | 1,83 (22º) |
| Itaú | 0,10 a 9,01 | 4,68 (32º) | 1,43 a 3,29 | 1,80 (15º) |
| Bradesco | 0,32 a 15,13 | 5,34 (40º) | 1,33 a 4,79 | 1,84 (23º) |
| Santander | 1,60 a 9,99 | 3,33 (24º) | 2,14 a 10,43 | 1,86 (25º) |
| Nubank | 1,90 a 15,93 | 6,42 (43º) | 1,55 a 5,70 | 1,57 (3º) |
| Inter | **ausente** | 1,75 (5º) | **8,70 nas 4 faixas: valor de exemplo da norma** | 1,72 (10º) |
| Sicredi | 0,50 a 12,71 | — | 1,67 a 4,50 | 1,75 (12º) |
| Sicoob | 0,10 a 13,00 (386 registros, por cooperativa) | — | 1,21 a 5,00 | 1,76 (13º) |

BCB: ranking da semana de 11 a 17/11/2026, pessoa física, prefixado. Nubank = Nu Financeira. Sicredi e Sicoob
no BCB são os bancos dos sistemas; no não consignado eles não aparecem.

**Resposta: não.** O agente acharia que o BB não tem preço e que o Inter cobra 8,7% a.m. no consignado. Os dois
estão errados. O Inter copiou os valores de exemplo da especificação (mínimo 0,045600, máximo 0,686500, faixa
0,087000, todas como "4_FAIXA"). E a faixa mostra o que clientes pagaram, não o que **este** cliente pagaria.
Para isso falta perfil (renda, convênio, risco). Hoje, o ranking do BCB responde melhor que o Open Finance.

### P2. "Quero um cartão sem anuidade."

`out/of_q2_resumo.csv`. "Sem anuidade para todos" = anuidade máxima R$ 0,00.

| | Cartões PF | Com anuidade informada | Sem anuidade para todos | Com juros informados |
|---|---|---|---|---|
| BB | 31 | 31 | **7** (Ourocard Fácil, Universitário, Agronegócio Platinum, Kabum, Ame...) | 31 |
| Caixa | 16 | 10 | 0 | **0** |
| Itaú | 273 | 273 | 161 | 150 |
| Bradesco | 21 | 20 | 1 (Neo Platinum) | 20 |
| Santander | sem API | — | — | — |
| Nubank | 4 | 4 | 2 (Roxinho) | 4 |
| Inter | 13 | 13 | 13 | 13 |
| Sicredi | 10 | 10 | 1 (Woop Gold) | 10 |
| Sicoob | 19.107 | 19.069 | 6.158 | 1.282 |

**Resposta: sim, em boa parte.** O agente lista os cartões de anuidade zero do BB e dos pares. Limites: a
anuidade vem como distribuição do que clientes pagaram (o Ourocard Gold vai de R$ 0 a R$ 408; 63% pagaram zero),
não como regra ("isento se gastar X"). O critério de elegibilidade é texto livre ou "NA". O Santander não aparece.

### P3. "Onde aplico em CDB, LCI ou LCA pagando mais % do CDI?"

Pessoa física, indexador CDI ou DI. `out/of_q3_resumo.csv`.

| | CDB: maior % do CDI (prazo; aplicação mínima) | CDB: mediana dos máximos | LCA: maior | LCI: maior |
|---|---|---|---|---|
| BB | **100%** (mais de 1.080 dias; R$ 500) | 98% | 98,5% | 92% |
| Caixa | 100% (361 a 1.080 dias; R$ 200) | 98,4% | 92% | 95,5% |
| Itaú | 137% (mais de 1.080 dias; R$ 5.000) | 105% | 131% | 116% |
| Bradesco | 150% (361 a 1.080 dias; R$ 100) | 102% | 99% | 99% |
| Santander | 105% (até 360 dias; R$ 1) | 103% | 98,5% | 100% |
| Nubank | 220% (até 360 dias; R$ 100) **(não verificado; parece promoção)** | 140% | 97% | 105% |
| Inter | **zero em 378 de 378** | — | zero | zero |
| Sicredi | RDB 110% | RDB 109% | 102% | — |
| Sicoob | RDB 130%; CDB 104% | RDB 107% | 135% | — |

**Resposta: sim, com ressalvas.** Dá para ordenar. O BB fica no fim da fila em CDB. Ressalvas: é a distribuição das
emissões do mês, não a oferta de hoje; prazo vem em faixas largas (1-360, 361-1080, 1081+); não há data de
referência; o Inter (via Inter DTVM) publica 865 títulos com taxa zero; CDI e DI aparecem como indexadores
distintos (os dois são válidos na especificação, mas o agente precisa saber que são o mesmo).

---

## 5. Problemas conhecidos (com evidência)

| Problema | Quem | Evidência (02/12/2026) |
|---|---|---|
| Certificado ICP-Brasil, fora dos repositórios de confiança comuns | Caixa, Bradesco, Inter, Sicoob, canais do Nubank | `CERTIFICATE_VERIFY_FAILED: self-signed certificate in certificate chain`. Cadeia termina em "Autoridade Certificadora Raiz Brasileira v10". Abre só somando a raiz do ITI (SHA-256 `6E:0B:FF:06:…:74:89:F6`, baixada de acraiz.icpbrasil.gov.br). Nada foi desligado |
| Certificado vencido | **Brasilseg (BB Seguros)**, Open Insurance | `certificate has expired`; validade até 25/11/2026 19h17 UTC (emissor Soluti/GlobalSign). 27 de 27 famílias falham |
| Host registrado que não existe | **Brasilcap** | `api.open-data.brasilcap.com.br`: DNS não resolve. As outras 3 famílias (outro host) respondem |
| Taxa zerada em produto vendido | **BB** (23 de 36), Caixa (cartões: 20 de 20), Itaú (cartões: 164 de 318), Sicoob (cartões: 18.794 de 21.360; cheque especial PJ: 357 de 357), Inter (renda fixa bancária: 865 de 865) | `out/of_qualidade.csv` |
| Valores de exemplo da especificação no lugar do dado | **Inter** (5 taxas em empréstimos PF e PJ) | Mínimo 0.045600, máximo 0.686500, faixa 0.087000, tarifa 1350.00 a 8800.00: são os `example` do YAML `opendata-loans` 1.0.1 |
| Ignora `page-size` | **BB** (1 registro por página em contas, cartões e crédito; investimentos e câmbio respeitam); Sicoob e Sicredi (25); Santander (fundos) | 31 cartões do BB = 31 chamadas. Spec: padrão 25, máximo 1.000 |
| `meta.totalRecords` errado | Nubank (sempre 1), Caixa (fundos: diz 172, entrega 72; câmbio: 130 e 30), Sicredi | `out/of_chamadas.csv` |
| CNPJ inválido no `participant` | **BB** (`BCODOBRASIL191` em cheque especial, seguro, previdência, capitalização); Itaú (`6BJWLZCN000150` em seguros) | Campo deveria ser o CNPJ da instituição |
| Erros intermitentes | **BB**: canais eletrônicos e telefônicos 503 na coleta final (200 na primeira, 1h antes); agências 500 com `page-size=1000` (200 com 25). Bradesco: previdência 500. Sicoob: falhou na página 416 de cartões | `out/of_chamadas.csv`, logs |
| Cabeçalho obrigatório fora do padrão HTTP | Itaú Seguros, Brasilprev (Open Insurance) | HTTP 400 "O cabeçalho 'cache-control' é obrigatório". O script manda `Cache-Control: no-cache` |
| gzip sem pedido | Itaú | Responde `Content-Encoding: gzip` sem `Accept-Encoding` no pedido. Clientes simples quebram |
| Sem data de referência | Todos | Nenhum registro de produto traz data. Só o câmbio tem `valueUpdateDateTime`. O Sicoob tem cotação de 27/11 |
| Unidade da taxa não declarada | Especificação | "0.150000 = 15%". Não diz ao mês ou ao ano |
| Renda fixa de crédito sem rentabilidade | Especificação | CRI, CRA e debêntures só trazem custódia e carregamento |
| API com parâmetro obrigatório no caminho | Open Insurance (auto, residencial) | `/{vehicleOvernightZipCode}/{fipeCode}/{year}`, `/commercializationArea/{…}`: o agente precisa saber CEP e código FIPE |

---

## 6. Lacunas: consórcio e seguro

**Consórcio.** Fora da regra (art. 5º da Res. Conjunta 1/2020), fora do diretório e fora da especificação. Nenhum
banco publica. É o produto em que o BB lidera (11, §3) e onde a tese do dono pede a fechadura. Não há API para
adaptar: é preciso criar o formato. O § 1º do art. 5º deixa a convenção incluir dados novos.

**Seguro.** Coberto em dois lugares:

- Open Insurance (SUSEP): 30 famílias de produto. Do grupo BB: Brasilseg registra 10 famílias em 27 endpoints (família × versão, pelo `of_seguros_opin.csv`; o "27 de 27 famílias" deste estudo conta endpoints),
  **todas fora do ar por certificado vencido**; Brasilprev responde (2 de 2); Brasilcap responde 3 de 4. Itaú
  Seguros 25 de 25. Zurich Santander 22 de 24. Bradesco Seguros 16 de 23.
- Open Finance: bancos que distribuem seguro publicam `insurance/personals`, `pension` e `capitalization`. O BB
  publica as quatro (com o CNPJ inválido acima).

**Previdência e capitalização**: cobertas nos dois. O dado de seguro é de **produto e cobertura**, não de prêmio.
Um agente sabe o que o seguro cobre, mas não quanto custa.

---

## 7. O que o BB poderia fazer em 90 dias (insumo para a PC-13)

Tudo é de baixo custo e medível com este script. Ordem por esforço.

| # | Ação | Meta medível (este script) | Por quê |
|---|---|---|---|
| 1 | **Renovar o certificado da Brasilseg** e corrigir o host da Brasilcap no diretório | 27 + 1 famílias voltam a responder | Hoje o seguro do BB não existe para nenhum agente |
| 2 | **Preencher as taxas zeradas**: consignado, pessoal, veículos, rural (8 produtos), microcrédito, SFI, descontos | Crédito com taxa: 36% → 100% (Sicredi e Nubank já estão em 100%) | O BCB já publica a taxa do BB. O dado existe |
| 3 | Corrigir conformidade: `page-size`, `cnpjNumber` (`BCODOBRASIL191`), `meta.totalRecords` da capitalização, 503/500 nos canais | Zero famílias com problema (hoje 16 de 23, contando as taxas zeradas) | Agente que pagina e confere CNPJ tropeça no BB |
| 4 | Manter o que já é vantagem: certificado público e câmbio fresco | Abre com TLS padrão: 23 de 23 | Quatro pares grandes não abrem em cliente comum |
| 5 | **Cartão de produto para agentes** (fora do OF, no site do BB): JSON por produto com taxa vigente, unidade (a.m./a.a.), data de referência, elegibilidade e link de contratação; `llms.txt` apontando para ele | Mesma cobertura do item 2, com data | Supre o que a especificação não tem: data, unidade, regra de isenção |
| 6 | **Servidor MCP de leitura** sobre as APIs públicas do próprio BB (OF + Open Insurance + cartão do item 5), com ferramentas como `buscar_produto`, `comparar_taxa` e `consorcio_ofertas` | Chamadas por agentes verificados (monitor da PC-13) | Assistentes não leem o diretório de 4,5 MB nem paginam 1 por 1. Sem PII e sem consentimento, cabe na fase de leitura da PC-13 |
| 7 | **Consórcio no mesmo molde**: taxa de administração, fundo de reserva, prazo, valor da carta, grupos abertos, lances médios; e propor à convenção uma família `opendata-consortium` | Formato publicado e proposta protocolada | Produto em que o BB lidera e que ninguém publica. Primeiro a definir o formato |

Riscos. Publicar a taxa praticada expõe o BB onde ele é caro (P1: 27º no pessoal; P3: fim da fila em CDB). A
fechadura também mostra preço ruim. Item 5 e 6 pedem parecer jurídico (AG05 da PC-13: informação, não
recomendação).

---

## Fontes (todas consultadas em 02/12/2026)

- Diretório Open Finance: <https://data.directory.openbankingbrasil.org.br/participants>
- Diretório Open Insurance: <https://data.directory.opinbrasil.com.br/participants>
- Resolução Conjunta nº 1/2020, art. 5º:
  [BCB](https://www.bcb.gov.br/estabilidadefinanceira/exibenormativo?tipo=Resolu%C3%A7%C3%A3o%20Conjunta&numero=1)
- Open Finance Brasil, Área do Desenvolvedor, "Referência" (atualizada em 28/10/2026):
  <https://openfinancebrasil.atlassian.net/wiki/spaces/OF/pages/17957025>
- Especificações OpenAPI: <https://github.com/OpenBanking-Brasil/openapi> (`swagger-apis/opendata-loans/1.0.1.yml`,
  `investments/1.0.1.yml`, `bank-fixed-incomes/1.1.0.yml`)
- Raiz ICP-Brasil v10 (ITI): <https://acraiz.icpbrasil.gov.br/credenciadas/RAIZ/ICP-Brasilv10.crt>
- BCB, taxas de juros por instituição, semana de 11 a 17/11/2026:
  <https://olinda.bcb.gov.br/olinda/servico/taxaJuros/versao/v2/odata/TaxasJurosDiariaPorInicioPeriodo>
- Endpoints de cada instituição: os registrados no diretório; lista completa em `out/of_chamadas.csv` (coluna `url`)

**Como refazer.** `python3 dados-abertos/of_dados_abertos.py` (stdlib; usa `certifi` se houver). Leva cerca
de 20 minutos (o Sicoob tem mais de 1.000 páginas). `--so-analise --data 2026-12-02` refaz só as tabelas.
