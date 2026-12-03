from model.excecoes import EfetivoInsuficienteError


def chave_do_rodizio(militar):
    if militar.ultimo_servico is None:
        ultimo = 0
    else:
        ultimo = militar.ultimo_servico.toordinal()
    return (militar.servicos_tirados, ultimo, militar.antiguidade)


class Rodizio:
    def escolher(self, efetivo, classe, quantidade):
        """Escolhe `quantidade` militares da `classe` (ex.: Soldado) pelo rodízio."""
        disponiveis = []
        for militar in efetivo:
            if isinstance(militar, classe) and militar.pode_ser_escalado():
                disponiveis.append(militar)

        if len(disponiveis) < quantidade:
            raise EfetivoInsuficienteError(
                f"Efetivo insuficiente de {classe.GRADUACAO}: "
                f"precisa de {quantidade}, mas só há {len(disponiveis)} disponível(is)."
            )

        disponiveis.sort(key=chave_do_rodizio)
        return disponiveis[:quantidade]
