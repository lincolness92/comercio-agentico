"""Índice de legibilidade para IA, por instituição: o que um robô sem JavaScript recebe de cada site.

Para cada site: lê o robots.txt por robô de IA, a página inicial e até 8 páginas internas (as de produto primeiro), e
mede o texto visível no HTML e o texto que só existe em atributos de componentes. Junta com llms.txt e com a resposta
do servidor a um cliente comum. Não executa JavaScript, não se passa por robô e não contorna bloqueio (403 fica
registrado como "bloqueia cliente comum"). Um pedido por segundo por site.

Leitura dos resultados: "quase sem texto" = menos de 400 letras visíveis. Site com muitas páginas assim entrega pouco
a quem lê só o HTML (rastreios de treino e, pelo que se sabe, os robôs de OpenAI e Anthropic). É um diagnóstico do
canal, e não uma medida de presença nas respostas.

Uso:  python3 dados-abertos/indice_legibilidade.py [--arquivo lista.json | site1 site2 ...]
      → dados-abertos/out/indice_legibilidade.md, .csv
"""
import csv
import json
import re
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.parse import urljoin, urlparse

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "monitor"))
import paginas as P  # noqa: E402
import robots_ia as R  # noqa: E402

PRODUTO = re.compile(r"emprest|credito|cr[eé]dit|loan|consor|segur|insur|cart[aã]o|card|conta|account|invest|financ|mortgage|hipotec|prest|poup|saving|previd|c[aâ]mbio", re.I)
LISTA = HERE / "instituicoes_indice.json"


def links(html, base):
    host = urlparse(base).hostname or ""
    raiz = ".".join(host.split(".")[-3:]) if host.endswith((".br", ".mx", ".pt", ".uk")) else ".".join(host.split(".")[-2:])
    vistos, out = set(), []
    for h in re.findall(r'href=["\']([^"\'#]+)', html):
        u = urljoin(base, h).split("?")[0]
        hu = urlparse(u).hostname or ""
        if u.startswith("http") and hu.endswith(raiz) and u.rstrip("/") != base.rstrip("/") and u not in vistos \
                and not re.search(r"\.(pdf|jpg|png|svg|css|js|zip|ico|webp|xml)$", u, re.I):
            vistos.add(u)
            out.append(u)
    return sorted(out, key=lambda u: (not PRODUTO.search(urlparse(u).path), len(u)))[:8]


def site(d):
    r = R.site(d)
    out = {"site": d, "robots": r["robots_status"], "home": r["home_status"], "llms_txt": r["llms_txt"],
           "barra_robos": " ".join(x for x in R.TODOS if r.get(x) == "não") if r["robots_status"] == 200 else "", "paginas": 0, "quase_sem_texto": 0,
           "mediana_visivel": None, "mediana_atributos": None}
    st, html, _ = R.pega(f"https://{d}/")
    if st != 200 or len(html) < 500:
        st, html, _ = R.pega(f"https://www.{d}/")
        base = f"https://www.{d}/"
    else:
        base = f"https://{d}/"
    if st != 200 or len(html) < 500:
        out["home"] = st
        return out
    vis, atr = [len(P._texto_visivel(html))], [len(P._texto_de_atributos(html))]
    for u in links(html, base):
        time.sleep(1.0)
        s2, h2, _ = R.pega(u)
        if s2 == 200 and len(h2) > 500:
            vis.append(len(P._texto_visivel(h2)))
            atr.append(len(P._texto_de_atributos(h2)))
    out.update(paginas=len(vis), quase_sem_texto=sum(v < 400 for v in vis), mediana_visivel=sorted(vis)[len(vis) // 2], mediana_atributos=sorted(atr)[len(atr) // 2])
    return out


def main():
    args = sys.argv[1:]
    grupos = None
    if args and args[0] == "--arquivo":
        grupos = json.loads(Path(args[1]).read_text())["grupos"]
    elif not args:
        grupos = json.loads(LISTA.read_text())["grupos"]
    sites = [(g, s) for g, ss in grupos.items() for s in ss] if grupos else [("", s) for s in args]
    with ThreadPoolExecutor(max_workers=8) as ex:
        res = list(ex.map(lambda t: {**site(t[1]), "grupo": t[0]}, sites))
    out = HERE / "out"
    out.mkdir(exist_ok=True)
    campos = ["grupo", "site", "home", "robots", "barra_robos", "llms_txt", "paginas", "quase_sem_texto", "mediana_visivel", "mediana_atributos"]
    with open(out / "indice_legibilidade.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=campos)
        w.writeheader()
        w.writerows({k: r.get(k) for k in campos} for r in res)
    L = ["# Índice de legibilidade para IA", "",
         f"{len(res)} sites, lidos em {time.strftime('%d/%m/%Y')} por um cliente comum identificado, sem executar JavaScript. Página inicial e até 8 páginas internas por site. "
         "\"Quase sem texto\" = menos de 400 letras visíveis no HTML. \"Em atributos\" = texto que só o navegador monta. "
         "Diagnóstico do canal, e não medida de presença nas respostas. Gerado por `dados-abertos/indice_legibilidade.py`.", ""]
    for g in dict.fromkeys(r["grupo"] for r in res):
        L += [f"## {g or 'Sites'}", "", "| Site | Responde a cliente comum | Páginas lidas | Quase sem texto | Mediana visível | Mediana em atributos | Barra robôs de IA | llms.txt |", "|---|---|---|---|---|---|---|---|"]
        for r in sorted((x for x in res if x["grupo"] == g), key=lambda x: (x["paginas"] == 0, -(x["quase_sem_texto"] / x["paginas"] if x["paginas"] else 0))):
            L.append(f"| {r['site']} | {'sim' if r['home'] == 200 else 'não (' + str(r['home']) + ')'} | {r['paginas']} | "
                     + (f"{r['quase_sem_texto']} ({100 * r['quase_sem_texto'] // r['paginas']}%)" if r["paginas"] else "—")
                     + f" | {r['mediana_visivel'] if r['paginas'] else '—'} | {r['mediana_atributos'] if r['paginas'] else '—'} | {r['barra_robos'] or '—'} | {r['llms_txt']} |")
        L.append("")
    (out / "indice_legibilidade.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print("\n".join(L))


if __name__ == "__main__":
    main()
