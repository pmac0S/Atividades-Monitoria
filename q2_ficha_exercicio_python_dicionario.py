# CRUD
dicionario = {}

while True:
    try:
        print("\n=== MENU === ")
        print("[1] - Cadastrar")
        print("[2] - Consultar")
        print("[3] - Atualizar")
        print("[4] - Excluir")
        print("[5] - Listar")
        print("[0] - Sair")

        opcao = int(input("Informe uma opção: "))

        if opcao == 0:
            print("Programa encerrado")
            break

        elif opcao == 1:
            cadastrar = int(input("Digite o código do produto: "))
            if cadastrar in dicionario:
                print("Produto já foi cadastrado!")
            else:
                nome = input("Informe o nome do produto: ")
                dicionario[cadastrar] = nome
                print("Produto cadastrado com sucesso!")

        elif opcao == 2:
            consultar = int(input("Informe o código do produto: "))
            if consultar in dicionario:
                print(dicionario[consultar])
            else:
                print("Produto não encontrado!")

        elif opcao == 3:
            atualizar = int(input("Informe o código do produto para atualizar "))
            if atualizar in dicionario:
                novo_produto = input("Informe o nome do novo produto: ")
                dicionario[atualizar] = novo_produto
                print("Produto atualizado com sucesso!")
        elif opcao == 4:
            excluir = int(input("Informe o código do produto para excluir: "))
            if excluir in dicionario:
                del dicionario[excluir]
                print("Produto excluido com sucesso!")

        elif opcao == 5:
            print(dicionario)

        else:
            print("Opção inválida!")

    except ValueError:
        print("Informe apenas números inteiros!")
