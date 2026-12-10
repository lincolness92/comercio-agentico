"""Quantas páginas de um site estão no Common Crawl (rastreio CC-MAIN-2026-47). Uso: python3 dados-abertos/common_crawl.py site1 site2 ...
O índice público cai com frequência (502/504): rode de novo para os que falharem."""
import json,sys,time,urllib.request,urllib.parse,collections
IDX="https://index.commoncrawl.org/CC-MAIN-2026-47-index"
def get(url):
    for t in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(url,headers={"User-Agent":"estudo-cobertura/1.0"}),timeout=90) as r: return r.read().decode("utf8","ignore")
        except Exception as e:
            err=str(e); time.sleep(6+6*t)
    return "ERRO "+err
for d in sys.argv[1:]:
    q=IDX+"?"+urllib.parse.urlencode({"url":d,"matchType":"domain","output":"json","fl":"url,status,mime","limit":"15000"})
    txt=get(q)
    if txt.startswith("ERRO") or txt.lstrip().startswith("<"): print(d,"| falhou:",txt[:60].replace("\n"," ")); continue
    rows=[]
    for l in txt.splitlines():
        try: rows.append(json.loads(l))
        except ValueError: pass
    st=collections.Counter(r.get("status") for r in rows); ok=[r for r in rows if r.get("status")=="200" and "html" in (r.get("mime") or "")]
    seg=[r for r in ok if "segur" in r["url"].lower()]
    print(d,"| capturas",len(rows),"| status",dict(st.most_common(4)),"| páginas html 200:",len({r['url'] for r in ok}),"| com 'segur' no endereço:",len({r['url'] for r in seg}))
    time.sleep(3)
