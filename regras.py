"""Regras de negócio do sistema (funções puras, fáceis de testar).

RN01: equipamento já emprestado não pode ser emprestado de novo.
RN02: o prazo de devolução não pode ser anterior à data de saída.
RN03: empréstimo não devolvido e com prazo vencido fica ATRASADO.
"""
from datetime import date


class RegraDeNegocioErro(Exception):
    """Erro levantado quando uma regra de negócio é violada."""


def validar_prazo(data_saida: date, prazo: date) -> None:
    """RN02: prazo não pode ser anterior à data de saída."""
    if prazo < data_saida:
        raise RegraDeNegocioErro(
            "O prazo de devolução não pode ser anterior à data de saída."
        )


def validar_disponibilidade(situacao_equipamento: str) -> None:
    """RN01: só é possível emprestar equipamento disponível."""
    if situacao_equipamento != "disponivel":
        raise RegraDeNegocioErro("Este equipamento já está emprestado.")


def situacao_emprestimo(prazo: date, devolvido_em, hoje: date) -> str:
    """RN03: devolve 'devolvido', 'atrasado' ou 'emprestado'."""
    if devolvido_em is not None:
        return "devolvido"
    if prazo < hoje:
        return "atrasado"
    return "emprestado"
