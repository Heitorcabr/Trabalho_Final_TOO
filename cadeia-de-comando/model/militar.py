from abc import ABC, abstractmethod
from datetime import date

from model.estado_militar import EstadoMilitar
from model.estados_concretos import Apto
from model.excecoes import DadosInvalidosError, MilitarIndisponivelError


class Militar(ABC):
    GRADUACAO: str = ""      # nome do posto/graduação (ex.: "Sargento")
    SIGLA: str = ""          # abreviação usual (ex.: "Sgt")
    NIVEL: int = 0           # nível hierárquico: maior = mais alto
    FUNCAO_GUARDA: str = ""  # função exercida no serviço de guarda

    def __init__(self, nome: str, matricula: str, antiguidade: int):
        """
        antiguidade: posição de antiguidade no quadro; MENOR número = MAIS antigo.
        """
        nome = (nome or "").strip()
        matricula = str(matricula or "").strip()
        if not nome:
            raise DadosInvalidosError("O nome do militar não pode ser vazio.")
        if not matricula:
            raise DadosInvalidosError("A matrícula do militar não pode ser vazia.")
        if not isinstance(antiguidade, int) or antiguidade < 1:
            raise DadosInvalidosError("A antiguidade deve ser um inteiro maior que zero.")

        self._nome = nome
        self._matricula = matricula
        self._antiguidade = antiguidade
        self._estado: EstadoMilitar = Apto()
        self._servicos_tirados = 0
        self._ultimo_servico = None  # guarda uma data (date) ou None

    # ---- leitura (encapsulamento: sem setters públicos) -----------------
    @property
    def nome(self) -> str:
        return self._nome

    @property
    def matricula(self) -> str:
        return self._matricula

    @property
    def antiguidade(self) -> int:
        return self._antiguidade

    @property
    def estado(self) -> EstadoMilitar:
        return self._estado

    @property
    def servicos_tirados(self) -> int:
        return self._servicos_tirados

    @property
    def ultimo_servico(self):
        return self._ultimo_servico

    # ---- comportamento polimórfico (cada subclasse define) -------------
    @property
    @abstractmethod
    def categoria(self) -> str:
        """'Praça' ou 'Oficial'."""

    @abstractmethod
    def calcular_soldo(self) -> float:
        """Soldo mensal (valores ilustrativos, não oficiais)."""

    # ---- comportamento comum -------------------------------------------
    def apresentar_se(self) -> str:
        return f"{self.GRADUACAO} {self._nome} (mat. {self._matricula})"

    def pode_comandar(self, outro: "Militar") -> bool:
        return self.NIVEL > outro.NIVEL

    # ---- situação (delegada ao State) ----------------------------------
    def pode_ser_escalado(self) -> bool:
        return self._estado.pode_ser_escalado()

    def registrar_servico(self, data: date) -> None:
        if not self._estado.pode_ser_escalado():
            raise MilitarIndisponivelError(
                f"{self} não pode ser escalado: situação '{self._estado}'."
            )
        self._servicos_tirados += 1
        self._ultimo_servico = data

    def baixar(self) -> None:
        self._estado = self._estado.baixar()

    def dar_alta(self) -> None:
        self._estado = self._estado.dar_alta()

    def __str__(self) -> str:
        return f"{self.SIGLA} {self._nome}"

    def __repr__(self) -> str:
        return (
            f"{type(self).__name__}(nome={self._nome!r}, matricula={self._matricula!r}, "
            f"antiguidade={self._antiguidade})"
        )
