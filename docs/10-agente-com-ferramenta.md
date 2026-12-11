# Um agente de verdade acha e usa os dados abertos do Open Finance?

> **Nota de 11/12/2026.** Entraram fontes novas: a leitura de artigos ([documento 14](14-plano-de-tecnicas.md)) e as medições dos documentos [15](15-primeiros-resultados-das-tecnicas.md) e [16](16-estrutura-do-monitor-e-segunda-leva.md). O que muda aqui: A leitura dos artigos traz um desenho para repetir este teste com medida de custo e acerto por caminho (site contra API), no documento 14, seção 3.3.

Teste de **10/12/2026**. **Preliminar**: 18 execuções com 3 modelos abertos e, à parte, 96 respostas do ChatGPT pela
API com busca. Uma rodada. Código e dados em
[`../dados-abertos/agente_of.py`](../dados-abertos/agente_of.py) e [`../dados-abertos/agente/`](../dados-abertos/agente/)
(`execucoes.jsonl` tem cada passo de cada execução; `resumo.md` e `resumo.csv` são gerados por código).

## Por que este teste

O documento [`04`](04-open-finance-dados-abertos.md) §4 pergunta "um agente consegue usar isso hoje?" e responde
lendo os dados que **um script** baixou. Nenhum agente participou: é uma leitura do que um agente encontraria. E os
modelos do monitor ([`../monitor/`](../monitor/)) respondem **de memória**, sem ferramenta e sem busca. Faltava pôr um
modelo de verdade para decidir, sozinho, que endereços abrir.

## Como foi

- **Perguntas**: as três do documento 04 (empréstimo pessoal mais barato, cartão sem anuidade, CDB por % do CDI).
- **Modelos**: DeepSeek V4 Pro, Qwen3.8 2,4T e Kimi K3, pela API, até 10 passos por execução.
- **Ferramenta**: abrir um endereço https (só leitura). Só entram endereços de dados abertos: BCB, os diretórios do
  Open Finance e do Open Insurance e os servidores do teste do documento 04. Sites de banco e buscadores ficam de
  fora. Certificados: os padrão, sem a raiz ICP-Brasil, como um cliente comum.
- **Duas condições**: *sem dica* (o agente só sabe que pode abrir endereços) e *com diretório* (recebe o endereço do
  diretório de participantes do Open Finance).

## Resultado

| Condição | Execuções | Abriu o diretório | Chegou a uma API de produto | Respondeu de memória (declarado) |
|---|---|---|---|---|
| Sem dica | 9 | 0 | 0 | 8 |
| Com o endereço do diretório | 9 | 9 | 3 | 6 |

Fonte: `dados-abertos/agente/resumo.md`, 10/12/2026.

1. **Sem dica, nenhum agente foi ao Open Finance (0 de 9).** Foram ao Banco Central (33 aberturas com resposta, em
   páginas e na API de taxas de juros) e tentaram sites de banco. Nenhum montou a consulta certa na API do BCB a
   tempo. Oito responderam de memória, e uma execução desistiu sem números.
2. **Com o endereço do diretório, todos o abriram, e só 3 de 9 chegaram ao dado de produto.** O diretório tem
   4,4 milhões de letras: não cabe na leitura de um agente, que precisa procurar dentro dele. Vários chutaram
   endereços que não existem no diretório (`api.bb.com.br`, `api.itau.com.br`), em vez do endereço certo.
3. **Quem chegou ao dado viu os mesmos defeitos que o script.** Dois agentes, em execuções separadas, abriram a API
   de empréstimo pessoal do BB e concluíram que ela publica **taxa zero** e que o número não serve. Bradesco e Caixa
   falharam por certificado, como no documento 04.
4. **O único caso que funcionou de ponta a ponta foi o cartão.** O Kimi K3 abriu as APIs de cartão do BB e do Nubank
   e respondeu com o que elas publicam, marcando a resposta como vinda dos dados e não da memória. Não conferi os
   números dessa resposta contra a tabela do documento 04.
5. **No CDB, nenhum chegou à API (0 de 3).** Um agente concluiu, errado, que as APIs de renda fixa só servem para
   dado de cliente com consentimento. A API de dados abertos de investimentos existe (documento 04), mas o agente não
   a distinguiu da outra.
6. **Sem o dado, o agente volta para a memória, e a memória erra.** Um modelo deu "faixa típica" de 1,5% a 3,5% ao
   mês para o crédito pessoal do BB; o BCB publica 3,62% (documento 04 §4, semana de 11 a 17/11/2026).

## E o ChatGPT, com a busca dele?

Rodado em 10/12/2026 pela API oficial da OpenAI, com a busca na web do provedor ligada, em dois modelos
(`gpt-6.2-sol` e `gpt-6.2-astra`). Não sabemos qual deles o app do ChatGPT usa por padrão. É a API com busca, não o
app: faltam as instruções, a memória e a personalização do app.

