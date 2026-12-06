"""Funcoes de apoio usadas so pelos testes (forca bruta para conferir as PDs)."""
from itertools import combinations
from typing import List, Sequence


def lis_forca_bruta(seq: Sequence[int]) -> int:
    """Tamanho da maior subsequencia estritamente crescente, testando todas."""
    for tamanho in range(len(seq), 0, -1):
        for indices in combinations(range(len(seq)), tamanho):
            valores = [seq[i] for i in indices]
            if all(valores[k] < valores[k + 1] for k in range(len(valores) - 1)):
                return tamanho
    return 0


def lcs(a: Sequence[str], b: Sequence[str]) -> int:
    """Maior subsequencia comum (referencia independente para o custo do alinhamento)."""
    tabela = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]
    for i in range(len(a)):
        for j in range(len(b)):
            if a[i] == b[j]:
                tabela[i + 1][j + 1] = tabela[i][j] + 1
            else:
                tabela[i + 1][j + 1] = max(tabela[i][j + 1], tabela[i + 1][j])
    return tabela[-1][-1]


def reconstruir(operacoes: List[dict], lado: str) -> List[str]:
    """Remonta o arquivo A (lado='a') ou B (lado='b') a partir das operacoes do diff."""
    manter = {"igual", "ancora", "remover"} if lado == "a" else {"igual", "ancora", "inserir"}
    return [op["texto"] for op in operacoes if op["tipo"] in manter]
