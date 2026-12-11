"""Testes sem rede. Rode da raiz: python3 -m unittest discover -s tests -q"""
import csv
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RAIZ / "monitor"))
import provedores as P  # noqa: E402


class Provedores(unittest.TestCase):
    def setUp(self):
        self.orig, self.calls = P._post, []

    def tearDown(self):
        P._post = self.orig

    def fake(self, *respostas):
        fila = list(respostas)

        def post(url, body, headers):
            self.calls.append((url, body, headers))
            return fila.pop(0)
        P._post = post

    def test_anthropic_continua_no_pause_turn_e_junta_fontes(self):
        self.fake({"stop_reason": "pause_turn", "model": "claude-opus-5-5", "content": [
                      {"type": "text", "text": "Vou buscar. "},
                      {"type": "web_search_tool_result", "content": [{"type": "web_search_result", "url": "https://a.example"}]}]},
                  {"stop_reason": "end_turn", "model": "claude-opus-5-5", "content": [
                      {"type": "text", "text": "Recomendo X.", "citations": [{"url": "https://b.example"}, {"url": "https://a.example"}]}]})
        out = P.anthropic({"modelo": "claude-opus-5-5"}, "k", "pergunta")
        self.assertEqual(out["texto"], "Vou buscar. Recomendo X.")
        self.assertEqual(out["fontes"], ["https://a.example", "https://b.example"])
        url, body, headers = self.calls[1]
        self.assertEqual(body["messages"][1]["role"], "assistant")  # devolve o turno parado
        self.assertEqual(body["tools"][0]["type"], "web_search_20260209")
        self.assertEqual(headers["x-api-key"], "k")

    def test_anthropic_erro_de_busca_e_recusa(self):
        self.fake({"stop_reason": "end_turn", "content": [
            {"type": "web_search_tool_result", "content": {"type": "web_search_tool_result_error", "error_code": "max_uses_exceeded"}},
            {"type": "text", "text": "Sem busca."}]})
        self.assertEqual(P.anthropic({}, "k", "p")["texto"], "Sem busca.")
        self.fake({"stop_reason": "refusal", "stop_details": {"category": None}, "content": []})
        with self.assertRaises(RuntimeError):
            P.anthropic({}, "k", "p")

    def test_openai_gemini_chat(self):
        self.fake({"model": "m", "output": [{"type": "web_search_call", "action": {"type": "search", "queries": ["a", "b"],
                                             "sources": [{"type": "url", "url": "https://z.example"}]}}, {"type": "message", "content": [
            {"type": "output_text", "text": "Oi", "annotations": [{"type": "url_citation", "url": "https://c.example"}]}]}]})
        out = P.openai({"modelo": "m"}, "k", "p")
        self.assertEqual((out["texto"], out["fontes"], out["modelo"]), ("Oi", ["https://c.example"], "m"))
        self.assertEqual(out["buscas"], [{"tipo": "search", "consultas": ["a", "b"], "url": None, "paginas": ["https://z.example"]}])
        self.fake({"candidates": [{"content": {"parts": [{"text": "A"}, {"text": "B"}]},
                                   "groundingMetadata": {"groundingChunks": [{"web": {"uri": "https://d.example"}}]}}]})
        g = P.gemini({"modelo": "g"}, "k", "p")
        self.assertEqual((g["texto"], g["fontes"], g["modelo"], g["buscas"]), ("AB", ["https://d.example"], "g", []))
        self.assertIn("google_search", self.calls[-1][1]["tools"][0])
        self.fake({"usageMetadata": {"promptTokenCount": 7, "candidatesTokenCount": 3}, "candidates": [{"content": {"parts": [{"text": "A"}]},
                   "groundingMetadata": {"webSearchQueries": ["q1"], "groundingChunks": [{"web": {"uri": "https://d.example"}}]}}]})
        g = P.gemini({"modelo": "g"}, "k", "p")
        self.assertEqual(g["buscas"], [{"tipo": "search", "consultas": ["q1"], "url": None, "paginas": ["https://d.example"]}])
        self.assertEqual(g["tokens"], {"entrada": 7, "saida": 3, "buscas": 1})

    def test_sem_busca_e_localizacao(self):
        self.fake({"model": "m", "usage": {"input_tokens": 5, "output_tokens": 9}, "output": [{"type": "message", "content": [{"type": "output_text", "text": "Oi"}]}]})
        out = P.openai({"modelo": "m", "busca": False, "pais": "BR"}, "k", "p")
        self.assertNotIn("tools", self.calls[-1][1])
        self.assertEqual(out["tokens"], {"entrada": 5, "saida": 9, "raciocinio": None, "buscas": 0})
        self.fake({"model": "m", "output": []})
        P.openai({"modelo": "m", "pais": "BR", "fuso": "America/Sao_Paulo", "esforco": "high"}, "k", "p")
        self.assertEqual(self.calls[-1][1]["reasoning"], {"effort": "high"})
        self.assertEqual(self.calls[-1][1]["tools"][0]["user_location"], {"type": "approximate", "country": "BR", "timezone": "America/Sao_Paulo"})
        self.fake({"stop_reason": "end_turn", "usage": {"input_tokens": 4, "output_tokens": 2}, "content": [{"type": "text", "text": "x"}]})
        out = P.anthropic({"busca": False}, "k", "p")
        self.assertNotIn("tools", self.calls[-1][1])
        self.assertEqual(out["tokens"], {"entrada": 4, "saida": 2, "buscas": 0})
        self.fake({"candidates": [{"content": {"parts": [{"text": "A"}]}}]})
        P.gemini({"modelo": "g", "busca": False}, "k", "p")
        self.assertNotIn("tools", self.calls[-1][1])

    def test_chat(self):
        self.fake({"model": "s", "choices": [{"message": {"content": "C"}}], "citations": ["https://e.example"]})
        out = P.chat({"modelo": "s", "base_url": "https://x.example/", "extra": {"k": 1}}, "k", "p")
        self.assertEqual((out["texto"], out["fontes"]), ("C", ["https://e.example"]))
        self.assertEqual(self.calls[-1][0], "https://x.example/chat/completions")
        self.assertEqual(self.calls[-1][1]["k"], 1)