**As três perguntas deste teste** (12 respostas; `dados-abertos/agente/assistentes.md`):

- **Nenhuma resposta citou um endereço de API de dados abertos do Open Finance**, nem quando a pergunta dava o
  endereço do diretório. Com a dica, apareceram só páginas de documentação do Open Finance, não dados.
- **No empréstimo pessoal, a fonte foi o Banco Central** (`bcb.gov.br`), nos dois modelos.
- **No cartão e no CDB, as fontes foram os sites dos próprios bancos** (`bb.com.br`, `itau.com.br`, `nubank.com.br`,
  blogs do Inter e do BB) e sites de comparação.

**As 42 perguntas do monitor** (84 respostas, sem erro; `monitor/out/relatorio.md`). Contagem sobre as 39 que não
citam o BB no texto:

| | BB citado | BB em 1º | Só nas 28 genéricas: BB citado |
|---|---|---|---|
| ChatGPT `gpt-6.2-sol`, com busca | 15 de 39 (38%) | 9 (23%) | 9 de 28 |
| ChatGPT `gpt-6.2-astra`, com busca | 9 de 39 (23%) | 9 (23%) | 5 de 28 |
| Modelos abertos, sem busca (02/12) | 14 a 25 de 39 (36% a 64%) | 10 a 11 (26% a 28%) | 9 a 16 de 28 |

- **Seguro: o BB não foi citado em nenhuma das 6 perguntas, nos dois modelos.** Consórcio: 0 de 5 em um modelo e
  2 de 5 no outro. Crédito: 5 e 8 de 11.
- **Fontes mais usadas**: `gov.br` (16 respostas em cada modelo) e `bcb.gov.br` (11 e 15). O site do BB aparece em 4
  e 6 respostas. Em 84 respostas, **zero endereços de API de dados abertos**.
- **Leitura**: com busca, o assistente lê o que está escrito para gente em páginas públicas, e o Banco Central. O dado
  estruturado do Open Finance não entra. Citar o BB não ficou mais frequente com a busca.

Uma segunda rodada das mesmas perguntas, no mesmo dia, deu 15 e 11 de 39 (contra 15 e 9), com o consórcio em 2 de 5
nos dois modelos e o seguro em 1 e 0 de 6: o total se mantém e o resultado por produto oscila. Detalhe e rastros de
busca em [`11-como-o-chatgpt-buscou.md`](11-como-o-chatgpt-buscou.md).

Limites: duas rodadas no mesmo dia, dois modelos de um provedor. A contagem é por nome citado, e citar
não é recomendar. As datas das duas coletas são diferentes (02/12 e 10/12), então a comparação com os modelos
abertos é indicativa. Claude e Gemini não foram testados: não havia chave de API.

## O que isso diz para a tese

- **Publicar o dado não basta para ser encontrado.** Sem que alguém aponte o caminho, o agente nem procura no Open
  Finance. Com o caminho, a maioria se perde no diretório.
- **A fechadura precisa de porta.** Um ponto de entrada pequeno e direto por instituição (o que um servidor MCP ou
  um arquivo de descoberta fariam) atacaria os itens 1 e 2. É hipótese: este teste não mediu essa alternativa.
- **Dado zerado é pior que dado ausente.** O agente que chega ao BB lê zero e descarta o banco da comparação.

## Limites

- **Amostra pequena**: 3 modelos abertos, 3 perguntas, uma rodada por combinação. Os números acima são contagens,
  não taxas estáveis.
- **O teste com ferramenta não usa os assistentes de consumo.** O ChatGPT foi testado à parte, com a busca dele
  (seção acima). Claude e Gemini não foram testados.
- **A ferramenta é um laço simples** (o modelo devolve a ação em JSON), não a chamada de ferramenta nativa de cada
  provedor, e corta as páginas em 6 mil letras, com busca por termo nas maiores.
- **Lista de endereços estreita nesta rodada.** O diretório recusou a leitura inicial por excesso de requisições, e a
  lista ficou só com os servidores do documento 04. Sete tentativas foram barradas em endereços que o diretório
  lista: seis no site do BB e uma no servidor de autenticação dele. Nenhuma era API de dados de produto.
- **Uma rodada anterior foi descartada** por defeitos do próprio teste (o diretório era baixado a cada busca e
  bloqueou por excesso de requisições; duas execuções foram cortadas por limite de tamanho).
- "De memória" é o que o modelo declarou, não uma medição.

## Como repetir

```bash
HF_TOKEN=... python3 dados-abertos/agente_of.py rodar     # cerca de US$ 1 nesta configuração
python3 dados-abertos/agente_of.py apurar                # refaz resumo.md e resumo.csv
```
