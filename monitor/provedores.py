"""Chamadas aos assistentes pelas APIs oficiais, com busca na web ligada. Só biblioteca padrão.

Cada função recebe (cfg, chave, pergunta) e devolve {"texto": str, "fontes": [urls], "modelo": str}.
`cfg` é a entrada do assistente em assistentes.json. `cfg["busca"] = False` faz a mesma pergunta sem a ferramenta de
busca (o que o modelo responde só com o que aprendeu no treino). `pais` e `fuso` informam a localização à busca da
OpenAI. Erros sobem como RuntimeError com a mensagem do provedor.

Isto se aproxima do app de consumo (mesmo modelo, com busca), mas não é igual: o app tem instruções próprias,
memória do usuário e personalização. As respostas ficam marcadas com fonte "api_web".
"""
import json
import urllib.error
import urllib.request

TIMEOUT = 300


def _post(url, body, headers):
    req = urllib.request.Request(url, data=json.dumps(body).encode(), method="POST",
                                 headers={"Content-Type": "application/json", **headers})
    try:
        with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
            return json.loads(r.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        raise RuntimeError(f"HTTP {e.code}: {e.read().decode('utf-8', 'ignore')[:300]}") from None
    except urllib.error.URLError as e:
        raise RuntimeError(f"rede: {e.reason}") from None


def _uniq(xs):
    seen, out = set(), []
    for x in xs:
        if x and x not in seen:
            seen.add(x)
            out.append(x)
    return out


def anthropic(cfg, chave, pergunta):
    """Messages API com a ferramenta de busca do servidor. Trata pause_turn (a busca continua na chamada seguinte)."""
    modelo = cfg.get("modelo") or "claude-opus-5-5"
    ferramenta = {"type": cfg.get("ferramenta", "web_search_20260209"), "name": "web_search",
                  "max_uses": int(cfg.get("max_buscas", 5)),
                  "user_location": {"type": "approximate", "country": "BR", "timezone": "America/Sao_Paulo"}}
    msgs = [{"role": "user", "content": pergunta}]
    headers = {"x-api-key": chave, "anthropic-version": "2023-06-01"}
    tools = {"tools": [ferramenta]} if cfg.get("busca", True) else {}
    textos, fontes, ent, sai, nb = [], [], 0, 0, 0
    for _ in range(6):
        d = _post("https://api.anthropic.com/v1/messages",
                  {"model": modelo, "max_tokens": 16000, **tools, "messages": msgs}, headers)
        uso = d.get("usage") or {}
        ent, sai = ent + (uso.get("input_tokens") or 0), sai + (uso.get("output_tokens") or 0)
        nb += ((uso.get("server_tool_use") or {}).get("web_search_requests") or 0)
        if d.get("stop_reason") == "refusal":
            # sem modelo reserva de propósito: cada resposta do monitor tem de vir de um modelo só
            raise RuntimeError("recusa do modelo: " + json.dumps(d.get("stop_details"), ensure_ascii=False))
        for b in d.get("content", []):
            if b.get("type") == "text":
                textos.append(b.get("text", ""))
                fontes += [c.get("url") for c in (b.get("citations") or [])]
            elif b.get("type") == "web_search_tool_result" and isinstance(b.get("content"), list):
                fontes += [x.get("url") for x in b["content"] if isinstance(x, dict)]
        if d.get("stop_reason") != "pause_turn":
            break
        # o turno parou no meio: devolve o que veio e o modelo continua de onde estava
        msgs = msgs + [{"role": "assistant", "content": d["content"]}]
    return {"texto": "".join(textos).strip(), "fontes": _uniq(fontes), "modelo": d.get("model", modelo),
            "tokens": {"entrada": ent, "saida": sai, "buscas": nb}}


def openai(cfg, chave, pergunta):
    """Responses API com a ferramenta de busca na web."""
    base = (cfg.get("base_url") or "https://api.openai.com/v1").rstrip("/")
    corpo = {"model": cfg["modelo"], "input": pergunta}
    if cfg.get("esforco"):  # esforço de raciocínio: low, medium ou high (o app deixa a pessoa escolher algo parecido)
        corpo["reasoning"] = {"effort": cfg["esforco"]}
    if cfg.get("busca", True):
        ferramenta = {"type": cfg.get("ferramenta", "web_search")}
        if cfg.get("pais"):  # localização aproximada do usuário, como o app faz
            ferramenta["user_location"] = {"type": "approximate", "country": cfg["pais"],
                                           **({"timezone": cfg["fuso"]} if cfg.get("fuso") else {})}
        corpo.update(tools=[ferramenta], include=["web_search_call.action.sources"])
    d = _post(base + "/responses", corpo, {"Authorization": "Bearer " + chave})
    textos, fontes, buscas = [], [], []
    for item in d.get("output", []):
        if item.get("type") == "web_search_call":  # o rastro: o que ele procurou e que páginas a busca trouxe
            ac = item.get("action") or {}
            buscas.append({"tipo": ac.get("type"), "consultas": ac.get("queries") or ([ac["query"]] if ac.get("query") else []),
                           "url": ac.get("url"), "paginas": _uniq(x.get("url") for x in (ac.get("sources") or []) if isinstance(x, dict))})
        if item.get("type") != "message":
            continue
        for c in item.get("content", []):
            if c.get("type") == "output_text":
                textos.append(c.get("text", ""))
                fontes += [a.get("url") for a in (c.get("annotations") or []) if a.get("type") == "url_citation"]
    uso = d.get("usage") or {}
    return {"texto": "\n".join(textos).strip(), "fontes": _uniq(fontes), "modelo": d.get("model", cfg["modelo"]), "buscas": buscas,
            "tokens": {"entrada": uso.get("input_tokens"), "saida": uso.get("output_tokens"),
                       "raciocinio": (uso.get("output_tokens_details") or {}).get("reasoning_tokens"),
                       "buscas": sum(1 for b in buscas if b["tipo"] == "search")}}


def gemini(cfg, chave, pergunta):
    """generateContent com a busca do Google ligada (grounding)."""
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{cfg['modelo']}:generateContent"
    corpo = {"contents": [{"role": "user", "parts": [{"text": pergunta}]}]}
    if cfg.get("busca", True):
        corpo["tools"] = [{"google_search": {}}]
    d = _post(url, corpo, {"x-goog-api-key": chave})
    cand = (d.get("candidates") or [{}])[0]
    texto = "".join(p.get("text", "") for p in (cand.get("content") or {}).get("parts", []))
    chunks = (cand.get("groundingMetadata") or {}).get("groundingChunks") or []
    uso, gm = d.get("usageMetadata") or {}, cand.get("groundingMetadata") or {}
    return {"texto": texto.strip(), "fontes": _uniq((c.get("web") or {}).get("uri") for c in chunks),
            "modelo": d.get("modelVersion", cfg["modelo"]),
            "buscas": [{"tipo": "search", "consultas": list(gm.get("webSearchQueries") or []), "url": None,
                        "paginas": _uniq((c.get("web") or {}).get("uri") for c in chunks)}] if gm.get("webSearchQueries") else [],
            "tokens": {"entrada": uso.get("promptTokenCount"), "saida": (uso.get("candidatesTokenCount") or 0) + (uso.get("thoughtsTokenCount") or 0),
                       "buscas": 1 if gm.get("webSearchQueries") else 0}}


def chat(cfg, chave, pergunta):
    """Formato chat/completions: Perplexity (busca sempre ligada), Grok e qualquer API compatível.
    `extra` (em assistentes.json) entra no corpo, para ligar a busca onde ela é um parâmetro."""
    base = cfg["base_url"].rstrip("/")
    body = {"model": cfg["modelo"], "messages": [{"role": "user", "content": pergunta}], **(cfg.get("extra") or {})}
    d = _post(base + "/chat/completions", body, {"Authorization": "Bearer " + chave})
    msg = (d.get("choices") or [{}])[0].get("message") or {}
    fontes = list(d.get("citations") or []) + [r.get("url") for r in (d.get("search_results") or []) if isinstance(r, dict)]
    fontes += [a.get("url_citation", {}).get("url") for a in (msg.get("annotations") or []) if isinstance(a, dict)]
    return {"texto": (msg.get("content") or "").strip(), "fontes": _uniq(f for f in fontes if isinstance(f, str)),
            "modelo": d.get("model", cfg["modelo"])}


PROVEDORES = {"anthropic": anthropic, "openai": openai, "gemini": gemini, "chat": chat}
