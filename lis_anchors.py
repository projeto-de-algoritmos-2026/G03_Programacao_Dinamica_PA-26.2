from collections import Counter
from typing import List, Dict, Any


def encontrar_ancoras_lis(linhas_a: List[str], linhas_b: List[str]) -> Dict[str, Any]:
    """
    Passo 1 do Patience Diff:
    Filtra linhas que aparecem exatamente 1 vez em A e 1 vez em B
    e mapeia os indices correspondentes.
    """
    contagem_a = Counter(linhas_a)
    contagem_b = Counter(linhas_b)

    # Mapeia linha unica -> indice no arquivo B
    indice_em_b = {
        linha: idx for idx, linha in enumerate(linhas_b)
        if contagem_b[linha] == 1
    }

    # Candidatos na ordem em que aparecem em A: (idx_a, idx_b, conteudo)
    candidatos = []
    for idx_a, linha in enumerate(linhas_a):
        if contagem_a[linha] == 1 and linha in indice_em_b:
            candidatos.append({
                "idx_a": idx_a,
                "idx_b": indice_em_b[linha],
                "texto": linha
            })

    return {
        "candidatos": candidatos,
        "dp": [],
        "ancoras": []
    }