import pytest
from src.paciente import Paciente

def test_criar_paciente_valido():
    p = Paciente("Maria", "12345678901")
    assert p.nome == "Maria"
    assert p.ativo is True

def test_cpf_invalido():
    with pytest.raises(ValueError):
        Paciente("João", "123")
