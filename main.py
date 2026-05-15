from database import (
    criar_tabela,
    inserir_atendimento,
    listar_atendimentos
)


criar_tabela()


def menu():

    print("\n=== AGENDA DE ATENDIMENTOS ===")
    print("1 - Cadastro de Atendimento")
    print("2 - Listar Atendimentos")
    print("3 - Sair")


def cadastrar_atendimento():

    cliente = input("Cliente: ")
    servico = input("Serviço: ")
    data_vencimento = input("Data: ")
    status = input("Status: ")

    inserir_atendimento(
        cliente,
        servico,
        data_vencimento,
        status
    )


def mostrar_atendimentos():

    atendimentos = listar_atendimentos()

    print("\n=== LISTA DE ATENDIMENTOS ===")

    for atendimento in atendimentos:

        print(f"""
ID: {atendimento[0]}
Cliente: {atendimento[1]}
Serviço: {atendimento[2]}
Data: {atendimento[3]}
Status: {atendimento[4]}
        """)


while True:

    menu()

    opcao = int(input("Escolha uma opção: "))

    if opcao == 1:

        cadastrar_atendimento()

    elif opcao == 2:

        mostrar_atendimentos()

    elif opcao == 3:

        print("Sistema Fechado")
        break

    else:
        print("Opção inválida!")