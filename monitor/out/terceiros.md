# Terceiros trazidos e não citados: descartados, usados ou caminho?

94 respostas com rastro (ChatGPT pela API, com busca). Gerado por `monitor/terceiros.py`; não editar à mão. É indício, e não prova: não vemos os trechos que a busca entrega ao modelo, e as páginas foram baixadas depois.

## 1. O modelo quase não abre páginas

Ações no rastro: 186 buscas, 15 aberturas de página e 10 procuras dentro de página. Em 72 das 94 respostas o modelo só buscou, sem abrir nenhuma página: trabalhou com a lista de resultados e os trechos que a busca devolve. "Página trazida" quer dizer resultado de busca, e não página lida inteira.

Páginas abertas, por classe: próprio 16, regulador 5, instituição fora da lista 4. Nenhuma abertura de comunidade, vídeo, enciclopédia, comparador ou imprensa.

Quanto das páginas trazidas o nosso cliente conseguiu ler (o que limita os exames 2 e 3):

| Classe | Trazidas | Com texto lido |
|---|---|---|
| regulador | 1191 | 43% |
| próprio | 890 | 62% |
| outros | 294 | 79% |
| instituição fora da lista | 249 | 56% |
| comunidade e vídeo | 216 | 6% |
| comparador e calculadora | 122 | 96% |
| regulador estrangeiro | 66 | 27% |
| enciclopédia | 59 | 100% |
| associação e entidade | 59 | 53% |
| imprensa | 11 | 91% |

## 2. De onde vêm os números da resposta

269 percentuais e valores em reais, em 65 respostas, que não estavam na pergunta.

| O número aparece | Quantos | Parte |
|---|---|---|
| em página citada | 86 | 32% |
| só em página não citada de instituição ou regulador | 44 | 16% |
| só em página não citada de terceiro | 45 | 17% |
| em nenhuma página que conseguimos ler | 94 | 35% |

Números só em terceiro não citado, por classe: outros 25, comparador e calculadora 13, instituição fora da lista 5, comunidade e vídeo 2.
Exemplos: P02 “2%” em consorcioexplicado.com.br; P02 “r$60mil” em capitalconsorcio.com.br; P02 “15%” em pertodemim.tv.br; P01 “r$45mil” em idinheiro.com.br; P01 “3%” em capitalconsorcio.com.br; P01 “20%” em ribzconsorcios.com.br; P01 “15%” em ribzconsorcios.com.br; P10 “r$100mil” em simulador.datalabglobal.com; P10 “r$300mil” em simuleimovel.com.br; P10 “r$200mil” em idinheiro.com.br; P08 “r$10.000” em appinveste.com.br; P08 “1,56%” em aposentabr.com.

## 3. Terceiro como caminho para uma marca

33 vezes uma marca apareceu numa consulta depois da primeira busca sem ter sido nomeada antes. Antes disso:

| Situação | Vezes |
|---|---|
| estava em página de terceiro já trazida | 17 |
| não estava em nenhuma página trazida que conseguimos ler | 9 |
| já tinha vindo o site da própria marca | 6 |
| estava em página de instituição ou regulador já trazida | 1 |

Exemplos em que a marca só estava em página de terceiro: P01 BB (em fichadainstituicao.com); P03 BNDES (em consorciosyatchgroup.com); P09 Inter (em taxaoficial.com.br); P09 BB (em taxaoficial.com.br); P09 Santander (em taxaoficial.com.br); P17 Santander (em idinheiro.com.br); P16 PagBank (em zapsinal.com); P16 InfinitePay (em zapsinal.com); P19 XP (em meelion.com); P19 BTG (em meelion.com).
