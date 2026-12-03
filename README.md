# Cadeia de Comando: Gestão Militar Orientada a Objetos

Trabalho Prático de Tecnologia Orientada a Objetos (TOO) - Bacharelado em Ciência da Computação.

**Aluno:** Heitor Crivéllo Arantes

## Tema e objetivo

Sistema de gestão de um **quartel brasileiro** com foco na **escala do serviço de guarda**.

Cada dia, o sistema escolhe automaticamente a guarda, composta por:

| Quantidade | Graduação | Função na guarda |
|---|---|---|
| 1 | Tenente | Oficial de Dia |
| 1 | Sargento | Comandante da Guarda |
| 1 | Cabo | Cabo da Guarda |
| 9 | Soldado | Sentinela |

A escolha é feita por **rodízio**: quem tirou menos serviços vai primeiro, para que todos
tirem uma quantidade parecida. O objetivo do projeto é aplicar os pilares da POO e três
padrões de projeto (Factory, State e Observer) em um problema com regras reais.

## Sugestão de demonstração e teste

Requer apenas Python 3.9+ (nenhuma biblioteca externa).

```
python main.py
```

Abre um menu interativo:

```
1 - Ver efetivo
2 - Cadastrar militar
3 - Gerar guarda do próximo dia
4 - Ver histórico de guardas
5 - Dar baixa em militar
6 - Dar alta em militar
7 - Ver soldo de militar
0 - Sair
```

Sugestão de demonstração: (1) ver o efetivo; (3) gerar a guarda duas ou três vezes e ver
o rodízio trocar os soldados; (5) dar baixa em vários soldados até sobrarem menos de 9 e
(3) gerar a guarda de novo para ver o erro de efetivo insuficiente; (6) dar alta e gerar de novo.

## Estrutura de pastas

```
cadeia-de-comando/
├── main.py                  # menu interativo (demonstração e testes)
├── README.md
└── model/
    ├── __init__.py
    ├── excecoes.py          # erros próprios do sistema
    ├── militar.py           # Militar (abstrata)
    ├── praca.py             # Praca (abstrata), Soldado, Cabo e Sargento
    ├── oficial.py           # Oficial (abstrata) e Tenente
    ├── militar_factory.py   # padrão Factory
    ├── estado_militar.py    # padrão State: interface
    ├── estados_concretos.py # padrão State: Apto e Baixado
    ├── rodizio.py           # escolha da guarda por rodízio
    ├── servico_guarda.py    # composição e validação da guarda
    ├── observador.py        # padrão Observer: interface
    ├── notificadores.py     # padrão Observer: observadores concretos
    └── quartel.py           # Quartel: efetivo + geração da guarda
```

## Classes

| Classe | Descrição |
|---|---|
| `Militar` (abstrata) | Base de todos os militares: nome, matrícula, antiguidade, estado, contador de serviços. |
| `Praca` (abstrata) | Militares com **graduação**: Soldado, Cabo e Sargento. |
| `Oficial` (abstrata) | Militares com **posto**; recebe gratificação no soldo. |
| `Soldado`, `Cabo`, `Sargento`, `Tenente` | Classes concretas, cada uma com nível hierárquico, soldo e função na guarda. |
| `MilitarFactory` | Fábrica: cria o militar certo a partir do texto da graduação (ex.: `"SGT"`). |
| `EstadoMilitar` (abstrata), `Apto`, `Baixado` | Situação do militar (padrão State). |
| `Rodizio` | Escolhe quem será escalado: menos serviços primeiro. |
| `ServicoGuarda` | Monta a guarda (1 Ten, 1 Sgt, 1 Cb, 9 Sd), valida e avisa os observadores. |
| `Observador` (abstrata), `AtualizadorServico`, `Historico`, `Relatorio` | Reações automáticas quando a guarda é escalada (padrão Observer). |
| `Quartel` | Reúne o efetivo, cadastra militares e gera as guardas. |

Também existem exceções próprias (`QuartelError` e derivadas) em `excecoes.py`.

## Pilares da POO

- **Abstração:** `Militar`, `Praca`, `Oficial`, `EstadoMilitar` e `Observador` são classes abstratas
  que definem *o que* deve existir, deixando o *como* para as subclasses.
