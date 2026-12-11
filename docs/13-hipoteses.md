# Hipóteses de trabalho

Levantadas pelo dono do estudo em **10/12/2026** (paráfrase fiel). São **hipóteses**, escritas para serem testadas.
Para cada uma: o que já há de evidência no repositório e como testar.

> **Atualização de 11/12/2026.** A coluna "Evidência hoje" é a de 10/12. O que a leitura dos artigos e as medições
> novas acrescentaram a cada hipótese está na seção "O que mudou em 11/12/2026", no fim. Regra de leitura para todos
> os números: com cerca de 50 perguntas, diferença menor que uns 12 pontos não se distingue do acaso, e por produto são
> 5 a 14 perguntas.

| # | Hipótese | Evidência hoje | Como testar |
|---|---|---|---|
| H1 | As pessoas vão passar a comprar pelos assistentes pessoais (ChatGPT, Gemini, Claude). O banco perde valor como plataforma e vira, em parte, um fornecedor de produto por API. O desfecho é um meio-termo, e é preciso estar pronto para os dois | Afirmações de empresas e lançamentos (documentos 01 a 03 e 09). Não há medição de volume de compra por assistente no Brasil | Acompanhar dados públicos de uso (pesquisas, relatórios de bandeiras e do BCB). Não é testável só com o monitor |
| H2 | O que o modelo "pensa" de cada marca muda de um modelo para o outro, por causa do treino. Quem está bem hoje pode estar mal no próximo | Dois modelos da mesma empresa, no mesmo dia, deram 38% e 23% a 28% de citação do BB (documento 11). Entre modelos abertos, 36% a 64% | Rodar o monitor a cada modelo novo, com as mesmas perguntas, e guardar a série |
| H3 | As pessoas vão pedir de outro jeito: delegar ("monitore ofertas, avise, compre quando valer") em vez de perguntar | Quatro perguntas em estilo de delegação (P48 a P51), uma rodada: no consórcio, o BB foi nomeado e citado em 1º; no investimento, no seguro de carro e no crédito, não foi citado | Mais rodadas e mais modelos. A API não executa a delegação: mede só que instituições o modelo diz que acompanharia |
| H4 | Com produtos expostos como API, quem garante a confiança é a norma e o garantidor (FGC, Susep, BCB), não a marca do banco | Nos rastros, 40% das fontes citadas são de governo e regulador, e o FGC aparece em 6 respostas (documento 11) | Ver se, em perguntas de investimento e seguro, a resposta escolhe pela garantia e pela taxa, e não pela marca |
| H5 | Há uma janela de reorganização: dá para ganhar mercado e dá para perder. A barreira de entrada cai para quem só oferece produto | No consórcio e no crédito o BB levou a posição para dentro do modelo; no seguro, não (documentos 11 e 12) | Série do monitor por produto; comparar com a participação de mercado pública de cada produto |
| H6 | O que não pode é não aparecer. No seguro, o BB pode perder a liderança se não resolver a ausência | BB citado em 1 de 15 respostas nos ramos de seguro em que bancos costumam liderar (documento 12) | Conferir na Susep a posição por ramo; repetir com mais rodadas; testar páginas com preço e marca única |
| H7 | É a iniciativa de maior impacto em 2 a 3 anos entre as do radar, e leva tempo para construir: a hora de agir é agora | Não há evidência de tamanho. O atraso entre publicar e entrar num modelo é de meses a anos (documento 05 §3) | Não é testável agora. Serve de premissa de prioridade |
| H8 | Os três aplicativos principais podem se comportar de formas diferentes. Não dá para supor que o Claude e o Gemini fazem o mesmo que o ChatGPT | Só o ChatGPT foi testado, pela API. Os buscadores e os dados de treino de cada empresa são diferentes | Rodar as mesmas perguntas, com rastro de busca, no Claude e no Gemini (faltam as chaves de API), e conferir uma amostra à mão nos três aplicativos |

## O que sabemos e o que não sabemos sobre o treino

- **Pré-treino:** há evidência de que o que o modelo associa a uma marca cresce com o número de documentos e com a
  coocorrência (documento 05 §3). Não está "resolvido": o efeito por produto é desigual (documento 11).
- **Etapas intermediárias e ambientes de reforço para comércio e finanças:** os laboratórios não publicam o que
  usam. Não temos evidência sobre isso, a favor ou contra.
- **Entre versões:** a diferença entre dois modelos da mesma empresa (H2) é o que dá para medir de fora.

## O que mudou em 11/12/2026

Fontes: documentos 14, 15 e 16 e os relatórios gerados em `monitor/out/` e `bancada/out/`.

| # | O que a evidência nova diz |
|---|---|
| H1 | Nenhum protocolo de comércio agêntico cobre cotação, cadastro, adequação ou contrato, e nenhum cita o Open Finance. "Banco como API" é espaço aberto, e não caminho pronto. Na bancada, quando o preço comparável está na frente do agente, ele escolhe o preço em 99% a 100% dos ensaios: expor o produto como dado expõe o preço à comparação direta |
| H2 | **Reforçada.** Num experimento externo (ACES), o mesmo produto vai de 45% a 77%, ou de 25% a 6%, ao trocar a versão do modelo, e o efeito da posição muda de sinal. Na nossa medição, os dois modelos da OpenAI deram 33% (IC 21% a 46%) e 26% (14% a 38%); a diferença pareada é de 13 pontos em 39 perguntas (p = 0,02). O monitor agora registra o modelo devolvido em cada rodada e avisa quando ele muda |
| H3 | Testada pela primeira vez com variações de redação (documento 16, seção 6). Fora isso, segue sem evidência externa direta |
| H4 | Em 505 citações, 47% são de reguladores e governo, 38% de sites das instituições e 15% de terceiros. Na bancada, a marca só decidiu quando os preços eram iguais. Falta testar se a garantia (FGC, Susep) pesa na escolha |
| H5 | Sem evidência nova de tamanho. A instabilidade entre versões (H2) vale nos dois sentidos: ganha-se e perde-se |
| H6 | O seguro é baixo com busca e sem busca (4% e 14% das respostas, poucas perguntas), e na bancada, com preços iguais, "BB Seguros" foi a segunda marca menos escolhida no seguro de carro (9%, intervalo de 0% a 18%). A ausência está no que o modelo aprendeu, e não só nas páginas |
| H7 | Sem mudança |
| H8 | Segue sem teste: o caminho de Claude e Gemini está escrito e nunca rodou, por falta de chave. Os termos de uso dos três apps proíbem coleta automática na interface; a conferência no app é painel humano. Os estudos que comparam API e app são todos de fornecedores e nenhum cobre o Claude |

Três achados que não eram hipótese e mudam o que fazer:

- **Busca ligada contra desligada.** No ChatGPT, a lista de marcas é a mesma nas duas condições (BB em 33% e 34%). O que decide a marca é o treino; a busca decide a citação.
- **O que faz uma página ser citada.** As citadas respondem direto à pergunta três vezes mais que as trazidas e não citadas. As páginas do BB quase não têm formato de pergunta e resposta (6 de 103); as do Nubank, 11 de 25.
- **llms.txt.** Não é hipótese do dono do estudo; fica registrado porque 13 de 52 sites do setor já publicam o arquivo e a leitura não achou efeito demonstrado.

## Limites

Em 10/12, tudo o que era número vinha de uma ou duas rodadas, em um dia, com um provedor de assistente de consumo. Em 11/12 somaram-se três repetições sem busca e a bancada com três modelos abertos. Serve para
ordenar o que testar, não para concluir.
