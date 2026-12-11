# Comércio agêntico: o banco encontrável pela IA do cliente

Material de estudo, de 28/11 a 02/12/2026, revisado em 10/12/2026, separado de um estudo maior sobre bancos. **Preliminar, feito só com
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
| [`docs/09-revisao-e-atualizacao-2026-12-10.md`](docs/09-revisao-e-atualizacao-2026-12-10.md) | Revisão de 10/12/2026: o que mudou desde 02/12, 37 fatos conferidos, correções feitas e o que segue sem verificação. **Leia junto com os outros** |
| [`docs/10-agente-com-ferramenta.md`](docs/10-agente-com-ferramenta.md) | Teste de 10/12/2026: um agente com ferramenta acha e usa os dados abertos? Sem dica, 0 de 9 foram ao Open Finance; com o endereço do diretório, 3 de 9 chegaram ao dado. E o ChatGPT com busca: zero endereços de dados abertos em 96 respostas |
| [`docs/11-como-o-chatgpt-buscou.md`](docs/11-como-o-chatgpt-buscou.md) | Os rastros de busca do ChatGPT em 96 respostas: que consultas fez, que sites pediu, o que citou. Ele escolhe as marcas antes de buscar; o BB está na lista dele para consórcio e crédito, e fora para seguro e investimento |
| [`docs/12-seguro-e-rastreadores.md`](docs/12-seguro-e-rastreadores.md) | Primeira checagem de por que o BB some no seguro: não é bloqueio de robôs no Common Crawl; é pouco texto, marca repartida e, no seguro de carro, o BB não é a seguradora |
| [`docs/13-hipoteses.md`](docs/13-hipoteses.md) | Oito hipóteses de trabalho, com a evidência de hoje e como testar cada uma |
| [`docs/14-plano-de-tecnicas.md`](docs/14-plano-de-tecnicas.md) | Plano de técnicas a partir da leitura dos artigos: o que funciona em GEO, medição, bancadas de comércio agêntico e como medir os apps. Leituras completas em `docs/leituras/` |
| [`docs/15-primeiros-resultados-das-tecnicas.md`](docs/15-primeiros-resultados-das-tecnicas.md) | Primeiros resultados: busca ligada contra desligada, intervalos, funil, robots.txt e llms.txt, e a bancada de escolha entre ofertas |
| [`apresentacao/`](apresentacao/) | Apresentação de 16 slides (`.pptx` e `.pdf`) e o roteiro com o texto e a fonte de cada slide |
| [`monitor/`](monitor/) | Monitor de recomendação por IA: 51 perguntas de cliente feitas a assistentes, e a contagem de quem eles citam e recomendam. Placar em [`monitor/out/relatorio.md`](monitor/out/relatorio.md) |
| [`dados-abertos/`](dados-abertos/) | Script e tabelas do teste das APIs de dados abertos do Open Finance |
| [`tests/`](tests/) | Testes sem rede dos comandos do monitor |
| `lib/pawatch/` | Cópia mínima do cliente de modelos (escolhe a rota mais barata), do HTTP e do tracing |

## Como usar o monitor

Só Python 3.10 ou mais novo, sem dependências. Rode da raiz do repositório.

**Mudar as perguntas.** Pela planilha, que é o jeito mais fácil:

```bash
python3 monitor/monitor.py perguntas exportar perguntas.csv   # abre no Excel ou no Google Planilhas
python3 monitor/monitor.py perguntas importar perguntas.csv   # traz de volta; linha sem id vira pergunta nova
```

Ou uma a uma:

```bash
python3 monitor/monitor.py perguntas listar
python3 monitor/monitor.py perguntas adicionar --texto "Qual o melhor seguro para um carro de R$ 80 mil?" --produto seguro
python3 monitor/monitor.py perguntas editar P02 --texto "..."
python3 monitor/monitor.py perguntas remover P43
```

Mudar um texto ou a lista cria uma versão nova das perguntas, porque quebra a comparação com as coletas anteriores.
Para medir a evolução no tempo, mantenha as mesmas perguntas e acrescente as novas.

**Coletar as respostas sem copiar e colar.** O comando `coletar` pergunta a cada assistente pela API oficial do
provedor, com a busca na web ligada, e grava tudo:

```bash
export ANTHROPIC_API_KEY=...           # e as outras chaves que tiver
python3 monitor/monitor.py coletar --simular   # mostra o que faria, sem gastar
python3 monitor/monitor.py coletar             # pergunta; retoma de onde parou se cair
python3 monitor/monitor.py apurar              # refaz o placar em monitor/out/
```

