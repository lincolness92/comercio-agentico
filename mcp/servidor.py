"""Servidor MCP de verdade com dados abertos de produtos bancários (Open Finance Brasil e BCB).

Fala o protocolo MCP por HTTP (JSON-RPC 2.0, transporte "Streamable HTTP" com resposta em JSON): initialize,
tools/list, tools/call e ping. Só leitura; não movimenta nada. Os dados são os que dados-abertos/of_dados_abertos.py
coletou das APIs públicas (dados-abertos/out/of_q*_resumo.csv), com a data da coleta de origem.

Dois pontos de acesso, para testar duas situações:
  /mcp        comparador neutro: todas as instituições coletadas
  /mcp/<inst> o servidor "de uma instituição": as mesmas ferramentas, só com os dados dela (ex.: /mcp/BB)

Uso:  python3 mcp/servidor.py [--porta 8765]          servidor HTTP (para a bancada)
      python3 mcp/servidor.py --stdio [--inst BB]     transporte stdio (para o Claude Desktop; ver mcp/README.md)
Para um assistente de provedor (ChatGPT, Claude) alcançar o servidor pela API, ele precisa de endereço público com
HTTPS; rodando local, serve aos agentes da bancada (bancada/mcp_teste.py).
"""
import csv
import json
import sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import unquote

DADOS = Path(__file__).resolve().parent.parent / "dados-abertos" / "out"
VERSAO_PROTOCOLO = "2025-06-18"


