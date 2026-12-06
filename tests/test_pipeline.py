import random
import unittest

from patience_diff import executar_patience_diff
from tests.auxiliares import reconstruir

FUNCAO_MOVIDA_A = """def calcular_total(itens):
    total = 0
    for item in itens:
        total += item
    return total

def saudacao():
    print("Ola!")"""

FUNCAO_MOVIDA_B = """def saudacao():
    print("Ola, mundo!")

def calcular_total(itens):
    total = 0
    for item in itens:
        total += item * 1.1
    return total"""


class TestPipeline(unittest.TestCase):
    def test_dois_textos_vazios(self):
        r = executar_patience_diff("", "")
        self.assertEqual(r["diff_final"], [])
        self.assertEqual(r["blocos_dp"], [])

    def test_textos_identicos_viram_so_ancoras(self):
        texto = "a\nb\nc"
        r = executar_patience_diff(texto, texto)
        self.assertEqual([o["tipo"] for o in r["diff_final"]], ["ancora"] * 3)
        self.assertEqual(r["blocos_dp"], [])

    def test_sem_ancoras_vira_um_unico_bloco(self):
        r = executar_patience_diff("}\n}", "{\n{")
        self.assertEqual(len(r["blocos_dp"]), 1)

    def test_exemplo_da_interface_funcao_movida(self):
        r = executar_patience_diff(FUNCAO_MOVIDA_A, FUNCAO_MOVIDA_B)
        self.assertEqual(
            [a["texto"] for a in r["lis"]["ancoras"]],
            ["def calcular_total(itens):", "    total = 0", "    for item in itens:", "    return total"],
        )
        ops = r["diff_final"]
        self.assertIn({"tipo": "remover", "texto": "        total += item"}, ops)
        self.assertIn({"tipo": "inserir", "texto": "        total += item * 1.1"}, ops)

    def test_diff_reconstroi_os_dois_arquivos(self):
        """Propriedade central: o diff precisa explicar exatamente A e B."""
        aleatorio = random.Random(5)
        linhas = ["a", "b", "c", "d", "e", "}", "{", "", "return x"]
        for _ in range(500):
            a = [aleatorio.choice(linhas) for _ in range(aleatorio.randint(0, 10))]
            b = [aleatorio.choice(linhas) for _ in range(aleatorio.randint(0, 10))]
            # cada linha termina com \n, como num arquivo de verdade
            texto_a = "".join(linha + "\n" for linha in a)
            texto_b = "".join(linha + "\n" for linha in b)
            ops = executar_patience_diff(texto_a, texto_b)["diff_final"]
            self.assertEqual(reconstruir(ops, "a"), a, (a, b))
            self.assertEqual(reconstruir(ops, "b"), b, (a, b))

    def test_quebra_de_linha_do_windows(self):
        r = executar_patience_diff("a\r\nb", "a\nb")
        self.assertEqual([o["tipo"] for o in r["diff_final"]], ["ancora", "ancora"])


if __name__ == "__main__":
    unittest.main()
