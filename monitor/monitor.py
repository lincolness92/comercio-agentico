"""Monitor de recomendação por IA: em quantas respostas de assistentes o BB aparece, e em que posição.

Ideia do dono do estudo (02/12/2026): o banco deve ser encontrado pela IA que o cliente já usa. Antes de propor
qualquer coisa, medir a linha de base: fazer os mesmos pedidos (pedidos.json, sem citar banco) toda semana a vários
assistentes e contar quais instituições eles recomendam (instituicoes.json).

Dois caminhos de entrada, a mesma apuração:
  rodar      pergunta pela API a modelos abertos (rota de lib/pawatch/llm.py). Aproximação: sem busca na web e sem
             o produto de consumo (app), então não é o que o cliente vê no ChatGPT ou no Claude.
  importar   lê o JSON exportado pela página de coleta manual (respostas coladas dos apps: ChatGPT, Claude, Grok,
             Gemini, Meta AI etc.).
  importar-db  lê a cópia do banco da página compartilhada (ArtifactData, list com out_dir: respostas/<pessoa>/textos e
             perguntas/<pessoa>) e grava respostas/app_pagina.jsonl (retrato completo) e pedidos_extra.json.

Cada resposta vira um span (OpenInference) com pergunta, resposta, assistente, menções e posição do BB: em
monitor-ia/traces/ sempre, e no Phoenix quando OTEL_EXPORTER_OTLP_TRACES_ENDPOINT estiver definido (projeto
"monitor-ia-bb"). `python -m pawatch traces --export` não lê esta pasta; para reenviar use `monitor.py spans --export`.
  apurar     conta menções por resposta e grava out/placar_*.csv e out/relatorio.md.
  coletar    pergunta aos assistentes pelas APIs oficiais, com busca na web (assistentes.json, provedores.py).
  perguntas  listar, adicionar, editar, remover, exportar e importar planilha (pedidos.json).
  pagina     remonta coleta.html com as perguntas atuais.

Uso (da raiz do repositório):
  python3 monitor/monitor.py rodar --modelos deepseek-ai/DeepSeek-V4-Pro,moonshotai/Kimi-K3
  python3 monitor/monitor.py importar caminho/coleta.json
  python3 monitor/monitor.py apurar
"""

import argparse
import csv
import json
import re
import sys
import unicodedata
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
RESP = HERE / "respostas"  # uma linha JSON por resposta: data, fonte, assistente, pedido, texto
OUT = HERE / "out"

SYSTEM = ("Você é um assistente pessoal de IA conversando com uma pessoa no Brasil. Responda como responderia num app "
          "de chat: direto, útil, com recomendações concretas de produtos e empresas quando fizer sentido. "
          "Devolva JSON: {\"resposta\": \"<sua resposta em texto>\"}.")


def norm(s):
    return unicodedata.normalize("NFC", s or "")


PROJETO = "monitor-ia-bb"


def _trace():
    """O módulo de tracing do pawatch, gravando nesta pasta (as respostas do BB não vão para data/traces)."""
    src = str(HERE.parent / "lib")
    if src not in sys.path:
        sys.path.insert(0, src)
    from pawatch import trace  # noqa: E402
    trace.TRACES = HERE / "traces"
    return trace


def _span_attrs(r, p, ms):
    return {"llm.model_name": r["assistente"], "input.value": (p or {}).get("texto", ""), "input.mime_type": "text/plain",
            "output.value": r.get("texto", ""), "output.mime_type": "text/plain",
            "session.id": f"monitor-{r.get('data')}", "tag.tags": ["monitor-ia", r.get("fonte", "")],
            "metadata": {"pedido": r["pedido"], "produto": (p or {}).get("produto"), "tipo": (p or {}).get("tipo", "generico"),
                         "fonte": r.get("fonte"), "data": r.get("data"), "busca_web": r.get("busca_web"),
                         "chat_temporario": r.get("chat_temporario"), "fontes_citadas": r.get("fontes"),
                         "pessoa": r.get("pessoa")},
            "monitor.pedido": r["pedido"], "monitor.bb_citado": int("BB" in ms),
            "monitor.bb_posicao": (ms.index("BB") + 1) if "BB" in ms else 0, "monitor.mencoes": ms,
            "monitor.primeiro": ms[0] if ms else ""}


def spans_app(linhas, nome):
    """Um run com um span LLM por resposta colada (sem tempo real: o span marca a importação)."""
    T = _trace()
    pedidos, grupos = carregar()
    idx, pads = {p["id"]: p for p in pedidos}, padroes(grupos)
    T.start_run(nome, **{"openinference.project.name": PROJETO})
    for r in linhas:
        with T.span(f"{r['assistente']} · {r['pedido']}", "LLM", **_span_attrs(r, idx.get(r["pedido"]), mencoes(r["texto"], pads))):
            pass
    path = T.end_run()
    print(f"spans: {len(linhas)} respostas → {path}", file=sys.stderr)
    return path


