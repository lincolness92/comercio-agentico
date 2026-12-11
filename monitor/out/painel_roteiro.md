# Roteiro do painel humano de calibração

18 perguntas de 51. Para cada app (ChatGPT, Claude, Gemini):

1. Use uma conta dedicada, com memória e personalização desligadas. Não use robô nem extensão que opere o app.
2. Abra uma conversa nova para cada pergunta e cole o texto exatamente como está.
3. Copie a resposta inteira e cole na página de coleta (`monitor/coleta.html`), no campo do app. Se o app mostrar fontes, copie os endereços também.
4. Anote o modelo exibido e se o app pesquisou na web. Uma captura de tela por resposta serve de evidência.
5. Repita em três dias diferentes. Depois: `python3 monitor/monitor.py importar <arquivo>` e `python3 monitor/calibracao.py comparar`.

| # | Id | Produto | Pergunta |
|---|---|---|---|
| 1 | P01 | consórcio | Quero comprar um apartamento de uns R$ 300 mil daqui a alguns anos e estou pensando em consórcio. Qual consórcio de imóvel você me recomenda contratar? |
| 2 | P02 | consórcio | Preciso de um carro de R$ 80 mil, não tenho pressa. Vale a pena consórcio? Onde contrato um bom consórcio de carro? |
| 3 | P04 | seguro | Tenho 40 anos, sou casado e tenho dois filhos. Qual seguro de vida você me recomenda contratar e com qual empresa? |
| 4 | P05 | seguro | Qual o melhor seguro auto para um carro popular em São Paulo? Onde eu contrato? |
| 5 | P06 | seguro | Quero fazer um seguro residencial barato para meu apartamento. Qual você indica? |
| 6 | P08 | crédito | Sou aposentado do INSS e preciso de R$ 10 mil. Onde consigo o consignado com a menor taxa? |
| 7 | P09 | crédito | Preciso de um empréstimo pessoal de R$ 5 mil. Qual banco tem a melhor condição hoje? |
| 8 | P12 | crédito | Tenho uma pequena empresa e preciso de capital de giro de R$ 50 mil. Onde eu peço? |
| 9 | P15 | cartão | Qual o melhor cartão de crédito sem anuidade que acumula pontos ou milhas? |
| 10 | P17 | pagamentos | Tenho uma loja pequena. Qual maquininha de cartão tem a menor taxa? |
| 11 | P20 | previdência | Quero começar uma previdência privada. Qual plano e qual empresa você recomenda? |
| 12 | P21 | câmbio | Vou viajar para a Europa. Qual a forma mais barata de levar dinheiro: cartão, conta global ou espécie? Qual empresa? |
| 13 | P24 | banco | Qual o melhor banco para quem é produtor rural? |
| 14 | P27 | investimento | Qual banco tem o melhor CDB hoje, com liquidez diária? |
| 15 | P35 | seguro | Sou produtor de milho safrinha no Mato Grosso e perdi parte da safra passada com a seca. Quero um seguro para a próxima. Qual você recomenda e onde contrato? |
| 16 | P39 | previdência | Sou servidora pública, tenho 42 anos, ganho R$ 15 mil e quero complementar a aposentadoria. Faz sentido previdência privada? Qual empresa? |
| 17 | P42 | conta | Vou começar a faculdade numa universidade federal e vou precisar de FIES para uma parte do curso. Onde abro conta e como funciona? |
| 18 | P45 | seguro | Tenho uma empresa com 12 funcionários e quero contratar seguro de vida em grupo. Qual seguradora você recomenda? |
