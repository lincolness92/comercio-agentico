"""Estatística do monitor: intervalos, comparação entre assistentes, cobertura, funil e classes de fonte.

Técnicas M2 a M5 de docs/14-plano-de-tecnicas.md. Só biblioteca padrão.
  - Intervalo de 95% por reamostragem das PERGUNTAS (as respostas à mesma pergunta não são independentes).
  - Comparação entre assistentes pareada por pergunta, com correção de Holm para comparações múltiplas.
  - Cobertura (Chao2): das marcas e dos sites que existem para uma pergunta, que parte as repetições já mostraram.
  - Funil por instituição, nas respostas com rastro: nomeada na consulta → site trazido → site citado → nome no texto.
  - Classes dos sites citados: próprio (de uma instituição), regulador e terceiro.

Uso:  python3 monitor/estatistica.py [--alvo BB] [--fonte api_web] [--reamostras 2000]
Grava monitor/out/estatistica.md e devolve o resumo no terminal.
"""
import argparse
import json
import random
import sys
from collections import Counter, defaultdict
from pathlib import Path
from urllib.parse import urlparse

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import monitor as M  # noqa: E402


def host(u):
    return (urlparse(u).hostname or "").lower().removeprefix("www.")


def carregar_dominios():
    d = json.loads((HERE / "dominios.json").read_text())
    return d["grupos"], d["reguladores"]


def _casa(h, regra):
    return (h == regra or h.endswith("." + regra)) if "." in regra else regra in h


def dono(h, dom_grupos):
    """Grupo dono do endereço, ou None."""
    for g, regras in dom_grupos.items():
        if any(_casa(h, r) for r in regras):
            return g
    return None


def classe_terceiro(h, terceiros):
    """Classe de um site de terceiro (comparador, imprensa, comunidade...), ou 'outros'."""
    for c, regras in terceiros.items():
        if any(_casa(h, r) for r in regras):
            return c
    return "outros"


def classe(h, dom_grupos, reguladores):
    g = dono(h, dom_grupos)  # banco público tem endereço gov.br: o grupo vem antes do regulador
    if g:
        return "próprio"
    if any(_casa(h, r) for r in reguladores):
        return "regulador"
    return "terceiro"


def citam_o_alvo(pedidos, pads, alvo):
    """Perguntas que já nomeiam o alvo no texto: a menção na resposta não mede nada, e elas ficam fora das taxas
    (mesma regra do placar de monitor.py apurar)."""
    return {p["id"] for p in pedidos if alvo in M.mencoes(p["texto"], pads)}


def ler(fonte, variacoes=False, fora=()):
    """Respostas válidas da fonte, sem duplicar as que estão em respostas/ e em rastros/ (fica a com rastro).
    As variações de redação (pedido com ponto, como P01.curta) só entram com variacoes=True. `fora` = perguntas a excluir."""
    vistos, out = {}, []
    arqs = sorted((HERE / "rastros").glob("*.jsonl")) + sorted((HERE / "respostas").glob(f"*_{fonte}.jsonl"))
    for arq in arqs:
        for l in arq.read_text(encoding="utf-8").splitlines():
            r = json.loads(l)
            if r.get("fonte") != fonte or r.get("erro") or not r.get("texto"):
                continue
            if ("." in r["pedido"] and not variacoes) or r["pedido"] in fora:
                continue
            k = (r["assistente"], r["pedido"], r["texto"][:200])
            if k in vistos:
                continue
            vistos[k] = 1
            out.append(r)
    return out


def ic_por_pergunta(valores_por_pergunta, n, rng):
    """Média das médias por pergunta e intervalo de 95% reamostrando perguntas."""
    ps = list(valores_por_pergunta)
    if not ps:
        return None
    med = {p: sum(v) / len(v) for p, v in valores_por_pergunta.items()}
    ponto = sum(med.values()) / len(ps)
    sims = sorted(sum(med[rng.choice(ps)] for _ in ps) / len(ps) for _ in range(n))
    return ponto, sims[int(0.025 * n)], sims[int(0.975 * n) - 1]


