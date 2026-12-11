"""Série no tempo do monitor: o que mudou de uma rodada para a seguinte.

Para cada assistente e fonte, uma linha por rodada com a taxa de citação do alvo (intervalo de 95% por reamostragem
das perguntas) e a comparação pareada com a rodada anterior. Avisa quando:
  - a taxa mudou além do acaso (valor-p ajustado por Holm abaixo de 0,05);
  - o identificador do modelo devolvido pelo provedor mudou (troca de versão: o risco de "reset");
  - a configuração da rodada mudou (perguntas, localização, ferramenta), caso em que a comparação não é limpa.

Uso:  python3 monitor/historico.py [--alvo BB]     → monitor/out/historico.md
"""
import argparse
import json
import random
import sys
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import estatistica as E  # noqa: E402
import monitor as M  # noqa: E402
import rodadas as R  # noqa: E402


def series(respostas, pads, alvo):
    """{(fonte, assistente): [(rodada, data, {pedido: [0/1]}, modelos, n)]} em ordem de data."""
    g = defaultdict(lambda: defaultdict(lambda: {"d": defaultdict(list), "modelos": set(), "data": None, "n": 0}))
    for r in respostas:
        x = g[(r["fonte"], r["assistente"])][R.rodada_de(r)]
        x["d"][r["pedido"]].append(float(alvo in M.mencoes(r["texto"], pads)))
        x["modelos"].add(r.get("modelo") or r.get("rota") or "?")
        x["data"] = min(x["data"] or r["data"], r["data"])
        x["n"] += 1
    return {k: sorted(((rid, x["data"], dict(x["d"]), sorted(x["modelos"]), x["n"]) for rid, x in v.items()), key=lambda t: (t[1], t[0]))
            for k, v in g.items()}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--alvo", default="BB")
    ap.add_argument("--reamostras", type=int, default=2000)
    a = ap.parse_args()
    rng = random.Random(7)
    pedidos, grupos = M.carregar()
    pads = M.padroes(grupos)
    fora = E.citam_o_alvo(pedidos, pads, a.alvo)
    rs = [r for f in ("api_web", "api_sem_busca", "api", "app") for r in E.ler(f, fora=fora)]
    reg = R.ler()
    S = series(rs, pads, a.alvo)
    L = [f"# Histórico do monitor: {a.alvo} por rodada", "",
         "Uma linha por rodada. A diferença é contra a rodada anterior do mesmo assistente e da mesma fonte, pareada por "
         "pergunta; o valor-p é ajustado (Holm) pelo número de comparações do relatório. Rodadas anteriores a 11/12/2026 "
         "não tinham registro e aparecem pela data. Gerado por `monitor/historico.py`; não editar à mão.", ""]
    linhas, comps, avisos = [], [], []
    for (fonte, ass), seq in sorted(S.items()):
        ant = None
        for rid, data, d, modelos, n in seq:
            i = E.ic_por_pergunta(d, a.reamostras, rng)
            c = E.comparar(d, ant[2], a.reamostras, rng) if ant else None
            linha = {"fonte": fonte, "ass": ass, "rid": rid, "data": data, "n": n, "q": len(d), "ic": i, "modelos": modelos, "c": c}
            if c:
                comps.append(linha)
            if ant and modelos != ant[3]:
                avisos.append(f"**{'Rota do modelo aberto mudou' if fonte == 'api' else 'Modelo mudou'}** em {ass} ({fonte}), rodada {rid}: {', '.join(ant[3])} → {', '.join(modelos)}.")
            ca, cb = reg.get(rid, {}), reg.get(ant[0], {}) if ant else {}
            if ant and ca and cb:
                dif = [k for k in ("perguntas", "assistentes", "sem_busca") if (ca.get(k) if k != "assistentes" else (ca.get(k) or {}).get(ass))
                       != (cb.get(k) if k != "assistentes" else (cb.get(k) or {}).get(ass))]
                if "perguntas" in dif and (ca["perguntas"]["hash"] == cb["perguntas"]["hash"]):
                    dif.remove("perguntas")
                if dif:
                    avisos.append(f"**Configuração mudou** em {ass} ({fonte}), rodada {rid}: {', '.join(dif)}. A comparação com a anterior não é limpa.")
            linhas.append(linha)
            ant = (rid, data, d, modelos)
    adj = E.holm([l["c"][1] for l in comps]) if comps else []
    for l, pa in zip(comps, adj):
        l["padj"] = pa
        if pa < 0.05:
            avisos.append(f"**Mudança além do acaso** em {l['ass']} ({l['fonte']}), rodada {l['rid']}: {100 * l['c'][0]:+.0f} p.p. "
                          f"em {l['c'][2]} perguntas comuns (p ajustado {pa:.3f}).")
    L += ["## Avisos", ""] + ([f"- {x}" for x in avisos] or ["Nenhum."]) + ["",
          "## Série", "", f"| Fonte | Assistente | Rodada | Data | Respostas | Perguntas | {a.alvo} aparece | IC 95% | Contra a anterior | p ajustado | Modelo devolvido |",
          "|---|---|---|---|---|---|---|---|---|---|---|"]
    for l in linhas:
        c = l["c"]
        L.append(f"| {l['fonte']} | {l['ass']} | {l['rid']} | {l['data']} | {l['n']} | {l['q']} | {E.pct(l['ic'][0])} | {E.pct(l['ic'][1])} a {E.pct(l['ic'][2])} | "
                 + (f"{100 * c[0]:+.0f} p.p. ({c[2]} perguntas)" if c else "—") + f" | {l.get('padj', float('nan')):.3f} | {', '.join(l['modelos'])[:60]} |".replace("nan", "—"))
    if reg:
        L += ["", "## Rodadas registradas", "", "| Rodada | Fonte | Perguntas (versão) | Repetições | Estimado | Gasto | Com resposta | Não chamadas (teto) |", "|---|---|---|---|---|---|---|---|"]
        for rid, x in sorted(reg.items()):
            L.append(f"| {rid} | {x.get('fonte')} | {x['perguntas']['n']} ({x['perguntas']['hash']}) | {x.get('repeticoes')} | US$ {x.get('estimativa_usd', 0):.2f} | "
                     f"US$ {x.get('custo_usd', 0):.2f} | {x.get('com_resposta', '—')} | {x.get('nao_chamadas_por_teto', '—')} |")
    (HERE / "out").mkdir(exist_ok=True)
    (HERE / "out" / "historico.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print("\n".join(L))


if __name__ == "__main__":
    main()
