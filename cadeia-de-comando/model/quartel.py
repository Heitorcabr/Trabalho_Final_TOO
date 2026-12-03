from datetime import date, timedelta

from model.rodizio import Rodizio
from model.servico_guarda import ServicoGuarda
from model.excecoes import DadosInvalidosError
from model.militar_factory import MilitarFactory
from model.notificadores import AtualizadorServico, Historico, Relatorio


class Quartel:
    def __init__(self, nome, data_inicial=None, imprimir=True):

        self._nome = nome
        self._efetivo = []
        self._rodizio = Rodizio()
        self._atualizador = AtualizadorServico()
        self._historico = Historico()
        self._relatorio = Relatorio(nome, imprimir)
        if data_inicial is None:
            data_inicial = date.today()
        self._proxima_data = data_inicial

    @property
    def nome(self):
        return self._nome

    @property
    def efetivo(self):
        return list(self._efetivo)

    @property
    def historico(self):
        return self._historico

    @property
    def proxima_data(self):
        return self._proxima_data

    # ---- efetivo -------------------------------------------------------
    def cadastrar(self, graduacao, nome, matricula, antiguidade):
        militar = MilitarFactory.criar(graduacao, nome, matricula, antiguidade)
        for outro in self._efetivo:
            if outro.matricula == militar.matricula:
                raise DadosInvalidosError(
                    f"Já existe um militar com a matrícula {militar.matricula}."
                )
        self._efetivo.append(militar)
        return militar

    def buscar(self, matricula):
        matricula = str(matricula).strip()
        for militar in self._efetivo:
            if militar.matricula == matricula:
                return militar
        raise DadosInvalidosError(f"Matrícula {matricula} não encontrada.")

    def baixar(self, matricula):
        militar = self.buscar(matricula)
        militar.baixar()
        return militar

    def dar_alta(self, matricula):
        militar = self.buscar(matricula)
        militar.dar_alta()
        return militar

    def contagem_aptos(self):
        """Quantos militares aptos existem por graduação, ex.: {'Soldado': 12}."""
        contagem = {}
        for militar in self._efetivo:
            if militar.pode_ser_escalado():
                graduacao = militar.GRADUACAO
                contagem[graduacao] = contagem.get(graduacao, 0) + 1
        return contagem

    # ---- escala --------------------------------------------------------
    def gerar_guarda(self):
        """Gera a guarda da próxima data e avança a data em 1 dia."""
        guarda = ServicoGuarda(self._proxima_data)
        # Ordem importa: primeiro atualiza os contadores, depois registra e imprime.
        guarda.adicionar_observador(self._atualizador)
        guarda.adicionar_observador(self._historico)
        guarda.adicionar_observador(self._relatorio)
        guarda.montar(self._efetivo, self._rodizio)
        self._proxima_data = self._proxima_data + timedelta(days=1)
        return guarda