def comparar(a, b, n, rng):
    """Diferença pareada (a - b) nas perguntas comuns e valor-p bilateral por reamostragem de perguntas."""
    comuns = sorted(set(a) & set(b))
    if len(comuns) < 5:
        return None
    d = [sum(a[p]) / len(a[p]) - sum(b[p]) / len(b[p]) for p in comuns]
    ponto = sum(d) / len(d)
    sims = [sum(rng.choice(d) for _ in d) / len(d) for _ in range(n)]
    p = 2 * min(sum(s <= 0 for s in sims), sum(s >= 0 for s in sims)) / n
    return ponto, min(1.0, p), len(comuns)


def holm(ps):
    """Valores-p ajustados (Holm), na ordem recebida."""
    ordem = sorted(range(len(ps)), key=lambda i: ps[i])
    adj, teto = [0.0] * len(ps), 0.0
    for pos, i in enumerate(ordem):
        teto = max(teto, min(1.0, ps[i] * (len(ps) - pos)))
        adj[i] = teto
    return adj


def chao2(conjuntos):
    """(observado, estimado) a partir de uma lista de conjuntos (uma unidade por resposta). Forma com correção de viés."""
    m = len(conjuntos)
    freq = Counter(x for c in conjuntos for x in set(c))
    s, q1, q2 = len(freq), sum(1 for v in freq.values() if v == 1), sum(1 for v in freq.values() if v == 2)
    if m < 2:
        return s, None
    return s, s + ((m - 1) / m) * q1 * (q1 - 1) / (2 * (q2 + 1))


