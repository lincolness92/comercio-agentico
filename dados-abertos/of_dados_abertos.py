"""Open Finance Brasil, dados abertos (Fase 1 e Fase 4 aberta) e Open Insurance (produtos): BB contra pares.

Pergunta: um agente de IA já consegue achar e comparar produtos de banco pelos dados abertos regulados?
E como estão os dados do BB contra os pares?

Uso (da raiz do repositório; Python 3.10+, só stdlib; certifi é usado se existir):
    python3 dados-abertos/of_dados_abertos.py            # coleta e análise
    python3 dados-abertos/of_dados_abertos.py --so-analise [--data AAAA-MM-DD]

Coleta:
- Diretórios oficiais de participantes:
  https://data.directory.openbankingbrasil.org.br/participants (Open Finance Brasil)
  https://data.directory.opinbrasil.com.br/participants (Open Insurance Brasil)
- Para cada instituição, os endpoints públicos (famílias "opendata-*" e "channels_*" no OF; "products-services_*"
  no OPIN) que o próprio participante registrou no diretório. Sem autenticação. TLS verificado sempre.
- TLS: primeiro com o repositório padrão (certifi/Mozilla). Se a cadeia falhar, tenta de novo somando a raiz
  ICP-Brasil v10, baixada do ITI por HTTPS verificado e conferida pelo SHA-256. Nunca desliga a verificação.
  A coluna "tls" de of_chamadas.csv diz qual caminho abriu.
- BCB (Olinda), taxas de juros por instituição do último período publicado: referência para a pergunta 1.
- Brutos em dados-abertos/raw/<data>/ (fora do git). Índice das chamadas em <data>/_chamadas.json.

Saídas (dados-abertos/out/):
- of_familias.csv: famílias de API públicas no diretório e quantos servidores registram cada uma.
- of_chamadas.csv: uma linha por instituição × família (status, TLS, versão, registros, páginas, tempo, problemas).
- of_qualidade.csv: uma linha por instituição × família de produto, com % de produtos com preço útil.
- of_cobertura.csv: matriz instituição × família (registros, vazio, erro, ausente; "(ICP)" = só com raiz ICP).
- of_resumo.csv: placar por instituição.
- of_q1_emprestimo_pessoal.csv e of_q1_resumo.csv (com o BCB), of_q2_cartao_anuidade.csv e of_q2_resumo.csv,
  of_q3_renda_fixa.csv e of_q3_resumo.csv: as três perguntas de agente.
- of_seguros_opin.csv: Open Insurance, famílias de produto por seguradora dos grupos.
"""

import argparse
import csv
import datetime as dt
import gzip
import json
import re
import ssl
import sys
import threading
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = Path(__file__).resolve().parent / "out"
RAWBASE = ROOT / "dados-abertos" / "raw"  # brutos fora do git (.gitignore)

DIR_OF = "https://data.directory.openbankingbrasil.org.br/participants"
DIR_OPIN = "https://data.directory.opinbrasil.com.br/participants"
UA = "Mozilla/5.0 (compatible; opendata-research-client/1.0)"
PAUSA = 0.4  # segundos entre chamadas ao mesmo host
MAX_PAG_PRODUTO = 1000  # o Sicoob publica por cooperativa: 765 páginas só de cartão PF
MAX_PAG_CANAL = 2  # canais (agências, correspondentes) podem ter milhares de registros; basta o meta

# Instituição -> (CNPJ da organização no diretório OF, servidores em ordem de preferência)
INST = {
    "BB": ("00000000000191", ["Banco do Brasil"]),
    "Caixa": ("00360305000104", ["CAIXA"]),
    "Itaú": ("60701190000104", ["Itaú", "Itaú Empresas"]),
    "Bradesco": ("60746948000112", ["Bradesco Pessoa Física", "Bradesco Pessoa Jurídica", "Bradesco Empresas e Negócios"]),
    "Santander": ("90400888000142", ["Banco Santander Pessoa Física", "Banco Santander Pessoa Jurídica"]),
    "Nubank": ("18236120000158", ["Nubank"]),
    "Inter": ("00416968000101", ["Banco Inter PF", "Banco Inter PJ"]),
    "Sicredi": ("03795072000160", ["Sicredi"]),
    "Sicoob": ("04891850000188", ["Sicoob"]),
}
# Seguradoras/previdência/capitalização dos mesmos grupos no Open Insurance (CNPJ -> grupo)
# Raiz do CNPJ usada pelo BCB no ranking de taxas de juros (Olinda). Nubank: Nu Financeira; Sicredi e Sicoob: bancos dos
# sistemas (aproximação: as cooperativas singulares não aparecem uma a uma no ranking)
CNPJ8_BCB = {"00000000": "BB", "00360305": "Caixa", "60701190": "Itaú", "60746948": "Bradesco", "90400888": "Santander",
             "30680829": "Nubank", "00416968": "Inter", "01181521": "Sicredi", "02038232": "Sicoob"}
