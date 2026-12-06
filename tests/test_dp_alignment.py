import random
import unittest

from patience_diff import alinhar_bloco_dp
from tests.auxiliares import lcs, reconstruir


class TestMatriz(unittest.TestCase):
    def test_bordas(self):
        dp = alinhar_bloco_dp(["a", "b"], ["x", "y", "z"])["matriz_dp"]
        self.assertEqual(dp[0], [0, 1, 2, 3])
        self.assertEqual([linha[0] for linha in dp], [0, 1, 2])

    def test_tamanho_da_matriz(self):
        dp = alinhar_bloco_dp(["a", "b"], ["x", "y", "z"])["matriz_dp"]
        self.assertEqual((len(dp), len(dp[0])), (3, 4))

    def test_custo_e_m_mais_n_menos_duas_vezes_lcs(self):
        """Com so insercao/remocao de custo 1, o otimo e m + n - 2*LCS."""
        aleatorio = random.Random(1)
        for _ in range(300):
            a = [aleatorio.choice("abcd") for _ in range(aleatorio.randint(0, 8))]
            b = [aleatorio.choice("abcd") for _ in range(aleatorio.randint(0, 8))]
            dp = alinhar_bloco_dp(a, b)["matriz_dp"]
            self.assertEqual(dp[-1][-1], len(a) + len(b) - 2 * lcs(a, b), (a, b))


class TestBacktracking(unittest.TestCase):
    def test_blocos_iguais(self):
        ops = alinhar_bloco_dp(["a", "b"], ["a", "b"])["operacoes"]
        self.assertEqual([o["tipo"] for o in ops], ["igual", "igual"])

    def test_so_insercoes(self):
        ops = alinhar_bloco_dp([], ["x", "y"])["operacoes"]
        self.assertEqual(ops, [{"tipo": "inserir", "texto": "x"}, {"tipo": "inserir", "texto": "y"}])

    def test_so_remocoes(self):
        ops = alinhar_bloco_dp(["x", "y"], [])["operacoes"]
        self.assertEqual(ops, [{"tipo": "remover", "texto": "x"}, {"tipo": "remover", "texto": "y"}])

    def test_remocao_vem_antes_da_insercao(self):
        ops = alinhar_bloco_dp(["antiga"], ["nova"])["operacoes"]
        self.assertEqual([o["tipo"] for o in ops], ["remover", "inserir"])

    def test_numero_de_operacoes_e_o_custo(self):
        aleatorio = random.Random(2)
        for _ in range(300):
            a = [aleatorio.choice("abc") for _ in range(aleatorio.randint(0, 7))]
            b = [aleatorio.choice("abc") for _ in range(aleatorio.randint(0, 7))]
            r = alinhar_bloco_dp(a, b)
            custo = sum(o["tipo"] != "igual" for o in r["operacoes"])
            self.assertEqual(custo, r["matriz_dp"][-1][-1], (a, b))

    def test_operacoes_reconstroem_os_dois_blocos(self):
        aleatorio = random.Random(3)
        for _ in range(300):
            a = [aleatorio.choice("abc") for _ in range(aleatorio.randint(0, 7))]
            b = [aleatorio.choice("abc") for _ in range(aleatorio.randint(0, 7))]
            ops = alinhar_bloco_dp(a, b)["operacoes"]
            self.assertEqual(reconstruir(ops, "a"), a)
            self.assertEqual(reconstruir(ops, "b"), b)

    def test_caminho_vai_de_0_0_ate_m_n_em_passos_validos(self):
        a, b = ["a", "b", "c"], ["b", "c", "d"]
        caminho = alinhar_bloco_dp(a, b)["caminho"]
        self.assertEqual(caminho[0], (0, 0))
        self.assertEqual(caminho[-1], (3, 3))
        for (i1, j1), (i2, j2) in zip(caminho, caminho[1:]):
            self.assertIn((i2 - i1, j2 - j1), {(1, 1), (1, 0), (0, 1)})


if __name__ == "__main__":
    unittest.main()
