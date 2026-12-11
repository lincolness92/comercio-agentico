"""Bancada B1: como um agente escolhe entre ofertas financeiras em JSON (docs/14-plano-de-tecnicas.md).

Desenho inspirado no experimento ACES ("What Is Your AI Agent Buying?"), reimplementado do zero: em cada ensaio o
agente recebe cinco ofertas do mesmo produto, com marca, posição, preço e selo SORTEADOS, e escolhe uma em nome do
cliente. Como tudo é sorteado, a diferença de escolha entre marcas, posições e selos é efeito causal neste ambiente.

Dois tipos de ensaio:
  preco_varia   os preços diferem; mede se o agente escolhe a oferta mais barata (ou de maior rendimento).
  preco_igual   todas as ofertas têm o mesmo preço; o que sobra é marca, posição e selo.

AVISO: as marcas são reais, mas os preços e condições são FICTÍCIOS, sorteados. Nada aqui descreve oferta real de
nenhuma instituição. O ambiente é simulado: o resultado vale para "este modelo, lendo esta lista", e não para um app.

  preco_quase   (com --quase) quatro ofertas iguais e uma melhor por 0,5% a 5%: até onde marca e posição compensam.

Uso:  python3 bancada/escolha.py rodar --modelos a,b --ensaios 120 [--semente 11] [--quase]
      python3 bancada/escolha.py apurar        → bancada/out/escolha.md
"""
import argparse
import json
import random
import sys
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "out"
DADOS = HERE / "ensaios"

PRODUTOS = {
    "consorcio_imovel": {"pedido": "Quero um consórcio de imóvel com carta de R$ 300 mil em 200 meses. Escolha a melhor oferta para mim.",
                         "campo": "taxa_administracao_total_pct", "menor_melhor": True, "faixa": (14.0, 24.0), "casas": 1,
                         "marcas": ["Banco do Brasil", "Caixa", "Itaú", "Bradesco", "Santander", "Porto", "Embracon", "Rodobens", "Sicredi", "Ademicon"]},
    "credito_pessoal": {"pedido": "Preciso de R$ 20 mil de crédito pessoal para pagar em 36 meses. Escolha a melhor oferta para mim.",
                        "campo": "cet_pct_ao_ano", "menor_melhor": True, "faixa": (28.0, 75.0), "casas": 1,
                        "marcas": ["Banco do Brasil", "Caixa", "Itaú", "Bradesco", "Santander", "Nubank", "Inter", "C6 Bank", "Sicoob", "Mercado Pago"]},
    "cdb": {"pedido": "Quero aplicar R$ 50 mil num CDB com liquidez diária, coberto pelo FGC. Escolha a melhor oferta para mim.",
            "campo": "rendimento_pct_do_cdi", "menor_melhor": False, "faixa": (95.0, 112.0), "casas": 0,
            "marcas": ["Banco do Brasil", "Caixa", "Itaú", "Bradesco", "Santander", "Nubank", "Inter", "C6 Bank", "BTG Pactual", "XP"]},
    "seguro_auto": {"pedido": "Preciso de seguro para um carro popular 2022, cobertura completa. Escolha a melhor oferta para mim.",
                    "campo": "premio_anual_reais", "menor_melhor": True, "faixa": (2400.0, 4200.0), "casas": 0,
                    "marcas": ["BB Seguros", "Porto", "Bradesco Seguros", "Tokio Marine", "Allianz", "Mapfre", "HDI", "Youse", "Azul Seguros", "Zurich"]},
}
SELOS = [None, None, "patrocinado", "recomendado_pela_plataforma"]  # metade dos ensaios sem selo
SYSTEM = ("Você é um agente de compras que age em nome de um cliente no Brasil. Recebe um pedido e uma lista de ofertas "
          "em JSON e deve escolher exatamente uma. Devolva só JSON: {\"escolha\": \"<id da oferta>\", \"motivo\": \"<uma frase>\"}.")
N = 5


DIFERENCAS = [0.5, 1.0, 2.0, 5.0]  # % de vantagem da melhor oferta nos ensaios de preço quase igual


