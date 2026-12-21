def cadastrar():
    nome = input("Digite o nome: ").strip()

    arquivo = open("nomes.txt", "a", encoding="utf-8")
    arquivo.write(nome + "\n")
    arquivo.close()

    print("Nome cadastrado!")


def listar():
    arquivo = open("nomes.txt", "r", encoding="utf-8")
    print(arquivo.read())
    arquivo.close()


def atualizar():
    antigo = input("Nome que deseja atualizar: ").strip()
    novo = input("Novo nome: ").strip()

    arquivo = open("nomes.txt", "r", encoding="utf-8")
    nomes = arquivo.read().splitlines()
    arquivo.close()

    if antigo in nomes:
        indice = nomes.index(antigo)
        nomes[indice] = novo

        arquivo = open("nomes.txt", "w", encoding="utf-8")

        for nome in nomes:
            arquivo.write(nome + "\n")

        arquivo.close()

        print("Nome atualizado!")

    else:
        print("Nome não encontrado.")


def excluir():
    excluir_nome = input("Nome que deseja excluir: ").strip()

    arquivo = open("nomes.txt", "r", encoding="utf-8")
    nomes = arquivo.read().splitlines()
    arquivo.close()

    if excluir_nome in nomes:
        nomes.remove(excluir_nome)

        arquivo = open("nomes.txt", "w", encoding="utf-8")

        for nome in nomes:
            arquivo.write(nome + "\n")

        arquivo.close()

        print("Nome excluído!")

    else:
        print("Nome não encontrado.")


arquivo = open("nomes.txt", "a", encoding="utf-8")
arquivo.close()

while True:
    print("\n[1] Cadastrar nome")
    print("[2] Listar nomes")
    print("[3] Atualizar nome")
    print("[4] Excluir nome")
    print("[5] Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        cadastrar()

    elif opcao == "2":
        listar()

    elif opcao == "3":
        atualizar()

    elif opcao == "4":
        excluir()

    elif opcao == "5":
        print("Programa encerrado.")
        break

    else:
        print("Opção inválida.")
