"""Oficiais: por enquanto só o Tenente (suficiente para a guarda).

No Exército, oficiais têm POSTO (praças têm graduação).
"""

from abc import abstractmethod

from model.militar import Militar


class Oficial(Militar):
    """Classe abstrata intermediária: segundo nível de herança."""

    TIPO_PATENTE = "posto"
    GRATIFICACAO_REPRESENTACAO = 0.10  # 10% sobre o soldo base (valor ilustrativo)

    @property
    def categoria(self) -> str:
        return "Oficial"

    @property
    @abstractmethod
    def soldo_base(self) -> float:
        """Soldo base do posto."""

    def calcular_soldo(self) -> float:
        # Comportamento diferente do de Praça: oficiais somam uma gratificação.
        return round(self.soldo_base * (1 + self.GRATIFICACAO_REPRESENTACAO), 2)

    def apresentar_se(self) -> str:
        return f"{self.GRADUACAO} {self._nome} (mat. {self._matricula}) - Oficial"


class Tenente(Oficial):
    GRADUACAO = "Tenente"
    SIGLA = "Ten"
    NIVEL = 4
    FUNCAO_GUARDA = "Oficial de Dia"

    @property
    def soldo_base(self) -> float:
        return 8000.00
