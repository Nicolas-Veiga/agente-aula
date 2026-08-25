"""Cálculo de média ponderada e situação do aluno."""

PESOS = (3, 3, 4)


def calcular_media(notas):
    """Calcula a média ponderada de três avaliações.

    Os pesos utilizados são 3, 3 e 4, nessa ordem.

    Args:
        notas: lista ou tupla com exatamente três notas numéricas.

    Returns:
        A média ponderada, arredondada para duas casas decimais.

    Raises:
        ValueError: se a quantidade de notas for diferente de três.
    """
    if len(notas) != 3:
        raise ValueError("são necessárias exatamente 3 notas para calcular a média")

    soma_pesos = sum(PESOS)
    soma_ponderada = sum(nota * peso for nota, peso in zip(notas, PESOS))
    return round(soma_ponderada / soma_pesos, 2)


def calcular_situacao(media):
    """Determina a situação do aluno a partir da média final.

    Regras:
        média >= 7: "aprovado"
        média >= 5: "exame"
        média < 5: "reprovado"

    Args:
        media: média final do aluno.

    Returns:
        Uma das strings: "aprovado", "exame" ou "reprovado".
    """
    if media >= 7:
        return "aprovado"
    if media >= 5:
        return "exame"
    return "reprovado"
