"""Pontuação da resposta: em que estado cada instituição aparece, e não só se aparece.

Para cada resposta e cada instituição nomeada, mede componentes SEPARADOS (não há um número único que resuma tudo):
  presença      foi nomeada
  ordem         posição entre as instituições nomeadas (1 = primeira)
  espaço        parte do texto dedicada a ela (frases que a nomeiam ÷ frases que nomeiam alguma instituição)
  detalhe       números ligados a ela: percentuais e valores em reais nas frases que a nomeiam
  ação          há passo de contratação junto do nome (onde contratar, simular, pedir, abrir, site, app, link)
  fonte própria uma página do próprio grupo está entre as fontes citadas
  sozinha       é a única instituição nomeada na resposta
Tudo por código, sem modelo juiz. O que o código não vê fica para um juiz e para leitura humana: o TOM (recomenda,
só menciona, desaconselha) e se o texto "vende" ou é genérico. O índice composto no fim é só um resumo para ordenar;
os pesos são arbitrários e estão no código.

Uso:  python3 monitor/pontuacao.py [--fonte api_web] [--alvo BB]    → monitor/out/pontuacao.md
"""
import argparse
import re
import sys
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import estatistica as E  # noqa: E402
import monitor as M  # noqa: E402

NUM = re.compile(r"R\$\s?\d[\d.]*(?:,\d+)?(?:\s?(?:mil|milh[ãõo]\w*|bi\w*))?|\d+(?:[.,]\d+)?\s?%")
ACAO = re.compile(r"\b(contrat\w+|simul\w+|solicit\w+|peça|pedir|abr[ai]\w*|cot[ae]\w*|acess[ea]\w*|baix[ea]\w*|pelo app|no app|no site|pelo site|ag[eê]ncia|gerente)\b|https?://|\]\(", re.I)
PESOS = {"presenca": 1.0, "primeira": 1.0, "espaco": 1.0, "detalhe": 0.5, "acao": 0.5, "fonte_propria": 0.5}


def frases(texto):
    return [f.strip() for f in re.split(r"(?<=[.!?:;])\s+|\n+", texto) if len(f.strip()) > 15]


def pontuar(r, pads, dom_grupos):
    """{grupo: componentes} para uma resposta."""
    ms = M.mencoes(r["texto"], pads)
    if not ms:
        return {}
    fs = frases(r["texto"])
    por = defaultdict(list)
    for f in fs:
        for g in M.mencoes(f, pads):
            por[g].append(f)
    total = sum(len(v) for v in por.values()) or 1
    donos = {E.dono(E.host(u), dom_grupos) for u in (r.get("fontes") or "").split()}
    out = {}
    for i, g in enumerate(ms, 1):
        fg = por.get(g, [])
        out[g] = {"presenca": 1.0, "ordem": i, "primeira": float(i == 1), "espaco": len(fg) / total,
                  "detalhe": min(3, sum(len(NUM.findall(f)) for f in fg)) / 3, "acao": float(any(ACAO.search(f) for f in fg)),
                  "fonte_propria": float(g in donos), "sozinha": float(len(ms) == 1)}
    return out


def indice(c):
    return sum(PESOS[k] * c[k] for k in PESOS) / sum(PESOS.values())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--fonte", default="api_web")
    ap.add_argument("--alvo", default="BB")
    a = ap.parse_args()
    pedidos, grupos = M.carregar()
    pads = M.padroes(grupos)
    dg, _ = E.carregar_dominios()
    rs = E.ler(a.fonte, fora=E.citam_o_alvo(pedidos, pads, a.alvo))
    ac, n = defaultdict(lambda: defaultdict(float)), len(rs)
    for r in rs:
        for g, c in pontuar(r, pads, dg).items():
            for k, v in c.items():
                ac[g][k] += v
            ac[g]["indice"] += indice(c)
            ac[g]["n"] += 1
    L = [f"# Pontuação das respostas ({a.fonte})", "",
         f"{n} respostas. Para cada instituição: em quantas respostas aparece e, **quando aparece**, como aparece. "
         "\"Espaço\" = parte das frases sobre instituições que é dela. \"Detalhe\" = respostas em que há pelo menos um número (taxa ou valor) junto do nome. "
         "\"Ação\" = há passo de contratação junto do nome. \"Fonte própria\" = uma página do grupo está entre as fontes. "
         "\"Índice\" = resumo de 0 a 100 por resposta em que aparece, com pesos arbitrários; serve para ordenar, e não para concluir. "
         "O tom (recomenda, menciona, desaconselha) não é medido aqui. Gerado por `monitor/pontuacao.py`.", "",
         "| Instituição | Aparece | Ordem média | Primeira | Espaço | Com detalhe | Com ação | Fonte própria | Sozinha | Índice quando aparece | Índice × presença |", "|---|---|---|---|---|---|---|---|---|---|---|"]
    linhas = []
    for g, c in ac.items():
        k = c["n"]
        if k < 5:
            continue
        com_det = sum(1 for r in rs if (p := pontuar(r, pads, dg).get(g)) and p["detalhe"] > 0)
        linhas.append((c["indice"] / n, f"| {g} | {E.pct(k / n)} | {c['ordem'] / k:.1f} | {E.pct(c['primeira'] / k)} | {E.pct(c['espaco'] / k)} | {E.pct(com_det / k)} | {E.pct(c['acao'] / k)} | "
                       f"{E.pct(c['fonte_propria'] / k)} | {E.pct(c['sozinha'] / k)} | {100 * c['indice'] / k:.0f} | {100 * c['indice'] / n:.1f} |"))
    L += [l for _, l in sorted(linhas, reverse=True)[:20]]
    (HERE / "out").mkdir(exist_ok=True)
    (HERE / "out" / "pontuacao.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print("\n".join(L))


if __name__ == "__main__":
    main()