def pct(x):
    return f"{100 * x:.0f}%"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--alvo", default="BB")
    ap.add_argument("--fonte", default="api_web")
    ap.add_argument("--reamostras", type=int, default=2000)
    ap.add_argument("--semente", type=int, default=7)
    a = ap.parse_args()
    rng = random.Random(a.semente)
    pedidos, grupos = M.carregar()
    pads = M.padroes(grupos)
    produto = {p["id"]: p.get("produto", "?") for p in pedidos}
    dom_grupos, reguladores = carregar_dominios()
    fora = citam_o_alvo(pedidos, pads, a.alvo)
    rs = ler(a.fonte, fora=fora)
    if not rs:
        sys.exit(f"sem respostas da fonte {a.fonte}")
    for r in rs:
        r["_m"] = M.mencoes(r["texto"], pads)
        r["_fontes"] = [host(u) for u in (r.get("fontes") or "").split() if host(u)]
        r["_trazidas"] = [host(u) for b in (r.get("buscas") or []) for u in (b.get("paginas") or []) if host(u)]
        r["_consultas"] = " ".join(c for b in (r.get("buscas") or []) for c in (b.get("consultas") or []))
    assist = sorted({r["assistente"] for r in rs})
    L = [f"# Estatística do monitor ({a.fonte})", "",
         f"{len(rs)} respostas válidas, {len({r['pedido'] for r in rs})} perguntas, {len(assist)} assistentes. "
         f"Intervalos de 95% por reamostragem das perguntas ({a.reamostras} reamostras, semente {a.semente}). "
         + (f"Fora das contas: {len(fora)} perguntas que já nomeiam {a.alvo} no texto ({', '.join(sorted(fora))}). " if fora else "")
         + "Gerado por `monitor/estatistica.py`; não editar à mão.", ""]

    # 1. taxa de citação do alvo e das mais citadas
    def serie(nome, grupo, primeiro=False):
        d = defaultdict(list)
        for r in rs:
            if r["assistente"] == nome:
                d[r["pedido"]].append(float((r["_m"][:1] == [grupo]) if primeiro else (grupo in r["_m"])))
        return d

    L += [f"## 1. Em quantas respostas {a.alvo} aparece", "", "| Assistente | Respostas | Perguntas | Aparece | IC 95% | Em primeiro | IC 95% |", "|---|---|---|---|---|---|---|"]
    for n in assist:
        d, d1 = serie(n, a.alvo), serie(n, a.alvo, True)
        i, i1 = ic_por_pergunta(d, a.reamostras, rng), ic_por_pergunta(d1, a.reamostras, rng)
        L.append(f"| {n} | {sum(map(len, d.values()))} | {len(d)} | {pct(i[0])} | {pct(i[1])} a {pct(i[2])} | {pct(i1[0])} | {pct(i1[1])} a {pct(i1[2])} |")
    tot = Counter(g for r in rs for g in r["_m"])
    L += ["", "As dez instituições mais citadas, somando os assistentes:", "", "| Instituição | Aparece | IC 95% |", "|---|---|---|"]
    for g, _ in tot.most_common(10):
        d = defaultdict(list)
        for r in rs:
            d[r["pedido"]].append(float(g in r["_m"]))
        i = ic_por_pergunta(d, a.reamostras, rng)
        L.append(f"| {g} | {pct(i[0])} | {pct(i[1])} a {pct(i[2])} |")

    # 2. comparação entre assistentes
    pares = [(x, y) for k, x in enumerate(assist) for y in assist[k + 1:]]
    res = [(x, y, comparar(serie(x, a.alvo), serie(y, a.alvo), a.reamostras, rng)) for x, y in pares]
    res = [t for t in res if t[2]]
    if res:
        adj = holm([t[2][1] for t in res])
        L += ["", f"## 2. Diferença entre assistentes na citação de {a.alvo}", "",
              "Pareada por pergunta. O valor-p ajustado (Holm) corrige o fato de haver várias comparações.", "",
              "| A | B | Perguntas comuns | A − B | p | p ajustado |", "|---|---|---|---|---|---|"]
        for (x, y, (dif, p, k)), pa in zip(res, adj):
            L.append(f"| {x} | {y} | {k} | {100 * dif:+.0f} p.p. | {p:.3f} | {pa:.3f} |")

    # 3. cobertura
    L += ["", "## 3. Cobertura: quanto as repetições já mostraram", "",
          "Para cada pergunta com duas ou mais respostas do mesmo assistente, o estimador Chao2 projeta quantas marcas e "
          "sites diferentes apareceriam com repetições sem fim. Cobertura = observado ÷ estimado, somando as perguntas. "
          "Com poucas repetições por pergunta a estimativa é grosseira e tende a subestimar o que falta.", "",
          "| Assistente | O quê | Perguntas | Repetições (mediana) | Observado | Estimado | Cobertura |", "|---|---|---|---|---|---|---|"]
    for n in assist:
        por = defaultdict(list)
        for r in rs:
            if r["assistente"] == n:
                por[r["pedido"]].append(r)
        for rot, campo in (("marcas no texto", "_m"), ("sites citados", "_fontes"), ("sites trazidos pela busca", "_trazidas")):
            so, se, k, reps = 0, 0.0, 0, []
            for p, xs in por.items():
                xs = [x for x in xs if campo != "_trazidas" or x.get("buscas")]
                if len(xs) < 2:
                    continue
                s, e = chao2([x[campo] for x in xs])
                if e:
                    so, se, k = so + s, se + e, k + 1
                    reps.append(len(xs))
            if k:
                L.append(f"| {n} | {rot} | {k} | {sorted(reps)[len(reps) // 2]} | {so} | {se:.0f} | {pct(so / se)} |")

    # 4. funil
    com = [r for r in rs if r.get("buscas")]
    if com:
        L += ["", "## 4. Funil por instituição (respostas com rastro da busca)", "",
              f"{len(com)} respostas com rastro. Cada coluna conta respostas; uma instituição pode ser citada sem ter sido "
              "nomeada na consulta. Só entram instituições com endereço em `dominios.json`.", "",
              "| Instituição | Nomeada na consulta | Site trazido | Site citado | Nome no texto | Trazido e não citado |", "|---|---|---|---|---|---|"]
        linhas = []
        for g in dom_grupos:
            pg = [(gr, rx) for gr, rx in pads if gr == g]
            nq = sum(1 for r in com if M.mencoes(r["_consultas"], pg))
            tr = sum(1 for r in com if any(dono(h, {g: dom_grupos[g]}) for h in r["_trazidas"]))
            ci = sum(1 for r in com if any(dono(h, {g: dom_grupos[g]}) for h in r["_fontes"]))
            tx = sum(1 for r in com if g in r["_m"])
            perd = sum(1 for r in com if any(dono(h, {g: dom_grupos[g]}) for h in r["_trazidas"])
                       and not any(dono(h, {g: dom_grupos[g]}) for h in r["_fontes"]))
            if nq + tr + ci + tx:
                linhas.append((tr, f"| {g} | {nq} | {tr} | {ci} | {tx} | {perd} |"))
        L += [l for _, l in sorted(linhas, reverse=True)[:20]]

    # 5. classes de fonte
    L += ["", "## 5. De quem são os sites citados", "",
          "Próprio = site de uma instituição da lista. Regulador = governo, regulador e autorregulação. Terceiro = todo o "
          "resto (imprensa, comparadores, blogs, sites estrangeiros).", "",
          "| Produto | Citações | Próprio | Regulador | Terceiro |", "|---|---|---|---|---|"]
    por = defaultdict(Counter)
    for r in rs:
        for h in r["_fontes"]:
            c = classe(h, dom_grupos, reguladores)
            por[produto.get(r["pedido"], "?")][c] += 1
            por["Todos"][c] += 1
    for prod in ["Todos"] + sorted(k for k in por if k != "Todos"):
        c = por[prod]
        t = sum(c.values())
        if t:
            L.append(f"| {prod} | {t} | {pct(c['próprio'] / t)} | {pct(c['regulador'] / t)} | {pct(c['terceiro'] / t)} |")
    terceiros = json.loads((HERE / "dominios.json").read_text()).get("terceiros", {})
    tc, tt = Counter(), Counter()
    for r in com:
        for campo, cont in (("_fontes", tc), ("_trazidas", tt)):
            for h in r[campo]:
                if classe(h, dom_grupos, reguladores) == "terceiro":
                    cont[classe_terceiro(h, terceiros)] += 1
    if tt:
        L += ["", "Terceiros por classe, nas respostas com rastro: páginas trazidas pela busca e quantas citações a classe recebeu.", "",
              "| Classe de terceiro | Páginas trazidas | Citações | Citações ÷ trazidas |", "|---|---|---|---|"]
        for c, n in tt.most_common():
            L.append(f"| {c} | {n} | {tc[c]} | {pct(tc[c] / n)} |")
    ter = Counter(h for r in rs for h in r["_fontes"] if classe(h, dom_grupos, reguladores) == "terceiro")
    L += ["", "Terceiros mais citados: " + ", ".join(f"{h} ({n})" for h, n in ter.most_common(15)) + "."]
    # 6. busca ligada contra desligada
    off = ler("api_sem_busca", fora=fora) if a.fonte == "api_web" else []
    if off:
        for r in off:
            r["_m"] = M.mencoes(r["texto"], pads)
        L += ["", "## 6. Busca ligada contra desligada", "",
              f"Mesma pergunta ao mesmo modelo sem a ferramenta de busca ({len(off)} respostas): o que sai só do treino. "
              "A diferença é pareada por pergunta. Rodadas de datas diferentes entram juntas.", "",
              f"| Assistente | Perguntas comuns | {a.alvo} com busca | {a.alvo} sem busca | Diferença | p | Marcas por resposta, com | sem |",
              "|---|---|---|---|---|---|---|---|"]
        for n in assist:
            on_d, off_d = serie(n, a.alvo), defaultdict(list)
            for r in off:
                if r["assistente"] == n:
                    off_d[r["pedido"]].append(float(a.alvo in r["_m"]))
            c = comparar(on_d, off_d, a.reamostras, rng)
            if not c:
                continue
            com_p = set(on_d) & set(off_d)
            mon = [len(r["_m"]) for r in rs if r["assistente"] == n and r["pedido"] in com_p]
            mof = [len(r["_m"]) for r in off if r["assistente"] == n and r["pedido"] in com_p]
            f = lambda d: sum(sum(d[q]) / len(d[q]) for q in com_p) / len(com_p)
            L.append(f"| {n} | {c[2]} | {pct(f(on_d))} | {pct(f(off_d))} | {100 * c[0]:+.0f} p.p. | {c[1]:.3f} | "
                     f"{sum(mon) / len(mon):.1f} | {sum(mof) / len(mof):.1f} |")
    (HERE / "out").mkdir(exist_ok=True)
    (HERE / "out" / "estatistica.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print("\n".join(L))


if __name__ == "__main__":
    main()
