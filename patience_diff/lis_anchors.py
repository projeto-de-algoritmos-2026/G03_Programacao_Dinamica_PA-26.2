from collections import Counter
from typing import List, Dict, Any


def encontrar_ancoras_lis(linhas_a: List[str], linhas_b: List[str]) -> Dict[str, Any]:
    """
    Passo 1 do Patience Diff:
    1. Filtra linhas que aparecem exatamente 1 vez em A e 1 vez em B.
    2. Mapeia os indices de B correspondentes a ordem de aparicao em A.
    3. Executa LIS (Programacao Dinamica) para achar as ancoras em ordem crescente.
    """
    contagem_a = Counter(linhas_a)
    contagem_b = Counter(linhas_b)

    indice_em_b = {
        linha: idx for idx, linha in enumerate(linhas_b)
        if contagem_b[linha] == 1
    }

    candidatos = []
    for idx_a, linha in enumerate(linhas_a):
        if contagem_a[linha] == 1 and linha in indice_em_b:
            candidatos.append({
                "idx_a": idx_a,
                "idx_b": indice_em_b[linha],
                "texto": linha
            })

    n = len(candidatos)
    if n == 0:
        return {
            "candidatos": [],
            "dp": [],
            "ancoras": []
        }

    # Programacao Dinamica para LIS sobre candidatos[i]["idx_b"]
    dp = [1] * n
    anterior = [-1] * n

    for i in range(1, n):
        for j in range(i):
            if candidatos[j]["idx_b"] < candidatos[i]["idx_b"]:
                if dp[j] + 1 > dp[i]:
                    dp[i] = dp[j] + 1
                    anterior[i] = j

    # Reconstroi a maior subsequencia crescente (backtracking)
    max_len = max(dp)
    idx_atual = dp.index(max_len)

    ancoras = []
    while idx_atual != -1:
        ancoras.append(candidatos[idx_atual])
        idx_atual = anterior[idx_atual]

    ancoras.reverse()

    return {
        "candidatos": candidatos,
        "dp": dp,
        "ancoras": ancoras
    }