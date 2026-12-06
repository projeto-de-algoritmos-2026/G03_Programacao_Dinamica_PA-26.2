from typing import List, Dict, Any


def alinhar_bloco_dp(bloco_a: List[str], bloco_b: List[str]) -> Dict[str, Any]:
    """
    Passo 2 do Patience Diff:
    Alinha dois sub-blocos entre ancoras usando Programacao Dinamica.
    Retorna as operacoes ('igual', 'remover', 'inserir') e a matriz DP completa.
    """
    m = len(bloco_a)
    n = len(bloco_b)

    dp = [[0] * (n + 1) for _ in range(m + 1)]

    for i in range(m + 1):
        dp[i][0] = i
    for j in range(n + 1):
        dp[0][j] = j

    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if bloco_a[i - 1] == bloco_b[j - 1]:
                dp[i][j] = dp[i - 1][j - 1]
            else:
                dp[i][j] = 1 + min(
                    dp[i - 1][j],    # Remocao (vem de cima)
                    dp[i][j - 1]     # Insercao (vem da esquerda)
                )

    # Backtracking para recuperar o alinhamento otimo
    operacoes = []
    caminho_celulas = [(m, n)]
    i, j = m, n

    while i > 0 or j > 0:
        if i > 0 and j > 0 and bloco_a[i - 1] == bloco_b[j - 1]:
            operacoes.append({"tipo": "igual", "texto": bloco_a[i - 1]})
            i -= 1
            j -= 1
        # Empate entre cima e esquerda: prefere a insercao aqui, porque o
        # backtracking anda de tras para frente. Depois do reverse() as
        # remocoes ficam antes das insercoes, como no git diff (- antes de +).
        elif i > 0 and (j == 0 or dp[i - 1][j] < dp[i][j - 1]):
            operacoes.append({"tipo": "remover", "texto": bloco_a[i - 1]})
            i -= 1
        else:
            operacoes.append({"tipo": "inserir", "texto": bloco_b[j - 1]})
            j -= 1
        caminho_celulas.append((i, j))

    operacoes.reverse()
    caminho_celulas.reverse()

    return {
        "bloco_a": bloco_a,
        "bloco_b": bloco_b,
        "matriz_dp": dp,
        "caminho": caminho_celulas,
        "operacoes": operacoes
    }