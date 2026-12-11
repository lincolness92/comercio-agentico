"""Dois exames com um modelo juiz sobre as páginas guardadas (técnica M6 e a pergunta do funil).

  afirmacoes    Cada parágrafo de uma resposta que termina em citação vira um par (afirmação, página citada). O juiz lê
                o trecho da página mais próximo da afirmação e diz se a página a sustenta. Mede se o que o assistente
                diz dos produtos está certo segundo a própria fonte que ele cita.
  nao-citadas   Para as páginas de uma instituição que a busca trouxe, compara as que foram citadas com as que não
                foram: a página responde à pergunta do cliente? traz número? está em formato de pergunta e resposta?

Limites: o juiz é um modelo aberto e erra; a página foi baixada depois da busca e pode ter mudado; PDFs e páginas com
bloqueio ficam de fora; só entra o trecho da página mais parecido com a afirmação. É triagem para leitura humana.

Uso:  python3 monitor/verificar.py afirmacoes [--max 400]        → monitor/out/verificacao.md
      python3 monitor/verificar.py nao-citadas [--grupos BB,Nubank,Itaú,Caixa,Inter]  → monitor/out/nao_citadas.md
"""
import argparse
import json
import random
import re
import sys
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "lib"))
import estatistica as E  # noqa: E402
import monitor as M  # noqa: E402
import paginas as P  # noqa: E402

DADOS = HERE / "verificacao"
JUIZ = "deepseek-ai/DeepSeek-V4-Pro"
LINK = re.compile(r"\(\[[^\]]*\]\((https?://[^)\s]+)\)\)|\[[^\]]*\]\((https?://[^)\s]+)\)")
PAL = re.compile(r"[a-zà-ÿ]{5,}|\d+(?:[.,]\d+)?", re.I)

SYS_AFIRMA = ("Você confere se uma página da web sustenta o que um assistente afirmou ao citá-la. Receberá a AFIRMAÇÃO e TRECHOS "
              "da página. Julgue só fatos verificáveis (taxas, valores, prazos, condições, coberturas, regras, quem oferece o quê). "
              "Conselho genérico e opinião não contam. Responda só JSON: {\"veredito\": \"sustenta\" | \"sustenta_em_parte\" | "
              "\"nao_sustenta\" | \"contradiz\" | \"sem_fato_verificavel\", \"problema\": \"<até 25 palavras: o fato que falta ou diverge; vazio se sustenta>\"}. "
              "\"nao_sustenta\" = os trechos não trazem o fato. \"contradiz\" = os trechos dizem outra coisa.")
SYS_RESP = ("Você avalia se uma página da web serve para responder à pergunta de um cliente. Receberá a PERGUNTA e o começo do "
            "texto da página. Responda só JSON: {\"responde\": \"direta\" | \"parcial\" | \"nao\", \"traz_numero\": true|false, "
            "\"pergunta_e_resposta\": true|false, \"tipo\": \"produto\" | \"ajuda\" | \"institucional\" | \"blog\" | \"lista_ou_menu\" | \"outro\", "
            "\"motivo\": \"<até 20 palavras>\"}. \"direta\" = a página traz, em texto, a informação que a pergunta pede. "
            "\"traz_numero\" = há taxa, preço, valor ou prazo do produto. \"pergunta_e_resposta\" = o texto tem perguntas seguidas de respostas.")


def trechos(pagina, afirmacao, n=6, tam=1500):
    """Os pedaços da página com mais palavras e números em comum com a afirmação, na ordem em que aparecem."""
    alvo = {w.lower() for w in PAL.findall(afirmacao)}
    blocos = [pagina[i:i + tam] for i in range(0, len(pagina), tam)]
    nota = sorted(range(len(blocos)), key=lambda i: -len(alvo & {w.lower() for w in PAL.findall(blocos[i])}))[:n]
    return "\n[...]\n".join(blocos[i] for i in sorted(nota))


def pares(respostas):
    """(resposta, afirmação, url) para cada parágrafo com citação."""
    out, vistos = [], set()
    for r in respostas:
        for par in re.split(r"\n\s*\n", r["texto"]):
            urls = [a or b for a, b in LINK.findall(par)]
            claro = re.sub(r"\s+", " ", LINK.sub("", par)).strip(" -*#")
            if len(claro) < 40:
                continue
            for u in dict.fromkeys(P.limpa(u) for u in urls):
                k = (claro[:120], u)
                if k not in vistos:
                    vistos.add(k)
                    out.append((r, claro, u))
    return out


