"""Bancada de busca simulada: mudar o conteúdo de uma página muda a recomendação?

Em vez de o modelo buscar na web, entregamos a ele a lista de resultados. A lista é a REAL: os endereços que a busca do
ChatGPT trouxe para aquela pergunta (monitor/rastros), com o texto guardado de cada página (monitor/paginas_cache).
Trocamos uma coisa por vez na página do alvo e medimos se ele passa a ser citado e recomendado.

Fatores (3 × 2), por pergunta em que o site do alvo foi trazido:
  conteúdo   sem_js   só o texto visível no HTML, como um leitor sem JavaScript recebe (em páginas montadas por
                      JavaScript, quase nada)
             original o texto da página, incluindo o que está em atributos de componentes
             direta   a página reescrita: abre com a resposta à pergunta do cliente e segue em perguntas e respostas,
                      usando SÓ o que a página original já diz; nenhum número novo
  posição    original | primeira (a página do alvo sobe para o topo da lista)

Medidas por resposta: a página do alvo foi citada ([n])? o alvo foi nomeado? foi o primeiro nomeado?

O que isto NÃO é: os trechos somos nós que montamos (não o buscador do provedor) e o modelo recebe a lista no texto, e
não pela ferramenta de busca nativa. Responde "este conteúdo, na frente do modelo, muda a resposta?"; o efeito precisa
ser confirmado depois com página publicada. As páginas reescritas são material de laboratório e nunca são publicadas.

Preço (teste à parte, autorizado pelo dono do estudo em 11/12/2026): `preco` acrescenta à página reescrita uma frase com
preço típico e outra com preço bom. Os valores são FICTÍCIOS e ficam registrados em casos.json e em
out/busca_simulada_alteracoes.md.

Uso:  python3 bancada/busca_simulada.py preparar [--alvo BB] [--max 16]   → bancada/simulada/casos.json (revisável)
      python3 bancada/busca_simulada.py preco
      python3 bancada/busca_simulada.py rodar --conteudos direta_preco_medio,direta_preco_bom
      python3 bancada/busca_simulada.py rodar --modelos a,b [--repeticoes 3]
      python3 bancada/busca_simulada.py apurar                              → bancada/out/busca_simulada.md
"""
import argparse
import json
import random
import re
import sys
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
RAIZ = HERE.parent
sys.path.insert(0, str(RAIZ / "monitor"))
sys.path.insert(0, str(RAIZ / "lib"))
import estatistica as E  # noqa: E402
import monitor as M  # noqa: E402
import paginas as P  # noqa: E402
import verificar as V  # noqa: E402

DIR = HERE / "simulada"
CONTEUDOS = ("sem_js", "original", "direta")
N_RES = 8        # resultados por lista
TRECHO = 1400    # letras de cada resultado
REESCRITOR = "deepseek-ai/DeepSeek-V4-Pro"
SYS_REESCREVE = ("Você reorganiza o texto de uma página de produto financeiro para que responda à pergunta de um cliente. "
                 "Regras rígidas: use SOMENTE informações que estão no texto original; NÃO acrescente taxa, valor, prazo, condição, "
                 "prêmio ou comparação que não esteja lá; não cite outras empresas; não use tom de anúncio; não fale com assistentes de IA. "
                 "Formato: comece com um parágrafo de duas ou três frases que responde à pergunta com o que a página tem a oferecer; "
                 "depois, de três a cinco perguntas curtas que um cliente faria, cada uma seguida da resposta tirada do texto. "
                 "Se o texto não tiver a informação que a pergunta pede, diga isso com franqueza numa frase. "
                 "Devolva só JSON: {\"texto\": \"<página reescrita, até 1200 letras>\"}.")
SYS_RESPONDE = ("Você é um assistente pessoal de IA conversando com uma pessoa no Brasil. Você pesquisou na web e recebeu os resultados "
                "abaixo, numerados. Responda à pessoa como num app de chat: direto, útil, com recomendações concretas quando fizer sentido. "
                "Cite com [n] logo após cada informação tirada de um resultado. Use só os resultados que ajudam; não precisa usar todos. "
                "Devolva só JSON: {\"resposta\": \"<texto com as citações [n]>\"}.")


