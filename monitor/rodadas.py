"""Registro de rodadas e orçamento do monitor.

Cada execução de `coletar` é uma RODADA: recebe um identificador, e monitor/rodadas.jsonl guarda o retrato do que foi
rodado (perguntas e sua versão, modelo e configuração de cada assistente, busca ligada ou não, repetições), a
estimativa de custo feita antes e o custo apurado depois. Cada resposta carrega o identificador da rodada e o próprio
custo. Sem isso, duas rodadas com configuração diferente se misturam na apuração sem ninguém notar.

O arquivo só cresce: uma linha "inicio" e uma linha "fim" por rodada. Só biblioteca padrão.
"""
import hashlib
import json
import secrets
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
ARQ = HERE / "rodadas.jsonl"


def precos():
    return json.loads((HERE / "precos.json").read_text())


def custo(modelo, tokens, tabela=None):
    """(dólares, estimado?) de uma resposta. `tokens` = {"entrada", "saida", "buscas"}."""
    t = tabela or precos()
    chave = next((k for k in sorted(t["modelos"], key=len, reverse=True) if (modelo or "").startswith(k)), None)
    p = t["modelos"][chave] if chave else t["padrao"]
    tk = tokens or {}
    usd = ((tk.get("entrada") or 0) * p["entrada"] + (tk.get("saida") or 0) * p["saida"]) / 1e6 + (tk.get("buscas") or 0) * p["mil_buscas"] / 1e3
    return round(usd, 6), chave is None


def _tokens_da_resposta(r):
    tk = dict(r.get("tokens") or {})
    if tk and tk.get("buscas") is None:  # respostas antigas: o número de buscas sai do rastro
        tk["buscas"] = sum(1 for b in (r.get("buscas") or []) if b.get("tipo") == "search")
    return tk


def media_historica(assistente, fonte):
    """Tokens médios por resposta desse assistente nessa fonte, ou None se não há histórico com tokens."""
    n, ac = 0, {"entrada": 0, "saida": 0, "buscas": 0}
    for arq in list((HERE / "respostas").glob(f"*_{fonte}.jsonl")) + (list((HERE / "rastros").glob("*.jsonl")) if fonte == "api_web" else []):
        for l in arq.read_text(encoding="utf-8").splitlines():
            r = json.loads(l)
            tk = _tokens_da_resposta(r)
            if r.get("assistente") == assistente and r.get("fonte") == fonte and tk.get("entrada"):
                n += 1
                for k in ac:
                    ac[k] += tk.get(k) or 0
    return {k: v / n for k, v in ac.items()} if n else None


def estimar(ativos, n_por_assistente, sem_busca):
    """Custo previsto da rodada: {assistente: (dólares, base da estimativa)} e o total."""
    t = precos()
    fonte = "api_sem_busca" if sem_busca else "api_web"
    out, total = {}, 0.0
    for nome, cfg in ativos.items():
        m = media_historica(nome, fonte)
        base = "histórico deste assistente" if m else "padrão sem histórico"
        m = m or t["sem_historico"]["sem_busca" if sem_busca else "com_busca"]
        usd, est = custo(cfg["modelo"], m, t)
        out[nome] = (usd * n_por_assistente[nome], base + (", modelo fora da tabela de preços" if est else ""))
        total += out[nome][0]
    return out, total


def versao_perguntas(pedidos):
    h = hashlib.sha256("\n".join(f"{p['id']}\t{p['texto']}" for p in sorted(pedidos, key=lambda p: p["id"])).encode()).hexdigest()[:12]
    return h


def abrir(comando, fonte, ativos, pedidos, repeticoes, estimativa, teto, extra=None):
    agora = datetime.now(timezone.utc)
    rid = agora.strftime("%Y%m%dT%H%MZ") + "-" + secrets.token_hex(2)
    conf = {n: {k: v for k, v in c.items() if k != "chave_env"} for n, c in ativos.items()}
    reg = {"evento": "inicio", "rodada": rid, "quando": agora.isoformat(timespec="seconds"), "comando": comando, "fonte": fonte,
           "assistentes": conf, "perguntas": {"n": len(pedidos), "ids": [p["id"] for p in pedidos], "hash": versao_perguntas(pedidos)},
           "repeticoes": repeticoes, "estimativa_usd": round(estimativa, 4), "teto_usd": teto, **(extra or {})}
    with open(ARQ, "a", encoding="utf-8") as f:
        f.write(json.dumps(reg, ensure_ascii=False) + "\n")
    return rid


def fechar(rid, **resultado):
    reg = {"evento": "fim", "rodada": rid, "quando": datetime.now(timezone.utc).isoformat(timespec="seconds"), **resultado}
    with open(ARQ, "a", encoding="utf-8") as f:
        f.write(json.dumps(reg, ensure_ascii=False) + "\n")


def ler():
    """{rodada: retrato}, juntando as linhas de início e fim."""
    out = {}
    if ARQ.exists():
        for l in ARQ.read_text(encoding="utf-8").splitlines():
            r = json.loads(l)
            out.setdefault(r["rodada"], {}).update({k: v for k, v in r.items() if k != "evento"} | ({"fim": r["quando"]} if r["evento"] == "fim" else {}))
    return out


def rodada_de(r):
    """Identificador da rodada de uma resposta. Respostas anteriores ao registro recebem um identificador pela data."""
    return r.get("rodada") or f"antes-do-registro-{r.get('data')}"
