from datetime import date

import pytest

from regras import (RegraDeNegocioErro, situacao_emprestimo,
                    validar_disponibilidade, validar_prazo)


def test_rn01_equipamento_disponivel_passa():
    validar_disponibilidade("disponivel")


def test_rn01_equipamento_emprestado_e_recusado():
    with pytest.raises(RegraDeNegocioErro):
        validar_disponibilidade("emprestado")


def test_rn02_prazo_anterior_a_saida_e_recusado():
    with pytest.raises(RegraDeNegocioErro):
        validar_prazo(date(2026, 12, 10), date(2026, 12, 9))


def test_rn02_prazo_igual_ou_posterior_passa():
    validar_prazo(date(2026, 12, 10), date(2026, 12, 10))
    validar_prazo(date(2026, 12, 10), date(2026, 12, 20))


def test_rn03_no_prazo_fica_emprestado():
    assert situacao_emprestimo(date(2026, 12, 10), None, date(2026, 12, 4)) == "emprestado"


def test_rn03_vencido_fica_atrasado():
    assert situacao_emprestimo(date(2026, 12, 1), None, date(2026, 12, 4)) == "atrasado"


def test_rn03_devolvido_nunca_e_atrasado():
    assert situacao_emprestimo(date(2026, 12, 1), "2026-12-02", date(2026, 12, 4)) == "devolvido"
