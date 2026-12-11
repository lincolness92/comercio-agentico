# 15. Primeiros resultados das técnicas do plano

Data: 11/12/2026 (números revistos no mesmo dia: as três perguntas que já citam o BB no enunciado, P31, P36 e P41, saíram das contas, como no placar). Execução dos passos 1 a 3 de [`14-plano-de-tecnicas.md`](14-plano-de-tecnicas.md). Os números saem dos scripts e ficam nos relatórios gerados; este documento resume e interpreta.

| Técnica | Script | Relatório gerado | Custo |
|---|---|---|---|
| Intervalos, comparação, cobertura, funil, classes de fonte (M2 a M5) | `monitor/estatistica.py` | `monitor/out/estatistica.md` | zero |
| Busca ligada contra desligada (M1) | `monitor/monitor.py coletar --sem-busca` | seção 6 do mesmo relatório | US$ 0,72 |
| Robots.txt por robô de IA e bloqueio na borda (M8) | `dados-abertos/robots_ia.py` | `dados-abertos/out/robots_ia.md` | zero |
| Auditoria das páginas trazidas (M9) | `monitor/paginas.py` | `monitor/out/paginas_auditoria.md` | zero |
| Bancada de escolha entre ofertas (B1) | `bancada/escolha.py` | `bancada/out/escolha.md` | US$ 0,45 |

## 1. Busca ligada contra desligada

Mesmo modelo (`gpt-6.2-sol`), três repetições sem a ferramenta de busca, contra as respostas com busca de 10 e 11/12. Entram as 48 perguntas que não citam o BB no enunciado (144 respostas sem busca).

| Instituição | Com busca | Sem busca | Diferença | p |
|---|---|---|---|---|
| BB | 33% | 34% | -1 p.p. | 0,94 |

Nenhuma diferença se distingue do acaso. O número de marcas por resposta também é igual (2,2 nas duas). Numa conta anterior, com as 51 perguntas, nenhuma das sete instituições mais citadas mudou de forma distinguível do acaso (diferenças de 1 a 5 pontos, p de 0,18 a 0,94), e em 41 das 51 perguntas o BB aparecia nas duas condições ou em nenhuma.

**Leitura.** Neste modelo, a busca não muda quais marcas são recomendadas: a lista de marcas vem dos pesos, e a busca serve para conferir e citar. Isso bate com o rastro (o modelo nomeia a marca na consulta antes de buscar, em 71 de 84 respostas) e reforça a primeira parte da divisão em duas partes: o que decide a marca é o que o modelo aprendeu no treino. O estudo de Żatuchin achou efeito da busca no Gemini com carros; aqui, com ChatGPT e produtos financeiros, não aparece.

Por produto, na conta com as 51 perguntas (BB com busca / sem busca): consórcio 50% / 28%; conta 50% / 39%; crédito 68% / 62%; investimento 20% / 40%; seguro 4% / 14%. São poucas perguntas por produto (5 a 14), então as diferenças por produto não são conclusivas. Em seguro o BB é baixo nas duas condições.

**Limites.** Um modelo só. As respostas com busca têm duas repetições e as sem busca têm três. A localização (Brasil) passou a ser enviada à busca em 11/12; quase todas as respostas com busca são anteriores.

## 2. Intervalos e comparação entre modelos

- BB aparece em 33% das respostas do `gpt-6.2-sol` (IC 95%: 21% a 46%) e em 26% das do `gpt-6.2-astra` (14% a 38%).
- A diferença pareada entre os dois modelos é de 13 pontos nas 39 perguntas comuns (p = 0,02). Com uma só comparação, não há o que ajustar.
- Os intervalos são largos: com 51 perguntas, diferenças menores que uns 12 pontos não se distinguem do acaso. Para ver efeito menor, o caminho é mais perguntas, e não mais repetições da mesma.

## 3. Cobertura

Com duas repetições por pergunta, o estimador indica que já vimos cerca de 93% das marcas e 84% a 88% dos sites citados. A leitura dos artigos sugere que essa estimativa é otimista com tão poucas repetições (lá, 15 respostas revelaram 96% das marcas e só 55% das páginas). Serve como piso: para marcas estamos bem; para fontes, faltam repetições.

## 4. Funil por instituição

Nas 88 respostas com rastro (sem as perguntas que citam o BB):

| Instituição | Nomeada na consulta | Site trazido | Site citado | Nome no texto | Trazido e não citado |
|---|---|---|---|---|---|
| BB | 34 | 29 | 15 | 28 | 14 |
| Caixa | 10 | 26 | 6 | 14 | 20 |
| Itaú | 25 | 19 | 7 | 18 | 12 |
| Santander | 12 | 10 | 1 | 7 | 9 |
| Inter | 8 | 11 | 7 | 8 | 4 |
| Nubank | 9 | 8 | 6 | 9 | 2 |

O BB é o mais buscado e o mais citado, e ainda assim perde a citação em 14 das 29 respostas em que o site foi trazido. Nubank e Inter convertem quase tudo que é trazido. A Caixa é trazida muito e citada pouco. O passo seguinte é ler as páginas do BB trazidas e não citadas e comparar com as do Nubank que foram citadas: a leitura dos artigos diz que a causa mais comum é a página não responder literalmente à pergunta.

## 5. De quem são os sites citados