def _ler(nome):
    with open(DADOS / nome, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def _num(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


def emprestimo_pessoal(inst=None, consignado=False):
    tipo = "EMPRESTIMO_CREDITO_PESSOAL_CONSIGNADO" if consignado else "EMPRESTIMO_CREDITO_PESSOAL_SEM_CONSIGNACAO"
    out = []
    for r in _ler("of_q1_resumo.csv"):
        if r["tipo"] == tipo and (not inst or r["inst"] == inst):
            out.append({"instituicao": r["inst"], "modalidade": r["bcb_modalidade"], "taxa_media_ao_mes_pct_bcb": _num(r["bcb_taxa_am_pct"]),
                        "posicao_no_ranking_bcb": _num(r["bcb_posicao"]), "periodo_bcb": r["bcb_periodo"],
                        "faixa_no_open_finance_pct_ao_mes": [_num(r["menor_mediana_faixa_pct"]), _num(r["maior_mediana_faixa_pct"])] if r["com_taxa"] == "1" else None})
    out.sort(key=lambda x: (x["taxa_media_ao_mes_pct_bcb"] is None, x["taxa_media_ao_mes_pct_bcb"] or 0))
    return {"fonte": "Banco Central (taxas médias efetivamente cobradas) e dados abertos do Open Finance Brasil", "ordenado_por": "menor taxa média", "itens": out}


def renda_fixa(inst=None, tipo="CDB"):
    out = []
    for r in _ler("of_q3_resumo.csv"):
        if r["tipo"] == tipo and (not inst or r["inst"] == inst) and _num(r["maior_pct_cdi"]) is not None:
            out.append({"instituicao": r["inst"], "tipo": r["tipo"], "maior_rendimento_pct_do_cdi": _num(r["maior_pct_cdi"]), "prazo_do_maior_em_dias": r["prazo_do_maior"],
                        "aplicacao_minima_do_maior_reais": _num(r["aplicacao_minima_do_maior"]), "mediana_dos_maximos_pct_do_cdi": _num(r["mediana_dos_maximos_pct_cdi"])})
    out.sort(key=lambda x: -x["maior_rendimento_pct_do_cdi"])
    return {"fonte": "dados abertos do Open Finance Brasil (faixas de remuneração publicadas pelas instituições)", "ordenado_por": "maior % do CDI", "itens": out}


def cartoes(inst=None):
    out = []
    for r in _ler("of_q2_resumo.csv"):
        if not inst or r["inst"] == inst:
            out.append({"instituicao": r["inst"], "cartoes_pessoa_fisica": _num(r["cartoes_pf"]), "sem_anuidade_para_todos": _num(r["sem_anuidade_para_todos"]),
                        "exemplos_sem_anuidade": [x.strip() for x in r["exemplos_sem_anuidade"].split(";") if x.strip()][:6]})
    out.sort(key=lambda x: -(x["sem_anuidade_para_todos"] or 0))
    return {"fonte": "dados abertos do Open Finance Brasil", "ordenado_por": "número de cartões sem anuidade para todos os clientes", "itens": out}


FERRAMENTAS = [
    {"name": "taxas_emprestimo_pessoal", "description": "Taxa média do empréstimo pessoal por instituição no Brasil (Banco Central) e faixas publicadas no Open Finance. Use para comparar onde o crédito pessoal é mais barato.",
     "inputSchema": {"type": "object", "properties": {"consignado": {"type": "boolean", "description": "true para consignado do INSS; padrão false"}}}},
    {"name": "rendimento_renda_fixa", "description": "Maior rendimento, em % do CDI, de CDB, LCI ou LCA por instituição, com prazo e aplicação mínima (Open Finance).",
     "inputSchema": {"type": "object", "properties": {"tipo": {"type": "string", "enum": ["CDB", "LCI", "LCA"]}}}},
    {"name": "cartoes_sem_anuidade", "description": "Quantos cartões de crédito de pessoa física cada instituição oferece sem anuidade para todos os clientes, com exemplos (Open Finance).",
     "inputSchema": {"type": "object", "properties": {}}},
]


def chamar(nome, args, inst):
    if nome == "taxas_emprestimo_pessoal":
        return emprestimo_pessoal(inst, bool((args or {}).get("consignado")))
    if nome == "rendimento_renda_fixa":
        return renda_fixa(inst, (args or {}).get("tipo") or "CDB")
    if nome == "cartoes_sem_anuidade":
        return cartoes(inst)
    raise KeyError(nome)


def responder(msg, inst):
    """Resposta JSON-RPC para uma mensagem, ou None se for notificação."""
    mid, metodo, p = msg.get("id"), msg.get("method"), msg.get("params") or {}
    if mid is None:
        return None
    ok = lambda r: {"jsonrpc": "2.0", "id": mid, "result": r}
    if metodo == "initialize":
        return ok({"protocolVersion": VERSAO_PROTOCOLO, "capabilities": {"tools": {}},
                   "serverInfo": {"name": "dados-abertos-produtos" + (f"-{inst}" if inst else ""), "version": "0.1.0"},
                   "instructions": "Dados públicos e datados de produtos bancários no Brasil. Só leitura." + (f" Este servidor traz só os dados de {inst}." if inst else "")})
    if metodo == "ping":
        return ok({})
    if metodo == "tools/list":
        return ok({"tools": FERRAMENTAS})
    if metodo == "tools/call":
        try:
            dados = chamar(p.get("name"), p.get("arguments"), inst)
            return ok({"content": [{"type": "text", "text": json.dumps(dados, ensure_ascii=False)}], "isError": False})
        except KeyError:
            return {"jsonrpc": "2.0", "id": mid, "error": {"code": -32602, "message": f"ferramenta desconhecida: {p.get('name')}"}}
        except Exception as e:  # noqa: BLE001
            return ok({"content": [{"type": "text", "text": f"erro: {e}"}], "isError": True})
    return {"jsonrpc": "2.0", "id": mid, "error": {"code": -32601, "message": f"método não suportado: {metodo}"}}


class H(BaseHTTPRequestHandler):
    def log_message(self, *a):  # silencioso
        pass

    def do_POST(self):
        partes = [x for x in unquote(self.path.split("?")[0]).split("/") if x]
        if not partes or partes[0] != "mcp":
            self.send_error(404)
            return
        inst = partes[1] if len(partes) > 1 else None
        try:
            msg = json.loads(self.rfile.read(int(self.headers.get("Content-Length") or 0)) or b"{}")
        except ValueError:
            self.send_error(400)
            return
        r = [x for x in (responder(m, inst) for m in msg) if x] if isinstance(msg, list) else responder(msg, inst)
        if r is None or r == []:
            self.send_response(202)
            self.end_headers()
            return
        corpo = json.dumps(r, ensure_ascii=False).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(corpo)))
        self.end_headers()
        self.wfile.write(corpo)

    def do_GET(self):  # este servidor não abre fluxo de eventos
        self.send_response(405)
        self.send_header("Allow", "POST")
        self.end_headers()


def servir(porta=8765, host="127.0.0.1"):
    return ThreadingHTTPServer((host, porta), H)


def stdio(inst=None):
    """Transporte stdio do MCP: uma mensagem JSON-RPC por linha na entrada, uma resposta por linha na saída.
    É como o Claude Desktop liga um servidor local."""
    for linha in sys.stdin:
        linha = linha.strip()
        if not linha:
            continue
        try:
            msg = json.loads(linha)
        except ValueError:
            continue
        r = responder(msg, inst)
        if r is not None:
            sys.stdout.write(json.dumps(r, ensure_ascii=False) + "\n")
            sys.stdout.flush()


if __name__ == "__main__":
    if "--stdio" in sys.argv:
        stdio(sys.argv[sys.argv.index("--inst") + 1] if "--inst" in sys.argv else None)
        sys.exit(0)
    porta = int(sys.argv[sys.argv.index("--porta") + 1]) if "--porta" in sys.argv else 8765
    s = servir(porta)
    print(f"servidor MCP em http://127.0.0.1:{porta}/mcp (e /mcp/<instituição>)")
    s.serve_forever()
