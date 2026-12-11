# Pagamentos agênticos com Pix e cartão (ficha F01 do estudo Radar Febraban × mundo)

> **Nota de 11/12/2026.** Entraram fontes novas: a leitura de artigos ([documento 14](14-plano-de-tecnicas.md)) e as medições dos documentos [15](15-primeiros-resultados-das-tecnicas.md) e [16](16-estrutura-do-monitor-e-segunda-leva.md). O que muda aqui: A ficha dizia que o AP2 aceita transferência instantânea; na especificação lida, os trilhos de hoje são cartão, e Pix aparece só como roteiro (corrigido). Nenhum dos protocolos cobre cotação, cadastro, adequação ou contrato.

Trecho de um estudo maior, de 28/11/2026.

### F01. Pagamentos agênticos com Pix e cartão

```yaml
lacunas: [L06]
problema: "Agentes de IA começam a comprar e pagar pelo cliente. O banco que não for 'descobrível' e autorizável por agentes perde o checkout e o dado da compra."
tecnica: "Mandatos assinados (intenção e carrinho) com credencial verificável, limites delegados por agente, token de pagamento por agente e trilha auditável (AP2/A2A, MCP)."
evidencia:
  - fonte: "Ant Group (Alipay, MYbank) — Business Wire – Alipay AI Payment exceeds 120 million transactions in one week"
    ano: 2026
    resultado_reportado: "O AI Pay do Alipay (pagamento por agentes de IA via voz/apps) processou mais de 120 milhões de transações em uma semana (5–11/fev/2026) e passou de 100 milhões de usuários."
    dado_usado: "transações do Alipay"
    link: https://www.businesswire.com/news/home/20260213770962/en/Alipay-AI-Payment-Exceeds-120-Million-Transactions-in-One-Week-as-Agentic-Commerce-Accelerates-in-China
  - fonte: "Ant Group (Alipay, MYbank) — The Standard (HK) – Ant Group 2025 R&D"
    ano: 2026
    resultado_reportado: "Até maio/2026 foram concluídos 300 milhões de pagamentos feitos por agentes de IA no Alipay, que tem ~1 bilhão de usuários."
    dado_usado: "transações do Alipay"
    link: https://www.thestandard.com.hk/finance/article/334961/Ant-Group-logs-record-35-billion-yuan-in-RD-in-2025-over-10-percent-of-revenue
  - fonte: "Nubank (Nu Holdings) — Mobile Time – Pix com IA do Nubank chega a 10 milhões"
    ano: 2026
    resultado_reportado: "No 1T26, 10 milhões de clientes ativos mensais usavam Pix com IA e 15 milhões usavam funcionalidades do 'AI Private Banker'; produtividade de engenharia subiu 50% a/a e consumo de tokens cresceu 10x desde jan/2026."
    dado_usado: "base de clientes Nubank"
    link: https://www.mobiletime.com.br/noticias/14/05/2026/pix-ia-nubank-10-mi/
  - fonte: "Google Cloud — AP2"
    ano: 2025
    resultado_reportado: "Protocolo aberto; o anúncio fala em 60+ organizações (autodeclarado). Na especificação lida em 11/12/2026 os trilhos de hoje são cartão; Pix e UPI aparecem só como roteiro. Repositório sem commits desde abril de 2026."
    dado_usado: "especificação"
    link: https://cloud.google.com/blog/products/ai-machine-learning/announcing-agents-to-payments-ap2-protocol
    link_do_codigo: https://github.com/google-agentic-commerce/AP2
aplicacao_aqui: "Piloto de Pix e cartão iniciados por agente para clientes PF e PJ, com limite por agente, revogação no app e contestação própria para pagamento delegado."
premissa: "Clientes usam pagamento delegado a agente com taxa de fraude e contestação não maior que a do Pix comum (razão ≤ 1,0) e conversão maior que o fluxo manual."
como_medir_aqui: "Teste A/B em público restrito: conversão, ticket, fraude por mil transações, contestações e tempo de resolução, 90 dias."
retorno: "→ proposta a abrir (prop-AAAA-NN)"
```
