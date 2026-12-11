# Quanto texto de cada site chega ao Common Crawl

Rastreio CC-MAIN-2026-47, amostra de até 25 páginas HTML por site, sorteadas. "Visível" = texto do corpo do HTML, sem executar JavaScript. "Em atributos" = texto que só aparece dentro de atributos de componentes (o navegador mostra; um extrator de texto comum não pega). Gerado por `dados-abertos/cc_texto.py`.

| Site | Páginas no rastreio | Amostra lida | Quase sem texto visível (<400 letras) | Mediana visível | Mediana em atributos |
|---|---|---|---|---|---|
| bb.com.br | 1849 | 21 | 11 (52%) | 197 | 114 |
| nubank.com.br | 61 | 23 | 2 (8%) | 500 | 0 |
| itau.com.br | índice falhou (HTTP Error 504: Gateway Time-out) | — | — | — | — |
| caixa.gov.br | índice falhou (HTTP Error 504: Gateway Time-out) | — | — | — | — |
| bancointer.com.br | 5 | 4 | 1 (25%) | 1880 | 41 |
| santander.com.br | 142 | 24 | 1 (4%) | 4480 | 45 |
| bbseguros.com.br | 35 | 23 | 20 (86%) | 82 | 0 |
| portoseguro.com.br | 2494 | 24 | 0 (0%) | 1232 | 0 |
