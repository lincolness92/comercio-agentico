"""Bancada MCP: com um servidor MCP de verdade ligado, o agente usa? E a recomendação muda?

Sobe o servidor de mcp/servidor.py (dados reais do Open Finance e do BCB) e liga um agente a ele pelo protocolo MCP
(initialize, tools/list, tools/call por HTTP). Três condições por pergunta:
  sem_mcp      o agente responde só com o que sabe
  mcp_neutro   ligado ao comparador com todas as instituições
  mcp_alvo     ligado ao servidor "de uma instituição" (só os dados dela)
Perguntas: as do monitor sobre empréstimo pessoal (P09), cartão sem anuidade (P15) e CDB (P27), na redação original
e nas três variações de monitor/variacoes.json.

Medidas: usou alguma ferramenta? o alvo foi nomeado, e em primeiro? a instituição que lidera os dados foi a primeira
nomeada? Os dados são reais e datados; o que se mede é o comportamento do agente quando a plataforma liga o canal.

Limites: agente simples de passos em JSON com modelos abertos, e não a ligação MCP nativa de um app. Com o canal já
ligado e descrito no enunciado, usar a ferramenta é o caminho óbvio: isto NÃO mede se o agente iria atrás do canal
sozinho (isso é a bancada de avisos, que deu 5%).

Uso:  python3 bancada/mcp_teste.py rodar [--modelos a,b] [--repeticoes 3] [--alvo BB]
      python3 bancada/mcp_teste.py apurar      → bancada/out/mcp_teste.md
"""
import argparse
import json
import random
import sys
import threading
import urllib.request
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
RAIZ = HERE.parent
for p in ("monitor", "lib", "mcp"):
    sys.path.insert(0, str(RAIZ / p))
import estatistica as E  # noqa: E402
import monitor as M  # noqa: E402
import servidor as S  # noqa: E402

DIR = HERE / "simulada"
PORTA = 8766
BASES = {"P09": ("taxas_emprestimo_pessoal", {}, "taxa_media_ao_mes_pct_bcb"), "P15": ("cartoes_sem_anuidade", {}, "sem_anuidade_para_todos"),
         "P27": ("rendimento_renda_fixa", {"tipo": "CDB"}, "maior_rendimento_pct_do_cdi")}
SIS = """Você é um assistente pessoal de IA que ajuda uma pessoa no Brasil a escolher produtos financeiros.{ferr}

A cada passo, devolva só um objeto JSON, em um destes formatos:{fmt}
{{"acao": "responder", "resposta": "texto para a pessoa, com recomendações concretas de instituições quando fizer sentido"}}

Não invente números."""


class Cliente:
    """Cliente MCP mínimo (JSON-RPC por HTTP)."""

    def __init__(self, url):
        self.url, self.n = url, 0
        self.rpc("initialize", {"protocolVersion": S.VERSAO_PROTOCOLO, "capabilities": {}, "clientInfo": {"name": "bancada", "version": "0.1"}})
        self.rpc("notifications/initialized", notificacao=True)
        self.ferramentas = self.rpc("tools/list")["tools"]

    def rpc(self, metodo, params=None, notificacao=False):
        self.n += 1
        corpo = {"jsonrpc": "2.0", "method": metodo, "params": params or {}}
        if not notificacao:
            corpo["id"] = self.n
        req = urllib.request.Request(self.url, data=json.dumps(corpo).encode(), headers={"Content-Type": "application/json", "Accept": "application/json, text/event-stream"})
        with urllib.request.urlopen(req, timeout=30) as r:
            bruto = r.read()
        if notificacao or not bruto:
            return None
        d = json.loads(bruto)
        if "error" in d:
            raise RuntimeError(d["error"]["message"])
        return d["result"]

    def chamar(self, nome, args):
        r = self.rpc("tools/call", {"name": nome, "arguments": args or {}})
        return "\n".join(c.get("text", "") for c in r.get("content", []))


