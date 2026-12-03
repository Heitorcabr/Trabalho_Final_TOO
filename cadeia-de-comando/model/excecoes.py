"""Exceções próprias do sistema.
Todas herdam de QuartelError, o que permite capturar qualquer erro de
regra de negócio com um único `except QuartelError`.
"""
class QuartelError(Exception):
    """Erro base de todas as regras de negócio do quartel."""


class DadosInvalidosError(QuartelError):
    """Dados de cadastro inválidos (nome vazio, antiguidade negativa etc.)."""


class TransicaoInvalidaError(QuartelError):
    """Mudança de estado não permitida (ex.: baixar quem está de serviço)."""


class MilitarIndisponivelError(QuartelError):
    """Militar não pode ser escalado na data pedida."""


class EfetivoInsuficienteError(QuartelError):
    """Não há militares disponíveis suficientes para compor a guarda."""


class GuardaInvalidaError(QuartelError):
    """A guarda não tem a composição exigida (1 Ten, 1 Sgt, 1 Cb, 9 Sd)."""
