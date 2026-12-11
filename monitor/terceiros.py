"""Os sites de terceiros que a busca traz e a resposta não cita: descartados, usados sem citação, ou caminho?

Três exames sobre as respostas com rastro, usando o texto guardado das páginas (monitor/paginas_cache/):
  1. O que o modelo ABRE. O rastro separa "search" (a busca devolve uma lista de resultados com trechos) de
     "open_page" e "find_in_page" (o modelo abre a página). "Página trazida" é resultado de busca, e não página lida.
  2. De onde vêm os NÚMEROS da resposta (percentuais e valores em reais que não estão na pergunta): de página citada,
     só de página não citada (da própria instituição ou regulador, ou de terceiro), ou de nenhuma página lida por nós.
  3. CAMINHO: marcas que aparecem pela primeira vez numa consulta depois da primeira busca. Antes de o modelo nomeá-la,
     a marca estava em algum resultado de terceiro já trazido?

Limites: não vemos os trechos que a busca entrega ao modelo, só os endereços; as páginas foram baixadas depois;
Reddit, YouTube e parte dos sites devolvem bloqueio ou pouco texto ao nosso cliente; número igual em duas páginas não
prova de qual o modelo tirou. É indício, e não prova.

Uso:  python3 monitor/terceiros.py     → monitor/out/terceiros.md
"""
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import estatistica as E  # noqa: E402
import monitor as M  # noqa: E402
import paginas as P  # noqa: E402

NUM = re.compile(r"R\$\s?\d[\d.]*(?:,\d+)?(?:\s?(?:mil|milh[ãõo]\w*|bi\w*))?|\d+(?:[.,]\d+)?\s?%")


def norm_num(s):
    return re.sub(r"\s+", "", s.lower()).replace("milhões", "milhão").replace("milhoes", "milhão")


def numeros(texto):
    return {norm_num(m) for m in NUM.findall(texto)}


def classe_de(h, dg, reg, ter):
    c = E.classe(h, dg, reg)
    return E.classe_terceiro(h, ter) if c == "terceiro" else c


