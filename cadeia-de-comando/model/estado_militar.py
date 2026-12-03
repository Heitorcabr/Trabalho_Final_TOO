from abc import ABC, abstractmethod

from model.excecoes import TransicaoInvalidaError


class EstadoMilitar(ABC):
    """Contrato comum a todos os estados do militar."""

    @property
    @abstractmethod
    def nome(self) -> str:
        """Nome legível do estado."""

    @abstractmethod
    def pode_ser_escalado(self) -> bool:
        """Diz se o militar pode ser escalado para serviço."""

    def _recusar(self, acao: str):
        raise TransicaoInvalidaError(
            f"Não é possível {acao} com o militar em situação '{self.nome}'."
        )

    def baixar(self) -> "EstadoMilitar":
        self._recusar("dar baixa")

    def dar_alta(self) -> "EstadoMilitar":
        self._recusar("dar alta")

    def __str__(self) -> str:
        return self.nome

    def __repr__(self) -> str:
        return f"{type(self).__name__}()"
