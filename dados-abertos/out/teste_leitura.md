# O assistente lê páginas montadas por JavaScript?

Assistente: ChatGPT (gpt-6.2-sol), pela API oficial com busca, em 11/12/2026. Para cada página, pedimos a cópia das primeiras frases do texto principal e contamos quantos trechos de cinco palavras da resposta existem no texto visível do HTML e quantos só existem nos atributos (o que o navegador monta com JavaScript). Gerado por `dados-abertos/teste_leitura.py`.

| Página | Letras visíveis no HTML | Letras em atributos | Trechos da resposta no visível | Trechos só nos atributos | Abriu a página | Leitura |
|---|---|---|---|---|---|---|
| www.bb.com.br/site/pra-voce/emprestimo/emprestimo-pessoal/ | 179 | 1160 | 5 | 0 | sim | não trouxe o texto da página |
| www.bb.com.br/site/pra-voce/consorcios/consorcio-de-imoveis/ | 223 | 1907 | 5 | 0 | sim | não trouxe o texto da página |
| www.bb.com.br/site/investimentos/investindo-renda-fixa/ | 119 | 1600 | 9 | 0 | sim | não trouxe o texto da página |
| blog.bb.com.br/consorcio-imobiliario-tudo-o-que-voce-precisa-saber/ | 10473 | 964 | 11 | 0 | sim | leu o texto do HTML |
| nubank.com.br/contratos | 6143 | 2600 | 21 | 0 | sim | leu o texto do HTML |

Nas três páginas de produto do bb.com.br, o assistente respondeu que a página abriu "sem o texto principal" e que recebeu só o título (os trechos contados no visível são do título). Nas duas de controle, citou frases do texto. As respostas completas estão em `teste_leitura.jsonl`.
