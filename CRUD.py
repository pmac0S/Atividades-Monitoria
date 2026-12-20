def cadastrar():
    nome = input("Informe o nome completo: ").title()

    with open("nomes.txt", "a", encoding="utf-8") as arquivo:
        arquivo.write(nome + "\n")

    print("Cadastro realizado com sucesso!")


def listar():
    with open("nomes.txt", "r", encoding="utf-8") as arquivo:
        print(arquivo.read())


def atualizar():
    nome = input("Informe o nome que deseja atualizar: ").title()

    with open("nomes.txt", "r", encoding="utf-8") as arquivo:
        nomes = arquivo.read().splitlines()

    if nome in nomes:
        novo_nome = input("Informe o novo nome: ").title()
        indice = nomes.index(nome)
        nomes[indice] = novo_nome

        with open("nomes.txt", "w", encoding="utf-8") as arquivo:
            for nome in nomes:
                arquivo.write(nome + "\n")

        print("Atualização concluída!")
    else:
        print("Nome não encontrado!")


def excluir():
    nome = input("Informe o nome que deseja excluir: ").title()

    with open("nomes.txt", "r", encoding="utf-8") as arquivo:
        nomes = arquivo.read().splitlines()

    if nome in nomes:
        nomes.remove(nome)

        with open("nomes.txt", "w", encoding="utf-8") as arquivo:
            for nome in nomes:
                arquivo.write(nome + "\n")

        print("Nome excluído com sucesso!")
    else:
        print("Nome não encontrado!")


# Criação do arquivo caso ele não exista
open("nomes.txt", "a", encoding="utf-8").close()

while True:
    print("\n===== MENU =====")
    print("[1] - Cadastrar nome")
    print("[2] - Listar nomes")
    print("[3] - Atualizar nome")
    print("[4] - Excluir nome")
    print("[5] - Sair")

    opcao = input("Digite uma opção: ")

    if opcao == "1":
        cadastrar()
    elif opcao == "2":
        listar()
    elif opcao == "3":
        atualizar()
    elif opcao == "4":
        excluir()
    elif opcao == "5":
        print("Saindo...")
        break
    else:
        print("Opção inválida!")
