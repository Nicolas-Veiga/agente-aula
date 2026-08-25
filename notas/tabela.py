"""Formatação da listagem da turma em forma de tabela."""

from notas.calculo import calcular_media, calcular_situacao

CABECALHO = ("Matrícula", "Nome", "Nota1", "Nota2", "Nota3", "Média", "Situação")


def formatar_tabela(alunos):
    """Monta uma tabela textual com os dados da turma.

    Alunos com menos de 3 notas lançadas aparecem com nota, média e
    situação marcadas como "-".

    Args:
        alunos: lista de objetos Aluno.

    Returns:
        String pronta para impressão, já alinhada em colunas.
    """
    linhas = [CABECALHO]
    for aluno in alunos:
        if len(aluno.notas) == 3:
            media = calcular_media(aluno.notas)
            situacao = calcular_situacao(media)
            media_str = f"{media:.2f}"
        else:
            media_str = "-"
            situacao = "-"
        notas_str = [f"{nota:.1f}" for nota in aluno.notas] + ["-"] * (3 - len(aluno.notas))
        linhas.append((aluno.matricula, aluno.nome, *notas_str, media_str, situacao))

    larguras = [max(len(str(linha[i])) for linha in linhas) for i in range(len(CABECALHO))]
    linhas_formatadas = [
        " | ".join(str(valor).ljust(largura) for valor, largura in zip(linha, larguras))
        for linha in linhas
    ]
    separador = "-+-".join("-" * largura for largura in larguras)
    linhas_formatadas.insert(1, separador)
    return "\n".join(linhas_formatadas)
