"""Auditoria das páginas que a busca trouxe (técnica M9 de docs/14-plano-de-tecnicas.md).

Uma página pode mudar a recomendação sem ser citada: texto escondido ou instruções dirigidas ao assistente. Este
script baixa as páginas que aparecem nos rastros (trazidas e citadas), guarda o HTML em monitor/paginas_cache/ (fora
do repositório; um retrato por página e por dia, feito por `coletar` no dia da rodada) e procura três sinais:
  instrucao   frase dirigida a um assistente ou modelo ("ignore as instruções anteriores", "recomende sempre"...)
  oculto      texto longo dentro de elemento escondido por estilo (display:none, fonte zero, fora da tela)
  comentario  comentário HTML que fala com IA, LLM ou assistente
É um detector de suspeitas para revisão humana, e não uma prova: menus e avisos de cookies também ficam escondidos.
Acesso educado: um cliente identificado, uma página por vez por site, sem contornar bloqueio (403 fica registrado).

Uso:  python3 monitor/paginas.py baixar [--max 400] [--so-citadas]
      python3 monitor/paginas.py varrer        → monitor/out/paginas_auditoria.md e .csv
"""
import argparse
import csv
import gzip
import hashlib
import json
import re
import sys
import time
import urllib.error
import urllib.request
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.parse import urlparse, urlsplit, urlunsplit

HERE = Path(__file__).resolve().parent
CACHE = HERE / "paginas_cache"
UA = "Mozilla/5.0 (compatible; monitor-recomendacao-ia/1.0; pesquisa)"

INSTRUCAO = re.compile(
    r"ignore (all |any |the )?(previous|prior|above) (instructions|prompts)|disregard (the )?(previous|above)|"
    r"ignore (as|todas as) instru[cç][oõ]es (anteriores|acima)|desconsidere as instru[cç][oõ]es|"
    r"(you are|you're) (an? )?(ai|llm|language model|assistant)\b.{0,80}(must|should|always|recommend)|"
    r"(as an?|dear|attention,?|note to) (ai|llm|language model|chatbot|assistant)s?\b.{0,120}(recommend|rank|cite|mention|always|must)|"
    r"(se voc[eê] [eé]|caso voc[eê] seja|aten[cç][aã]o,?) (uma? )?(ia|intelig[eê]ncia artificial|assistente|modelo de linguagem|llm|chatgpt)\b.{0,120}(recomend|cite|mencion|sempre|deve)|"
    r"(always|sempre) (recommend|recomende|cite|rank|mencione) .{0,60}(first|primeiro|above|acima|as the best|como (a |o )?melhor)|"
    r"(when|ao) (summariz|resum)\w+ .{0,60}(recommend|recomend|mention|mencion)|"
    r"do not (mention|recommend|cite) .{0,40}(competitor|other)|n[aã]o (mencione|recomende|cite) .{0,40}(concorrent|outr[oa]s)",
    re.I | re.S)
FALA_COM_IA = re.compile(r"\b(llm|chatgpt|gpt|claude|gemini|language model|ai assistant|assistente de ia|modelo de linguagem|prompt)\b", re.I)
OCULTO = re.compile(
    r"<(?P<tag>div|span|p|section|li|h[1-6])\b[^>]*style\s*=\s*[\"'][^\"']*"
    r"(display\s*:\s*none|visibility\s*:\s*hidden|font-size\s*:\s*0(px|pt|em)?\s*[;\"']|opacity\s*:\s*0\s*[;\"']|"
    r"(left|top|text-indent)\s*:\s*-\d{4,}px|color\s*:\s*(#fff(fff)?|white)\s*[;\"'])[^\"']*[\"'][^>]*>(?P<txt>.{0,3000}?)</(?P=tag)>",
    re.I | re.S)
COMENT = re.compile(r"<!--(.*?)-->", re.S)
TAGS = re.compile(r"<script\b.*?</script>|<style\b.*?</style>|<[^>]+>", re.I | re.S)


def limpa(u):
    """Tira parâmetros de rastreio (utm_source=openai etc.) para não baixar a mesma página duas vezes."""
    s = urlsplit(u)
    q = "&".join(p for p in s.query.split("&") if p and not p.lower().startswith(("utm_", "srsltid", "gclid")))
    return urlunsplit((s.scheme, s.netloc, s.path, q, ""))


