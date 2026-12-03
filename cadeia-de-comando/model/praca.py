"""Praças: Soldado, Cabo e Sargento.

No Exército, praças têm GRADUAÇÃO (oficiais têm POSTO).
"""

from abc import abstractmethod

from model.militar import Militar


class Praca(Militar):
    """Classe abstrata intermediária: segundo nível de herança."""

    TIPO_PATENTE = "graduação"

    @property
    def categoria(self) -> str:
        return "Praça"

    @property
    @abstractmethod
    def soldo_base(self) -> float:
        """Soldo base da graduação."""

    def calcular_soldo(self) -> float:
        return self.soldo_base


class Soldado(Praca):
    GRADUACAO = "Soldado"
    SIGLA = "Sd"
    NIVEL = 1
    FUNCAO_GUARDA = "Sentinela"

    @property
    def soldo_base(self) -> float:
        return 1800.00


class Cabo(Praca):
    GRADUACAO = "Cabo"
    SIGLA = "Cb"
    NIVEL = 2
    FUNCAO_GUARDA = "Cabo da Guarda"

    @property
    def soldo_base(self) -> float:
        return 2200.00


class Sargento(Praca):
    GRADUACAO = "Sargento"
    SIGLA = "Sgt"
    NIVEL = 3
    FUNCAO_GUARDA = "Comandante da Guarda"

    @property
    def soldo_base(self) -> float:
        return 4000.00
