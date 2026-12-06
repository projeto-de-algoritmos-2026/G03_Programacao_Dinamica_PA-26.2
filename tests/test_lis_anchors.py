import random
import unittest

from patience_diff import encontrar_ancoras_lis
from tests.auxiliares import lis_forca_bruta


def arquivos_com_sequencia(sequencia):
    """
    Monta A e B so com linhas unicas de forma que os candidatos, na ordem de A,
    tenham exatamente idx_b = posicao de cada valor em B. Assim a LIS do projeto
    roda sobre a sequencia que a gente escolher.
    """
    linhas_a = [f"linha {v}" for v in sequencia]
    linhas_b = [f"linha {v}" for v in sorted(sequencia)]
    return linhas_a, linhas_b


class TestFiltroDeCandidatos(unittest.TestCase):
    def test_sem_linhas_em_comum(self):
        r = encontrar_ancoras_lis(["a", "b"], ["c", "d"])
        self.assertEqual(r, {"candidatos": [], "dp": [], "ancoras": []})

    def test_arquivos_vazios(self):
        r = encontrar_ancoras_lis([], [])
        self.assertEqual(r["ancoras"], [])

    def test_linha_repetida_em_a_nao_vira_candidata(self):
        r = encontrar_ancoras_lis(["}", "x", "}"], ["}", "x"])
        self.assertEqual([c["texto"] for c in r["candidatos"]], ["x"])

    def test_linha_repetida_em_b_nao_vira_candidata(self):
        r = encontrar_ancoras_lis(["}", "x"], ["}", "x", "}"])
        self.assertEqual([c["texto"] for c in r["candidatos"]], ["x"])

    def test_indices_mapeados(self):
        r = encontrar_ancoras_lis(["a", "b", "c"], ["c", "a", "b"])
        self.assertEqual(
            [(c["idx_a"], c["idx_b"]) for c in r["candidatos"]],
            [(0, 1), (1, 2), (2, 0)],
        )


class TestLIS(unittest.TestCase):
    def test_exemplo_do_quadro(self):
        """Sequencia resolvida em aula: 2 17 23 18 11 4 14 8 5 19 16."""
        seq = [2, 17, 23, 18, 11, 4, 14, 8, 5, 19, 16]
        r = encontrar_ancoras_lis(*arquivos_com_sequencia(seq))
        self.assertEqual(r["dp"], [1, 2, 3, 3, 2, 2, 3, 3, 3, 4, 4])
        # pega o primeiro j com L(j) maximo, como no algoritmo da aula
        self.assertEqual([a["texto"] for a in r["ancoras"]],
                         ["linha 2", "linha 17", "linha 18", "linha 19"])

    def test_bloco_movido_mantem_a_maior_parte_como_ancora(self):
        a = ["f1", "f2", "f3", "g1", "g2"]
        b = ["g1", "g2", "f1", "f2", "f3"]
        r = encontrar_ancoras_lis(a, b)
        self.assertEqual([x["texto"] for x in r["ancoras"]], ["f1", "f2", "f3"])

    def test_tamanho_igual_ao_da_forca_bruta(self):
        aleatorio = random.Random(42)
        for _ in range(200):
            seq = aleatorio.sample(range(30), aleatorio.randint(1, 9))
            r = encontrar_ancoras_lis(*arquivos_com_sequencia(seq))
            self.assertEqual(max(r["dp"]), lis_forca_bruta(seq), seq)
            self.assertEqual(len(r["ancoras"]), lis_forca_bruta(seq), seq)

    def test_ancoras_crescem_nos_dois_arquivos(self):
        aleatorio = random.Random(7)
        for _ in range(200):
            seq = aleatorio.sample(range(30), aleatorio.randint(1, 12))
            ancoras = encontrar_ancoras_lis(*arquivos_com_sequencia(seq))["ancoras"]
            for x, y in zip(ancoras, ancoras[1:]):
                self.assertLess(x["idx_a"], y["idx_a"])
                self.assertLess(x["idx_b"], y["idx_b"])


if __name__ == "__main__":
    unittest.main()