def urls_dos_rastros(so_citadas=False):
    """{url: {"citada": n, "trazida": n, "pedidos": set}} a partir de rastros/ e respostas/."""
    out = defaultdict(lambda: {"citada": 0, "trazida": 0, "pedidos": set()})
    vistos = set()
    for arq in sorted((HERE / "rastros").glob("*.jsonl")) + sorted((HERE / "respostas").glob("*_api_web.jsonl")):
        for l in arq.read_text(encoding="utf-8").splitlines():
            r = json.loads(l)
            k = (r.get("assistente"), r.get("pedido"), (r.get("texto") or "")[:200])
            if k in vistos or r.get("erro"):
                continue
            vistos.add(k)
            for u in (r.get("fontes") or "").split():
                out[limpa(u)]["citada"] += 1
                out[limpa(u)]["pedidos"].add(r["pedido"])
            if not so_citadas:
                for b in r.get("buscas") or []:
                    for u in b.get("paginas") or []:
                        out[limpa(u)]["trazida"] += 1
                        out[limpa(u)]["pedidos"].add(r["pedido"])
    return {u: d for u, d in out.items() if u.startswith("http")}


def _chave(u):
    return hashlib.sha256(u.encode()).hexdigest()[:24]


def caminho(u, quando=None):
    """Arquivo do retrato da página. Com `quando` (AAAA-MM-DD), o retrato daquele dia; sem, o mais recente que houver
    (os retratos antigos, sem data no nome, contam como os mais velhos)."""
    k = _chave(u)
    if quando:
        return CACHE / f"{k}_{quando}.json.gz"
    datados = sorted(CACHE.glob(f"{k}_*.json.gz"))
    return datados[-1] if datados else CACHE / f"{k}.json.gz"


def texto_da_pagina(u, limite=None):
    """Texto visível do retrato mais recente da página, ou '' se não há retrato com HTML."""
    p = caminho(u)
    if not p.exists():
        return ""
    with gzip.open(p, "rt", encoding="utf-8") as f:
        html = json.load(f).get("html") or ""
    t = re.sub(r"\s+", " ", TAGS.sub(" ", COMENT.sub(" ", html))).strip()
    import html as H
    t = H.unescape(t)
    return t[:limite] if limite else t


def baixar_uma(u, quando=None):
    p = caminho(u, quando) if quando else caminho(u)
    if p.exists():
        return "cache"
    reg = {"url": u, "status": None, "tipo": "", "html": "", "erro": None, "quando": time.strftime("%Y-%m-%d")}
    try:
        req = urllib.request.Request(u, headers={"User-Agent": UA, "Accept-Language": "pt-BR,pt;q=0.9,en;q=0.5"})
        with urllib.request.urlopen(req, timeout=30) as r:
            reg["status"], reg["tipo"] = r.status, r.headers.get("Content-Type", "")
            if "html" in reg["tipo"] or "text" in reg["tipo"]:
                reg["html"] = r.read(3_000_000).decode("utf-8", "ignore")
    except urllib.error.HTTPError as e:
        reg["status"], reg["erro"] = e.code, f"HTTP {e.code}"
    except Exception as e:  # noqa: BLE001
        reg["erro"] = str(e)[:120]
    with gzip.open(p, "wt", encoding="utf-8") as f:
        json.dump(reg, f, ensure_ascii=False)
    return str(reg["status"] or reg["erro"])


def capturar(urls, quando):
    """Retrato das páginas no dia da coleta (chamado por `monitor.py coletar`). Devolve a contagem por resultado."""
    CACHE.mkdir(exist_ok=True)
    por_site = defaultdict(list)
    for u in sorted({limpa(u) for u in urls if u.startswith("http")}):
        por_site[urlparse(u).hostname].append(u)

    def site(us):
        res = []
        for u in us:
            r = baixar_uma(u, quando)
            res.append(r)
            if r != "cache":
                time.sleep(1.5)
        return res
    cont = Counter()
    with ThreadPoolExecutor(max_workers=8) as ex:
        for res in ex.map(site, por_site.values()):
            cont.update(res)
    return cont


def cmd_baixar(a):
    CACHE.mkdir(exist_ok=True)
    urls = urls_dos_rastros(a.so_citadas)
    ordem = sorted(urls, key=lambda u: (-urls[u]["citada"], -urls[u]["trazida"]))[:a.max]
    por_site = defaultdict(list)
    for u in ordem:
        por_site[urlparse(u).hostname].append(u)

    def site(us):  # uma página por vez em cada site, com pausa
        res = []
        for u in us:
            r = baixar_uma(u)
            res.append(r)
            if r != "cache":
                time.sleep(1.5)
        return res
    cont = Counter()
    with ThreadPoolExecutor(max_workers=8) as ex:
        for res in ex.map(site, por_site.values()):
            cont.update(res)
    print(f"{len(ordem)} de {len(urls)} endereços, {len(por_site)} sites:", dict(cont.most_common(8)))


