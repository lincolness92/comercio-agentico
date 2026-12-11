"""Quanto texto de cada site chega ao Common Crawl, o rastreio aberto mais usado para treinar modelos.

O Common Crawl guarda o HTML como o servidor entrega, sem executar JavaScript. Para uma amostra de páginas de cada
site no rastreio CC-MAIN-2026-47, este script baixa o registro guardado (pedido de faixa ao arquivo público) e mede o
texto visível no HTML e o texto que está só em atributos de componentes. Página montada por JavaScript chega quase
vazia. Isto mede o que está no rastreio; o que cada laboratório faz com ele (e se usa outros rastreios) não é público.

Uso:  python3 dados-abertos/cc_texto.py site1 site2 ... [--n 25]    → dados-abertos/out/cc_texto.md
O índice público cai com frequência (502/504): os sites que falharem ficam marcados, rode de novo.
"""
import gzip
import io
import json
import random
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "monitor"))
import paginas as P  # noqa: E402

IDX = "https://index.commoncrawl.org/CC-MAIN-2026-47-index"
UA = {"User-Agent": "estudo-cobertura/1.0"}


def get(url, headers=None, tent=4):
    err = ""
    for t in range(tent):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={**UA, **(headers or {})}), timeout=90) as r:
                return r.read()
        except Exception as e:  # noqa: BLE001
            err = str(e)
            time.sleep(5 + 5 * t)
    raise RuntimeError(err[:80])


def registros(site, n, rng):
    q = IDX + "?" + urllib.parse.urlencode({"url": site, "matchType": "domain", "output": "json", "filter": ["status:200", "mime:text/html"], "limit": "3000"}, doseq=True)
    linhas = [json.loads(l) for l in get(q).decode("utf-8", "ignore").splitlines() if l.startswith("{")]
    vistos, unicos = set(), []
    for l in linhas:
        if l["url"] not in vistos:
            vistos.add(l["url"])
            unicos.append(l)
    rng.shuffle(unicos)
    return unicos[:n], len(unicos)


def html_do_registro(l):
    a, b = int(l["offset"]), int(l["offset"]) + int(l["length"]) - 1
    bruto = get("https://data.commoncrawl.org/" + l["filename"], {"Range": f"bytes={a}-{b}"})
    warc = gzip.GzipFile(fileobj=io.BytesIO(bruto)).read()
    partes = warc.split(b"\r\n\r\n", 2)  # cabeçalho WARC, cabeçalho HTTP, corpo
    return partes[2].decode("utf-8", "ignore") if len(partes) == 3 else ""


def main():
    args = sys.argv[1:]
    n = 25
    if "--n" in args:
        i = args.index("--n")
        n = int(args[i + 1])
        del args[i:i + 2]
    rng = random.Random(11)
    L = ["# Quanto texto de cada site chega ao Common Crawl", "",
         f"Rastreio CC-MAIN-2026-47, amostra de até {n} páginas HTML por site, sorteadas. \"Visível\" = texto do corpo do HTML, sem executar "
         "JavaScript. \"Em atributos\" = texto que só aparece dentro de atributos de componentes (o navegador mostra; um extrator de texto comum não pega). "
         "Gerado por `dados-abertos/cc_texto.py`.", "",
         "| Site | Páginas no rastreio | Amostra lida | Quase sem texto visível (<400 letras) | Mediana visível | Mediana em atributos |", "|---|---|---|---|---|---|"]
    for site in args:
        try:
            regs, total = registros(site, n, rng)
        except Exception as e:  # noqa: BLE001
            L.append(f"| {site} | índice falhou ({e}) | — | — | — | — |")
            print(L[-1])
            continue
        vis, atr = [], []
        for l in regs:
            try:
                h = html_do_registro(l)
            except Exception:  # noqa: BLE001
                continue
            if len(h) < 500:
                continue
            vis.append(len(P._texto_visivel(h)))
            atr.append(len(P._texto_de_atributos(h)))
            time.sleep(0.3)
        if not vis:
            L.append(f"| {site} | {total} | 0 | — | — | — |")
        else:
            k = sum(v < 400 for v in vis)
            L.append(f"| {site} | {total} | {len(vis)} | {k} ({100 * k // len(vis)}%) | {sorted(vis)[len(vis) // 2]} | {sorted(atr)[len(atr) // 2]} |")
        print(L[-1])
        time.sleep(3)
    (HERE / "out").mkdir(exist_ok=True)
    (HERE / "out" / "cc_texto.md").write_text("\n".join(L) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
