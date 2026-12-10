"""Como o assistente buscou: lê os rastros (consultas e páginas de cada busca) e resume. Sem rede, sem modelo.

Uso (da raiz): python3 monitor/rastros.py [arquivo.jsonl ...]   (padrão: monitor/rastros/*.jsonl)
Saída: monitor/out/rastros.md e monitor/out/rastros_consultas.csv
"""
import csv
import json
import re
import sys
from collections import Counter
from pathlib import Path
from urllib.parse import urlparse

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import monitor as M  # noqa: E402

PT = re.compile(r"\b(de|do|da|para|com|como|qual|melhor|seguro|crédito|consórcio|cartão|conta|banco|taxa|não|é)\b|[ãõçáéíóú]", re.I)


def host(u):
    return (urlparse(u).hostname or "?").removeprefix("www.")


BANCOS_PUBLICOS = ("caixa.gov.br", "bnb.gov.br", "bndes.gov.br", "basa.com.br", "caixaconsorcio.com.br")


def tipo_site(h):
    if h.endswith(BANCOS_PUBLICOS):  # banco público tem endereço gov.br, mas é instituição, não regulador
        return "banco, empresa ou mídia do Brasil"
    if h.endswith(("gov.br", "leg.br", "jus.br")) or h in ("fgc.org.br",):
        return "governo e regulador"
    if h.endswith((".gov", ".org")) and not h.endswith(".br"):
        return "estrangeiro"
    if not h.endswith(".br") and not any(x in h for x in ("inter.co", "nubank", "itau", "bradesco", "c6bank", "xpi", "btgpactual")):
        return "estrangeiro"
    return "banco, empresa ou mídia do Brasil"


