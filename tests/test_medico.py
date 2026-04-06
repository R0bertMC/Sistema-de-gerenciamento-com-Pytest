import pytest
from src.medico import Medico

def test_adicionar_e_remover_horario():
    m = Medico("Dr. José", "Cardiologia")
    m.adicionar_horario("2025-10-20 10:00")
    assert "2025-10-20 10:00" in m.agenda
    m.remover_horario("2025-10-20 10:00")
    assert "2025-10-20 10:00" not in m.agenda

def test_horario_duplicado():
    m = Medico("Dr. Ana", "Pediatria")
    m.adicionar_horario("2025-10-20 11:00")
    with pytest.raises(ValueError):
        m.adicionar_horario("2025-10-20 11:00")


def test_remover_horario_inexistente():
    m = Medico("Dr. Carlos", "Ortopedia")
    with pytest.raises(ValueError):
        m.remover_horario("2025-11-01 10:00")