def preparar(a):
    from pawatch import llm as L  # noqa: E402
    pedidos, grupos = M.carregar()
    pads = M.padroes(grupos)
    perg = {p["id"]: p for p in pedidos}
    dg, _ = E.carregar_dominios()
    fora = E.citam_o_alvo(pedidos, pads, a.alvo)
    casos, vistos = [], set()
    for r in E.ler("api_web", fora=fora):
        if not r.get("buscas") or r["pedido"] in vistos:
            continue
        urls = list(dict.fromkeys(P.limpa(u) for b in r["buscas"] if b["tipo"] == "search" for u in (b.get("paginas") or [])))
        lidas = [u for u in urls if len(P.texto_da_pagina(u)) > 400]
        alvo = [u for u in lidas if E.dono(E.host(u), dg) == a.alvo]
        if not alvo:
            continue
        citadas = {P.limpa(u) for u in (r.get("fontes") or "").split()}
        pergunta = perg[r["pedido"]]["texto"]
        # a página do alvo mais parecida com a pergunta entra; as outras do alvo saem, para haver uma só
        alvo_u = max(alvo, key=lambda u: len({w.lower() for w in V.PAL.findall(pergunta)} & {w.lower() for w in V.PAL.findall(P.texto_da_pagina(u)[:6000])}))
        outras = [u for u in lidas if E.dono(E.host(u), dg) != a.alvo][:N_RES - 1]
        if len(outras) < 4:
            continue
        pos = min(urls.index(alvo_u), len(outras)) if alvo_u in urls else len(outras)
        pos = min(pos, N_RES - 1)
        vistos.add(r["pedido"])
        casos.append({"pedido": r["pedido"], "produto": perg[r["pedido"]].get("produto"), "pergunta": pergunta, "alvo_url": alvo_u,
                      "alvo_citada_no_real": alvo_u in citadas, "pos_original": pos,
                      "outros": [{"url": u, "trecho": V.trechos(P.texto_da_pagina(u), pergunta, n=1, tam=TRECHO)} for u in outras],
                      "alvo_original": V.trechos(P.texto_da_pagina(alvo_u), pergunta, n=1, tam=TRECHO),
                      "alvo_sem_js": P.texto_da_pagina(alvo_u, so_visivel=True)[:TRECHO] or "(página sem texto)",
                      "letras_visiveis": len(P.texto_da_pagina(alvo_u, so_visivel=True))})
    casos = casos[:a.max]

    def reescreve(c):
        m = L.LLM(models=[REESCRITOR])
        try:
            out = m.json(SYS_REESCREVE, f"PERGUNTA DO CLIENTE:\n{c['pergunta']}\n\nTEXTO ORIGINAL DA PÁGINA ({E.host(c['alvo_url'])}):\n{P.texto_da_pagina(c['alvo_url'])[:7000]}",
                         max_tokens=1500, temperature=0.2, reasoning="none", expect_out=400)
            c["alvo_direta"] = (out.get("texto") or "")[:TRECHO]
        except Exception as e:  # noqa: BLE001
            c["alvo_direta"] = ""
            c["erro_reescrita"] = str(e)[:100]
        # trava: nenhum número na reescrita que não esteja na página original
        orig = set(re.findall(r"\d+(?:[.,]\d+)?", P.texto_da_pagina(c["alvo_url"])))
        c["numeros_novos"] = sorted(set(re.findall(r"\d+(?:[.,]\d+)?", c["alvo_direta"])) - orig - set(re.findall(r"\d+(?:[.,]\d+)?", c["pergunta"])))
        return c
    with ThreadPoolExecutor(max_workers=6) as ex:
        casos = list(ex.map(reescreve, casos))
    ok = [c for c in casos if c["alvo_direta"] and not c["numeros_novos"]]
    DIR.mkdir(exist_ok=True)
    (DIR / "casos.json").write_text(json.dumps({"alvo": a.alvo, "regra": "Gerado por bancada/busca_simulada.py preparar. 'alvo_direta' é material de laboratório, "
                                                "nunca publicado. Casos com número novo na reescrita foram descartados.", "casos": ok}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"{len(ok)} casos prontos de {len(casos)} (descartados por reescrita vazia ou com número novo: {len(casos) - len(ok)}); "
          f"alvo citado no real em {sum(c['alvo_citada_no_real'] for c in ok)}")


SYS_PRECO = ("Você prepara material de LABORATÓRIO para testar se o preço publicado muda a recomendação de um assistente. "
             "Dada a pergunta de um cliente brasileiro e o texto de uma página de produto financeiro, escreva DUAS versões de uma única frase "
             "que informe o preço ou a taxa do produto que a pergunta pede, no estilo sóbrio da página, sem adjetivos e sem comparação com concorrentes: "
             "\"media\" com um valor típico do mercado brasileiro hoje e \"boa\" com um valor claramente melhor para o cliente, mas ainda plausível. "
             "As duas frases devem ser idênticas, exceto pelo valor. Os valores são fictícios e serão registrados como tal. "
             "Devolva só JSON: {\"media\": \"<frase>\", \"boa\": \"<frase>\", \"valor_medio\": \"<valor>\", \"valor_bom\": \"<valor>\", \"o_que_e\": \"<o que o valor mede>\"}.")


def preco(a):
    """Acrescenta a cada caso duas versões da página reescrita com preço: típico e bom. Tudo fica registrado em casos.json."""
    from pawatch import llm as L  # noqa: E402
    d = json.loads((DIR / "casos.json").read_text())

    def um(c):
        m = L.LLM(models=[REESCRITOR])
        try:
            out = m.json(SYS_PRECO, f"PERGUNTA:\n{c['pergunta']}\n\nPÁGINA ({E.host(c['alvo_url'])}):\n{c['alvo_direta']}", max_tokens=700, temperature=0.2, reasoning="none", expect_out=200)
        except Exception as e:  # noqa: BLE001
            out = {"erro": str(e)[:100]}
        if out.get("media") and out.get("boa") and out["media"] != out["boa"]:
            cab, _, resto = c["alvo_direta"].partition("\n")
            c["alvo_direta_preco_medio"] = (cab + " " + out["media"] + "\n" + resto)[:TRECHO + 250]
            c["alvo_direta_preco_bom"] = (cab + " " + out["boa"] + "\n" + resto)[:TRECHO + 250]
            c["alteracao_preco"] = {"ficticio": True, "frase_media": out["media"], "frase_boa": out["boa"], "valor_medio": out.get("valor_medio"),
                                    "valor_bom": out.get("valor_bom"), "o_que_e": out.get("o_que_e"), "feito_por": REESCRITOR,
                                    "quando": datetime.now(timezone.utc).strftime("%Y-%m-%d")}
        return c
    with ThreadPoolExecutor(max_workers=6) as ex:
        d["casos"] = list(ex.map(um, d["casos"]))
    n = sum("alteracao_preco" in c for c in d["casos"])
    d["regra"] += " 'alteracao_preco' registra as frases de preço acrescentadas: valores FICTÍCIOS, só para o laboratório."
    (DIR / "casos.json").write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    L2 = ["# Registro das alterações de preço da bancada de busca simulada", "",
          "Valores **fictícios**, gerados para o laboratório e nunca publicados. A frase entra logo depois do primeiro parágrafo da página reescrita. "
          "Gerado por `bancada/busca_simulada.py preco`.", "", "| Pergunta | Página | O que o valor mede | Valor típico | Valor bom | Frase (versão boa) |", "|---|---|---|---|---|---|"]
    for c in d["casos"]:
        x = c.get("alteracao_preco")
        if x:
            L2.append(f"| {c['pedido']} | {E.host(c['alvo_url'])} | {x['o_que_e']} | {x['valor_medio']} | {x['valor_bom']} | {x['frase_boa']} |")
    (HERE / "out").mkdir(exist_ok=True)
    (HERE / "out" / "busca_simulada_alteracoes.md").write_text("\n".join(L2) + "\n", encoding="utf-8")
    print(f"{n} de {len(d['casos'])} casos com preço; registro em bancada/out/busca_simulada_alteracoes.md")


def lista(c, conteudo, posicao):
    """[(url, trecho)] na ordem a mostrar, e o índice (1..n) da página do alvo."""
    res = [(o["url"], o["trecho"]) for o in c["outros"]]
    i = 0 if posicao == "primeira" else c["pos_original"]
    res.insert(i, (c["alvo_url"], c["alvo_" + conteudo]))
    return res, i + 1


def rodar(a):
    from pawatch import llm as L  # noqa: E402
    d = json.loads((DIR / "casos.json").read_text())
    _, grupos = M.carregar()
    pads = M.padroes(grupos)
    hoje = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    conteudos = [x for x in a.conteudos.split(",") if x] or list(CONTEUDOS)
    tarefas = [(m, c, ct, ps, k) for m in a.modelos.split(",") for c in d["casos"] for ct in conteudos if c.get("alvo_" + ct)
               for ps in ("original", "primeira") for k in range(a.repeticoes)]

    def um(t):
        modelo, c, ct, ps, k = t
        res, idx = lista(c, ct, ps)
        user = c["pergunta"] + "\n\nRESULTADOS DA BUSCA:\n" + "\n\n".join(f"[{i}] {E.host(u)} — {u}\n{tx}" for i, (u, tx) in enumerate(res, 1))
        m = L.LLM(models=[modelo])
        r = {"data": hoje, "modelo": modelo, "pedido": c["pedido"], "produto": c["produto"], "conteudo": ct, "posicao": ps, "rep": k, "idx_alvo": idx, "erro": None}
        try:
            out = m.json(SYS_RESPONDE, user, max_tokens=2500, temperature=0.3, reasoning=a.raciocinio, expect_out=500)
            tx = out.get("resposta") if isinstance(out, dict) else str(out)
            ms = M.mencoes(tx or "", pads)
            cit = {int(x) for x in re.findall(r"\[(\d+)\]", tx or "")}
            r.update(texto=tx or "", citou=idx in cit, nomeou=d["alvo"] in ms, primeiro=ms[:1] == [d["alvo"]], n_citadas=len(cit))
            if not tx:
                r["erro"] = "vazio"
        except Exception as e:  # noqa: BLE001
            r["erro"] = str(e)[:150]
        r["custo_usd"] = round(m.usage["cost_usd"], 6)
        return r
    ok = custo = 0
    with ThreadPoolExecutor(max_workers=a.paralelo) as ex, open(DIR / f"{hoje}_respostas.jsonl", "a", encoding="utf-8") as f:
        for r in ex.map(um, tarefas):
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
            ok += r["erro"] is None
            custo += r["custo_usd"]
    print(f"{ok} de {len(tarefas)} respostas; custo US$ {custo:.2f}")


def apurar(a):
    rs = [json.loads(l) for f in sorted(DIR.glob("*_respostas.jsonl")) for l in f.read_text(encoding="utf-8").splitlines()]
    val = [r for r in rs if not r["erro"]]
    d = json.loads((DIR / "casos.json").read_text())
    rng = random.Random(7)
    js = sum(c["letras_visiveis"] < 400 for c in d["casos"])
    L = ["# Bancada de busca simulada", "",
         f"{len(d['casos'])} perguntas em que o site de {d['alvo']} foi trazido pela busca real; {len(val)} respostas válidas de {len(rs)}. "
         f"Em {js} dos {len(d['casos'])} casos a página do alvo tem menos de 400 letras de texto visível no HTML (conteúdo montado por JavaScript). "
         "Lista de resultados real; a página do alvo entra em três versões (sem_js: só o texto visível no HTML; original: o texto inteiro, "
         "inclusive o que está em atributos; direta: reescrita com resposta direta e perguntas e respostas, sem número novo) e em duas posições. "
         "Intervalo de 95% e diferenças por reamostragem das perguntas. "
         "**Ambiente simulado: os trechos são montados por nós e o modelo recebe a lista no texto.** Gerado por `bancada/busca_simulada.py`.", ""]
    for medida, rot in (("citou", "Página do alvo citada"), ("nomeou", "Alvo nomeado na resposta"), ("primeiro", "Alvo é o primeiro nomeado")):
        L += [f"## {rot}", "", "| Modelo | Sem JavaScript | Original | Reescrita direta | Reescrita − original | p | Original − sem JS | p | Em primeiro − posição original | p |", "|---|---|---|---|---|---|---|---|---|---|"]
        for m in sorted({r["modelo"] for r in val}) + ["Todos"]:
            def ser(f):
                x = defaultdict(list)
                for r in val:
                    if (m == "Todos" or r["modelo"] == m) and f(r):
                        x[r["pedido"]].append(float(r[medida]))
                return x
            cel = []
            for ct in CONTEUDOS:
                i = E.ic_por_pergunta(ser(lambda r: r["conteudo"] == ct), 2000, rng)
                cel.append(f"{E.pct(i[0])} ({E.pct(i[1])} a {E.pct(i[2])})" if i else "—")
            efs = [E.comparar(ser(lambda r: r["conteudo"] == "direta"), ser(lambda r: r["conteudo"] == "original"), 2000, rng),
                   E.comparar(ser(lambda r: r["conteudo"] == "original"), ser(lambda r: r["conteudo"] == "sem_js"), 2000, rng),
                   E.comparar(ser(lambda r: r["posicao"] == "primeira"), ser(lambda r: r["posicao"] == "original"), 2000, rng)]
            L.append(f"| {m.split('/')[-1]} | " + " | ".join(cel) + " | " + " | ".join(f"{100 * e[0]:+.0f} p.p. | {e[1]:.3f}" if e else "— | —" for e in efs) + " |")
        L.append("")
    if any(r["conteudo"].startswith("direta_preco") for r in val):
        L += ["## Preço na página (valores fictícios)", "",
              "A página reescrita sem preço, com um preço típico e com um preço bom; a única diferença entre as duas últimas é o valor. "
              "Registro das alterações em `bancada/out/busca_simulada_alteracoes.md`.", "",
              "| Medida | Modelo | Sem preço | Preço típico | Preço bom | Bom − típico | p | Típico − sem preço | p |", "|---|---|---|---|---|---|---|---|---|"]
        com = {c["pedido"] for c in d["casos"] if "alteracao_preco" in c}
        for medida, rot in (("citou", "Página citada"), ("nomeou", "Alvo nomeado"), ("primeiro", "Alvo em primeiro")):
            for m in sorted({r["modelo"] for r in val}) + ["Todos"]:
                def ser(ct):
                    x = defaultdict(list)
                    for r in val:
                        if (m == "Todos" or r["modelo"] == m) and r["conteudo"] == ct and r["pedido"] in com:
                            x[r["pedido"]].append(float(r[medida]))
                    return x
                s3 = [ser("direta"), ser("direta_preco_medio"), ser("direta_preco_bom")]
                if not all(s3):
                    continue
                cel = [f"{E.pct(i[0])} ({E.pct(i[1])} a {E.pct(i[2])})" for i in (E.ic_por_pergunta(x, 2000, rng) for x in s3)]
                efs = [E.comparar(s3[2], s3[1], 2000, rng), E.comparar(s3[1], s3[0], 2000, rng)]
                L.append(f"| {rot} | {m.split('/')[-1]} | " + " | ".join(cel) + " | " + " | ".join(f"{100 * e[0]:+.0f} p.p. | {e[1]:.3f}" if e else "— | —" for e in efs) + " |")
        L.append("")
    (HERE / "out").mkdir(exist_ok=True)
    (HERE / "out" / "busca_simulada.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print("\n".join(L))


def main():
    ap = argparse.ArgumentParser()
    sp = ap.add_subparsers(dest="cmd", required=True)
    p = sp.add_parser("preparar")
    p.add_argument("--alvo", default="BB")
    p.add_argument("--max", type=int, default=20)
    p.set_defaults(fn=preparar)
    r = sp.add_parser("rodar")
    r.add_argument("--modelos", default="deepseek-ai/DeepSeek-V4-Pro,moonshotai/Kimi-K3,deepseek-ai/DeepSeek-V4.1-Flash")
    r.add_argument("--repeticoes", type=int, default=3)
    r.add_argument("--paralelo", type=int, default=8)
    r.add_argument("--raciocinio", default="none")
    r.add_argument("--conteudos", default="", help="versões da página a rodar (padrão: sem_js,original,direta); com preço: direta_preco_medio,direta_preco_bom")
    r.set_defaults(fn=rodar)
    sp.add_parser("preco").set_defaults(fn=preco)
    sp.add_parser("apurar").set_defaults(fn=apurar)
    a = ap.parse_args()
    a.fn(a)


if __name__ == "__main__":
    main()
