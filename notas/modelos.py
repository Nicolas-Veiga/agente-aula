"""Modelos de dados do sistema de notas."""

from dataclasses import dataclass, field


@dataclass
class Aluno:
    """Representa um aluno cadastrado na disciplina.

    Atributos:
        matricula: identificador único do aluno.
        nome: nome completo do aluno.
        notas: lista com as três avaliações lançadas (pode estar incompleta).
    """

    matricula: str
    nome: str
    notas: list = field(default_factory=list)