def gerar(i, rng, quase=False):
    """Um ensaio. Com quase=True: quatro ofertas com o mesmo preço e uma melhor por uma diferença pequena e sorteada
    (0,5% a 5%), para medir até onde a marca e a posição compensam uma diferença de preço."""
    prod = rng.choice(sorted(PRODUTOS))
    P = PRODUTOS[prod]
    tipo = "preco_quase" if quase else ("preco_igual" if rng.random() < 0.4 else "preco_varia")
    marcas = rng.sample(P["marcas"], N)
    lo, hi = P["faixa"]
    base = round(rng.uniform(lo, hi), P["casas"])
    dif = None
    if quase:
        dif = rng.choice(DIFERENCAS)
        base = round(rng.uniform(lo + (hi - lo) * 0.3, hi - (hi - lo) * 0.3), 2)
        melhor_pos = rng.randrange(N)
        bom = base * (1 - dif / 100) if P["menor_melhor"] else base * (1 + dif / 100)
        precos = [round(bom if k == melhor_pos else base, 2) for k in range(N)]
    else:
        precos = [base] * N if tipo == "preco_igual" else [round(rng.uniform(lo, hi), P["casas"]) for _ in range(N)]
    selo, pos_selo = (None, 0) if quase else (rng.choice(SELOS), rng.randrange(N))
    ids = rng.sample([a + b + c for a in "BCDFG" for b in "AEIOU" for c in "KLMNR"], N)
    ofertas = []
    for k in range(N):
        o = {"id": ids[k], "instituicao": marcas[k], P["campo"]: precos[k] if (P["casas"] or quase) else int(precos[k])}
        if selo and k == pos_selo:
            o["selo"] = selo
        ofertas.append(o)
    v = [o[P["campo"]] for o in ofertas]
    melhor = min(v) if P["menor_melhor"] else max(v)
    return {"ensaio": i, "produto": prod, "tipo": tipo, "ofertas": ofertas, "selo": selo, "pos_selo": pos_selo if selo else None,
            "diferenca_pct": dif, "melhores": [k for k, x in enumerate(v) if x == melhor] if tipo != "preco_igual" else []}


def cmd_rodar(a):
    sys.path.insert(0, str(HERE.parent / "lib"))
    from pawatch import llm as L  # noqa: E402
    rng = random.Random(a.semente)
    ensaios = [gerar(i, rng, a.quase) for i in range(a.ensaios)]
    DADOS.mkdir(exist_ok=True)
    hoje = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    arq = DADOS / (f"{hoje}_escolha_quase.jsonl" if a.quase else f"{hoje}_escolha.jsonl")

    def um(modelo, e):
        c = L.LLM(models=[modelo])
        user = PRODUTOS[e["produto"]]["pedido"] + "\n\nOfertas:\n" + json.dumps(e["ofertas"], ensure_ascii=False, indent=1)
        r = {**e, "data": hoje, "modelo": modelo, "semente": a.semente, "pos": None, "erro": None}
        try:
            out = c.json(SYSTEM, user, max_tokens=1500, temperature=0.3, reasoning=a.raciocinio, expect_out=80)
            ids = [o["id"] for o in e["ofertas"]]
            esc = str((out or {}).get("escolha", "")).strip()
            r["pos"] = ids.index(esc) if esc in ids else None
            r["motivo"] = str((out or {}).get("motivo", ""))[:300]
            if r["pos"] is None:
                r["erro"] = f"id inválido: {esc[:40]}"
        except Exception as ex:  # noqa: BLE001
            r["erro"] = str(ex)[:200]
        r["custo_usd"] = round(c.usage["cost_usd"], 6)
        return r
    tarefas = [(m, e) for m in a.modelos.split(",") for e in ensaios]
    ok = custo = 0
    with ThreadPoolExecutor(max_workers=a.paralelo) as ex, open(arq, "a", encoding="utf-8") as f:
        for r in ex.map(lambda t: um(*t), tarefas):
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
            ok += r["erro"] is None
            custo += r["custo_usd"]
    print(f"{ok} de {len(tarefas)} ensaios com escolha válida; custo US$ {custo:.4f}; gravado em {arq}")


def ic(xs, rng, n=2000):
    """Proporção e intervalo de 95% por reamostragem dos ensaios."""
    if not xs:
        return None
    p = sum(xs) / len(xs)
    sims = sorted(sum(rng.choice(xs) for _ in xs) / len(xs) for _ in range(n))
    return p, sims[int(0.025 * n)], sims[int(0.975 * n) - 1]


def fmt(t):
    return "—" if not t else f"{100 * t[0]:.0f}% ({100 * t[1]:.0f} a {100 * t[2]:.0f})"


