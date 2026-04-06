"""Módulo do médico.

Contém a classe `Medico`, que gerencia uma agenda simples baseada em strings
de horário. A implementação prioriza clareza e inspeção em testes.

Autores: Robert Martins, Julie Braga
"""

class Medico:
    """Representa um médico com uma lista de horários disponíveis.

    Observações de design:
    - A agenda é uma lista de strings representando horários; isso mantém o
      exemplo simples para foco em testes unitários.
    - Não usamos estruturas complexas (ex.: objetos de horário) por simplicidade.
    """

    def __init__(self, nome: str, especialidade: str):
        self.nome = nome
        self.especialidade = especialidade
        self.agenda = []

    def adicionar_horario(self, horario: str):
        """Adiciona um horário à agenda.

        Levanta ValueError se o horário já existir. Mantemos a mensagem em
        português para o contexto do trabalho.
        """
        if horario in self.agenda:
            raise ValueError("Horário já existe na agenda.")
        self.agenda.append(horario)

    def remover_horario(self, horario: str):
        """Remove um horário da agenda.

        Levanta ValueError se o horário não existir.
        """
        if horario not in self.agenda:
            raise ValueError("Horário não encontrado na agenda.")
        self.agenda.remove(horario)

    def disponivel(self, horario: str) -> bool:
        """Retorna True se o horário estiver disponível na agenda."""
        return horario in self.agenda

    def __repr__(self) -> str:
        return f"Medico(nome={self.nome!r}, especialidade={self.especialidade!r})"
