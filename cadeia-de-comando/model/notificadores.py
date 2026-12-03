"""Observadores concretos: cada um reage de um jeito quando a guarda é escalada."""

from model.observador import Observador


class AtualizadorServico(Observador):
    """Soma +1 serviço para cada militar da guarda e guarda a data."""

    def atualizar(self, guarda):
        for militar in guarda.militares:
            militar.registrar_servico(guarda.data)


class Historico(Observador):
    """Guarda todas as guardas já escaladas."""

    def __init__(self):
        self._guardas = []

    def atualizar(self, guarda):
        self._guardas.append(guarda)

    @property
    def guardas(self):
        return list(self._guardas)

    def quantidade(self):
        return len(self._guardas)

    def resumo(self):
        if len(self._guardas) == 0:
            return "Nenhuma guarda escalada ainda."
        linhas = []
        for guarda in self._guardas:
            linhas.append(f"{guarda.data:%d/%m/%Y} - Oficial de Dia: {guarda.oficial_de_dia}")
        return "\n".join(linhas)


class Relatorio(Observador):
    """Monta (e imprime) a nota de serviço da guarda."""

    def __init__(self, nome_quartel, imprimir=True):
        self._nome_quartel = nome_quartel
        self._imprimir = imprimir

    def gerar_texto(self, guarda):
        linhas = []
        linhas.append("=" * 52)
        linhas.append(f"NOTA DE SERVIÇO - GUARDA DO {self._nome_quartel.upper()}")
        linhas.append(f"Data: {guarda.data:%d/%m/%Y}")
        linhas.append("=" * 52)
        for militar in guarda.militares:
            sigla = militar.SIGLA.upper()
            linhas.append(
                f"{sigla:<4}{militar.FUNCAO_GUARDA:<22}{militar.matricula:<8}{militar.nome}"
            )
        linhas.append("-" * 52)
        linhas.append(f"Total: {len(guarda.militares)} militares")
        return "\n".join(linhas)

    def atualizar(self, guarda):
        if self._imprimir:
            print(self.gerar_texto(guarda))
