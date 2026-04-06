"""Módulo de paciente.

Este módulo contém a classe `Paciente`, uma representação simples de um
paciente do sistema. As decisões de design aqui foram feitas para manter o
exemplo pequeno e direto para fins de TDD e avaliação acadêmica.

Autores: Robert Martins, Julie Braga
"""


class Paciente:
    """Representa um paciente.

    A validação do CPF é propositalmente simples: exige 11 dígitos numéricos
    sem pontuação. Optamos por não normalizar entradas (ex.: remover pontos)
    para deixar claro o contrato da classe — essa é uma decisão de projeto
    que poderia mudar em uma versão futura.
    """

    def __init__(self, nome: str, cpf: str, ativo: bool = True):
        # Validação simples de CPF: somente dígitos e exatamente 11 caracteres.
        if not cpf.isdigit() or len(cpf) != 11:
            raise ValueError("CPF inválido. Deve conter 11 dígitos numéricos.")
        self.nome = nome
        self.cpf = cpf
        self.ativo = ativo

    def __repr__(self) -> str:
        # Representação breve útil em logs e debugging.
        return f"Paciente(nome={self.nome!r}, cpf={self.cpf!r}, ativo={self.ativo!r})"
