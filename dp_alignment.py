from typing import List, Dict, Any


def alinhar_bloco_dp(bloco_a: List[str], bloco_b: List[str]) -> Dict[str, Any]:
    """
    Passo 2 do Patience Diff:
    Preenche a matriz de Programacao Dinamica para alinhar dois sub-blocos entre ancoras.
    """
    m = len(bloco_a)
    n = len(bloco_b)

    # Matriz DP de tamanho (m + 1) x (n + 1)
    # Custo: 0 para match, +1 para insercao ou remocao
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

    return {
        "bloco_a": bloco_a,
        "bloco_b": bloco_b,
        "matriz_dp": dp,
        "caminho": [],
        "operacoes": []
    }