# Servidor MCP de dados abertos de produtos bancários

Servidor MCP de verdade, só de leitura, com dados reais e datados do Open Finance Brasil e do Banco Central (os que `dados-abertos/of_dados_abertos.py` coletou). Três ferramentas: `taxas_emprestimo_pessoal`, `rendimento_renda_fixa` e `cartoes_sem_anuidade`.

Dois modos de dados:
- **comparador neutro**: todas as instituições coletadas;
- **servidor de uma instituição** (`--inst BB`, ou `/mcp/BB` no HTTP): as mesmas ferramentas, só com os dados dela.

## Ligar ao app do Claude no computador (teste manual, no app de verdade)

O Claude Desktop aceita servidores MCP locais. É recurso oficial do app, e você usa o app à mão, como qualquer usuário.

1. Tenha este repositório e o Python 3 no computador.
2. No Claude Desktop: Ajustes → Desenvolvedor → Editar configuração. Isso abre o arquivo `claude_desktop_config.json` (no Mac fica em `~/Library/Application Support/Claude/`).
3. Acrescente um dos dois servidores (troque o caminho pelo do seu computador). Para comparar as duas situações, ligue um de cada vez:

```json
{
  "mcpServers": {
    "comparador-de-produtos": {
      "command": "python3",
      "args": ["/CAMINHO/comercio-agentico/mcp/servidor.py", "--stdio"]
    }
  }
}
```

```json
{
  "mcpServers": {
    "produtos-do-banco": {
      "command": "python3",
      "args": ["/CAMINHO/comercio-agentico/mcp/servidor.py", "--stdio", "--inst", "BB"]
    }
  }
}
```

4. Feche e abra o app. As ferramentas aparecem no menu de ferramentas da conversa.
5. Faça as perguntas do roteiro (`monitor/out/painel_roteiro.md`: P09, P15 e P27 são as que o servidor cobre) em três situações: sem servidor, com o comparador e com o servidor do banco. Anote se o Claude usou a ferramenta, quem ele recomendou em primeiro e cole a resposta na página de coleta.

Não conferimos estes passos num Claude Desktop real: a estrutura do arquivo é a documentada pela Anthropic, e o transporte stdio foi testado aqui pela linha de comando. Se o menu tiver outro nome na sua versão, procure por "MCP" ou "conectores locais".

## Ligar ao ChatGPT ou à API

O ChatGPT e as APIs da OpenAI e da Anthropic aceitam servidores MCP remotos, que precisam de endereço público com HTTPS. `python3 mcp/servidor.py --porta 8765` sobe o servidor HTTP local; expor esse endereço (túnel ou hospedagem) é decisão do dono da infraestrutura. Os dados são públicos e o servidor não grava nada.

## Bancada

`python3 bancada/mcp_teste.py rodar` sobe o servidor e liga um agente de modelo aberto a ele; resultados em `docs/17`, seção 3.4.
