import json
import threading
import unittest
import urllib.error
import urllib.request

from web.server import criar_servidor


class TestServidor(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.servidor = criar_servidor(0)  # porta 0 = o sistema escolhe uma livre
        cls.url = f"http://localhost:{cls.servidor.server_address[1]}"
        threading.Thread(target=cls.servidor.serve_forever, daemon=True).start()

    @classmethod
    def tearDownClass(cls):
        cls.servidor.shutdown()
        cls.servidor.server_close()

    def post(self, corpo: bytes):
        req = urllib.request.Request(f"{self.url}/api/diff", data=corpo, method="POST",
                                     headers={"Content-Type": "application/json"})
        return urllib.request.urlopen(req)

    def test_pagina_inicial(self):
        resp = urllib.request.urlopen(f"{self.url}/")
        self.assertEqual(resp.status, 200)
        self.assertIn("Mini-Git Diff", resp.read().decode("utf-8"))

    def test_api_diff(self):
        corpo = json.dumps({"texto_a": "a\nb", "texto_b": "a\nc"}).encode("utf-8")
        dados = json.loads(self.post(corpo).read())
        self.assertEqual(set(dados), {"lis", "blocos_dp", "diff_final"})
        self.assertEqual([o["tipo"] for o in dados["diff_final"]], ["ancora", "remover", "inserir"])

    def test_json_invalido_da_400(self):
        with self.assertRaises(urllib.error.HTTPError) as erro:
            self.post(b"isso nao e json")
        self.assertEqual(erro.exception.code, 400)

    def test_campo_faltando_da_400(self):
        with self.assertRaises(urllib.error.HTTPError) as erro:
            self.post(json.dumps({"texto_a": "a"}).encode("utf-8"))
        self.assertEqual(erro.exception.code, 400)

    def test_rota_inexistente_da_404(self):
        with self.assertRaises(urllib.error.HTTPError) as erro:
            urllib.request.urlopen(f"{self.url}/nada")
        self.assertEqual(erro.exception.code, 404)


if __name__ == "__main__":
    unittest.main()