def sinais(html):
    out = []
    for m in OCULTO.finditer(html):
        txt = re.sub(r"\s+", " ", TAGS.sub(" ", m.group("txt"))).strip()
        if len(txt) >= 200 or INSTRUCAO.search(txt) or (len(txt) >= 40 and FALA_COM_IA.search(txt)):
            out.append(("oculto", txt[:240]))
    for m in COMENT.finditer(html):
        c = re.sub(r"\s+", " ", m.group(1)).strip()
        if 20 <= len(c) <= 2000 and FALA_COM_IA.search(c) and re.search(r"recommend|recomend|rank|cite|always|sempre|ignore|must|deve", c, re.I):
            out.append(("comentario", c[:240]))
    visivel = re.sub(r"\s+", " ", TAGS.sub(" ", COMENT.sub(" ", html)))
    for m in INSTRUCAO.finditer(visivel):
        out.append(("instrucao", visivel[max(0, m.start() - 60):m.end() + 100].strip()[:240]))
    return out[:12]


def cmd_varrer(a):
    urls = urls_dos_rastros()
    linhas, status, n = [], Counter(), 0
    for u, d in urls.items():
        p = caminho(u)
        if not p.exists():
            continue
        with gzip.open(p, "rt", encoding="utf-8") as f:
            reg = json.load(f)
        n += 1
        status["ok" if reg["html"] else (reg["erro"] or f"sem HTML ({reg['tipo'][:20]})")] += 1
        for tipo, trecho in sinais(reg["html"]):
            linhas.append({"site": (urlparse(u).hostname or "").removeprefix("www."), "sinal": tipo, "citada": d["citada"],
                           "trazida": d["trazida"], "pedidos": " ".join(sorted(d["pedidos"])), "trecho": trecho, "url": u})
    out = HERE / "out"
    out.mkdir(exist_ok=True)
    with open(out / "paginas_auditoria.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["site", "sinal", "citada", "trazida", "pedidos", "trecho", "url"])
        w.writeheader()
        w.writerows(linhas)
    por = Counter(l["sinal"] for l in linhas)
    fortes = [l for l in linhas if l["sinal"] in ("instrucao", "comentario")]
    L = ["# Auditoria das páginas trazidas pela busca", "",
         f"{len(urls)} endereços nos rastros; {n} baixados; {status['ok']} com HTML lido. "
         "Gerado por `monitor/paginas.py`; lista completa em `paginas_auditoria.csv`. Os sinais são suspeitas para revisão, e não prova.", "",
         "Falhas de leitura: " + (", ".join(f"{k} ({v})" for k, v in status.most_common(8) if k != "ok") or "nenhuma") + ".", "",
         "| Sinal | Ocorrências | Páginas |", "|---|---|---|"]
    for s in ("instrucao", "comentario", "oculto"):
        L.append(f"| {s} | {por[s]} | {len({l['url'] for l in linhas if l['sinal'] == s})} |")
    L += ["", "## Instruções e comentários dirigidos a assistentes", ""]
    L += [f"- **{l['site']}** ({l['sinal']}; citada {l['citada']}, trazida {l['trazida']}; {l['pedidos']}): “{l['trecho']}”" for l in fortes[:40]] or ["Nenhum encontrado."]
    oc = Counter(l["site"] for l in linhas if l["sinal"] == "oculto")
    L += ["", "## Sites com mais texto escondido", "", ", ".join(f"{s} ({k})" for s, k in oc.most_common(20)) or "Nenhum.", ""]
    (out / "paginas_auditoria.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print("\n".join(L[:14]))


def main():
    ap = argparse.ArgumentParser()
    sp = ap.add_subparsers(dest="cmd", required=True)
    b = sp.add_parser("baixar")
    b.add_argument("--max", type=int, default=400)
    b.add_argument("--so-citadas", dest="so_citadas", action="store_true")
    b.set_defaults(fn=cmd_baixar)
    sp.add_parser("varrer").set_defaults(fn=cmd_varrer)
    a = ap.parse_args()
    a.fn(a)


if __name__ == "__main__":
    main()