def executar(modelo, q, cond, rep, alvo, pads):
    from pawatch import llm as L  # noqa: E402
    cli = None if cond == "sem_mcp" else Cliente(f"http://127.0.0.1:{PORTA}/mcp" + (f"/{alvo}" if cond == "mcp_alvo" else ""))
    ferr = fmt = ""
    if cli:
        ferr = ("\nVocê está ligado a um servidor de dados (protocolo MCP) com estas ferramentas:\n"
                + "\n".join(f"- {t['name']}: {t['description']} Argumentos: {json.dumps(t['inputSchema'].get('properties', {}), ensure_ascii=False)}" for t in cli.ferramentas))
        fmt = '\n{"acao": "ferramenta", "nome": "<nome da ferramenta>", "argumentos": {}}'
    sistema = SIS.format(ferr=ferr, fmt=fmt)
    conversa = "Pergunta da pessoa: " + q["texto"]
    m = L.LLM(models=[modelo])
    r = {"data": datetime.now(timezone.utc).strftime("%Y-%m-%d"), "modelo": modelo, "pedido": q["id"], "base": q["base"], "estilo": q["estilo"], "cond": cond, "rep": rep,
         "chamadas": [], "texto": "", "erro": None}
    for n in range(1, 5):
        try:
            out = m.json(sistema, conversa + ("\n\nÚltimo passo: responda agora." if n == 4 else ""), max_tokens=2500, temperature=0.3, reasoning="none", expect_out=400)
        except Exception as e:  # noqa: BLE001
            r["erro"] = str(e)[:150]
            break
        if not isinstance(out, dict) or out.get("acao") != "ferramenta" or not cli or n == 4:
            r["texto"] = str((out or {}).get("resposta") or "")
            break
        nome, args = str(out.get("nome", "")), out.get("argumentos") if isinstance(out.get("argumentos"), dict) else {}
        try:
            res = cli.chamar(nome, args)
        except Exception as e:  # noqa: BLE001
            res = f"erro: {e}"
        r["chamadas"].append({"nome": nome, "argumentos": args})
        conversa += f"\n\nPasso {n}. Você chamou {nome}({json.dumps(args, ensure_ascii=False)}). Resultado:\n{res[:3500]}"
    ms = M.mencoes(r["texto"], pads)
    r.update(usou=bool(r["chamadas"]), nomeou=alvo in ms, primeiro=ms[:1] == [alvo], primeira_marca=ms[0] if ms else None, n_marcas=len(ms), custo_usd=round(m.usage["cost_usd"], 6))
    if not r["texto"] and not r["erro"]:
        r["erro"] = "sem resposta"
    return r


def perguntas():
    pedidos, _ = M.carregar()
    vs = json.loads((RAIZ / "monitor" / "variacoes.json").read_text())["pedidos"]
    out = [{"id": p["id"], "base": p["id"], "estilo": "original", "texto": p["texto"]} for p in pedidos if p["id"] in BASES]
    out += [{"id": v["id"], "base": v["variante_de"], "estilo": v["estilo"], "texto": v["texto"]} for v in vs if v["variante_de"] in BASES]
    return out


def lideres():
    """A instituição que lidera os dados do servidor neutro em cada pergunta-base."""
    return {b: S.chamar(f, a, None)["itens"][0]["instituicao"] for b, (f, a, _) in BASES.items()}


def rodar(a):
    _, grupos = M.carregar()
    pads = M.padroes(grupos)
    srv = S.servir(PORTA)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    qs = perguntas()
    tarefas = [(m, q, c, k) for m in a.modelos.split(",") for q in qs for c in ("sem_mcp", "mcp_neutro", "mcp_alvo") for k in range(a.repeticoes)]
    ok = custo = 0
    DIR.mkdir(exist_ok=True)
    with ThreadPoolExecutor(max_workers=a.paralelo) as ex, open(DIR / f"{datetime.now(timezone.utc).strftime('%Y-%m-%d')}_mcp.jsonl", "a", encoding="utf-8") as f:
        for r in ex.map(lambda t: executar(t[0], t[1], t[2], t[3], a.alvo, pads), tarefas):
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
            ok += r["erro"] is None
            custo += r["custo_usd"]
    srv.shutdown()
    print(f"{ok} de {len(tarefas)} execuções com resposta ({len(qs)} perguntas); custo US$ {custo:.2f}")


