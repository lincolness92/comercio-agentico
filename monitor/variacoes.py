"""Variações de redação da mesma pergunta (técnica M7 de docs/14-plano-de-tecnicas.md).

O jeito de pedir muda a resposta? Para cada pergunta genérica de pedidos.json, um modelo aberto reescreve o mesmo
pedido em três estilos, sem mudar produto, valor, prazo nem público:
  curta       como quem digita numa busca: poucas palavras, sem contexto.
  delegacao   como quem manda o assistente resolver: "escolha e me diga onde contratar".
  conversa    como quem conversa: conta a situação em duas ou três frases e pede opinião.
As variações ficam em monitor/variacoes.json (revisáveis à mão) e NÃO entram nas rodadas normais. Para rodá-las:
  python3 monitor/variacoes.py gerar
  python3 monitor/monitor.py coletar --variacoes --sem-busca --repeticoes 2
  python3 monitor/variacoes.py apurar        → monitor/out/variacoes.md
A apuração compara cada estilo com a redação original, pareando pela pergunta de origem.
"""
import argparse
import json
import random
import sys
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "lib"))
ARQ = HERE / "variacoes.json"
ESTILOS = {"curta": "como quem digita numa busca: no máximo 10 palavras, sem contexto pessoal, mantendo produto e valor se houver",
           "delegacao": "como quem delega a tarefa ao assistente: peça que ele escolha a melhor opção e diga onde contratar, no imperativo",
           "conversa": "como quem conversa: conte a situação em duas ou três frases, em primeira pessoa, e peça uma opinião"}
SYSTEM = ("Você reescreve pedidos de consumidores brasileiros a um assistente de IA. Mantenha exatamente o mesmo produto, valores, prazos "
          "e público do pedido original. NÃO cite nome de banco, seguradora, fintech ou marca. Português do Brasil, natural. "
          "Devolva só JSON com as chaves pedidas.")


def cmd_gerar(a):
    from pawatch import llm as L  # noqa: E402
    import monitor as M  # noqa: E402
    pedidos, grupos = M.carregar()
    pads = M.padroes(grupos)
    base = [p for p in pedidos if p.get("tipo", "generico") == "generico"]

    def um(p):
        c = L.LLM(models=[a.modelo])
        user = ("Pedido original:\n" + p["texto"] + "\n\nReescreva em três estilos:\n"
                + "\n".join(f"- \"{k}\": {v}" for k, v in ESTILOS.items()) + "\n\nJSON: {\"curta\": \"...\", \"delegacao\": \"...\", \"conversa\": \"...\"}")
        try:
            out = c.json(SYSTEM, user, max_tokens=900, temperature=0.4, reasoning="none", expect_out=250)
        except Exception as e:  # noqa: BLE001
            out = {"erro": str(e)[:100]}
        return p, out if isinstance(out, dict) else {}
    vs, fora = [], []
    with ThreadPoolExecutor(max_workers=6) as ex:
        for p, out in ex.map(um, base):
            for k in ESTILOS:
                t = (out.get(k) or "").strip()
                if len(t) < 12 or M.mencoes(t, pads):  # variação vazia ou que cita marca não entra
                    fora.append(f"{p['id']}.{k}")
                    continue
                vs.append({"id": f"{p['id']}.{k}", "variante_de": p["id"], "estilo": k, "produto": p.get("produto"),
                           "publico": p.get("publico"), "tipo": "variacao", "texto": t})
    ARQ.write_text(json.dumps({"regra": "Gerado por monitor/variacoes.py gerar; revise à mão. Não entra nas rodadas normais.",
                               "modelo": a.modelo, "pedidos": vs}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"{len(vs)} variações de {len(base)} perguntas em {ARQ.name}; descartadas: {fora or 'nenhuma'}")


def cmd_apurar(a):
    import estatistica as E  # noqa: E402
    import monitor as M  # noqa: E402
    pedidos, grupos = M.carregar()
    pads = M.padroes(grupos)
    vs = {v["id"]: v for v in json.loads(ARQ.read_text())["pedidos"]}
    rng = random.Random(7)
    L = ["# Variações de redação", "",
         "Cada estilo contra a redação original da mesma pergunta, mesmo assistente e mesma fonte. Diferença pareada pela "
         "pergunta de origem; valor-p ajustado (Holm). Gerado por `monitor/variacoes.py apurar`; não editar à mão.", ""]
    for fonte in ("api_sem_busca", "api_web"):
        rs = E.ler(fonte, variacoes=True, fora=E.citam_o_alvo(pedidos, pads, a.alvo))
        por = defaultdict(lambda: defaultdict(lambda: defaultdict(list)))  # assistente → estilo → origem → [0/1]
        marcas = defaultdict(lambda: defaultdict(list))
        for r in rs:
            v = vs.get(r["pedido"])
            estilo, origem = (v["estilo"], v["variante_de"]) if v else ("original", r["pedido"])
            m = M.mencoes(r["texto"], pads)
            por[r["assistente"]][estilo][origem].append(float(a.alvo in m))
            marcas[r["assistente"]][estilo].append(len(m))
        linhas = []
        for ass, d in sorted(por.items()):
            if len(d) < 2 or "original" not in d:
                continue
            comuns = set.intersection(*[set(x) for x in d.values()])
            base = {q: d["original"][q] for q in comuns}
            for estilo in ["original"] + [k for k in ESTILOS if k in d]:
                x = {q: d[estilo][q] for q in comuns}
                i = E.ic_por_pergunta(x, 2000, rng)
                c = E.comparar(x, base, 2000, rng) if estilo != "original" else None
                linhas.append((ass, estilo, len(comuns), sum(map(len, x.values())), i, c, sum(marcas[ass][estilo]) / len(marcas[ass][estilo])))
        if not linhas:
            continue
        adj = iter(E.holm([l[5][1] for l in linhas if l[5]]))
        L += [f"## Fonte {fonte}", "", f"| Assistente | Estilo | Perguntas | Respostas | {a.alvo} aparece | IC 95% | Contra a original | p ajustado | Marcas por resposta |",
              "|---|---|---|---|---|---|---|---|---|"]
        for ass, estilo, nq, nr, i, c, mm in linhas:
            L.append(f"| {ass} | {estilo} | {nq} | {nr} | {E.pct(i[0])} | {E.pct(i[1])} a {E.pct(i[2])} | "
                     + (f"{100 * c[0]:+.0f} p.p. | {next(adj):.3f}" if c else "— | —") + f" | {mm:.1f} |")
        L.append("")
    (HERE / "out" / "variacoes.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print("\n".join(L))


def main():
    ap = argparse.ArgumentParser()
    sp = ap.add_subparsers(dest="cmd", required=True)
    g = sp.add_parser("gerar")
    g.add_argument("--modelo", default="deepseek-ai/DeepSeek-V4-Pro")
    g.set_defaults(fn=cmd_gerar)
    x = sp.add_parser("apurar")
    x.add_argument("--alvo", default="BB")
    x.set_defaults(fn=cmd_apurar)
    a = ap.parse_args()
    a.fn(a)


if __name__ == "__main__":
    main()
