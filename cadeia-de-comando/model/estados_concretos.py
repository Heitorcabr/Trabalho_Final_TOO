from model.estado_militar import EstadoMilitar

class Apto(EstadoMilitar):
    nome = "Apto"

    def pode_ser_escalado(self) -> bool:
        return True

    def baixar(self) -> EstadoMilitar:
        return Baixado()


class Baixado(EstadoMilitar):
    nome = "Baixado"

    def pode_ser_escalado(self) -> bool:
        return False

    def dar_alta(self) -> EstadoMilitar:
        return Apto()
