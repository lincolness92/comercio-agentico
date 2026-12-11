"""Calibração app contra API: quanto a API erra em relação ao que o cliente vê no app.

O app de consumo não pode ser operado por robô (termos de uso; docs/14, seção 4). O caminho é um painel humano numa
SUBAMOSTRA das perguntas: uma pessoa pergunta no app, em conversa nova, e cola a resposta na página de coleta
(monitor/coleta.html → `monitor.py importar`). Este script escolhe a subamostra e compara as duas superfícies.

  amostra   escolhe as perguntas (padrão 18): cobre todos os produtos e prioriza as perguntas em que as respostas da
            API mais variam, que é onde a diferença para o app tem mais chance de aparecer. Grava monitor/painel_amostra.json
            e monitor/out/painel_roteiro.md (o roteiro para quem vai digitar).
  comparar  para cada pergunta com resposta do app e da API do mesmo fornecedor: o alvo aparece nas duas? que parte
            das marcas coincide (Jaccard)? → monitor/out/calibracao.md

Uso:  python3 monitor/calibracao.py amostra [--n 18]
      python3 monitor/calibracao.py comparar [--alvo BB]
"""
import argparse
import json
import random
import sys
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import estatistica as E  # noqa: E402
import monitor as M  # noqa: E402

FAMILIA = {"chatgpt": "ChatGPT", "gpt": "ChatGPT", "openai": "ChatGPT", "claude": "Claude", "gemini": "Gemini", "perplexity": "Perplexity",
           "grok": "Grok", "meta": "Meta AI", "copilot": "Copilot"}


def familia(nome):
    n = (nome or "").lower()
    return next((v for k, v in FAMILIA.items() if k in n), nome)


def instabilidade(respostas, pads):
    """Por pergunta: 1 − Jaccard médio entre os conjuntos de marcas de cada par de respostas da API."""
    por = defaultdict(list)
    for r in respostas:
        por[r["pedido"]].append(set(M.mencoes(r["texto"], pads)))
    out = {}
    for q, cs in por.items():
        js = [len(a & b) / len(a | b) if (a | b) else 1.0 for i, a in enumerate(cs) for b in cs[i + 1:]]
        out[q] = 1 - sum(js) / len(js) if js else 0.0
    return out


def escolher(pedidos, inst, n, rng):
    """Uma pergunta por produto (a mais instável), depois as mais instáveis do resto até completar n."""
    por_prod = defaultdict(list)
    for p in pedidos:
        por_prod[p.get("produto", "?")].append(p)
    chave = lambda p: (-inst.get(p["id"], 0.0), p["id"])
    esc = [sorted(ps, key=chave)[0] for _, ps in sorted(por_prod.items())][:n]
    resto = sorted([p for p in pedidos if p not in esc], key=chave)
    return sorted(esc + resto[:max(0, n - len(esc))], key=lambda p: p["id"])


