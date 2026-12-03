"""Interface do padrão Observer.

O ServicoGuarda (o "sujeito") não sabe o que cada observador faz: ele só
chama `atualizar(guarda)` em todos quando a guarda é escalada.
"""

from abc import ABC, abstractmethod


class Observador(ABC):
    @abstractmethod
    def atualizar(self, guarda):
        """Chamado automaticamente quando uma guarda é escalada."""