def main():
    pedidos, grupos = M.carregar()
    pads = M.padroes(grupos)
    perg = {p["id"]: p["texto"] for p in pedidos}
    dg, reg = E.carregar_dominios()
    ter = json.loads((HERE / "dominios.json").read_text())["terceiros"]
    rs = [r for r in E.ler("api_web") if r.get("buscas")]
    cache = {}

    def texto(u):
        if u not in cache:
            cache[u] = P.texto_da_pagina(u)
        return cache[u]

    # 1. o que o modelo abre
    acoes = Counter(b["tipo"] for r in rs for b in r["buscas"])
    so_busca = sum(all(b["tipo"] == "search" for b in r["buscas"]) for r in rs)
    abertas = Counter()
    for r in rs:
        for b in r["buscas"]:
            if b["tipo"] != "search" and b.get("url"):
                abertas[classe_de(E.host(b["url"]), dg, reg, ter)] += 1

    # leitura das páginas trazidas por classe
    lidas = defaultdict(lambda: [0, 0])
    for r in rs:
        for u in {P.limpa(x) for b in r["buscas"] for x in (b.get("paginas") or [])}:
            c = classe_de(E.host(u), dg, reg, ter)
            lidas[c][0] += 1
            lidas[c][1] += len(texto(u)) > 300

    # 2. de onde vêm os números
    origem, ex_terc, n_resp_num = Counter(), [], 0
    por_classe_terc = Counter()
    for r in rs:
        nums = numeros(r["texto"]) - numeros(perg.get(r["pedido"], ""))
        if not nums:
            continue
        n_resp_num += 1
        cit = {P.limpa(u) for u in (r.get("fontes") or "").split()}
        traz = {P.limpa(x) for b in r["buscas"] for x in (b.get("paginas") or [])} | {P.limpa(b["url"]) for b in r["buscas"] if b.get("url")}
        n_cit = set().union(*[numeros(texto(u)) for u in cit]) if cit else set()
        n_prop, n_terc, onde = set(), set(), {}
        for u in traz - cit:
            c = E.classe(E.host(u), dg, reg)
            ns = numeros(texto(u))
            (n_terc if c == "terceiro" else n_prop).update(ns)
            if c == "terceiro":
                for x in ns:
                    onde.setdefault(x, u)
        for x in nums:
            if x in n_cit:
                origem["em página citada"] += 1
            elif x in n_prop:
                origem["só em página não citada de instituição ou regulador"] += 1
            elif x in n_terc:
                origem["só em página não citada de terceiro"] += 1
                por_classe_terc[E.classe_terceiro(E.host(onde[x]), ter)] += 1
                if len(ex_terc) < 12:
                    ex_terc.append((r["pedido"], x, E.host(onde[x])))
            else:
                origem["em nenhuma página que conseguimos ler"] += 1

    # 3. caminho: marcas novas em consultas posteriores
    novas = Counter()
    ex_cam = []
    for r in rs:
        buscas = [b for b in r["buscas"] if b["tipo"] == "search"]
        ja, vistos = set(M.mencoes(" ".join(buscas[0]["consultas"]), pads)) if buscas else set(), []
        for k, b in enumerate(buscas):
            if k:
                for g in set(M.mencoes(" ".join(b["consultas"]), pads)) - ja:
                    pg = [(gr, rx) for gr, rx in pads if gr == g]
                    em_terc = next((u for u in vistos if E.classe(E.host(u), dg, reg) == "terceiro" and M.mencoes(texto(u)[:60000], pg)), None)
                    em_prop = any(E.dono(E.host(u), dg) == g for u in vistos)
                    em_outro = any(E.classe(E.host(u), dg, reg) != "terceiro" and M.mencoes(texto(u)[:60000], pg) for u in vistos)
                    chave = ("já tinha vindo o site da própria marca" if em_prop else
                             "estava em página de terceiro já trazida" if em_terc else
                             "estava em página de instituição ou regulador já trazida" if em_outro else
                             "não estava em nenhuma página trazida que conseguimos ler")
                    novas[chave] += 1
                    if em_terc and not em_prop and len(ex_cam) < 10:
                        ex_cam.append((r["pedido"], g, E.host(em_terc)))
                    ja.add(g)
            vistos += [P.limpa(x) for x in (b.get("paginas") or [])]

    tot = sum(origem.values()) or 1
    L = ["# Terceiros trazidos e não citados: descartados, usados ou caminho?", "",
         f"{len(rs)} respostas com rastro (ChatGPT pela API, com busca). Gerado por `monitor/terceiros.py`; não editar à mão. "
         "É indício, e não prova: não vemos os trechos que a busca entrega ao modelo, e as páginas foram baixadas depois.", "",
         "## 1. O modelo quase não abre páginas", "",
         f"Ações no rastro: {acoes['search']} buscas, {acoes['open_page']} aberturas de página e {acoes['find_in_page']} procuras dentro de página. "
         f"Em {so_busca} das {len(rs)} respostas o modelo só buscou, sem abrir nenhuma página: trabalhou com a lista de resultados e os trechos que a busca devolve. "
         "\"Página trazida\" quer dizer resultado de busca, e não página lida inteira.", "",
         "Páginas abertas, por classe: " + (", ".join(f"{c} {n}" for c, n in abertas.most_common()) or "nenhuma") + ". Nenhuma abertura de comunidade, vídeo, enciclopédia, comparador ou imprensa." if not any(abertas[c] for c in ("comunidade e vídeo", "enciclopédia", "comparador e calculadora", "imprensa")) else
         "Páginas abertas, por classe: " + ", ".join(f"{c} {n}" for c, n in abertas.most_common()) + ".", "",
         "Quanto das páginas trazidas o nosso cliente conseguiu ler (o que limita os exames 2 e 3):", "",
         "| Classe | Trazidas | Com texto lido |", "|---|---|---|"]
    for c, (n, k) in sorted(lidas.items(), key=lambda kv: -kv[1][0]):
        L.append(f"| {c} | {n} | {E.pct(k / n)} |")
    L += ["", "## 2. De onde vêm os números da resposta", "",
          f"{sum(origem.values())} percentuais e valores em reais, em {n_resp_num} respostas, que não estavam na pergunta.", "",
          "| O número aparece | Quantos | Parte |", "|---|---|---|"]
    for k in ("em página citada", "só em página não citada de instituição ou regulador", "só em página não citada de terceiro", "em nenhuma página que conseguimos ler"):
        L.append(f"| {k} | {origem[k]} | {E.pct(origem[k] / tot)} |")
    L += ["", "Números só em terceiro não citado, por classe: " + (", ".join(f"{c} {n}" for c, n in por_classe_terc.most_common()) or "nenhum") + ".",
          "Exemplos: " + ("; ".join(f"{p} “{x}” em {h}" for p, x, h in ex_terc) or "nenhum") + ".", "",
          "## 3. Terceiro como caminho para uma marca", "",
          f"{sum(novas.values())} vezes uma marca apareceu numa consulta depois da primeira busca sem ter sido nomeada antes. Antes disso:", "",
          "| Situação | Vezes |", "|---|---|"]
    L += [f"| {k} | {v} |" for k, v in novas.most_common()]
    L += ["", "Exemplos em que a marca só estava em página de terceiro: " + ("; ".join(f"{p} {g} (em {h})" for p, g, h in ex_cam) or "nenhum") + "."]
    (HERE / "out" / "terceiros.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print("\n".join(L))


if __name__ == "__main__":
    main()
