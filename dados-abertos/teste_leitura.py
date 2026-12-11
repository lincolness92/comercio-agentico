"""O assistente consegue ler uma página montada por JavaScript?

Pede ao assistente, pela API oficial com a ferramenta de busca, que abra um endereço e copie o começo do texto
principal. Compara a resposta com o que guardamos da página: o texto VISÍVEL no HTML (o que um leitor sem JavaScript
recebe) e o texto que está só em ATRIBUTOS de componentes (o que o navegador mostra depois de executar JavaScript).
Se a resposta traz frases que só existem nos atributos, o conteúdo chegou ao modelo por algum caminho (leitor que
executa JavaScript, índice de buscador que renderiza, ou leitura do HTML cru). Se o modelo diz que não achou texto, ou
só repete título e menu, a página não chegou.

Limite: o teste mostra SE o texto chega, não POR QUAL caminho. Páginas de controle (com texto no HTML) dizem se o
método funciona. Uma chamada por página; cada uma custa centavos e passa pelo registro de custo de monitor/rodadas.py.

Uso:  OPENAI_API_KEY=... python3 dados-abertos/teste_leitura.py [--assistente "ChatGPT (gpt-6.2-sol)"] url1 url2 ...
      (sem endereços: usa a lista padrão abaixo)          → dados-abertos/out/teste_leitura.md e .jsonl
"""
import json
import os
import re
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "monitor"))
import paginas as P  # noqa: E402
import rodadas as R  # noqa: E402
from provedores import PROVEDORES  # noqa: E402

PADRAO = ["https://www.bb.com.br/site/pra-voce/emprestimo/emprestimo-pessoal/",
          "https://www.bb.com.br/site/pra-voce/consorcios/consorcio-de-imoveis/",
          "https://www.bb.com.br/site/investimentos/investindo-renda-fixa/",
          "https://blog.bb.com.br/consorcio-imobiliario-tudo-o-que-voce-precisa-saber/",
          "https://nubank.com.br/contratos"]
PEDIDO = ("Abra a página {u} e copie, sem alterar nenhuma palavra, as cinco primeiras frases do texto principal da página "
          "(o conteúdo sobre o produto ou o assunto, e não o menu, o cabeçalho ou o rodapé). Se não conseguir abrir a página, ou se ela vier "
          "sem texto principal, diga exatamente isso e descreva o que você recebeu. Não complete com o que você sabe de memória.")


def pedacos(t, n=5):
    w = re.findall(r"\w+", t.lower())
    return {" ".join(w[i:i + n]) for i in range(len(w) - n + 1)}


def main():
    args = sys.argv[1:]
    nome = "ChatGPT (gpt-6.2-sol)"
    if "--assistente" in args:
        i = args.index("--assistente")
        nome = args[i + 1]
        del args[i:i + 2]
    urls = args or PADRAO
    cfg = json.loads((HERE.parent / "monitor" / "assistentes.json").read_text())["assistentes"][nome]
    chave = os.environ.get(cfg["chave_env"])
    if not chave:
        sys.exit(f"defina {cfg['chave_env']}; nada foi chamado")
    out = HERE / "out"
    out.mkdir(exist_ok=True)
    L = ["# O assistente lê páginas montadas por JavaScript?", "",
         f"Assistente: {nome}, pela API oficial com busca, em {time.strftime('%d/%m/%Y')}. Para cada página, pedimos a cópia das primeiras frases do "
         "texto principal e contamos quantos trechos de cinco palavras da resposta existem no texto visível do HTML e quantos só existem nos atributos "
         "(o que o navegador monta com JavaScript). Gerado por `dados-abertos/teste_leitura.py`.", "",
         "| Página | Letras visíveis no HTML | Letras em atributos | Trechos da resposta no visível | Trechos só nos atributos | Abriu a página | Leitura |", "|---|---|---|---|---|---|---|"]
    with open(out / "teste_leitura.jsonl", "a", encoding="utf-8") as f:
        for u in urls:
            p = P.caminho(u)
            html = ""
            if p.exists():
                import gzip
                with gzip.open(p, "rt", encoding="utf-8") as g:
                    html = json.load(g).get("html") or ""
            vis, atr = P._texto_visivel(html), P._texto_de_atributos(html)
            try:
                r = PROVEDORES[cfg["provedor"]](cfg, chave, PEDIDO.format(u=u))
                erro = None
            except Exception as e:  # noqa: BLE001
                r, erro = {"texto": "", "buscas": [], "tokens": {}, "modelo": cfg["modelo"]}, str(e)[:150]
            pr, pv, pa = pedacos(r["texto"]), pedacos(vis), pedacos(atr)
            n_vis, n_atr = len(pr & pv), len((pr & pa) - pv)
            abriu = any(b.get("tipo") != "search" and (b.get("url") or "").rstrip("/") == u.rstrip("/") for b in r.get("buscas") or [])
            leitura = ("erro" if erro else "sem retrato para comparar" if not html else
                       "leu conteúdo que só existe com JavaScript" if n_atr >= 8 else
                       "leu o texto do HTML" if n_vis >= 8 and len(vis) >= 400 else "não trouxe o texto da página")
            usd = R.custo(r.get("modelo"), r.get("tokens"))[0]
            f.write(json.dumps({"data": time.strftime("%Y-%m-%d"), "assistente": nome, "url": u, "resposta": r["texto"], "buscas": r.get("buscas"),
                                "no_visivel": n_vis, "so_atributos": n_atr, "abriu": abriu, "leitura": leitura, "custo_usd": usd, "erro": erro}, ensure_ascii=False) + "\n")
            L.append(f"| {u.replace('https://', '')[:70]} | {len(vis)} | {len(atr)} | {n_vis} | {n_atr} | {'sim' if abriu else 'não'} | {leitura} |")
            print(L[-1], f"(US$ {usd:.3f})")
    (out / "teste_leitura.md").write_text("\n".join(L) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
