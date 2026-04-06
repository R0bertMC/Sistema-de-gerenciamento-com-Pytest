"""Módulo de agendamento.

Controle simples do ciclo de vida de uma consulta médica. As regras foram
definidas para facilitar testes e compreensão — idéias mais complexas (por
exemplo, persistência ou concorrência) ficam fora do escopo deste exercício.

Autores: Robert Martins e Julie Braga
"""


class Agendamento:
    """Representa um agendamento entre um `Paciente` e um `Medico`.

    Status possíveis: CRIADO, CONFIRMADO, REALIZADO, CANCELADO.
    """

    def __init__(self, paciente, medico, horario: str):
        self.paciente = paciente
        self.medico = medico
        self.horario = horario
        self.status = "CRIADO"

    def confirmar(self):
        """Confirma o agendamento removendo o horário da agenda do médico.

        Só é permitido confirmar se o agendamento estiver em `CRIADO`, o
        paciente estiver ativo e o médico estiver disponível naquele horário.
        """
        if self.status != "CRIADO":
            raise ValueError("Só é possível confirmar um agendamento recém-criado.")
        if not self.paciente.ativo:
            raise ValueError("Paciente inativo não pode confirmar agendamento.")
        if not self.medico.disponivel(self.horario):
            raise ValueError("Médico não está disponível neste horário.")
        self.status = "CONFIRMADO"
        self.medico.remover_horario(self.horario)

    def realizar(self):
        """Marca o agendamento como realizado.

        Só pode ser chamado se estiver `CONFIRMADO`.
        """
        if self.status != "CONFIRMADO":
            raise ValueError("A consulta só pode ser realizada se estiver confirmada.")
        self.status = "REALIZADO"

    def cancelar(self):
        """Cancela o agendamento.

        Se o agendamento já estava `CONFIRMADO`, o horário volta para a agenda
        do médico. Se já tiver sido `REALIZADO`, não liberamos o horário de
        volta — essa regra foi definida pelo enunciado do exercício.
        """
        if self.status == "CONFIRMADO":
            # Restauramos o horário ao médico somente quando necessário.
            self.medico.adicionar_horario(self.horario)
        # Se o agendamento já estiver REALIZADO, mantemos o status REALIZADO no
        # sentido prático; aqui definimos que cancelar sempre coloca no estado
        # CANCELADO (conforme contrato do exercício).
        self.status = "CANCELADO"

    def __repr__(self) -> str:
        return f"Agendamento(paciente={self.paciente!r}, medico={self.medico!r}, horario={self.horario!r}, status={self.status!r})"