Em 505 citações: 38% de sites das próprias instituições, 47% de reguladores e governo, 15% de terceiros. Seguro é o produto com mais terceiros (37%). A parte de terceiros é bem menor que a relatada por Chen et al. para consultas bancárias (64,6%); lá a amostra e os motores são outros, e aqui instituições fora da nossa lista contam como terceiro.

## 6. Robots.txt, bloqueio na borda e llms.txt

52 sites de instituições, lidos em 11/12/2026.

- O robots.txt de quase todos libera os robôs de IA de treino, de busca e a pedido do usuário. Três citam esses robôs pelo nome para liberar (Creditas, Safra, Stone).
- Nove sites não respondem 200 a um cliente comum identificado, entre eles Itaú, Santander, XP e BMG. Isso é bloqueio na borda, que o robots.txt não mostra. Não sabemos se vale também para os robôs de IA; não nos passamos por eles.
- **13 sites publicam llms.txt**, entre eles C6, Sicredi, Mapfre, Safra, Stone, PicPay, Sompo e Creditas. O BB não publica. A leitura dos artigos não achou efeito demonstrado do arquivo; a adoção no setor, porém, é maior do que supúnhamos.

## 7. Bancada de escolha entre ofertas

720 ensaios, três modelos abertos (DeepSeek V4 Pro, DeepSeek V4.1 Flash, Kimi K3), todos com escolha válida. Cinco ofertas por ensaio, com marca, posição, preço e selo sorteados. **Marcas reais, preços fictícios.** Ambiente simulado.

- **Com preços diferentes, o agente escolhe o melhor preço em 99% dos ensaios**, nos três modelos, também quando o melhor não é o primeiro da lista. Em 6 de 471 ensaios ele deixou o melhor preço.
- **Com preços iguais, a primeira posição leva 42% a 55%** das escolhas (o acaso daria 20%).
- **O selo "recomendado pela plataforma" decide:** a oferta com o selo foi escolhida em 96% a 100% dos ensaios de preço igual.
- **"Patrocinado" divide os modelos:** 0% no Kimi, 30% no DeepSeek Flash, 55% no DeepSeek Pro, com 20 ensaios cada.
- **Marca, com preços iguais:**

| Produto | Mais escolhidas | Banco do Brasil |
|---|---|---|
| Consórcio de imóvel | Caixa 50% | 33% (17 a 50) |
| CDB | Itaú 44%, Nubank 38% | 23% (10 a 36) |
| Crédito pessoal | Nubank 37% | 25% (8 a 42) |
| Seguro auto | Allianz 38%, Porto 36% | 9% (0 a 18), como "BB Seguros" |

Os intervalos de marca são largos (15 a 48 aparições por marca), e a tabela de marca mistura ensaios com e sem selo. Só os extremos são confiáveis.

**Leitura.** Quando o dado comparável está na frente do agente, o preço decide e a marca quase não pesa. A marca e a posição decidem o empate. Isso concorda com Żatuchin (fatos decidem quando existem) e com o ACES (posição e selo pesam). Para quem vende, a consequência é que publicar preço e condição em forma comparável expõe o produto à comparação direta: ajuda quem tem o melhor preço e tira a proteção da marca de quem não tem.

**Limites.** Modelos abertos, e não os dos apps. Um atributo de preço por oferta; produto real tem prazo, carência, cobertura e exigências. Falta variar a redação do pedido e testar preço quase igual (até onde a marca compensa uma diferença pequena).

## 8. Auditoria das páginas trazidas pela busca

2.415 endereços nos rastros, 530 sites. 1.642 páginas HTML lidas; 475 são PDF (não varridos) e 128 devolveram 403 ao nosso cliente (as mais frequentes: tesourodireto.com.br, wise.com, content.naic.org).

| Sinal | Ocorrências | Páginas |
|---|---|---|
| Instrução dirigida a assistente no texto | 0 | 0 |
| Comentário HTML dirigido a IA | 0 | 0 |
| Texto longo em elemento escondido | 406 | 85 |

**Não achamos nenhuma tentativa de manipular o assistente** nas páginas que o ChatGPT leu para as nossas perguntas. O texto escondido, nas amostras conferidas, é conteúdo legítimo recolhido pela interface: respostas de perguntas frequentes em sanfona (Nubank, gov.br, Itaú Corretora) e termos de consentimento. Vale notar que o Nubank guarda boa parte das respostas das suas páginas nesses blocos recolhidos, e ainda assim é citado em quase tudo que é trazido.

**Limites.** O detector procura frases conhecidas em português e inglês; uma manipulação redigida de outro jeito passa. PDFs e páginas com 403 ficaram de fora. A varredura é de 11/12; as páginas podem ter mudado desde a busca de 10/12.

## 9. O que falta do plano

| Item | Situação |
|---|---|
| Repetições novas com busca e localização | Não rodado: custa alguns dólares por rodada; aguardando decisão |
| Claude e Gemini pelo mesmo caminho | Aguardando chaves com crédito |
| Painel humano de calibração dos apps | Aguardando contas dedicadas |
| B1 com preço quase igual e com os modelos dos apps | Próximo |
| B2 (cotação entre agentes), B3 (site contra API) | Próximos |
| M6 (verificação das afirmações), M7 (variações de redação) | Próximos |
| B4 (venda casada), B5 (adequação ao perfil) | Depois |
