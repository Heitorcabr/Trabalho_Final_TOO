from model.excecoes import GuardaInvalidaError
from model.oficial import Tenente
from model.praca import Cabo, Sargento, Soldado

# (classe, quantidade) na ordem de comando: do mais alto ao mais baixo.
COMPOSICAO = [
    (Tenente, 1),
    (Sargento, 1),
    (Cabo, 1),
    (Soldado, 9),
]

class ServicoGuarda:
    def __init__(self, data):
        self._data = data
        self._militares = []
        self._observadores = []

    @property
    def data(self):
        return self._data

    @property
    def militares(self):
        return list(self._militares)

    @property
    def oficial_de_dia(self):
        if len(self._militares) == 0:
            return None
        return self._militares[0]

    def adicionar_observador(self, observador):
        self._observadores.append(observador)

    def montar(self, efetivo, rodizio):
        """Escolhe a guarda pelo rodízio, valida e avisa os observadores.

        Se faltar gente, o erro acontece ANTES de qualquer mudança:
        nenhum contador é alterado e nenhum observador é avisado.
        """
        if len(self._militares) > 0:
            raise GuardaInvalidaError("Esta guarda já foi montada.")

        escolhidos = []
        for classe, quantidade in COMPOSICAO:
            for militar in rodizio.escolher(efetivo, classe, quantidade):
                escolhidos.append(militar)

        self.validar(escolhidos)
        self._militares = escolhidos
        self._notificar()

    def validar(self, militares):
        """Confere a composição e a cadeia de comando; lança erro se algo estiver errado."""
        for classe, quantidade in COMPOSICAO:
            total = 0
            for militar in militares:
                if isinstance(militar, classe):
                    total += 1
            if total != quantidade:
                raise GuardaInvalidaError(
                    f"Composição inválida: {total} {classe.GRADUACAO}(s), "
                    f"esperado {quantidade}."
                )

        # A lista está na ordem de comando: Ten, Sgt, Cb, depois os Sd.
        tenente, sargento, cabo, soldado = militares[0], militares[1], militares[2], militares[3]
        if not tenente.pode_comandar(sargento):
            raise GuardaInvalidaError("O Oficial de Dia deve comandar o Sargento.")
        if not sargento.pode_comandar(cabo):
            raise GuardaInvalidaError("O Comandante da Guarda deve comandar o Cabo.")
        if not cabo.pode_comandar(soldado):
            raise GuardaInvalidaError("O Cabo da Guarda deve comandar os Soldados.")

    def _notificar(self):
        for observador in self._observadores:
            observador.atualizar(self)