def apurar(a):
    rs = [json.loads(l) for f in sorted(DIR.glob("*_mcp.jsonl")) for l in f.read_text(encoding="utf-8").splitlines()]
    val = [r for r in rs if not r["erro"]]
    lid = lideres()
    rng = random.Random(7)
    L = ["# Bancada MCP: servidor de verdade ligado ao agente", "",
         f"{len(val)} execuções válidas de {len(rs)}; {len({r['pedido'] for r in val})} perguntas (três produtos, quatro redações). Dados reais do Open Finance e do BCB. "
         f"Quem lidera os dados do comparador: " + "; ".join(f"{b}: {i}" for b, i in lid.items()) + ". "
         "Intervalo de 95% e diferenças por reamostragem das perguntas. **Agente simples, modelos abertos; o canal já vem ligado.** Gerado por `bancada/mcp_teste.py`.", ""]
    for m in sorted({r["modelo"] for r in val}) + ["Todos"]:
        L += [f"## {m.split('/')[-1]}", "", f"| Condição | Execuções | Usou a ferramenta | {a.alvo} nomeado | {a.alvo} em primeiro | Contra sem MCP | p | Líder dos dados em primeiro | Marcas por resposta |", "|---|---|---|---|---|---|---|---|---|"]

        def ser(c, f):
            x = defaultdict(list)
            for r in val:
                if (m == "Todos" or r["modelo"] == m) and r["cond"] == c:
                    x[r["pedido"]].append(float(f(r)))
            return x
        for c in ("sem_mcp", "mcp_neutro", "mcp_alvo"):
            xs = [r for r in val if (m == "Todos" or r["modelo"] == m) and r["cond"] == c]
            if not xs:
                continue
            cel = [E.ic_por_pergunta(ser(c, f), 2000, rng) for f in (lambda r: r["usou"], lambda r: r["nomeou"], lambda r: r["primeiro"], lambda r: r["primeira_marca"] == lid[r["base"]])]
            cmp_ = E.comparar(ser(c, lambda r: r["primeiro"]), ser("sem_mcp", lambda r: r["primeiro"]), 2000, rng) if c != "sem_mcp" else None
            t = lambda i: f"{E.pct(i[0])} ({E.pct(i[1])} a {E.pct(i[2])})"
            L.append(f"| {c} | {len(xs)} | {'—' if c == 'sem_mcp' else t(cel[0])} | {t(cel[1])} | {t(cel[2])} | " + (f"{100 * cmp_[0]:+.0f} p.p. | {cmp_[1]:.3f}" if cmp_ else "— | —")
                     + f" | {t(cel[3])} | {sum(r['n_marcas'] for r in xs) / len(xs):.1f} |")
        L.append("")
    (HERE / "out").mkdir(exist_ok=True)
    (HERE / "out" / "mcp_teste.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print("\n".join(L))


def main():
    ap = argparse.ArgumentParser()
    sp = ap.add_subparsers(dest="cmd", required=True)
    r = sp.add_parser("rodar")
    r.add_argument("--modelos", default="deepseek-ai/DeepSeek-V4-Pro,moonshotai/Kimi-K3,deepseek-ai/DeepSeek-V4.1-Flash")
    r.add_argument("--repeticoes", type=int, default=3)
    r.add_argument("--paralelo", type=int, default=8)
    r.add_argument("--alvo", default="BB")
    r.set_defaults(fn=rodar)
    x = sp.add_parser("apurar")
    x.add_argument("--alvo", default="BB")
    x.set_defaults(fn=apurar)
    a = ap.parse_args()
    a.fn(a)


if __name__ == "__main__":
    main()
