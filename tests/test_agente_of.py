"""Testes sem rede da ferramenta do agente. Rode da raiz: python3 -m unittest discover -s tests -q"""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "dados-abertos"))
import agente_of as A  # noqa: E402


class Ferramenta(unittest.TestCase):
    def setUp(self):
        A._CACHE.clear()
        A._CACHE["https://dados.example.org/grande"] = "x" * 7000 + " Banco do Brasil aqui " + "y" * 7000

    def test_recusa_http_e_endereco_fora_da_lista(self):
        hosts = {"example.org"}
        self.assertEqual(A.abrir("http://dados.example.org/a", "", hosts)[0], "recusado")
        self.assertEqual(A.abrir("https://outro.example.com/a", "", hosts)[0], "fora_da_lista")
        self.assertEqual(A.abrir("https://example.org.malicioso.com/a", "", hosts)[0], "fora_da_lista")

    def test_corta_pagina_grande_e_busca_por_termo(self):
        hosts = {"example.org"}
        estado, texto = A.abrir("https://dados.example.org/grande", "", hosts)
        self.assertEqual(estado, "ok")
        self.assertIn("cortado", texto)
        self.assertLess(len(texto), A.MAX + 200)
        estado, texto = A.abrir("https://dados.example.org/grande", "banco do brasil", hosts)
        self.assertIn("1 ocorrências", texto)
        self.assertIn("Banco do Brasil aqui", texto)


if __name__ == "__main__":
    unittest.main()
