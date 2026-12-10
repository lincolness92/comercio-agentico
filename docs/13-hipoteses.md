# Hipóteses de trabalho

Levantadas pelo dono do estudo em **10/12/2026** (paráfrase fiel). São **hipóteses**, escritas para serem testadas.
Para cada uma: o que já há de evidência no repositório e como testar.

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

## Limites

Tudo o que é número aqui vem de uma ou duas rodadas, em um dia, com um provedor de assistente de consumo. Serve para
ordenar o que testar, não para concluir.
