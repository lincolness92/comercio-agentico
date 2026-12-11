"""O que o robots.txt de cada site diz aos robôs de IA, e se o site responde a um cliente comum (técnica M8).

Para cada site: lê /robots.txt e testa, com o analisador da biblioteca padrão, se cada robô pode ler a página inicial.
Três famílias de robô: treino (GPTBot, ClaudeBot, Google-Extended, CCBot), busca (OAI-SearchBot, Claude-SearchBot,
PerplexityBot, Bingbot, Googlebot) e a pedido do usuário (ChatGPT-User, Claude-User, Perplexity-User).
Também registra a resposta da página inicial a um cliente comum identificado: 403 ou desafio indica bloqueio na borda
(CDN), que o robots.txt não mostra. Não nos passamos por nenhum robô e não contornamos bloqueio.

Uso:  python3 dados-abertos/robots_ia.py [site1 site2 ...]   (padrão: os sites de monitor/dominios.json)
Grava dados-abertos/out/robots_ia.md e .csv.
"""
import csv
import json
import sys
import time
import urllib.error
import urllib.request
import urllib.robotparser
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
UA = "Mozilla/5.0 (compatible; monitor-recomendacao-ia/1.0; pesquisa)"
ROBOS = {"treino": ["GPTBot", "ClaudeBot", "Google-Extended", "CCBot"],
         "busca": ["OAI-SearchBot", "Claude-SearchBot", "PerplexityBot", "Bingbot", "Googlebot"],
         "usuario": ["ChatGPT-User", "Claude-User", "Perplexity-User"]}
TODOS = [r for g in ROBOS.values() for r in g]


def pega(url):
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=25) as r:
            return r.status, r.read(600_000).decode("utf-8", "ignore"), r.headers
    except urllib.error.HTTPError as e:
        return e.code, "", e.headers
    except Exception as e:  # noqa: BLE001
        return None, str(e)[:80], {}


def site(d):
    out = {"site": d, "robots_status": None, "home_status": None, "borda": "", "cita_ia": "", "llms_txt": None}
    st, txt, _ = pega(f"https://{d}/robots.txt")
    if st is None:
        st, txt, _ = pega(f"https://www.{d}/robots.txt")
    out["robots_status"] = st if st is not None else txt
    rp = urllib.robotparser.RobotFileParser()
    rp.parse(txt.splitlines() if st == 200 and "<html" not in txt[:300].lower() else [])
    baixo = txt.lower() if st == 200 else ""
    out["cita_ia"] = " ".join(r for r in TODOS if r.lower() in baixo and r not in ("Bingbot", "Googlebot"))
    for r in TODOS:
        out[r] = "sim" if rp.can_fetch(r, f"https://{d}/") else "não"
    hs, _, hh = pega(f"https://{d}/")
    out["home_status"] = hs
    out["borda"] = (hh.get("Server") or "")[:30] if hh else ""
    ls, lt, lh = pega(f"https://{d}/llms.txt")
    out["llms_txt"] = "sim" if ls == 200 and "html" not in (lh.get("Content-Type") or "") and lt.strip() else "não"
    time.sleep(0.5)
    return out


def main():
    sites = sys.argv[1:]
    if not sites:
        g = json.loads((HERE.parent / "monitor" / "dominios.json").read_text())["grupos"]
        sites = [r for regras in g.values() for r in regras[:1] if "." in r]
    with ThreadPoolExecutor(max_workers=8) as ex:
        linhas = list(ex.map(site, sites))
    out = HERE / "out"
    out.mkdir(exist_ok=True)
    campos = ["site", "robots_status", "home_status", "borda", "llms_txt", "cita_ia"] + TODOS
    with open(out / "robots_ia.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=campos)
        w.writeheader()
        w.writerows(linhas)

    def grupo(l, g):
        if l["robots_status"] not in (200, 404):  # sem ler o arquivo não dá para dizer o que ele permite
            return "não lido"
        ns = [r for r in ROBOS[g] if l[r] == "não"]
        return "todos podem" if not ns else ("nenhum pode" if len(ns) == len(ROBOS[g]) else "barra " + ", ".join(ns))
    L = ["# robots.txt e robôs de IA", "",
         f"{len(linhas)} sites, lidos em {time.strftime('%d/%m/%Y')}. 'Página inicial' é a resposta a um cliente comum identificado: "
         "403 ou 5xx indica bloqueio na borda, que o robots.txt não mostra e que pode valer também para robôs de IA. "
         "Gerado por `dados-abertos/robots_ia.py`; tabela completa em `robots_ia.csv`.", "",
         "| Site | robots.txt | Página inicial | Servidor | Treino | Busca | A pedido do usuário | Cita robô de IA | llms.txt |", "|---|---|---|---|---|---|---|---|---|"]
    for l in sorted(linhas, key=lambda x: x["site"]):
        L.append(f"| {l['site']} | {l['robots_status']} | {l['home_status']} | {l['borda'] or '—'} | {grupo(l, 'treino')} | {grupo(l, 'busca')} | "
                 f"{grupo(l, 'usuario')} | {l['cita_ia'] or '—'} | {l['llms_txt']} |")
    bloq = [l["site"] for l in linhas if l["home_status"] in (403, 429, 503) or l["home_status"] is None]
    L += ["", f"Sites que não responderam 200 ao cliente comum ({len(bloq)}): " + (", ".join(sorted(bloq)) or "nenhum") + ".",
          f"Sites com llms.txt: " + (", ".join(sorted(l['site'] for l in linhas if l['llms_txt'] == 'sim')) or "nenhum") + "."]
    (out / "robots_ia.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print("\n".join(L))


if __name__ == "__main__":
    main()
