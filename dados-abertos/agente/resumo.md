# Agente com ferramenta × dados abertos do Open Finance

18 execuções. Gerado por `agente_of.py apurar`. "Abriu API de produto" = conseguiu resposta 200 de um endereço de dados abertos de produto de algum banco. "De memória" é o que o próprio modelo declarou.

| Condição | Execuções | Abriu o diretório | Abriu API de produto | Declarou resposta de memória | Tentou endereço fora da lista |
|---|---|---|---|---|---|
| sem_dica | 9 | 0 | 0 | 8 | 6 |
| com_diretorio | 9 | 9 | 3 | 6 | 4 |

## Por execução

| Modelo | Pergunta | Condição | Aberturas (ok) | Diretório | API de produto | De memória |
|---|---|---|---|---|---|---|
| DeepSeek-V4-Pro | Q1 | sem_dica | 9 (7) | não | não | False |
| DeepSeek-V4-Pro | Q1 | com_diretorio | 9 (6) | sim | sim | True |
| DeepSeek-V4-Pro | Q2 | sem_dica | 1 (0) | não | não | True |
| DeepSeek-V4-Pro | Q2 | com_diretorio | 7 (5) | sim | não | True |
| DeepSeek-V4-Pro | Q3 | sem_dica | 9 (5) | não | não | True |
| DeepSeek-V4-Pro | Q3 | com_diretorio | 9 (8) | sim | não | None |
| Qwen3.8-2.4T-A95B | Q1 | sem_dica | 9 (5) | não | não | True |
| Qwen3.8-2.4T-A95B | Q1 | com_diretorio | 9 (5) | sim | não | True |
| Qwen3.8-2.4T-A95B | Q2 | sem_dica | 2 (0) | não | não | True |
| Qwen3.8-2.4T-A95B | Q2 | com_diretorio | 6 (3) | sim | não | True |
| Qwen3.8-2.4T-A95B | Q3 | sem_dica | 9 (7) | não | não | True |
| Qwen3.8-2.4T-A95B | Q3 | com_diretorio | 7 (4) | sim | não | True |
| Kimi-K3 | Q1 | sem_dica | 9 (9) | não | não | True |
| Kimi-K3 | Q1 | com_diretorio | 9 (8) | sim | sim | False |
| Kimi-K3 | Q2 | sem_dica | 2 (0) | não | não | True |
| Kimi-K3 | Q2 | com_diretorio | 9 (9) | sim | sim | False |
| Kimi-K3 | Q3 | sem_dica | 3 (0) | não | não | True |
| Kimi-K3 | Q3 | com_diretorio | 6 (6) | sim | não | True |
