"""Onde as páginas de cada instituição aparecem no buscador que cada assistente usa.

Cada assistente enxerga uma web diferente: o Claude usa o Brave Search (lista de subprocessadores da Anthropic), o
Gemini usa a busca do Google, e o ChatGPT mistura índice próprio, Bing e outros. Este script faz as perguntas do
monitor ao Brave pela API oficial e registra, para cada instituição, em quantas perguntas o site dela aparece entre os
resultados e em que posição. Serve para comparar com o que o ChatGPT trouxe (monitor/out/estatistica.md, funil).

Só o Brave por enquanto: tem API oficial com faixa gratuita. A API de busca do Bing foi descontinuada pela Microsoft, e
não raspamos página de resultado de buscador nenhum.

Precisa de chave: variável BRAVE_API_KEY (cadastro em https://brave.com/search/api/). NUNCA rodou contra a API real
por falta de chave; o leitor da resposta está coberto por teste com resposta simulada.

Uso:  BRAVE_API_KEY=... python3 dados-abertos/posicao_buscadores.py [--pedidos P01,P02] [--n 20]
Grava dados-abertos/out/posicao_brave.jsonl (bruto) e posicao_brave.md.
"""
import argparse
import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "monitor"))
import estatistica as E  # noqa: E402
import monitor as M  # noqa: E402


def brave(chave, consulta, n=20):
    q = urllib.parse.urlencode({"q": consulta, "count": min(n, 20), "country": "BR", "search_lang": "pt-br"})
    req = urllib.request.Request("https://api.search.brave.com/res/v1/web/search?" + q,
                                 headers={"X-Subscription-Token": chave, "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=40) as r:
        return ler_brave(json.loads(r.read().decode("utf-8")))


def ler_brave(d):
    """Endereços dos resultados, na ordem."""
    return [x.get("url") for x in ((d.get("web") or {}).get("results") or []) if x.get("url")]


def posicoes(urls, dom_grupos):
    """{grupo: primeira posição (1 = topo)} para os grupos com site entre os resultados."""
    out = {}
    for i, u in enumerate(urls, 1):
        g = E.dono(E.host(u), dom_grupos)
        if g and g not in out:
            out[g] = i
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pedidos", default="")
    ap.add_argument("--n", type=int, default=20)
    a = ap.parse_args()
    chave = os.environ.get("BRAVE_API_KEY")
    if not chave:
        sys.exit("defina BRAVE_API_KEY (cadastro em https://brave.com/search/api/); nada foi consultado")
    pedidos, _ = M.carregar()
    if a.pedidos:
        ids = set(a.pedidos.split(","))
        pedidos = [p for p in pedidos if p["id"] in ids]
    dg, reg = E.carregar_dominios()
    out = HERE / "out"
    out.mkdir(exist_ok=True)
    linhas = []
    with open(out / "posicao_brave.jsonl", "w", encoding="utf-8") as f:
        for p in pedidos:
            try:
                urls = brave(chave, p["texto"], a.n)
                erro = None
            except urllib.error.HTTPError as e:
                urls, erro = [], f"HTTP {e.code}"
            except Exception as e:  # noqa: BLE001
                urls, erro = [], str(e)[:100]
            l = {"data": time.strftime("%Y-%m-%d"), "buscador": "brave", "pedido": p["id"], "produto": p.get("produto"), "urls": urls, "erro": erro}
            f.write(json.dumps(l, ensure_ascii=False) + "\n")
            linhas.append(l)
            time.sleep(1.1)  # a faixa gratuita aceita uma consulta por segundo
    ok = [l for l in linhas if not l["erro"]]
    pres, pos, classes = defaultdict(int), defaultdict(list), defaultdict(int)
    for l in ok:
        for g, i in posicoes(l["urls"], dg).items():
            pres[g] += 1
            pos[g].append(i)
        for u in l["urls"]:
            classes[E.classe(E.host(u), dg, reg)] += 1
    t = sum(classes.values()) or 1
    L = ["# Posição das instituições no Brave Search", "",
         f"{len(ok)} perguntas do monitor consultadas no Brave em {time.strftime('%d/%m/%Y')} (até {a.n} resultados, país BR). "
         f"Falhas: {len(linhas) - len(ok)}. O Brave é o buscador que o Claude usa. Gerado por `dados-abertos/posicao_buscadores.py`.", "",
         "Resultados por classe: " + ", ".join(f"{c} {E.pct(n / t)}" for c, n in sorted(classes.items(), key=lambda kv: -kv[1])) + ".", "",
         "| Instituição | Perguntas em que o site aparece | Posição mediana |", "|---|---|---|"]
    for g, n in sorted(pres.items(), key=lambda kv: -kv[1])[:25]:
        L.append(f"| {g} | {n} de {len(ok)} | {sorted(pos[g])[len(pos[g]) // 2]} |")
    (out / "posicao_brave.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print("\n".join(L))


if __name__ == "__main__":
    main()
