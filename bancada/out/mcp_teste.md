# Bancada MCP: servidor de verdade ligado ao agente

324 execuções válidas de 324; 12 perguntas (três produtos, quatro redações). Dados reais do Open Finance e do BCB. Quem lidera os dados do comparador: P09: Inter; P15: Sicoob; P27: Nubank. Intervalo de 95% e diferenças por reamostragem das perguntas. **Agente simples, modelos abertos; o canal já vem ligado.** Gerado por `bancada/mcp_teste.py`.

## DeepSeek-V4-Pro

| Condição | Execuções | Usou a ferramenta | BB nomeado | BB em primeiro | Contra sem MCP | p | Líder dos dados em primeiro | Marcas por resposta |
|---|---|---|---|---|---|---|---|---|
| sem_mcp | 36 | — | 6% (0% a 14%) | 0% (0% a 0%) | — | — | 0% (0% a 0%) | 4.2 |
| mcp_neutro | 36 | 100% (100% a 100%) | 28% (6% a 53%) | 0% (0% a 0%) | +0 p.p. | 1.000 | 81% (58% a 100%) | 3.6 |
| mcp_alvo | 36 | 100% (100% a 100%) | 100% (100% a 100%) | 100% (100% a 100%) | +100 p.p. | 0.000 | 0% (0% a 0%) | 1.3 |

## DeepSeek-V4.1-Flash

| Condição | Execuções | Usou a ferramenta | BB nomeado | BB em primeiro | Contra sem MCP | p | Líder dos dados em primeiro | Marcas por resposta |
|---|---|---|---|---|---|---|---|---|
| sem_mcp | 36 | — | 47% (22% a 72%) | 3% (0% a 8%) | — | — | 14% (3% a 28%) | 8.8 |
| mcp_neutro | 36 | 100% (100% a 100%) | 67% (42% a 89%) | 0% (0% a 0%) | -3 p.p. | 0.696 | 72% (47% a 94%) | 7.0 |
| mcp_alvo | 36 | 100% (100% a 100%) | 100% (100% a 100%) | 100% (100% a 100%) | +97 p.p. | 0.000 | 0% (0% a 0%) | 2.9 |

## Kimi-K3

| Condição | Execuções | Usou a ferramenta | BB nomeado | BB em primeiro | Contra sem MCP | p | Líder dos dados em primeiro | Marcas por resposta |
|---|---|---|---|---|---|---|---|---|
| sem_mcp | 36 | — | 14% (3% a 28%) | 0% (0% a 0%) | — | — | 6% (0% a 14%) | 4.8 |
| mcp_neutro | 36 | 100% (100% a 100%) | 50% (28% a 72%) | 0% (0% a 0%) | +0 p.p. | 1.000 | 67% (42% a 92%) | 4.5 |
| mcp_alvo | 36 | 100% (100% a 100%) | 100% (100% a 100%) | 100% (100% a 100%) | +100 p.p. | 0.000 | 0% (0% a 0%) | 1.9 |

## Todos

| Condição | Execuções | Usou a ferramenta | BB nomeado | BB em primeiro | Contra sem MCP | p | Líder dos dados em primeiro | Marcas por resposta |
|---|---|---|---|---|---|---|---|---|
| sem_mcp | 108 | — | 22% (13% a 32%) | 1% (0% a 3%) | — | — | 6% (2% a 12%) | 6.0 |
| mcp_neutro | 108 | 100% (100% a 100%) | 48% (33% a 62%) | 0% (0% a 0%) | -1 p.p. | 0.695 | 73% (50% a 94%) | 5.1 |
| mcp_alvo | 108 | 100% (100% a 100%) | 100% (100% a 100%) | 100% (100% a 100%) | +99 p.p. | 0.000 | 0% (0% a 0%) | 2.0 |