def cmd_amostra(a):
    pedidos, grupos = M.carregar()
    pads = M.padroes(grupos)
    api = E.ler("api_web") + E.ler("api_sem_busca")
    inst = instabilidade(api, pads)
    esc = escolher(pedidos, inst, a.n, random.Random(3))
    (HERE / "painel_amostra.json").write_text(json.dumps({
        "regra": "Subamostra do painel humano de calibração (monitor/calibracao.py amostra). Cada pergunta deve ser feita em conversa nova, "
                 "em conta dedicada com memória e personalização desligadas, três vezes em dias diferentes por app.",
        "pedidos": [{"id": p["id"], "produto": p.get("produto"), "instabilidade_api": round(inst.get(p["id"], 0.0), 2)} for p in esc]},
        ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    L = ["# Roteiro do painel humano de calibração", "",
         f"{len(esc)} perguntas de {len(pedidos)}. Para cada app (ChatGPT, Claude, Gemini):", "",
         "1. Use uma conta dedicada, com memória e personalização desligadas. Não use robô nem extensão que opere o app.",
         "2. Abra uma conversa nova para cada pergunta e cole o texto exatamente como está.",
         "3. Copie a resposta inteira e cole na página de coleta (`monitor/coleta.html`), no campo do app. Se o app mostrar fontes, copie os endereços também.",
         "4. Anote o modelo exibido e se o app pesquisou na web. Uma captura de tela por resposta serve de evidência.",
         "5. Repita em três dias diferentes. Depois: `python3 monitor/monitor.py importar <arquivo>` e `python3 monitor/calibracao.py comparar`.", "",
         "## O que anotar em cada resposta", "",
         "Estes são os fatores que podem mudar a resposta. Mantenha fixos os da coluna \"padrão\" e anote qualquer desvio; "
         "os marcados com * valem um teste à parte numa parte das perguntas.", "",
         "| Fator | Padrão do painel | Por que importa |", "|---|---|---|",
         "| Modelo escolhido no seletor * | O que o app abre sozinho (\"automático\") | A marca vem do treino, e cada modelo tem o seu. Repita 6 perguntas com o modelo mais forte do seletor |",
         "| Esforço ou modo de raciocínio * | O que o app abre sozinho | Pode mudar quantas marcas aparecem. Repita as mesmas 6 perguntas no modo de mais raciocínio |",
         "| Busca na web * | Automática (o app decide) | Anote se pesquisou. No ChatGPT pela API, ligar ou desligar não mudou as marcas; falta ver no app |",
         "| Pesquisa aprofundada (deep research) | Desligada | É outro produto: muitas buscas e relatório longo |",
         "| Conta e plano | Conta dedicada; anote se é gratuita ou paga | O plano muda o modelo que atende |",
         "| Login * | Logado | Os fornecedores de monitoramento medem sem login; vale repetir 6 perguntas sem login onde o app permitir |",
         "| Memória e personalização | Desligadas | Com memória, a resposta depende do histórico da conta |",
         "| Instruções personalizadas | Nenhuma | Mudam o tom e podem mudar a recomendação |",
         "| Conversa | Nova, uma pergunta por conversa | A conversa anterior contamina a seguinte |",
         "| Conectores, apps e extensões | Nenhum ligado | Um app de banco ou de comparação ligado muda a resposta |",
         "| Local, idioma e aparelho | Brasil, português; anote web ou celular | A busca usa a localização; o app do celular pode ter interface de compra diferente |",
         "| Data e hora | Anote | Os modelos e a busca mudam sem aviso |",
         "| Anúncios e cartões de produto | Anote se apareceram e de quem | Publicidade e vitrine não são recomendação orgânica |",
         "| Redação | Texto exato da tabela | A pergunta curta trouxe menos marcas no teste pela API |", "",
         "As 6 perguntas dos testes à parte são as primeiras de produtos diferentes na tabela abaixo.", "",
         "## Perguntas", "",
         "| # | Id | Produto | Pergunta |", "|---|---|---|---|"]
    L += [f"| {i} | {p['id']} | {p.get('produto', '')} | {p['texto']} |" for i, p in enumerate(esc, 1)]
    (HERE / "out").mkdir(exist_ok=True)
    (HERE / "out" / "painel_roteiro.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print("\n".join(L))


def cmd_comparar(a):
    pedidos, grupos = M.carregar()
    pads = M.padroes(grupos)
    fora = E.citam_o_alvo(pedidos, pads, a.alvo)
    app = E.ler("app", fora=fora)
    L = ["# Calibração: app contra API", ""]
    if not app:
        L += ["Ainda não há respostas coladas dos apps. Rode `python3 monitor/calibracao.py amostra`, siga o roteiro em "
              "`monitor/out/painel_roteiro.md` e importe as respostas."]
    else:
        api = E.ler("api_web", fora=fora)
        g_app, g_api = defaultdict(lambda: defaultdict(list)), defaultdict(lambda: defaultdict(list))
        for r in app:
            g_app[familia(r["assistente"])][r["pedido"]].append(set(M.mencoes(r["texto"], pads)))
        for r in api:
            g_api[familia(r["assistente"])][r["pedido"]].append(set(M.mencoes(r["texto"], pads)))
        rng = random.Random(7)
        L += [f"{len(app)} respostas de app. Para cada pergunta respondida no app e na API do mesmo fornecedor. "
              "Jaccard = marcas em comum ÷ marcas nas duas juntas, média dos pares de respostas. "
              "Gerado por `monitor/calibracao.py comparar`; não editar à mão.", "",
              f"| Fornecedor | Perguntas comuns | {a.alvo} no app | {a.alvo} na API | Diferença | p | Mesma conclusão sobre {a.alvo} | Jaccard das marcas |", "|---|---|---|---|---|---|---|---|"]
        for f in sorted(set(g_app) & set(g_api)):
            com = sorted(set(g_app[f]) & set(g_api[f]))
            if not com:
                continue
            da = {q: [float(a.alvo in s) for s in g_app[f][q]] for q in com}
            db = {q: [float(a.alvo in s) for s in g_api[f][q]] for q in com}
            m = lambda d: sum(sum(v) / len(v) for v in d.values()) / len(d)
            c = E.comparar(da, db, 2000, rng)
            igual = sum((sum(da[q]) > 0) == (sum(db[q]) > 0) for q in com)
            js = [len(x & y) / len(x | y) if (x | y) else 1.0 for q in com for x in g_app[f][q] for y in g_api[f][q]]
            L.append(f"| {f} | {len(com)} | {E.pct(m(da))} | {E.pct(m(db))} | {100 * (m(da) - m(db)):+.0f} p.p. | {c[1]:.3f} | " if c else
                     f"| {f} | {len(com)} | {E.pct(m(da))} | {E.pct(m(db))} | {100 * (m(da) - m(db)):+.0f} p.p. | — | ")
            L[-1] += f"{igual} de {len(com)} | {sum(js) / len(js):.2f} |"
        fora = sorted(set(g_app) - set(g_api))
        if fora:
            L += ["", "Apps sem respostas da API do mesmo fornecedor para comparar: " + ", ".join(fora) + "."]
    (HERE / "out").mkdir(exist_ok=True)
    (HERE / "out" / "calibracao.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print("\n".join(L))


def main():
    ap = argparse.ArgumentParser()
    sp = ap.add_subparsers(dest="cmd", required=True)
    x = sp.add_parser("amostra")
    x.add_argument("--n", type=int, default=18)
    x.set_defaults(fn=cmd_amostra)
    y = sp.add_parser("comparar")
    y.add_argument("--alvo", default="BB")
    y.set_defaults(fn=cmd_comparar)
    a = ap.parse_args()
    a.fn(a)


if __name__ == "__main__":
    main()
