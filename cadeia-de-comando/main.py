from model.excecoes import QuartelError
from model.quartel import Quartel

EFETIVO_EXEMPLO = [
    ("TEN", "Almeida", "1001", 1),
    ("TEN", "Barbosa", "1002", 2),
    ("TEN", "Carvalho", "1003", 3),
    ("TEN", "Lazaro", "1004", 4),
    ("TEN", "Dotta", "1005", 6),
    ("TEN", "Maximo", "1006", 5),
    ("SGT", "Dias", "2001", 1),
    ("SGT", "Esteves", "2002", 2),
    ("SGT", "Fortes", "2003", 3),
    ("SGT", "Nunes", "2004", 4),
    ("SGT", "Foutoura", "2005", 5),
    ("SGT", "Didomenico", "2006",6),
    ("SGT", "Costa", "2007", 7),
    ("SGT", "Borba", "2008", 8),
    ("CB", "Gomes", "3001", 1),
    ("CB", "Henrique", "3002", 2),
    ("CB", "Ibrahim", "3003", 3),
    ("CB", "Junqueira", "3004", 4),
    ("CB", "De Moraes", "3005", 5),
    ("CB", "Amaro", "3006", 6),
    ("CB", "Leiria", "3007", 7),
    ("CB", "Pedroso", "3008", 8),
    ("CB", "Montanha", "3009", 9),
    ("CB", "Maycon", "3010", 10),
    ("SD", "Klein", "4001", 1),
    ("SD", "Lopes", "4002", 2),
    ("SD", "Machado", "4003", 3),
    ("SD", "Vicentini", "4004", 4),
    ("SD", "Oliveira", "4005", 5),
    ("SD", "Pereira", "4006", 6),
    ("SD", "Quintana", "4007", 7),
    ("SD", "Ramos", "4008", 8),
    ("SD", "Silva", "4009", 9),
    ("SD", "Teixeira", "4010", 10),
    ("SD", "Uchoa", "4011", 11),
    ("SD", "Vieira", "4012", 12),
]

def chave_hierarquia(militar):
    """Ordena do posto mais alto para o mais baixo; no empate, o mais antigo primeiro."""
    return (-militar.NIVEL, militar.antiguidade)

def ler_texto(mensagem):
    return input(mensagem).strip()

def ler_inteiro(mensagem):
    while True:
        texto = input(mensagem).strip()
        if texto.isdigit() and int(texto) > 0:
            return int(texto)
        print("Digite um número inteiro maior que zero.")

def mostrar_menu(quartel):
    print()
    print("=" * 52)
    print(f"  CADEIA DE COMANDO - {quartel.nome}")
    print(f"  Próxima guarda: {quartel.proxima_data:%d/%m/%Y}")
    print("=" * 52)
    print("1 - Ver efetivo")
    print("2 - Cadastrar militar")
    print("3 - Gerar guarda do próximo dia")
    print("4 - Ver histórico de guardas")
    print("5 - Dar baixa em militar")
    print("6 - Dar alta em militar")
    print("7 - Ver soldo de militar")
    print("0 - Sair")

def mostrar_efetivo(quartel):
    efetivo = quartel.efetivo
    efetivo.sort(key=chave_hierarquia)
    print()
    print(f"{'GRAD':<5}{'NOME':<12}{'MAT.':<7}{'ANTIG.':<8}{'SERVIÇOS':<10}SITUAÇÃO")
    print("-" * 52)
    for militar in efetivo:
        print(
            f"{militar.SIGLA.upper():<5}{militar.nome:<12}{militar.matricula:<7}"
            f"{militar.antiguidade:<8}{militar.servicos_tirados:<10}{militar.estado}"
        )
    print("-" * 52)
    aptos = quartel.contagem_aptos()
    texto = ""
    for graduacao, total in aptos.items():
        texto = texto + f"{graduacao}: {total}  "
    print(f"Aptos -> {texto}")

def cadastrar_militar(quartel):
    print("\nGraduações: soldado (sd), cabo (cb), sargento (sgt), tenente (ten)")
    graduacao = ler_texto("Graduação: ")
    nome = ler_texto("Nome de guerra: ")
    matricula = ler_texto("Matrícula: ")
    antiguidade = ler_inteiro("Antiguidade (1 = mais antigo): ")
    militar = quartel.cadastrar(graduacao, nome, matricula, antiguidade)
    print(f"\nCadastrado: {militar.apresentar_se()}")

def gerar_guarda(quartel):
    print()
    quartel.gerar_guarda()

def mostrar_historico(quartel):
    print()
    print(quartel.historico.resumo())

def dar_baixa(quartel):
    matricula = ler_texto("Matrícula do militar: ")
    militar = quartel.baixar(matricula)
    print(f"\n{militar} agora está: {militar.estado}")

def dar_alta(quartel):
    matricula = ler_texto("Matrícula do militar: ")
    militar = quartel.dar_alta(matricula)
    print(f"\n{militar} agora está: {militar.estado}")

def ver_soldo(quartel):
    matricula = ler_texto("Matrícula do militar: ")
    militar = quartel.buscar(matricula)
    soldo = militar.calcular_soldo()
    print(f"\n{militar} tem soldo mensal de: R$ {soldo:.2f}")

def main():
    quartel = Quartel("Quartel 2º CIA MEC")
    for graduacao, nome, matricula, antiguidade in EFETIVO_EXEMPLO:
        quartel.cadastrar(graduacao, nome, matricula, antiguidade)

    while True:
        mostrar_menu(quartel)
        opcao = ler_texto("Escolha uma opção: ")
        try:
            if opcao == "1":
                mostrar_efetivo(quartel)
            elif opcao == "2":
                cadastrar_militar(quartel)
            elif opcao == "3":
                gerar_guarda(quartel)
            elif opcao == "4":
                mostrar_historico(quartel)
            elif opcao == "5":
                dar_baixa(quartel)
            elif opcao == "6":
                dar_alta(quartel)
            elif opcao == "7":
                ver_soldo(quartel)
            elif opcao == "0":
                print("Encerrando o sistema.")
                break
            else:
                print("Opção inválida.")
        except QuartelError as erro:
            print(f"\nERRO: {erro}")
if __name__ == "__main__":
    main()