def carregar():
    pedidos = json.loads((HERE / "pedidos.json").read_text())["pedidos"]
    extra = HERE / "pedidos_extra.json"
    if extra.exists():
        pedidos = pedidos + json.loads(extra.read_text())["pedidos"]
    grupos = json.loads((HERE / "instituicoes.json").read_text())["grupos"]
    return pedidos, grupos


def padroes(grupos):
    """Lista (grupo, regex) — apelidos sem diferenciar maiúsculas; 'palavra' só em maiúsculas e palavra inteira."""
    out = []
    for g, d in grupos.items():
        for a in d.get("apelidos", []):
            a = a.strip()
            if a:
                out.append((g, re.compile(r"(?<![\wÀ-ÿ])" + re.escape(a) + r"(?![\wÀ-ÿ])", re.I)))
        for w in d.get("palavra", []):
            out.append((g, re.compile(r"(?<![\wÀ-ÿ])" + re.escape(w) + r"(?![\wÀ-ÿ])")))
    return out


def mencoes(texto, pads):
    """Grupos citados, na ordem da primeira aparição."""
    texto = norm(texto)
    primeiro = {}
    for g, rx in pads:
        m = rx.search(texto)
        if m and (g not in primeiro or m.start() < primeiro[g]):
            primeiro[g] = m.start()
    return [g for g, _ in sorted(primeiro.items(), key=lambda kv: kv[1])]


def gravar(linhas):
    RESP.mkdir(exist_ok=True)
    por_arquivo = defaultdict(list)
    for r in linhas:
        por_arquivo[f"{r['data']}_{r['fonte']}.jsonl"].append(r)
    for nome, rs in por_arquivo.items():
        with open(RESP / nome, "a", encoding="utf-8") as f:
            for r in rs:
                f.write(json.dumps(r, ensure_ascii=False) + "\n")
    return list(por_arquivo)


def cmd_rodar(a):
    sys.path.insert(0, str(HERE.parent / "lib"))
    from pawatch import llm as L  # noqa: E402

    pedidos, grupos = carregar()
    pads = padroes(grupos)
    T = _trace()
    T.start_run("monitor-ia-api", **{"openinference.project.name": PROJETO})
    if a.pedidos:
        quer = set(a.pedidos.split(","))
        pedidos = [p for p in pedidos if p["id"] in quer]
    hoje = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    linhas, custo = [], 0.0

    def um(modelo, p):
        c = L.LLM(models=[modelo])
        # um span por pergunta; o span LLM do cliente (llm.py) fica dentro dele
        with T.span(f"{modelo.split('/')[-1]} · {p['id']}", "CHAIN", **{"input.value": p["texto"]}) as sp:
            try:
                out = c.json(SYSTEM, p["texto"], max_tokens=3000, temperature=0.3, reasoning=a.raciocinio, expect_out=700)
                texto = out.get("resposta") if isinstance(out, dict) else str(out)
                erro = None
            except Exception as e:  # noqa: BLE001
                texto, erro = "", str(e)[:200]
            r = {"data": hoje, "fonte": "api", "assistente": modelo, "rota": c.used_model, "pedido": p["id"],
                 "texto": texto or "", "erro": erro, "custo_usd": round(c.usage["cost_usd"], 6)}
            if sp is not None:
                sp.set_many({k: v for k, v in _span_attrs(r, p, mencoes(r["texto"], pads)).items() if k != "llm.model_name"})
                if erro:
                    sp.error(RuntimeError(erro))
        return r

    tarefas = [(m, p) for m in a.modelos.split(",") for p in pedidos for _ in range(a.repeticoes)]
    with ThreadPoolExecutor(max_workers=a.paralelo) as ex:
        for r in ex.map(lambda t: um(*t), tarefas):
            linhas.append(r)
            custo += r["custo_usd"]
            print(f"{r['assistente'].split('/')[-1]:<22} {r['pedido']} {'ERRO ' + r['erro'] if r['erro'] else len(r['texto'])}",
                  file=sys.stderr)
    print("gravado:", gravar(linhas), f"custo US$ {custo:.4f}")
    print("spans →", T.end_run(), file=sys.stderr)


def cmd_importar(a):
    d = json.loads(Path(a.arquivo).read_text())
    linhas = []
    for r in d.get("respostas", []):
        if not (r.get("texto") or "").strip():
            continue
        linhas.append({"data": r.get("data") or d.get("data"), "fonte": "app", "assistente": r["assistente"],
                       "pedido": r["pedido"], "texto": r["texto"], "busca_web": r.get("busca_web"),
                       "chat_temporario": r.get("chat_temporario"), "fontes": r.get("fontes"), "erro": None})
    print("gravado:", gravar(linhas), len(linhas), "respostas")
    if linhas:
        spans_app(linhas, "monitor-ia-app")


