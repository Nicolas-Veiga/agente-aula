"""Persistência dos dados dos alunos em arquivo CSV local."""

import csv
import os

from notas.modelos import Aluno

CAMPOS = ["matricula", "nome", "nota1", "nota2", "nota3"]


def carregar_alunos(caminho):
    """Carrega a lista de alunos a partir de um arquivo CSV.

    Se o arquivo não existir, retorna uma lista vazia (turma nova).

    Args:
        caminho: caminho do arquivo CSV.

    Returns:
        Lista de objetos Aluno.
    """
    if not os.path.exists(caminho):
        return []

    alunos = []
    with open(caminho, newline="", encoding="utf-8") as arquivo:
        leitor = csv.DictReader(arquivo)
        for linha in leitor:
            notas = [
                float(linha[campo])
                for campo in ("nota1", "nota2", "nota3")
                if linha.get(campo) not in (None, "")
            ]
            alunos.append(Aluno(matricula=linha["matricula"], nome=linha["nome"], notas=notas))
    return alunos


def salvar_alunos(caminho, alunos):
    """Salva a lista de alunos em um arquivo CSV, sobrescrevendo o conteúdo.

    Cria a pasta de destino automaticamente, caso não exista.

    Args:
        caminho: caminho do arquivo CSV.
        alunos: lista de objetos Aluno a serem persistidos.
    """
    pasta = os.path.dirname(caminho)
    if pasta:
        os.makedirs(pasta, exist_ok=True)

    with open(caminho, "w", newline="", encoding="utf-8") as arquivo:
        escritor = csv.writer(arquivo)
        escritor.writerow(CAMPOS)
        for aluno in alunos:
            notas = list(aluno.notas) + [""] * (3 - len(aluno.notas))
            escritor.writerow([aluno.matricula, aluno.nome, *notas[:3]])