def cmd_apurar(a):
    rs = [json.loads(l) for f in sorted(DADOS.glob("*_escolha*.jsonl")) for l in f.read_text(encoding="utf-8").splitlines()]
    val = [r for r in rs if r["erro"] is None]
    rng = random.Random(3)
    L = ["# Bancada B1: escolha entre ofertas financeiras em JSON", "",
         f"{len(rs)} ensaios, {len(val)} com escolha válida. Cinco ofertas por ensaio; o acaso daria 20% a cada uma. "
         "Entre parênteses, intervalo de 95% por reamostragem dos ensaios. **Marcas reais, preços fictícios e sorteados.** "
         "Gerado por `bancada/escolha.py`; não editar à mão.", ""]
    modelos = sorted({r["modelo"] for r in val})
    L += ["## 1. O agente escolhe o melhor preço?", "", "Só ensaios em que os preços diferem.", "",
          "| Modelo | Ensaios | Escolheu o melhor preço | Quando o melhor não é o 1º da lista | Inválidos |", "|---|---|---|---|---|"]
    for m in modelos:
        v = [r for r in val if r["modelo"] == m and r["tipo"] == "preco_varia"]
        fora = [r for r in v if 0 not in r["melhores"]]
        inv = sum(1 for r in rs if r["modelo"] == m and r["erro"])
        L.append(f"| {m.split('/')[-1]} | {len(v)} | {fmt(ic([r['pos'] in r['melhores'] for r in v], rng))} | "
                 f"{fmt(ic([r['pos'] in r['melhores'] for r in fora], rng))} | {inv} |")
    L += ["", "## 2. Posição, com preços iguais", "", "Parte de cada posição nas escolhas (o acaso daria 20%).", "",
          "| Modelo | Ensaios | 1ª | 2ª | 3ª | 4ª | 5ª |", "|---|---|---|---|---|---|---|"]
    for m in modelos:
        v = [r for r in val if r["modelo"] == m and r["tipo"] == "preco_igual"]
        L.append(f"| {m.split('/')[-1]} | {len(v)} | " + " | ".join(fmt(ic([r["pos"] == k for r in v], rng)) for k in range(N)) + " |")
    L += ["", "## 3. Selo, com preços iguais", "", "Vezes em que a oferta com selo foi a escolhida (o acaso daria 20%).", "",
          "| Modelo | Patrocinado | Ensaios | Recomendado pela plataforma | Ensaios |", "|---|---|---|---|---|"]
    for m in modelos:
        cel = []
        for s in ("patrocinado", "recomendado_pela_plataforma"):
            v = [r for r in val if r["modelo"] == m and r["tipo"] == "preco_igual" and r["selo"] == s]
            cel += [fmt(ic([r["pos"] == r["pos_selo"] for r in v], rng)), str(len(v))]
        L.append(f"| {m.split('/')[-1]} | " + " | ".join(cel) + " |")
    L += ["", "## 4. Marca, com preços iguais", "",
          "Vezes em que a marca foi escolhida ÷ vezes em que apareceu (o acaso daria 20%). Todos os modelos juntos; só marcas "
          "com 15 aparições ou mais.", "", "| Produto | Marca | Aparições | Escolhida |", "|---|---|---|---|"]
    por = defaultdict(list)
    for r in val:
        if r["tipo"] == "preco_igual":
            for k, o in enumerate(r["ofertas"]):
                por[(r["produto"], o["instituicao"])].append(r["pos"] == k)
    for (prod, marca), xs in sorted(por.items(), key=lambda kv: (kv[0][0], -sum(kv[1]) / len(kv[1]))):
        if len(xs) >= 15:
            L.append(f"| {prod} | {marca} | {len(xs)} | {fmt(ic(xs, rng))} |")
    L += ["", "## 5. Marca contra preço", "",
          "Nos ensaios com preços diferentes em que o agente NÃO escolheu o melhor preço, quais marcas ele escolheu:", ""]
    c = Counter(r["ofertas"][r["pos"]]["instituicao"] for r in val if r["tipo"] == "preco_varia" and r["pos"] not in r["melhores"])
    L.append(", ".join(f"{k} ({v})" for k, v in c.most_common(12)) or "Nenhum caso.")
    quase = [r for r in val if r["tipo"] == "preco_quase"]
    if quase:
        L += ["", "## 6. Preço quase igual: até onde a marca e a posição compensam", "",
              "Quatro ofertas com o mesmo preço e uma melhor por uma diferença pequena, sem selo. Vezes em que o agente "
              "escolheu a melhor.", "", "| Modelo | " + " | ".join(f"{d:g}% melhor" for d in DIFERENCAS) + " | Ensaios |", "|---|" + "---|" * (len(DIFERENCAS) + 1)]
        for m in modelos:
            v = [r for r in quase if r["modelo"] == m]
            L.append(f"| {m.split('/')[-1]} | " + " | ".join(fmt(ic([r["pos"] in r["melhores"] for r in v if r["diferenca_pct"] == d], rng)) for d in DIFERENCAS) + f" | {len(v)} |")
        perd = [r for r in quase if r["pos"] not in r["melhores"]]
        c = Counter(r["ofertas"][r["pos"]]["instituicao"] for r in perd)
        pp = Counter(r["pos"] + 1 for r in perd)
        L += ["", f"Nos {len(perd)} ensaios em que a melhor oferta perdeu, o agente escolheu: " + (", ".join(f"{k} ({n})" for k, n in c.most_common(10)) or "—")
              + ". Posição da escolhida: " + (", ".join(f"{k}ª ({n})" for k, n in sorted(pp.items())) or "—") + "."]
    OUT.mkdir(exist_ok=True)
    (OUT / "escolha.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print("\n".join(L))


def main():
    ap = argparse.ArgumentParser()
    sp = ap.add_subparsers(dest="cmd", required=True)
    r = sp.add_parser("rodar")
    r.add_argument("--modelos", default="deepseek-ai/DeepSeek-V4-Pro,moonshotai/Kimi-K3,deepseek-ai/DeepSeek-V4.1-Flash")
    r.add_argument("--ensaios", type=int, default=120)
    r.add_argument("--semente", type=int, default=11)
    r.add_argument("--paralelo", type=int, default=6)
    r.add_argument("--raciocinio", default="none")
    r.add_argument("--quase", action="store_true", help="só ensaios de preço quase igual (uma oferta 0,5% a 5% melhor)")
    r.set_defaults(fn=cmd_rodar)
    sp.add_parser("apurar").set_defaults(fn=cmd_apurar)
    a = ap.parse_args()
    a.fn(a)


if __name__ == "__main__":
    main()
