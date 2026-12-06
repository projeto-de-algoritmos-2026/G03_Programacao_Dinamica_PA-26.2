"""
Patience Diff com Programacao Dinamica.

Etapa 1 (lis_anchors): LIS sobre as linhas unicas em comum -> ancoras.
Etapa 2 (dp_alignment): alinhamento por PD entre cada par de ancoras.
Juncao (pipeline): executar_patience_diff.
"""
from .lis_anchors import encontrar_ancoras_lis
from .dp_alignment import alinhar_bloco_dp
from .pipeline import executar_patience_diff

__all__ = ["encontrar_ancoras_lis", "alinhar_bloco_dp", "executar_patience_diff"]