- **Encapsulamento:** nome, matrícula, estado e contadores são atributos privados (`_nome`, `_estado`...),
  lidos por `@property` e alterados só por métodos que respeitam as regras (ex.: `registrar_servico`
  recusa militar baixado).
- **Herança:** hierarquia em dois níveis: `Militar` → `Praca` → `Soldado/Cabo/Sargento` e
  `Militar` → `Oficial` → `Tenente`.
- **Polimorfismo:** `calcular_soldo()` age de forma diferente para praças e oficiais;
  `pode_ser_escalado()` muda conforme o estado; o rodízio e a guarda tratam todos como `Militar`.

## Padrões de projeto

### Factory (visto em aula)
`MilitarFactory.criar("SGT", "Silva", "2001", 1)` devolve um `Sargento` sem que o código que a chama
precise conhecer a classe. Graduação desconhecida gera `DadosInvalidosError`.

### State (visto em aula)
A situação do militar é um objeto (`Apto` ou `Baixado`). Cada estado decide se o militar pode ser
escalado e quais transições aceita: `Apto` pode ser baixado; `Baixado` só pode receber alta.
Transições inválidas lançam `TransicaoInvalidaError`. O `Militar` não usa `if` para checar a
situação: ele delega ao estado atual.

### Observer (padrão adicional, pesquisado)
O `ServicoGuarda` não sabe o que acontece depois que a guarda é montada: ele apenas chama
`atualizar(guarda)` em cada observador cadastrado. Três reações acontecem automaticamente:

1. `AtualizadorServico`: soma +1 serviço para cada militar da guarda;
2. `Historico`: registra a guarda;
3. `Relatorio`: imprime a nota de serviço.

Para criar uma nova reação (por exemplo, enviar um aviso), basta criar um novo observador,
sem mexer em `ServicoGuarda`.

## Funcionalidades

- Cadastro de militares por graduação (com matrícula única).
- Geração automática da guarda por rodízio (desempate por serviço mais antigo e por antiguidade).
- Validação da composição da guarda e da cadeia de comando.
- Baixa e alta de militares (quem está baixado fica fora da escala).
- Verificação de soldo de militar.
- Erro claro quando o efetivo é insuficiente (nada é alterado se a guarda falha).
- Histórico das guardas e nota de serviço impressa.

## Diagrama de classes

```mermaid
classDiagram
    class Militar {
        <<abstract>>
        nome
        matricula
        antiguidade
        estado
        calcular_soldo()
        pode_comandar()
    }
    Militar <|-- Praca
    Militar <|-- Oficial
    Praca <|-- Soldado
    Praca <|-- Cabo
    Praca <|-- Sargento
    Oficial <|-- Tenente
    MilitarFactory ..> Militar : cria
    Militar --> EstadoMilitar
    EstadoMilitar <|-- Apto
    EstadoMilitar <|-- Baixado
    ServicoGuarda ..> Rodizio : usa
    ServicoGuarda o-- Observador
    Observador <|-- AtualizadorServico
    Observador <|-- Historico
    Observador <|-- Relatorio
    Quartel o-- Militar
    Quartel ..> ServicoGuarda : gera
```
## Detalhamento de Aprendizado

- **Dificuldades encontradas:** Minha maior dificuldade foi aplicar a Orientação a Objetos em um projeto completo, já que tenho pouca prática em Python e só conhecia a sintaxe básica de C++.
- **Como resolvi:** Fui pesquisando aos poucos, vendo exemplos e explicações para cada parte do projeto.
- **Principal aprendizado:** Aprendi a usar padrões de projeto, principalmente o State, que substitui vários `if/elif` por objetos de estado, e o Observer, que permite a uma classe avisar outras sem conhecê-las.

## Declaração de Uso de IA

- **Ferramenta e modelo:** Claude (Anthropic), modelo Claude Sonnet 5.5.
- **Em quais partes foi usada:** Utilizado na estrutura de pastas,
  código das classes, dos padrões Factory/State/Observer e escrita deste README.
- **Meu aprendizado com o uso:** A utilização de IA precisa vir junto com um pensamento de engenharia de prompt. Apenas conversar com a IA pode deixar o projeto confuso ou abranger um tema fora do escopo solicitado. Com um bom prompt, uma boa organização e o esqueleto do projeto pronto, todo o resto fica muito mais fácil.