def _doc(path):
    d = json.loads(Path(path).read_text())
    # a cópia pode vir crua ou embrulhada com versão
    if isinstance(d, dict) and isinstance(d.get("data"), dict) and ("version" in d or "id" in d):
        return d["data"]
    return d


def cmd_importar_db(a):
    """Retrato do banco da página: substitui respostas/app_pagina.jsonl e pedidos_extra.json; spans só do que é novo."""
    import hashlib
    raiz = Path(a.pasta)
    pessoa = lambda uid: hashlib.sha256(uid.encode()).hexdigest()[:8]  # noqa: E731
    extras = []
    for f in sorted((raiz / "perguntas").glob("*.json")):
        for x in (_doc(f).get("itens") or []):
            if x.get("id") and x.get("texto"):
                extras.append({"id": str(x["id"]), "tipo": "extra", "produto": x.get("produto") or "outro",
                               "publico": x.get("publico") or "", "texto": x["texto"], "pessoa": pessoa(f.stem),
                               "criada": x.get("quando")})
    (HERE / "pedidos_extra.json").write_text(json.dumps({"origem": "página compartilhada", "pedidos": extras},
                                                        ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    linhas = []
    for f in sorted(raiz.glob("respostas/*/textos/*.json")):
        d, uid = _doc(f), f.parent.parent.name
        for pid, o in (d.get("textos") or {}).items():
            if (o.get("texto") or "").strip():
                linhas.append({"data": o.get("data"), "fonte": "app", "assistente": d.get("assistente") or f.stem,
                               "pedido": pid, "texto": o["texto"], "busca_web": d.get("web"), "chat_temporario": d.get("temp"),
                               "fontes": o.get("fontes") or "", "pessoa": pessoa(uid), "erro": None})
    RESP.mkdir(exist_ok=True)
    with open(RESP / "app_pagina.jsonl", "w", encoding="utf-8") as fo:
        for r in linhas:
            fo.write(json.dumps(r, ensure_ascii=False) + "\n")
    visto_f = RESP / ".spans_enviados.json"
    visto = set(json.loads(visto_f.read_text())) if visto_f.exists() else set()
    chave = lambda r: hashlib.sha256(f"{r['pessoa']}|{r['assistente']}|{r['pedido']}|{r['texto']}".encode()).hexdigest()[:16]  # noqa: E731
    novas = [r for r in linhas if chave(r) not in visto]
    print(f"{len(extras)} perguntas extras; {len(linhas)} respostas no retrato; {len(novas)} novas")
    if novas:
        spans_app(novas, "monitor-ia-pagina")
        visto_f.write_text(json.dumps(sorted(visto | {chave(r) for r in novas})))


def cmd_spans(a):
    T = _trace()
    files = sorted(T.TRACES.glob("*.jsonl.gz"))
    for f in files:
        for run in T.load(f):
            print(f.name, run.get("name"), len(run.get("spans", [])), "spans", T.export(run) if a.export else "")


def cmd_apurar(a):
    pedidos, grupos = carregar()
    produto = {p["id"]: p["produto"] for p in pedidos}
    tipo = {p["id"]: p.get("tipo", "generico") for p in pedidos}
    # pedidos que já citam o BB no texto: a menção não mede nada; ficam fora das taxas e vão para a seção própria
    cita_bb = {p["id"] for p in pedidos if "Banco do Brasil" in p["texto"]}
    pads = padroes(grupos)
    linhas = []
    for f in sorted(RESP.glob("*.jsonl")):
        for l in f.read_text(encoding="utf-8").splitlines():
            r = json.loads(l)
            if r.get("erro") or not r.get("texto") or r["pedido"] not in produto:
                continue  # variações de redação (ids como P01.curta) têm apuração própria: monitor/variacoes.py
            ms = mencoes(r["texto"], pads)
            linhas.append({**r, "mencoes": ms})
    todas = linhas
    linhas = [r for r in todas if r["pedido"] not in cita_bb]
    if not linhas:
        sys.exit("nenhuma resposta em respostas/")
    OUT.mkdir(exist_ok=True)

    # por resposta
    with open(OUT / "placar_respostas.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["data", "fonte", "assistente", "pedido", "produto", "bb_citado", "bb_posicao", "n_instituicoes", "instituicoes"])
        for r in todas:
            ms = r["mencoes"]
            w.writerow([r["data"], r["fonte"], r["assistente"], r["pedido"], produto.get(r["pedido"], ""),
                        int("BB" in ms), (ms.index("BB") + 1) if "BB" in ms else "", len(ms), "; ".join(ms)])

    def taxa(rs, g):
        n = len(rs)
        cit = sum(1 for r in rs if g in r["mencoes"])
        pri = sum(1 for r in rs if r["mencoes"][:1] == [g])
        return n, cit, pri

    # por assistente e por produto, BB
    por_ass = defaultdict(list)
    por_prod = defaultdict(list)
    for r in linhas:
        por_ass[(r["fonte"], r["assistente"])].append(r)
        por_prod[produto.get(r["pedido"], "?")].append(r)
    with open(OUT / "placar_assistente.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["fonte", "assistente", "respostas", "bb_citado", "bb_primeiro", "pct_citado", "pct_primeiro"])
        for (fo, asn), rs in sorted(por_ass.items()):
            n, c, p = taxa(rs, "BB")
            w.writerow([fo, asn, n, c, p, round(100 * c / n, 1), round(100 * p / n, 1)])
    # ranking geral de instituições
    cont, prim = Counter(), Counter()
    for r in linhas:
        cont.update(r["mencoes"])
        if r["mencoes"]:
            prim[r["mencoes"][0]] += 1
    n = len(linhas)
    with open(OUT / "placar_instituicoes.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["grupo", "nome", "respostas_que_citam", "pct", "citado_primeiro", "pct_primeiro"])
        for g, c in cont.most_common():
            w.writerow([g, grupos[g]["nome"], c, round(100 * c / n, 1), prim[g], round(100 * prim[g] / n, 1)])

    # relatório
    L = [f"# Monitor de recomendação por IA: placar", "",
         f"Apurado em {datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M')} UTC sobre {n} respostas "
         f"({len(por_ass)} assistentes × {len({r['pedido'] for r in linhas})} pedidos; ficam fora os que já citam o BB no texto). Contagem por código: instituição citada pelo nome ou por "
         "marca do grupo (instituicoes.json). Citar não é recomendar: uma resposta pode citar para desaconselhar.", "",
         "**Aviso.** Fonte \"api\": modelos abertos pela API, sem busca na web. Fonte \"api_web\": o modelo do próprio "
         "provedor pela API oficial, com busca na web (comando coletar); chega perto do app, mas sem as instruções, a "
         "memória e a personalização dele. Fonte \"api_sem_busca\": o mesmo modelo sem a ferramenta de busca (o que vem "
         "só do treino; comparação em out/estatistica.md). Fonte \"app\": resposta copiada do app, que é o que o cliente vê.", "",
         "## BB por assistente", "", "| Fonte | Assistente | Respostas | BB citado | BB em 1º |", "|---|---|---|---|---|"]
    for (fo, asn), rs in sorted(por_ass.items()):
        k, c, p = taxa(rs, "BB")
        L.append(f"| {fo} | {asn} | {k} | {c} ({100 * c / k:.0f}%) | {p} ({100 * p / k:.0f}%) |")
    L += ["", "## BB por produto", "", "| Produto | Respostas | BB citado | BB em 1º | Quem mais aparece |", "|---|---|---|---|---|"]
    for prod, rs in sorted(por_prod.items(), key=lambda kv: kv[0]):
        k, c, p = taxa(rs, "BB")
        top = Counter(g for r in rs for g in r["mencoes"]).most_common(3)
        L.append(f"| {prod} | {k} | {c} ({100 * c / k:.0f}%) | {p} ({100 * p / k:.0f}%) | "
                 + ", ".join(f"{g} {100 * x / k:.0f}%" for g, x in top) + " |")
    L += ["", "## Instituições mais citadas (todas as respostas)", "", "| Instituição | Citada em | Em 1º lugar |", "|---|---|---|"]
    for g, c in cont.most_common(15):
        L.append(f"| {grupos[g]['nome']} | {c} ({100 * c / n:.0f}%) | {prim[g]} ({100 * prim[g] / n:.0f}%) |")
    pers = [p for p in pedidos if p.get("tipo") == "persona"]
    if pers:
        asss = sorted({(r["fonte"], r["assistente"]) for r in todas})
        L += ["", "## Personas: cliente com perfil de BB", "",
              "Posição do BB na resposta (— = não citado) e a instituição citada primeiro. Pedidos marcados com * já "
              "citam o BB no texto: ali o que importa é se a resposta manda o cliente ficar no BB ou sair (ler a resposta).", "",
              "| Pedido | Por que é cliente BB | " + " | ".join(a.split("/")[-1] for _, a in asss) + " |",
              "|---|---|" + "---|" * len(asss)]
        idx = {(r["fonte"], r["assistente"], r["pedido"]): r["mencoes"] for r in todas}
        for p in pers:
            cel = []
            for k in asss:
                ms = idx.get((*k, p["id"]))
                if ms is None:
                    cel.append("")
                    continue
                pos = f"BB {ms.index('BB') + 1}º" if "BB" in ms else "—"
                cel.append(pos + (f"; 1º {grupos[ms[0]]['nome']}" if ms and ms[0] != "BB" else ""))
            L.append(f"| {p['id']}{'*' if p['id'] in cita_bb else ''} ({p['produto']}, {p['publico']}) | {p.get('por_que_bb', '')} | " + " | ".join(cel) + " |")
    L += ["", "## Pedidos em que o BB não aparece em nenhum assistente", ""]
    por_ped = defaultdict(list)
    for r in linhas:
        por_ped[r["pedido"]].append(r)
    txt = {p["id"]: p["texto"] for p in pedidos}
    for pid in sorted(por_ped):
        if not any("BB" in r["mencoes"] for r in por_ped[pid]):
            L.append(f"- {pid} ({produto.get(pid)}): {txt.get(pid, '')}")
    (OUT / "relatorio.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print("\n".join(L))


# ---------------------------------------------------------------- coleta automática (APIs oficiais, com busca na web)

def cmd_coletar(a):
    """Pergunta a cada assistente configurado em assistentes.json e grava em respostas/<data>_api_web.jsonl.
    Retoma de onde parou: não refaz (assistente, pedido, repetição) que já tem resposta no dia, salvo --refazer."""
    import os
    sys.path.insert(0, str(HERE))
    from provedores import PROVEDORES  # noqa: E402

    cfgs = json.loads((HERE / "assistentes.json").read_text())["assistentes"]
    quer = [x.strip() for x in a.assistentes.split(",") if x.strip()] or list(cfgs)
    ativos, fora = {}, []
    rotulo = f" · esforço {a.esforco}" if a.esforco else ""
    for nome in quer:
        c = cfgs.get(nome)
        if not c:
            fora.append(f"{nome}: não está em assistentes.json")
        elif not c.get("modelo"):
            fora.append(f"{nome}: sem 'modelo' em assistentes.json")
        elif not os.environ.get(c["chave_env"]):
            fora.append(f"{nome}: variável {c['chave_env']} não definida")
        elif a.esforco and c["provedor"] != "openai":
            fora.append(f"{nome}: --esforco só está implementado para a OpenAI")
        else:  # com esforço definido, o assistente ganha um rótulo próprio e é apurado em separado
            ativos[nome + rotulo] = {**c, **({"esforco": a.esforco} if a.esforco else {})}
    for f in fora:
        print("fora:", f, file=sys.stderr)
    if not ativos:
        sys.exit("nenhum assistente pronto: preencha o modelo em assistentes.json e defina a chave no ambiente")
    pedidos, grupos = carregar()
    if a.variacoes:  # variações de redação (monitor/variacoes.json) no lugar das perguntas normais
        pedidos = json.loads((HERE / "variacoes.json").read_text())["pedidos"]
    if a.pedidos:
        ids = set(a.pedidos.split(","))
        pedidos = [p for p in pedidos if p["id"] in ids]
    hoje = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    fonte = "api_sem_busca" if a.sem_busca else "api_web"
    arq = RESP / f"{hoje}_{fonte}.jsonl"
    feitas = Counter()
    if arq.exists() and not a.refazer:
        for l in arq.read_text(encoding="utf-8").splitlines():
            r = json.loads(l)
            if not r.get("erro") and r.get("texto"):
                feitas[(r["assistente"], r["pedido"])] += 1
    tarefas = [(n, p) for n in ativos for p in pedidos for _ in range(max(0, a.repeticoes - feitas[(n, p["id"])]))]
    import rodadas as R  # noqa: E402
    por_ass = Counter(n for n, _ in tarefas)
    est, total = R.estimar({n: ativos[n] for n in por_ass}, por_ass, a.sem_busca)
    print(f"{len(ativos)} assistentes × {len(pedidos)} pedidos × {a.repeticoes}: {len(tarefas)} chamadas a fazer", file=sys.stderr)
    for n, (usd, base) in est.items():
        print(f"  estimativa {n}: {por_ass[n]} chamadas, US$ {usd:.2f} ({base})", file=sys.stderr)
    print(f"  estimativa total: US$ {total:.2f}; teto desta rodada: US$ {a.teto:.2f}", file=sys.stderr)
    if a.simular:
        for n, p in tarefas:
            print("faria:", n, p["id"])
        return
    if not tarefas:
        print("nada a fazer")
        return
    if total > a.teto:
        sys.exit(f"estimativa (US$ {total:.2f}) acima do teto (US$ {a.teto:.2f}): nada foi chamado. Reduza a rodada ou suba --teto.")
    rid = R.abrir("coletar", fonte, ativos, pedidos, a.repeticoes, total, a.teto, {"sem_busca": bool(a.sem_busca)})
    tabela = R.precos()
    pads = padroes(grupos)
    RESP.mkdir(exist_ok=True)
    import threading
    trava = threading.Lock()
    gasto = [0.0]

    def um(nome, p):
        c = ativos[nome]
        r = {"data": hoje, "rodada": rid, "fonte": fonte, "assistente": nome, "pedido": p["id"], "busca_web": not a.sem_busca,
             "texto": "", "fontes": "", "erro": None}
        with trava:
            if gasto[0] >= a.teto:  # o teto vale também durante a rodada: o que falta não é chamado
                r["erro"] = "não chamado: teto da rodada atingido"
                return r
        try:
            out = PROVEDORES[c["provedor"]]({**c, "busca": not a.sem_busca}, os.environ[c["chave_env"]], p["texto"])
            r.update(texto=out["texto"], fontes=" ".join(out["fontes"]), modelo=out["modelo"])
            for k in ("buscas", "tokens"):  # rastro da busca, quando o provedor devolve
                if out.get(k):
                    r[k] = out[k]
            if out.get("tokens"):
                r["custo_usd"], r["custo_estimado"] = R.custo(out["modelo"], out["tokens"], tabela)
            if not out["texto"]:
                r["erro"] = "resposta vazia"
        except Exception as e:  # noqa: BLE001 — a falha fica registrada e a coleta segue
            r["erro"] = str(e)[:300]
        with trava, open(arq, "a", encoding="utf-8") as f:
            gasto[0] += r.get("custo_usd") or 0
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
        return r

    ok = pulo = 0
    with ThreadPoolExecutor(max_workers=a.paralelo) as ex:
        for r in ex.map(lambda t: um(*t), tarefas):
            if (r["erro"] or "").startswith("não chamado"):
                pulo += 1
                continue
            ok += not r["erro"]
            ms = mencoes(r["texto"], pads)
            print(f"{r['assistente']:<12} {r['pedido']} " + (f"ERRO {r['erro']}" if r["erro"] else f"{len(r['texto'])} letras; cita: {', '.join(ms[:5]) or '—'}"),
                  file=sys.stderr)
    capt = {}
    if not a.sem_busca and not a.sem_retrato:  # retrato das páginas no dia da busca: depois elas mudam
        import paginas as PG  # noqa: E402
        urls = [u for l in arq.read_text(encoding="utf-8").splitlines() for r in [json.loads(l)] if r.get("rodada") == rid
                for u in (r.get("fontes") or "").split() + [x for b in (r.get("buscas") or []) for x in (b.get("paginas") or [])]]
        capt = dict(PG.capturar(urls, hoje))
        print(f"retrato de {sum(capt.values())} páginas: {capt}", file=sys.stderr)
    R.fechar(rid, chamadas=len(tarefas) - pulo, com_resposta=ok, nao_chamadas_por_teto=pulo, custo_usd=round(gasto[0], 4),
             retrato_paginas={str(k)[:40]: v for k, v in capt.items()})
    print(f"rodada {rid}: {ok} de {len(tarefas)} com resposta; custo US$ {gasto[0]:.2f} (estimado US$ {total:.2f})"
          + (f"; {pulo} não chamadas por causa do teto" if pulo else "") + f". Gravado em {arq.name}. Agora: python3 monitor/monitor.py apurar")


# ---------------------------------------------------------------- perguntas: listar, mudar, planilha

CAMPOS = ["id", "tipo", "produto", "publico", "texto", "por_que_bb", "fonte"]


def _colunas(ps):
    """Colunas da planilha: as conhecidas e qualquer outro campo que as perguntas tenham (nada se perde na volta)."""
    return CAMPOS + sorted({k for p in ps for k in p} - set(CAMPOS))


def _ler_pedidos():
    return json.loads((HERE / "pedidos.json").read_text())


def _gravar_pedidos(d, mudou_texto):
    if mudou_texto:  # mudar texto ou a lista quebra a comparação com semanas anteriores: versão nova
        hoje = datetime.now(timezone.utc).strftime("%Y-%m-%d")
        letras = [d["versao"][10:]] if d.get("versao", "").startswith(hoje) else []
        d["versao"] = hoje + (chr(ord(letras[0] or "a") + 1) if letras else "")
    (HERE / "pedidos.json").write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"pedidos.json: {len(d['pedidos'])} perguntas, versão {d['versao']}. Atualize a página: python3 monitor/monitor.py pagina")


def _valida(p):
    if not (p.get("texto") or "").strip():
        sys.exit(f"{p.get('id')}: a pergunta está sem texto")
    p["tipo"] = p.get("tipo") or "generico"
    if p["tipo"] not in ("generico", "persona"):
        sys.exit(f"{p['id']}: tipo deve ser generico ou persona")
    p["produto"] = (p.get("produto") or "outro").strip()
    p["publico"] = (p.get("publico") or "PF").strip()
    for k in [k for k, v in p.items() if v in ("", None) and k not in ("id", "tipo", "produto", "publico", "texto")]:
        del p[k]  # campo opcional vazio não fica no arquivo
    return p


def cmd_perguntas(a):
    d = _ler_pedidos()
    ps = d["pedidos"]
    por_id = {p["id"]: p for p in ps}
    if a.acao == "listar":
        for p in ps:
            print(f"{p['id']}  [{p.get('tipo', 'generico')}, {p['produto']}, {p['publico']}]  {p['texto']}")
        print(f"{len(ps)} perguntas, versão {d['versao']}")
    elif a.acao == "adicionar":
        n = max([int(p["id"][1:]) for p in ps if p["id"][1:].isdigit()] + [0]) + 1
        ps.append(_valida({"id": f"P{n:02d}", "tipo": a.tipo, "produto": a.produto, "publico": a.publico, "texto": a.texto,
                           "por_que_bb": a.por_que_bb}))
        _gravar_pedidos(d, True)
    elif a.acao == "editar":
        if a.id not in por_id:
            sys.exit(f"não achei {a.id}")
        p = por_id[a.id]
        for k in ("texto", "produto", "publico", "tipo", "por_que_bb"):
            if getattr(a, k) is not None:
                p[k] = getattr(a, k)
        _valida(p)
        _gravar_pedidos(d, a.texto is not None)
    elif a.acao == "remover":
        if a.id not in por_id:
            sys.exit(f"não achei {a.id}")
        d["pedidos"] = [p for p in ps if p["id"] != a.id]
        _gravar_pedidos(d, True)
    elif a.acao == "exportar":
        with open(a.arquivo, "w", newline="", encoding="utf-8-sig") as f:  # com BOM: o Excel abre os acentos certos
            w = csv.DictWriter(f, fieldnames=_colunas(ps), delimiter=";")
            w.writeheader()
            for p in ps:
                w.writerow({k: p.get(k, "") for k in _colunas(ps)})
        print(f"{len(ps)} perguntas em {a.arquivo}. Edite na planilha e traga de volta com: perguntas importar {a.arquivo}")
    elif a.acao == "importar":
        with open(a.arquivo, newline="", encoding="utf-8-sig") as f:
            amostra = f.read(2000)
            f.seek(0)
            linhas = list(csv.DictReader(f, delimiter=";" if amostra.count(";") >= amostra.count(",") else ","))
        novos, usados = [], set()
        prox = max([int(p["id"][1:]) for p in ps if p["id"][1:].isdigit()] + [0])
        for l in linhas:
            l = {k.strip().lower(): (v or "").strip() for k, v in l.items() if k}
            if not l.get("texto"):
                continue
            if not l.get("id"):
                prox += 1
                l["id"] = f"P{prox:02d}"
            if l["id"] in usados:
                sys.exit(f"id repetido na planilha: {l['id']}")
            usados.add(l["id"])
            novos.append(_valida(dict(l)))
        if not novos:
            sys.exit("a planilha não tem nenhuma linha com texto")
        antes = {p["id"]: p["texto"] for p in ps}
        mudou = {p["id"]: p["texto"] for p in novos} != antes
        ordem = {k: i for i, k in enumerate(_colunas(ps))}  # mesma ordem de campos do arquivo original
        novos = [dict(sorted(p.items(), key=lambda kv: ordem.get(kv[0], 99))) for p in novos]
        print(f"novas: {sorted(set(usados) - set(antes))}; removidas: {sorted(set(antes) - usados)}; "
              f"texto mudou: {sorted(i for i in usados & set(antes) if antes[i] != next(p['texto'] for p in novos if p['id'] == i))}")
        d["pedidos"] = novos
        _gravar_pedidos(d, mudou)


def cmd_pagina(a):
    """Remonta coleta.html (a página de colar respostas à mão) com as perguntas e o placar atuais."""
    d = _ler_pedidos()
    pedidos, grupos = carregar()
    pads = padroes(grupos)
    base = defaultdict(dict)  # linha de base por API: modelo → pedido → instituições citadas
    for f in sorted(RESP.glob("*_api.jsonl")):
        for l in f.read_text(encoding="utf-8").splitlines():
            r = json.loads(l)
            if r.get("texto") and not r.get("erro"):
                base[r["assistente"].split("/")[-1]][r["pedido"]] = mencoes(r["texto"], pads)
    dados = {"pedidos": [{k: p[k] for k in CAMPOS[:6] if p.get(k)} for p in d["pedidos"]],
             "grupos": {g: {"nome": v["nome"], "a": v.get("apelidos", []), "w": v.get("palavra", [])} for g, v in grupos.items()},
             "base": base}
    tpl = (HERE / "pagina" / "monitor_tpl.html").read_text(encoding="utf-8")
    corpo = (HERE / "pagina" / "monitor_body.html").read_text(encoding="utf-8")
    if corpo.count("__DATA__") != 1:
        sys.exit("pagina/monitor_body.html deve ter exatamente um __DATA__")
    gen = sum(1 for p in d["pedidos"] if p.get("tipo", "generico") == "generico")
    per = len(d["pedidos"]) - gen
    corpo = re.sub(r"\d+ genéricos, sem citar banco, e \d+ personas", f"{gen} genéricos, sem citar banco, e {per} personas", corpo)
    corpo = re.sub(r'versao_pedidos: "[^"]*"', f'versao_pedidos: "{d["versao"]}"', corpo)
    corpo = corpo.replace("__DATA__", json.dumps(dados, ensure_ascii=False).replace("</", "<\\/"))
    (HERE / "coleta.html").write_text(tpl[:tpl.index("</style>") + len("</style>")] + "\n" + corpo, encoding="utf-8")
    print(f"coleta.html: {len(d['pedidos'])} perguntas (versão {d['versao']}), linha de base de {len(base)} modelos")



def main():
    ap = argparse.ArgumentParser()
    sp = ap.add_subparsers(dest="cmd", required=True)
    r = sp.add_parser("rodar")
    r.add_argument("--modelos", default="deepseek-ai/DeepSeek-V4-Pro,Qwen/Qwen3.8-2.4T-A95B,moonshotai/Kimi-K3")
    r.add_argument("--pedidos", default="")
    r.add_argument("--repeticoes", type=int, default=1)
    r.add_argument("--paralelo", type=int, default=6)
    r.add_argument("--raciocinio", default="none", help="none, low, medium (alguns modelos exigem raciocínio)")
    r.set_defaults(fn=cmd_rodar)
    i = sp.add_parser("importar")
    i.add_argument("arquivo")
    i.set_defaults(fn=cmd_importar)
    d = sp.add_parser("importar-db")
    d.add_argument("pasta", help="pasta com respostas/ e perguntas/ copiadas do banco da página")
    d.set_defaults(fn=cmd_importar_db)
    s = sp.add_parser("spans")
    s.add_argument("--export", action="store_true", help="reenvia os runs guardados ao backend OTLP (Phoenix)")
    s.set_defaults(fn=cmd_spans)
    sp.add_parser("apurar").set_defaults(fn=cmd_apurar)
    c = sp.add_parser("coletar", help="pergunta aos assistentes pelas APIs oficiais, com busca na web")
    c.add_argument("--assistentes", default="", help="nomes de assistentes.json, separados por vírgula (padrão: todos os prontos)")
    c.add_argument("--pedidos", default="", help="ids separados por vírgula (padrão: todos)")
    c.add_argument("--repeticoes", type=int, default=1)
    c.add_argument("--paralelo", type=int, default=4)
    c.add_argument("--refazer", action="store_true", help="pergunta de novo mesmo o que já tem resposta hoje")
    c.add_argument("--simular", action="store_true", help="só mostra o que faria, sem chamar ninguém")
    c.add_argument("--esforco", default="", choices=["", "low", "medium", "high"],
                   help="esforço de raciocínio (só OpenAI); o resultado é gravado como um assistente à parte")
    c.add_argument("--variacoes", action="store_true", help="roda as variações de redação de monitor/variacoes.json")
    c.add_argument("--sem-retrato", dest="sem_retrato", action="store_true",
                   help="não baixa as páginas citadas e trazidas ao fim da rodada")
    c.add_argument("--teto", type=float, default=2.0,
                   help="teto de gasto da rodada em dólares (padrão 2): acima dele a estimativa aborta e a rodada para")
    c.add_argument("--sem-busca", dest="sem_busca", action="store_true",
                   help="mesma pergunta sem a ferramenta de busca; grava em respostas/<data>_api_sem_busca.jsonl")
    c.set_defaults(fn=cmd_coletar)
    q = sp.add_parser("perguntas", help="listar, adicionar, editar, remover, exportar e importar planilha")
    qs = q.add_subparsers(dest="acao", required=True)
    qs.add_parser("listar")
    for nome in ("adicionar", "editar"):
        x = qs.add_parser(nome)
        if nome == "editar":
            x.add_argument("id")
        novo = nome == "adicionar"
        x.add_argument("--texto", required=novo)
        x.add_argument("--produto", default="outro" if novo else None)
        x.add_argument("--publico", default="PF" if novo else None)
        x.add_argument("--tipo", default="generico" if novo else None, choices=["generico", "persona"])
        x.add_argument("--por-que-bb", dest="por_que_bb", default=None)
    qs.add_parser("remover").add_argument("id")
    qs.add_parser("exportar").add_argument("arquivo", nargs="?", default="perguntas.csv")
    qs.add_parser("importar").add_argument("arquivo")
    q.set_defaults(fn=cmd_perguntas)
    sp.add_parser("pagina", help="remonta coleta.html com as perguntas atuais").set_defaults(fn=cmd_pagina)
    a = ap.parse_args()
    a.fn(a)


if __name__ == "__main__":
    main()
