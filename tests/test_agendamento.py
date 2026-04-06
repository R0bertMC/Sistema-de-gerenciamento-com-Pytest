import pytest
from src.paciente import Paciente
from src.medico import Medico
from src.agendamento import Agendamento

def test_confirmar_agendamento_valido():
    p = Paciente("Carlos", "12345678901")
    m = Medico("Dra. Paula", "Ortopedia")
    m.adicionar_horario("2025-10-22 09:00")
    a = Agendamento(p, m, "2025-10-22 09:00")

    a.confirmar()
    assert a.status == "CONFIRMADO"
    assert "2025-10-22 09:00" not in m.agenda

def test_paciente_inativo_nao_confirma():
    p = Paciente("Lucas", "12345678901", ativo=False)
    m = Medico("Dr. Lúcio", "Clínico")
    m.adicionar_horario("2025-10-23 15:00")
    a = Agendamento(p, m, "2025-10-23 15:00")

    with pytest.raises(ValueError):
        a.confirmar()


def test_confirmar_medico_indisponivel():
    p = Paciente("Ana", "12345678901")
    m = Medico("Dr. Fábio", "Dermatologia")
    # Não adiciona o horário à agenda do médico
    a = Agendamento(p, m, "2025-10-24 10:00")

    with pytest.raises(ValueError):
        a.confirmar()


def test_realizar_sem_confirmar_gera_erro():
    p = Paciente("Paulo", "12345678901")
    m = Medico("Dra. Rita", "Ginecologia")
    m.adicionar_horario("2025-10-25 08:00")
    a = Agendamento(p, m, "2025-10-25 08:00")

    with pytest.raises(ValueError):
        a.realizar()


def test_cancelar_confirmado_restaura_horario():
    p = Paciente("Mariana", "12345678901")
    m = Medico("Dr. Edson", "Oftalmologia")
    m.adicionar_horario("2025-10-26 14:00")
    a = Agendamento(p, m, "2025-10-26 14:00")

    a.confirmar()
    assert a.status == "CONFIRMADO"
    assert "2025-10-26 14:00" not in m.agenda

    a.cancelar()
    assert a.status == "CANCELADO"
    assert "2025-10-26 14:00" in m.agenda


def test_cancelar_criado_nao_adiciona_duplicado():
    p = Paciente("Roberto", "12345678901")
    m = Medico("Dr. Nilo", "Neurologia")
    m.adicionar_horario("2025-10-27 09:00")
    a = Agendamento(p, m, "2025-10-27 09:00")

    # cancelar sem confirmar não deve tentar re-adicionar (não duplica)
    a.cancelar()
    assert a.status == "CANCELADO"
    # ainda existe exatamente uma ocorrência do horário na agenda
    assert m.agenda.count("2025-10-27 09:00") == 1