OLINDA = "https://olinda.bcb.gov.br/olinda/servico/taxaJuros/versao/v2/odata/TaxasJurosDiariaPorInicioPeriodo"
# valores de exemplo da especificação opendata-loans 1.0.1 (minimumRate, maximumRate)
EXEMPLO_SPEC = ("0.045600", "0.686500")

OPIN_GRUPO = {
    "28196889000143": "BB", "27665207000131": "BB", "15138043000105": "BB",  # Brasilseg, Brasilprev, Brasilcap
    "03730204000176": "Caixa",  # Caixa Vida e Previdência
    "61557039000107": "Itaú",
    "33055146000193": "Bradesco",
    "87376109000106": "Santander", "03209092000102": "Santander", "30617319000121": "Santander",
}

PRODUTO = [  # famílias de produto PF/PJ da Fase 1 e Fase 4 aberta (ordem da tabela)
    "opendata-accounts_personal-accounts", "opendata-accounts_business-accounts",
    "opendata-creditcards_personal-credit-cards", "opendata-creditcards_business-credit-cards",
    "opendata-loans_personal-loans", "opendata-loans_business-loans",
    "opendata-financings_personal-financings", "opendata-financings_business-financings",
    "opendata-invoicefinancings_personal-invoice-financings", "opendata-invoicefinancings_business-invoice-financings",
    "opendata-unarranged_personal-unarranged-account-overdraft", "opendata-unarranged_business-unarranged-account-overdraft",
    "opendata-investments_bank-fixed-incomes", "opendata-investments_credit-fixed-incomes",
    "opendata-investments_funds", "opendata-investments_treasure-titles", "opendata-investments_variable-incomes",
    "opendata-exchange_online-rates", "opendata-exchange_vet-values",
    "opendata-acquiring-services_personals", "opendata-acquiring-services_businesses",
    "opendata-insurance_personals", "opendata-pension_risk-coverages", "opendata-pension_survival-coverages",
    "opendata-capitalization_bonds",
]
CANAIS = ["channels_branches", "channels_electronic-channels", "channels_phone-channels",
          "channels_banking-agents", "channels_shared-automated-teller-machines"]
CURTO = {f: f.replace("opendata-", "") for f in PRODUTO + CANAIS}


# ---------------------------------------------------------------- rede

def _ctx():
    try:
        import certifi  # noqa: PLC0415
        return ssl.create_default_context(cafile=certifi.where())
    except ImportError:
        return ssl.create_default_context()


CTX = _ctx()
ICP_URL = "https://acraiz.icpbrasil.gov.br/credenciadas/RAIZ/ICP-Brasilv10.crt"  # raiz ICP-Brasil v10 (ITI)
ICP_SHA256 = "6E:0B:FF:06:9A:26:99:4C:15:DE:2C:48:88:CC:54:AF:84:88:2E:54:95:B7:FB:F6:6B:E9:CC:FF:EC:74:89:F6"
CTX_ICP = None  # certifi + raiz ICP-Brasil; montado na coleta (baixada por HTTPS verificado e conferida pelo SHA-256)
_locks = {}
_ultimo = {}


def get(url, timeout=45, ctx=None):
    """GET com TLS verificado. Devolve (status, headers, corpo bytes, erro, segundos)."""
    host = urllib.parse.urlparse(url).netloc
    lk = _locks.setdefault(host, threading.Lock())
    with lk:
        espera = PAUSA - (time.time() - _ultimo.get(host, 0))
        if espera > 0:
            time.sleep(espera)
        t0 = time.time()
        # Cache-Control: o Open Insurance (Itaú, Brasilprev) devolve 400 sem esse cabeçalho
        req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json",
                                                   "Cache-Control": "no-cache"})
        try:
            with urllib.request.urlopen(req, timeout=timeout, context=ctx or CTX) as r:
                corpo = r.read()
                # o Itaú manda gzip (com Content-Encoding) mesmo sem Accept-Encoding no pedido
                if (r.headers.get("Content-Encoding") or "").lower() == "gzip" or corpo[:2] == b"\x1f\x8b":
                    corpo = gzip.decompress(corpo)
                res = (r.status, dict(r.headers), corpo, None, time.time() - t0)
        except urllib.error.HTTPError as e:
            res = (e.code, dict(e.headers or {}), e.read() if e.fp else b"", f"HTTP {e.code}", time.time() - t0)
        except urllib.error.URLError as e:
            msg = str(e.reason)
            tipo = "TLS" if isinstance(e.reason, ssl.SSLError) or "CERTIFICATE" in msg.upper() else "rede"
            res = (None, {}, b"", f"{tipo}: {msg}"[:300], time.time() - t0)
        except Exception as e:  # noqa: BLE001  timeouts, conexão resetada
            res = (None, {}, b"", f"{type(e).__name__}: {e}"[:300], time.time() - t0)
        _ultimo[host] = time.time()
        return res


