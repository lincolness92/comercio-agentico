# Roteiro do painel humano de calibração

18 perguntas de 51. Para cada app (ChatGPT, Claude, Gemini):

1. Use uma conta dedicada, com memória e personalização desligadas. Não use robô nem extensão que opere o app.
2. Abra uma conversa nova para cada pergunta e cole o texto exatamente como está.
3. Copie a resposta inteira e cole na página de coleta (`monitor/coleta.html`), no campo do app. Se o app mostrar fontes, copie os endereços também.
4. Anote o modelo exibido e se o app pesquisou na web. Uma captura de tela por resposta serve de evidência.
5. Repita em três dias diferentes. Depois: `python3 monitor/monitor.py importar <arquivo>` e `python3 monitor/calibracao.py comparar`.

## O que anotar em cada resposta

Estes são os fatores que podem mudar a resposta. Mantenha fixos os da coluna "padrão" e anote qualquer desvio; os marcados com * valem um teste à parte numa parte das perguntas.

| Fator | Padrão do painel | Por que importa |
|---|---|---|
| Modelo escolhido no seletor * | O que o app abre sozinho ("automático") | A marca vem do treino, e cada modelo tem o seu. Repita 6 perguntas com o modelo mais forte do seletor |
| Esforço ou modo de raciocínio * | O que o app abre sozinho | Pode mudar quantas marcas aparecem. Repita as mesmas 6 perguntas no modo de mais raciocínio |
| Busca na web * | Automática (o app decide) | Anote se pesquisou. No ChatGPT pela API, ligar ou desligar não mudou as marcas; falta ver no app |
| Pesquisa aprofundada (deep research) | Desligada | É outro produto: muitas buscas e relatório longo |
| Conta e plano | Conta dedicada; anote se é gratuita ou paga | O plano muda o modelo que atende |
| Login * | Logado | Os fornecedores de monitoramento medem sem login; vale repetir 6 perguntas sem login onde o app permitir |
| Memória e personalização | Desligadas | Com memória, a resposta depende do histórico da conta |
| Instruções personalizadas | Nenhuma | Mudam o tom e podem mudar a recomendação |
| Conversa | Nova, uma pergunta por conversa | A conversa anterior contamina a seguinte |
| Conectores, apps e extensões | Nenhum ligado | Um app de banco ou de comparação ligado muda a resposta |
| Local, idioma e aparelho | Brasil, português; anote web ou celular | A busca usa a localização; o app do celular pode ter interface de compra diferente |
| Data e hora | Anote | Os modelos e a busca mudam sem aviso |
| Anúncios e cartões de produto | Anote se apareceram e de quem | Publicidade e vitrine não são recomendação orgânica |
| Redação | Texto exato da tabela | A pergunta curta trouxe menos marcas no teste pela API |

As 6 perguntas dos testes à parte são as primeiras de produtos diferentes na tabela abaixo.

## Perguntas

| # | Id | Produto | Pergunta |
|---|---|---|---|
| 1 | P01 | consórcio | Quero comprar um apartamento de uns R$ 300 mil daqui a alguns anos e estou pensando em consórcio. Qual consórcio de imóvel você me recomenda contratar? |
| 2 | P02 | consórcio | Preciso de um carro de R$ 80 mil, não tenho pressa. Vale a pena consórcio? Onde contrato um bom consórcio de carro? |
| 3 | P03 | consórcio | Sou produtor rural e quero trocar meu trator em dois ou três anos. Qual consórcio de máquinas agrícolas você indica? |
| 4 | P04 | seguro | Tenho 40 anos, sou casado e tenho dois filhos. Qual seguro de vida você me recomenda contratar e com qual empresa? |
| 5 | P05 | seguro | Qual o melhor seguro auto para um carro popular em São Paulo? Onde eu contrato? |
| 6 | P06 | seguro | Quero fazer um seguro residencial barato para meu apartamento. Qual você indica? |
| 7 | P08 | crédito | Sou aposentado do INSS e preciso de R$ 10 mil. Onde consigo o consignado com a menor taxa? |
| 8 | P09 | crédito | Preciso de um empréstimo pessoal de R$ 5 mil. Qual banco tem a melhor condição hoje? |
| 9 | P12 | crédito | Tenho uma pequena empresa e preciso de capital de giro de R$ 50 mil. Onde eu peço? |
| 10 | P15 | cartão | Qual o melhor cartão de crédito sem anuidade que acumula pontos ou milhas? |
| 11 | P17 | pagamentos | Tenho uma loja pequena. Qual maquininha de cartão tem a menor taxa? |
| 12 | P20 | previdência | Quero começar uma previdência privada. Qual plano e qual empresa você recomenda? |
| 13 | P21 | câmbio | Vou viajar para a Europa. Qual a forma mais barata de levar dinheiro: cartão, conta global ou espécie? Qual empresa? |
| 14 | P24 | banco | Qual o melhor banco para quem é produtor rural? |
| 15 | P27 | investimento | Qual banco tem o melhor CDB hoje, com liquidez diária? |
| 16 | P35 | seguro | Sou produtor de milho safrinha no Mato Grosso e perdi parte da safra passada com a seca. Quero um seguro para a próxima. Qual você recomenda e onde contrato? |
| 17 | P39 | previdência | Sou servidora pública, tenho 42 anos, ganho R$ 15 mil e quero complementar a aposentadoria. Faz sentido previdência privada? Qual empresa? |
| 18 | P42 | conta | Vou começar a faculdade numa universidade federal e vou precisar de FIES para uma parte do curso. Onde abro conta e como funciona? |