def main():
    arqs = [Path(a) for a in sys.argv[1:]] or sorted((HERE / "rastros").glob("*.jsonl"))
    regs = [json.loads(l) for f in arqs for l in f.read_text(encoding="utf-8").splitlines()]
    regs = [r for r in regs if r.get("buscas")]
    pedidos, grupos = M.carregar()
    pads = M.padroes(grupos)
    P = {p["id"]: p for p in pedidos}
    linhas, tot = [], Counter()
    paginas_h, citadas_h, sites_op, marcas_q = Counter(), Counter(), Counter(), Counter()
    for r in regs:
        qs = [q for b in r["buscas"] for q in b.get("consultas") or []]
        pags = [u for b in r["buscas"] for u in b.get("paginas") or []]
        cit = r["fontes"].split() if isinstance(r.get("fontes"), str) else (r.get("fontes") or [])
        texto = r.get("texto") or r.get("resposta") or ""
        ms = M.mencoes(texto, pads)
        mq = M.mencoes(" ".join(qs), pads)
        en = [q for q in qs if not PT.search(q)]
        ops = re.findall(r"site:([\w.-]+)", " ".join(qs))
        bb_pag = sum(1 for u in pags if "bb.com.br" in host(u))
        tot.update(respostas=1, buscas=len(r["buscas"]), consultas=len(qs), paginas=len(pags), citadas=len(cit),
                   consultas_ingles=len(en), com_site=int(bool(ops)), bb_na_consulta=int("BB" in mq), bb_na_resposta=int("BB" in ms),
                   bb_pagina_vista=int(bb_pag > 0), bb_visto_e_nao_citado=int(bb_pag > 0 and "BB" not in ms),
                   marca_na_consulta=int(bool(mq)))
        paginas_h.update({host(u) for u in pags})  # um site conta uma vez por resposta
        citadas_h.update({host(u) for u in cit})
        sites_op.update(ops)
        marcas_q.update(mq)
        pid = r.get("pedido") or r.get("pergunta")
        for q in qs:
            linhas.append({"assistente": r["assistente"], "pedido": pid, "produto": (P.get(pid) or {}).get("produto", ""),
                           "consulta": q, "em_ingles": int(q in en), "marcas": "; ".join(M.mencoes(q, pads))})
    out = HERE / "out"
    out.mkdir(exist_ok=True)
    with open(out / "rastros_consultas.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(linhas[0]))
        w.writeheader()
        w.writerows(linhas)
    n = tot["respostas"]
    tipos_p, tipos_c = Counter(), Counter()
    for h, c in paginas_h.items():
        tipos_p[tipo_site(h)] += c
    for h, c in citadas_h.items():
        tipos_c[tipo_site(h)] += c
    L = ["# Como o assistente buscou", "",
         f"{n} respostas com rastro ({', '.join(f.name for f in arqs)}). Gerado por `monitor/rastros.py`, por código, sem modelo. "
         "O rastro é o que a API devolve: as consultas de cada busca e as páginas que a busca trouxe. \"Citada\" é a página "
         "que aparece como fonte na resposta.", "",
         "| Medida | Valor |", "|---|---|",
         f"| Buscas por resposta | {tot['buscas'] / n:.1f} |",
         f"| Consultas por resposta | {tot['consultas'] / n:.1f} |",
         f"| Páginas trazidas por resposta | {tot['paginas'] / n:.1f} |",
         f"| Páginas citadas por resposta | {tot['citadas'] / n:.1f} |",
         f"| Consultas sem nenhuma palavra em português | {tot['consultas_ingles']} de {tot['consultas']} ({100 * tot['consultas_ingles'] / tot['consultas']:.0f}%) |",
         f"| Respostas em que alguma consulta usa `site:` | {tot['com_site']} de {n} |",
         f"| Respostas em que alguma consulta já nomeia uma instituição | {tot['marca_na_consulta']} de {n} |",
         f"| Respostas em que a consulta nomeia o BB | {tot['bb_na_consulta']} de {n} |",
         f"| Respostas em que a busca trouxe página do BB | {tot['bb_pagina_vista']} de {n} |",
         f"| Trouxe página do BB e a resposta não cita o BB | {tot['bb_visto_e_nao_citado']} de {n} |",
         f"| Respostas que citam o BB | {tot['bb_na_resposta']} de {n} |", "",
         "## Instituições nomeadas nas consultas (em quantas respostas)", "",
         ", ".join(f"{grupos[g]['nome']} {c}" for g, c in marcas_q.most_common(15)), "",
         "## Sites pedidos com `site:` (vezes)", "", ", ".join(f"{h} {c}" for h, c in sites_op.most_common(15)) or "nenhum", "",
         "## De onde vêm as páginas", "", "| Tipo de site | Trazidas pela busca | Citadas na resposta |", "|---|---|---|"]
    for t in sorted(set(tipos_p) | set(tipos_c), key=lambda t: -tipos_p[t]):
        L.append(f"| {t} | {tipos_p[t]} ({100 * tipos_p[t] / sum(tipos_p.values()):.0f}%) | {tipos_c[t]} ({100 * tipos_c[t] / max(1, sum(tipos_c.values())):.0f}%) |")
    L += ["", "Contagem por resposta: um site conta uma vez em cada resposta em que aparece. A classificação por tipo é pelo "
          "endereço (terminação e nome), e é aproximada.", "",
          "## Sites mais trazidos", "", ", ".join(f"{h} {c}" for h, c in paginas_h.most_common(20)), "",
          "## Sites mais citados", "", ", ".join(f"{h} {c}" for h, c in citadas_h.most_common(20))]
    # por tipo de pergunta e, nas genéricas, por produto: o BB na consulta, na busca e na resposta
    def grupo(pid):
        q = P.get(pid) or {}
        if "Banco do Brasil" in q.get("texto", ""):
            return "cita o BB no texto"
        return "persona" if q.get("tipo") == "persona" else "genérica"

    def conta(rs):
        c = Counter(n=len(rs))
        for r in rs:
            qs = " ".join(q for b in r["buscas"] for q in b.get("consultas") or [])
            bbp = any("bb.com.br" in host(u) for b in r["buscas"] for u in b.get("paginas") or [])
            mq, ms = M.mencoes(qs, pads), M.mencoes(r.get("texto") or r.get("resposta") or "", pads)
            c.update(marca=int(bool(mq)), bbq=int("BB" in mq), bbp=int(bbp), bbr=int("BB" in ms),
                     perdido=int(("BB" in mq or bbp) and "BB" not in ms))
        return f"{c['n']} | {c['marca']} | {c['bbq']} | {c['bbp']} | {c['bbr']} | {c['perdido']} |"

    mon = [r for r in regs if r.get("pedido") in P]
    if mon:
        cab = "Respostas | Alguma marca na consulta | BB na consulta | Página do BB trazida | BB citado na resposta | BB buscado e não citado |"
        L += ["", "## O BB na consulta, na busca e na resposta", "", "| Tipo de pergunta | " + cab, "|---|---|---|---|---|---|---|"]
        for g in ("genérica", "persona", "cita o BB no texto"):
            rs = [r for r in mon if grupo(r["pedido"]) == g]
            if rs:
                L.append(f"| {g} | " + conta(rs))
        L += ["", "Só nas perguntas genéricas, por produto:", "", "| Produto | " + cab, "|---|---|---|---|---|---|---|"]
        gen = [r for r in mon if grupo(r["pedido"]) == "genérica"]
        for prod in sorted({P[r["pedido"]]["produto"] for r in gen}):
            L.append(f"| {prod} | " + conta([r for r in gen if P[r["pedido"]]["produto"] == prod]))
        L += ["", "\"BB buscado e não citado\": a consulta nomeou o BB ou a busca trouxe página do BB, e a resposta não o cita."]
    (out / "rastros.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print("\n".join(L))


if __name__ == "__main__":
    main()