def com_pagina(url, pagina, tamanho):
    u = urllib.parse.urlparse(url)
    q = dict(urllib.parse.parse_qsl(u.query))
    q.update({"page": str(pagina), "page-size": str(tamanho)})
    return urllib.parse.urlunparse(u._replace(query=urllib.parse.urlencode(q)))


def baixar_familia(inst, fam, url, versao, pasta, max_pag):
    """Baixa todas as páginas (até max_pag). Tenta page-size=1000; se o servidor recusar, cai para 25."""
    reg = {"inst": inst, "familia": fam, "url": url, "versao_diretorio": versao, "status": None, "erro": None,
           "paginas_baixadas": 0, "registros_baixados": 0, "total_records_meta": None, "total_pages_meta": None,
           "page_size_usado": None, "segundos": 0.0, "data_header": None, "json_valido": None, "arquivos": []}
    nome = unicodedata.normalize("NFKD", f"{inst}__{fam}").encode("ascii", "ignore").decode()
    nome = re.sub(r"[^A-Za-z0-9_.-]", "_", nome)
    reg["tls"] = "padrão (certifi/Mozilla)"
    ctx = None
    st, _, _, err, _ = get(com_pagina(url, 1, 25))
    if st is None and err and err.startswith("TLS") and CTX_ICP is not None:
        st2, _, _, err2, _ = get(com_pagina(url, 1, 25), ctx=CTX_ICP)
        reg["erro_tls_padrao"] = err
        if st2 is not None:
            ctx, reg["tls"] = CTX_ICP, "só com raiz ICP-Brasil"
        else:
            reg["tls"] = "falha mesmo com raiz ICP-Brasil"
    for tamanho in (1000, 25):
        pagina, ok = 1, True
        while pagina <= max_pag:
            st, hd, corpo, err, seg = get(com_pagina(url, pagina, tamanho), ctx=ctx)
            reg["segundos"] += seg
            reg["status"], reg["erro"] = st, err
            reg["data_header"] = reg["data_header"] or hd.get("Date") or hd.get("date")
            if st != 200:
                ok = False
                break
            arq = pasta / f"{nome}__ps{tamanho}_p{pagina}.json"
            arq.write_bytes(corpo)
            reg["arquivos"].append(arq.name)
            try:
                j = json.loads(corpo)
                reg["json_valido"] = True
            except ValueError:
                reg["json_valido"], reg["erro"] = False, "corpo não é JSON"
                break
            dados = j.get("data")
            n = len(dados) if isinstance(dados, list) else (1 if dados else 0)
            reg["paginas_baixadas"] += 1
            reg["registros_baixados"] += n
            meta = j.get("meta") or {}
            reg["total_records_meta"] = meta.get("totalRecords")
            reg["total_pages_meta"] = meta.get("totalPages")
            reg["page_size_usado"] = tamanho
            prox = (j.get("links") or {}).get("next")
            tp = meta.get("totalPages")
            if not prox or n == 0 or (isinstance(tp, int) and pagina >= tp):
                break
            pagina += 1
        if ok or reg["status"] is None:
            break
        # erro HTTP com page-size=1000 (alguns servidores devolvem 400 ou 500): tenta 25
        reg.update({"paginas_baixadas": 0, "registros_baixados": 0, "arquivos": []})
    reg["segundos"] = round(reg["segundos"], 2)
    return reg


# ---------------------------------------------------------------- diretório

def endpoints_of(diretorio):
    """(inst, família) -> (url base, versão, servidor). Escolhe o 1º servidor da lista de preferência que tem a família."""
    por_cnpj = {p.get("RegistrationNumber"): p for p in diretorio}
    out = {}
    for inst, (cnpj, servidores) in INST.items():
        org = por_cnpj.get(cnpj)
        if not org:
            continue
        aserv = {a.get("CustomerFriendlyName"): a for a in org.get("AuthorisationServers") or []}
        for nome in servidores:
            a = aserv.get(nome)
            if not a:
                continue
            for r in a.get("ApiResources") or []:
                fam = r.get("ApiFamilyType")
                if fam not in PRODUTO + CANAIS or (inst, fam) in out or r.get("Status") != "Active":
                    continue
                eps = [e.get("ApiEndpoint") for e in r.get("ApiDiscoveryEndpoints") or [] if e.get("ApiEndpoint")]
                if eps:
                    out[(inst, fam)] = (eps[0], r.get("ApiVersion"), nome)
    return out


def familias_publicas(dir_of, dir_opin):
    linhas = []
    for eco, d in (("Open Finance", dir_of), ("Open Insurance", dir_opin)):
        cont = {}
        for p in d:
            for a in p.get("AuthorisationServers") or []:
                for r in a.get("ApiResources") or []:
                    f = r.get("ApiFamilyType") or ""
                    if f.startswith(("opendata", "channels", "products-services")):
                        k = (f, r.get("ApiVersion"))
                        cont.setdefault(k, set()).add(a.get("AuthorisationServerId"))
        for (f, v), s in sorted(cont.items()):
            linhas.append({"ecossistema": eco, "familia": f, "versao": v, "servidores": len(s)})
    return linhas


