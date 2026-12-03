from model.excecoes import DadosInvalidosError
from model.oficial import Tenente
from model.praca import Cabo, Sargento, Soldado


class MilitarFactory:
    # Cada texto aceito aponta para a classe que deve ser criada.
    _REGISTRO = {
        "soldado": Soldado,
        "sd": Soldado,
        "cabo": Cabo,
        "cb": Cabo,
        "sargento": Sargento,
        "sgt": Sargento,
        "tenente": Tenente,
        "ten": Tenente,
    }

    @classmethod
    def criar(cls, graduacao, nome, matricula, antiguidade):
        chave = str(graduacao).strip().lower()
        if chave not in cls._REGISTRO:
            raise DadosInvalidosError(
                f"Graduação desconhecida: {graduacao!r}. "
                f"Opções: {', '.join(cls.graduacoes_disponiveis())}."
            )
        classe = cls._REGISTRO[chave]
        return classe(nome, matricula, antiguidade)

    @classmethod
    def graduacoes_disponiveis(cls):
        nomes = []
        for classe in cls._REGISTRO.values():
            nome = classe.GRADUACAO.lower()
            if nome not in nomes:
                nomes.append(nome)
        nomes.sort()
        return nomes
