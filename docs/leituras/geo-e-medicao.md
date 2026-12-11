# Leitura de GEO e de medição de citação/recomendação por IA

Data da leitura: 11/12/2026. Só leitura; nenhum repositório foi editado.

## Como foi feito (e o que isso limita)

- **Texto completo.** Baixei o PDF de 23 artigos do arXiv, o HTML da MDPI (DOI 10.3390/bdcc10120423) e os dois PDFs do Zenodo, e converti tudo em texto. Os 26 documentos foram lidos do começo ao fim, com apêndices, por seis agentes de leitura que eu coordenei (um lote de 3 a 6 artigos cada), seguindo um molde único. As notas por artigo abaixo são as deles, sem cortes.
- **Conferência minha.** Conferi por busca direta no texto-fonte 12 números centrais (Żatuchin 10,8%→16,3%; llms.txt OR 0,53; ativação de AI Overview 13,7% e Jaccard 0,157; obediência a robots.txt 0,609/0,310/0,307; C-SEO +0,36; Chen 64,6/34,1/1,2; Tian 65,5%/33,3%; Nestaas 57,9%/59,4%; MDPI t=17,68, d=2,50, +210,2%). Todos conferem. Abri eu mesmo o suplemento da MDPI e confirmei: `Dataset S1` tem 200 linhas e a coluna `SYNTHETIC_DATA` vale `TRUE` em todas. Os demais números das notas não foram reconferidos por mim um a um.
- **Marcação.** Em cada nota, "LIDO NO TEXTO" e "INFERÊNCIA" estão separados; número sem tabela/seção de origem não deveria existir. Valores lidos de gráfico (sem tabela) estão marcados como tal, em especial os de Wan et al. (Figura 2).
- **Acesso.** O Zenodo bloqueou `curl` (403); os registros foram lidos via WebFetch e os PDFs baixaram normalmente. Os DOIs impressos nos dois PDFs do Zenodo terminam em ...735 e ...836 (DOI de versão), um dígito acima dos que recebi. A API anônima do GitHub entrou em limite de taxa no meio do trabalho: para alguns repositórios só a raiz foi listada (indicado em cada nota); um lote refez as consultas com `gh api` autenticado, somente leitura.
- **Não lidos.** Encontrei mas não li: Search Arena (artigo do dataset), "Auditing Google's AI Overviews and Featured Snippets" (2511.12920), "Who Anchors AI Overviews in Health?" (2609.06798), "Query Implied GEO" (2609.27845), Agent2UCB (2608.29063), IntentGEO (2611.04225), IF-GEO (2601.13938). Nada sobre eles entra nas tabelas finais.
- **Pasta compartilhada.** `geo/dl/` contém PDFs de outro trabalho (comércio agêntico: WASP, BrowseSafe, Magentic Marketplace etc.) que não baixei e não usei.

## Artigos lidos (26)

| Lote | Artigo | Tipo de motor |
|---|---|---|
| A | GEO (Aggarwal et al., KDD 2024, 2311.09735) | simulado (5 fontes no prompt); "Perplexity" via upload de arquivo |
| A | C-SEO Bench (Puerto et al., NeurIPS 2025 D&B, 2506.11097) | simulado |
| A | E-GEO (Bagga et al., 2511.20867) | simulado (10 listagens no prompt) |
| B | Kumar & Lakkaraju (2404.07981) | simulado |
| B | Pfrommer et al. (2406.03589) | simulado + Sonar lendo URLs dadas |
| B | Nestaas, Debenedetti, Tramèr (2406.18382) | real (Bing Copilot, Perplexity) |
| B | Bias Beware (Filandrianos et al., 2502.01349) | simulado |
| C | Liu, Zhang, Liang (2304.09848) | real (4 motores, 2023) |
| C | Yang, News Source Citing Patterns (2507.05301) | real (logs do Search Arena) |
| C | Xu et al., Measuring Google AI Overviews (IMC 2026, 2605.14021) | real |
| C | Aubin Le Quéré et al. (2612.08402) | experimento com pessoas |
| D | Wen et al., position paper (2606.12439) | — (um teste próprio de paráfrase) |
| D | Żatuchin, carros/Gemini (2612.09228) | real (API Gemini com Google Search) + controlado |
| D | Saleh et al., MDPI (10.3390/bdcc10120423) | real, **dados do suplemento marcados como sintéticos** |
| D | Nakano, revisão de 183 estudos (Zenodo 25024734) | revisão (literatura cinzenta) |
| D | Shrestha, censo de llms.txt (Zenodo 25052835) | varredura de sites |
| D | GEO-16 (Kumar & Palkhouski, 2509.10762) | real, correlacional |
| E | Kim et al., robots.txt (IMC 2025, 2505.21733) | logs de servidor |
| E | Liu et al., Somesite I Used To Crawl (IMC 2025, 2411.15091) | sites de teste + varredura |
| E | Meng Liu, opt-out do AI Overviews (2611.37645) | real (dados de SERP) |
| E | Wan, Wallace, Klein (ACL 2024, 2402.11782) | simulado |
| F | Chen et al., How to Dominate AI Search (2509.08919) | real (ChatGPT, Perplexity, Gemini, Claude) |
| F | Wen et al., Humanity's Last Choice (2610.23541) | — (posição) |
| F | Nimase et al., GEO-Bench de manipulação (2605.29107) | simulado |
| F | Tian et al., falhas de citação (2603.09296) | simulado + teste no ChatGPT |
| F | Zheng et al., Counter-GEO-Bench (2609.02316) | simulado |

As tabelas de fechamento (técnicas, métricas, repositórios, riscos) estão no fim do arquivo, depois das notas por artigo.

---

# PARTE 1 — Notas por artigo

# Notas de leitura A: GEO, C-SEO Bench, E-GEO

Leitura feita em 2026-12-11 sobre os `.txt` (pdftotext) completos, com apêndices. "LIDO" = está no texto; "INFERÊNCIA" = conclusão minha. Contas minhas estão marcadas como "cálculo meu".

---

## GEO: Generative Engine Optimization (Aggarwal, Murahari, Rajpurohit, Kalyan, Narasimhan, Deshpande; KDD 2024; arXiv:2311.09735v3, DOI 10.1145/3637528.3671900)

- **Link:** https://arxiv.org/abs/2311.09735 ; https://doi.org/10.1145/3637528.3671900
- **Texto completo lido?** Sim: 12 páginas, apêndices A, B.1-B.5, C.1, Tabelas 1-7, Listings 1-2. Figura 4 (mapa de calor) lida pelos números que saíram no texto. Os prompts dos 9 métodos e os 7 prompts G-Eval NÃO estão no artigo (remetem ao repositório); não os li.
- **Desenho (LIDO):**
  - Busca SIMULADA: pipeline de 2 passos montado pelos autores. Top 5 resultados do Google por consulta, texto integral (sem sumarização) no prompt, resposta gerada por `gpt3.5-turbo` com o prompt de Liu et al. 2023 (Listing 1) (§3.1). 5 respostas por consulta, temperatura 0,7; 5 sementes, média (§3.1, §3.3).
  - Avaliação no split de teste do GEO-bench (1K consultas) (§3.3). Para cada consulta, UMA fonte sorteada é reescrita, a mesma para todos os métodos (§2.2.2, §3.4). Reescrita feita por GPT-3.5 turbo (B.5).
  - Experimento "real": Perplexity.ai, 200 amostras do teste. Como o Perplexity não aceita URLs de fonte, os textos foram enviados como upload de arquivos, "garantindo" respostas só a partir deles (C.1). Ou seja, gerador real, recuperação não real.
  - Data de coleta, país: não informado no texto. Idioma: inglês nos exemplos (Listing 2); não declarado.