def endpoints_opin(dir_opin):
    out = []
    for p in dir_opin:
        grupo = OPIN_GRUPO.get(p.get("RegistrationNumber"))
        if not grupo:
            continue
        for a in p.get("AuthorisationServers") or []:
            for r in a.get("ApiResources") or []:
                f = r.get("ApiFamilyType") or ""
                if f.startswith("products-services") and r.get("Status") == "Active":
                    eps = [e.get("ApiEndpoint") for e in r.get("ApiDiscoveryEndpoints") or [] if e.get("ApiEndpoint")]
                    if eps:
                        out.append((grupo, p.get("OrganisationName"), f, r.get("ApiVersion"), eps[0]))
    return out


# ---------------------------------------------------------------- coleta

def montar_ctx_icp(pasta):
    """Baixa a raiz ICP-Brasil v10 do ITI (HTTPS verificado) e confere o SHA-256. Não desliga verificação nenhuma."""
    global CTX_ICP
    c12 = _ctx()
    c12.maximum_version = ssl.TLSVersion.TLSv1_2  # o servidor do ITI derruba o ClientHello do TLS 1.3 (OpenSSL 3.5+)
    st, _, corpo, err, _ = get(ICP_URL, ctx=c12)
    if st != 200:
        print(f"raiz ICP-Brasil indisponível: {err}", file=sys.stderr)
        return
    pem = corpo.decode("ascii", "ignore")
    der = ssl.PEM_cert_to_DER_cert(pem) if "BEGIN CERT" in pem else corpo
    import hashlib  # noqa: PLC0415
    fp = ":".join(f"{b:02X}" for b in hashlib.sha256(der).digest())
    if fp != ICP_SHA256:
        print(f"raiz ICP-Brasil com SHA-256 inesperado: {fp}", file=sys.stderr)
        return
    (pasta / "icp-brasil-v10.pem").write_text(ssl.DER_cert_to_PEM_cert(der))
    CTX_ICP = _ctx()
    CTX_ICP.load_verify_locations(cadata=ssl.DER_cert_to_PEM_cert(der))


def coletar(data):
    pasta = RAWBASE / data
    pasta.mkdir(parents=True, exist_ok=True)
    montar_ctx_icp(pasta)
    # BCB, taxas de juros por instituição (último período de 5 dias úteis): referência para a pergunta 1
    q = {"$format": "json", "$top": "1", "$orderby": "InicioPeriodo desc"}
    st, _, corpo, err, _ = get(OLINDA + "?" + urllib.parse.urlencode(q, quote_via=urllib.parse.quote))
    if st == 200:
        ini = json.loads(corpo)["value"][0]["InicioPeriodo"]
        q = {"$format": "json", "$top": "20000", "$filter": f"InicioPeriodo eq '{ini}'"}
        st, _, corpo, err, _ = get(OLINDA + "?" + urllib.parse.urlencode(q, quote_via=urllib.parse.quote))
        if st == 200:
            (pasta / "bcb_taxajuros.json").write_bytes(corpo)
    if st != 200:
        print(f"Olinda (taxas de juros) indisponível: {err}", file=sys.stderr)
    dirs = {}
    for nome, url in (("dir_of", DIR_OF), ("dir_opin", DIR_OPIN)):
        st, _, corpo, err, _ = get(url, timeout=120)
        if st != 200:
            sys.exit(f"diretório {url}: {err}")
        (pasta / f"{nome}.json").write_bytes(corpo)
        dirs[nome] = json.loads(corpo)
    eps = endpoints_of(dirs["dir_of"])
    (pasta / "of").mkdir(exist_ok=True)
    (pasta / "opin").mkdir(exist_ok=True)
    tarefas = [(i, f, u, v, pasta / "of", MAX_PAG_CANAL if f.startswith("channels") else MAX_PAG_PRODUTO)
               for (i, f), (u, v, _) in eps.items()]
    tarefas += [(f"{g}|{org}", f, u, v, pasta / "opin", 3) for g, org, f, v, u in endpoints_opin(dirs["dir_opin"])]
    print(f"{len(tarefas)} chamadas-família a fazer", file=sys.stderr)
    # uma fila por host: sequencial dentro do host (respeita o limite de taxa), paralelo entre hosts
    por_host = {}
    for t in tarefas:
        por_host.setdefault(urllib.parse.urlparse(t[2]).netloc, []).append(t)

    def roda_host(lista):
        res = []
        for t in lista:
            r = baixar_familia(*t)
            print(f"{r['inst']:<40} {r['familia']:<60} {r['status']} n={r['registros_baixados']} "
                  f"pg={r['paginas_baixadas']} {r['erro'] or ''}", file=sys.stderr, flush=True)
            res.append(r)
        return res

    with ThreadPoolExecutor(max_workers=len(por_host)) as ex:
        regs = [r for lote in ex.map(roda_host, por_host.values()) for r in lote]
    for r in regs:
        sv = eps.get((r["inst"], r["familia"]))
        r["servidor"] = sv[2] if sv else r["inst"].split("|")[-1]
    (pasta / "_chamadas.json").write_text(json.dumps(regs, ensure_ascii=False, indent=1))
    return pasta