class Comandos(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        shutil.copytree(RAIZ / "monitor", self.tmp / "monitor")
        shutil.copytree(RAIZ / "lib", self.tmp / "lib")

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def run_(self, *args, env=None, ok=True):
        r = subprocess.run([sys.executable, str(self.tmp / "monitor" / "monitor.py"), *args], capture_output=True, text=True,
                           cwd=self.tmp, env=env)
        if ok:
            self.assertEqual(r.returncode, 0, r.stderr)
        return r

    def pedidos(self):
        return json.loads((self.tmp / "monitor" / "pedidos.json").read_text())

    def test_perguntas_adicionar_editar_remover(self):
        antes = self.pedidos()
        self.run_("perguntas", "adicionar", "--texto", "Qual o melhor seguro de carro?", "--produto", "seguro")
        d = self.pedidos()
        novo = d["pedidos"][-1]
        prox = "P%02d" % (max(int(p["id"][1:]) for p in antes["pedidos"]) + 1)
        self.assertEqual((len(d["pedidos"]), novo["id"], novo["tipo"], novo["publico"]), (len(antes["pedidos"]) + 1, prox, "generico", "PF"))
        self.assertNotEqual(d["versao"], antes["versao"])
        self.run_("perguntas", "editar", prox, "--texto", "Outro texto")
        self.assertEqual(self.pedidos()["pedidos"][-1]["texto"], "Outro texto")
        self.run_("perguntas", "remover", prox)
        self.assertEqual([p["id"] for p in self.pedidos()["pedidos"]], [p["id"] for p in antes["pedidos"]])
        self.assertNotEqual(self.run_("perguntas", "remover", "P99", ok=False).returncode, 0)

    def test_planilha_vai_e_volta_e_pagina_acompanha(self):
        antes = self.pedidos()
        arq = str(self.tmp / "p.csv")
        self.run_("perguntas", "exportar", arq)
        self.run_("perguntas", "importar", arq)
        d = self.pedidos()
        self.assertEqual(d["pedidos"], [{k: v for k, v in p.items() if v not in ("", None)} | {"tipo": p.get("tipo", "generico")}
                                        for p in antes["pedidos"]])  # nenhum campo se perde (ex.: fonte)
        self.assertEqual(d["versao"], antes["versao"])  # nada mudou: mesma versão
        with open(arq, encoding="utf-8-sig", newline="") as f:
            linhas = list(csv.DictReader(f, delimiter=";"))
        linhas[0]["texto"] = "Pergunta nova com acentuação e ; ponto e vírgula"
        linhas.append({"id": "", "tipo": "", "produto": "cartão", "publico": "", "texto": "Qual cartão sem anuidade?", "por_que_bb": ""})
        with open(arq, "w", encoding="utf-8", newline="") as f:  # sem BOM e com vírgula, como outra planilha salvaria
            w = csv.DictWriter(f, fieldnames=list(linhas[0]))
            w.writeheader()
            w.writerows(linhas)
        self.run_("perguntas", "importar", arq)
        d = self.pedidos()
        self.assertEqual(d["pedidos"][0]["texto"], "Pergunta nova com acentuação e ; ponto e vírgula")
        prox = "P%02d" % (max(int(p["id"][1:]) for p in antes["pedidos"]) + 1)
        self.assertEqual((d["pedidos"][-1]["id"], d["pedidos"][-1]["tipo"], d["pedidos"][-1]["publico"]), (prox, "generico", "PF"))
        self.assertNotEqual(d["versao"], antes["versao"])
        self.run_("pagina")
        html = (self.tmp / "monitor" / "coleta.html").read_text()
        self.assertIn("Qual cartão sem anuidade?", html)
        self.assertIn(f'versao_pedidos: "{d["versao"]}"', html)
        self.assertNotIn("__DATA__", html)
        gen = sum(1 for p in d["pedidos"] if p.get("tipo", "generico") == "generico")
        self.assertIn(f"{gen} genéricos, sem citar banco, e {len(d['pedidos']) - gen} personas", html)

    def test_coletar_simular_e_sem_chave(self):
        r = self.run_("coletar", "--simular", "--pedidos", "P01,P02", env={"PATH": "/usr/bin:/bin", "ANTHROPIC_API_KEY": "x"})
        self.assertEqual(r.stdout.split(), ["faria:", "Claude", "P01", "faria:", "Claude", "P02"])
        self.assertIn("Gemini: sem 'modelo'", r.stderr)
        r = self.run_("coletar", "--simular", env={"PATH": "/usr/bin:/bin"}, ok=False)
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("ANTHROPIC_API_KEY não definida", r.stderr)

    def test_apurar_reproduz_o_placar_publicado(self):
        antes = (self.tmp / "monitor" / "out" / "placar_assistente.csv").read_text()
        self.run_("apurar")
        self.assertEqual((self.tmp / "monitor" / "out" / "placar_assistente.csv").read_text(), antes)


if __name__ == "__main__":
    unittest.main()
