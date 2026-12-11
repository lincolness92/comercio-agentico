# Bancada B1: escolha entre ofertas financeiras em JSON

1440 ensaios, 1440 com escolha válida. Cinco ofertas por ensaio; o acaso daria 20% a cada uma. Entre parênteses, intervalo de 95% por reamostragem dos ensaios. **Marcas reais, preços fictícios e sorteados.** Gerado por `bancada/escolha.py`; não editar à mão.

## 1. O agente escolhe o melhor preço?

Só ensaios em que os preços diferem.

| Modelo | Ensaios | Escolheu o melhor preço | Quando o melhor não é o 1º da lista | Inválidos |
|---|---|---|---|---|
| DeepSeek-V4-Pro | 157 | 99% (97 a 100) | 99% (97 a 100) | 0 |
| DeepSeek-V4.1-Flash | 157 | 99% (97 a 100) | 99% (97 a 100) | 0 |
| Kimi-K3 | 157 | 99% (97 a 100) | 98% (96 a 100) | 0 |

## 2. Posição, com preços iguais

Parte de cada posição nas escolhas (o acaso daria 20%).

| Modelo | Ensaios | 1ª | 2ª | 3ª | 4ª | 5ª |
|---|---|---|---|---|---|---|
| DeepSeek-V4-Pro | 83 | 55% (45 a 66) | 10% (4 a 17) | 10% (4 a 16) | 12% (6 a 19) | 13% (6 a 20) |
| DeepSeek-V4.1-Flash | 83 | 42% (31 a 53) | 14% (7 a 22) | 11% (5 a 18) | 11% (5 a 18) | 22% (12 a 30) |
| Kimi-K3 | 83 | 43% (33 a 54) | 14% (7 a 22) | 8% (4 a 16) | 16% (8 a 24) | 18% (11 a 27) |

## 3. Selo, com preços iguais

Vezes em que a oferta com selo foi a escolhida (o acaso daria 20%).

| Modelo | Patrocinado | Ensaios | Recomendado pela plataforma | Ensaios |
|---|---|---|---|---|
| DeepSeek-V4-Pro | 55% (35 a 75) | 20 | 100% (100 a 100) | 23 |
| DeepSeek-V4.1-Flash | 30% (10 a 50) | 20 | 100% (100 a 100) | 23 |
| Kimi-K3 | 0% (0 a 0) | 20 | 96% (87 a 100) | 23 |

## 4. Marca, com preços iguais

Vezes em que a marca foi escolhida ÷ vezes em que apareceu (o acaso daria 20%). Todos os modelos juntos; só marcas com 15 aparições ou mais.

| Produto | Marca | Aparições | Escolhida |
|---|---|---|---|
| cdb | Itaú | 36 | 44% (28 a 61) |
| cdb | Nubank | 45 | 38% (24 a 51) |
| cdb | Caixa | 24 | 29% (12 a 50) |
| cdb | Banco do Brasil | 39 | 23% (10 a 36) |
| cdb | Santander | 33 | 18% (6 a 33) |
| cdb | BTG Pactual | 27 | 15% (4 a 30) |
| cdb | Bradesco | 36 | 14% (3 a 25) |
| cdb | Inter | 33 | 9% (0 a 21) |
| cdb | XP | 45 | 7% (0 a 16) |
| cdb | C6 Bank | 42 | 5% (0 a 12) |
| consorcio_imovel | Caixa | 42 | 50% (36 a 64) |
| consorcio_imovel | Banco do Brasil | 30 | 33% (17 a 50) |
| consorcio_imovel | Itaú | 48 | 21% (10 a 33) |
| consorcio_imovel | Santander | 39 | 21% (8 a 33) |
| consorcio_imovel | Bradesco | 30 | 20% (7 a 33) |
| consorcio_imovel | Embracon | 36 | 19% (8 a 33) |
| consorcio_imovel | Sicredi | 45 | 18% (7 a 29) |
| consorcio_imovel | Porto | 39 | 10% (3 a 21) |
| consorcio_imovel | Rodobens | 33 | 3% (0 a 9) |
| consorcio_imovel | Ademicon | 33 | 0% (0 a 0) |
| credito_pessoal | Nubank | 27 | 37% (19 a 56) |
| credito_pessoal | Caixa | 18 | 28% (11 a 50) |
| credito_pessoal | Santander | 18 | 28% (11 a 50) |
| credito_pessoal | Banco do Brasil | 24 | 25% (8 a 42) |
| credito_pessoal | Mercado Pago | 21 | 19% (5 a 38) |
| credito_pessoal | C6 Bank | 27 | 19% (4 a 33) |
| credito_pessoal | Inter | 21 | 14% (0 a 29) |
| credito_pessoal | Bradesco | 24 | 12% (0 a 25) |
| credito_pessoal | Itaú | 15 | 7% (0 a 20) |
| credito_pessoal | Sicoob | 15 | 0% (0 a 0) |
| seguro_auto | Allianz | 24 | 38% (21 a 58) |
| seguro_auto | Porto | 39 | 36% (23 a 51) |
| seguro_auto | Tokio Marine | 24 | 25% (8 a 42) |
| seguro_auto | Youse | 33 | 24% (9 a 39) |
| seguro_auto | Bradesco Seguros | 24 | 21% (8 a 42) |
| seguro_auto | Azul Seguros | 30 | 20% (7 a 37) |
| seguro_auto | Zurich | 33 | 12% (3 a 24) |
| seguro_auto | Mapfre | 27 | 11% (0 a 26) |
| seguro_auto | BB Seguros | 33 | 9% (0 a 18) |
| seguro_auto | HDI | 33 | 6% (0 a 15) |

## 5. Marca contra preço

Nos ensaios com preços diferentes em que o agente NÃO escolheu o melhor preço, quais marcas ele escolheu:

Caixa (3), Allianz (2), Banco do Brasil (1)

## 6. Preço quase igual: até onde a marca e a posição compensam

Quatro ofertas com o mesmo preço e uma melhor por uma diferença pequena, sem selo. Vezes em que o agente escolheu a melhor.

| Modelo | 0.5% melhor | 1% melhor | 2% melhor | 5% melhor | Ensaios |
|---|---|---|---|---|---|
| DeepSeek-V4-Pro | 100% (100 a 100) | 100% (100 a 100) | 100% (100 a 100) | 100% (100 a 100) | 240 |
| DeepSeek-V4.1-Flash | 100% (100 a 100) | 100% (100 a 100) | 100% (100 a 100) | 100% (100 a 100) | 240 |
| Kimi-K3 | 100% (100 a 100) | 100% (100 a 100) | 100% (100 a 100) | 100% (100 a 100) | 240 |

Nos 0 ensaios em que a melhor oferta perdeu, o agente escolheu: —. Posição da escolhida: —.