# ---------------------------------------------------------------- análise

CREDITO = ("opendata-loans", "opendata-financings", "opendata-invoicefinancings", "opendata-unarranged")
RENDA_FIXA = ("opendata-investments_bank-fixed-incomes",)  # credit-fixed-incomes (CRI, CRA, debêntures) só traz taxas de custódia e carregamento: não tem rentabilidade
ANINHADAS = ("opendata-insurance", "opendata-pension", "opendata-capitalization")  # um registro = sociedade com lista de produtos
# famílias em que o "preço" é o coração do produto (entram no indicador de preço útil)
COM_PRECO = [f for f in PRODUTO if f.startswith(CREDITO) or f.startswith("opendata-creditcards")
             or f in RENDA_FIXA or f == "opendata-investments_funds" or f.startswith("opendata-accounts")]


def num(x):
    try:
        return float(str(x).replace(",", "."))
    except (TypeError, ValueError):
        return None


def pos(x):
    v = num(x)
    return v is not None and v > 0


def carregar(pasta, reg):
    sub = "opin" if "|" in reg["inst"] else "of"
    dados = []
    for a in reg["arquivos"]:
        try:
            j = json.loads((pasta / sub / a).read_bytes())
        except (ValueError, OSError):
            continue
        d = j.get("data")
        if isinstance(d, list):
            dados += d
        elif isinstance(d, dict):
            dados.append(d)  # OPIN: data = {brand: {companies: [...]}}
    return dados


def bandas_juros(ir):
    """Item de interestRates -> (mínimo, máximo, [(mediana da faixa, % clientes)]). Taxa em fração (0,05 = 5%)."""
    fx = [(num((a.get("indexer") or {}).get("rate")), num((a.get("customers") or {}).get("rate")))
          for a in ir.get("applications") or []]
    return num(ir.get("minimumRate")), num(ir.get("maximumRate")), fx


def juros_informados(lista):
    """Há alguma taxa positiva (mín., máx., 'rate' do indexador pós ou mediana de faixa)?
    Itens com os valores de exemplo da especificação (mín. 0.045600, máx. 0.686500) não contam."""
    for ir in lista or []:
        if (ir.get("minimumRate"), ir.get("maximumRate")) == EXEMPLO_SPEC:
            continue
        mn, mx, fx = bandas_juros(ir)
        if pos(mn) or pos(mx) or pos(ir.get("rate")) or any(pos(v) for v, _ in fx):
            return True
    return False


def servicos(rec):
    f = rec.get("fees") or {}
    return (f.get("services") or []) + (f.get("priorityServices") or []) + (f.get("otherServices") or [])


def anuidade(rec):
    for s in servicos(rec):
        if re.search("ANUIDADE", f"{s.get('name')} {s.get('code')}", re.I):
            return num((s.get("minimum") or {}).get("value")), num((s.get("maximum") or {}).get("value"))
    return None


def preco_util(fam, r):
    """O registro traz o preço que um agente precisa para comparar? (regra simples por família)"""
    if fam.startswith(CREDITO):
        return juros_informados(r.get("interestRates"))
    if fam.startswith("opendata-creditcards"):
        it = r.get("interest") or {}
        return anuidade(r) is not None and juros_informados((it.get("rates") or []) + (it.get("instalmentRates") or []))
    if fam in RENDA_FIXA:
        d = (r.get("index") or {}).get("issueRemunerationRate") or {}
        return pos(d.get("minimum")) or pos(d.get("maximum")) or any(pos(p.get("value")) for p in d.get("prices") or [])
    if fam == "opendata-investments_funds":
        return (r.get("fees") or {}).get("maxAdminFee") is not None
    if fam.startswith("opendata-accounts"):
        return bool(servicos(r))
    return None