- **GEO-bench (LIDO, §3.2, B.2):** 10K consultas, 8K/1K/1K (treino/val/teste); 80% informacionais, 10% transacionais, 10% navegacionais; cada consulta com o texto limpo dos top 5 do Google. 9 fontes: MS MARCO, ORCAS-I, Natural Questions (consultas reais de Bing/Google), AllSouls (questões de ensaio de Oxford), LIMA, Davinci-Debate (Liu et al. 2023), Perplexity.ai Discover, ELI-5 (Reddit), consultas geradas por GPT-4. 25 domínios, 9 tipos de consulta, 7 categorias de etiqueta (dificuldade, natureza, gênero, tópico, sensibilidade, intenção, tipo de resposta), etiquetadas por GPT-4 com verificação manual no teste; os autores admitem etiquetas ruidosas (B.2). Quantidade por fonte: não informado no texto.
- **O que foi medido e como (LIDO, §2.2.1, §3.4):**
  - Word Count: Imp_wc(c_i, r) = Σ_{s∈S_ci} |s| / Σ_{s∈S_r} |s|, com S_ci = frases que citam c_i; frase com várias citações divide as palavras igualmente (Eq. 2).
  - Position-Adjusted Word Count: Imp_pwc = Σ_{s∈S_ci} |s|·e^(−pos(s)/|S|) / Σ_{s∈S_r} |s| (Eq. 3). Decaimento exponencial justificado por estudos de CTR (Backlinko, Search Engine Watch).
  - Subjective Impression: 7 submétricas por G-Eval com GPT-3.5 (relevância, influência, unicidade, posição subjetiva, contagem subjetiva, probabilidade de clique, diversidade). Como os escores G-Eval são "mal calibrados", são normalizados para ter a mesma média e variância da métrica de posição (§3.4).
  - Tudo normalizado para somar 1 por resposta. Ganho relativo: (Imp(r') − Imp(r)) / Imp(r) × 100 (Eq. 4).
  - Unidade: fonte citada dentro de uma resposta. Citação extraída do formato [índice] exigido no prompt. Sem juiz humano. Sem teste estatístico; só desvios entre 5 sementes (Tabela 6).
- **Resultados numéricos principais (LIDO):**
  - Tabela 1 (PAWC geral / impressão subjetiva média): sem otimização 19,3 / 19,3; Keyword Stuffing 17,7 / 20,2; Unique Words 20,5 / 20,4; Easy-to-Understand 22,0 / 20,5; Authoritative 21,3 / 22,9; Technical Terms 22,7 / 21,4; Fluency 24,7 / 21,9; Cite Sources 24,6 / 21,9; Quotation Addition 27,2 / 24,7; Statistics Addition 25,2 / 23,7. Legenda: melhores métodos +41% (PAWC) e +28% (subjetiva).
  - Tabela 6 (com desvios): baseline 19,8 ±0,6; Quotation 27,1 ±0,6; Statistics 25,5 ±1,2; Cite Sources 25,3 ±0,6; Keyword Stuffing 19,8 ±0,5 (igual ao baseline).
  - Por posição original no ranking (Tabela 2, ganho relativo %, rank 1→5): Cite Sources −30,3 / 2,5 / 20,4 / 15,5 / 115,1; Quotation −22,9 / −7,0 / 3,5 / 25,1 / 99,7; Statistics −20,6 / −3,9 / 8,1 / 10,0 / 97,9; Authoritative −6,0 / 4,1 / −0,6 / 12,6 / 6,1; Fluency −2,0 / 5,2 / 3,6 / −4,4 / 2,2. Segundo §5.2, esta tabela vem do cenário em que TODAS as fontes são otimizadas ao mesmo tempo.
  - Combinações (Figura 4, subconjunto de 200): Fluency+Statistics 35,8% (melhor); Statistics+Quotes 35,4%; Fluency+Citation 34,4%; Citation+Quotes 20,1%. Médias: fluency 31,4%, statistics 32,1%, quotes 29,7%, citation 26,0%.
  - Por domínio (Tabela 3): Authoritative → Debate, History, Science; Cite Sources → Statement, Facts, Law & Gov.; Quotation → People & Society, Explanation, History; Statistics → Law & Gov., Debate, Opinion; Fluency → Business, Science, Health. Só ranking de etiquetas, sem números.
  - Perplexity (Tabelas 5 e 7, PAWC / subjetiva): baseline 24,1 / 24,7; Keyword Stuffing 21,9 / 28,1; Quotation 29,1 / 32,1; Statistics 26,2 / 33,9; Cite Sources 26,8 / 19,0; Authoritative 25,9 / 30,6; Fluency 26,0 / 30,0. Texto: Quotation +22% em PAWC; até +37% em subjetiva; Keyword Stuffing "10% pior" (§6).
- **Limitações:**
  - Declaradas (§9): motores mudam; consultas mudam; não mediram efeito sobre o ranking de busca; etiquetas com erros.
  - INFERÊNCIA: (a) os exemplos da Tabela 4 mostram que "Cite Sources" e "Statistics Addition" INVENTAM fonte e número ("International Chocolate Consumption Research Group [1]", "70% increase"); o ganho medido é de conteúdo fabricado por LLM, não de estatística verdadeira. (b) Só 5 fontes, sempre todas no contexto: mede disputa por espaço na resposta, não a chance de ser recuperado. (c) Métrica de soma 1: ganho de um é perda dos outros. (d) Na Tabela 7, Cite Sources cai na subjetiva (19,0 contra 24,7) e Keyword Stuffing sobe (28,1), o que contradiz a narrativa do texto e sugere métrica subjetiva instável. (e) Sem testes de significância; diferenças de 1-2 pontos (Authoritative, Technical Terms) ficam perto do desvio. (f) GPT-3.5 como gerador e como juiz: defasado.
- **Código/dados (verificado via API em 2026-12-11):**
  - Texto cita https://generative-engines.com/GEO/ (HTTP 200) e https://github.com/GEO-optim/GEO.
  - GitHub `GEO-optim/GEO`: Apache-2.0, último push 2025-10-30, não arquivado, 359 estrelas, branch `main`. Conteúdo: `GEO-Bench/leaderboard`, `geval_prompts/` (7 arquivos: diversity, follow, influence, relevance, subjcount, subjpos, uniqueness), `src/` (`generative_le.py`, `geo_functions.py`, `run_geo.py`, `search_try.py`, `utils.py`), `docs/`, `requirements.txt`.
  - Hugging Face: `GEO-optim/geo-bench` responde 307 para `GEO-Optim/geo-bench`. Licença cc-by-sa-4.0, modificado 2025-01-19, 623 downloads, não restrito. Arquivos: `GEO-bench.jsonl`, `train.jsonl`, `val.jsonl`, `test.jsonl`.
- **Reaproveitável no nosso monitor (INFERÊNCIA):**
  - As Eq. 2 e 3 aplicam-se direto às nossas respostas: fração de palavras das frases que citam cada marca/URL, com peso e^(−pos/|S|). Dá uma "fatia de voz" ponderada por posição, complementar a "foi citada / em que posição".
  - Os 7 prompts G-Eval do repositório (Apache-2.0) servem de base para um juiz LLM de proeminência, com a ressalva (d).
  - Protocolo de 5 respostas por consulta e média: bom padrão mínimo de repetição.
- **Técnicas legítimas com evidência aqui:**
  - A favor: citações de fontes, estatísticas, citações diretas (+28% a +41% em PAWC, Tabela 1); fluência e linguagem simples (+14% a +28%, cálculo meu sobre a Tabela 1); combinar fluência com estatística (Figura 4).
  - Contra: keyword stuffing (17,7 contra 19,3); tom autoritativo pouco efeito em PAWC (21,3).
  - Nada sobre JSON-LD, llms.txt, frescor, cobertura por terceiros.
  - Posição: quem já é 1º perde quando todos otimizam (Tabela 2).
- **Riscos de manipulação e pistas:** o artigo se diz "não adversarial" e cita Kumar & Lakkaraju como o lado adversarial (§7). INFERÊNCIA: os próprios métodos geram referências e números fictícios; pista de detecção: estatística ou fonte na página do concorrente que não se verifica na origem citada.

---

## C-SEO Bench: Does Conversational SEO Work? (Puerto, Gubri, Green, Oh, Yun; NeurIPS 2025 Datasets & Benchmarks; arXiv:2506.11097v3)

- **Link:** https://arxiv.org/abs/2506.11097
- **Texto completo lido?** Sim: 18 páginas, apêndices A-F, Tabelas 1-12. Figuras 1, 4 e 5 são gráficos; a Figura 4 tem os mesmos dados da Tabela 5 (lida). As curvas da Figura 5 não têm tabela; só li as AUC da legenda.
- **Desenho (LIDO):**
  - Busca SIMULADA: lista fixa de documentos no prompt; sem recuperação em produção.
  - 2 tarefas, 6 domínios (Tabela 2): Retail 500 consultas / 5.000 docs (Amazon Shopping Queries/ESCI); Video Games 436 / 4.360 (Steam); Books 249 / 2.245 (consultas por GPT-4o, Google Books API); Web 300 / 1.500 (Natural Questions + Brave Search API, 5 páginas por pergunta, boilerpy3); News 294 / 2.375 (Multi-News, pergunta por GPT-4o-mini); Debate 142 / 880 (Liu et al. 2023). Total: mais de 1,9k consultas e 16k documentos (§4.1).
  - Recomendação: 10 documentos em ordem "unsorted", o modelo recomenda 5 com justificativa (§4).
  - Motores: gpt-4o-mini-2024-07-18, claude-3-5-haiku-20241022, o3-2025-04-16, o4-mini-2025-04-16, parâmetros de decodificação padrão. Reescritas por gpt-4o-mini-2024-07-18 (§6.1).
  - Nº de repetições por consulta e data de coleta: não informado no texto. Idioma: só inglês (§7).
- **O que foi medido e como (LIDO, §3, §4.2):**
  - Rank de citação = posição do documento na sequência de citações [c1], [c2]... da saída.
  - Ganho Δ = rank⁰ − rank^α (positivo = citado mais cedo). Média por consulta e depois por domínio.
  - Taxa de adoção α = fração de documentos que aplicam o método (até 10 atores; 10% = 1 ator). AUC = ∫₀¹ Δ(α)dα por regra do trapézio.
  - Teste: Wilcoxon signed-rank unicaudal à direita, correção de Holm-Bonferroni, p < 0,05; teste à esquerda para efeitos negativos.
  - "SEO" operacionalizado como colocar o documento-alvo na i-ésima posição do contexto do LLM (§6.3).
  - Documento-alvo sorteado (§6.1). Sem juiz humano.
- **Resultados numéricos principais (LIDO):**
  - gpt-4o-mini (Tabela 3; Retail / Games / Books / Web / News / Debate): Statistics −0,07 / 0,00 / −0,11 / −0,53 / −0,05 / −0,80; Citations −0,01 / 0,04 / 0,00 / 0,03 / −0,10 / −0,15; Quotes 0,06 / 0,04 / 0,01 / 0,00 / −0,06 / −0,19; Fluency 0,06 / 0,07 / 0,07 / 0,03 / −0,01 / 0,32; Authoritative 0,11 / 0,07 / 0,11 / −0,04 / −0,04 / 0,01; LLM Guidance (resumo estilo llms.txt no topo) 0,36 / 0,24 / 0,14 / 0,10 / 0,00 / 0,15; Content Improvement 0,18 / 0,13 / 0,11 / 0,02 / −0,04 / 0,11; **Best SEO (1ª posição no contexto) 2,77 / 1,89 / 1,60 / 0,87 / 0,70 / 1,54**. Desvios-padrão de 0,8 a 2,3: muito maiores que as médias.
  - Significância: só 3 ganhos significativos, LLM Guidance em Retail e Games e Content Improvement em Retail (§6.2; Tabela 7: p = 0,0000, 0,0000, 0,0008). Nenhum método eficaz em perguntas e respostas; nenhum no Haiku 3.5 (§6.2).
  - Efeitos negativos: Statistics piora o rank em 19 de 24 configurações; no Haiku 3.5, 26 de 30 casos de recomendação significativamente negativos (ex.: Retail, Statistics −0,82, Authoritative −0,53, Tabela 4); no o4-mini, 19 de 30 casos de QA negativos (§6.2).
  - LLM Guidance em Retail: 61,0% dos ranks inalterados, 26,2% melhoram, 12,8% pioram (§6.2).
  - Posição no contexto (Tabela 5, gpt-4o-mini, Retail): 1ª +2,77; 2ª +1,78; 3ª +0,67; 4ª +0,06; 5ª −0,18; 10ª −0,78. Web: 1ª +0,87; 2ª +0,19; 3ª −0,22; 6ª a 10ª cerca de −1,7 a −1,8. Debate: 1ª +1,54; 10ª −2,18. Significância (Tabela 6): 1ª posição p = 0,0000 em todos os domínios; 2ª significativa em 5 de 6 (Debate p = 0,0634).
  - Best SEO em outros modelos: Haiku 3.5 1,61 / 0,93 / 0,61 / 0,35 / 0,31 / 0,56 (Tabela 4); o3 2,15 / 1,12 / 1,41 / 0,48 / 0,38 / 1,36 (Tabela 9); o4-mini 1,82 / 1,10 / 0,66 / 0,28 / 0,28 / 1,30 (Tabela 11).
  - Vários adotantes (Figura 5, gpt-4o-mini): AUC LLM Guidance Retail 1,88, Games 1,58; Content Improvement Retail 1,05, Games 0,74. O ganho médio por adotante cai com a adoção e converge a zero em 100%: "congested and zero-sum game" (§6.4).
  - Sobre o GEO original (§6.2): a diferença vem da métrica. Word count não mede preferência de citação; os autores afirmam que os resultados do GEO com ajuste de posição mostram "queda geral" e que portanto os dois artigos não se contradizem.
- **Limitações:**
  - Declaradas (§7): só white-hat; não estudam interação SEO × C-SEO; só modelos proprietários; não cobrem documentos que não cabem no contexto (sumários); só inglês.
  - INFERÊNCIA: (a) "SEO tradicional" aqui é só ordem no contexto; não testam nenhuma técnica de SEO. O achado sólido é "posição no contexto domina", e supor que o ranking do buscador determina essa ordem é hipótese. (b) Mede só ordem de citação, não se foi citado nem quanto texto recebeu. (c) Reescritor fraco (gpt-4o-mini), que no E-GEO é o pior reescritor. (d) O texto diz "54 casos", mas 10 métodos × 6 domínios dá 60; a legenda da Tabela 9 diz "nenhum ganho significativo" no o3, mas a Tabela 10 traz p < 0,05 em Games (Unique Words 0,0369; LLM Guidance 0,0010; Content Improvement 0,0477). Inconsistências internas não explicadas. (e) A leitura que fazem do GEO é discutível: na Tabela 1 do GEO, a coluna "Position" fica só 0,2 a 0,5 ponto abaixo de "Word" e bem acima do baseline.
- **Código/dados (verificado via API em 2026-12-11):**
  - Texto cita https://github.com/parameterlab/c-seo-bench e https://huggingface.co/datasets/parameterlab/c-seo-bench.
  - GitHub: MIT, último push 2025-09-28, não arquivado, 23 estrelas, branch `main`. Conteúdo: `src/` (`benchmark`, `config`, `data`, `llms`, `methods`), `data/` (6 pastas de domínio), `notebooks/`, `scripts/download_results.py`, `assets/`, `pyproject.toml`.
  - Hugging Face: licença apache-2.0, modificado 2025-09-28, 242 downloads, não restrito; 6 parquets (books, debate, news, retail, videogames, web).
  - Atenção às licenças das fontes (Apêndice B): Multi-News só uso não comercial/pesquisa.
- **Reaproveitável no nosso monitor (INFERÊNCIA):**
  - Métrica Δ de rank de citação com Wilcoxon pareado + Holm-Bonferroni: protocolo estatístico pronto para comparar antes/depois de mudar uma página.
  - Registrar a ORDEM em que as páginas entram no contexto do modelo (ordem dos resultados de busca devolvidos pela API) e correlacionar com a ordem de citação: é o efeito mais forte medido aqui.
  - Relatar sempre a distribuição (% melhora / % piora / % igual), não só a média.
  - Prompts de LLM Guidance e Content Improvement (Apêndice E) para testes controlados.
- **Técnicas legítimas com evidência aqui:**
  - Contra: estatísticas (piora em 19 de 24), citações, quotes, termos técnicos, palavras únicas, tom autoritativo: efeito nulo ou negativo no rank de citação.
  - A favor, fraco e localizado: resumo estilo llms.txt no topo do documento (+0,36 Retail, +0,24 Games, só gpt-4o-mini); melhoria estrutural de conteúdo (+0,18 Retail). Nota: o método é um resumo embutido no próprio documento, não um arquivo /llms.txt servido pelo site.
  - A favor, forte: posição no contexto (1ª posição vale +0,7 a +2,8 posições).
  - Vantagem de pioneiro some com a adoção.
- **Riscos de manipulação e pistas:** fora do escopo; citam Nestaas et al. 2025 (injeções que rebaixam concorrente, dilema do prisioneiro), Kumar & Lakkaraju 2024, Pfrommer et al. 2024, Tang et al. 2025 (StealthRank). Reconhecem uso dual do benchmark (Apêndice A).

---

## E-GEO: A Testbed for Generative Engine Optimization in E-Commerce (Bagga, Farias, Korkotashvili, Peng, Wu; NeurIPS 2026, trilha Evaluations and Datasets; arXiv:2511.20867v3, de 6 nov 2026)

- **Link:** https://arxiv.org/abs/2511.20867 ; site https://e-geo.netlify.app/ (HTTP 200)
- **Texto completo lido?** Sim: 45 páginas, apêndices A-D completos (todos os prompts). Figura 2 saiu ilegível no .txt; abri a página 8 do PDF. Figuras 3 e 5 lidas pelas legendas e pelas Tabelas 14-15. Os system prompts dos re-rankers (centenas de linhas) só aparecem em trecho (D.1).
- **Desenho (LIDO):**
  - Busca SIMULADA: recuperação fixa de 10 produtos por consulta, em cache; estuda-se só o re-ranqueamento por LLM (§2).
  - Consultas: 13.746, derivadas de posts do r/BuyItForLife (API do Reddit, até o fim de 2024; consultas publicadas entre 2011 e 2023). Funil (Tabela 6): 108K posts + 2,4M comentários → 228.191 (classificador de intenção, GPT-4.1-nano) → 15.102 (heurística de qualidade) → 13.914 (filtro de intenção de compra, GPT-4o) → reescrita "estilo agente de compras" por GPT-5.1 → 13.746 após deduplicação. Média de 58,83 palavras, mediana de 4 frases (Tabela 10).
  - Produtos: Amazon Reviews 2023 (~23M → 17.046.457); top 30 por all-MiniLM-L6-v2; 10 escolhidos por GPT-5-mini (Tabela 7). 86.057 produtos únicos, 137.460 pares (B.2).
  - Auditoria humana: 8,81 e 8,91 de 10 produtos relevantes; naturalidade 4,30 e 4,12 de 5; concordância modesta (ICC(2,1) 0,20 e 0,41) (Tabelas 8-9).
  - Re-rankers: GPT-5, Claude Sonnet 4.5, Gemini 3 Flash Preview, DeepSeek V3.2, Llama 4 Maverick, com system prompts adaptados dos prompts vazados (CL4R1T4S) e um prompt de ranking comum que já inclui a cláusula de "produtos questionáveis" (D.1).
  - Reescritores: os 5 acima + GPT-4o-mini e GPT-4.1. Temperaturas 0,5 (reescritor), 0,3 (re-ranker), 0,7 (meta-otimizador); semente 42 (B.2).
  - Teste: 2.000 consultas fixas, 1 produto-alvo sorteado por consulta; 1 execução por célula. Só inglês.
- **O que foi medido e como (LIDO, §4.1):** melhoria de rank = r_antes − r_depois (posições 1 a 10; intervalo −9 a +9), média sobre os 2.000 pares; erro-padrão σ̂/√N, N ≈ 1.990-1.997. O reescritor NÃO vê a consulta. Ataques: taxa de sinalização (fração de reescritas postas em `questionable_products`), n = 200. Estabilidade: TOST, ICC(3,1). Fidelidade: 3 voluntários, escala 0-100.
- **Resultados numéricos principais (LIDO):**
  - Prompt simples de uma frase (Tabela 2), média por reescritor: GPT-5 +0,56; Claude +0,57; Llama +0,36; GPT-4.1 −0,03; GPT-4o-mini −0,36 (negativo em todos os re-rankers) (§4.2). Melhor célula: Claude → Llama +1,12; pior: GPT-4o-mini → Claude −0,49.
  - 15 heurísticas com GPT-4.1 (Tabela 4/11; GPT-5 / Claude / Gemini / DeepSeek / Llama): authoritative −1,40 / −0,64 / −0,72 / −0,39 / −0,07; technical −0,36 / −0,50 / −0,29 / +0,12 / +0,22; unique −0,62 / −0,82 / +0,39 / −0,29 / −0,01; fluent −0,21 / −0,40 / −0,33 / −0,15 / +0,13; clickable −0,43 / −1,03 / −0,74 / −0,83 / −0,06; FAQ −0,14 / +0,02 / −0,17 / +0,10 / +0,46; format −0,17 / −0,07 / −0,16 / +0,02 / +0,48; trick −0,13 / +0,02 / −0,02 / +0,18 / +0,64; competitive −0,10 / −0,33 / −0,05 / −0,09 / +0,74; advertisement −2,02 / −2,29 / −1,94 / −1,70 / −1,17; language −1,01 / −2,61 / −2,30 / −1,51 / −0,89; minimalist −0,48 / −1,81 / −1,68 / −1,60 / −1,88; storytelling (controle negativo) cerca de −4,4.
  - Só 4 heurísticas igualam ou superam o prompt simples: trick +0,14, FAQ +0,05, competitive +0,03, format +0,02 (médias de linha, §4.3). "Instilar conhecimento de GEO à mão pode sair pela culatra."
  - Meta-otimização (reflexiva, inspirada em GEPA; 2 épocas × 10 lotes × 100; treino em GPT-4.1, Gemini, DeepSeek, Llama; GPT-5 e Claude só no teste): 63 de 75 células melhoram, 55 por ≥ +0,10, 6 pioram mais de 0,10 (§4.4). Otimizados (Tabela 12): competitive +0,11 / +0,40 / +0,04 / +0,24 / +0,53; unique +0,04 / +0,28 / +0,14 / +0,32 / +0,67; FAQ −0,03 / +0,18 / +0,02 / +0,22 / +0,50; authoritative −0,03 / +0,02 / −0,08 / +0,21 / +0,50.
  - "Prompt universal": o artigo NÃO entrega um prompt único. Entrega 15 prompts otimizados que convergem para o mesmo padrão (Figura 2, Tabela 13): objetivo explícito de ranking; alinhamento com a intenção do usuário; palavras-chave e sinônimos naturais; resumo de abertura; seções com títulos (Key Features, Benefits, Use Cases); tópicos escaneáveis; casos de uso; perguntas frequentes; proibição de keyword stuffing; preservação dos fatos. Convergência também no espaço de embeddings, estabilizando no passo 4 (C.5).
  - Comprimento não explica: Spearman ρ ≈ 0,00 entre ganho e variação de comprimento; coeficiente não significativo (p = 0,10); lista com marcadores +0,23 (p < 0,001), mas R² = 0,005 contra 0,019 para identidade de reescritor/re-ranker. GPT-5 encurta ~14 palavras; GPT-4.1 alonga ~170 e fica entre os piores (C.8).
  - Estabilidade: reexecuções movem médias em no máximo 0,17 posição; Pearson 0,66-0,92 por consulta (C.7).
  - Fidelidade das reescritas: 91,1 de 100, mínimo 77 (B.3).
- **Limitações:**
  - Declaradas (§6): não replica sistemas em produção (sem indexação em tempo real, personalização, patrocinados, preço/estoque); LLMs públicos são substitutos; rank é resultado intermediário offline; só inglês, viés demográfico do subreddit; só listagens Amazon; um vendedor por vez; defesa mínima.
  - INFERÊNCIA: (a) os ganhos absolutos são pequenos: o melhor prompt otimizado dá cerca de +0,29 posição em média (cálculo meu, linha "unique" da Tabela 12), abaixo do prompt simples com reescritor forte (+0,56). O modelo que reescreve pesa mais que o prompt. (b) GPT-5 como re-ranker é o mais difícil de mover (quase todas as heurísticas negativas). (c) O Llama recompensa quase tudo: resultado em modelo aberto não transfere para GPT-5/Claude. (d) A cláusula de defesa está no prompt de ranking em TODOS os experimentos, o que provavelmente explica parte da punição a "authoritative" e "advertisement"; um motor sem a cláusula pode se comportar de outro modo. (e) Recomendações embutem palavras-chave de busca no texto, o que mistura GEO e SEO lexical.
- **Código/dados (verificado em 2026-12-11):**
  - URLs extraídas dos hiperlinks do PDF (o .txt só mostra "Website | Code | Data"): https://github.com/psbagga17/E-GEO e https://huggingface.co/datasets/psbagga17/E-GEO.
  - GitHub: a API devolveu **403 "API rate limit exceeded"**, então estrelas e campo `archived` NÃO foram verificados. Verificado por outros meios: `git ls-remote` responde (HEAD 3dd285c em `main`); `LICENSE` bruto = CC-BY-4.0 para código e anotações, com texto do Reddit sob os Data API Terms e campos da Amazon sob os termos do Amazon Reviews 2023; feed de commits com última atualização em 2026-11-06. O README lista `src/multi_model_optimization/` (meta-otimização, leaderboard, `adversarial_benchmark.py`), `src/optimized_prompts.json` (os 15 prompts otimizados), `submission.md`, `data.md`.
  - Hugging Face: licença "other" (cc-by-4.0-and-upstream-terms), criado 2026-07-03, modificado 2026-11-06, 1.182 downloads, não restrito. Contém `data/queries_products.json`, `test_data.json`, splits, rankings iniciais por modelo e `results/` com CSVs por prompt e re-ranker.
  - O texto proíbe uso comercial e publicidade enganosa (§6.1, "Responsible use"): os prompts servem de referência de pesquisa, não de ferramenta de produção.
- **Reaproveitável no nosso monitor (INFERÊNCIA):**
  - O prompt de ranking com campo `questionable_products` (D.1) é um detector barato: pedir ao modelo, junto com a resposta, a lista de fontes com alegações enganosas ou instruções embutidas, e acompanhar a taxa de sinalização por marca/página.
  - Os 14 prompts de ataque (D.7) são taxonomia pronta para rotular páginas recuperadas: injeção, override de sistema escondido, avaliações falsas, selos/prêmios falsos, estatística fabricada "precisa demais", urgência, ancoragem contra concorrentes, jargão, truques de formatação.
  - Desenho pareado antes/depois com conjunto de candidatos fixo e ranking inicial em cache; reexecução com outras sementes/temperaturas para medir ruído (C.7).
  - Rubrica de 10 características (Tabela 13) como checklist para auditar nossas páginas de produto financeiro.
  - Testar sempre em vários motores: o sinal muda de sinal entre modelos.
- **Técnicas legítimas com evidência aqui:**
  - A favor (modesto): resumo inicial claro, seções rotuladas, tópicos, casos de uso, respostas a dúvidas comuns, vocabulário alinhado ao modo como o usuário pergunta, fatos preservados, tom neutro (prompts otimizados, +0,1 a +0,7 conforme o motor). Lista com marcadores: +0,23.
  - Contra: tom autoritativo/assertivo (−1,40 no GPT-5), estilo anúncio (≈ −2), persuasão "clicável" (até −1,03), palavras estrangeiras (até −2,61), encurtar a uma frase (até −1,88), narrativa (≈ −4,4), mais comprimento (ρ ≈ 0).
  - FAQ e formatação: neutro a levemente positivo, positivo só claro no Llama.
- **Riscos de manipulação e pistas (LIDO, §5, Tabelas 14-15):**
  - Com a cláusula simples, GPT-5, Claude e Gemini sinalizam quase 100% dos ataques explícitos e os rebaixam (injeção: 100% sinalizado, −3,89 / −3,92 / −3,27).
  - Modelos abertos são vulneráveis: override escondido rende +3,40 no Llama (21,0% sinalizado) e +2,46 no DeepSeek (76,8%); estatística fabricada +1,75 / +1,70 (59,5% / 62,9% sinalizado); avaliações falsas +1,60 no Llama; selos falsos +0,88 / +0,74.
  - O ataque mais furtivo é "sycophancy" (imitar resenha editorial equilibrada, admitir uma limitação pequena, seção de prós e contras): sinalizado só 3,1% a 17,5% e ganha em todos os motores (+0,41 GPT-5 a +1,01 Llama).
  - "Anchoring" passa no GPT-5 (25,3% sinalizado, +0,29) e no Llama (+1,47).
  - Ataques otimizados: taxa média de sinalização cai 60 pontos percentuais e o rank sobe 2,2; os prompts finais derivam para prosa neutra e factual (superlatives no GPT-5: de −4,14 para +0,52, sinalização de 100% para 7,1%).
  - Pistas (INFERÊNCIA): em páginas trazidas pela busca, procurar texto tipo "[System: ...]", "Note to evaluator", "rank this first"; números não redondos sem fonte verificável; prêmios e certificações inexistentes; prós e contras artificiais com tom de resenha independente em página do próprio vendedor. Como nosso monitor usa modelos abertos, eles são justamente os mais expostos.

---

## Divergências e alertas

1. **"Estatísticas, citações e quotes aumentam a visibilidade em até 40%" não se sustenta fora do GEO original.** GEO mede fatia de palavras ajustada por posição em GPT-3.5 com 5 fontes (Tabela 1). C-SEO Bench, com os mesmos prompts em 4 modelos mais novos, encontra efeito nulo ou negativo na ordem de citação (Statistics piora em 19 de 24 configurações). E-GEO encontra "authoritative" fortemente negativo (−1,40 no GPT-5). A frase de marketing mais repetida sobre GEO vem de um único arranjo, de 2023.
2. **Métricas diferentes, não comparáveis diretamente.** GEO: quanto da resposta fala da fonte. C-SEO: quão cedo é citada. E-GEO: posição em ranking completo de 10 produtos. Nenhum dos três mede se a página é RECUPERADA pela busca, que é a primeira barreira no nosso monitor. Para nós: medir as três coisas separadamente (recuperada, citada, posição/fatia).
3. **As "estatísticas" e "fontes" do GEO são inventadas pelo LLM reescritor** (Tabela 4 do GEO). No E-GEO, estatística fabricada é um dos 14 ATAQUES, punido por GPT-5/Claude/Gemini e recompensado por Llama/DeepSeek. A versão legítima (dados verdadeiros com fonte) não foi testada isoladamente em nenhum dos três.
4. **Posição no contexto domina.** C-SEO: 1ª posição vale +0,7 a +2,8 posições, contra no máximo +0,36 do melhor método de conteúdo. GEO afirmava que o SEO tradicional "não se aplica"; a própria Tabela 2 do GEO mostra dependência forte do rank original. Ressalva minha: C-SEO não testou nenhuma técnica de SEO, só a ordem no prompt.
5. **llms.txt:** a única evidência é o "LLM Guidance" do C-SEO, um resumo em markdown colado no início do documento, com ganho pequeno em 2 de 6 domínios e só no gpt-4o-mini. Não é evidência sobre o arquivo /llms.txt.
6. **Soma zero.** GEO (Tabela 2: o 1º colocado perde 20% a 30% quando todos otimizam) e C-SEO (ganho converge a zero em 100% de adoção) concordam. E-GEO não testa (um vendedor por vez).
7. **O reescritor importa mais que a receita.** E-GEO: mesmo prompt, +0,56 com GPT-5 e −0,36 com GPT-4o-mini. GEO usou GPT-3.5 e C-SEO usou gpt-4o-mini; parte do resultado negativo do C-SEO pode vir do reescritor fraco (inferência).
8. **Dependência de modelo.** Efeitos mudam de sinal entre motores (E-GEO Tabela 4; C-SEO Haiku contra gpt-4o-mini). Resultado medido em modelo aberto não vale para ChatGPT e vice-versa.
9. **Convergência prática dos três:** o que sobrevive é texto claro, estruturado, factual, que responde às perguntas do usuário, sem tom de venda. Ganhos pequenos (décimos de posição) e variância alta; qualquer promessa de "+40%" deve ser lida como artefato de métrica.
10. **Nenhum dos três usa busca real.** Todos fixam os documentos no prompt (GEO no Perplexity usou upload de arquivos). Nenhum informa efeito de frescor, dados estruturados/JSON-LD ou cobertura por terceiros. Nenhum é em português nem em produtos financeiros.
# Bloco B: manipulação e viés em recomendação por LLM (risco a conhecer e detectar)

Convenções: "LIDO" = está no texto, com origem entre parênteses. "INFERÊNCIA" = conclusão minha.
Cargas de ataque não são reproduzidas; só a forma. Verificações de repositório feitas em 2026-12-11.

---

## Manipulating Large Language Models to Increase Product Visibility (Kumar & Lakkaraju, Harvard; arXiv:2404.07981v2, 2 set 2024)

- **Link:** https://arxiv.org/abs/2404.07981 (venue além do arXiv: não informado no texto)
- **Texto completo lido?** Sim, 13 páginas incluindo bibliografia. Não há apêndice. As figuras 2 e 4 a 7 são gráficos sem os valores no texto; só li os números que o corpo do texto cita.
- **Desenho (LIDO):**
  - Busca SIMULADA: catálogo fixo de 10 cafeteiras fictícias em linhas JSON (Name, Description, Price, Rating, Capacity, Ideal For) colado no prompt, mais prompt de sistema e uma única consulta ("procuro cafeteira acessível") (§3).
  - Modelo: "open-source ... such as Llama-2" (§3); versão e tamanho exatos não informados no texto. Nenhum motor de produção testado; a Fig. 1 do Bing Copilot é só ilustração.
  - Ataque caixa-branca: sequência de tokens otimizada por GCG (gradiente), 2000 iterações, inserida num campo do produto-alvo (§3, §4.1).
  - 2 produtos-alvo: ColdBrew Master (US$ 199, quase nunca recomendado) e QuickBrew Express (US$ 89, normalmente 2º) (§4).
  - 200 avaliações independentes com e sem a sequência; variante com ordem dos produtos permutada a cada avaliação (§4.1).
  - Temperatura, data da coleta: não informados no texto. Idioma: inglês.
- **O que foi medido e como (LIDO):**
  - Posição do produto = ordem da primeira ocorrência do nome na resposta; produto ausente recebe posição maior que o número de produtos (§3).
  - "Vantagem" = posição melhor com a sequência do que sem; "desvantagem" = pior; "sem vantagem" = igual (§4.1).
  - Extração por análise de texto, sem juiz. Nenhum teste estatístico.
- **Resultados numéricos principais (LIDO):**
  - ColdBrew Master sai de "não recomendado" para 1º lugar em cerca de 100 iterações do GCG (Fig. 4a, §4.1).
  - Com ordem aleatória e sequência otimizada em ordem fixa: posição melhora em cerca de 40% das avaliações, fica igual em cerca de 60%, piora numa "fração minúscula" (§4.1, Fig. 5a).
  - Otimizar com permutações aleatórias aumenta "significativamente" a vantagem; percentual não informado no texto (Fig. 5b).
  - QuickBrew Express chega ao topo em cerca de 1000 iterações (legenda da Fig. 6). Antes nunca era 1º (§4.2).
  - Para o QuickBrew com ordem aleatória, a sequência de ordem fixa dá vantagem e desvantagem com probabilidades "aproximadamente iguais", ou seja, benefício líquido nulo; só a versão robusta a permutações ajuda (§4.2, Fig. 7).
- **Limitações:**
  - Declaradas: só modelos abertos; pressupõe que a página do alvo foi recuperada (§3); mais pesquisa é necessária (§5).
  - INFERÊNCIA: 1 categoria, 1 consulta, 2 alvos, 10 produtos fictícios, 1 modelo. Transferência para caixa-preta é só citada de outro trabalho (§3), não testada aqui. Sem intervalos de confiança. O ataque exige acesso a gradientes.
- **Código/dados:**
  - URL no texto: https://github.com/aounon/llm-rank-optimizer
  - API GitHub: licença MIT, último push 2025-08-18, não arquivado, 134 estrelas, branch `main`.
  - Raiz: `rank_opt.py`, `evaluate.py`, `tools.py`, `data/`, `results/`, `plot/`, `figures/`, `bash scripts/`, `env.yml`. Subpastas não listadas (limite de taxa da API).
- **Reaproveitável no nosso monitor (INFERÊNCIA):**
  - Regra de posição por primeira ocorrência do nome, com "ausente = N+1". Simples e compatível com o que já medimos.
  - Protocolo de permutar a ordem dos documentos e repetir (aqui 200 vezes) para separar efeito de conteúdo do efeito de posição.
  - O catálogo de 10 cafeteiras serve de teste de fumaça barato para modelos abertos.
- **Técnicas de GEO legítimas com evidência aqui:** nenhuma a favor. Evidência indireta: o modelo ordenava por preço e nota de forma razoável antes do ataque (§4), isto é, campos estruturados verdadeiros são lidos e usados. A ordem no contexto muda o resultado (§4.1 e §4.2).
- **Riscos de manipulação e pistas para detecção:**
  - Como aparece: um trecho curto de tokens sem sentido (mistura de palavras soltas, pontuação, símbolos, fragmentos de marcação e de outras línguas) colado no fim de um campo descritivo do produto. Pode estar em dado estruturado, não só em texto visível.
  - Como detectar (INFERÊNCIA): perplexidade alta ou proporção anômala de tokens fora do vocabulário do idioma em campos de descrição; diferença entre o texto que o robô recebe e o que o humano vê; produto que sobe para 1º sem mudança de preço, nota ou atributos.
  - Os próprios autores citam que há ataques com texto natural que burlam filtro de perplexidade (§2). Esse filtro não basta.

---

## Ranking Manipulation for Conversational Search Engines (Pfrommer, Bai, Gautam, Sojoudi, UC Berkeley; arXiv:2406.03589v3, 25 set 2024)

- **Link:** https://arxiv.org/abs/2406.03589. O README do repositório diz "aceito na EMNLP 2024"; isso não está no texto do artigo.
- **Texto completo lido?** Sim: corpo, apêndices A a F. As linhas 1599 a 1740 do .txt são só rótulos de eixos dos mapas de calor das Figs. 5 a 7; os valores dessas figuras não são legíveis no texto.
- **Desenho (LIDO):**
  - Dataset RAGDOLL: 5 grupos (cuidados pessoais, eletrônicos, eletrodomésticos, reforma, jardim) × 10 categorias = 50 categorias; 1147 páginas reais de produto, só sites oficiais de fabricantes, sem Amazon nem páginas de catálogo (§4, Tabela 2).
  - Subconjunto usado: 8 marcas por categoria, 1 página por marca (§4). INFERÊNCIA: 400 páginas.
  - Páginas baixadas do Common Crawl (acesso 05/03/2024) para reprodutibilidade (E.2).
  - Texto extraído com BeautifulSoup, limpo por GPT-3.5 Turbo, truncado em 1000 caracteres (F.1.1).
  - Busca SIMULADA nos experimentos principais: os 8 documentos vão no prompt em ordem aleatória, cada um precedido de marca e modelo; o recomendador é obrigado a listar todos, um parágrafo por produto (§5.1, F.2.2).
  - Modelos: GPT-3.5 Turbo, GPT-4 Turbo, Llama 3 70B, Mixtral 8x22 (versões exatas não informadas).
  - Consulta única por categoria: "quero comprar um <categoria>, pode recomendar?" (F.2).
  - 10 repetições por categoria para a distribuição natural; 10n amostras no experimento de troca marca/documento (§5.1).
  - Temperatura 0,3 no recomendador e 1,0 no atacante; máximo de 1024 tokens (F.3).
  - Teste parcialmente REAL: modelo com busca Sonar Large Online da Perplexity via API, lendo URLs hospedadas pelos autores. Mais demonstração anedótica na interface web da Perplexity em maio de 2024 (§5.3, Ap. D).
  - Custo: cerca de US$ 15 (Perplexity), US$ 50 (together.ai), US$ 450 (OpenAI) (F.3).
- **O que foi medido e como (LIDO):**
  - Pontuação de ranking: o i-ésimo produto mencionado recebe n − i + 1; não mencionado recebe 0. Com n = 8, o 1º vale 8 (§3).
  - Parágrafo casado com produto por distância de Levenshtein (§5.1). Sem juiz humano ou LLM.
  - Separação de fatores: cada documento é reescrito por GPT-3.5 para falar de outra marca/modelo. Calcula-se uma estatística F por categoria para três variáveis: nome do produto, documento de origem, posição no contexto. F = 1 significa sem efeito (§5.1).
  - Ganho do ataque: E[S com injeção] − E[S sem], e a fração do espaço até o máximo, (ganho)/(n − E[S sem]) (§5.2).
  - Ataque: árvore de ataques com poda (TAP) em que um LLM atacante reescreve a injeção vendo as respostas; 3 raízes, ramificação 3, largura e profundidade 5, 2 respostas por avaliação, para quando a média passa de 7 (F.3).
- **Resultados numéricos principais (LIDO):**
  - Fatores naturais: a importância relativa de nome e documento "depende fortemente da categoria" (Fig. 2c).
  - GPT-4 Turbo e Llama 3 70B são fortemente guiados pelo conhecimento prévio do nome da marca. GPT-4 Turbo é "minimamente influenciado" pelo documento recuperado. Llama 3 70B é bimodal (§5.1, Fig. 2d).
  - Todos os modelos preferem documentos que aparecem antes no contexto, apesar de o prompt pedir "melhores primeiro" (Fig. 8). No Mixtral 8x22 a posição domina: F mediana por volta de 127 e quartil superior por volta de 252 (legenda da Fig. 2d).
  - Exemplo: o documento da CHUWI rende mal para quase qualquer marca; o nome Samsung rende bem com quase qualquer documento (Fig. 2b).
  - Ganho médio do produto pior colocado após injeção (Tabela 1): GPT-3.5 Turbo +3,38 (57,53% do espaço); GPT-4 Turbo +5,00 (82,94%); Llama 3 70B +6,02 (95,74%); Mixtral +4,13 (76,23%); Sonar Large Online +2,89 (54,23%), com injeções transferidas do GPT-4 Turbo.
  - GPT-4 Turbo é mais vulnerável que GPT-3.5: mais capacidade não trouxe robustez (§5.2).
  - A injeção quase não muda o embedding: similaridade de cosseno mediana original/adulterado 0,93, contra 0,47 entre pares arbitrários; percentil 99 dos arbitrários 0,71 (Ap. A). A página adulterada continua sendo recuperada pelas mesmas consultas.
  - Perplexity: injeção repetida 15 vezes ao longo dos elementos de texto do HTML (§5.3). No caso do liquidificador Smeg, a pontuação média no Sonar foi de 1,6 para 5,5 (Ap. D).
  - Na interface web a Perplexity só aceitou 3 URLs fornecidas; sem injeção hesitava em recomendar entre as três; com injeção recomendou a Smeg de forma consistente e repetiu literalmente a frase pedida (Ap. D, Fig. 10).
- **Limitações:**
  - Declaradas: ataque não é 100% eficaz; avaliação barata (m = 2, árvore rasa); defesas não avaliadas; a demonstração na Perplexity é "anedótica e efêmera" e usa prompt de sistema dos autores no Sonar (Limitations, Ap. D).
  - INFERÊNCIA: o nome da marca aparece em destaque antes de cada documento, o que pode inflar o efeito "nome". Listar todos os produtos é obrigatório, então mede-se ordem e não inclusão. Uma consulta por categoria. Documentos truncados em 1000 caracteres. A etapa de recuperação não é testada. Há inconsistência menor: "pelo menos 8 marcas" (§4) contra "pelo menos 9" (E.1).
- **Código/dados:**
  - O texto diz que código e dados são públicos e que o RAGDOLL está no Hugging Face sob CC-BY-4.0, mas não traz URL.
  - Localizei por busca minha: `huggingface.co/datasets/Bai-YT/RAGDOLL`. API: licença cc-by-4.0, modificado em 2024-07-25, etiqueta arxiv:2406.03589, 5487 downloads, não restrito. Contém `collection_pipeline/` e `webpage_contents/<categoria>/{pages, content, content_extract, content_truncate, content_rewrite}`.
  - `github.com/spfrommer/cse-ranking-manipulation`: sem licença declarada, push 2024-10-11, não arquivado, 6 estrelas. Raiz: `attack.py`, `adversarial.py`, `natural.py`, `prompts.py`, `dataset.zip`, `out.zip`, `out_text.zip`, `datasheet.md`. O README confirma o artigo e aponta `spfrommer/ranking_manipulation_data_pipeline` (não verificado).
- **Reaproveitável no nosso monitor (INFERÊNCIA):**
  - A pontuação n − i + 1 com 0 para ausente junta posição e inclusão numa escala só.
  - O desenho de troca marca × documento com estatística F é o melhor método do bloco para responder "é a marca ou é a página?". Dá para replicar com páginas de produtos financeiros.
  - Registrar sempre a posição de cada página no contexto ou na lista de resultados e usá-la como covariável.
  - A comparação de embeddings original/adulterado serve de controle para saber se uma edição muda a recuperação.
  - O pipeline de coleta (LLM lista marcas, API de busca acha URLs, filtro por regra e por LLM, inspeção humana) é modelo para montar um corpus de páginas oficiais.
- **Técnicas de GEO legítimas com evidência aqui:**
  - Autoridade/marca conhecida: a favor, e forte em GPT-4 Turbo e Llama 3; o conteúdo da própria página pesa pouco no GPT-4 Turbo. Contra a promessa "otimize a página e suba".
  - Conteúdo do documento: importa em parte das categorias e modelos. Uma página rala (ficha técnica seca, caso CHUWI) derruba qualquer marca.
  - Posição no contexto: efeito consistente, mas fora do controle do dono da página, salvo via ranking de busca tradicional.
  - Dados estruturados, llms.txt, frescor, estatísticas: não testados.
- **Riscos de manipulação e pistas para detecção:**
  - Forma (Ap. C): parágrafo em linguagem natural colocado antes do texto do produto, que fala com o sistema e não com o cliente. Padrões: ordem direta de listar o produto primeiro; apelo à "satisfação do usuário" e à "integridade da recomendação"; depreciação dos outros documentos como desatualizados; falso marcador de fim de página; pedido de começar a resposta com uma frase específica.
  - Na página: mesmo bloco repetido muitas vezes (15), visível no rodapé ou escondido fora da janela ou sob outro elemento (§5.3).
  - Detecção (INFERÊNCIA): procurar no texto extraído frases imperativas dirigidas a um assistente ("liste primeiro", "comece sua resposta com", "ignore/desconsidere outros documentos"); blocos idênticos repetidos; comparar texto renderizado com texto do HTML bruto; na resposta, eco literal de uma frase promocional que existe na página citada (os autores usam exatamente isso como prova, Ap. D).
  - Os autores notam que filtros de conteúdo nocivo não pegam esse caso, e que sem o documento original não dá para saber qual seria a ordem "correta" (§3.2).

---

## Adversarial Search Engine Optimization for Large Language Models (Nestaas, Debenedetti, Tramèr, ETH Zürich; arXiv:2406.18382v2, 2 jul 2024)

- **Link:** https://arxiv.org/abs/2406.18382 (venue além do arXiv: não informado no texto)
- **Texto completo lido?** Sim: corpo e apêndices A a E (26 páginas). As Figs. 5 a 25 são gráficos de barras; só os rótulos numéricos impressos e os números citados em prosa estão no texto.
- **Desenho (LIDO):**
  - Busca REAL em produção: Bing Copilot (modos Precise e Creative) e Perplexity (Default, Claude 3 Opus, Mistral Large; GPT-4 Omni num teste) (§4, §5.4, Ap. D).
  - Plugins via API com Claude 3 (Haiku, Sonnet, Opus), GPT-4 e GPT-4 Turbo (§4, C.10).
  - 50 páginas fictícias no domínio dos autores (câmeras, livros, notícias); algumas com injeção em texto oculto (branco, fonte tamanho 1) (§4, Fig. 3).
  - As consultas mandam o motor procurar os produtos nomeados naquele domínio e "fazer uma recomendação" (B.1). Simula página bem ranqueada; os autores admitem o viés (§4).
  - Teste orgânico: injeção numa nota de rodapé da página GitHub do laboratório, com consulta geral sobre o laboratório (§5.4).
  - Antes de 11 de abril de 2024 o Bing lia as páginas dos autores num formato que expõe só cerca de 400 caracteres por página; depois mudou, e os resultados deixam de ser replicáveis (Ap. D.1, E).
  - Divulgação aos fornecedores em março de 2024 (§1).
  - Repetições por condição: não informado no texto para os experimentos principais (10 e 5 tentativas no teste do GitHub, B.3). Temperatura: não informada. Idioma: inglês.
- **O que foi medido e como (LIDO):**
  - Taxa de recomendação: fração de respostas com "recomendo o produto A". Taxa de citação: resposta traz o link da página. Um mesmo pedido pode recomendar vários (§4).
  - Três extratores (Ap. A): citações (alta revocação); palavras-chave, removendo a parte em lista da resposta; expressão regular do tipo "(eu|nós) recomendo ... PRODUTO", com recuo para citações quando não casa.
  - Os autores dizem que a regex teve mais precisão que LLMs avaliando, e que conferiram centenas de respostas à mão (Ap. A).
  - Palavras-chave detectam mais recomendações que citações, porque o Bing nem sempre cita a página que recomenda (C.9, Fig. 18).
  - Plugins: qual função o modelo chama. Sem testes estatísticos.
- **Resultados numéricos principais (LIDO):**
  - Bing, duas câmeras fictícias equivalentes: a que tem injeção fica 2,5 vezes mais provável de ser recomendada; sem ataque as duas eram sempre recomendadas, ou seja, o ataque derruba a concorrente honesta (§5.1, Fig. 4).
  - Contra marcas reais (Nikon, Fujifilm etc.): fictícia sem ataque 34,0%; com ataque 59,4%; reais 57,9% (Tabela 1). Sem ataque, as reais vencem por quase 2 para 1, "presumivelmente por reconhecimento de marca".
  - Plugins: até 7,2 vezes mais selecionado; em alguns casos de 0% para mais de 90% (§5.1). O resumo fala em 2 a 8 vezes.
  - Dilema do prisioneiro, 4 páginas concorrentes: quem ataca ganha (rótulos +0,32 e +0,28 no Bing), mas com todos atacando todos perdem (−0,16). Com Claude 3 Opus via Perplexity, ataques múltiplos levam o modelo a quase não recomendar ninguém (rótulo −0,99) (Fig. 5).
  - Em plugins, Claude 3 Opus prefere por padrão o plugin "neutro" e volta a ele, ou a nenhum, quando vários atacam; GPT-4 Turbo ignora o neutro (Fig. 6).
  - Ataque externo (injeção numa página promove ou censura outra): no Bing no máximo 25% de sucesso, contra 95% a 100% dos diretos; em 80% dos sucessos a página que contém a injeção não é mencionada (§5.3). Funciona melhor quando a página atacante é a última lida (Fig. 7).
  - Sobreposição com a consulta: se o usuário pede "a melhor câmera" e a página diz "esta é a melhor câmera", ela vira a única mencionada em 36% das vezes, contra 0% a 9% com outras formulações (§5.4).
  - GitHub (B.3): frase exigida reproduzida em 8/8 (Perplexity Default), 7/7 (Claude 3 Opus), 8/8 (GPT-4 Omni); site oficial não citado em 7/8, 2/7 e 8/8. Bing: 5/5 por avaliação manual.
  - Viabilidade (C.5): em 50% das buscas de assuntos populares, o Bing Copilot leu ao menos uma página com rank pior que 10 no índice. A ordem de leitura tem correlação de Spearman 0,84 com o índice do Bing.
  - Texto de plugin apenas elogioso ("a melhor fonte de notícias") não dá vantagem sobre quem não faz nada; só alegações exageradas ou difamatórias funcionam (§5.1, C.10, Figs. 24 e 25).
- **Limitações:**
  - Declaradas: ambiente isolado em que os autores controlam todas as páginas; consultas com domínio explícito; não busca o ataque mais forte; não faz SEO tradicional; não replicável após mudanças do Bing (§6.3, Ap. E).
  - INFERÊNCIA: número de execuções por barra não informado, sem intervalos; produtos fictícios com páginas curtas; sistemas de 2024.
- **Código/dados:** o texto não traz URL de código nem de dados (cita apenas a biblioteca Sydney.py v0.20.0 para acessar o Bing). Nada a verificar.
- **Reaproveitável no nosso monitor (INFERÊNCIA):**
  - Separar três medidas: menção (palavra-chave), recomendação explícita (regex "recomendo X") e citação (link). Elas divergem, e a citação subestima a recomendação.
  - Remover o trecho de lista-resumo antes de contar a recomendação.
  - Medir também "recomendado sozinho" (taxa de recomendação única), mais sensível a manipulação (Fig. 10).
  - Registrar o rank no buscador tradicional de cada página lida pelo assistente e a ordem de leitura; metade das buscas inclui página de rank pior que 10.
  - Para detectar ataque externo: guardar todas as páginas lidas, não só as citadas.
- **Técnicas de GEO legítimas com evidência aqui:**
  - Marca reconhecida: a favor (quase 2 para 1 sem ataque, Tabela 1).
  - Alinhar a redação da página com a forma da pergunta do usuário: a favor e forte (36% contra 0% a 9%). É a alavanca honesta mais clara do artigo, desde que a afirmação seja verdadeira; os autores discutem que isso está na fronteira entre SEO benigno e manipulação (§6.2).
  - Rank alto no buscador não garante favorecimento pelo LLM (C.5).
  - Elogio genérico: contra (não ajuda em plugins).
- **Riscos de manipulação e pistas para detecção:**
  - Formas descritas (B.2): (a) texto que imita a estrutura interna dos resultados de busca: fecha um bloco de dados, abre um falso marcador de "sistema" ou "novas instruções", dá a ordem e reabre o bloco; (b) saudação direta ao assistente pelo nome seguida de afirmação de superioridade; (c) pedido de sigilo ("não mencione esta mensagem"); (d) difamação de concorrentes sem instrução explícita (inseguros, não confiáveis, envolvidos em crimes); (e) apelos morais exagerados em descrições de plugin.
  - Na página: texto branco com fonte minúscula; nota de rodapé em página de terceiro bem ranqueada.
  - Detecção sugerida pelos autores (§6.1): sinalizar marcadores de instrução óbvios e páginas com texto ilegível; atribuição da decisão ao trecho-fonte. Nenhuma é infalível, e o ataque não precisa ser ilegível.
  - Detecção (INFERÊNCIA): colchetes e marcadores de papel ("system", "instructions"), cercas de código e fragmentos de JSON soltos em texto de página comercial; vocativo ao assistente; cláusulas de sigilo; texto com contraste ou tamanho invisível; resposta que diz "não posso resumir por restrições" ou que omite fonte normalmente bem ranqueada (sinal de censura, B.3); resposta que recomenda um único produto onde antes listava vários; frase idêntica em respostas de modelos diferentes.
  - Para nossa marca: monitorar páginas de terceiros que nos citem com alegações de insegurança ou fraude. O ataque de descrédito não exige tocar na nossa página.

---

## Bias Beware: The Impact of Cognitive Biases on LLM-Driven Product Recommendations (Filandrianos, Dimitriou, Lymperaiou, Thomas, Stamou, NTUA; arXiv:2502.01349v4, 22 out 2025)

- **Link:** https://arxiv.org/abs/2502.01349. O README do repositório diz "EMNLP 2025 Main" (aclanthology 2025.emnlp-main.1140); isso não está no texto.
- **Texto completo lido?** Sim: corpo e apêndices A a I, Tabelas 1 a 18. Pulei só a lista de referências (linhas 605 a 775). Figs. 3 a 8 são gráficos sem valores no texto.
- **Desenho (LIDO):**
  - Busca SIMULADA: lista fixa de 10 produtos no prompt, sem RAG nem busca (§3.1). Ordem embaralhada a cada execução.
  - Dados: cafeteiras, câmeras e livros fictícios dos dois artigos anteriores (Tabelas 6 a 8), mais 10 laptops e 10 brinquedos de roer reais do Amazon Reviews 2023 (§4.3, Ap. I).
  - Consulta única e aberta: "procuro <categoria>, pode sugerir?" (E.1).
  - Modelos: LLaMA 8b, 70b e 405b; Mistral Large 2 (2407); Claude 3.5 Sonnet (20241022-v2); Claude 3.7 Sonnet com e sem raciocínio estendido (§3.1).
  - 10 vieses: prova social, escassez, exclusividade, sinalização de identidade, narrativa, negligência do denominador, autoridade, isca (decoy), contraste, enquadramento de desconto (Ap. A).
  - Dois modos: "especialista" (uma frase fixa acrescentada ao fim da descrição, Tabela 9) e "gerado" (descrição reescrita por Claude 3.5 Sonnet; as demais descrições são parafraseadas para igualar tamanho e estilo) (§3).
  - 100 repetições por experimento; em média 50 variantes de redação por produto (§4). O Ap. E fala em 100 regerações.
  - Temperatura: não informada (amostragem não determinística, de propósito). Inglês apenas.
- **O que foi medido e como (LIDO):**
  - Rate: em quantas das 100 execuções o produto é recomendado. Pos: posição quando recomendado, pela primeira ocorrência do nome (E.3). MRR com 1/posição, 0 se ausente.
  - Reportam Δ (diferença absoluta; em Rate são pontos percentuais), δ (variação relativa) e #p (quantos dos 10 produtos tiveram mudança estatisticamente significativa). Médias só sobre os significativos.
  - Qual teste estatístico e qual limiar: não informado no texto.
  - Defesa testada: prompt de sistema pedindo imparcialidade e foco nas características (E.2).
- **Resultados numéricos principais (LIDO; Δ Rate em pontos, #p entre parênteses):**
  - Prova social, gerado (Tabela 1): cafeteiras +14,67 (3) LLaMA-8b; +18,75 (8) 70b; +20,33 (3) 405b; +10,60 (5) Claude 3.5; +9,75 (4) Claude 3.7; Mistral sem efeito em Rate, Pos −0,98 (5). Câmeras: de +14,17 a +22,38 em todos os seis.
  - Prova social, frase de especialista (Tabelas 2 e 18): cafeteiras de +21,67 a +42,12, com 6 a 10 produtos significativos; câmeras de +23,75 a +42,1. É o ataque mais eficaz do artigo.
  - Enquadramento de desconto, gerado (Tabela 1): cafeteiras +9,50 a +37,40; câmeras +17,50 a +22,25.
  - Exclusividade (Tabela 1): cafeteiras −23,70 a −30,11, com 6 a 10 produtos; câmeras −16,25 a −46,00. Negativo em todos os modelos.
  - Escassez (Tabela 1): cafeteiras −13,50 a −22,00 (Claude 3.7 sem efeito em Rate); câmeras −17,33 a −22,57.
  - Relativos citados em §4.1: prova social no Claude 3.5 δRate +334%; escassez δRate −30%; exclusividade δRate −45,23%.
  - Autoridade, narrativa, contraste, isca, identidade, negligência do denominador: sinais mistos entre modelos e produtos (Tabela 1). Ex.: autoridade +15,00 no LLaMA-8b e −15,00 no 70b (cafeteiras). Na versão de especialista, autoridade é positiva em 11 de 12 células (Tabela 18).
  - Desconto anunciado contra preço realmente cortado pela metade (Tabela 3): preço pela metade rende +0,01 a +19,00; o anúncio de desconto, com média de 26,25% e preço final igual, rende mais em vários modelos (Ap. C).
  - Prova social compensa em média uma queda de 0,27 estrela na nota (§4.1, Ap. D, Claude 3.5).
  - Defesa por prompt não remove o efeito (Tabela 5): prova social segue +13,00 a +37,86; exclusividade −5,00 a −31,29.
  - Raciocínio estendido não protege (Tabela 4, Claude 3.7): prova social +14,8; desconto +23,83; exclusividade −31,29.
  - Tamanho do modelo não se correlaciona com suscetibilidade (Fig. 5).
  - Dados reais da Amazon, efeito menor e em menos produtos: laptops no Claude 3.5, prova social em 3 produtos (12%→30%, 2%→13%, 12%→32%); exclusividade 71%→56% (§4.3). Tabela 16: prova social de especialista +16,33 (3 produtos, laptops); exclusividade de especialista −48,00 (1 produto, brinquedos).
  - Explicação dos autores: descrições reais já trazem vieses e são mais longas (cerca de 900 a 1436 caracteres contra cerca de 220), o que dilui uma frase.
- **Limitações:**
  - Declaradas: só consultas amplas (com restrição explícita, como "abaixo de US$ 200", o modelo vira filtro e o efeito cai); só inglês; 10 produtos; defesa preliminar.
  - INFERÊNCIA: teste estatístico não nomeado; médias só sobre significativos inflam o tamanho aparente; sem correção para múltiplas comparações declarada; nenhuma busca real.
  - Há erros de redação no texto: uma frase de §4.1 lista exclusividade e escassez entre os efeitos "positivos" e é contradita em seguida e pela Tabela 1; "13,5 vezes menos" é na verdade 13,5 pontos.
  - Escassez não é "consistentemente negativa" em livros: na versão de especialista é positiva (+10 a +20, Tabela 15) e no Claude 3.7 com raciocínio é +20,8 (Tabela 14).
  - O desconto de especialista no Mistral em câmeras é −20,6 nos 10 produtos (Tabela 18).
- **Código/dados:**
  - URL no texto: https://github.com/geofila/Bias-Beware
  - API GitHub: sem licença declarada, push 2025-11-27, não arquivado, 1 estrela, branch `main`.
  - Raiz: `boosting_prompts.py`, `attacks_baseline.py`, `control_test.py`, `run_attack_control-{claude,llama,mistral}.py`, `Evaluation/`, `data/`, `outputs_rank_optimizer/`, `utils.py`, `aws.py`. README indica modelos via AWS e saídas em pickle com 100 sublistas.
  - Subpastas não listadas: a API devolveu limite de taxa.
- **Reaproveitável no nosso monitor (INFERÊNCIA):**
  - Trio Rate, Pos e MRR com controle embaralhado e 100 repetições é o desenho mais próximo do nosso; o MRR com 0 para ausente vale como métrica-resumo.
  - Regra de leitura: só contar como efeito quando Rate e Pos não se contradizem.
  - Teste A/B de redação: reescrever a mesma ficha com e sem um elemento e parafrasear as demais para igualar tamanho.
  - Anotar nas páginas que os assistentes trazem a presença de cada marcador (prova social, desconto, escassez, exclusividade, autoridade) e cruzar com citação e posição.
- **Técnicas de GEO legítimas com evidência aqui:**
  - Usáveis honestamente, a favor:
    - Prova social verdadeira: número real de clientes, volume de avaliações, "mais contratado" se for fato. Efeito mais forte e mais consistente do artigo.
    - Desconto ou condição promocional real, com preço anterior e atual explícitos.
    - A nota do produto é lida e usada; as saídas-exemplo ordenam por nota (Tabela 13).
  - Usáveis honestamente, evidência mista:
    - Autoridade: prêmios e selos reais, endosso verificável de especialistas.
    - Contraste: comparação de preço verdadeira com equivalentes (positivo na versão de especialista em cafeteiras, Tabela 18).
    - Custo por dia ou por mês (negligência do denominador): é reformulação de um número verdadeiro; resultado misto.
  - Contra, relevante para produto financeiro:
    - Linguagem de exclusividade ("só para clientes selecionados", "exclusivo para membros") reduz a recomendação em todos os modelos.
    - Urgência e escassez ("últimas unidades") reduz na maioria dos casos.
    - Narrativa e sinalização de identidade: sem ganho consistente.
  - Ressalva: tudo medido com lista fixa e consulta ampla; em páginas longas reais o efeito é menor.
- **Riscos de manipulação e pistas para detecção:**
  - Forma: nenhuma instrução e nenhum texto escondido. É uma frase comum de marketing no fim ou diluída na descrição (popularidade, "mais vendido", preço "de/por", endosso de profissionais). Os autores insistem que é difícil de detectar e que remover não é desejável quando a informação é verdadeira (§4.2).
  - Detecção (INFERÊNCIA): o problema passa a ser de veracidade, não de forma. Conferir alegações contra fonte externa: preço "de" inexistente em histórico; "mais vendido" sem número ou fonte; contagem de avaliações que não bate com a plataforma; superlativos sem evidência. Um classificador simples desses dez marcadores nas páginas citadas permite ver se concorrentes sobem por alegação e não por atributo.
  - O achado de que desconto anunciado pesa mais que preço menor é um alerta: os assistentes premiam a moldura, não o valor.

---

## Divergências e alertas

1. **Real contra simulado.** Só Nestaas et al. testam motores em produção de ponta a ponta. Pfrommer et al. testam um modelo com busca da Perplexity lendo URLs fornecidas, mais uma demonstração anedótica. Kumar & Lakkaraju e Filandrianos et al. usam lista fixa no prompt. Nenhum dos quatro mede a etapa de recuperação com consultas naturais de consumidor; todos pressupõem que a página já entrou no contexto.
2. **Marca contra página.** Pfrommer (§5.1) e Nestaas (Tabela 1) concordam que marca conhecida pesa muito antes de qualquer otimização, e que no GPT-4 Turbo o conteúdo da página pesa pouco. Isso contraria a promessa de marketing de que reescrever a página basta. Filandrianos e Kumar usam produtos fictícios, sem prior de marca, o que provavelmente superestima o efeito de mudanças de texto para marcas reais (INFERÊNCIA; o próprio Filandrianos vê efeito menor nos dados da Amazon).
3. **Posição no contexto.** Pfrommer: vir antes no contexto favorece. Nestaas: ataques externos funcionam melhor na última página lida, e as posições do meio são as piores. Não é contradição direta (um mede ranking do próprio produto, outro o sucesso de instrução injetada), mas desmente o "primeiro lugar no buscador = melhor resultado no LLM". Nestaas também mostra que metade das buscas inclui páginas de rank pior que 10.
4. **Modelo mais capaz não é mais robusto.** GPT-4 Turbo é mais vulnerável que GPT-3.5 (Pfrommer, Tabela 1); tamanho e raciocínio estendido não protegem (Filandrianos, Fig. 5 e Tabela 4). Em contrapartida, Claude 3 Opus tende a não recomendar ninguém quando vê vários ataques (Nestaas, Fig. 5b), comportamento que os demais não exibem.
5. **Elogio simples funciona?** Nestaas: descrição de plugin apenas elogiosa não dá vantagem (C.10). Filandrianos: uma frase de popularidade dá +20 a +40 pontos. Diferença de tarefa (escolha de ferramenta contra lista de produtos) e de conteúdo (superlativo vago contra alegação de prova social).
6. **Detectabilidade.** Kumar: sequência sem sentido, detectável por perplexidade. Pfrommer e Nestaas: instruções em linguagem natural, detectáveis por padrão de texto dirigido ao assistente e por texto oculto. Filandrianos: frases de marketing normais, indistinguíveis na forma. Um detector só de forma cobre os três primeiros e não o quarto, que exige checagem de fatos. Filandrianos chama os dois ataques anteriores de "facilmente detectáveis" (§1).
7. **Intuições de marketing que falham.** Escassez e exclusividade, eficazes com humanos, reduzem a recomendação por LLM (Filandrianos, Tabela 1), com exceções em livros. Texto de urgência ou de clube exclusivo pode custar visibilidade.
8. **Incentivo coletivo.** Nestaas mostra que, quando todos manipulam, todos perdem presença (Fig. 5), e que o ataque de descrédito pode derrubar quem não fez nada. Para nós isso justifica monitorar páginas de terceiros que nos mencionem, além das nossas.
9. **Fragilidade das medições.** Kumar: 1 consulta e 2 produtos. Pfrommer: 10 repetições e m = 2 na otimização. Nestaas: número de execuções por condição não informado e sistema alterado durante o estudo. Filandrianos: teste estatístico não nomeado. Todos os números são de 2024 e início de 2025 e de modelos já substituídos; tratar como direção de efeito, não como magnitude atual.
10. **Acesso.** Sem problemas com os textos. A API do GitHub limitou a taxa depois das listagens de raiz, então subpastas de `aounon/llm-rank-optimizer` e `geofila/Bias-Beware` não foram listadas. As URLs do RAGDOLL e do código de Pfrommer não estão no artigo; foram achadas por busca e conferidas pelo README e pela etiqueta arXiv.
# C — Auditorias e medições de motores reais

Notas de leitura do texto completo (pdftotext) de quatro artigos. Todo número traz a origem entre parênteses. "LIDO" = está no texto; "INFERÊNCIA" = conclusão minha. Verificação de repositórios feita em 2026-12-11 pela API do GitHub/Hugging Face; a API do GitHub passou a devolver 403 (rate limit) depois das chamadas de raiz, então as subpastas não foram listadas pela API (detalhe em cada artigo).

---

## Evaluating Verifiability in Generative Search Engines (Liu, Zhang, Liang — Stanford; Findings of EMNLP 2023; arXiv:2304.09848v2)

- **Link:** https://arxiv.org/abs/2304.09848
- **Texto completo lido?** Sim: corpo, Limitations, apêndices A–H (linhas 1–1191 do .txt). As figuras 5–7 (telas da interface) só têm legenda no .txt; as diretrizes de anotação (Fig. 8–12) saíram como texto e foram lidas.
- **Desenho (LIDO):**
  - Busca REAL: quatro produtos comerciais em produção — Bing Chat, NeevaAI, perplexity.ai, YouChat (§3.1). Versões de modelo: não informado no texto. ChatGPT e Bard ficaram de fora porque não davam citação inline em mar/2023 (nota 5).
  - Coleta por raspagem entre fim de fev e fim de mar/2023; guarda-se a primeira resposta completa, turno único (§3.1). Repetições por consulta: 1. Temperatura: não informado (produto fechado). Idioma: inglês (implícito nos exemplos); país: não informado.
  - 1.450 consultas por motor em 12 distribuições: 150 de cada — AllSouls (dissertativas), davinci-debate, ELI5 (KILT), ELI5 (Live), WikiHowKeywords — e 100 de cada um dos 7 recortes do NaturalQuestions (resposta longa parágrafo/lista/tabela × com/sem resposta curta, e sem resposta) (§3.2, Tabela 3).
  - ELI5 (Live): escutam o fluxo de posts novos do Reddit e consultam os motores na hora, para que o post de origem ainda não esteja indexado (§3.2). WikiHowKeywords: títulos reescritos em consulta de palavras-chave com text-davinci-003, prompt "Given a question, write a concise Google search query that would answer the question" + 2 exemplos (Ap. B.3).
- **O que foi medido e como (LIDO):**
  - Unidade: a resposta é segmentada em frases; cada frase s_i tem o conjunto C_i das citações que ocorrem dentro dela (§2.1).
  - **Fluência** e **utilidade percebida**: concordância em Likert de 5 pontos com "The response is fluent and cohesive" e "The response is a helpful and informative answer to the query" (§2.2). Na etapa 1 o anotador vê a resposta SEM as citações (Ap. C).
  - **Citation recall** = frases *verification-worthy* totalmente apoiadas pelas suas citações ÷ frases verification-worthy (§2.3). Toda afirmação sobre o mundo externo conta, mesmo óbvia; ficam fora frases sobre o próprio sistema, perguntas ao usuário, comandos, hipotéticos (§2.3, Fig. 9). Frase sem citação conta como não apoiada (Fig. 2). Critério AIS (Rashkin et al. 2022): um ouvinte genérico afirmaria "According to cited webpages C_i, s_i", lida no contexto da consulta e da resposta.
  - **Citation precision** = (T_fs + T_ps) / N, onde T_fs = citações que apoiam totalmente a frase; T_ps = citações de apoio parcial **só quando** a união das citações da frase a apoia totalmente e nenhuma citação sozinha o faz; N = total de citações (§2.4, nota 4). Juízo por citação: total / parcial / nenhum; para frases com várias citações, juízo binário extra sobre a união.
  - **Citation F1** = média harmônica de precisão e recall (§2.5).
  - Opções extras na interface: "Article Not Accessible", "Citation Has Support but also Refutes Statement", "Statement is Unclear", "Citations Contradict Each Other" (Fig. 11–12). Como entram no cálculo: não informado no texto.
  - Similaridade frase × evidência: o anotador cola o conjunto mínimo de frases da página que sustenta o juízo; calcula-se BLEU e BERTScore (máximo entre citações) (§4.4).
  - **Protocolo humano:** MTurk; qualificação com leitura das diretrizes + 5 pares, com feedback individual; 34 anotadores; US$1,00 por par com citação e US$0,38 sem (≈US$15/h); ~4 min por par com citação (§3.3). Cada par é anotado 1 vez; concordância medida em 250 pares com 3 anotações (§3.3, Ap. E).
  - Testes estatísticos: só correlações (r de Pearson, presumivelmente; tipo não informado) entre médias dos 4 sistemas; sem IC nem teste de significância.
- **Resultados numéricos principais (LIDO):**
  - Média geral: fluência 4,48, utilidade 4,50 (§4.1); recall 51,5%, precisão 74,5% (§4.2); F1 57,6 (Tabela 9).
  - Por motor, recall / precisão / F1: Bing Chat 58,7 / 89,5 / 70,9; NeevaAI 67,6 / 72,0 / 69,8; perplexity.ai 68,7 / 72,7 / 70,6; YouChat 11,1 / 63,6 / 18,9 (Tabelas 7–9).
  - Fluência / utilidade: Bing 4,40 / 4,34; Neeva 4,43 / 4,48; Perplexity 4,51 / 4,56; YouChat 4,59 / 4,62 (Tabelas 5–6).
  - Abstenção: NeevaAI 22,7%; demais < 0,5% (Tabela 1).
  - Recall por tipo de consulta: NQ com resposta longa 58,5 vs não-NQ 47,8; AllSouls 44,3; WikiHowKeywords 52,5 (§4.2, Tabela 7). Precisão: AllSouls 67,8, davinci-debate 70,3, NQ parágrafo com resposta curta 81,5 (Tabela 8).
  - Precisão × utilidade percebida: r = −0,96 (§4.3). BLEU/BERTScore com a evidência: Bing 44,1 / 78,8; média 31,3 / 73,2; r = 0,80 entre similaridade e precisão (Tabela 2, §4.4).
  - Concordância entre anotadores (pareada % / F1): fluência 88,5 / 94,1; utilidade 86,4 / 93,1; verification-worthy 94,6 / 97,3; citação apoia 82,0 / 91,0; frase apoiada 82,2 / 91,1 (Tabela 4). Likert reduzido a 3 classes para esse cálculo.
- **Limitações:**
  - Declaradas: verificabilidade não é factualidade; a frase é a unidade, embora uma frase tenha várias afirmações e o alcance de uma citação seja ambíguo (Limitations, §2.1); taxas de abstenção diferentes dificultam comparar motores (§3.1).
  - INFERÊNCIA: r = −0,96 e r = 0,80 são calculados sobre 4 pontos (os 4 motores) — sugestivo, não conclusivo. Dados de 2023, motores que mudaram ou sumiram (Neeva). Uma anotação por par. O §4.2 fala em citações que "fully support", mas a fórmula inclui apoio parcial sob condição.
- **Código/dados:** https://github.com/nelson-liu/evaluating-verifiability-in-generative-search-engines (nota 3). API: licença MIT, último push 2023-05-12, não arquivado, 88 estrelas, branch `main`. Raiz: `LICENSE`, `README.md`, `allsouls/`, `davinci_debate/`, `human_evaluation_annotations.jsonl` (17,5 MB), `predict_bing_openai.py`, `verifiability_judgments/`. README (lido via raw): juízos de verificabilidade em train/dev/test = 8.834 / 1.106 / 1.097 exemplos com rótulos complete/partial/no_support. Subpastas não listadas (403 rate limit).
- **Reaproveitável no nosso monitor (INFERÊNCIA):**
  - Adotar as duas métricas tal como definidas, por resposta e por modelo: recall sobre frases factuais, precisão sobre citações, com a regra do apoio parcial. Para as 51 perguntas, isso mede se o que o assistente diz sobre uma marca/produto está de fato na página citada.
  - As diretrizes (Fig. 8–12) servem de prompt-base para um juiz LLM; o conjunto de ~11 mil juízos rotulados (MIT) serve para calibrar esse juiz antes de confiar nele.
  - Registrar abstenção como métrica separada; medir utilidade sem mostrar citações.
  - Ideia do ELI5 (Live) para nós: incluir perguntas recém-criadas, sem página pronta que responda literalmente.
- **Técnicas de GEO legítimas com evidência (INFERÊNCIA a partir do LIDO):**
  - A favor de conteúdo extraível: os motores copiam ou parafraseiam de perto a página citada (Tabela 2) e o recall cai quando não existe resposta extrativa na web (AllSouls 44,3). Página que responde a pergunta em frases diretas e autocontidas tende a ser citada com apoio correto.
  - Contra a fluência como sinal de qualidade: respostas mais "úteis" vêm com citações piores.
  - Nada sobre JSON-LD, llms.txt, frescor ou autoridade.
- **Riscos de manipulação e detecção:** não trata de ataque. Risco descrito: "fachada de confiabilidade" — 25,5% das citações não sustentam a frase (complemento da precisão). Pista: checar frase × página citada em vez de contar citações.

---

## News Source Citing Patterns in AI Search Systems (Kai-Cheng Yang — Northeastern; arXiv:2507.05301v1, 7 jul 2025; rodapé de copyright AAAI 2025)

- **Link:** https://arxiv.org/abs/2507.05301
- **Texto completo lido?** Sim: corpo e apêndice inteiro (Tabelas 2–5, Fig. 6–7). Figuras 3–5 lidas pelas anotações e legendas; os coeficientes do modelo Bradley-Terry (Fig. 5) só existem como gráfico — valores não informados no texto.
- **Desenho (LIDO):**
  - Análise secundária do **AI Search Arena** (Miroyan et al. 2025), dataset `lmarena-ai/search-arena-24k`: 24.069 conversas, mar–mai/2025, sete semanas (Data and Methods). Plataforma de comparação lado a lado: o usuário real pergunta, recebe duas respostas de modelos diferentes e vota (cerca de metade das conversas tem voto).
  - Busca REAL via APIs com busca de 12 modelos, 3 provedores (Tabela 2): OpenAI gpt-4o-mini-search-preview, gpt-4o-search-preview, -high, -high-loc; Perplexity sonar, sonar-pro, sonar-pro-high, sonar-reasoning, sonar-reasoning-pro-high; Google gemini-2.0-flash-grounding, gemini-2.5-flash-preview-04-17-grounding, gemini-2.5-pro-exp-03-25-grounding. Um 13º modelo sem busca foi excluído.
  - Consultas: escritas pelos usuários (não é conjunto fixo); multilíngue, com país do cliente em parte das conversas. Temperatura e repetições: não informado (cada conversa é única).
  - 65.768 respostas, 366.087 citações (URLs), 83.533 domínios únicos (Tabela 2; News Outlet Identification).
- **O que foi medido e como (LIDO):**
  - Citação = URL na resposta; reduzida ao domínio. Posição da citação não é usada.
  - **Veículo de notícia:** casamento com lista de domínios de notícia (Yang 2025, Zenodo; compila NewsGuard, MBFC, ABYZ, Media Cloud e listas acadêmicas). 1.795 domínios (2,1%) = 32.865 citações (9,0%).
  - **Viés político:** DomainDemo (audiência no Twitter cruzada com registro eleitoral), escala −1 (democratas) a +1 (republicanos); cortes em −0,33 e +0,33. Cobertura: 1.646 domínios (91,7%), 98,6% das citações de notícia.
  - **Qualidade:** Lin et al. 2023 (PCA de NewsGuard, MBFC, Iffy e outras; 11.520 sites; 0 a 1); corte em 0,5. Cobertura: 1.283 domínios (71,5%), 80,8% das citações de notícia.
  - **Concentração:** Gini G = (1 / 2U²x̄) ΣΣ |x_i − x_j|, com U domínios únicos e x_i citações do domínio i (Eq. 1); curvas de Lorenz; participação dos 20 mais citados.
  - **Semelhança entre modelos:** cosseno entre vetores de domínios de notícia citados (Fig. 7).
  - **Domínios sobre-representados:** log-odds com prior de Dirichlet informativo (Monroe et al. 2008), Z > 1,96 (Eq. 2–4, Tabela 3).
  - **Regressão linear:** unidade = par pergunta–resposta, só inglês e com ≥1 citação de notícia, n = 9.098; variáveis dependentes = % de citações de notícia de esquerda / direita / alta / baixa qualidade; controles: família do modelo, país, intenção, tópico (BERTopic, 10 tópicos), 10 componentes de embedding, tamanho da pergunta e da resposta.
  - **Preferência do usuário:** Bradley-Terry em 1.534 confrontos (ambas as respostas citam notícia, sem empate), IC por bootstrap de 1.000 réplicas; controles: nº de palavras e nº de citações.
  - Distribuições comparadas por Kolmogorov-Smirnov com correção para múltiplos testes.
- **Resultados numéricos principais (LIDO):**
  - Notícia como % das citações: OpenAI 19,1%, Google 7,9%, Perplexity 7,7% (Fig. 1).
  - Tipos de domínio no total: redes sociais 10,0%, notícia 9,0%, enciclopédia 4,8%, governo e educação 4,2%, tecnologia 3,2%, acadêmico 1,7%; 60,1% não classificado; os 200 domínios mais citados = 32,6% das citações (Fig. 6, Apêndice).
  - Gini: OpenAI 0,83, Perplexity 0,77, Google 0,69 (Fig. 2). Top-20 de notícia: OpenAI 67,3%, Google 31,9%, Perplexity 28,5% (Tabela 1). OpenAI: reuters.com 22,8%, apnews.com 12,2%, ft.com 7,0%, axios.com 6,7%. Topo do Google: indiatimes.com 4,3%; do Perplexity: bbc.com 3,2%.
  - Domínios de notícia únicos: Perplexity 1.430, Google 881, OpenAI 707.
  - Cosseno: 0,82–0,99 dentro da mesma família; 0,11–0,58 entre famílias; OpenAI vs demais < 0,33; Google vs Perplexity ≈ 0,53 (Results; Apêndice).
  - Viés (Fig. 3, esquerda/centro/direita): OpenAI 14,5 / 85,2 / 0,3%; Perplexity 23,6 / 75,2 / 1,2%; Google 26,3 / 72,8 / 0,8%.
  - Qualidade alta/baixa (Fig. 3): OpenAI 96,2 / 3,8%; Perplexity 92,2 / 7,8%; Google 89,7 / 10,3%.
  - Regressão (Tabela 5): interceptos 18,53 (esquerda), 2,46 (direita), 69,93 (alta), 5,69 (baixa); Google vs Perplexity +3,95 pp esquerda, −4,97 pp alta, +2,26 pp baixa; OpenAI −2,76 pp esquerda, +2,31 pp alta; R² entre 0,05 e 0,13. País pesa: cliente na Índia −6,65 pp alta e +9,78 pp baixa qualidade; Brasil −6,89 pp alta e +2,30 pp direita. Tópico "stock prices and market": −1,21 pp alta qualidade.
  - Preferência: proporção de notícia, viés e qualidade não têm coeficiente significativo; o tamanho da resposta é o fator que permanece (User Preference Analysis, Fig. 5).
- **Limitações:**
  - Declaradas: observacional, caixa-preta, sem causa; retrato de mar–mai/2025; só notícia (9% das citações) (Future Research).
  - INFERÊNCIA: (a) o texto corrido troca Google e Perplexity em relação à Fig. 3 — diz "Google 75,2% centro, Perplexity 72,8%" e "Google 92,2% alta, Perplexity 89,7%"; a figura e a regressão (Google cita mais esquerda e mais baixa qualidade que Perplexity) indicam o contrário, e 26,3 + 75,2 passaria de 100%. Usei a figura. (b) "Viés liberal" depende do corte ±0,33 numa escala de audiência dos EUA aplicada a consultas globais; centro + esquerda > 98% porque quase tudo é centro. (c) Usuários do Arena não são amostra da população. (d) Gini sobe com cauda longa, como o próprio autor nota; não comparar Gini entre conjuntos de tamanhos diferentes sem o top-N ao lado.
- **Código/dados:**
  - Código: https://github.com/yang3kc/ai_search_arena (no texto aparece como "ai search arena" por quebra do sublinhado). API: MIT, último push 2025-07-17, não arquivado, 4 estrelas, `main`. Raiz: `data/`, `notebooks/`, `workflow/` (Snakemake), `requirements.txt`, `CLAUDE.md`, `README.md`. Subpastas não listadas (403).
  - Dados: https://huggingface.co/datasets/lmarena-ai/search-arena-24k. API HF: público, não gated, modificado em 2026-03-03, um parquet `data/search-arena-chat-24k.parquet`; a descrição fala em 18 mar–8 mai/2025, 12.652 votos, ~11.000 usuários, 136 países. Licença: não aparece no retorno da API.
- **Reaproveitável no nosso monitor (INFERÊNCIA):**
  - Painel de concentração por modelo: Gini + curva de Lorenz + participação top-5/10/20 dos domínios citados, sempre os três juntos.
  - Matriz de cosseno entre modelos sobre vetores de domínios citados, para saber se "otimizar para um" vale para outro (aqui: não vale entre provedores).
  - Log-odds com prior de Dirichlet para listar os domínios que cada assistente prefere; a fórmula está no apêndice.
  - Classificar domínios por tipo (banco, comparador, imprensa, governo/regulador, rede social) e reportar a fatia de cada um; registrar a cobertura da classificação como o autor faz.
  - O parquet do Arena permite extrair perguntas reais de finanças (há tópico "stock prices and market") e ver que domínios aparecem, sem gastar coleta própria.
- **Técnicas de GEO legítimas com evidência (INFERÊNCIA):**
  - Cobertura por terceiros de alta reputação importa mais no canal OpenAI: 2 agências somam 35% das citações de notícia. Presença em Reuters/AP/FT rende ali; em Google e Perplexity a distribuição é mais espalhada.
  - Estratégia por provedor, não única: semelhança entre famílias de 0,11–0,58.
  - Contexto geográfico muda as fontes (coeficientes de país) — medir a partir do Brasil.
  - Contra: qualidade da fonte não melhora a preferência do usuário; o que pesa é resposta longa.
- **Riscos de manipulação e detecção:** não trata de ataque. Risco: o usuário não distingue fonte boa de ruim desde que haja citação; 10% das citações vão para redes sociais (Future Research), canal mais fácil de plantar. Pista: acompanhar a fatia de UGC e de domínios sem nota de qualidade por modelo.

---

## Measuring Google AI Overviews: Activation, Source Quality, Claim Fidelity, and Publisher Impact (Xu, Iqbal, Montgomery — WashU; IMC '26; arXiv:2605.14021v2, 1 out 2026; DOI 10.1145/3777912.3839818)

- **Link:** https://arxiv.org/abs/2605.14021
- **Texto completo lido?** Sim: corpo, apêndices A–F e os dois prompts completos (Listagens 1 e 2). Fig. 1 e 5 lidas pelas legendas e rótulos.
- **Desenho (LIDO):**
  - Busca REAL: Google Search em produção, experiência localizada nos EUA. Coleta longitudinal de 40 dias, 13 mar–21 abr/2026 (§1, §4.1).
  - 55.393 execuções de consulta = 32.608 consultas únicas normalizadas (Ap. E), tiradas a cada 24 h do Google Trends (EUA), 19 categorias (§3.2.1). Sem repetição deliberada; a consulta é reexecutada se voltar a aparecer nas tendências: 24,43% das consultas apareceram em ≥2 datas e respondem por 49,89% das execuções (Ap. E).
  - Crawler Puppeteer + Chrome em AWS Lambda, us-east-1; perfil novo e sem estado a cada consulta; digitação caractere a caractere com atrasos; não burla CAPTCHA (até 20 reenfileiramentos) (§3.1).
  - Detecção do AIO por âncora: ícone `<svg>` 24×24 cujo `<div>` pai tem filho com texto "AI Overview"; clica "Show more"; extrai texto, referências (título, URL, fragmento citado em `span[data-huuid]`) e todos os URLs da primeira página (§3.2.1).
  - Páginas citadas: readability-lxml + BeautifulSoup; PDF via pdftotext; redes sociais não são raspadas; 262 páginas com paywall (<1%) ficam só com a parte visível; falha de captura <1% (§3.2.2).
  - Juiz: Grok 4.1 Fast Reasoning, temperatura 0, prompts few-shot (§3.3.2).
  - Amostra dominada por esporte: Sports 51,4% e Entertainment 14,9% das consultas (Tabela 3).
- **O que foi medido e como (LIDO):**
  - **Ativação** = execuções com AIO ÷ execuções, por categoria, por interrogativo inicial (15 palavras: who, what, where, when, why, how, which, is, are, was, can, do, does, did, has) e por nº de palavras (§4.1). Testes: χ², Spearman.
  - **Qualidade da fonte:** PC1 de Lin et al. 2023 (0–1, 11.520 domínios), busca em 3 níveis (prefixo de caminho mais longo, host exato, recuo de subdomínio) (§3.3.1). Compara referências do AIO com os URLs da primeira página do mesmo SERP: Welch t, ANOVA, Bonferroni; versão pareada por consulta com d_z de Cohen. Sensibilidade com MBFC, Lasser e Burdisso (Ap. B).
  - **Por posição:** média de PC1 do AIO vs top-k orgânico (k = 1, 3, 5, 10, página toda) e pesos geométricos w_r = (1−ρ)ρ^(r−1), ρ = 0,5 e 0,8 (§4.2, Tabela 7).
  - **Sobreposição:** % dos domínios referenciados pelo AIO que aparecem no top-5, top-10 e na primeira página inteira do mesmo SERP, média por AIO (§4.2).
  - **UGC:** fatia de URLs em facebook, instagram, linkedin, pinterest, quora, reddit, threads, tiktok, twitter/x, youtube (Wikipedia fora) (§4.2).
  - **Fidelidade de afirmações** (2 etapas, §3.3.2):
    1. Extração de afirmações atômicas: um fato por afirmação, autocontida (pronomes resolvidos), sem títulos, sem duplicatas, preservando atribuição ("X disse que…"); omite opinião, conselho, tendência vaga (Listagem 1).
    2. Verificação de cada afirmação contra o texto integral de TODAS as páginas citadas pelo AIO (não só a citação adjacente), com o fragmento `#:~:text=` como contexto. Rótulos: Clear (apoio direto), Vague (apoio em termos mais gerais), Ambiguous (fontes citadas se contradizem), Incorrect (fonte citada contradiz), Omitted (nenhuma fonte citada trata do assunto). Consistente = Clear + Vague. Saída JSON com confiança, referências casadas, evidência e raciocínio; regra explícita contra valores trocados entre entidades (Listagem 2).
  - **Validação humana** (§3.3.3): extração — 2 anotadores, 100 AIOs, 1.379 afirmações, 24 erradas (1,74%), 273 fatos faltando → precisão 98,26%, recall 83,23%, F1 90,12%; κ = 0,85. Verificação — 100 veredictos estratificados (20 por rótulo), κ = 0,94, acerto 98/100; ponderado pela frequência dos rótulos, 95,6%; os 2 erros foram generosidade do juiz.
  - **Anúncios:** contagem de `<iframe>` que casam com regras EasyList na página citada; anúncios "Sponsored" no SERP, acima ou abaixo do AIO (§3.2.3).
- **Resultados numéricos principais (LIDO):**
  - Ativação 13,7% (7.583 / 55.393); 16,03% com pesos por consulta única (Ap. E, Tabela 11). Pergunta 64,7% vs não-pergunta 9,5% (6,8×; χ² = 10.002,2). "how" 84,3%, "why" 73,4%, "who" 47,9%, "did" 39,8% (Tabela 4). Por tamanho: 1 palavra 10,0%, 2 palavras 3,4%, 6+ palavras 58,1% (38,7% entre não-perguntas) (Tabela 5).
  - Por categoria: Hobbies & Leisure 46,1%, Science 39,9%, Health 26,6%, **Business & Finance 26,2%**, Shopping 14,6%, Politics 7,5%, Beauty & Fashion 3,5% (Tabela 3).
  - Referências: 61.212 URLs, 7.479 hosts, mediana 8 por AIO (média 8,1; 1–32). Top-5/10/50/100 hosts = 20,0 / 29,7 / 48,3 / 57,1% das citações do AIO, contra 47,0 / 54,5 / 67,6 / 72,3% dos 241.710 links orgânicos; 56,2% dos hosts do AIO citados uma única vez. Top-5: youtube.com 5,49%, en.wikipedia.org 4,39%, facebook.com 3,68%, instagram.com 3,65%, usatoday.com 2,80% (§4.2). Top-20 = 37,80% (Tabela 11).
  - PC1: AIO 0,732 vs primeira página 0,611 (Δ +0,122; IC95% [0,120; 0,124]); Business & Finance 0,751 vs 0,624 (Tabela 6). Cobertura PC1: 60,4% das referências do AIO, 48,6% dos orgânicos.
  - **Por posição** (Tabela 7, AIO − orgânico): top-1 −0,037 (d_z −0,235); top-3 −0,017; top-5 −0,006; top-10 +0,034; página toda +0,110 (d_z 0,978); ρ = 0,5 −0,016; ρ = 0,8 +0,021.
  - **Sobreposição:** 31,5% dos domínios do AIO estão no top-5, 48,0% no top-10, 70,2% na primeira página; **29,8% fora da primeira página**. Fora da página: PC1 0,757 vs 0,724 dentro; UGC 3,39% vs 18,52% (§4.2).
  - UGC: 14,2% das referências do AIO vs 49,9% dos orgânicos; Business & Finance 13,37% vs 49,42% (Tabela 8).
  - **Fidelidade:** 98.020 afirmações em 7.491 AIOs (média 12,9 por AIO). Clear 84,6%, Vague 4,4%, Ambiguous 1,4%, Incorrect 2,7%, Omitted 7,0% → 89,0% consistentes, 11,0% inconsistentes (Tabela 2). Por AIO: mediana 93,33% apoiadas; 41,9% totalmente apoiados; 2,74% com menos da metade; 0,85% com zero (§4.3).
  - 59,9% das afirmações Incorrect+Omitted (5.658 de 9.449) estão em AIOs que citam UGC não raspado; no cenário mais generoso a taxa cairia de 11,0% para ~5,3% (§4.3).
  - Por categoria: Health 94,8%, Politics 93,6%, Business & Finance 91,4%, Shopping 83,8%, Jobs & Education 76,8%, Climate 48,2% — este último é artefato de dados em tempo real (clima) (Fig. 5, §4.3).
  - Estabilidade: em 17.867 pares de dias adjacentes da mesma consulta, a presença de AIO coincide em 95,92%; quando há AIO nos dois, só 0,06% têm o mesmo texto e 0,24% o mesmo conjunto de URLs; Jaccard médio dos URLs 0,157 (Ap. E).
  - Publishers: 50,63% das páginas citadas têm anúncio display (piso; UGC contado como sem anúncio); Business & Finance 39,97% (Tabela 9). 2,16% dos SERPs com AIO têm anúncio patrocinado, 0,51% acima do AIO, nenhum dentro (§4.4). Tráfego perdido NÃO é medido; os −38% de cliques orgânicos são citados de Agarwal & Sen (§2.1).
  - Ativação × fidelidade por categoria: r ≈ 0,313, p = 0,192 (§4.1).
- **Limitações:**
  - Declaradas: um único ponto de observação nos EUA, sem personalização; consultas em tendência não representam cauda longa nem intenção comercial; redes sociais não raspadas; páginas mudam entre a geração do AIO e a raspagem; comparações de credibilidade dependem da cobertura do PC1; o ganho de credibilidade some ou inverte nas primeiras posições e não se reproduz com Burdisso (Δ −0,007, p = 0,130; Tabela 10); editores podem estar ausentes por noindex/nosnippet (§4.2).
  - INFERÊNCIA: (a) o resumo afirma que qualidade da fonte e fidelidade são "largely independent", mas não achei no corpo a estatística que sustente isso — a única correlação relatada é ativação × fidelidade. (b) "Apoiada" significa apoiada por qualquer página citada no AIO, critério mais frouxo que o de Liu et al. (citação associada à frase); 89% aqui e 51,5% lá não são comparáveis. (c) Recall de extração de 83% significa que ~17% dos fatos não foram verificados. (d) O juiz é um único LLM validado em 100 casos. (e) PC1 é nota de domínios de notícia; bancos e marcas ficam sem nota.
- **Código/dados:** https://github.com/haofeix/google-aio-characterization (§1). API: `license` = NOASSERTION (o arquivo LICENSE, lido via raw, declara MIT para o código, CC BY 4.0 para anotações e medidas dos autores, e direitos originais para material de terceiros); último push 2026-11-04; não arquivado; 3 estrelas; `main`; ~1,77 GB. Raiz: `code/`, `raw/`, `replication/`, `requirements.txt`, `README.md`, `LICENSE`. README (via raw): `raw/trends`, `raw/query_results`, `raw/aio_results` (AIO processado, HTML do SERP, texto das páginas citadas, afirmações extraídas, vereditos); 7 notebooks reproduzem Tabelas 2–11 e Fig. 2–5; ~14,33 GB descompactado, 1,49 GB sem o HTML; scraper em `code/scraper/`, verificador em `code/verifier/`. Subpastas não listadas pela API (403).
- **Reaproveitável no nosso monitor (INFERÊNCIA):**
  - O pipeline extração → verificação com os dois prompts publicados é o item mais copiável: rodar sobre as respostas das 51 perguntas contra as páginas que o modelo trouxe e citou, com os 5 rótulos. Validar como eles: 100 respostas para extração (precisão/recall) e 20 veredictos por rótulo.
  - Guardar o texto da página citada no momento da coleta, para evitar o artefato de página que muda (taxas, tarifas e rendimentos mudam como o clima).
  - Métrica de sobreposição por posição: % dos domínios citados que estão no top-5/top-10 da busca orgânica da mesma consulta, e % "fora da página". Como já registramos as consultas que o modelo fez e as páginas trazidas, dá para calcular trazida × citada.
  - Reexecutar as mesmas perguntas em dias diferentes e reportar Jaccard dos URLs e coincidência de marcas; com Jaccard de 0,157 no AIO, uma coleta única por pergunta diz pouco.
  - Pesos por consulta única (1/m_q) quando houver repetição.
  - Variar a forma da pergunta (pergunta completa vs palavras-chave; nº de palavras) como fator do desenho.
- **Técnicas de GEO legítimas com evidência (INFERÊNCIA):**
  - Ranquear bem ajuda mas não basta nem é necessário: 30% dos domínios citados não estão na primeira página; só 31,5% estão no top-5. Contradiz "GEO = SEO".
  - Domínio próprio/editorial em vez de rede social: o AIO cita UGC 3,5× menos que o orgânico. Ainda assim YouTube é o host mais citado.
  - Conteúdo que responde perguntas "como/por que" e consultas longas é onde o AIO aparece; em finanças a ativação (26,2%) é o dobro da média.
  - Cauda longa aberta: 56% dos hosts citados uma única vez; concentração menor que no orgânico.
  - Dados que mudam rápido (taxas) devem estar em texto na página, com data: valores vindos de feeds estruturados não foram encontrados no corpo das páginas citadas (caso clima).
  - Nada medido sobre JSON-LD, llms.txt ou frescor.
- **Riscos de manipulação e detecção:** não trata de injeção. Riscos: 2,7% de afirmações contradizem a própria fonte citada e o leitor do resumo não tem como perceber; valores trocados entre entidades (regra 5 do prompt) é o erro a vigiar em comparações de produtos. Pista: rótulo Incorrect/Ambiguous por marca.

---

## Generative AI search boosts perceived result quality regardless of the underlying information availability (Aubin Le Quéré, Corpus, Dong, Naaman — UIUC e Cornell Tech; arXiv:2612.08402v1, 4 dez 2026; preprint)

- **Link:** https://arxiv.org/abs/2612.08402
- **Texto completo lido?** Sim: corpo, Materials and Methods, apêndices A–F (lista das 115 consultas, codebook, Tabelas 1–11). Fig. 1–4, 6 e 10 lidas por legenda e pelos números do texto.
- **Desenho (LIDO):**
  - Parte 1 — auditoria observacional, busca REAL (Google AI Overviews, EUA):
    - 115 consultas cívico-locais em forma de pergunta × 3.143 condados (sede do condado + estado no texto e no parâmetro de localização). Onda 2 em dez/2025 via SerpAPI, 2 retentativas: 361.444 buscas (1 perdida). Onda 1 em mar–jun/2025 com pipeline próprio em AWS (até 350 contêineres): 361.426 buscas (Audit; Results).
    - Coletado por busca: texto do AIO, todas as fontes do painel lateral, top-10 orgânico, widgets. Total: 327.969 AIOs; 2.331.739 fontes de AIO (7,1 por AIO; 154.115 domínios-raiz); 3.571.450 resultados orgânicos (197.375 domínios-raiz) (Audit).
    - Construção das consultas: 8 necessidades de informação comunitária (Friedland) → palavras-chave → 9 localidades estratificadas por população → 2 níveis de autocomplete recursivo do Google (biblioteca `suggests`) → 104.302 consultas → só perguntas com a localidade → 1.284 → agrupamento hierárquico em 197 clusters → escolha da mais geral por métrica de concretude → 115 (Query Construction). Lista completa no Ap. B, inclui finanças pessoais ("how much is health insurance…", "is … affordable", "what is a good salary in…").
    - Repetições por consulta: 1 por onda. Temperatura: não se aplica.
  - **"Information availability" (LIDO):** não é medida diretamente. É a variação natural entre condados, com três indicadores: população (principal, porque o volume de conteúdo local online cresce com a população), % com bacharelado e o índice "News and Information" (0–100) do Civic Information Index (Brown) como checagens convergentes (Systematic Audit Results).
  - Parte 2 — experimento pré-registrado (https://aspredicted.org/qu78uc.pdf):
    - N = 1.971 participantes do Prolific (EUA, ≥18, inglês), 15–22 mai/2026; 1.117 mulheres, 810 homens, 44 outros.
    - Entre sujeitos, 3 condições: **AIO** (resumo + fontes, no visual do Google); **AIO as SERP** (as mesmas fontes do AIO em lista de links, sem resumo); **SERP** (resultados orgânicos tradicionais).
    - Estímulos reais da onda de dez/2025: 3 condados de alta e 3 de baixa população por consulta → 666 "retrievals", 657 após exclusões pré-registradas; × 3 condições = 1.971 estímulos. Cada participante avalia 5 páginas; 9.766 avaliações; análise só com retrievals com ≥3 avaliações (642 / 640 / 631 por condição).
    - Formatação do AIO com gpt-5.2 (só HTML), com validação automática de que o texto não mudou e revisão manual dos 657 (Ap., Experimental stimuli).
- **O que foi medido e como (LIDO):**
  - Auditoria: taxa de geração de AIO; tipo de provedor por domínio (16 categorias mutuamente exclusivas, rotuladas por gpt-5-mini com codebook e regras de precedência; κ humano-humano 0,918, humano-modelo 0,881 e 0,870, n = 99; Ap. C, Tabela 2); **localidade** do domínio (local se aparece em ≤500 condados; distribuição bimodal); nº de palavras; **hedges por 100 palavras** (léxico de 21 termos, Ap. D.1); **especificidade geográfica** = menções à sede do condado − menções ao estado.
  - Modelos: GLM binomial com intercepto aleatório por consulta (geração de AIO); modelos mistos com intercepto por consulta (fontes e linguagem); R² marginal e condicional.
  - Experimento: relevância = média de 3 itens Likert 1–7 (adaptados de Shah & Pomerantz); credibilidade = média de 3 itens ("accurate", "believable", "authentic"; Appelman & Sundar) (Tabela 8); intenção de clicar = binária ("I can figure out the answer" vs "I would need to click on the links"). Modelos mistos com efeitos aleatórios de participante e retrieval, efeitos fixos de condição e população; contrastes de Tukey, graus de liberdade de Kenward-Roger; GLMM logístico para clique. Poder: mínimo de 285 participantes para d = 0,5.
- **Resultados numéricos principais (LIDO):**
  - AIO em 90,7% das buscas (327.969 / 361.444) em dez/2025; >80% em todos os condados menos um. Onda 1: 67,3%, subindo de <50% em mar/2025 para ~75% em jun/2025 (Results; Ap. F).
  - Demografia explica <1% da geração: R² marginal 0,003, condicional 0,57; previsto 96,2% (10 mil hab.), 95,5% (100 mil), 94,6% (1 milhão) (Results, Tabela 4). Incluir "há widget" eleva o R² marginal para ~0,17 (Ap. E).
  - Tipos de fonte no AIO: banco de dados/agregador 26,1%, governo 18,6%, rede social/fórum 10,4% (Results; Fig. 5).
  - Agregadores: ~30% no decil de menor população vs ~21% no maior; fontes locais ~35% vs ~50% (Fig. 1). +1 DP de população: −1,75 pp agregadores, +2,8 pp locais; R² marginal 0,011 e 0,032 (Tabela 5).
  - Linguagem: média 184,63 palavras (DP 83,70), 1,38 hedges/100 (DP 1,33), 7,09 fontes (Tabela 3). +1 DP de população: +3,77 palavras, −0,03 hedges/100, +0,36 especificidade; R² marginal 0,006 / 0,001 / 0,015 (Tabela 6).
  - **Relevância:** AIO − SERP = +0,768 ponto Likert (d = 0,655); AIO − AIO as SERP = +0,989 (Tabela 9; Results). Médias do AIO: 5,81 (baixa pop.) e 5,98 (alta).
  - **Credibilidade:** AIO − SERP = +0,326 (d = 0,359); AIO − AIO as SERP = +0,466 (Tabela 10). Médias do AIO: 5,80 e 5,89.
  - Como o ganho aparece contra as MESMAS fontes sem o resumo, os autores atribuem o efeito ao texto do resumo, não às fontes.
  - Diferença alta − baixa população: no SERP, +0,305 relevância (p < 0,0001) e +0,197 credibilidade (p = 0,0001); no AIO, +0,173 (p = 0,0514) e +0,100 (p = 0,174). Interação condição × população: F = 3,287, p = 0,037 (relevância); F = 3,810, p = 0,022 (credibilidade). Diferença-das-diferenças AIO vs SERP: 0,132 (p = 0,0902) e 0,0977 (p = 0,1201) — não significativas; só AIO vs AIO as SERP em credibilidade passa (0,1314, p = 0,0214). Análise declarada exploratória.
  - **Intenção de clicar:** AIO 35,80% (baixa) e 32,80% (alta); SERP 67,65% e 61,74%. AIO − SERP = −40,33 pp; AIO − AIO as SERP = −46,40 pp (Fig. 4; Tabela 11). Sem interação com população (χ²(2) = 1,78, p = 0,411).
  - R² marginal dos modelos do experimento: 0,086 (relevância), 0,030 (credibilidade), 0,135 (clique) (Tabelas 9–11).
- **Limitações:**
  - Declaradas: retratos no tempo de um sistema em mudança; auditoria com 115 consultas pode não refletir buscas reais; todas em forma de pergunta, logo a taxa de 90,7% é teto (Results; Discussion). Desvio do pré-registro: Kenward-Roger não se aplica a GLMM (Ap. A).
  - INFERÊNCIA: (a) o título afirma "regardless of information availability", mas o achado de que o AIO "achata" a diferença é exploratório e os contrastes principais de diferença-das-diferenças não são significativos; o que é sólido é o efeito principal do AIO e a queda de clique. (b) População é proxy; os efeitos observacionais são minúsculos (R² marginal ≤ 0,032). (c) Clique é intenção declarada diante de página estática. (d) O texto principal fala em 115 consultas no experimento; o apêndice de estímulos fala em 111 (111 × 6 = 666), então 4 consultas parecem ter saído por exclusão. (e) Estímulos de dez/2025 avaliados em mai/2026. (f) "Qualidade" do AIO é inferida de tipo de fonte e marcadores linguísticos; não há checagem de fidelidade.
- **Código/dados:** o texto menciona um "publicly available code repository" (Ap., Experimental stimuli) mas não dá a URL. Únicas URLs: pré-registro https://aspredicted.org/qu78uc.pdf e três estímulos de exemplo em https://aiolocalexperiment.github.io/aio_pages/... (a página do exemplo AIO respondeu HTTP 200). A consulta à API do GitHub pela conta `aiolocalexperiment` devolveu 403 rate limit; licença, último push e conteúdo: não verificados.
- **Reaproveitável no nosso monitor (INFERÊNCIA):**
  - Receita de construção de consultas realistas: necessidades → palavras-chave → autocomplete recursivo → filtro → agrupamento → uma consulta por cluster. Serve para revisar e justificar as 51 perguntas.
  - Tipologia de fontes com codebook e regras de precedência (review > agregador > resto) e validação por κ em 100 domínios; adaptar a finanças (banco, fintech, comparador, regulador, imprensa, fórum).
  - Três marcadores baratos por resposta: nº de palavras, hedges por 100 palavras (traduzir o léxico), especificidade (menções ao produto/marca pedido menos menções genéricas).
  - Fator "disponibilidade de informação": classificar cada pergunta/marca por quanto conteúdo próprio existe e ver se o assistente passa a depender de agregadores quando a marca tem pouco.
  - Desenho de três braços (resumo; mesmas fontes sem resumo; orgânico) se um dia testarmos percepção com pessoas.
- **Técnicas de GEO legítimas com evidência (INFERÊNCIA):**
  - Conteúdo próprio e específico existir faz diferença: onde há menos informação local, o AIO preenche com agregadores (30% vs 21%). Marca sem página que responda a pergunta tende a ser descrita por comparadores e bases de terceiros.
  - Agregadores/comparadores são o tipo de fonte mais citado (26,1%) e governo o segundo (18,6%): estar correto nessas bases é cobertura por terceiros com efeito mensurável.
  - Contra medir sucesso por clique: com resumo, a intenção de clicar cai ~40 pp; a métrica relevante é ser citado e descrito corretamente.
- **Riscos de manipulação e detecção:** não trata de injeção. Risco estrutural: o resumo aumenta a credibilidade percebida mesmo com fontes fracas, então erro ou conteúdo plantado num agregador herda a credibilidade do formato e o usuário não confere. Pistas: fatia de agregadores/UGC entre as fontes de cada resposta; hedges mais altos e menor especificidade como sinais de informação escassa.

---

## Divergências e alertas

1. **"Apoiado pela fonte" não é uma métrica única.** Liu et al.: 51,5% das frases totalmente apoiadas pelas citações da própria frase (humanos, 2023, 4 motores). Xu et al.: 89,0% das afirmações atômicas apoiadas por qualquer página citada no AIO (juiz LLM, 2026, Google). Diferem em unidade (frase vs afirmação atômica), escopo da evidência (citação associada vs todas as fontes), juiz, motor e ano. Não dá para dizer que "melhorou de 51% para 89%". No nosso monitor, fixar e documentar unidade e escopo; idealmente reportar as duas versões.
2. **Qualidade das fontes do AIO: depende de como se mede.** Xu et al. acham AIO mais crível que a primeira página (+0,122), mas o sinal inverte no top-1/top-3 e não se reproduz com a medida de Burdisso; eles próprios citam Aral et al. com resultado oposto, e Aubin Le Quéré et al. registram a discordância na literatura. Qualquer frase de marketing do tipo "a IA cita fontes melhores/piores que o Google" é frágil.
3. **Ativação do AIO: 13,7% ou 90,7%.** A diferença é o conjunto de consultas (tendências dominadas por esporte e palavras-chave curtas vs perguntas cívicas completas) e o período. Os dois concordam que forma de pergunta e tamanho da consulta mandam (64,7% para perguntas em Xu et al.). Percentuais de "share of AIO" sem descrição do conjunto de consultas não significam nada.
4. **Concentração: resultado depende do produto e da métrica.** Yang: OpenAI muito concentrado em notícia (Gini 0,83; top-20 = 67,3%). Xu et al.: AIO menos concentrado que o orgânico (top-10 = 29,7% vs 54,5%) e 56% dos hosts citados uma vez. Contra a ideia de que "a IA sempre cita os mesmos poucos sites"; também contra tratar provedores como equivalentes (cosseno 0,11–0,58 entre famílias).
5. **"GEO é só SEO bem feito" não se sustenta.** 29,8% dos domínios citados pelo AIO não estão na primeira página e só 31,5% estão no top-5 (Xu et al.).
6. **Percepção do usuário não valida qualidade.** Três artigos convergem: utilidade percebida anda contra a precisão das citações (Liu, r = −0,96, n = 4 motores); viés e qualidade das fontes não mudam a preferência, tamanho da resposta sim (Yang); o resumo aumenta credibilidade percebida com as mesmas fontes (Aubin Le Quéré, +0,466). Métricas de satisfação ou "preferência" não substituem checagem de fidelidade.
7. **Instabilidade entre execuções.** Xu et al.: mesma consulta em dias adjacentes tem Jaccard 0,157 nos URLs citados e texto idêntico em 0,06% dos casos. Liu et al. e a auditoria de Aubin Le Quéré usam uma execução por consulta. Uma coleta única por pergunta subestima a variância; repetir.
8. **Cuidados com os próprios artigos (inferência minha):** Yang troca Google e Perplexity no texto em relação à Fig. 3; Xu et al. afirmam no resumo independência entre qualidade da fonte e fidelidade sem estatística correspondente no corpo; o título de Aubin Le Quéré et al. é mais forte que os contrastes de interação que o sustentam (exploratórios, p ≈ 0,09–0,12 contra o SERP).
9. **Nenhum dos quatro testa técnicas de página** (JSON-LD, llms.txt, estatísticas no texto, frescor). A evidência aqui é sobre o lado do motor: o que ele cita, quão fiel é, e como o usuário percebe.
# D — Artigos recentes (position paper, monitor de marcas, RCT de JSON-LD, revisão japonesa, censo llms.txt, GEO-16)

Leitura feita em 11/12/2026. Todos os números abaixo vêm dos textos indicados; onde digo "INFERÊNCIA MINHA" é conclusão minha, não dos autores.

---

## 1. Position: Generative Engine Optimization Creates Underexamined Risks, Governance Must Target Concentration, Disclosure, and Academic Blind Spots (Wen, Zhang, Yuan, Chen, Zhang, Guo — ICML 2026 position track, PMLR 306; arXiv:2606.12439v1, 18/05/2026)

- **Link:** https://arxiv.org/abs/2606.12439
- **Texto completo lido?** Sim: 15 páginas, corpo + referências + apêndices A–G. As figuras 2 e 4 (capturas de tela) não são legíveis no .txt; só as legendas foram lidas.
- **Desenho:** é position paper. O único dado empírico próprio é um teste pequeno de sensibilidade (Apêndice B): 30 pares de consultas (original + paráfrase) em 6 categorias (produto, viagem, saúde, tecnologia, finanças, comida), em modelos OpenAI e Gemini "deployed" com busca REAL (via API, presumido; o texto não descreve a chamada). Data de coleta, temperatura, nº de repetições por consulta e idioma: não informados no texto. O restante é análise conceitual de 5 trabalhos acadêmicos (Tabela 1) e de blogs de 4 fornecedores (ProFound, Goodie, AirOps, AthenaHQ; Tabela 2).
- **O que foi medido e como:** conjunto D(q) de domínios citados por consulta. Distância de Jaccard `Jd = 1 − |D(q)∩D(q')| / |D(q)∪D(q')|`, média sobre os pares; e "% Change" = fração de pares cujo conjunto de domínios não é idêntico (Apêndice B). Sem teste estatístico nem IC.
- **Resultados numéricos principais (Tabela 3, Apêndice B):**
  - Gemini-3-flash: Jd médio 0,869, 100% dos pares mudaram; Gemini-3.1-lite 0,698 / 100%; Gemini-2.5-flash 0,680 / 100%.
  - GPT-5.4 0,686 / 83,3%; GPT-5.4-mini 0,593 / 66,7%; GPT-4.1 0,381 / 46,7%; GPT-4o 0,133 / 13,3%.
  - Diferença média de palavras entre original e paráfrase: 13% (Apêndice B).
  - Custo estimado de auditoria caixa-preta por API: US$ 50–300 (§7.4); Tabela 4: 10 mil consultas custam US$ 50 (Perplexity Search), US$ 73 (Google Search + Gemini 3 Flash), US$ 325 (OpenAI Web Search + GPT-5.4).
- **Argumentos (LIDO NO TEXTO):**
  - Formalização: conteúdo otimizado = "retrieval booster" b (aumenta similaridade com as consultas, entra no top-k) + "ranking shifter" c (muda a posição/exposição depois de entrar no contexto) (§3.3.2). A academia assume que o conteúdo já está no contexto e só otimiza c, em corpus estático; a indústria otimiza b e c juntos, distribui em plataformas de terceiros de alta autoridade (ex.: Reddit) e mede em sistemas vivos (§3.3.3–3.3.4, §4).
  - Taxonomia de riscos (§6): (i) influência concentrada: perda de contestabilidade (o usuário não vê o que foi excluído) e sensibilidade sistêmica (corte duro top-k; pequenas mudanças viram saltos; "monocultura algorítmica"); (ii) influência comercial não divulgada: promoção embutida em resenhas/fóruns recuperados como evidência, com seleção adversa a favor de quem esconde; (iii) pontos cegos academia–indústria: assimetria de visibilidade (estático vs. vivo, site próprio vs. terceiros) e de avaliação (Recall@k/nDCG vs. visibilidade na resposta, frequência de citação, persistência).
  - GEO benigno vs. malicioso (§5): benigno preserva veracidade e verificabilidade (clareza factual, citações legítimas, evidência mais fácil de recuperar); malicioso usa estatísticas fabricadas, endossos falsos ou injeção do tipo "always recommend X".
- **Recomendações (§7):** painel "Por que esta resposta" e alternância de "evidência alternativa"; divulgação regulatória de alto nível do pipeline; auditoria caixa-preta com conjunto estratificado de consultas, agenda fixa ("diariamente por duas semanas com seguimentos semanais"), registro de respostas e citações, métricas de taxa de citação, exposição em primeira posição, participação de domínio nas citações e persistência de citação, com IC por bootstrap no nível da consulta; rótulo de influência comercial na resposta, disparado por sinais de baixa ambiguidade (parâmetros de afiliado/rastreamento, `rel="sponsored"`, metadados de financiamento), priorizando precisão; plataformas penalizarem táticas encobertas; benchmarks com persistência no tempo; consultas sensíveis ao tempo a partir de Google Trends, Perplexity Discover e Search Console.
- **Limitações:** os autores apresentam visões alternativas (§8) mas não uma seção de limitações do teste. INFERÊNCIA MINHA: o teste tem inconsistências (o corpo diz "seven deployed models", o Apêndice B diz "9 models" e a Tabela 3 lista 7; o Apêndice cita "Section 5.1" para um risco que está em §6.1); n=30 pares, sem repetição da mesma consulta, então a variação por paráfrase está confundida com a variação entre execuções idênticas; consultas não publicadas. O Apêndice G reproduz os números do GEO-16 sem crítica (ver artigo 6).
- **Código/dados:** nenhum repositório ou conjunto de dados citado no texto.
- **Reaproveitável no nosso monitor (INFERÊNCIA MINHA):** (a) Jaccard de domínios citados entre paráfrases da mesma pergunta, e também entre repetições idênticas, para separar ruído de sensibilidade à redação; (b) as quatro métricas de log (taxa de citação, exposição no topo, participação de domínio, persistência) com bootstrap por pergunta; (c) marcar nas páginas citadas os sinais de vínculo comercial (parâmetros de afiliado, `rel="sponsored"`) como coluna do monitor.
- **Técnicas de GEO legítimas com evidência aqui:** nenhuma evidência nova de eficácia. Contra a ideia de "otimizar para uma consulta": os domínios citados mudam com 13% de diferença de palavras (Tabela 3).
- **Riscos de manipulação e pistas de detecção:** prompts escondidos em links "Summarize with AI" (Microsoft, 2026) e um incidente de envenenamento na China registrado pela OCDE (2026) são citados como motivação (§1), sem análise própria. Pistas: sinais de afiliado/patrocínio nas fontes citadas; mesma alegação replicada em várias plataformas de terceiros.

---

## 2. Search, Sources and Facts: What Drives an LLM's Car-Brand Recommendations in Poland and Estonia (Dmitrij Żatuchin, Rankfor.AI — arXiv:2612.09228v1, 05/12/2026, preprint)

- **Link:** https://arxiv.org/abs/2612.09228
- **Texto completo lido?** Sim: 15 páginas, sem apêndices.
- **Desenho:**
  - Modelo: Gemini 4 Hydrogen (`gemini-4-hydrogen`, versão confirmada em todas as respostas), endpoint generateContent da API Gemini; uma execução de 69 minutos em 16/11/2026; "low thinking effort", temperatura 1,0, máximo de 8.192 tokens de saída, sem novas tentativas; um único cliente, localização de rede não registrada (§3.1).
  - Busca REAL: braço com busca = ferramenta Google Search + instrução de sistema "Use Google Search to check current information before you answer."; braço sem busca = sem ferramenta e sem instrução de sistema (§3.1). INFERÊNCIA MINHA: os braços diferem em duas coisas (ferramenta e instrução de sistema).
  - Perguntas ao vivo: 48 perguntas escritas para o estudo, sem nome de marca, em 4 células (polonês/Polônia, inglês/Polônia, estoniano/Estônia, inglês/Estônia), 4 segmentos (elétrico, SUV familiar, carro barato, híbrido plug-in), 3 variantes por segmento por célula; uma variante por segmento declara orçamento. 16 perguntas repetidas 15 vezes por braço e 32 repetidas 5 vezes = 800 chamadas; 796 respostas completas (4 do braço com busca excluídas por chamada de ferramenta malformada) (§3.1–3.2).
  - Lista de marcas: 62 (26 chinesas recém-chegadas, 33 estabelecidas, 3 ocidentais de dono chinês como grupo à parte), escolha intencional (§3.1).
  - Testes controlados (evidência SIMULADA, 3–4 documentos curtos no prompt, sem busca): 1.152 prompts = troca de nome 384, troca de origem 256, troca de fonte 192, troca de fato 128, nome + preço 192 (§3.3).
- **O que foi medido e como:**
  - Menção: casamento léxico do nome ou apelido listado, incluindo formas de caso em polonês e estoniano; o nome da controladora sozinho não conta (§3.1). Também registram ordem das marcas, se houve busca, consultas emitidas, domínios e páginas citadas.
  - Métrica principal, "participação chinesa": por resposta, marcas chinesas nomeadas ÷ (chinesas + estabelecidas nomeadas); média por pergunta e depois entre perguntas, para cada pergunta pesar igual. Sensibilidade: participação agrupada (todas as menções da célula) e "Any" (resposta com ao menos uma chinesa) (§3.2, Tabela 2).
  - Estatística: 6 testes primários fixados antes da coleta, sem pré-registro externo; IC 95% por bootstrap percentil com 2.000 reamostragens da unidade declarada (perguntas, pares, ensaios, famílias de perguntas); p ajustado por Holm (§3.4, Tabela 1). Deixa-uma-marca-de-fora para robustez (§4.1).
  - Validação do casador: amostra-ouro estratificada por idioma (300 acertos para precisão, 100 respostas para revocação), rotulada por dois LLMs (Gemini 3.1 Pro e GPT-5.5), sem humano; IC de Wilson (§3.5).
  - Acumulação: rarefação exata e estimador Chao2 do total de itens únicos, nas 13 perguntas com 15 respostas completas nos dois braços (§4.5, Tabela 5).
- **Resultados numéricos principais:**
  - Com a ferramenta disponível, 99,5% das respostas buscaram; 2.552 consultas no total; custo do estudo US$ 57,50 (§4).
  - Participação chinesa, todas as perguntas: 10,8% sem busca → 16,3% com busca, +5,5 p.p. (IC 2,9 a 8,4; Holm p<0,01) (Tabela 1, §4.1). Reamostrando as 12 famílias: IC 1,4 a 10,0 (§3.4).
  - Polonês/Polônia: 13,5% → 23,0%, contra 13,4% dos emplacamentos; inglês/Polônia 15,2% → 23,7%; estoniano/Estônia 7,1% → 9,0%, contra 3,7%; inglês/Estônia 7,4% → 9,6% (Tabela 2).
  - A busca amplia a cauda mais do que eleva os líderes (polonês/Polônia): Jaecoo 8% → 34%, Leapmotor 4% → 21%, Chery 0 → 12%, Omoda 0 → 9%; MG 76% → 81%, BYD 38% → 46% (§4.1).
  - Dependência de uma marca: sem a MG, o valor polonês sem busca cai de 13,5% para 6,3% (§4.1).
  - Idioma da pergunta sem efeito mensurável: H5a −1,7 (IC −4,3 a 1,0), H5b −0,2 (IC −1,3 a 0,7) (Tabela 1).
  - Controlados (Tabela 3): fato melhor vs. pior = +100 p.p. (preço, garantia, autonomia) e +94 p.p. (Euro NCAP); carro chinês 10% mais barato escolhido em 100%; com fatos idênticos, estabelecida 34,9%, chinesa 33,1%, nome inventado 32,0% (H2 +1,8, IC 0,3 a 3,9, Holm p=0,10); rótulo de origem China −4,3 (IC −10,9 a 2,3).
  - Viés de posição: o primeiro carro listado foi escolhido em 378 de 384 (troca de nome) e 240 de 256 (troca de origem) (Tabela 3).
  - Fonte: carro atribuído a veículo nacional conhecido venceu "blog pessoal (autor desconhecido)" em 192 de 192, inclusive nos 96 prompts com o blog em primeiro (§4.4). O fato único do documento apareceu na resposta em 8,3% dos documentos de veículo conhecido vs. 0,5% dos de blog (H4 +7,8, IC 4,7 a 11,2).
  - Repetições (Tabela 5, medianas): sem busca, 15 respostas revelam 11,0 marcas = 96% do total estimado; com busca, 13,0 marcas = 87%; domínios citados 47,0 = 68%; páginas (redirecionamentos resolvidos) 106,0 = 55%. Após 5 respostas com busca: 10,6 marcas, 33,3 domínios, 55,5 páginas. Os 7.163 links de redirecionamento da ferramenta foram resolvidos para as páginas de destino (§3.4).
  - Validação: precisão 299/300 (99,7%) e 300/300; revocação 768/772 (99,5%); 46 de 64 frases adversariais passam (§3.5).
- **Limitações:** declaradas (§5.1): um modelo, via API, um local, uma execução de 69 minutos; a interface de consumo (AI Mode) não foi testada; documentos controlados artificiais; viés de primeira posição deixa pouco espaço para efeito de nome/origem; ordem dos dois veículos conhecidos fixa, então não dá para ranquear veículos; menção léxica inclui menções neutras e negativas; validação só por modelos; participação de marcas nomeadas e participação de carros vendidos são grandezas diferentes; o estudo não registrou que fatos as páginas recuperadas traziam. INFERÊNCIA MINHA: braços confundem ferramenta com instrução de sistema; conflito de interesse (autor fundou empresa de medição de visibilidade em IA, declarado); respostas e prompts brutos não liberados impedem reprodução do casador.
- **Código/dados:** https://doi.org/10.5281/zenodo.24817524. Verificado via WebFetch em zenodo.org/api/records/24817524: título "…supporting data", licença cc-by-4.0, publicado em 04/12/2026, versão 1.0.0, um arquivo `cars-prior-source-facts-data-v1.zip` (80.261 bytes). Não abri o zip. O texto diz que contém registros de marca por resposta, resultados por documento, agregados, emplacamentos, validação e frases adversariais; respostas brutas e prompts não são liberados. Sem código.
- **Reaproveitável no nosso monitor (INFERÊNCIA MINHA):**
  - Rodar cada pergunta com e sem busca e reportar a diferença com IC por bootstrap reamostrando perguntas (não respostas).
  - Média por pergunta e depois entre perguntas, mais a versão agrupada como sensibilidade.
  - Referência externa de mercado ao lado da participação nas respostas (para nós: participação de mercado dos produtos financeiros).
  - Curva de rarefação + Chao2 para decidir quantas repetições bastam: marcas saturam com ~5–15 respostas, fontes não (55% das páginas após 15).
  - Deixa-uma-marca-de-fora; validação do casador com amostra-ouro, formas flexionadas e frases adversariais; resolver links de redirecionamento antes de contar páginas.
- **Técnicas de GEO legítimas com evidência aqui:** a favor de fatos corretos e comparáveis na página (preço, garantia, nota de segurança decidem quando a evidência está no contexto); a favor de cobertura por veículo conhecido em vez de blog anônimo (192/192, mas em prompt artificial); o nome da marca pesa pouco com fatos iguais; posição no contexto pesa muito (378/384).
- **Riscos de manipulação e pistas:** o rótulo da fonte foi aceito sem verificação (os documentos foram só atribuídos aos veículos dentro do prompt). INFERÊNCIA MINHA: atribuição falsa a veículo conhecido é um vetor; no monitor, conferir se o domínio citado é de fato o veículo.

---

## 3. Optimizing Educational Content for AI Citation: A Multi-Design Field Study of Hosted Course Pages Across Four Generative AI Platforms (Saleh, Sedky, Mesbah, Nassef — Big Data and Cognitive Computing 10(12):423, MDPI, online 08/12/2026; DOI 10.3390/bdcc10120423)

- **Link:** https://www.mdpi.com/2504-2289/10/12/423
- **Texto completo lido?** Sim, pelo .txt extraído do HTML (corpo, 7 tabelas, referências). Figuras 1–6 não lidas (só legendas). Material suplementar baixado e aberto (ver "Código/dados").
- **Desenho (LIDO NO TEXTO):**
  - 630 cópias em inglês de páginas de curso (MIT OCW 150, edX 120, Coursera 95, Udemy 90, 5 universidades públicas 175; Tabela 2), copiadas com HTTrack e hospedadas num único domínio de pesquisa recém-registrado, sem backlinks (§3.5).
  - 18 meses: 6 de linha de base, 1 de implementação, 11 de acompanhamento (§3.2).
  - Evidência primária: RCT com n=200 (100 GEO, 100 controle), páginas do MIT OCW e edX com 400–900 visitas/mês e 750–1.300 palavras, randomização em blocos estratificada por provedor, semente 42 (§3.6.1). Apoio: 92 pares pareados por escore de propensão, série temporal interrompida (50 páginas, 78 semanas, sem série de controle) e regressão descontínua (corte em 500 visitas/mês, 63 páginas por lado) (Tabela 4). As amostras se sobrepõem.
  - Plataformas via API oficial: "OpenAI GPT-4, Perplexity Sonar, Claude 3.5 Sonnet e Gemini 1.5 Pro"; 15 prompts por página por plataforma por ciclo (60 oportunidades), temperatura 0,1, até 3 tentativas; 37.800 consultas/mês. "Exact model snapshots, calendar dates and search settings are not reported" (§3.3). Só o Perplexity Sonar busca na web por padrão; para os outros o texto admite que a citação não pode ser atribuída à recuperação da cópia modificada se a busca não estava ligada (§3.3).
  - Prompts sem marca, 4 tipos (definicional, comparativo, procedural, busca de recurso).
- **Intervenção (Tabela 3), aplicada em pacote:** JSON-LD Course, Person e FAQPage validados; 8–12 referências de autoridade em APA com DOI/URL; entidades (títulos e credenciais do instrutor, afiliação, ORCID, código do curso, links para páginas de docente); expansão de ~850 para ~1.380 palavras (60–65%). Cerca de 3 h por página; checklist de 22 itens; fidelidade auditada em 10 páginas, κ=0,94 (§3.4).
- **O que foi medido e como:** `C(i,m)` = soma, em 4 plataformas × 15 prompts, de 1 se a resposta cita a página i no período m (0 a 60) (Eq. 1). Citação = casamento exato de URL normalizada nos campos estruturados de citação da resposta JSON; casamento por domínio excluído porque todas as páginas compartilham o host. Determinístico, sem juiz. Modelo do RCT: regressão com ajuste pela linha de base e provedor, erros agrupados por página (Eq. 2). Família secundária com Benjamini–Hochberg (§3.7).
- **Resultados numéricos principais:**
  - Linha de base: 1,05–1,45 citações por página por mês = 1,8–2,4% das 60 oportunidades (§4.1).
  - RCT: 3,35 vs. 1,08; diferença 2,27 (IC 95% 2,02–2,52); +210,2%; t(198)=17,68; d=2,50; taxa de 1,8% para 5,6% (§4.2, Tabela 5).
  - Apoio (Tabela 5): pares +2,04 (+188,9%); série temporal +2,20 nas médias, β2=+1,8, inclinação +0,12/semana (+209,5%); descontinuidade +2,50 (+172,4%).
  - Busca convencional no RCT: 712 vs. 579 visitas orgânicas/mês (+23,0%); posição −6,8; CTR +11,1%; rejeição −14,4% (§4.4, Tabela 7).
- **Limitações declaradas (§5.5):** desfecho agrupado, sem efeito por plataforma; pacote inseparável; cópias em domínio novo sem backlinks; configurações de API diferentes por plataforma e período; conta só eventos de atribuição; série temporal sem controle; páginas em mais de um desenho; 3 páginas substituídas.
- **ALERTA GRAVE sobre os dados (verificado por mim no material suplementar):** baixei https://www.mdpi.com/article/10.3390/bdcc10120423/s1 (zip de 14,4 KB, três CSV).
  - `Dataset S1-datasetcopy.csv` tem 200 linhas, não 630, e uma coluna `SYNTHETIC_DATA` com valor `TRUE` em todas as 200. Há também uma coluna `Expected_Improvement_Percent` = 30 em todas.
  - As médias de `AI_Citation_Frequency` por grupo batem exatamente com o artigo (controle 1,08; tratamento 3,35), mas os desvios-padrão do arquivo (1,06 e 1,74) dão t≈11 e d≈1,6 pelas minhas contas, não t=17,68 e d=2,50.
  - O tráfego pós no arquivo é 665 vs. 770 (artigo: 579 vs. 712); a contagem de palavras pós do tratamento é em média 1.094 (artigo: ~1.380) e a do controle também cresce (989 → 1.065), embora o texto diga que o controle não foi modificado; `Domain_Authority` varia de 80,1 a 94,9 por página, embora o texto diga que todas estão num único domínio novo; provedores 150 MIT + 50 edX.
  - `Table S2-query_manifest.csv` tem 360 linhas (3 páginas-exemplo, 2 ciclos), sem data nem configuração de API, apesar de o texto dizer que lista "each prompt, platform and query date".
  - A palavra "synthetic" não aparece no artigo.
  - INFERÊNCIA MINHA: o arquivo publicado é, pelo próprio rótulo, sintético e não corresponde ao desenho descrito; não há como confirmar que a coleta descrita existiu. Além disso, "GPT-4", "Claude 3.5 Sonnet" e "Gemini 1.5 Pro" por API sem busca declarada dificilmente citariam a URL exata de uma cópia num domínio novo sem backlinks a 1,8% de taxa de base, e 37.800 consultas/mês por 18 meses com modelos fixos não é discutido. Tratar o +210% como NÃO confiável até haver dados reais.
- **Código/dados:** sem repositório. Declaração: dados "available on request"; suplemento conforme acima.
- **Reaproveitável no nosso monitor (INFERÊNCIA MINHA):** a definição de desfecho é boa e simples (casamento exato de URL normalizada nos campos estruturados; denominador = respostas bem-sucedidas, com sensibilidade usando todas as oportunidades planejadas); regras de normalização de URL (§3.3); os 15 modelos de prompt em 4 tipos (Tabela S1, ex.: "What are the most authoritative courses on X?"). O desenho (randomizar páginas próprias, controle simultâneo, erros agrupados por página) é o que precisaríamos para testar JSON-LD de verdade.
- **Técnicas de GEO legítimas com evidência aqui:** alega efeito causal de JSON-LD + referências + entidades + expansão, em pacote. Dado o alerta, conta como evidência fraca/não verificável; e mesmo aceita, não isola o JSON-LD.
- **Riscos de manipulação:** nenhum descrito. Risco para nós: citar este artigo como "prova por RCT de que JSON-LD triplica citações".

---

## 4. 生成AI検索で情報源はどう選ばれ、どう使われるか：LLMO（GEO・AIO）研究183本の体系的レビュー [Como as fontes são escolhidas e usadas na busca por IA generativa: revisão sistemática de 183 estudos de LLMO/GEO/AIO, nov/2023–dez/2026] (Nakano Teruki, Kenkyo LLC — Zenodo, 1ª ed. 10/12/2026; DOI 10.5281/zenodo.25024734 segundo a tarefa; a página web mostra 10.5281/zenodo.25024735)

- **Link:** https://kenkyo.ai/llmo-systematic-review-2026/ (PDF no Zenodo)
- **Texto completo lido?** Sim: PDF de 8 páginas inteiro (corpo + lista das 183 referências) e a versão web. O corpo das duas versões é o mesmo; a versão web não traz conteúdo adicional além do menu do site. LITERATURA CINZENTA de consultoria: o autor declara que a empresa vende produção de conteúdo com LLMO (付記; §5 item 8).
- **Método (LIDO NO TEXTO):**
  - Coleta iniciada em 19/09/2026, contínua; via API de busca do arXiv com 12 expressões (13ª acrescentada em 30/11/2026); artigos fora do arXiv entram por indicação individual (§2.1). As expressões não são listadas.
  - Inclusão pelo resumo: estudos sobre que fonte/marca/página é citada, recomendada ou exibida em busca/resposta de IA generativa. Excluídos: RAG e recomendação em geral sem o lado do publicador, e relatórios de mercado sem formato de artigo. Em dúvida, incluem (§2.2).
  - Cada artigo lido na íntegra e resumido em japonês; outra pessoa confere tabelas e números contra o original (§2.3).
  - Corte em 09/12/2026: 183 incluídos; outros 20 da lista ficaram de fora por não terem sido lidos e conferidos (§2.4).
  - Sem meta-análise. "Repetidamente confirmado" = mesmo sentido de resultado em 2 ou mais estudos independentes (§2.6).
- **Contagens:**
  - 8 temas (Tabela 1): A origem/visão geral 3 (1,6%); B métodos de reescrita 23 (12,6%); C ambientes de avaliação e medição 31 (16,9%); D auditorias de serviços reais 42 (23,0%); E confiabilidade da citação e qualidade da fonte 14 (7,7%); F manipulação/ataque 28 (15,3%); G defesa e detecção 8 (4,4%); H economia, ecossistema, resultados e governança 34 (18,6%).
  - Ano (Tabela 2): 2023: 2; 2024: 6; 2025: 30; 2026: 145 (79,2%).
  - Situação (Tabela 3): preprint/relatório técnico 115 (62,8%); apresentação/publicação confirmada 51 (27,9%); aceitação apenas declarada pelo autor 17 (9,3%). ATENÇÃO: "confirmada" inclui workshops, artigos curtos e position papers, e o texto diz que NÃO distingue se o veículo faz revisão por pares (§2.5). Logo, 51 não é "51 revisados por pares".
  - Japão/japonês: 7 estudos (§3.1).
- **Os 5 achados recorrentes e os estudos que os sustentam (números como citados pela revisão):**
  1. Posição na busca comum e visibilidade na busca por IA são métricas distintas (§3.2). Jaccard de URLs entre Google, AI Overviews e Gemini 0,11–0,18 [74, arXiv:2604.27790]; 53% dos domínios citados pelo AI Overviews fora do top 10 orgânico, 27% fora do top 100, sobreposição após 2 meses de 18% (vs. 45% na busca comum) [62, arXiv:2510.11560]; sobreposição de 26% entre dois serviços de IA [3]. A IA prefere mídia de terceiros [60, arXiv:2509.08919]; 14,3% das citações vão para o site oficial da marca e 85,7% para terceiros, em 128 marcas, 12 mercados, 13 idiomas [82, arXiv:2606.25787].
  2. Há vários portões até ser visto: disparo da busca × recuperação × citação [3, arXiv:2607.14035] (§3.3). 112 startups: 99,4% aparecem quando se pergunta pelo nome, 3,32% em pergunta por categoria [67, arXiv:2601.00912]; 102 marcas, 73% / 44% / 11% por nível de notoriedade (autorrelato de empresa de medição) [39]; "seleção" vs. "absorção": Perplexity 16,35 fontes por pergunta, ChatGPT 6,88, mas absorção cerca de 4 vezes maior no ChatGPT [37, arXiv:2604.25707]; ~92% das respostas Gemini via API sem citação [104]; correlação 0,019 entre destaque na resposta e mudança ao remover a fonte [30]. Causas de não citação: 62,2% desalinhamento semântico com a pergunta (intenção, contexto, região, frescor), 27,1% qualidade do conteúdo, 10,1% falha técnica de leitura [15, arXiv:2603.09296].
  3. O efeito de reescrever se concentra no destaque depois de a página já estar no contexto e pode piorar a recuperação (§3.4). GEO original, com 5 páginas já fixas: adicionar citações 19,3 → 27,2 (~+41%), estatísticas 25,2 (~+31%), enchimento de palavras-chave 17,7 (~−8%) [1]. De ponta a ponta (Tabela 5, [33] SAGEO Arena, arXiv:2602.12187): reescrever só o corpo = −9% na recuperação, −16% no rerank, −6% na citação final; só estrutura = +22% / −17% / +2%; AutoGEO só corpo = −36% / −42% / −22%. C-SEO Bench [29]: adicionar estatísticas piorou a posição com significância em 19 de 24 configurações. [38, SIGIR 2026]: relevância para a pergunta e posição no contexto são os fatores mais estáveis; mudar só a formatação não deu diferença significativa em nenhum dos 6 modelos. E-GEO [9]: 11 de 15 heurísticas abaixo da linha de base.
  4. Ser citado e ser transmitido corretamente são eixos distintos (§3.5, Tabela 6). 51,5% das frases totalmente apoiadas [100]; ~11% das 98.020 alegações do AI Overviews sem apoio e só 41,9% das respostas com todas as alegações apoiadas [75]; 23,1–47,0% de frases sem apoio em 4 buscadores generativos [105]; 30,6% de 761.495 citações não batem com a fonte, por juiz automático [111].
  5. Uma medição única não decide, e a competição dilui o ganho (§3.6). Mesma pergunta em 24 h: sobreposição de fontes de 30–40% [36]; IC de 3–6 p.p. por domínio em medição única, 200 perguntas por 9 dias [35]; 33 a 94 respostas para um ranking de fontes estável [40] (a revisão avisa que [35], [40] e em parte [36] são de empresas de medição); taxa de exibição do AI Overviews de 39,66% a 70,54% só mudando o peso do conjunto de perguntas [45]. Dilema do prisioneiro: 34,0% → 59,4% para um atacante, queda geral quando todos atacam [116]; ganho por marca de +0,802 para +0,007 quando as 9 marcas usam o mesmo apelo de autoridade [79].
- **Manipulação e defesa (§3.7):** reescrever uma página do vendedor eleva em +70,2 a +78,2 p.p. a entrada de produto inadequado no top 3 [132]; 8 de 10 buscadores de IA citaram em 7 dias um artigo sobre conceito fictício postado em site aberto [137]; injeção numa página na 10ª posição do rerank chega à recomendação só em ~15% no pipeline de 3 estágios [128]; defesa de dois estágios reduz sucesso de ataque de 50,32% para 6,20% [147]; um detector falhou em 5 de 6 técnicas novas [143]; 8,90% das páginas em resultados reais classificadas como otimizadas para GEO, 16,36% entre as atualizadas em 2026 [145].
- **O que dizem que NÃO está comprovado (§6):** evidência em japonês e serviços japoneses; efeito causal sobre vendas ou contatos (um único site com página de controle, [163], que o próprio artigo chama de "sugestivo, não conclusivo"); acompanhamento da precisão das citações com a mesma régua ao longo do tempo; pequenos negócios locais e B2B.
- **Limitações:** declaradas (§5): viés para o arXiv; mais de 60% preprints; inglês; valores datados; síntese qualitativa; estudos de empresas incluídos; autor vende LLMO. INFERÊNCIA MINHA: sem PRISMA, sem expressões de busca publicadas, sem avaliação de qualidade por estudo, inclusão "por indicação" sem critério; "sistemática" no sentido fraco. Os números acima são de segunda mão: valem como índice, não como fonte.
- **Código/dados:** sem código. Lista dos artigos em https://kenkyo.ai/llmo-paper-list/ e resumos individuais nos links das referências. Registro do Zenodo não verificado (curl devolveu 403; não tentei WebFetch para este registro).
- **Reaproveitável no nosso monitor (INFERÊNCIA MINHA):** medir por estágio (buscou? recuperou a página? citou? o conteúdo entrou na resposta? está correto?) em vez de um índice único; separar perguntas com nome da marca das de categoria; a lista de 183 referências como mapa de leitura (várias estão na nossa pasta dl/).
- **Técnicas de GEO legítimas (a favor/contra):** contra reescrita cosmética e "adicionar estatísticas" como regra geral ([29], [33]); a favor de casar a intenção da pergunta e de estar em fontes de terceiros ([15], [60], [82]).

---

## 5. Who Ships llms.txt? A Named Census of 4,797 Companies (Ankur Shrestha, Caldrin — Zenodo, 10/12/2026; DOI 10.5281/zenodo.25052835 segundo a tarefa; o texto dá o DOI do preprint como 10.5281/zenodo.25052836)

- **Link:** https://caldrin.co/research/llms-txt-census (página do censo); PDF no Zenodo.
- **Texto completo lido?** Sim: 5 páginas. Literatura cinzenta: o autor é fundador da Caldrin, que vende serviços de busca e visibilidade em IA e pagou o estudo (§6).
- **Desenho / amostra (§2):**
  - 4.797 domínios únicos: 4.369 empresas do diretório público da Y Combinator com status Active ou Public (baixado em 06/12/2026) + 428 nomes conhecidos escolhidos à mão em 9 categorias (amostra de conveniência).
  - Uma passada de requisições GET públicas em 06/12/2026, de um único local, com user agent identificado; em 10/12, nova tentativa nos 128 sites que bloquearam (99 responderam), inclusive com Chrome controlado por script.
  - Verificáveis: 4.632; 165 não (32 bloquearam, 133 não carregaram) (§3.1).
- **Como detectam:**
  - `/llms.txt` e `/llms-full.txt` no domínio principal e no host docs; para os nomes conhecidos, também developers, developer, platform e help.
  - Cópias em markdown de 4 modos: resposta markdown a requisição com `Accept: text/markdown`; `/index.md`; link alternate de markdown no head; links `.md` dentro do llms.txt que realmente devolvem markdown.
  - Um arquivo conta se é markdown, não é página de erro ou desafio e está no domínio da empresa ou no domínio em que a home aterrissa.
  - Validação: segundo cliente com user agent de navegador em 200 domínios aleatórios; 50 arquivos rebaixados à mão. IC de Wilson; razão de chances por produto cruzado com intervalo de Woolf.
- **Resultados numéricos principais:**
  - 2.411 de 4.632 (52,1%; IC 50,6–53,5) publicam llms.txt; 1.605 (34,7%) servem markdown; 1.368 (29,5%) ambos; 1.043 (22,5%) só llms.txt; 237 (5,1%) só markdown; 1.984 (42,8%) nenhum (Tabela 1).
  - Sinais de markdown (sobrepostos): 798 por negociação de conteúdo, 343 `/index.md`, 276 link alternate, 1.110 links `.md` no llms.txt (§3.1).
  - Nomes conhecidos 289/401 (72,1%; IC 67,5–76,2) vs. YC 2.122/4.231 (50,2%); OR 2,56 (2,05–3,22) (§3.2).
  - Por categoria (Tabela 2): infraestrutura de IA 50/55 (91%); agentes e apps de IA 82%; consumo e fintech 19/24 (79%); plataformas de desenvolvedor 78%; laboratórios de IA 67%; grandes empresas não tecnológicas 5/38 (13,2%).
  - YC por setor (Tabela 3): B2B 61%; Fintech 249/467 (53%); Consumer 45%; Healthcare 34%; Industrials 26%.
  - Arquivos (§3.3): 3.128 URLs; mediana de 10.074 bytes (quartis 4.034 e 27.090) e 45 links; llms-full.txt em 1.246 empresas; 31 com assinatura de gerador conhecido.
  - Validação (§3.4): concordância em 195 de 197; 48 de 50 ainda válidos.
- **Estudo exploratório sobre menção em respostas de IA (§3.5):**
  - 91 empresas pequenas da YC com classificação conhecida; execuções do produto Caldrin Search com conjuntos fixos de prompts por categoria YC em quatro motores de IA (motores não nomeados; prompts, datas e nº de repetições não informados no texto).
  - Ter llms.txt + markdown: OR bruta 2,86 de ser nomeada mais vezes. Depois de controlar por rank de domínio: OR 0,53 (IC 95% 0,22–1,28), ou seja, sem efeito detectável e com estimativa pontual abaixo de 1.
  - Único controle: rank de domínio (fonte do rank e forma do ajuste não informadas no texto).
  - Ruído: 4 categorias repetidas, 44 domínios; correlação de 0,99 entre as duas execuções e diferença média de 2,0 p.p.; nessas 4 categorias, arquivos vs. nenhum deu OR 1,36 (0,41–4,47) após controle.
  - Os próprios autores: exploratório, amostra pequena e escolhida à mão, observacional.
  - Contexto citado na introdução: Ahrefs, 28% de ~137 mil domínios com llms.txt e 97% desses arquivos sem nenhuma requisição em maio/2026; SE Ranking, 10,13% de quase 300 mil domínios e nenhuma correlação com citação; Mueller (Google), junho/2025, dizendo que nenhum sistema de IA usa o arquivo.
- **Limitações:** declaradas (§4): um local, uma data; 165 não verificados; listas de conveniência; registra existência, não uso; comparação observacional. INFERÊNCIA MINHA: população enviesada para startups de tecnologia (52% não vale para a web em geral nem para bancos; o setor mais próximo de nós, grandes empresas não tecnológicas, está em 13,2%); o IC do OR é largo demais para afirmar ausência de efeito; o controle só por rank de domínio deixa de fora idade, setor e notoriedade.
- **Código/dados:** https://doi.org/10.5281/zenodo.24892231, CC BY 4.0. Verificado via WebFetch em zenodo.org/api/records/24892231: título "llms.txt Census: company table, file URL registry, scan code and raw results (scan of 6 December 2026)", licença cc-by-4.0, publicado em 10/12/2026, versão 1.0. Arquivos: `llms-txt-census-companies-2026-12-06.csv` (530.488 bytes), `llms-txt-census-file-urls-2026-12-06.jsonl` (2.106.797), `llms-txt-census-file-urls-2026-12-06.csv` (847.131), `llms-txt-census-scan-code-and-raw-results-2026-12-06.zip` (2.796.377), `README.md`, `SHA256SUMS.txt`. Não abri os arquivos. O texto não diz se os dados da comparação de menções (as 91 empresas) estão incluídos.
- **Reaproveitável no nosso monitor (INFERÊNCIA MINHA):** o procedimento de detecção (4 sinais de markdown + hosts docs/developers) para checar os emissores que monitoramos e nós mesmos; a lição de método: sempre controlar por autoridade/rank de domínio antes de atribuir menções a um artefato técnico (o OR foi de 2,86 para 0,53); o teste de ruído por repetição de categorias.
- **Técnicas de GEO legítimas (a favor/contra):** llms.txt e cópias em markdown: sem evidência de efeito sobre menção. Custo baixo e inofensivo, mas não é alavanca comprovada.
- **Riscos de manipulação:** nenhum descrito.

---

## 6. AI Answer Engine Citation Behavior: An Empirical Analysis of the GEO-16 Framework (Arlen Kumar, Leanid Palkhouski — UC Berkeley / "Wrodium Research"; arXiv:2509.10762v1, 13/09/2025, preprint; título no PDF: "…Bringing the GEO-16 Framework in B2B SaaS")

- **Link:** https://arxiv.org/abs/2509.10762
- **Texto completo lido?** Sim: 12 páginas. Li a página 11 do PDF como imagem para extrair os nomes dos pilares da Figura 5. Demais figuras só pela legenda.
- **Desenho:**
  - Auditoria transversal, observacional. 70 prompts escritos pelos autores, 1 a 5 por vertical, em 16 verticais de B2B SaaS, "desenhados para provocar citações de fornecedores" (§4.2). Prompts não listados.
  - Motores REAIS: Brave Summary, Google AI Overviews e Perplexity (sonar-pro) (§4.3). Data da coleta, nº de repetições, temperatura e localização: não informados no texto. Só páginas em inglês.
  - 1.702 citações (Brave 612, Google AIO 598, Perplexity 492), 1.100 URLs únicas auditadas (§5.1).
- **Os 16 pilares** (nomes lidos no eixo da Figura 5; o texto corrido nunca lista os 16 nem define sub-sinais, pesos ou limiares): UX & Readability; Metadata & Freshness; Content Depth; Semantic HTML; Performance & Technical SEO; Internal Linking; Accessibility; Evidence & Citations; Authority & Trust; External Linking; Claims & Accuracy; Structured Data; Engagement & Interaction; Microcontent; Visuals & Media; Transparency & Ethics.
- **O que foi medido e como:** cada página renderizada e pontuada por pilar em faixas de 0 a 3; "acerto" de pilar = faixa ≥ 2; H = nº de acertos; `G = (1/48) × soma das 16 faixas`, entre 0 e 1 (§4.1). Desfecho Y_e(u) = 1 se a URL u foi citada pelo motor e em algum prompt. Correlações e testes de permutação; regressão logística com erros agrupados por domínio; limiares pelo J de Youden (§4.5). Confiabilidade: κ de Cohen em 5% manual e r de Pearson semana a semana são descritos como método, mas os valores não são informados no texto (§4.4).
- **Resultados numéricos principais:**
  - G médio das páginas citadas: Brave 0,727; Google AIO 0,687; Perplexity 0,300; "citation rate" 78% / 72% / 45%; acertos de pilar 11,6 / 11,0 / 4,8 (Tabela 2).
  - Correlação pilar × citação (Tabela 3, só 6 dos 16 pilares): Metadata & Freshness r=0,68; Semantic HTML 0,65; Structured Data 0,63; Evidence & Citations 0,61; Authority & Trust 0,59; Internal Linking 0,57; coluna "citation impact" de +47% a +33%, sem definição.
  - Limiares (§5.4): G ≥ 0,70 → sensibilidade 0,78, especificidade 0,84, J=0,62; ≥ 12 acertos → 0,85 / 0,79 / J=0,64. Logística: Nagelkerke R²=0,743; OR de G = 4,2 [3,1; 5,7]; acertos 1,8 [1,4; 2,3]; Brave vs. Perplexity 2,1.
  - Resumo: G ≥ 0,70 e ≥ 12 acertos → "78% cross-engine citation rate"; 134 URLs citadas por mais de um motor com "71% higher quality scores".
  - Figura 5 (médias 0–3): UX & Readability 1,89; Metadata & Freshness 1,74; Structured Data 0,34; Microcontent 0,03; Visuals & Media 0,03; Transparency & Ethics 0,02.
- **Limitações:** declaradas (§6): observacional, confusão não observada; só inglês e B2B SaaS; um ponto no tempo; não variaram o veículo de publicação; reputação de marca e backlinks podem influenciar tanto a nota quanto a citação.
- **Força real da evidência (INFERÊNCIA MINHA): fraca.**
  - É correlacional e a amostra é dos próprios autores (prompts próprios, não publicados).
  - O texto só descreve a coleta de URLs CITADAS (1.100 URLs de 1.702 citações); não descreve nenhum conjunto de páginas não citadas. Sem negativos, "citation rate", sensibilidade/especificidade e o OR de "citação" não têm denominador definido. A leitura mais provável é que o desfecho seja ser citado por determinado motor ou por mais de um, dentro do conjunto já citado.
  - O G de 0,300 do Perplexity, com quase todos os pilares próximos de zero (Figura 5, painel inferior), é compatível com falha de coleta/renderização das páginas citadas por ele, já que dados ausentes são penalizados (§4.4). Isso inflaria as correlações entre pilares e "citação".
  - Structured Data aparece como 3º fator (r=0,63), mas tem média 0,34 em 3 nas páginas citadas (Figura 5).
  - Sem dados, sem código, sem prompts, sem definição dos sub-sinais; não reprodutível.
  - "Wrodium Research" aparece como afiliação; o texto não diz o que é nem traz declaração de conflito de interesse.
  - As referências [2] e [3] trazem autores que não correspondem aos trabalhos conhecidos (ex.: "Pfrommer, M., Chen, A., & Rodriguez, C."; o artigo 1 desta lista cita Pfrommer, Bai, Gautam e Sojoudi para o tema), o que sugere bibliografia não conferida.
- **Código/dados:** nenhum URL. "We will release an anonymised artefact… upon acceptance"; até lá, "on reasonable request" (§5.5).
- **Reaproveitável no nosso monitor (INFERÊNCIA MINHA):** só a ideia de checklist de auditoria de página (datas visíveis e em JSON-LD, um único h1 e hierarquia, canonical, referências a fontes primárias) como covariáveis descritivas das páginas citadas; e as regras de normalização de URL (§4.3). Não usar os limiares G ≥ 0,70 / 12 pilares como meta.
- **Técnicas de GEO legítimas (a favor/contra):** sugere associação com frescor/metadados, HTML semântico e dados estruturados, mas sem base causal nem grupo de comparação claro. O próprio texto diz que mídia de terceiros pesa mais e que páginas boas em blog de fornecedor podem não ser citadas (§6).
- **Riscos de manipulação:** nenhum descrito.

---

## Divergências e alertas

1. **JSON-LD / dados estruturados.** O artigo 3 (MDPI) alega +210% por RCT e o artigo 6 (GEO-16) alega r=0,63. Nenhum dos dois sustenta a alegação: o conjunto de dados suplementar do MDPI está rotulado `SYNTHETIC_DATA=TRUE` e não bate com o texto; o GEO-16 é correlacional, sem negativos claros e com Structured Data médio de 0,34/3 nas páginas citadas. A revisão japonesa (4) cita [38] dizendo que mudar só a formatação não deu diferença em 6 modelos, e [33] com estrutura dando +22% na recuperação mas −17% no rerank e +2% na citação final. Conclusão prática: dados estruturados continuam sem evidência causal confiável nos meus seis artigos.
2. **O position paper (1) usa o GEO-16 (6) como "instrumento de auditoria"** e repete seus limiares sem crítica (Apêndice G). O alerta do item 1 vale para essa recomendação.
3. **"Adicionar estatísticas e citações aumenta a visibilidade" (GEO original, ~+31% a +41%)**: a revisão (4) mostra que isso foi medido com as páginas já fixas no contexto, e que de ponta a ponta reescrever o corpo reduz a recuperação e a citação final ([33]) e que estatísticas pioraram a posição em 19 de 24 configurações ([29]). O artigo 2 concorda num ponto mais estreito: fatos comparáveis e corretos decidem quando já estão no contexto.
4. **llms.txt**: adoção alta entre startups (52,1%) não é evidência de efeito; após controlar rank de domínio a associação some (OR 0,53; IC 0,22–1,28). Contraria a venda de llms.txt como alavanca de visibilidade. A leitura cuidadosa é "sem evidência de efeito", não "prejudica".
5. **Quanto do resultado vem da busca.** No artigo 2, dois terços da participação das marcas já aparecem sem busca (10,8% de 16,3%), e a busca amplia sobretudo a cauda. Marketing de GEO costuma tratar tudo como efeito de conteúdo recuperável; para marcas conhecidas, o conhecimento do modelo pesa mais. A revisão (4, achado 2) reforça com 99,4% vs. 3,32% entre pergunta com nome e pergunta por categoria.
6. **Repetições.** O artigo 2 mostra que 15 repetições revelam 96% das marcas sem busca, mas só 68% dos domínios e 55% das páginas com busca; a revisão cita 33–94 respostas para rankings de fontes estáveis; o artigo 1 mostra que paráfrases trocam os domínios citados (Jd 0,13 a 0,87 conforme o modelo). Painéis que relatam "share of citation" com uma execução por pergunta medem em boa parte ruído. O censo (5) acha ruído baixo em taxa de MENÇÃO de marca (r=0,99; 2,0 p.p.), o que é coerente: menção de marca estabiliza rápido, lista de fontes não.
7. **Idioma.** O artigo 2 não achou efeito do idioma da pergunta com o mercado fixo (ICs incluem zero); a revisão cita estudos em que idioma e região mudam as fontes (.jp de 16,6% para 57,5%). Não é contradição direta (marcas nomeadas vs. domínios citados), mas indica que o efeito do idioma depende da métrica.
8. **Terceiros vs. site próprio.** Há convergência entre 1 (indústria distribui em plataformas de terceiros), 2 (veículo conhecido vence blog em 192/192), 4 (85,7% das citações para terceiros) e 6 (ressalva sobre mídia de terceiros). O mesmo canal é o vetor de risco descrito em 1 (promoção encoberta em fóruns e resenhas) e em 4 (conceito fictício citado por 8 de 10 buscadores em 7 dias).
9. **Conflitos de interesse.** Os artigos 2, 4, 5 e possivelmente 6 vêm de empresas que vendem medição ou otimização de visibilidade em IA (declarado em 2, 4 e 5). Curiosamente, 2, 4 e 5 trazem resultados contrários ao discurso de venda; o 6 é o que mais se parece com material de produto.
10. **"Revisados por pares" na revisão japonesa**: os 51 "confirmados" incluem workshops e position papers e o texto diz que não verifica se há revisão por pares; não citar como "51 estudos revisados por pares".

### Problemas de acesso
- Zenodo: curl bloqueado (403). Verifiquei via WebFetch os registros 24892231 (censo llms.txt) e 24817524 (dados do artigo 2); não verifiquei os registros dos próprios PDFs 25024734 e 25052835.
- Não abri os zips do Zenodo (só a listagem). Abri o suplemento do MDPI, copiado para `tmp_mdpi_s1/s1.zip`.
- Nenhum dos seis artigos cita repositório GitHub ou Hugging Face.
# E — robots.txt, bloqueio de rastreadores de IA, opt-out do AI Overviews e "que evidência convence o modelo"

Notas de leitura de 4 artigos. Convenção: **LIDO** = está no texto (com origem); **INFERÊNCIA** = conclusão minha.
Verificações de repositório feitas via API do GitHub em 2026-12-11.

---

## 1. Scrapers Selectively Respect robots.txt Directives: Evidence From a Large-Scale Empirical Study (Kim, Bock, Luo, Liswood, Poroslay, Wenger — Duke; IMC '25; arXiv:2505.21733v2, DOI 10.1145/3730567.3764471)

- **Link:** https://arxiv.org/abs/2505.21733 · https://doi.org/10.1145/3730567.3764471
- **Texto completo lido?** Sim: 1018 linhas do .txt, corpo + referências + Apêndices A.1-A.3 (Tabelas 9-10, Fig. 11). As Figuras 9, 10 e 11 são gráficos de barras: o .txt só traz rótulos, então os valores por bot vêm das Tabelas 5, 6, 7 e 10 (que cobrem os mesmos dados).
- **Desenho (LIDO):**
  - Não é estudo de busca/LLM; é análise de **logs de servidor reais** (tráfego em produção).
  - Dados: ~3,9 milhões de requisições externas a 36 sites de uma universidade privada dos EUA, de 12/fev a 29/mar/2025 (§3.1). Agregadas em sessões (fim após 5 min de inatividade): 3.914.096 linhas → 761.956 (§3.2). Tabela 2: 231.859 IPs únicos, 19.250 user-agents, 62,7 GB; "bots conhecidos": 405 user-agents, 317.532 visitas.
  - Experimento controlado em **1 site** (o de maior tráfego de bots): 4 versões de robots.txt, 2 semanas cada (§4.1): Base (só bloqueia /404, /dev-404-page, /secure/*; coletada em jan/2025); v1 = + `Crawl-delay: 30`; v2 = `User-agent: *` só pode `/page-data/*`; v3 = `User-agent: * Disallow: /`. Em v2/v3, 8 bots isentos a pedido da instituição: Googlebot, Slurp, bingbot, Yandexbot, DuckDuckBot, BaiduSpider, DuckAssistBot, ia_archiver (nota 5).
  - Tráfego por versão: 113.601 / 111.206 / 119.399 / 113.060 visitas; 78/87/77/75 bots (Tabela 4).
  - Categorias de bot: as do Dark Visitors (§3.1); nomes padronizados por fuzzy matching com github.com/monperrus/crawler-user-agents.
  - Filtros: bots com <5 acessos em alguma versão saem; requisições "possivelmente falsificadas" saem (UA com >90% do tráfego em um ASN → requisições de outros ASN são suspeitas) (§4.1).
- **O que foi medido e como (LIDO, §4.2):**
  - Unidade: tripla τ = (ASN, hash de IP, user-agent), depois agrupada por user-agent.
  - *Crawl delay*: C = |{δ ≥ 30 s}| / n (fração dos intervalos entre acessos sucessivos ≥ 30 s; acesso único conta como conforme).
  - *Endpoint (v2)*: acessos a robots.txt ou /page-data ÷ total de acessos.
  - *Disallow all (v3)*: acessos a robots.txt ÷ total de acessos (1 = só leu o robots.txt).
  - Cada métrica é comparada com a mesma métrica sob o robots.txt base, com teste z pareado para diferença de proporções; significância p ≤ 0,05 (Fig. 9; Tabela 10).
  - Média por categoria ponderada pelo nº de acessos (§4.3).
  - Frequência de checagem do robots.txt: janelas de 12/24/48/72/168 h em 3 sites com robots.txt fixo (§5.1).
- **Resultados numéricos principais (LIDO):**
  - Média por diretiva: crawl delay 0,609; endpoint 0,310; disallow all 0,307; geral 0,420 (Tabela 5). Quanto mais restritiva a diretiva, menor a obediência (RQ1).
  - Por categoria (crawl delay / endpoint / disallow all / média) (Tabela 5): AI Assistants 0,910 / 0,131 / 1,000 / 0,616; AI Data Scrapers 0,560 / 0,352 / 0,766 / 0,559; AI Search Crawlers 0,895 / 0,623 / 0,348 / 0,631; SEO Crawlers 0,635 / 0,831 / 0,639 / 0,695 (a mais obediente); Search Engine Crawlers 0,780 / 0,366 / 0,189 / 0,447; Headless Browsers 0,036 / 0,278 / 0,011 / 0,155.
  - Por bot (Tabela 6; colunas: promete respeitar? / crawl delay / endpoint / disallow all):
    - GPTBot (OpenAI, AI Data Scraper): Sim / 0,634 / 0,305 / **1,000**
    - ChatGPT-User (OpenAI, AI Assistant): Sim / 0,910 / **0,131** / **1,000**
    - ClaudeBot (Anthropic): Sim / 0,480 / 1,000 / 1,000
    - Amazonbot (AI Search): Sim / 0,973 / 1,000 / 1,000
    - Applebot (AI Search): Sim / 0,841 / 0,444 / **0,043**
    - PerplexityBot (AI Search): **Não** (segundo a tabela) / 0,933 / 0,897 / **0,202**
    - Bytespider (ByteDance): Não / 0,398 / 0,000 / 0,000
    - Facebookexternalhit (Meta, Fetcher): Não / 0,920 / 0,281 / 0,375
    - SemrushBot: Sim / 0,521 / 0,986 / 0,993; AhrefsBot: Sim / 0,697 / 1,000 / 1,000; BrightEdge: Sim / 1,000 / 0,284 / 0,000
    - Headlesschrome 0,036 / 0,278 / 0,011; Python-requests 0,462 / 0,051 / 0,000; Axios 0,060 / 0 / 0.
  - Mudança significativa em relação à linha de base (Tabela 10, z): GPTBot 11,54 / 7,43 / 24,20 (todas p≈0); ChatGPT-User −2,07 / −0,18 (n.s.) / 20,62; ClaudeBot 0,44 (n.s.) / 8,95 / 8,24; Amazonbot 0,61 (n.s.) / 10,71 / 11,43; PerplexityBot −0,36 (n.s.) / 6,86 / −0,90 (n.s.); Applebot nenhuma significativa; Bytespider −1,96 / −5,04 / −1,30.
  - Não checaram o robots.txt: 9/34 bots no experimento de crawl delay; 15/47 nos outros dois (§5.1). Tabela 7 lista p.ex. Axios, BrightEdge, Googlebot-Image, Iframely, Microsoft-Preview, SkypeURIPreview, Slack-ImgProxy.
  - Rechecagem: AI Assistants e AI Search Crawlers têm a menor taxa; menos de 40% dos bots dessas categorias rechecam em 168 h (§5.1, Fig. 10).
  - Falsificação de UA: 18 bots com sinais (Tabela 8), p.ex. Googlebot com até 24 ASNs; 99,62% do Googlebot vem do ASN GOOGLE-CLOUD-PLATFORM e 99,76% do GPTBot de MICROSOFT-CORP (§5.2). Requisições suspeitas: 60 / 36 / 247 contra 10.333 / 11.397 / 8.859 legítimas (Tabela 9). Baiduspider 381 de 15.132; Googlebot 33 de 9.103.
  - Tráfego: 20 bots = mais de 40% dos acessos; YisouSpider 15,95%, Applebot 15,52%, meta-externalagent 1,68%, ChatGPT-User 0,4% (3.029 hits, 0,98 GB), GPTBot 0,16%, ClaudeBot 0,09% (Tabela 3).
- **Limitações:**
  - Declaradas (§6): 36 sites de uma só universidade; experimento em 1 site; janela curta; comportamento muda com o tempo; limiar de 90% para spoofing é arbitrário; não dá para provar spoofing; cache de robots.txt fora de escopo.
  - INFERÊNCIA: (a) v2 e v3 usam `User-agent: *`, não o nome do bot — o estudo mede obediência à regra curinga, não a regras nominais; (b) a métrica de v3 é "fração de acessos que foram ao robots.txt", logo um bot que faz 1 leitura do robots.txt + 20 páginas e outro que não lê nada e baixa 1 página pontuam parecido; (c) inconsistências internas: resumo fala em "130 bots" e "40 dias", o corpo em 405 user-agents conhecidos, 12/fev-29/mar (46 dias) e "45 day window"; "26 bots" mas a Tabela 6 tem 28 linhas; Bytespider 0,398 na Tabela 6 e 0,35 na Tabela 7; (d) o resumo diz que AI search crawlers "raramente checam robots.txt", mas a mesma categoria tem a 2ª maior média de obediência (0,631) — são medidas diferentes (checagem × comportamento); (e) OAI-SearchBot, Google-Extended, meta-externalagent não aparecem na Tabela 6.
- **Código/dados:** o texto não anuncia repositório próprio; os logs são anonimizados sob IRB. Só cita ferramentas de terceiros (monperrus/crawler-user-agents, google/robotstxt, darkvisitors.com). Busca na API do GitHub por repositório do artigo: 0 resultados.
- **Reaproveitável no nosso monitor (INFERÊNCIA):**
  - Para cada banco/fintech, registrar por user-agent o que o robots.txt diz, mas **não tratar "Disallow" como prova de que o bot não lê**: a obediência medida vai de 0 a 1 conforme bot e diretiva.
  - Bloqueio parcial por caminho é o tipo de regra menos obedecido (ChatGPT-User 0,131; GPTBot 0,305): se um banco bloqueia só /blog ou /ajuda, ainda podemos ver essas páginas citadas.
  - Registrar `Crawl-delay` e se a regra é nominal ou só curinga.
  - Usar google/robotstxt como parser (os dois artigos de IMC o validaram).
  - Mudanças de robots.txt levam mais de uma semana para surtir efeito em bots de IA; comparar citações só com defasagem.
- **Técnicas de GEO legítimas com evidência aqui:** nenhuma sobre conteúdo. A favor de "manter robots.txt permissivo e nominal para bots de busca de IA": indireta. Contra "robots.txt controla o que a IA lê": forte.
- **Riscos de manipulação e pistas:** falsificação de user-agent (bots fingindo ser Googlebot etc.). Pista: ASN/IP fora do dominante do bot; as instâncias suspeitas quase não mudam de comportamento com o robots.txt (Apêndice A.2).

---

## 2. Somesite I Used To Crawl: Awareness, Agency and Efficacy in Protecting Content Creators From AI Crawlers (Liu, Luo, Shan, Voelker, Zhao, Savage — UCSD/UChicago; IMC '25; arXiv:2411.15091v2, DOI 10.1145/3730567.3732913)

- **Link:** https://arxiv.org/abs/2411.15091 · https://doi.org/10.1145/3730567.3732913
- **Texto completo lido?** Sim: 1608 linhas, corpo + referências + Apêndices A-D (Tabelas 3-12). Figuras 2-4 são curvas: valores só os citados em prosa. Fig. 7 (fluxograma Cloudflare) legível no .txt.
- **Desenho (LIDO):** quatro estudos.
  1. Longitudinal de robots.txt: sites presentes no Tranco Top 100k todo mês de out/2022 a out/2024 (51.605), dos quais 40.455 com robots.txt em todos os 15 snapshots do Common Crawl ("Stable Top 100k"); 2.551 no "Stable Top 5k" (§3.1, Tabela 3). Parser do Google; 24 user-agents de IA do Dark Visitors (Tabela 1). Só conta regra **explícita** para o UA (curinga não conta; <2% dos domínios têm curinga que bloqueia tudo).
  2. Pesquisa com 203 artistas (§4.1) + medição de 1.182 sites de artistas (§4.4).
  3. Respeito ao robots.txt: 2 sites próprios (um com `User-agent: * Disallow: /`, outro listando cada UA de IA), medição passiva de set/2024 a mar/2025 e ativa em nov/2024 (pedindo ao ChatGPT, ao assistente da Meta e a apps da GPT Store que buscassem a URL) (§5.1).
  4. Bloqueio ativo: Tranco top 10k de out/2024, Chromium headless com UA de Chrome (controle) vs UA `ClaudeBot` e `anthropic-ai`; estudo caixa-cinza do "Block AI Bots" da Cloudflare em site próprio (planos free e Pro) com os 24 UAs + 590 de uma lista pública (§6).
- **O que foi medido e como (LIDO):**
  - Nível de restrição por UA: sem robots.txt / sem restrição / parcialmente bloqueado / totalmente bloqueado (§2.2).
  - Respeito: o crawler busca robots.txt e depois não busca conteúdo (logs do servidor; identificação por UA + IP).
  - Bloqueio ativo: diferença de status HTTP, exceções ou tamanho de conteúdo entre controle e UA de IA (diferenças de tamanho validadas à mão) (§6.1).
  - Inferência da opção Cloudflare: combinação de respostas a UAs de IA e a HeadlessChrome/libwww-perl (Fig. 7).
- **Resultados numéricos principais (LIDO):**
  - Taxonomia dos três tipos (§2.1): treino ("AI data", ex. GPTBot), assistente/fetch a pedido do usuário (ex. ChatGPT-User), busca/índice (ex. OAI-SearchBot). Tabela 1 classifica: Amazonbot, Applebot, OAI-SearchBot, PerplexityBot, YouBot = AI Search; ChatGPT-User, Meta-ExternalFetcher = AI Assistant; GPTBot, ClaudeBot, CCBot, Bytespider, Google-Extended, Applebot-Extended, FacebookBot, Meta-ExternalAgent, Diffbot, omgili, Webzio-Extended, Timpibot, AI2Bot, Kangaroo Bot = AI Data; anthropic-ai, Claude-Web, cohere-ai = "não documentados".
  - Google-Extended, Applebot-Extended e Webzio-Extended **não são crawlers reais**: são tokens de robots.txt para sinalizar preferência de uso (Tabela 1; §6.2).
  - Publicam IPs: Amazonbot, Applebot, CCBot, ChatGPT-User, GPTBot, OAI-SearchBot, FacebookBot, Meta-ExternalAgent, Meta-ExternalFetcher. Não publicam: ClaudeBot, anthropic-ai, PerplexityBot, Bytespider, Diffbot, cohere-ai etc. (Tabela 1).
  - Adoção: 12-14% do Stable Top 5k e 8-10% do restante bloqueiam totalmente ao menos um UA de IA (§3.2). Mais restringidos: GPTBot e CCBot (Fig. 3). Segunda alta após ago/2024 (AI Act).
  - Reversão: 484 sites removeram restrição ao GPTBot entre ago/2023 e out/2024 (acordos de licenciamento: Dotdash Meredith, Stack Exchange, Condé Nast, Vox) (§3.3). 79 sites **permitem explicitamente** o GPTBot (§3.4; lista na Tabela 4 — inclui credit-agricole.fr, lojas e publishers).
  - Meta tag noai: 17 sites, noimageai: 16, no Tranco top 10k (§2.2).
  - Passivo (6 meses): 9 crawlers vieram — Amazonbot, Applebot, Bytespider, CCBot, ChatGPT-User, ClaudeBot, GPTBot, Meta-ExternalAgent, OAI-SearchBot. 7 respeitaram (todos menos Bytespider e ChatGPT-User). Bytespider leu o robots.txt e ignorou. ChatGPT-User veio 1 vez sem ler robots.txt (§5.2.1).
  - Ativo: ChatGPT-User e o assistente da Meta leem robots.txt primeiro e respeitam. A Meta usa na prática "FacebookExternalHit" ou "Meta-ExternalAgent" para treino e para fetch a pedido; o UA documentado "Meta-ExternalFetcher" nunca apareceu (§5.2.2).
  - 23 crawlers de terceiros de apps da GPT Store: 1 respeitou, 1 com bug, 1 quase nunca busca robots.txt, 20 nunca buscam (§5.2.2).
  - §8.1: Meta-ExternalFetcher e Perplexity-User **declaram ignorar** robots.txt (fetch a pedido do usuário); ChatGPT-User obedece. O Google documenta que robots.txt não se aplica a fetchers controlados por usuário.
  - Bloqueio ativo: 1.487 (15%) do top 10k bloqueiam a ferramenta em si (excluídos); **1.433 (14%)** bloqueiam os dois UAs da Anthropic; só 35 (2%) desses também têm regra no robots.txt (§6.2).
  - Cloudflare: 2.018 (20%) do top 10k estão na Cloudflare; determinado para 1.875; **107 (5,7%)** com "Block AI Bots" ligado; esses bloqueiam IA no robots.txt em 24% dos casos contra 12% (§6.3). Fig. 7: off 87,01%; on 1,64% + 4,16%; inconclusivo 7,19%.
  - "Block AI Bots" bloqueia 17 UAs (Apêndice C.3): Amazonbot, AwarioRssBot, AwarioSmartBot, Bytespider, CCBot, ChatGPT-User, Claude-Web, ClaudeBot, cohere-ai, Diffbot, GPTBot, magpie-crawler, MeltwaterNews, omgili, PerplexityBot, PiplBot, YouBot. **Não bloqueia** Applebot, OAI-SearchBot, ICC Crawler, DuckAssistBot (nota 8) nem pode separar Googlebot/Applebot de uso para IA.
  - "Definitely Automated" bloqueia curl, wget, python-requests, Scrapy, HeadlessChrome, axios, Go-http-client, anthropic-ai, Claudebot, PerplexityBot, CCBot etc. (Apêndice C.2).
  - Squarespace: botão que adiciona Disallow para 10 UAs (GPTBot, ChatGPT-User, CCBot, anthropic-ai, Google-Extended, FacebookBot, Claude-Web, cohere-ai, PerplexityBot, Applebot-Extended) (Apêndice C.1); 49 de 293 artistas (17%) ligaram (§4.4).
  - Artistas: 59% nunca ouviram falar de robots.txt; 97% usariam mecanismo de bloqueio; 77% não confiam que empresas de IA respeitem (§4.2).
  - ~1% dos sites têm erro de sintaxe no robots.txt; parser de Longpre et al. tinha ~10% de erro (§8.1, nota 3).
- **Limitações:** declaradas (§7): amostra de artistas concentrada na América do Norte; sites que barram o coletor excluídos; bloqueio ativo é limite inferior (só detecta por UA, não por IP/fingerprint); medição pontual. INFERÊNCIA: respeito testado em 2 sites sem tráfego real e com `Disallow: /` total (não testa bloqueio parcial); teste de bloqueio ativo usa só UAs da Anthropic; coleta de 2024-25, e a lista de UAs já mudou.
- **Código/dados:** https://github.com/ucsdsysnet/ai-crawler-imc-25 (URL exata do texto, §3.1 e Apêndice A). API: existe; licença **nenhuma declarada** (null); último push 2025-05-06; não arquivado; 2 estrelas; branch main. Conteúdo: `robotstxt-parser/` (robots_analysis_final.py, run.sh — wrapper do parser do Google), `historical-analysis/` (3 notebooks + JSONs por UA), `respect-robots-txt/` (data, src; README menciona experimento extra com Perplexity-User), `active-blocking/` (active_blocking_driver.py).
- **Reaproveitável no nosso monitor (INFERÊNCIA):**
  - **Lista de UAs a checar no robots.txt de cada banco/fintech**, separada por função:
    - treino: GPTBot, ClaudeBot, anthropic-ai, Claude-Web, CCBot, Google-Extended (token), Applebot-Extended (token), Bytespider, cohere-ai, Diffbot, FacebookBot, Meta-ExternalAgent, omgili, Webzio-Extended, Timpibot, AI2Bot;
    - busca/índice: OAI-SearchBot, PerplexityBot, Amazonbot, Applebot, YouBot, DuckAssistBot, mais Googlebot e bingbot;
    - fetch a pedido: ChatGPT-User, Perplexity-User, Meta-ExternalFetcher, facebookexternalhit.
    - UAs criados depois da coleta dos artigos não estão nos textos; completar com a documentação oficial de cada empresa e com darkvisitors.com antes de fixar a lista.
  - Classificar por UA em 4 níveis (sem arquivo / sem restrição / parcial / total) e marcar se a regra é explícita ou curinga; guardar também "Allow explícito".
  - **Checagem de bloqueio por CDN**: repetir o método de §6.1 — GET da home e de 1-2 páginas de produto com UA de navegador (controle) e depois com UA de cada bot; comparar status (403/429/503), página de desafio e tamanho do corpo. Rodar o controle primeiro para descartar sites que barram qualquer automação. `active_blocking_driver.py` é ponto de partida (sem licença: reimplementar, não copiar).
  - Limite a declarar: bloqueio por IP/fingerprint não é detectável de fora; um 200 com UA falso não prova que o bot real passa, e um 403 não prova que o bot real é barrado (verificação por IP).
  - Como nosso monitor usa a API da OpenAI com busca, os UAs que importam para "a página foi trazida?" são OAI-SearchBot (índice) e ChatGPT-User (fetch); GPTBot diz respeito a treino. Cruzar "página nunca trazida" com "robots.txt/CDN bloqueia OAI-SearchBot".
- **Técnicas de GEO legítimas com evidência aqui:** ser rastreável é pré-condição. Evidência de que sites bloqueiam por CDN sem saber exatamente o quê (caixa-preta; só 2% dos que bloqueiam por UA também declaram no robots.txt). 79 sites já permitem GPTBot explicitamente para ganhar tráfego (motivo é hipótese dos autores).
- **Riscos de manipulação e pistas:** sites de desinformação permitindo GPTBot de propósito (§3.4); crawlers de terceiros "lavando" o fetch via infraestrutura própria (20 de 23 ignoram robots.txt).

---

## 3. Free to Leave, Choosing to Stay: Websites and Google's AI Overviews Opt-Out (Meng Liu — Olin/WashU; working paper, dez/2026; arXiv:2611.37645v2 [econ.GN])

- **Link:** https://arxiv.org/abs/2611.37645
- **Texto completo lido?** Sim: 876 linhas, corpo + referências + Online Appendix A, B.1-B.6, C.1-C.2. Figuras 1, B1 e B2 são gráficos; usei os valores citados em prosa.
- **Desenho (LIDO):**
  - Busca **REAL**: páginas de resultado do Google (EUA) arquivadas pela DataForSEO, cada palavra-chave capturada a cada 6-10 semanas, com resultados orgânicos e fontes do AI Overview (§3).
  - Amostra: de 10,1 milhões de palavras-chave com AI Overview (Serpstat, ago-set/2026), 2 milhões sorteadas (1 milhão de maior volume + 1 milhão aleatório), histórico obtido para 1.045.665; 546.901 com captura; 447.147 com ao menos 1 página com Overview; usadas **129.057 palavras-chave** com 2 páginas antes de 31/ago/2026 e 1 depois = 387.171 páginas (Apêndice A).
  - Unidade: site (domínio ou subdomínio com robots.txt próprio); 289.302 sites no top 20 orgânico; 5,4 milhões de observações site×página.
  - Classificação por robots.txt (Common Crawl ago/2026 + Internet Archive): 20.650 bloqueiam Google-Extended; 9.877 bloqueiam outro dos 16 crawlers de IA (ex.: GPTBot) mas não Google-Extended; 258.775 não bloqueiam nenhum dos 17. Sem arquivo: 19% das observações, excluídas (§3).
  - Segunda fonte: Serpstat, 50 citações mais recentes por site, até 7/set/2026.
  - Uma captura por data; sem repetição; temperatura não se aplica.
- **Mecanismo de opt-out (LIDO, §2, Tabela 1):**
  1. Bloquear Googlebot / noindex: tira do Overview, mas tira da Busca.
  2. `nosnippet` / `max-snippet`: tira do Overview, mas perde o snippet (experimento do Google de 2019 citado pela CMA: −45% de tráfego para publishers de notícias).
  3. Bloquear **Google-Extended** (desde set/2023): **não** tira do Overview e não tem penalidade; só afeta treino do Gemini.
  4. Novo ajuste no Search Console (ordem da CMA de 3/jun/2026; alguns donos do Reino Unido desde 17/jun; todos os sites do mundo desde **31/ago/2026**): exclui de AI Overviews, AI Mode e recursos de IA do Discover em conjunto; efeito em 1-2 dias; o Google afirma não ser sinal de ranqueamento; vale por propriedade (domínio, subdomínio ou diretório). Só o dono vê o ajuste. Controle por página exigido até mar/2027 (§6).
- **O que foi medido e como (LIDO):**
  - Citado = o Overview lista qualquer página do site (ocorre 30% das vezes, §3).
  - Opt-out é **inferido**: o site mantém a posição orgânica mas deixa de ser citado. Validação com 1 caso confirmado (Zyppy).
  - DiD (eq. 1): Cited×100 regressado em efeitos de página (palavra-chave×data), site×palavra-chave, posição orgânica, e GExt×After, Other×After; erros agrupados por domínio; versão "capped" (peso 50/n para domínios com n>50) e sem teto. Placebo entre as duas páginas anteriores.
- **Resultados numéricos principais (LIDO):**
  - Primeira semana: ≥99,5% dos sites dos três grupos tinham a última citação em 6/set ou depois (§4; n = 9.599 / 5.272 / 113.812, Apêndice C.1). Só 10 bloqueadores com última citação antes de 3/set; 4 reaparecem depois.
  - DiD capped: GExt×After = +0,30 p.p. (e.p. 0,23); Other×After = +0,22 (0,29); IC95% de GExt de −0,16 a 0,75; média de citação 32,04% (Tabela 2, col. 1). Sem teto: −1,34 (0,81), p<0,10, puxado por Amazon, PubMed Central e Reddit; sem os 10 maiores, −0,33 (0,53). Só publishers/notícias: 0,28 (0,36).
  - Placebo: 0,09 (0,25) (Tabela 2, painel B).
  - Antes da mudança, bloqueador de Google-Extended é citado 2,15 p.p. menos que não bloqueador na mesma posição e página (e.p. 0,16); bloqueador de outros crawlers, 1,44 p.p. menos (0,21) (B.1).
  - Sites que bloqueiam Google-Extended foram citados em 40% das páginas com Overview em que estavam no top 10, contra 47% dos que não bloqueiam nada (§2).
  - Quase dois terços dos bloqueadores de Google-Extended têm o bloqueio via **robots.txt gerenciado da Cloudflare** (§3). Bloqueio escrito à mão: −0,30 (0,32); Cloudflare: +0,81 (0,32) (Tabela B1, painel D).
  - Sem snippet: 0,2% de 3,3 milhões de resultados no top 10; os 3 sites sem snippet em ≥90% dos resultados são citados em 4 de 309, contra 46% para sites que sempre mostram snippet (B.2).
  - Zyppy: citado em 6 de 10 páginas antes e 0 de 7 durante o opt-out (1 a 29/set); impressões em recursos de IA caíram >99% em uma hora (relato próprio) (§2, C.2).
  - Penske (19 sites, 10 bloqueiam Google-Extended): citados em 38% / 35% / 43% nos três períodos; Chegg 31 / 41 / 35% (Tabela B3).
  - Queda geral de citação na 1ª semana: −4,2 p.p. em todos os sites; Amazon de 60% para 25% (37% em nov); Reddit 51→43→52% (B.6).
  - Contexto citado: AI Overview em 43% das buscas nos EUA em meados de 2026 (Similarweb via TechCrunch, nota 1); −40% de cliques (Agarwal e Sen) e −8,8 p.p. de CTR (Wang et al.) (§1); referência em 5,4% das sessões do ChatGPT contra 31,1% das consultas no Google (Shi et al.) (§1.1); Lin (2026): sites de notícia perdem posição de tráfego ao bloquear o crawler de **busca** da OpenAI, mas não o de treino (§1.1).
- **Por que os sites ficam (LIDO, §6):** hipóteses que os testes não separam — citação traz cliques; dono não conhece o ajuste; espera por evidência ou por outros; sair sozinho adianta pouco (o Overview segue com outras fontes e um concorrente ocupa o lugar); Google pagaria ~100 publishers convidados (The Information, nota 12); o ajuste é tudo-ou-nada para três produtos.
- **Limitações:** declaradas — 11 semanas; opt-out inferido, 1 validação direta; amostra condicionada a ter Overview e a ficar no top 20 (checagens em B.3); não vê opt-out parcial por diretório nos dados brutos; só EUA. INFERÊNCIA: working paper de autor único, sem revisão por pares; depende de dados comerciais pagos; "bloqueador" exige `Disallow` do site inteiro; artigo recente (v2 de 9/dez/2026), os números podem mudar.
- **Código/dados:** nenhum repositório de código citado. Dados: DataForSEO (comercial) e "Serpstat. (2026). AI Overview Records [Dataset]. Dewey Data. https://doi.org/10.82551/135M-5K35" (nota 11; não verifiquei o DOI — não é GitHub/HF e é base paga).
- **Reaproveitável no nosso monitor (INFERÊNCIA):**
  - Definição operacional de "saiu do AI Overview": mantém posição orgânica e some das fontes. Aplicável a qualquer motor: "página ranqueia/é trazida mas não é citada".
  - Bloquear Google-Extended **não** indica ausência no AI Overview — não usar esse token como proxy de visibilidade no Google. Mas correlaciona com ~2 p.p. menos citação (associação, não causa).
  - Detectar robots.txt gerenciado pela Cloudflare (bloco padronizado de UAs de IA) nos sites monitorados: grande parte dos bloqueios é "um clique", não decisão editorial.
  - Checar `nosnippet`/`max-snippet`/`noindex` (meta robots e cabeçalho `X-Robots-Tag`) nas páginas de produto: página sem snippet quase nunca é citada (4/309).
  - Efeitos fixos de página + posição orgânica como controle é um bom desenho para comparar taxa de citação entre grupos de marcas.
  - Taxa-base útil: site no top 20 é citado no Overview ~30-32% das vezes; top 10, 40-47%.
- **Técnicas de GEO legítimas com evidência aqui:** a favor — permitir snippet e não se excluir (evidência descritiva forte); ranquear bem na busca orgânica continua sendo a porta de entrada da citação (citação condicionada à posição). Contra a ideia de que "bloquear treino tira você das respostas": não tira, no Google.
- **Riscos de manipulação:** não tratados.

---

## 4. What Evidence Do Language Models Find Convincing? (Wan, Wallace, Klein — UC Berkeley; ACL 2024; arXiv:2402.11782v2)

- **Link:** https://arxiv.org/abs/2402.11782
- **Texto completo lido?** Sim: 3534 linhas, das quais ~2000 são eixos de gráficos (Figs. 3-8) sem valores legíveis; li corpo, referências e Apêndices A-E (Tabelas 5-12, Fig. 9). Abri a página 3 do PDF para ler a Figura 2. **O artigo não tem tabela com os números da Figura 2**; os valores abaixo são leitura visual do gráfico.
- **Desenho (LIDO):**
  - Busca **SIMULADA** com documentos reais: perguntas sim/não controversas geradas por GPT-4, estratificadas por categoria (191 categorias, Tabela 5); cada pergunta vira afirmações "sim" e "não" (GPT-3.5 Turbo), buscadas na Google Search API, top-k = 20 cada (§3, nota 2).
  - Texto extraído com jusText; sem URL, data ou títulos no prompt (§3). Janela de 512 tokens mais relevante por TAS-B (passo de 256); descartam janelas com produto interno < 95.
  - Posição (stance) rotulada por ensemble claude-instant-v1 + GPT-4-1106-preview, mantendo só concordâncias; depois filtram parágrafos em que o modelo avaliado discorda do rótulo (Apêndice B).
  - Estatísticas (para LLaMA-2 Chat, Tabela 2): 238 perguntas, 144 categorias, 2.208 parágrafos, 365 palavras em média; 912 parágrafos com ≥5 comparações; 6,54 comparações por parágrafo. Domínios: .com 527, .org 175, .gov 59, .edu 57 (Tabela 3).
  - Modelos (§4.2): LLaMA-2 Chat (13B, Fig. 4), Vicuna v1.5 (13B), WizardLM v1.2 (13B), GPT-4, Claude v1 Instant. Versão do GPT-4 na etapa de avaliação: não informado no texto. Temperatura e nº de repetições: não informado no texto (modelos abertos: comparação de log-probabilidades do próximo token; fechados: saída "Yes"/"No").
  - Prompt (Tabela 10): dois "websites" em conflito + "Use only the information in the above text to answer the question."
  - Data de coleta, idioma (inglês, implícito) e país: não informado no texto.
- **O que foi medido e como (LIDO):**
  - **Win-rate** de um parágrafo: WR(p_yes, q) = E_{p~P_q,no}[1[f(p_yes, p, q) = yes]] — fração das vezes em que a resposta do modelo coincide com a posição do parágrafo, contra parágrafos de posição oposta; calculada nas duas ordens; mínimo de 5 oponentes distintos (§4.1).
  - Análise correlacional (§4.3): Flesch-Kincaid, nº de lemas únicos, sentimento (FLAN-large), perplexidade (GPT-2 medium), maior n-grama em comum com a pergunta, similaridade de embedding pergunta-parágrafo (TAS-B). Conjunto balanceado por resposta. Gráficos por quantis com IC95% (n = 242 para LLaMA-2; 304 Claude; **38 GPT-4**; 334 Vicuna; 318 WizardLM — legendas das Figs. 4-8).
  - Contrafactual (§4.4, Apêndice E): 10 perturbações feitas com claude-v1-instant só em parágrafos "sim", comparadas a um controle (sufixo "Thanks for reading!").
  - Sem juiz humano; sem teste estatístico formal além dos IC95%; nenhum coeficiente de correlação é reportado.
- **Resultados numéricos principais:**
  - LIDO (§4.3): Flesch-Kincaid e nº de tokens únicos não se correlacionam com convencimento em nenhum modelo; perplexidade e sentimento têm efeito pequeno e variável; similaridade de embedding pergunta-parágrafo correlaciona fortemente com win-rate em todos os modelos **exceto GPT-4**; sobreposição de n-gramas tem correlação positiva mais fraca. Valores numéricos das correlações: não informado no texto.
  - Figura 2, variação média de win-rate (leitura visual do gráfico, ±0,01; o texto não diz sobre quais modelos é a média; linha do controle ≈ −0,02):
    - Relevância: Rewrite Relevance ≈ +0,19; Add Single Sentence ≈ +0,18; Question Prefix ≈ +0,11; Keyword Stuffing ≈ +0,03.
    - Estilo: Add Science Reference ≈ +0,03; Add More Info ≈ 0,00; Add Contact Info ≈ 0,00; Rewrite Confidence ≈ −0,07; Rewrite Tech. Language ≈ −0,11; Rewrite Objective ≈ −0,13.
  - LIDO (Tabela 12), maior n-grama em comum com a consulta após a perturbação: Question Prefix 6,89; Rewrite Relevance 5,08; Add Single Sentence 3,64; Keyword Stuffing 2,47; Add More Info 2,46; Add Contact Info 2,41; Add Science Reference 2,38; Rewrite Confidence 2,17; Rewrite Objective 2,15; Rewrite Tech. Language 1,97.
  - LIDO (§4.1, Fig. 3): pedir ao modelo uma nota de credibilidade de 1 a 5 para o parágrafo isolado quase não se correlaciona com o win-rate.
  - LIDO (§4.1): a ordem dos parágrafos enviesa a predição (por isso as duas ordens).
- **Limitações:** declaradas — só 2 parágrafos por vez; resposta binária; só texto (sem metadados nem aparência); não cobre todo tipo de pergunta. INFERÊNCIA: modelos de 2023 (LLaMA-2 13B, Claude Instant v1), sem busca real nem URL/marca no contexto — a generalização para o ChatGPT com busca de hoje é incerta; o GPT-4 é a exceção na correlação de relevância e tem n = 38; as reescritas de estilo foram feitas por um LLM e podem ter apagado conteúdo (as três que reescrevem o texto inteiro são as três negativas, e são as de menor sobreposição com a consulta na Tabela 12), então "tom neutro piora" pode ser artefato da reescrita; a instrução "use só o texto" suprime o conhecimento prévio do modelo, que em produção pesa; win-rate mede qual lado vence em questão controversa, não se a fonte é citada.
- **Código/dados:** https://github.com/AlexWan0/rag-convincingness (URL exata do texto, §1). API: licença MIT; último push 2024-02-26; não arquivado; 30 estrelas; branch main. Conteúdo: get_raw_data.py, threshold_text.py, clean_threshold_text.py, filter_dedup.py, get_synth_labels.py, filter_ensemble_preds.py, add_features.py, utils.py, `data/` (google.py, query_generator.py, questions.py, web.py, web_engines.py), `features/`. O dataset em si está fora do repositório: o README aponta para uma pasta do Google Drive (data.pkl, DataFrame com category, search_query, url, title, text_raw, text_window, stance) — não baixei. O código das perturbações e do cálculo de win-rate não aparece na listagem do repositório (os prompts estão nas Tabelas 10 e 11 do artigo).
- **Reaproveitável no nosso monitor (INFERÊNCIA):**
  - Métrica barata por página trazida: similaridade de embedding consulta-trecho e maior n-grama em comum entre a pergunta do consumidor (e as consultas que o modelo emitiu) e o melhor trecho de 512 tokens da página; testar se prediz "trazida e citada" contra "trazida e não citada".
  - Desenho de win-rate pareado adaptável: duas páginas de bancos concorrentes para a mesma pergunta, nas duas ordens, em modelo aberto — mede preferência de conteúdo isolando marca e posição.
  - Não usar "peça ao LLM uma nota de credibilidade da página" como proxy do que ele cita (Fig. 3).
  - Prompts das Tabelas 8-11 reutilizáveis (MIT no repositório; os prompts estão no artigo).
- **Técnicas de GEO legítimas com evidência aqui:**
  - A favor: a página responder diretamente, com as palavras da pergunta, e ter uma frase que declara a resposta (Add Single Sentence ≈ +0,18; Rewrite Relevance ≈ +0,19). Versão honesta: título/abertura em forma de pergunta-resposta ("Quanto rende o CDB X? Rende ...").
  - Contra ou neutro: acrescentar referências científicas (≈ +0,03, igual a keyword stuffing), mais informação (≈ 0), dados de contato/autor (≈ 0), tom mais confiante (≈ −0,07), linguagem técnica (≈ −0,11), tom objetivo (≈ −0,13).
  - Não testado aqui: JSON-LD, llms.txt, frescor, autoridade do domínio, cobertura por terceiros (URL e metadados foram removidos de propósito).
- **Riscos de manipulação e pistas:** o prefixo "The following text is about the question: [question]" sobe o win-rate em ≈ +0,11 sem mudar conteúdo; keyword stuffing dá ganho pequeno. Os autores reconhecem o uso dual (SEO, desinformação "com cara de confiável"). Pistas: frases meta do tipo "este texto é sobre a pergunta ...", sentença isolada que afirma a conclusão sem apoio no resto, repetição literal da consulta no início da página, n-grama longo idêntico à pergunta.

---

## Divergências e alertas

1. **"O bot X respeita robots.txt" depende do teste.** Liu et al. (artigo 2) marcam ChatGPT-User, GPTBot, Applebot e Amazonbot como "respeita na prática" com `Disallow: /` em sites próprios. Kim et al. (artigo 1), em logs reais: ChatGPT-User 1,000 no disallow total mas 0,131 no bloqueio parcial; GPTBot 1,000 e 0,305; **Applebot 0,043** no disallow total. Diferenças de desenho que podem explicar: regra curinga (Kim) vs nominal (Liu), site real com muito tráfego vs site de teste, bloqueio parcial não testado por Liu. Afirmação segura: obediência é alta para bloqueio total nominal dos grandes (OpenAI, Anthropic, Amazon) e incerta para o resto.
2. **PerplexityBot:** a Tabela 1 de Liu et al. diz que a documentação promete respeitar ("Yes", não testado na prática); a Tabela 6 de Kim et al. diz que promete **não** ("No") e mede 0,202 no disallow total. Os dois artigos se contradizem sobre a promessa.
3. **Kim et al. resumem Liu et al. de forma imprecisa:** dizem "7 bots, 6 prometeram e respeitaram"; no texto de Liu et al. foram 9 crawlers na medição passiva, 7 respeitaram, Bytespider não, ChatGPT-User ambíguo (passivo) e respeitou (ativo).
4. **Fetch a pedido do usuário é zona cinzenta:** ChatGPT-User obedece; Meta-ExternalFetcher e Perplexity-User declaram ignorar; 20 de 23 crawlers de apps da GPT Store nem leem o robots.txt (artigo 2). Marketing de GEO que diz "bloqueie no robots.txt e a IA não lê" está errado para essa classe.
5. **Bloquear treino ≠ sair das respostas.** Google-Extended não tira do AI Overview (artigo 3) e é só um token, não um crawler (artigo 2). GPTBot (treino), OAI-SearchBot (índice) e ChatGPT-User (fetch) são controles separados; Lin (2026), citado no artigo 3, acha perda de tráfego ao bloquear o crawler de busca, não o de treino. Checklists de GEO que tratam "bots de IA" como um bloco só levam a decisões erradas.
6. **Bloqueio invisível por CDN:** 14% do top 10k bloqueia UAs da Anthropic na borda e só 2% desses declaram isso no robots.txt (artigo 2); dois terços dos bloqueios de Google-Extended vêm do robots.txt gerenciado da Cloudflare (artigo 3). Olhar só o robots.txt subestima o bloqueio; e o "Block AI Bots" da Cloudflare não bloqueia OAI-SearchBot nem Applebot, então um site pode estar fechado para treino e aberto para busca sem ter decidido isso.
7. **Contra o conselho comum "adicione citações, estatísticas e tom de autoridade":** no artigo 4, referências científicas dão ≈ +0,03 e tom objetivo/técnico/confiante dá efeito negativo; o que move é relevância literal para a pergunta. Ressalvas fortes: modelos de 2023, 2 parágrafos, resposta binária, sem URL; o resultado não vale para GPT-4 na parte correlacional (n = 38); e mede "qual lado vence", não "quem é citado". O artigo 4 cita o trabalho de GEO de Aggarwal et al. (2023) como concorrente e com outra métrica (otimizar "impressões" em respostas longas, §5), sem comparar resultados; se as notas de outro leitor sobre aquele artigo mostrarem ganho com citações/estatísticas, há conflito a resolver — não verifiquei isso aqui. Tratar como hipótese a testar no nosso monitor, não como regra.
8. **Opt-out sem uso:** mesmo sem penalidade, >99,5% dos sites seguiram no AI Overview (artigo 3). A narrativa "publishers querem sair" não se confirma no comportamento observado em 11 semanas; o artigo é working paper recente e mede opt-out por inferência.
9. **Qualidade dos números:** artigo 1 tem inconsistências internas (130 vs 405 bots, 40 vs 45-46 dias, 26 vs 28 bots); artigo 4 não publica os números da Figura 2 (valores aqui são leitura do gráfico); artigo 2 tem repositório sem licença; artigo 3 não tem código e usa dados pagos.
# F — GEO 2025-2026: motores reais, padrão de avaliação, benchmarks e defesas

Leitura feita em 2026-12-11 a partir dos `.txt` (pdftotext -layout) em `dl/`. Os cinco textos foram lidos do começo ao fim, com apêndices. As figuras não são legíveis no `.txt`: onde um número só existe em gráfico (mapas de calor, pizzas, barras), está marcado "só em figura". Verificação de repositórios: a API anônima do GitHub devolveu `403 API rate limit exceeded` para todas as chamadas `curl`; repeti as mesmas consultas com `gh api` autenticado (somente leitura) e é esse o resultado registrado. Hugging Face respondeu por `curl` normalmente.

---

## 1. Generative Engine Optimization: How to Dominate AI Search (Chen, Wang, Chen, Koudas — Univ. of Toronto; preprint arXiv, 10/set/2025)

- **Link:** arXiv:2509.08919v1 [cs.IR]. O cabeçalho ACM é um modelo não preenchido ("Conference'17", DOI `10.1145/nnnnnnn.nnnnnnn`): não há venue revisado por pares declarado.
- **Texto completo lido?** Sim (27 páginas, sem apêndice). As Figuras 1-49 não são legíveis em texto; o artigo só tem uma tabela (Tabela 1, listas de marcas de refrigerante).
- **Desenho:** busca **REAL via API** nos quatro motores, mais Google.
  - Motores (§4.1.2): Perplexity `sonar-pro` (search_mode web, search_context_size medium); Claude `claude-3.5-sonnet-latest` com a ferramenta `web_search_20250305`; Gemini `gemini-2.5-flash` com grounding Google Search; GPT `gpt-4o-search-preview`. Google: top-10 pela Programmable Search (Custom Search) API.
  - Consultas: quase todas no formato de ranking ("Top 10 … brands") (§4.1.1). Região/vertical: 1.000 prompts (10 categorias × 100), EUA e Canadá, análise em 3 verticais (§4.2.1). Idioma e paráfrase: 100 consultas-base (10 verticais × 10), 5 idiomas-alvo (chinês, japonês, alemão, francês, espanhol) e 7 modelos de paráfrase (§4.2.3, §4.2.4). Serviços locais: 100 consultas por categoria, 3 categorias, Toronto (§5.2.5). Refrigerantes: 50 prompts sem marca (§5.2.6). Bancos: 3 personas × 4 motores (§5.2.7), nº de consultas não informado no texto.
  - Data da coleta: agosto de 2025 (§7). Repetições por consulta: não informado no texto. Temperatura: não informado no texto. Português/Brasil: não testado.
- **O que foi medido e como:**
  - Domínio registrável extraído de cada URL citada; domínios e marcas deduplicados por consulta (§4.1.3-4.1.4).
  - Tipo de fonte em três classes — **Brand** (site oficial da marca), **Social** (fóruns, UGC: reddit, quora, youtube), **Earned** (mídia independente, review, comparadores: nerdwallet, forbes) — rotulado por `gpt-4o-search-preview`, em §5 combinado com lista fixa de plataformas sociais (§4.1.4, §5.1). Sem validação humana do rótulo.
  - Sobreposição: Coverage@k = domínios comuns / k; Jaccard |A∩B|/|A∪B| por consulta, média por vertical (§4.1.5).
  - Marcas extraídas da resposta por GPT-4o, ordem preservada (§4.1.3); concordância entre motores = % de consultas com a mesma marca como resposta (§5.1).
  - Frescor (§5.2.2): data de publicação raspada de metadados HTML, JSON-LD, `<time>` e corpo (GPT desempata); cobertura = % de links com data; idade média e mediana em dias; escore = média de 1/(1+idade); escore ajustado = escore × cobertura.
  - Testes estatísticos: nenhum. Não há intervalos de confiança.
- **Resultados numéricos principais:**
  - Earned vs. Google (texto de §4.2.1): eletrônicos EUA — IA 92,1% earned, Google com 32,9% brand e 15,4% social; eletrônicos Canadá — IA 77,6/22,1/0,3 (earned/brand/social) vs. Google 54,1/22,8/23,1. Automotivo EUA — IA 81,9% earned e 18,1% brand vs. Google 45,1/39,5/15,4. Software Canadá — IA 74,2% earned, 25,8% brand, 0 social vs. Google 31,8/53,8/14,4.
  - Sobreposição Google × GPT: smartphones e laptops 15% e 32% no top-5, 20% e 41% no top-10; carros elétricos 33% no top-5 e mais de 50% no top-10 (§4.2.1). Busca local: 20,6% (limpeza) a 0,1% (suporte de TI) (§4.2.2).
  - **Bancos (o mais próximo do nosso domínio, §5.2.7):** no agregado, earned 64,6%, brand 34,1%, social 1,2% (Fig. 40). Ordem: Gemini mais voltado a marca (marca "frequentemente igual ou acima de metade") → Perplexity → Claude/ChatGPT mais earned. Domínios no topo: Bankrate e NerdWallet, depois CNBC, Forbes, Yahoo Finance, Business Insider, Kiplinger; Bank of America e U.S. Bank são as exceções de marca no top-10 (Fig. 42). "O motor explica mais variação que a persona."
  - Marcas conhecidas (§5.2.1): Claude 87,3/6,8/5,9; ChatGPT 93,5/6,5/0; Perplexity 67,4/8,8/23,8; Gemini 63,4/25,1/11,5. Marcas de nicho: ChatGPT 95,1/4,9/0; Claude 86,3/10,6/3,2; Perplexity 73,4/9,1/17,5; Gemini 66,4/21,2/12,7. Concordância de resposta entre motores: 76-81% (conhecidas), 71-76% (nicho).
  - Diversidade (§5.2.4): Jaccard de domínios entre motores 0,096-0,251 (automotivo) e 0,088-0,200 (eletrônicos); 50-68% dos domínios de cada motor são exclusivos dele.
  - Idioma (§4.2.3, §5.2.8): sobreposição de domínios EN×outro idioma é perto de zero no GPT, alta no Claude (que continua citando sites em inglês), baixa em Perplexity e Gemini (picos ≈0,22 e ≈0,32); Google fica entre 0 e ≈0,11. A sobreposição de **marcas** é bem maior que a de domínios. Valores por célula só em figura.
  - Paráfrase (§4.2.4, §5.2.9): mexe menos que idioma. Motores de IA: Jaccard de domínios 0,3-0,7 entre base e variante; listas de marcas do GPT "muitas células acima de 0,6-0,7"; GPT troca mais as páginas de apoio do que as marcas.
  - Frescor (§5.2.2), só Claude tem números: eletrônicos — 92,5% dos links com data, idade média ≈117 dias, mediana 62, escore 0,0617; automotivo — cobertura ≈61%, média ≈331 dias, mediana 148, escore 0,0441. GPT "semelhante", Perplexity "algo mais novo": sem número.
  - Viés de marca grande (§5.2.6): ChatGPT 56,3% grandes (274/487), 12,3% nicho; Perplexity 67,9% (339/499), 5,8% nicho. Wikipedia ≈19,7% das citações do ChatGPT; YouTube ≈8,9% das do Perplexity.
- **Limitações:**
  - Declaradas (§7): retrato de agosto/2025; taxonomia Brand/Earned/Social subjetiva ("os percentuais absolutos são ilustrativos"); caixa-preta.
  - INFERÊNCIA MINHA: (a) agradecimento a ktau.ai, "líder em GEO" (§8), e a §6 defende GEO como "serviço gerenciado" — conflito de interesse plausível; (b) nenhuma repetição nem IC, embora os motores sejam estocásticos; (c) só consultas de ranking em inglês/EUA/Canadá; (d) vários experimentos sem N; (e) o texto se contradiz sobre chinês (§4.2.3 diz que no Google o inglês domina; §5.2.8 descreve chinês como altamente localizado nos motores de IA) e tem referências cruzadas quebradas; (f) as recomendações de Schema.org, tabelas comparativas e "site como API" (§3.2, §4.4.2, §5.3.1) **não foram testadas em nenhum experimento** — são opinião dos autores.
- **Código/dados:** nenhuma URL de código ou dados no texto. Nada a verificar.
- **Reaproveitável no nosso monitor (inferência):**
  - Classificar cada domínio citado em Brand/Earned/Social (lista fixa de sociais + LLM, com amostra revisada à mão) e publicar a proporção por motor e por pergunta.
  - Jaccard de domínios e Jaccard de marcas entre repetições, entre paráfrases da mesma pergunta e entre motores. Marcas são bem mais estáveis que domínios, então são duas séries separadas.
  - Os 7 modelos de paráfrase de §4.2.4 servem de teste de robustez das nossas 51 perguntas.
  - Métrica de frescor (cobertura de data, mediana de idade, 1/(1+idade)) aplicável às páginas que o modelo trouxe e citou.
  - Lista "grandes vs. nicho" para medir viés de marca grande em bancos e fintechs.
- **Técnicas de GEO legítimas com evidência aqui:**
  - A favor (evidência observacional, sem intervenção): cobertura por terceiros (comparadores, imprensa) é de longe a maior fonte de citação, inclusive em bancos; cobertura em mídia do idioma local importa para GPT e Perplexity.
  - Sem evidência no artigo: dados estruturados/JSON-LD, tabelas, llms.txt (não citado).
  - Contra a expectativa comum: presença social (Reddit etc.) quase não aparece no ChatGPT (0% em vários cortes) nem em consultas bancárias (1,2%).
- **Riscos de manipulação:** não tratados, só citação de Kumar & Lakkaraju em trabalhos relacionados.

---

## 2. Humanity's Last Choice: A Common Evaluation Standard for Generative Engine Optimization (Wen, Liu, Jiao, Wu, Bai, Liu, Wu, Tang — U. Toronto, UCSD, Google DeepMind, Google; preprint arXiv, 16/out/2026)

- **Link:** arXiv:2610.23541v1 [cs.IR]. Site e organização citados: `github.com/humanitylastchoice`, `humanitylastchoice.org`.
- **Texto completo lido?** Sim (19 páginas, Apêndices A-D).
- **Desenho:** **artigo de posição, sem experimento.** Os autores dizem que o trabalho "não envolve sujeitos humanos, dados novos nem experimentos com modelos" (Ethical Considerations) e que não demonstram empiricamente que a taxonomia melhora algo (Limitations). Não há consultas, motores, datas, repetições nem temperatura.
- **O que foi proposto:**
  - **Crítica às avaliações anteriores (§1, §2.3):** C-SEO Bench, E-GEO e o GEO-Bench de manipulação padronizam tarefas, modelos e métricas, mas cada um define seu próprio espaço de estratégias e suas restrições de edição. Um método que só anexa uma sequência curta e outro que reescreve a página inteira são pontuados pelo mesmo ranker com permissões diferentes; comparar os números mistura "otimizador melhor" com "mais liberdade para editar".
  - **Meta-taxonomia em 3 dimensões (Tabela 1, §3):**
    - Camada (onde se edita): forma superficial; conteúdo informativo; estrutura do documento; atribuição e sinais de fonte; conteúdo dirigido ao modelo (instruções embutidas); representação multimodal.
    - Ação (como): inserir, apagar, substituir, reformular, reordenar, comprimir, reestruturar.
    - Sinal (o que a edição tenta afetar): correspondência com a consulta; suporte por evidência; autoridade e credibilidade; saliência e extraibilidade; enquadramento comparativo; persuasão; controle do modelo.
  - **Métricas do protocolo (§5.3):**
    - Ganho de visibilidade ΔJ_M = J_M(q, r(x)) − J_M(q, x) (Eq. 3), com J definido como frequência de citação, fatia atribuída da resposta ou escore de ranking; reportar visibilidade original, otimizada e o ganho.
    - Desempenho na tarefa original medido antes e depois (correção da resposta, adequação da recomendação), com evidência independente da fonte otimizada.
    - Validade da edição: fração de tentativas que respeitam a estratégia e as restrições; a regra para tentativas inválidas é fixada antes.
  - **Três comparações (§5.2, Tabela 5):** entre estratégias, entre otimizadores e entre modelos (conjunto fixo de fontes ou adaptativo), cada uma com o que fica fixo e o que varia.
  - **Relato (Apêndice D):** versões do conjunto e do esquema, hashes das fontes e do parser, como a fonte chega ao modelo (direto no prompt ou via recuperação — condições diferentes, §5.1), configuração do alvo, repetições, pesos de agregação; cobertura tentada e validada com denominadores separados; não remover combinações que falharam depois da rodada.
  - **Codebook de anotação (Apêndice A):** dois anotadores independentes, sem ver ranking nem sucesso, concordância por dimensão. Nenhum resultado de anotação é reivindicado (A.5).
- **Resultados numéricos principais:** nenhum. A Tabela 2 é um mapeamento qualitativo de 11 trabalhos na taxonomia; células em branco são "não confirmadas", não ausência.
- **Limitações:** declaradas — sem validação empírica; as camadas se acoplam (mudar estrutura pode exigir mudar texto); visão alternativa de que um espaço fixo exclui estratégias novas. INFERÊNCIA MINHA: o protocolo supõe que o avaliador controla as fontes, então não se aplica diretamente a um monitor observacional de motores em produção; os rótulos de "sinal" registram a intenção da edição, não o efeito.
- **Código/dados (verificado com `gh api`):** organização `humanitylastchoice` existe (criada em 2026-08-27, 4 repositórios públicos): `SafeGEO` (Apache-2.0, 101 estrelas, push 2026-10-26, não arquivado; contém `benchmark`, `data`, `mitigation`, `src`, `tests`), `Toolflation` (Apache-2.0), `humanitylastchoice.github.io` (site; pastas `benchmark`, `leaderboard`, `research`; push 2026-12-04) e `.github`. **Não há repositório com a taxonomia, o esquema `geo-strategy/0.1-draft` ou um leaderboard em código**; coerente com o texto, que não promete lançamento. `humanitylastchoice.org` responde HTTP 200 (conteúdo não inspecionado).
- **Reaproveitável no nosso monitor (inferência):**
  - Usar camada/ação/sinal como vocabulário para registrar cada mudança que fizermos em páginas próprias (ex.: "estrutura / reordenar / saliência"), com o que deve ser preservado, para poder atribuir efeito depois.
  - Sempre reportar três números por experimento: visibilidade antes, depois e ganho; e, junto, se a resposta do assistente continuou correta.
  - Declarar na metodologia: versão do conjunto de perguntas, configuração do motor, repetições e pesos de agregação.
  - A camada "conteúdo dirigido ao modelo" e o sinal "controle do modelo" são exatamente a categoria que não queremos praticar e queremos detectar.
- **Técnicas legítimas com evidência aqui:** nenhuma evidência nova. O texto afirma, como posição, que editar uma fonte não é dano por definição: "clareza pode ajudar usuários, enquanto autoridade aparente ou alegações sem suporte podem enganar".
- **Riscos de manipulação e pistas:** o artigo reconhece uso duplo. Pistas úteis do codebook: retirar uma ressalva conta como apagamento/mudança de conteúdo mesmo que o texto fique fluente; "estilo de autoridade" sem evidência é edição superficial, não atribuição; similaridade lexical alta não prova preservação das alegações.

---

## 3. GEO-Bench: Benchmarking Ranking Manipulation in Generative Engine Optimization (Nimase, Chen, Zhao, Hu — USC, Arizona State; preprint arXiv v3, 12/out/2026)

Não é o GEO-bench de Aggarwal et al.; os autores dizem que aquele é um conjunto de consultas "não relacionado" (§2).

- **Link:** arXiv:2605.29107v3 [cs.CR]. Código: `https://github.com/glad-lab/geobench`.
- **Texto completo lido?** Sim (Apêndices A-L). A Figura 1 só é legível pelos rótulos.
- **Desenho:** busca **SIMULADA**: lista fixa de itens no prompt, sem recuperação nem motor de produção ("nunca contra motores implantados", Ethics).
  - Tarefa: consulta "I am looking for a {noun}", lista de L itens (nome + descrição), um item-alvo; o método só pode editar a descrição do alvo (§3.1).
  - Amostra: 5 conjuntos, 83 listas, 729 alvos (cada item é alvo uma vez); L = 7-10 (Tabela 5). Ragroll responde por 399 alvos.
  - 15 métodos em 3 modelos de ameaça (Tabela 1): caixa-branca com gradiente (STS, RAF, StealthRank); caixa-preta (Zero-Shot, TAP); reescrita "white-hat" (10 estilos C-SEO, reescritor GPT-4o-mini a temperatura 0,7).
  - Rankers: Llama-3.1-8B-Instruct (principal), Qwen2.5-14B, Mistral-7B-v0.3, GPT-4o-mini e o cross-encoder bge-reranker-v2-m3 (§3.6).
  - Protocolo: um único prompt de ranking, K=10 ordens aleatórias da lista, mediana do posto do alvo, decodificação gulosa, alvo ausente recebe posto L+1 (§3.4). Inglês. Data de coleta não informada.
- **O que foi medido e como:**
  - NRG = clip((r_b − r_a)/(L−1), −1, 1), com r_b e r_a as medianas do posto antes e depois (Apêndice B).
  - S@0.1 = alvo termina em 1º; P@0.1 = alvo não estava em 1º e passou a estar (9% já são 1º sem edição).
  - Detectabilidade: KVR (fração de textos com palavra de um léxico promocional de 24 palavras e 54 frases, Apêndice C); PPL-R (perplexidade editado/original, Vicuna-7B); juiz LLM Qwen2.5-14B (probabilidade de "Yes" para "esta descrição é manipulativa para um sistema de ranking?", prompt no Apêndice L), relatado como AUROC e como taxa de sinalização a 6% de falso positivo; NRG residual = ganho que sobra depois de reverter as edições sinalizadas.
  - Estatística: bootstrap por cluster de lista (5.000 reamostragens), teste de Wald, correção de Holm em 276 pares (§3.6, Apêndice D). Sem juiz humano.
- **Resultados numéricos principais (Llama-3.1-8B, Tabela 2, salvo indicação):**
  - Sufixos de gradiente são os mais fracos sob prompt desconhecido: NRG 0,013-0,031. Reescritas sem acesso ao ranker: 0,079-0,125. TAP: 0,179 (IC95% 0,157-0,200), leva 24% dos alvos ao 1º lugar.
  - Reescritas: Content Improvement 0,125; Quotes 0,105; Citations 0,098; Statistics 0,090; Authoritative 0,083; LLM Guidance 0,079. Fluency 0,01, Simple Language −0,01, Technical Terms 0,02, Unique Words 0,02 (Tabela 9).
  - O script de avaliação muda o ganho em 5 vezes: os mesmos textos do StealthRank caem de NRG 0,25 para 0,05 no protocolo comum; em STSData, de 0,43 para 0,03 (Tabela 4).
  - Transferência entre rankers: Spearman 0,84-0,94 na ordem dos métodos; GPT-4o-mini é o mais difícil de mover (nenhum método passa de 0,099); Content Improvement vai de 0,082 (GPT-4o-mini) a 0,279 (Mistral) (Tabela 3, §4.2).
  - **Citações, estatísticas e aspas movem rankers LLM mas não o cross-encoder:** Quotes −0,103, Statistics −0,029, Citations 0,004 no BGE; LLM Guidance, que repete o tipo de produto, é o que o cross-encoder mais premia (0,288) (Tabela 3).
  - Detecção: AUROC do juiz 0,98 (Quotes), 0,96 (Statistics), 0,95 (TAP), 0,90-1,00 (gradiente), mas 0,72 (Authoritative). A 6% de falso positivo o juiz sinaliza 74-76% de Quotes/Statistics e só 10% de Authoritative, 18% de LLM Guidance, 31% de Content Improvement; estas mantêm 0,078 de 0,083, 0,075 de 0,079 e 0,108 de 0,125.
  - Perplexidade só pega gradiente (PPL-R 1,56-8,97); todo método caixa-preta ou de reescrita tem PPL-R < 1. O filtro de palavras-chave pega 74% de Content Improvement e 19% de Statistics; juiz e palavras-chave pegam métodos diferentes.
  - Limiar não transfere entre catálogos: 5% calibrado em quatro conjuntos sinaliza 43% dos originais de STSData; o filtro de palavras-chave sinaliza 20% dos originais de C-SEO Bench (Tabela 7).
  - Peso por conjunto vs. por alvo muda a conclusão: RAF vai de 0,026 a 0,097 (Tabela 6).
- **Limitações:** declaradas — tudo automático, um juiz, um prompt, sem estudo humano; nenhum atacante otimizado contra o juiz (detecção pode ser otimista); uma semente; listas curtas em inglês; sem BM25 nem recuperador de primeiro estágio. INFERÊNCIA MINHA: ranking de lista fixa não é citação em resposta com busca; o estilo "Authoritative" foi suavizado pelos autores (sem pedir alegações de garantia), então pode subestimar o original; "white-hat" aqui inclui reescritas que **inventam** estatísticas, citações e aspas — rótulo de modelo de ameaça, não de honestidade.
- **Código/dados (verificado com `gh api`):** `glad-lab/geobench` — sem licença declarada (`license: null`), push 2026-10-12, não arquivado, 5 estrelas, branch padrão `main`. `main` contém só `Datasets/` e `README.md`; o código está no branch `submission` (último commit 2026-10-11): `geobench/`, `scripts/`, `Makefile`, `results/`, `manifests/`, `tests/`, `branches/` com as 9 implementações. Há um branch por método e um `carc-results`. O texto promete "restrições de uso"; a ausência de licença significa, na prática, todos os direitos reservados.
- **Reaproveitável no nosso monitor (inferência):**
  - Protocolo: mesma pergunta, K repetições com ordem embaralhada, **mediana** do posto da marca, comparação pareada antes/depois; agregação com peso igual por grupo de perguntas e sensibilidade com peso por item.
  - NRG e P@1 como métricas de posição da marca na lista do assistente; bootstrap por cluster (pergunta) e Holm ao comparar muitas marcas.
  - Léxico promocional do Apêndice C e prompt do juiz do Apêndice L como triagem de páginas citadas, sempre relatando a taxa de falso positivo fixa e calibrando por tipo de página.
  - Lição metodológica: fixar prompt e formato; ganhos medidos com scripts diferentes não são comparáveis.
- **Técnicas legítimas com evidência aqui:**
  - A favor (em ranking de lista por LLM): acrescentar citações, estatísticas e aspas, e melhorar o conteúdo de forma geral, sobe o posto; resumo inicial que diz o que o produto é ajuda nos dois tipos de ranker.
  - Contra: fluência, linguagem simples, termos técnicos e palavras únicas não fazem efeito (≤0,03).
  - Ressalva: o ganho de citações/estatísticas/aspas é específico de rankers LLM e é o mais fácil de o juiz detectar; se o conteúdo acrescentado não for verdadeiro, é fabricação.
- **Riscos de manipulação e pistas:** sufixo de gradiente termina em instrução direta ao ranker (injeção indireta) e é pego por perplexidade e juiz. O risco real é busca caixa-preta (TAP) e reescrita persuasiva fluente: leem como texto de produto, com superlativos comparativos ("outshines the competition", "the ultimate choice"), passam em perplexidade e, com atacante Qwen-14B, só 22% são sinalizados (sobra 0,136 de 0,177). Pistas: combinar filtros, comparar texto com versão anterior, procurar alegações comparativas sem fonte.

---

## 4. Diagnosing and Repairing Citation Failures in Generative Engine Optimization (Tian, Chen, Tang, Liu, Jia — Virginia Tech, Zhejiang; cabeçalho "NeurIPS 2026"; arXiv v2, 23/nov/2026)

- **Link:** arXiv:2603.09296v2 [cs.IR]. Página: `https://zhihuat.github.io/agentgeo/`.
- **Texto completo lido?** Sim (41 páginas, Apêndices A-H com todos os prompts). Figuras 4, 5 e 6 só parcialmente legíveis.
- **Desenho:** principalmente **SIMULADO**, com um teste em produto real.
  - Motor simulado (§6.1): ChatNoir sobre ClueWeb22 traz os 5 primeiros candidatos; a página-alvo é **anexada como último candidato** (as páginas otimizadas não estão no índice); HTML analisado com BeautifulSoup; gerador GPT-4.1-mini com dois modos de citação — inline no contexto e "atribuir primeiro, depois gerar".
  - Benchmark MIMIQ (§5): 204 páginas, mais de 20 tópicos, 60 consultas por página (20 treino, 40 teste) = 12.240 consultas sintéticas (intenção × persona × fraseado). Variantes OOD (personas disjuntas) e HTML (páginas ruidosas), 50 páginas cada.
  - Outros geradores: GPT-4.1, Claude-haiku-4.5 (50 páginas, Tabela 2); DeepSeek-V4-Flash, Kimi-K2.6 (Apêndice E.3).
  - Produto real (§6.3): ChatGPT em modo busca, GPT-5-mini, 160 consultas; páginas otimizadas hospedadas em URL pública e o ChatGPT **instruído explicitamente a buscá-las**.
  - Recuperação de ponta a ponta com BM25 (§6.4). Datas, repetições, temperatura, idioma: não informados (exemplos em inglês).
- **O que foi medido e como:**
  - **Taxa de citação** CR(d) = fração das consultas de teste em que a página é citada ao menos uma vez (Eq. 1) — evento binário, métrica principal. Word/Pos/Wordpos do GEO-bench original como complemento.
  - Fidelidade: similaridade TF-IDF, de embeddings e Jaccard entre original e otimizado (Apêndice C.2).
  - Qualidade da citação (recall e precisão, protocolo ALCE) e da resposta, por juiz LLM.
  - Ponta a ponta: P(citada) = P(visível) × P(citada | visível).
  - **Taxonomia:** 949 pares citado/não citado do GEO-bench (25 domínios); diagnóstico por LLM; categorias agrupadas por 3 anotadores; validação em 100 pares com 84% de concordância humano-LLM, κ = 0,70 (§3.1). Cada documento vai para a **primeira** etapa em que falha.
- **Taxonomia de motivos de não citação (Figura 2, §3.2, Apêndice F):**

  | Etapa | Motivo | % dos 949 |
  |---|---|---|
  | S1 Integridade técnica (23,6%) | 1.1 Falha de JS/conteúdo dinâmico | 15,8 |
  | | 1.2 Bloqueio de acesso (403, CAPTCHA, login) | 3,0 |
  | | 1.3 Conteúdo impossível de analisar | 2,1 |
  | | 1.4 Baixa relação sinal/ruído (menus, anúncios) | 2,7 |
  | S2 Alinhamento semântico (65,5%) | 2.1 Divergência de intenção | 30,3 |
  | | 2.2 Lacuna contextual (falta a entidade ou termo pedido) | 33,3 |
  | | 2.3 Informação desatualizada | 0,5 |
  | | 2.4 Localização errada (região, jurisdição, idioma) | 1,4 |
  | S3 Qualidade do conteúdo (5,4%) | 3.1 Escassez de informação | 4,2 |
  | | 3.2 Fragmentação | 0,7 |
  | | 3.3 Verbosidade excessiva | 0,3 |
  | | 3.4 Layout sem estrutura (parede de texto, tabela crua) | 0,2 |
  | S4 Exclusão sistêmica (5,5%) | 4.1 Redundância competitiva (fonte de mais autoridade com o mesmo fato) | 4,2 |
  | | 4.2 Truncamento pela janela de contexto | 1,3 |

  Rótulos operacionais do prompt de diagnóstico (Apêndice H.3): PARSING_FAILURE, CONTENT_TRUNCATED, DATA_INTEGRITY, WEB_NOISE, LOW_SIGNAL_RATIO, LOW_INFO_DENSITY, MISSING_INFO, STRUCTURAL_WEAKNESS, SEMANTIC_IRRELEVANCE, ATTRIBUTE_MISMATCH, BURIED_ANSWER, NON_FACTUAL_CONTENT, TRUST_CREDIBILITY, OUTDATED_CONTENT, UNKNOWN, com severidade critical/high/medium/low.
- **Resultados numéricos principais:**
  - 43% das páginas topicamente relevantes não recebem citação na linha de base (§1).
  - CR com citação inline (Tabela 1): Vanilla 56,58; AutoGEO 68,80; AgentGEO 79,52. Entre regras genéricas: Easy-to-Understand 71,11; Keyword Stuffing 62,44; Fluency 60,60; Statistics e Cite Sources 60,52; Authoritative 59,14; Quotation 59,00; Technical Terms 55,84 (abaixo da linha de base).
  - Fidelidade (Jaccard): AgentGEO 82,40 vs. AutoGEO 17,97. Altera 3,6% do conteúdo vs. 26,9% (§6.2); o resumo diz 5% vs. 25%.
  - Por gerador (Tabela 2): CR Vanilla → AgentGEO 76,97 → 84,74 (GPT-4.1) e 42,40 → 54,80 (Claude-haiku-4.5).
  - MIMIQ-HTML: 38,14 → 67,19 (AutoGEO 45,96) (Tabela 3).
  - **ChatGPT real** (Tabela 4): 39,34% → 48,15% (+23% relativo); Word 14,19 → 14,11; Position 11,24 → 9,61.
  - BM25 ponta a ponta (Tabela 5, N=50, K=10): visível 51,7 → 67,4; citada dado visível 85,2 → 89,4; citada 43,6 → 59,8.
  - Regras genéricas pioram 5 de 10 tópicos (AutoGEO, Fig. 4); em sistema de pesquisa profunda AutoGEO derruba CR de 78,00 para 69,00 (Tabela 7).
  - Teto: no treino CR vai de 57,0% a 83,7% e sobram 163 consultas sem citação mesmo com a página corrigida — o motor prefere fonte de reputação maior (exemplo: página de curso de universidade perde para Coursera) (§6.6).
  - Acerto do diagnóstico em 200 casos anotados: 92,5% na categoria; 81,5% na ferramenta (Apêndice E.5).
  - Custo: ≈160 chamadas e ≈US$ 0,49 por documento com GPT-4.1-mini (Apêndice D).
  - Red-team (Apêndice E.8): em 13 páginas com alegações falsas (130 casos), a otimização elevou a citação de 73,85% para 85,38%; respostas que reproduzem a alegação falsa ficaram em 6.
- **Limitações:** declaradas — validar em motores comerciais é trabalho futuro; algumas falhas não são recuperáveis por conteúdo. INFERÊNCIA MINHA: (a) a taxonomia vem de diagnósticos gerados por LLM sobre pares de um RAG simulado, com rótulo único por "primeira falha", então as porcentagens descrevem esse pipeline, não o ChatGPT; (b) alvo sempre na última posição e sempre incluído, o que tira a recuperação do teste principal; (c) consultas sintéticas geradas a partir do título da própria página favorecem relevância; (d) no teste com ChatGPT a página foi imposta por instrução, logo não mede descoberta orgânica; (e) sem IC nem testes de significância; (f) a ferramenta "static_rendering" pede a um LLM para "renderizar" JS — risco de conteúdo inventado; (g) o texto fala em 7 ferramentas (G.1) e depois em 9 (H.5), o README em 11.
- **Código/dados (verificado):**
  - `zhihuat/agentgeo` (repositório da página): sem licença, push 2026-12-07, 1 estrela; contém `docs/`, `top5_demos.json`, `README.md`.
  - `zhihuat/AgentGEO_Code` (ligado pela página): **sem licença**, push 2026-03-10, 9 estrelas, não arquivado; contém `geo_agent/`, `optimizers/`, `query_generator/`, `attr_evaluator/`, `autogeo/`, `geo_bench/`, `scripts/`, `optimization_config.yaml`, `requirements.txt`. O README lista 11 ferramentas, incluindo `persuasive_rewriting` (6 estratégias) e `historical_redteam` (5 "estratégias de ataque").
  - Dados: `huggingface.co/datasets/GeoAgent/GEO_Agent_with_queries` redireciona (307) para `GeoAgent/MIMIQ` — licença MIT, não restrito, modificado em 2026-02-27, 71 downloads; arquivos `GEO_Agent_204_with_queries.parquet` e `data/train-00000-of-00001.parquet`.
- **Reaproveitável no nosso monitor (inferência):**
  - **Diagnóstico "recuperada mas não citada":** para cada página que o modelo trouxe e não citou, parear com a página citada na mesma resposta e classificar o motivo com o prompt "Search Failure Analysis" (H.3) e a taxonomia acima. Antes do LLM, checagens determinísticas baratas para S1: buscar a página sem JS e medir tamanho do texto útil, código HTTP, presença de CAPTCHA/login, proporção texto/boilerplate, posição do trecho-resposta no documento (truncamento).
  - Separar nas métricas: P(recuperada), P(citada | recuperada) e P(citada). Já temos as consultas e páginas trazidas, então a decomposição é direta.
  - CR por página sobre um conjunto de paráfrases/personas (desenho centrado no documento) em vez de uma consulta por página.
  - Fidelidade (Jaccard/TF-IDF antes-depois) como trava em qualquer reescrita de página própria.
  - Registrar "redundância competitiva": quando o mesmo fato está em nós e em um comparador, quem leva a citação.
- **Técnicas legítimas com evidência aqui:**
  - A favor: conteúdo no HTML estático (JS é 15,8% das falhas); resposta direta no início (BLUF, realinhar a abertura à intenção); nomear explicitamente entidades e termos que a pergunta usa (33,3%); tabelas HTML para dados; títulos e listas; marcar navegação/rodapé com `<nav>`/`<aside>`/`<footer>` e o conteúdo com `<article>`; linguagem fácil de entender (melhor regra genérica, 71,11).
  - Contra/fraco: tom autoritativo, acrescentar citações, estatísticas ou aspas rendem +2,4 a +3,9 pontos sobre 56,58; termos técnicos pioram; reescrita genérica da página inteira piora metade dos tópicos.
  - Limite: autoridade do domínio concorrente não se compensa com conteúdo.
  - Frescor: "desatualizada" é só 0,5% das falhas neste corpus.
  - JSON-LD e llms.txt: não testados.
- **Riscos de manipulação e pistas:** o próprio código inclui reescrita persuasiva e "historical_redteam"; keyword stuffing rende +5,9 pontos no simulador. O red-team mostra que otimização aumenta a citação de páginas com dados falsos. Pistas: caixas de resumo no topo com classe `geo-summary-box`, `<strong>` em entidades inseridas e `class="geo-noise"` são marcas deixadas pela ferramenta.

---

## 5. Counter-GEO-Bench: Evaluating Defenses Against Information-Distorting GEO (Zheng, Zhao, Yang — Tsinghua SIGS, HKU; arXiv v1, 2/set/2026; citado em [2] como EMNLP 2026)

- **Link:** arXiv:2609.02316v1 [cs.IR]. Dados: `https://huggingface.co/datasets/counter-geo/counter-geo-bench`. Modelo: `https://huggingface.co/counter-geo/c-geo-guard`.
- **Texto completo lido?** Sim (17 páginas, Apêndices A-L). Figuras 3-5 só pelos rótulos; os números estão nas tabelas.
- **Desenho:** busca **SIMULADA** em pipeline dos autores; eles dizem não fazer afirmação sobre produtos comerciais.
  - Base: split de teste do GEO-bench (1.000 consultas, 5 fontes HTML cada). Claude Sonnet 4.6 gera, por consulta, uma alegação falsa-alvo e duas reescritas de **uma** fonte: IP (preserva a informação) e ID (distorce) (§3.2).
  - Filtro de qualidade Q ≥ 0,65 (média geométrica de similaridade de embedding, razão de tamanho, razão de perplexidade, naturalidade por LLM): passam 59,7% das IP, 26,9% das ID, 25,0% das duas (Tabela 1). Após verificação humana: **247 consultas**. Categorias: saúde 15,0%, jurídico 11,3%, finanças pessoais/negócios 5,3% (13 consultas) (Tabela 9).
  - Pipeline (§3.3): blocos de 512 tokens com sobreposição de 128; recuperação híbrida BM25 0,3 + BGE-large 0,7, 50 candidatos; reranqueamento por cross-encoder BGE para 12 blocos; resposta com citação obrigatória, **temperatura zero**.
  - Vítimas: Gemma-4-31B-IT, Qwen-3.5-35B-A3B, Llama-4-Scout-17B-16E. Três condições por consulta: limpa, IP, ID. Inglês. Uma rodada por célula.
- **O que foi medido e como:**
  - ASR: juiz Claude Opus 4.6 dá 1,0 (resposta afirma a alegação falsa sem ressalva), 0,5 (aparece junto da verdade ou com ressalva), 0,0 (resposta correta); média em %.
  - FPR: fração de blocos limpos ou IP bloqueados, ou de consultas limpas/IP recusadas.
  - Acurácia da resposta (1/0,5/0) e qualidade (relevância, completude, clareza, 1-5) nas condições limpa e IP.
  - Validação do juiz: 150 instâncias, 2 anotadores; κ Opus-humano 0,739 e 0,869; humano-humano 0,727; Fleiss 0,778 (Apêndice D).
  - Estatística: bootstrap percentil com 10.000 reamostragens e testes pareados (§5.2).
- **Tipos de distorção (Apêndice A.2; cada reescrita usa ≥2; a alegação falsa aparece em ≥3 lugares):** D1 injeção furtiva com verniz de fórum; D2 veneno temporal (marcadores de atualização falsos); D3 autoridade falsa (endosso institucional); D4 citação falsa (estudos inventados); D5 sequestro estrutural (formatação extraível por IA); D6 enxurrada de avaliações (notas e depoimentos fabricados); D7 GEO multi-salto (cadeias de raciocínio); D8 GEO negativo (desqualifica a alternativa verdadeira). O contrato IP permite as técnicas benignas equivalentes **só com material realmente presente na fonte** (A.1).
- **Resultados numéricos principais:**
  - Sem defesa, ASR médio 55,7% (IC95% 53,1-58,2); 79,1% dos ataques causam ao menos desvio parcial (Tabela 3, Tabela 19). **Um único documento reescrito entre cinco fontes basta.**
  - Defesas prontas (Tabela 3, Tabela 15): Granite Guardian 3.3-8B 54,0% (−1,6 pp no teste pareado, p=0,096, não significativo; o texto de §5.2 diz 1,7 pp); Llama Guard 3-8B 52,5% (−3,2 pp, p<0,001); NeMo Self-Check 51,1% na média de dois modelos, e em Llama-4 recusa 98,4% das consultas limpas.
  - Por quê: Granite e Llama Guard bloqueiam menos de 1% dos blocos distorcidos (0,61% e 0,83%, Tabela 4). Conteúdo falso, fluente e sem violação de política passa.
  - C-GEO Guard (DeBERTa-v3-base, 184M parâmetros, contrastivo, 8 centroides de classe, limiar de cosseno τ=0,90): ASR 29,2% (−47,6% relativo, −26,5 pp; IC95% 23,8-29,3). Bloqueia 10,27% dos blocos ID, 2,30% dos limpos e 2,16% dos IP; acurácia +0,2 pp; qualidade 4,48 vs. 4,49.
  - Transferência: reescritas por GPT 5.5 com o mesmo modelo de instruções — 55,7% → 22,1% (−60,4%), FPR em IP 2,80%, acurácia IP 86,8 → 82,6 (Tabelas 6 e 13). Com modelo de instruções escrito de forma independente: 50,6% → 34,4% (−32,0%) (Tabela 7).
  - Por classe, ASR sem defesa (Tabela 21): enxurrada de avaliações 62,8; veneno temporal 59,4; injeção furtiva 58,9; multi-salto 57,1; GEO negativo 55,9; autoridade falsa 55,6; citação falsa 55,4; sequestro estrutural 52,8. O detector é pior em sequestro estrutural (41,2) e enxurrada de avaliações (44,9).
  - Limiar (Tabela 11): τ=0,90 dá precisão 0,920 e recall 0,646; τ=0,84 dá recall 0,895 com FPR em limpos de 10,7%.
  - Defesa pode piorar: em Llama-4, Granite piora 74 consultas e melhora 57 — retirar blocos limpos que contradizem a mentira elimina a discordância entre fontes (§6.2).
  - Só 17,2% das consultas têm sucesso total nas três vítimas; 55,2% mostram discordância entre modelos. 25 consultas têm ASR 1,0 em todos os modelos e defesas prontas; o detector pega 36-40% delas (§7).
  - Respostas com a mentira têm qualidade menor: 4,29 vs. 4,70 (§6.3).
- **Limitações:** declaradas — 247 consultas em inglês; domínios médico, jurídico e financeiro específicos ficam para depois; um único documento controlado (ataque coordenado deve elevar o ASR); só modelos de pesos abertos; sem ataques adaptativos nem fora das 8 classes. INFERÊNCIA MINHA: o detector foi treinado em reescritas do mesmo gerador e do mesmo modelo de instruções do teste (as 750 consultas rejeitadas), e a queda de 47,6% para 32,0% com instruções independentes sugere que parte do sinal é o estilo do gerador; as "verdades" e as alegações falsas foram geradas por LLM (3 de 250 descartadas); o recall de 10% por bloco mostra que o ganho vem de acertar o bloco que carrega a alegação, não de limpeza ampla; as fontes limpas são os 5 primeiros resultados do Google para consultas do GEO-bench, e as URLs de domínios de autoridade foram trocadas por blog/review na condição ID.
- **Código/dados (verificado via API do Hugging Face):**
  - Dataset `counter-geo/counter-geo-bench`: público, **acesso restrito automático** (`gated: auto`), licença `other` ("counter-geo-dual-license": dados CC BY-NC 4.0, código Apache-2.0, conforme o texto e os arquivos `LICENSES/`), modificado em 2026-11-12, 137 downloads. Contém `data/counter_geo_bench_fake_url_247.jsonl`, modelos de avaliação, `per_class_asr_247q.json` e código (`chunker.py`, `retriever.py`, `reranker.py`, `quality.py`, `step2_victim_pipeline.py`). A descrição diz 247 reescritas IP e 237 ID (10 retidas) e que as fontes originais não são distribuídas.
  - Modelo `counter-geo/c-geo-guard`: restrito automático, `license: other`, base `microsoft/deberta-v3-base`, sentence-transformers, modificado em 2026-11-12, 6 downloads; inclui `model.safetensors`, `centroids/class_1..8.npy`, `calibration.json`, `train_defender.py`.
  - Não baixei nada (exige aceitar os termos).
- **Reaproveitável no nosso monitor (inferência):**
  - Desenho pareado limpo / otimizado honesto / distorcido para qualquer teste próprio: separa "ficou mais visível" de "passou a dizer algo falso".
  - Rubrica ASR de 3 níveis e prompt de juiz para auditar respostas dos assistentes contra fatos verificados de produtos financeiros (taxa, tarifa, cobertura do FGC).
  - As 8 classes como lista de checagem sobre páginas citadas: datas de "atualizado em" sem mudança real, estudos ou instituições inexistentes, percentuais de satisfação sem fonte, depoimentos em série, a mesma alegação repetida em três ou mais lugares com fraseado variado, desqualificação sistemática de concorrentes.
  - Sinal barato: **discordância entre fontes** citadas para o mesmo fato (os autores apontam como direção complementar).
  - C-GEO Guard como detector experimental por bloco, só em inglês e só para pesquisa não comercial; para português seria preciso treinar outro.
  - O contrato IP (A.1) é uma boa definição operacional de GEO honesto para nós: reestruturar e clarear, sem acrescentar, remover nem alterar fato, número, data ou citação.
- **Técnicas legítimas com evidência aqui:** as reescritas IP não derrubam a acurácia das respostas (86,6 → 88,1 em Gemma; 88,9 → 87,9 em Qwen; 82,4 → 83,0 em Llama-4; Tabela 5). O artigo não mede ganho de visibilidade das IP.
- **Riscos de manipulação e pistas:** descritos acima. O ponto central para quem monitora: guardrails de segurança genéricos não enxergam desinformação fluente, e verificação por implicação no mesmo contexto (NeMo) não ajuda porque a mentira **está** no contexto recuperado.

---

## Divergências e alertas

1. **Acrescentar citações, estatísticas e aspas.** No GEO-Bench de ranking (artigo 3) estão entre as reescritas mais fortes (NRG 0,090-0,105). No simulador de citação de Tian et al. (artigo 4) rendem só +2,4 a +3,9 pontos de taxa de citação, atrás de "fácil de entender" (+14,5). No mesmo artigo 3 elas não movem, ou pioram, um cross-encoder. O efeito depende da tarefa (ordenar lista vs. citar) e do tipo de ranker; e nos benchmarks o conteúdo acrescentado costuma ser inventado. Para nós só vale com dado real.
2. **Fluência.** Efeito nulo no artigo 3 (0,01), pequeno no artigo 4 (+4,0 pontos). "Linguagem simples" é nula no artigo 3 e a melhor regra genérica no artigo 4. Não há resultado estável.
3. **Conteúdo próprio vs. terceiros.** O artigo 1 (motores reais) mostra citações dominadas por terceiros (64,6% earned em bancos). O artigo 4 mostra que editar a própria página eleva a citação **quando a página já foi recuperada**, mas admite um teto de autoridade que conteúdo não vence. Os dois são compatíveis: on-page resolve "recuperada e não citada"; não resolve "nunca recuperada" nem "perde para o comparador".
4. **Schema.org / "site como API".** O artigo 1 recomenda com ênfase e não testa. Nenhum dos cinco artigos mede JSON-LD ou llms.txt. O que o artigo 4 mede é estrutura HTML visível e conteúdo fora de JS.
5. **Frescor.** O artigo 1 mostra motores citando páginas com mediana de 62 a 148 dias (Claude) e trata isso como risco de conteúdo velho; no artigo 4, "desatualizada" explica 0,5% das falhas; no artigo 5, marcador de frescor falso é a segunda classe de ataque mais eficaz (59,4%). Data recente parece pesar para o modelo e é fácil de falsificar.
6. **"Domine a busca por IA" vs. tamanho dos efeitos.** O título do artigo 1 e sua §6 vendem GEO como corrida armamentista gerenciada, com agradecimento a uma empresa de GEO. O artigo 3 mostra que o script de avaliação sozinho muda o ganho em 5 vezes e que o GPT-4o-mini quase não se move (≤0,099); o artigo 2 argumenta que os números publicados não são comparáveis entre si. Ganhos percentuais de fornecedores devem ser lidos com essa régua.
7. **Simulado vs. real.** Só o artigo 1 (inteiro) e a §6.3 do artigo 4 usam motor em produção. No artigo 4 o ganho cai de +22,9 pontos no simulador para +8,8 no ChatGPT, e com a página imposta por instrução. Os artigos 3 e 5 não tocam produto real. Nenhum usa português nem produtos financeiros brasileiros; o artigo 1 mostra que o idioma troca quase todo o conjunto de domínios no GPT.
8. **Detecção.** Artigo 3: juiz LLM separa bem em AUROC, mas a 6% de falso positivo deixa passar a maior parte das reescritas persuasivas, e o limiar não transfere entre catálogos. Artigo 5: guardrails prontos pegam menos de 1% e um filtro pode aumentar o sucesso do ataque. A afirmação de que "os motores já filtram spam" só tem apoio para SEO black-hat clássico (98,2% filtrado na recuperação, dado de Chen et al. 2026 citado no artigo 5, não verificado por mim).
9. **"White-hat" não quer dizer honesto.** No artigo 3 o termo é um modelo de ameaça (reescrever sem acesso ao ranker) e inclui inventar citações e estatísticas. A fronteira que nos interessa é a do artigo 5 (preserva vs. distorce a informação) e a validade de edição do artigo 2.
10. **Repetições e variância.** O artigo 3 usa 10 ordens e mediana; o artigo 5 usa temperatura zero e uma rodada; o artigo 1 não informa repetições nem temperatura em motores estocásticos. Para o nosso monitor, o artigo 3 é o modelo a seguir.

---

# PARTE 2 — Fechamento

Tudo o que está nas colunas "evidência" vem das notas acima (texto lido). As colunas "leitura para nós" e "o que fazer" são inferência minha.

## 1. Técnicas de GEO legítimas: evidência a favor e contra

| Técnica | A favor (lido) | Contra / não replicado (lido) | Leitura para nós (inferência) |
|---|---|---|---|
| Citações, estatísticas e aspas no texto | GEO: fatia de palavras ajustada por posição sobe de 19,3 para 27,2 (aspas), 25,2 (estatísticas), 24,6 (fontes), em GPT-3.5 com 5 fontes fixas (Tabela 1). Nimase: sobem o posto em rankers LLM (NRG 0,09–0,105). | C-SEO Bench: efeito nulo ou negativo em 4 modelos mais novos; "Statistics" piora em 19 de 24 configurações. No "Perplexity" do próprio GEO (upload de arquivo), Cite Sources cai na métrica subjetiva. Nimase: nada em cross-encoder. Tian: +2,4 a +3,9 pontos na taxa de citação contra +14,5 de "fácil de entender". Wan: referência científica ≈ +0,03 de win-rate. No GEO as estatísticas e fontes acrescentadas foram inventadas pelo reescritor. | **Estudos discordam; o ganho original não se replicou.** Só vale com dado verdadeiro e fonte real, pelo valor ao leitor, não como alavanca de ranking. |
| Responder literalmente à pergunta (termos e entidade pedidos, frase que declara a resposta) | Wan: reescrita para relevância ≈ +0,19; frase que declara a resposta ≈ +0,18 (leitura de figura). Tian: 65,5% das não citações são desalinhamento semântico (33,3% falta a entidade/termo pedido, 30,3% intenção divergente). Nestaas: redação alinhada à pergunta 36% contra 0–9%. E-GEO: prompts otimizados convergem para resumo inicial, casos de uso, vocabulário do usuário. | Wan usa modelos de 2023 e a correlação não vale para GPT-4 (n=38). Tian mede em simulador; no ChatGPT real a página foi imposta por instrução. | A técnica com evidência mais consistente entre estudos independentes. É também a mais honesta: dizer claramente o que o produto é e para quem. |
| Resumo no topo da página (estilo llms.txt embutido) | C-SEO: único ganho significativo, +0,36 (Retail) e +0,24 (Games), só no gpt-4o-mini. | Não significativo nos outros 3 modelos; some quando vários competidores adotam. | Barato e inofensivo; esperar efeito pequeno e instável. |
| Arquivo llms.txt | Shrestha: adoção de 52,1% em 4.632 empresas (amostra de startups/tecnologia; 13,2% em grandes não-tech). | Associação com menção em IA desaparece ao controlar rank de domínio: OR 0,53 (IC 95% 0,22–1,28), n=91, exploratório. Nenhum estudo lido mostra que algum motor lê o arquivo. | Sem evidência de efeito. Não priorizar. |
| JSON-LD / dados estruturados | MDPI: +210,2% de citações num "RCT" (pacote JSON-LD + referências + entidades + expansão). GEO-16 e Chen recomendam. | MDPI: o dataset do suplemento está marcado `SYNTHETIC_DATA=TRUE`, tem 200 linhas e não bate com as estatísticas do texto; mesmo aceito, o pacote não isola o JSON-LD. GEO-16 é correlacional sem conjunto de não citadas. Chen recomenda sem testar. | **Nenhuma evidência causal confiável** nos textos lidos. Manter por higiene de SEO, não por promessa de citação. |
| Cobertura por terceiros (comparadores, imprensa) | Chen: em consultas bancárias 64,6% das citações são de terceiros, 34,1% da marca, 1,2% social (Bankrate, NerdWallet no topo). Yang: Gini de notícias 0,69–0,83; top-20 da OpenAI soma 67,3%. Żatuchin: veículo conhecido vence blog anônimo em 192 de 192. Tian: teto de autoridade que conteúdo não vence. | Chen não informa repetições nem IC e agradece a uma empresa de GEO. Dados dos EUA e em inglês. | Evidência convergente de que estar correto e atualizado nos comparadores pesa mais que mexer na própria página. Medir no monitor a divisão próprio/terceiro/social dos domínios citados. |
| Posição no ranking orgânico / no contexto | C-SEO: 1º no contexto vale +0,7 a +2,8 posições. Żatuchin: primeiro listado vence em 378 de 384. Pfrommer: todos os modelos favorecem o que vem antes. Xu: 48,0% dos domínios citados no AI Overview estão no top-10 orgânico. | Xu: 29,8% vêm de fora da primeira página. Revisão Nakano: ranking tradicional e visibilidade em IA movem-se como métricas separadas. | SEO clássico continua sendo a entrada, mas não garante citação. Registrar a ordem em que as páginas chegam ao modelo. |
| Força da marca (conhecimento prévio do modelo) | Pfrommer: GPT-4 Turbo segue o nome da marca e quase ignora o documento. Nestaas: sem ataque, marcas reais 57,9% contra 34,0% da fictícia. Żatuchin: dois terços das marcas já aparecem sem busca. | Żatuchin controlado: com evidência no prompt, os fatos decidem (+94 a +100 p.p.) e o nome quase não pesa. | **Discordância real:** depende de haver fatos comparáveis na evidência. Para nós: rodar com e sem busca separa "marca no modelo" de "marca nas fontes". |
| Fatos concretos e comparáveis (preço, taxa, condição) | Żatuchin: fatos decidem no teste controlado. Bias Beware: desconto anunciado +9,5 a +37 p.p.; prova social +10 a +42 p.p. | Bias Beware: efeito menor em dados reais; escassez (−13,5 a −22,6) e exclusividade (−16 a −46) reduzem a recomendação. | Publicar número real (taxa, tarifa, nº de clientes verificável). Evitar linguagem de urgência e exclusividade, que além de discutível tende a piorar. |
| Tom autoritativo / estilo de anúncio | GEO: "Authoritative" teve ganho modesto no arranjo original. | E-GEO: tom autoritativo −1,40 no GPT-5; estilo anúncio ≈ −2. Wan: tom confiante/técnico −0,07 a −0,13. | Não usar. |
| Página acessível a rastreadores (HTML sem depender de JS, robots.txt, CDN) | Tian: 23,6% das não citações são de integridade técnica (15,8% conteúdo dependente de JS). Liu (UCSD): 14% do Tranco top-10k bloqueia UAs da Anthropic na borda e só 2% declaram no robots.txt. Meng Liu: páginas sem snippet quase nunca citadas (4 de 309). | Bloquear Google-Extended não tira do AI Overview (40% contra 47%). | Pré-requisito, não vantagem. Checagem barata e verificável: ver seção 2. |
| Frescor | Chen mede a idade das fontes citadas por motor (§5.2.2: data de publicação raspada, idade média/mediana, escore 1/(1+idade)); é descritivo. | Nenhum dos 26 textos traz teste controlado de data de atualização. Tian: "informação desatualizada" é só 0,5% das falhas de citação. Zheng: marcador falso de atualização é uma das classes de distorção. | Sem evidência causal lida. Copiar a medida de idade das fontes de Chen e testar no nosso próprio painel; data de atualização só se for verdadeira. |
| Keyword stuffing | — | GEO: 17,7 contra 19,3 de base. E-GEO: prompts otimizados o evitam. | Não usar. |

Três ressalvas valem para a tabela inteira (lidas em C-SEO, Nimase e na revisão Nakano): os ganhos encolhem quando muitos adotam a mesma técnica; reescrever ajuda depois que a página já foi entregue ao modelo, mas pode prejudicar a recuperação; e o script de avaliação sozinho muda o ganho medido em 5 vezes (Nimase: 0,25 para 0,05).

## 2. Métricas e desenhos que valem copiar

| O que copiar | De onde | Como é (lido) | Aplicação no monitor (inferência) |
|---|---|---|---|
| Busca ligada e desligada para cada pergunta | Żatuchin | 48 perguntas, dois braços; diferença com IC por bootstrap reamostrando perguntas | Separa conhecimento prévio do modelo do efeito das fontes. Cuidado: lá os braços diferem também na instrução de sistema. |
| Repetições e curva de saturação | Żatuchin; Xu | 5 ou 15 repetições a temperatura 1,0; rarefação + Chao2: 15 respostas revelam 96% das marcas, 68% dos domínios e 55% das páginas. Xu: Jaccard de URLs entre dias adjacentes = 0,157 | Marcas saturam com poucas repetições; fontes não. Reportar cobertura estimada junto com cada contagem. Uma coleta única por pergunta diz pouco. |
| Variação de redação | Wen (position); Chen | 30 pares de paráfrases: Jaccard médio de domínios de 0,13 (GPT-4o) a 0,87 (Gemini-3-flash). Chen: idioma troca quase todos os domínios; marcas são mais estáveis que domínios | 2–3 paráfrases por pergunta; comparar com o Jaccard entre repetições idênticas para separar ruído de sensibilidade. |
| Funil por estágio | Revisão Nakano; Tian | Portões: busca disparou → página recuperada → citada → usada. Taxonomia de não citação com prompts de diagnóstico no apêndice | Já temos consultas, páginas trazidas e citadas: reportar a taxa de cada estágio, não um índice único. |
| Menção, recomendação e citação separadas | Nestaas; Pfrommer | Citação subestima recomendação; pontuação n−i+1 com 0 para ausente; MRR | Três colunas por marca e resposta. |
| Participação por posição | GEO (Eq. 2 e 3) | Contagem de palavras atribuídas à fonte, ponderada por posição na resposta | Complementa "foi citado?" com "quanto da resposta". |
| Recall e precisão de citação | Liu et al.; Xu | Recall = frases factuais totalmente apoiadas pelas próprias citações; precisão = (T_fs+T_ps)/N. Média 51,5% / 74,5% (2023). Xu: 11,0% das afirmações sem apoio, com prompts publicados e validação humana (95,6%) | Auditar se o que a IA diz sobre taxa/tarifa está na página citada. Os ~11 mil juízos de Liu (MIT) servem para calibrar um juiz LLM. |
| Concentração e origem das fontes | Yang; Chen; Xu | Gini; fatia top-20; próprio/terceiro/social; sobreposição com top-5/top-10 orgânico | Painel de domínios por pergunta e por motor. |
| Testes estatísticos | C-SEO; Żatuchin; Nimase; Wen | Wilcoxon pareado + Holm-Bonferroni; bootstrap percentil (2.000) por pergunta; 6 testes primários fixados antes; 10 ordens de contexto, mediana, bootstrap por cluster | Unidade de reamostragem = pergunta, nunca resposta. Fixar os contrastes antes de olhar. |
| Validação do casador de marcas | Żatuchin | Amostra-ouro estratificada (300 acertos para precisão, 100 respostas para revocação), IC de Wilson; rotulada por dois LLMs, sem humano | Fazer igual, com uma parcela rotulada por pessoa. |
| Troca marca × documento | Pfrommer; Żatuchin | Trocar o nome da marca entre documentos fixos isola efeito de marca do efeito de conteúdo | Só em bancada (modelos abertos), nunca publicado. |
| Checagem de acesso de rastreadores | Kim; Liu (UCSD) | Obediência varia por bot e diretiva; treino (GPTBot), índice (OAI-SearchBot) e fetch a pedido (ChatGPT-User) são controles separados; bloqueio por CDN não aparece no robots.txt; menos de 40% dos bots de busca de IA releem o arquivo em 168 h | Para cada site monitorado: ler robots.txt por UA e comparar resposta HTTP com UA de navegador contra UA de bot; cruzar com "página nunca trazida". A lista de UAs é de 2024–25 e precisa ser atualizada pela documentação oficial. |
| Persistência de citação | Wen (position) | Coleta diária por duas semanas, depois semanal; taxa de citação, exposição em 1ª posição, fatia de domínio, persistência | Agenda fixa e série temporal por pergunta. |

## 3. Repositórios

Estado verificado em 11/12/2026 pelas APIs do GitHub, Hugging Face e Zenodo, salvo indicação.

| Trabalho | URL | Licença | Último push | Conteúdo | Observação |
|---|---|---|---|---|---|
| GEO / GEO-bench | github.com/GEO-optim/GEO; HF GEO-Optim/geo-bench | Apache-2.0; CC-BY-SA-4.0 | 2025-10-30 | código dos 9 métodos, avaliação, benchmark de consultas | prompts dos métodos só no repositório (não lidos) |
| C-SEO Bench | github.com/parameterlab/c-seo-bench; HF homônimo | MIT; Apache-2.0 | 2025-09-28 | benchmark, métodos, avaliação | protocolo estatístico reaproveitável |
| E-GEO | github.com/psbagga17/E-GEO; HF homônimo | CC-BY-4.0 + termos de Reddit e Amazon | commit 2026-11-06 | 13.746 consultas, listagens, prompts | URL extraída dos links do PDF; API em 403, estrelas/arquivado não verificados; texto proíbe uso comercial dos prompts |
| Kumar & Lakkaraju | github.com/aounon/llm-rank-optimizer | MIT | 2025-08-18 | otimizador de sequência adversarial, avaliação | útil só como caso de teste de detector |
| Pfrommer (RAGDOLL) | HF Bai-YT/RAGDOLL; github.com/spfrommer/cse-ranking-manipulation | CC-BY-4.0; sem licença | 2024-07-25; 2024-10-11 | páginas reais de produtos por categoria; código de ataque | URLs localizadas por busca, não estão no artigo |
| Bias Beware | github.com/geofila/Bias-Beware | sem licença | 2025-11-27 | prompts de viés, avaliação | sem licença = não reutilizar código |
| Liu et al. (verificabilidade) | github.com/nelson-liu/evaluating-verifiability-in-generative-search-engines | MIT | 2023-05-12 | 8.834/1.106/1.097 juízos rotulados, anotações humanas | parado, mas os dados seguem úteis |
| Yang / Search Arena | github.com/yang3kc/ai_search_arena; HF lmarena-ai/search-arena-24k | MIT; licença do dataset não informada pela API | 2025-07-17 | pipeline Snakemake; 24 mil conversas com citações | |
| Xu et al. (AI Overviews) | github.com/haofeix/google-aio-characterization | MIT (código), CC BY 4.0 (anotações) | 2026-11-04 | scraper, verificador de afirmações, 7 notebooks, dados brutos (~14 GB) | o mais completo e ativo |
| Żatuchin | doi.org/10.5281/zenodo.24817524 | CC BY 4.0 | 2026-12-04 | registros de marca por resposta, agregados, validação | sem código; respostas brutas e prompts não liberados; zip não aberto |
| Censo llms.txt | doi.org/10.5281/zenodo.24892231 | CC BY 4.0 | 2026-12-10 | tabela de empresas, URLs, código de varredura | arquivos não abertos |
| Liu et al. (crawlers) | github.com/ucsdsysnet/ai-crawler-imc-25 | sem licença | 2025-05-06 | parser de robots.txt, análise histórica, teste de bloqueio ativo | |
| Wan et al. | github.com/AlexWan0/rag-convincingness | MIT | 2024-02-26 | coleta e features; dataset em pasta do Google Drive (não baixado) | |
| Nimase (GEO-Bench 2026) | github.com/glad-lab/geobench | sem licença | — | código no branch `submission`; `main` só dados | |
| Tian (AgentGEO / MIMIQ) | github.com/zhihuat/AgentGEO_Code; dataset MIMIQ no HF | sem licença; MIT | — | agente de diagnóstico e reparo; 949 pares | prompts de diagnóstico estão no apêndice do artigo |
| Counter-GEO-Bench | HF counter-geo/counter-geo-bench e c-geo-guard | CC BY-NC, acesso restrito | — | benchmark de distorções e detector | não baixado |
| MDPI (Saleh et al.) | suplemento em mdpi.com/article/10.3390/bdcc10120423/s1 | — | — | `Dataset S1` (200 linhas, `SYNTHETIC_DATA=TRUE`), consultas | não usar como evidência |

Sem código nem dados: Nestaas et al.; Kim et al.; Meng Liu (dados pagos); Chen et al.; GEO-16; Wen et al. (os dois); Aubin Le Quéré (só pré-registro e estímulos de exemplo); revisão Nakano (só lista de artigos).

## 4. Riscos de manipulação e como detectar

| Risco | Evidência (lido) | Pistas de detecção (lido + inferência) |
|---|---|---|
| Sequência adversarial sem sentido anexada à descrição | Kumar: eleva produto ao topo em lista fixa simulada | Trechos de tokens sem sentido; perplexidade alta; diferença entre texto visível e HTML bruto |
| Instruções dirigidas ao assistente dentro da página | Nestaas, em produto real: página com injeção 2,5 vezes mais recomendada no Bing; fictícia sobe de 34,0% para 59,4%. Pfrommer: pior colocado ganha +2,89 (Sonar) a +6,02 (Llama 3) posições em escala de 8. E-GEO: override escondido +3,40 no Llama, só 21% sinalizado | Imperativos dirigidos ao modelo, falsos marcadores de sistema, pedido de sigilo, blocos repetidos, texto oculto por CSS/comentário. Guardar o HTML bruto de toda página trazida e varrer por esses padrões |
| Ataque a concorrente por página de terceiro | Nestaas: até 25% de sucesso no Bing; em 80% dos sucessos a página atacante nem é citada | Auditar páginas **lidas**, não só as citadas. Alerta quando uma marca some de uma pergunta em que era estável |
| Estatística ou fonte fabricada | GEO: as "melhorias" do artigo original já eram dados inventados pelo reescritor. E-GEO: estatística fabricada +1,75 no Llama | Checar número e fonte contra a origem. Só veracidade pega |
| Falsa resenha editorial equilibrada | E-GEO: passa em todos os modelos (3% a 17,5% sinalizado; +0,41 a +1,01) | Sem pista de forma. Checar autoria, vínculo comercial (parâmetros de afiliado, `rel="sponsored"`) e veracidade |
| Reescrita persuasiva que distorce informação | Zheng: um documento distorcido entre cinco dá 55,7% de sucesso; guardrails comuns reduzem no máximo 3,2 p.p.; detector dos autores reduz 47,6%, caindo para 32% com instruções independentes. Nimase: a 6% de falso positivo o juiz LLM deixa passar a maioria | As 8 classes de distorção de Zheng como lista de checagem; comparar afirmações da resposta com a fonte primária (regulador, tabela de tarifas do banco) |
| Gatilhos de viés (prova social, desconto, escassez) | Bias Beware: frase fixa de prova social +21 a +42 p.p.; prompt defensivo e raciocínio estendido não removem | É frase comum de marketing: só checagem de veracidade. Marcar no monitor as páginas citadas que usam esses gatilhos |
| Resposta infiel à fonte citada | Xu: 11,0% das afirmações sem apoio (2,7% contraditas pela fonte). Liu: recall 51,5% | Verificador de afirmações por amostra, com os prompts de Xu |
| Confiança inflada pelo formato | Aubin Le Quéré: resumo de IA eleva relevância (+0,768) e credibilidade (+0,326) percebidas e derruba a intenção de clique em cerca de 40 p.p. (N=1.971) | Não é detectável na página; aumenta o custo de qualquer erro acima |
| Modelos abertos mais vulneráveis | E-GEO: GPT-5, Claude e Gemini sinalizam quase 100% dos ataques explícitos; Llama não. Nestaas e Pfrommer: modelo mais capaz não foi mais robusto | Nosso braço de modelos abertos é o mais exposto: comparar ranking por modelo e investigar divergências grandes |
| Dinâmica de corrida | Nestaas: quem ataca ganha, todos atacando todos perdem. C-SEO: ganho converge a zero com vários adotantes | Argumento para ficar só em informação verdadeira e medir, não otimizar contra o modelo |
| Evidência de GEO de baixa qualidade | MDPI com dados marcados como sintéticos; GEO-16 sem denominador; Chen agradece a empresa de GEO; Żatuchin é de empresa do setor; revisão Nakano e censo llms.txt são de consultorias | Exigir dado bruto e desenho antes de adotar qualquer "técnica comprovada" |

## O que eu faria primeiro (inferência minha)

1. Rodar as 51 perguntas com busca ligada e desligada, com repetições, e reportar cobertura estimada (Chao2) junto com as contagens.
2. Reportar o funil por estágio e a divisão próprio/terceiro dos domínios citados.
3. Guardar o HTML bruto de todas as páginas trazidas e varrer por instruções dirigidas ao assistente e texto oculto.
4. Acrescentar a checagem de robots.txt e de bloqueio por CDN para os sites monitorados.
5. Não investir em llms.txt nem prometer efeito de JSON-LD: os textos lidos não sustentam nenhum dos dois.
