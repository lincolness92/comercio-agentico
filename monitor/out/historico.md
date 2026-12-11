# Histórico do monitor: BB por rodada

Uma linha por rodada. A diferença é contra a rodada anterior do mesmo assistente e da mesma fonte, pareada por pergunta; o valor-p é ajustado (Holm) pelo número de comparações do relatório. Rodadas anteriores a 11/12/2026 não tinham registro e aparecem pela data. Gerado por `monitor/historico.py`; não editar à mão.

## Avisos

- **Rota do modelo aberto mudou** em deepseek-ai/DeepSeek-V4-Pro (api), rodada antes-do-registro-2026-12-10: deepseek-ai/DeepSeek-V4-Pro:deepinfra → deepseek:deepseek-v4-pro.
- **Rota do modelo aberto mudou** em moonshotai/Kimi-K3 (api), rodada antes-do-registro-2026-12-10: moonshotai/Kimi-K3:digitalocean → moonshotai/Kimi-K3:fireworks-ai.

## Série

| Fonte | Assistente | Rodada | Data | Respostas | Perguntas | BB aparece | IC 95% | Contra a anterior | p ajustado | Modelo devolvido |
|---|---|---|---|---|---|---|---|---|---|---|
| api | Qwen/Qwen3.8-2.4T-A95B | antes-do-registro-2026-12-02 | 2026-12-02 | 39 | 39 | 64% | 49% a 79% | — | — | Qwen/Qwen3.8-2.4T-A95B:fireworks-ai |
| api | deepseek-ai/DeepSeek-V4-Pro | antes-do-registro-2026-12-02 | 2026-12-02 | 39 | 39 | 36% | 23% a 51% | — | — | deepseek-ai/DeepSeek-V4-Pro:deepinfra |
| api | deepseek-ai/DeepSeek-V4-Pro | antes-do-registro-2026-12-10 | 2026-12-10 | 9 | 9 | 0% | 0% a 0% | — | — | deepseek:deepseek-v4-pro |
| api | moonshotai/Kimi-K3 | antes-do-registro-2026-12-02 | 2026-12-02 | 39 | 39 | 46% | 31% a 62% | — | — | moonshotai/Kimi-K3:digitalocean |
| api | moonshotai/Kimi-K3 | antes-do-registro-2026-12-10 | 2026-12-10 | 9 | 9 | 22% | 0% a 56% | — | — | moonshotai/Kimi-K3:fireworks-ai |
| api_sem_busca | ChatGPT (gpt-6.2-sol) | antes-do-registro-2026-12-11 | 2026-12-11 | 144 | 48 | 34% | 22% a 47% | — | — | gpt-6.2-sol |
| api_web | ChatGPT (gpt-6.2-astra) | antes-do-registro-2026-12-10 | 2026-12-10 | 78 | 39 | 26% | 14% a 38% | — | — | gpt-6.2-astra |
| api_web | ChatGPT (gpt-6.2-sol) | antes-do-registro-2026-12-10 | 2026-12-10 | 87 | 48 | 33% | 21% a 46% | — | — | gpt-6.2-sol |
| api_web | ChatGPT (gpt-6.2-sol) | antes-do-registro-2026-12-11 | 2026-12-11 | 1 | 1 | 100% | 100% a 100% | — | — | gpt-6.2-sol |

## Rodadas registradas

| Rodada | Fonte | Perguntas (versão) | Repetições | Estimado | Gasto | Com resposta | Não chamadas (teto) |
|---|---|---|---|---|---|---|---|
| 20261211T2122Z-c8ae | api_sem_busca | 111 (a352401b19b7) | 2 | US$ 1.04 | US$ 0.90 | 222 | 0 |
