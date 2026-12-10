# Comércio agêntico: o banco encontrável pela IA do cliente

Material de estudo, de 28/11 a 02/12/2026, separado de um estudo maior sobre bancos. **Preliminar, feito só com
informação pública, e nada aqui é recomendação:** as propostas são condicionais e dizem de que premissas dependem.
Afirmações de empresas são afirmações, não prova de resultado. Cada documento lista o que ficou sem verificar.

## A tese

A indústria constrói os próprios agentes (as **chaves**). A tese é construir **fechaduras**: o banco ser encontrado
e contratado pela IA que o cliente já usa (ChatGPT, Claude, Gemini e outros). Quem não está legível para o
assistente não entra na resposta. Detalhe em [`docs/01`](docs/01-banco-encontravel-por-agentes.md).

## O que tem aqui

| Pasta ou arquivo | O que é |
|---|---|
| [`docs/01-banco-encontravel-por-agentes.md`](docs/01-banco-encontravel-por-agentes.md) | Documento principal: protocolos, quem já se expõe aos assistentes, regras no Brasil, onde o BB está e a proposta condicional PC-13, com piloto de 90 dias |
| [`docs/02-seguradoras-no-chatgpt.md`](docs/02-seguradoras-no-chatgpt.md) | Seguradoras que já vendem ou cotam dentro do ChatGPT |
| [`docs/03-bancos-com-fechadura.md`](docs/03-bancos-com-fechadura.md) | Bancos que já expõem produto a assistentes de terceiros |
| [`docs/04-open-finance-dados-abertos.md`](docs/04-open-finance-dados-abertos.md) | Teste das APIs públicas de produtos do Open Finance em nove instituições: o que abre, o que vem com preço, o que vem zerado |
| [`docs/05-formato-de-dados-para-agentes.md`](docs/05-formato-de-dados-para-agentes.md) | Quem propõe formato de dado de produto para agentes (ninguém, no Brasil), precedentes e o argumento de "virar referência" |
| [`docs/06-propostas-pt1-e-pt4.md`](docs/06-propostas-pt1-e-pt4.md) | Duas propostas: consertar os dados abertos e criar o formato do consórcio (PT-1); controles para agentes antes de tocarem dinheiro (PT-4) |
| [`docs/07-ficha-pagamentos-agenticos.md`](docs/07-ficha-pagamentos-agenticos.md) | Ficha sobre pagamentos por agentes com Pix e cartão |
| [`docs/08-perguntas-respondidas.md`](docs/08-perguntas-respondidas.md) | Nove perguntas respondidas, com números, fonte e confiança |
| [`monitor/`](monitor/) | Monitor de recomendação por IA: 39 pedidos de cliente feitos a assistentes, e a contagem de quem eles citam e recomendam. Placar em [`monitor/out/relatorio.md`](monitor/out/relatorio.md) |
| [`dados-abertos/`](dados-abertos/) | Script e tabelas do teste das APIs de dados abertos do Open Finance |
| `lib/pawatch/` | Cópia mínima do cliente de modelos (escolhe a rota mais barata), do HTTP e do tracing |

## Como rodar

Só Python 3.10 ou mais novo, sem dependências.

```bash
python3 monitor/monitor.py apurar                      # refaz o placar a partir das respostas já coletadas
python3 dados-abertos/of_dados_abertos.py --so-analise # refaz as tabelas; precisa dos brutos de uma coleta
python3 dados-abertos/of_dados_abertos.py              # coleta de novo as APIs públicas (rede) e analisa
HF_TOKEN=... python3 monitor/monitor.py rodar          # pergunta de novo aos modelos (tem custo)
```

A página `monitor/coleta.html` serve para colar à mão as respostas dos apps de consumo, que é o que o cliente vê de
fato. As respostas por API são uma aproximação: sem busca na web e sem o app.

## Limites

- Os documentos citam arquivos do estudo de origem (por exemplo `07-plano-v1.md`). Onde o arquivo não veio para cá,
  o texto diz "estudo de origem, não incluído aqui".
- O placar do monitor tem 117 respostas de 3 modelos abertos por API, de 02/12/2026. É pouco e não é o app.
- O teste dos dados abertos é uma foto de 01 e 02/12/2026.