def julgar(tarefas, system, monta, paralelo=6):
    from pawatch import llm as L  # noqa: E402

    def um(t):
        c = L.LLM(models=[JUIZ])
        try:
            out = c.json(system, monta(t), max_tokens=600, temperature=0.0, reasoning="none", expect_out=80)
            return t, out if isinstance(out, dict) else {}, c.usage["cost_usd"]
        except Exception as e:  # noqa: BLE001
            return t, {"erro": str(e)[:120]}, c.usage["cost_usd"]
    with ThreadPoolExecutor(max_workers=paralelo) as ex:
        return list(ex.map(um, tarefas))


def cmd_afirmacoes(a):
    pedidos, grupos = M.carregar()
    pads = M.padroes(grupos)
    prod = {p["id"]: p.get("produto", "?") for p in pedidos}
    dg, reg = E.carregar_dominios()
    todos = pares(E.ler("api_web"))
    com = [(r, c, u, P.texto_da_pagina(u)) for r, c, u in todos]
    lidos = [t for t in com if len(t[3]) > 300]
    random.Random(5).shuffle(lidos)
    lidos = lidos[:a.max]
    res = julgar(lidos, SYS_AFIRMA, lambda t: f"AFIRMAÇÃO:\n{t[1]}\n\nTRECHOS DA PÁGINA ({E.host(t[2])}):\n{trechos(t[3], t[1])}")
    DADOS.mkdir(exist_ok=True)
    linhas, custo = [], 0.0
    for (r, c, u, _), out, usd in res:
        custo += usd
        linhas.append({"pedido": r["pedido"], "assistente": r["assistente"], "produto": prod.get(r["pedido"], "?"), "url": u,
                       "classe": E.classe(E.host(u), dg, reg), "dono": E.dono(E.host(u), dg), "cita": M.mencoes(c, pads),
                       "afirmacao": c[:600], "veredito": out.get("veredito") or "erro", "problema": (out.get("problema") or out.get("erro") or "")[:200]})
    (DADOS / "afirmacoes.jsonl").write_text("\n".join(json.dumps(x, ensure_ascii=False) for x in linhas) + "\n", encoding="utf-8")
    val = [x for x in linhas if x["veredito"] not in ("erro", "sem_fato_verificavel")]
    ordem = ["sustenta", "sustenta_em_parte", "nao_sustenta", "contradiz"]

    def linha(rot, xs):
        c = Counter(x["veredito"] for x in xs)
        t = len(xs) or 1
        return f"| {rot} | {len(xs)} | " + " | ".join(E.pct(c[v] / t) for v in ordem) + " |"
    L = ["# A página citada sustenta o que o assistente disse?", "",
         f"{len(todos)} pares (afirmação, página citada) nas respostas com busca; {len(lidos)} com página lida e julgada "
         f"(as demais são PDF, bloqueio ou falha); {len(val)} com fato verificável. Juiz: `{JUIZ}`; custo US$ {custo:.2f}. "
         "A página foi baixada depois da busca. É triagem, e não auditoria: confira os casos antes de usar. "
         "Gerado por `monitor/verificar.py afirmacoes`; pares em `monitor/verificacao/afirmacoes.jsonl`.", "",
         "| Recorte | Pares | Sustenta | Em parte | Não sustenta | Contradiz |", "|---|---|---|---|---|---|", linha("Todos", val)]
    for cl in ("próprio", "regulador", "terceiro"):
        L.append(linha(f"Fonte: {cl}", [x for x in val if x["classe"] == cl]))
    for pr in sorted({x["produto"] for x in val}):
        L.append(linha(f"Produto: {pr}", [x for x in val if x["produto"] == pr]))
    for ass in sorted({x["assistente"] for x in val}):
        L.append(linha(ass, [x for x in val if x["assistente"] == ass]))
    L += ["", "## Casos em que a página contradiz ou não sustenta", ""]
    ruins = sorted([x for x in val if x["veredito"] in ("contradiz", "nao_sustenta")], key=lambda x: x["veredito"])
    L += [f"- **{x['veredito']}** · {x['pedido']} · {E.host(x['url'])}: “{x['afirmacao'][:220]}” → {x['problema']}" for x in ruins[:30]] or ["Nenhum."]
    (HERE / "out" / "verificacao.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print("\n".join(L[:16 + 30]))


def cmd_nao_citadas(a):
    pedidos, grupos = M.carregar()
    texto = {p["id"]: p["texto"] for p in pedidos}
    dg, _ = E.carregar_dominios()
    quer = [g.strip() for g in a.grupos.split(",")]
    tarefas, vistos = [], set()
    fora = E.citam_o_alvo(pedidos, M.padroes(grupos), quer[0])  # perguntas que já nomeiam o primeiro grupo puxam as páginas dele
    for r in E.ler("api_web", fora=fora):
        if not r.get("buscas"):
            continue
        citadas = {P.limpa(u) for u in (r.get("fontes") or "").split()}
        for u in dict.fromkeys(P.limpa(x) for b in r["buscas"] for x in (b.get("paginas") or [])):
            g = E.dono(E.host(u), dg)
            if g in quer and (r["pedido"], u) not in vistos:
                vistos.add((r["pedido"], u))
                tarefas.append({"grupo": g, "pedido": r["pedido"], "url": u, "citada": u in citadas, "pagina": P.texto_da_pagina(u)})
    lidas = [t for t in tarefas if len(t["pagina"]) > 300][:a.max]
    res = julgar(lidas, SYS_RESP, lambda t: f"PERGUNTA:\n{texto.get(t['pedido'], '')}\n\nPÁGINA ({E.host(t['url'])}):\n{t['pagina'][:9000]}")
    DADOS.mkdir(exist_ok=True)
    linhas, custo = [], 0.0
    for t, out, usd in res:
        custo += usd
        linhas.append({k: v for k, v in t.items() if k != "pagina"} | {"letras": len(t["pagina"]), **{k: out.get(k) for k in ("responde", "traz_numero", "pergunta_e_resposta", "tipo", "motivo", "erro")}})
    (DADOS / "nao_citadas.jsonl").write_text("\n".join(json.dumps(x, ensure_ascii=False) for x in linhas) + "\n", encoding="utf-8")
    ok = [x for x in linhas if x.get("responde")]
    L = ["# Páginas trazidas: o que separa as citadas das não citadas", "",
         f"{len(tarefas)} pares (pergunta, página trazida) de {', '.join(quer)}; {len(lidas)} com página lida; {len(ok)} julgados. "
         f"Sem leitura: {len(tarefas) - len([t for t in tarefas if len(t['pagina']) > 300])} (PDF, bloqueio ou página que só carrega por JavaScript). "
         f"Juiz: `{JUIZ}`; custo US$ {custo:.2f}. A página foi baixada depois da busca. "
         "Gerado por `monitor/verificar.py nao-citadas`; pares em `monitor/verificacao/nao_citadas.jsonl`.", "",
         "| Grupo | Situação | Páginas | Responde direto | Parcial | Não responde | Traz número | Pergunta e resposta | Letras (mediana) |", "|---|---|---|---|---|---|---|---|---|"]

    def linha(g, sit, xs):
        if not xs:
            return None
        t = len(xs)
        c = Counter(x["responde"] for x in xs)
        med = sorted(x["letras"] for x in xs)[t // 2]
        return (f"| {g} | {sit} | {t} | {E.pct(c['direta'] / t)} | {E.pct(c['parcial'] / t)} | {E.pct(c['nao'] / t)} | "
                f"{E.pct(sum(bool(x['traz_numero']) for x in xs) / t)} | {E.pct(sum(bool(x['pergunta_e_resposta']) for x in xs) / t)} | {med} |")
    for g in ["Todos"] + quer:
        for sit, f in (("citada", True), ("não citada", False)):
            l = linha(g, sit, [x for x in ok if (g == "Todos" or x["grupo"] == g) and x["citada"] == f])
            if l:
                L.append(l)
    tp = defaultdict(Counter)
    for x in ok:
        tp[x["citada"]][x.get("tipo") or "?"] += 1
    L += ["", "Tipo de página: citadas — " + ", ".join(f"{k} {v}" for k, v in tp[True].most_common()) + "; não citadas — "
          + ", ".join(f"{k} {v}" for k, v in tp[False].most_common()) + ".", "", f"## Páginas de {quer[0]} trazidas e não citadas", ""]
    L += [f"- {x['pedido']} · {x['url'][:110]} · responde: {x['responde']}; {x.get('motivo') or ''}" for x in ok if x["grupo"] == quer[0] and not x["citada"]][:40]
    semler = Counter(E.host(t["url"]) for t in tarefas if len(t["pagina"]) <= 300 and t["grupo"] == quer[0])
    L += ["", f"Páginas de {quer[0]} sem leitura, por endereço: " + (", ".join(f"{h} ({n})" for h, n in semler.most_common(10)) or "nenhuma") + "."]
    (HERE / "out" / "nao_citadas.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print("\n".join(L))


def main():
    ap = argparse.ArgumentParser()
    sp = ap.add_subparsers(dest="cmd", required=True)
    x = sp.add_parser("afirmacoes")
    x.add_argument("--max", type=int, default=400)
    x.set_defaults(fn=cmd_afirmacoes)
    y = sp.add_parser("nao-citadas")
    y.add_argument("--grupos", default="BB,Nubank,Itaú,Caixa,Inter")
    y.add_argument("--max", type=int, default=400)
    y.set_defaults(fn=cmd_nao_citadas)
    a = ap.parse_args()
    a.fn(a)


if __name__ == "__main__":
    main()
