Fonte da página de coleta compartilhada (artifact "Monitor de recomendação por IA").

- `monitor_tpl.html`: cabeçalho e estilo; `monitor_body.html`: marcação e script.
- A página final é `monitor_tpl.html` até `</style>` + `monitor_body.html`, com `__DATA__` trocado pelo JSON de
  pedidos, grupos e linha de base da API (ver o trecho de montagem no histórico do monitor; saída em `../coleta.html`).
- Banco da página: `respostas/<pessoa>` (resumo), `respostas/<pessoa>/textos/<assistente>` (texto), `perguntas/<pessoa>`
  (perguntas adicionadas). Importar com `monitor.py importar-db <pasta>`.