Os assistentes ficam em [`monitor/assistentes.json`](monitor/assistentes.json): Claude, ChatGPT, Gemini, Perplexity e
Grok. Cada um precisa da chave no ambiente e do nome do modelo no arquivo. O Claude e o ChatGPT (dois modelos) já vêm preenchidos; os
outros vêm em branco, para você pôr o modelo que o app do provedor usa hoje. Cada chamada tem custo, cobrado pelo
provedor.

Três fontes de resposta, do mais barato ao mais fiel:

| Fonte | Como | O que é |
|---|---|---|
| `api` | `monitor.py rodar` | Modelos abertos, sem busca na web. Barato, serve de linha de base |
| `api_web` | `monitor.py coletar` | O modelo do provedor, com busca. Perto do app, mas sem as instruções, a memória e a personalização dele |
| `app` | página `monitor/coleta.html` + `monitor.py importar` | Resposta copiada do app. É o que o cliente vê, e dá trabalho |

Use a página só para uma amostra de conferência: se `api_web` e `app` derem resultados parecidos nas mesmas perguntas,
a coleta automática basta. `python3 monitor/monitor.py pagina` remonta a página depois de mudar as perguntas.

**Dados abertos do Open Finance:**

```bash
python3 dados-abertos/of_dados_abertos.py              # coleta as APIs públicas (rede) e analisa
python3 dados-abertos/of_dados_abertos.py --so-analise # só refaz as tabelas, com os brutos de uma coleta
```

**Agente com ferramenta contra os dados abertos** (resultado em [`docs/10`](docs/10-agente-com-ferramenta.md)):

```bash
HF_TOKEN=... python3 dados-abertos/agente_of.py rodar          # modelos abertos decidem que endereços abrir
python3 dados-abertos/agente_of.py assistentes --simular       # ChatGPT, Claude e Gemini pela API oficial, com busca
```

O comando `assistentes` usa as mesmas chaves e modelos de `monitor/assistentes.json`. Rodou com o ChatGPT em
10/12/2026; Claude e Gemini aguardam chave.

**Rastros de busca** (o que o assistente procurou): `python3 monitor/rastros.py` lê `monitor/rastros/` e refaz
`monitor/out/rastros.md`. O comando `coletar` guarda o rastro quando o provedor o devolve (hoje, a OpenAI).

**Testes** (sem rede): `python3 -m unittest discover -s tests -q`

### Estatística, auditoria e bancada

```
python3 monitor/monitor.py coletar --sem-busca --repeticoes 3   # mesma pergunta sem a busca (o que vem do treino)
python3 monitor/estatistica.py                                  # intervalos, comparação, cobertura, funil, classes de fonte
python3 monitor/paginas.py baixar && python3 monitor/paginas.py varrer   # texto escondido e instruções nas páginas trazidas
python3 dados-abertos/robots_ia.py                              # robots.txt por robô de IA, bloqueio na borda, llms.txt
python3 bancada/escolha.py rodar --ensaios 240 && python3 bancada/escolha.py apurar   # escolha entre ofertas (preços fictícios)
```

O que cada um mede e por quê está em `docs/14-plano-de-tecnicas.md`; os primeiros resultados, em `docs/15`.

## Limites

- Os documentos citam arquivos do estudo de origem (por exemplo `07-plano-v1.md`). Onde o arquivo não veio para cá,
  o texto diz "estudo de origem, não incluído aqui".
- O placar do monitor tem 195 respostas: 117 de 3 modelos abertos sem busca (02/12/2026) e 78 do ChatGPT pela API
  com busca, em dois modelos (10/12/2026). É pouco e não é o app.
- A coleta automática (`coletar`) rodou de verdade só na OpenAI. Claude, Gemini, Perplexity e Grok foram testados
  apenas com respostas simuladas, e o formato pode pedir ajuste na primeira execução.
- O ChatGPT foi coletado em duas rodadas no mesmo dia. O total quase não muda entre elas; o resultado por produto
  muda, então uma rodada só não sustenta conclusão por produto (documento 11).
- O teste dos dados abertos é uma foto de 01 e 02/12/2026.
- A apresentação (slide 8) e o documento 04 §4 dizem o que um agente *encontraria* nos dados baixados por script.
  O teste com agente de verdade é o documento 10, feito depois da apresentação.
