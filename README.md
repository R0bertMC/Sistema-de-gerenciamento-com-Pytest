# 🩺 Sistema de Agendamento de Consultas Médicas

Trabalho desenvolvido para a disciplina **Teste e Qualidade de Software**, ministrada pelo professor **Jackson Azevedo**.

---

## 👥 Autores

- Robert Martins
- Julie Braga

---

## 🎯 Objetivo

O projeto tem como objetivo criar e testar um **módulo de regras de negócio** para um sistema de agendamento de consultas médicas.
O foco está na **aplicação de testes unitários com pytest**, **cobertura de código com pytest-cov** e **documentação dos resultados**.

---

## 🧩 Estrutura do Projeto

```
sistema-agendamento/
│
├── requirements.txt
├── pytest.ini
│
├── src/
│   ├── paciente.py
│   ├── medico.py
│   └── agendamento.py
│
└── tests/
    ├── test_paciente.py
    ├── test_medico.py
    └── test_agendamento.py
```

---

## 👩‍⚕️ Classes Principais

### 1. Paciente

* **Atributos:**

  * nome: str
  * cpf: str
  * ativo: bool = True

* **Regras:**

  * O CPF deve ter **11 dígitos numéricos**, senão lança `ValueError`.
  * Pacientes **inativos** não podem realizar agendamentos.

---

### 2. Médico

* **Atributos:**

  * nome: str
  * especialidade: str
  * agenda: list

* **Métodos:**

  * `adicionar_horario(horario: str)`
  * `remover_horario(horario: str)`
  * `disponivel(horario: str) -> bool`

* **Regras:**

  * Não permitir **horários duplicados**.
  * Não permitir **remoção de horários inexistentes**.

---

### 3. Agendamento

* **Atributos:**

  * paciente: Paciente
  * medico: Medico
  * horario: str
  * status: str = "CRIADO"

* **Regras de processo:**

  * `confirmar()` → só pode confirmar se o médico estiver disponível e o paciente ativo.
  * `realizar()` → só pode ser chamado se o agendamento estiver **CONFIRMADO**.
  * `cancelar()` → pode ser chamado a qualquer momento, mas **não libera o horário se já estiver REALIZADO**.

---

## 🧪 Testes Unitários

Os testes estão organizados dentro da pasta `tests/`:

* `test_paciente.py` → valida criação de pacientes e CPF.
* `test_medico.py` → valida controle da agenda de horários.
* `test_agendamento.py` → valida o ciclo de vida do agendamento (criar, confirmar, realizar, cancelar).

---

## ⚙️ Como Executar o Projeto

### 1. Criar ambiente virtual

```bash
python -m venv env
```

### 2. Ativar ambiente (Windows)

```bash
env\Scripts\activate
```

### 3. Instalar dependências

```bash
pip install -r requirements.txt
```

### 4. Executar testes

```bash
pytest
```

---

## 📊 Cobertura de Código

### Cobertura no terminal

```bash
pytest --cov=src --cov-report=term-missing
```

### Cobertura em HTML

```bash
pytest --cov=src --cov-report=html
```

### Relatório HTML completo (opcional)

```bash
pytest --html=report.html --self-contained-html
```

---

## 🧾 Conclusão

O sistema foi desenvolvido seguindo os conceitos de **TDD (Test-Driven Development)**, priorizando boas práticas e alta cobertura de testes.
O código foi dividido em módulos independentes, o que facilita a manutenção e a reutilização.
Os testes garantem o funcionamento correto das regras de negócio e demonstram a aplicação prática de **pytest** e **pytest-cov**.