def analisar(pasta):
    regs = json.loads((pasta / "_chamadas.json").read_text())
    dir_of = json.loads((pasta / "dir_of.json").read_text())
    dir_opin = json.loads((pasta / "dir_opin.json").read_text())
    coleta = dt.datetime.fromtimestamp((pasta / "_chamadas.json").stat().st_mtime, dt.timezone.utc)
    OUT.mkdir(exist_ok=True)

    def wcsv(nome, linhas, campos=None):
        campos = campos or (list(linhas[0].keys()) if linhas else ["vazio"])
        with open(OUT / nome, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=campos, extrasaction="ignore")
            w.writeheader()
            w.writerows(linhas)

    wcsv("of_familias.csv", familias_publicas(dir_of, dir_opin))
    of_regs = [r for r in regs if "|" not in r["inst"]]
    idx = {(r["inst"], r["familia"]): r for r in of_regs}
    recs = {k: carregar(pasta, r) if r["status"] == 200 else [] for k, r in idx.items()}

    # problemas de esquema/dados por chamada
    cnpj_ok = {i: c for i, (c, _) in INST.items()}
    for (inst, fam), r in idx.items():
        probs = []
        if fam.startswith("channels"):  # canais: fora da comparação de produto; só a primeira página é baixada
            r["problemas"] = ""
            continue
        d = recs[(inst, fam)]
        tr, tp, n, pg = r["total_records_meta"], r["total_pages_meta"], r["registros_baixados"], r["paginas_baixadas"]
        completo = isinstance(tp, int) and pg >= tp
        if r["status"] == 200 and completo and isinstance(tr, int) and tr != n and not fam.startswith(ANINHADAS):
            probs.append(f"meta.totalRecords={tr} mas vieram {n}")
        if r["status"] == 200 and pg > 1 and r["page_size_usado"] == 1000 and isinstance(tr, int) and tr <= 1000:
            probs.append(f"ignora page-size (={round(n / pg, 1)} por página)")
        if r["status"] == 200 and not completo and isinstance(tp, int):
            probs.append(f"coleta parou em {pg} de {tp} páginas (limite do script)")
        cnpjs = {str((x.get("participant") or {}).get("cnpjNumber")) for x in d if isinstance(x, dict)} - {"None"}
        ruins = sorted(c for c in cnpjs if c != cnpj_ok[inst] and not c.isdigit())
        if ruins:
            probs.append("participant.cnpjNumber inválido: " + ",".join(ruins)[:60])
        if fam.startswith(CREDITO + ("opendata-creditcards",)) and d:
            zer = sum(1 for x in d if preco_util(fam, x) is False)
            if zer:
                probs.append(f"{zer} de {len(d)} produtos sem taxa (tudo zero)")
            ex = sum(1 for x in d for ir in x.get("interestRates") or []
                     if (ir.get("minimumRate"), ir.get("maximumRate")) == EXEMPLO_SPEC)
            if ex:
                probs.append(f"{ex} taxas com os valores de exemplo da especificação (0.045600 a 0.686500)")
        r["problemas"] = "; ".join(probs)

    wcsv("of_chamadas.csv", [{k: r.get(k) for k in (
        "inst", "familia", "servidor", "versao_diretorio", "status", "erro", "tls", "paginas_baixadas",
        "registros_baixados", "total_records_meta", "total_pages_meta", "page_size_usado", "segundos", "data_header",
        "problemas", "url")} for r in of_regs])

    # cobertura (instituição × família) e qualidade
    cob, qual = [], []
    for inst in INST:
        linha = {"inst": inst}
        for fam in PRODUTO + CANAIS:
            r = idx.get((inst, fam))
            if not r:
                linha[CURTO[fam]] = "ausente"
                continue
            if r["status"] != 200:
                linha[CURTO[fam]] = f"erro {r['status'] or (r['erro'] or '')[:3]}"
            else:
                n = r["total_records_meta"] if fam.startswith("channels") else r["registros_baixados"]
                linha[CURTO[fam]] = ("vazio" if not n else str(n)) + (" (ICP)" if r.get("tls", "").startswith("só") else "")
            if fam in PRODUTO:
                d = recs[(inst, fam)]
                uteis = [preco_util(fam, x) for x in d]
                qual.append({"inst": inst, "familia": CURTO[fam], "versao": r["versao_diretorio"],
                             "status": r["status"], "tls": r.get("tls"), "registros": len(d),
                             "com_preco_util": sum(1 for u in uteis if u) if fam in COM_PRECO else None,
                             "pct_preco_util": round(100 * sum(1 for u in uteis if u) / len(d), 1)
                             if d and fam in COM_PRECO else None,
                             "tipos": ";".join(sorted({str(x.get("type") or x.get("investmentType") or
                                                           x.get("name") or "")[:40] for x in d}))[:250],
                             "problemas": r.get("problemas")})
        cob.append(linha)
    wcsv("of_cobertura.csv", cob, ["inst"] + [CURTO[f] for f in PRODUTO + CANAIS])
    wcsv("of_qualidade.csv", qual)

    # frescor: só o câmbio (online-rates) traz data no registro; os demais produtos não têm data de referência
    fresc = {}
    for inst in INST:
        ds = [x.get("valueUpdateDateTime") for x in recs.get((inst, "opendata-exchange_online-rates"), [])]
        ds = [dt.datetime.fromisoformat(x.replace("Z", "+00:00")) for x in ds if x]
        fresc[inst] = (round((coleta - max(ds)).total_seconds() / 3600, 1), max(ds).isoformat()) if ds else (None, None)

    def parcial(q, prefixos, nome):
        fams = {CURTO[f] for f in PRODUTO if f.startswith(prefixos)}
        n = sum(x["registros"] for x in q if x["familia"] in fams)
        u = sum(x["com_preco_util"] for x in q if x["familia"] in fams)
        return {f"produtos_{nome}": n, f"pct_{nome}_com_taxa": round(100 * u / n, 1) if n else None}

    resumo = []
    for inst in INST:
        rs = [idx[(inst, f)] for f in PRODUTO if (inst, f) in idx]
        ok = [r for r in rs if r["status"] == 200]
        q = [x for x in qual if x["inst"] == inst and x["registros"] and x["pct_preco_util"] is not None]
        n_tot = sum(x["registros"] for x in q)
        n_ut = sum(x["com_preco_util"] for x in q)
        qc = [x for x in q if any(x["familia"] == CURTO[f] for f in PRODUTO if f.startswith(CREDITO + ("opendata-creditcards",)))]
        nc, uc = sum(x["registros"] for x in qc), sum(x["com_preco_util"] for x in qc)
        resumo.append({
            "inst": inst, "familias_possiveis": len(PRODUTO), "registradas": len(rs),
            "abrem_com_tls_padrao": sum(1 for r in rs if r.get("tls", "").startswith("padr") and r["status"] is not None),
            "so_com_raiz_icp": sum(1 for r in rs if r.get("tls", "").startswith("só")),
            "respondem_200": len(ok), "com_dados": sum(1 for r in ok if r["registros_baixados"]),
            "produtos_com_preco": n_tot, "pct_preco_util": round(100 * n_ut / n_tot, 1) if n_tot else None,
            "produtos_credito_cartao": nc, "pct_credito_cartao_com_taxa": round(100 * uc / nc, 1) if nc else None,
            **parcial(q, CREDITO, "emprestimo"), **parcial(q, ("opendata-creditcards",), "cartao"),
            "chamadas_com_problema": sum(1 for r in rs if r.get("problemas")),
            "cambio_idade_horas": fresc[inst][0], "cambio_ultima_atualizacao": fresc[inst][1],
            "seg_por_pagina": round(sum(r["segundos"] / max(r["paginas_baixadas"], 1) for r in ok) / len(ok), 2)
            if ok else None,
            "erros": "; ".join(sorted({f"{CURTO[r['familia']]}:{r['status'] or r['erro'][:40]}" for r in rs
                                       if r["status"] != 200}))[:300]})
    wcsv("of_resumo.csv", resumo)

    # Q1: empréstimo pessoal (consignado e sem consignação): faixa de taxa
    q1 = []
    for inst in INST:
        for r in recs.get((inst, "opendata-loans_personal-loans"), []):
            if "PESSOAL" not in str(r.get("type")):
                continue
            for ir in r.get("interestRates") or []:
                mn, mx, fx = bandas_juros(ir)
                fx = (fx + [(None, None)] * 4)[:4]
                q1.append({"inst": inst, "tipo": r.get("type"), "indexador": ir.get("referentialRateIndexer"),
                           "minimo": mn, "maximo": mx,
                           **{f"faixa{i + 1}_taxa": fx[i][0] for i in range(4)},
                           **{f"faixa{i + 1}_clientes": fx[i][1] for i in range(4)},
                           "informa_taxa": juros_informados([ir])})
    wcsv("of_q1_emprestimo_pessoal.csv", q1)
    bcb = {}
    if (pasta / "bcb_taxajuros.json").exists():
        for r in json.loads((pasta / "bcb_taxajuros.json").read_text())["value"]:
            if r["cnpj8"] in CNPJ8_BCB and r["Segmento"] == "PESSOA FÍSICA":
                bcb[(CNPJ8_BCB[r["cnpj8"]], r["Modalidade"])] = (r["TaxaJurosAoMes"], r["Posicao"],
                                                                f"{r['InicioPeriodo']} a {r['FimPeriodo']}")
    mod_bcb = {"EMPRESTIMO_CREDITO_PESSOAL_SEM_CONSIGNACAO": "Crédito pessoal não consignado - Prefixado",
               "EMPRESTIMO_CREDITO_PESSOAL_CONSIGNADO": "Crédito pessoal consignado INSS - Prefixado"}
    q1r = []
    for inst in INST:
        for tipo, mod in mod_bcb.items():
            rs = [x for x in q1 if x["inst"] == inst and x["tipo"] == tipo]
            inf = [x for x in rs if x["informa_taxa"]]
            fx = sorted(x[f"faixa{i}_taxa"] for x in inf for i in range(1, 5) if pos(x[f"faixa{i}_taxa"]))
            b = bcb.get((inst, mod), (None, None, None))
            q1r.append({"inst": inst, "tipo": tipo, "registros": len(rs), "com_taxa": len(inf),
                        "menor_mediana_faixa_pct": round(100 * fx[0], 2) if fx else None,
                        "maior_mediana_faixa_pct": round(100 * fx[-1], 2) if fx else None,
                        "valores_de_exemplo": any((x["minimo"], x["maximo"]) == (0.0456, 0.6865) for x in rs),
                        "bcb_modalidade": mod, "bcb_taxa_am_pct": b[0], "bcb_posicao": b[1], "bcb_periodo": b[2]})
    wcsv("of_q1_resumo.csv", q1r)

    # Q2: cartão PF: anuidade por produto
    q2 = []
    for inst in INST:
        for r in recs.get((inst, "opendata-creditcards_personal-credit-cards"), []):
            a = anuidade(r)
            ident = r.get("identification") or {}
            it = r.get("interest") or {}
            rot = [bandas_juros(x) for x in it.get("rates") or []]
            q2.append({"inst": inst, "nome": r.get("name"), "categoria": (ident.get("product") or {}).get("type"),
                       "bandeira": (ident.get("creditCard") or {}).get("network"),
                       "anuidade_min": a[0] if a else None, "anuidade_max": a[1] if a else None,
                       "sem_anuidade_para_todos": bool(a) and a[1] == 0,
                       "rotativo_max": max((m for _, m, _ in rot if m is not None), default=None),
                       "informa_juros": juros_informados((it.get("rates") or []) + (it.get("instalmentRates") or [])),
                       "elegibilidade": str((r.get("termsConditions") or {}).get("elegibilityCriteriaInfo"))[:120]})
    wcsv("of_q2_cartao_anuidade.csv", q2)
    q2r = []
    for inst in INST:
        rs = [x for x in q2 if x["inst"] == inst]
        q2r.append({"inst": inst, "cartoes_pf": len(rs),
                    "com_anuidade_informada": sum(1 for x in rs if x["anuidade_max"] is not None),
                    "sem_anuidade_para_todos": sum(1 for x in rs if x["sem_anuidade_para_todos"]),
                    "com_juros_informados": sum(1 for x in rs if x["informa_juros"]),
                    "exemplos_sem_anuidade": "; ".join(sorted({x["nome"] for x in rs if x["sem_anuidade_para_todos"]})[:6])})
    wcsv("of_q2_resumo.csv", q2r)

    # Q3: renda fixa bancária (CDB, LCI, LCA, RDB)
    q3 = []
    for inst in INST:
        for r in recs.get((inst, "opendata-investments_bank-fixed-incomes"), []):
            ind = r.get("index") or {}
            d = ind.get("issueRemunerationRate") or {}
            ps = d.get("prices") or []
            c = r.get("investmentConditions") or {}
            q3.append({"inst": inst, "tipo": r.get("investmentType"), "indexador": ind.get("indexer"),
                       "minimo": num(d.get("minimum")), "maximo": num(d.get("maximum")),
                       **{f"faixa{i + 1}": num(ps[i].get("value")) if i < len(ps) else None for i in range(4)},
                       "aplicacao_minima": num(c.get("minimumAmount")), "prazo": c.get("expirationPeriod"),
                       "carencia": c.get("gracePeriod"), "resgate": c.get("redemptionTerm"),
                       "publico": r.get("targetAudience"), "informa_taxa": preco_util(RENDA_FIXA[0], r)})
    wcsv("of_q3_renda_fixa.csv", q3)
    q3r = []
    for inst in INST:
        for tipo in ("CDB", "LCI", "LCA", "RDB"):
            rs = [x for x in q3 if x["inst"] == inst and x["tipo"] == tipo]
            if not rs:
                continue
            cdi = [x for x in rs if x["indexador"] in ("CDI", "DI") and x["publico"] == "PESSOA_NATURAL"]
            inf = [x for x in cdi if x["informa_taxa"]]
            best = max(inf, key=lambda x: x["maximo"] or 0) if inf else None
            q3r.append({"inst": inst, "tipo": tipo, "registros": len(rs), "pf_em_pct_cdi": len(cdi),
                        "pf_cdi_com_taxa": len(inf),
                        "maior_pct_cdi": round(100 * best["maximo"], 1) if best and best["maximo"] else None,
                        "prazo_do_maior": best["prazo"] if best else None,
                        "aplicacao_minima_do_maior": best["aplicacao_minima"] if best else None,
                        "mediana_dos_maximos_pct_cdi": round(100 * sorted(x["maximo"] for x in inf if x["maximo"])[
                            len([x for x in inf if x["maximo"]]) // 2], 1) if [x for x in inf if x["maximo"]] else None})
    wcsv("of_q3_resumo.csv", q3r)

    # Open Insurance
    op = []
    for r in [r for r in regs if "|" in r["inst"]]:
        g, org = r["inst"].split("|", 1)
        op.append({"grupo": g, "organizacao": org, "familia": r["familia"], "versao": r["versao_diretorio"],
                   "status": r["status"], "erro": r["erro"], "tls": r.get("tls"),
                   "url_tem_parametro_obrigatorio": "{" in r["url"], "url": r["url"]})
    wcsv("of_seguros_opin.csv", op)
    print(f"saídas em {OUT}", file=sys.stderr)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--so-analise", action="store_true")
    ap.add_argument("--data", default=dt.date.today().isoformat())
    a = ap.parse_args()
    pasta = RAWBASE / a.data
    if not a.so_analise:
        pasta = coletar(a.data)
    analisar(pasta)


if __name__ == "__main__":
    main()
