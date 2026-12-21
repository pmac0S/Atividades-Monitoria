
medicamento = {}


def salvar():
    with open("medicamento.txt", "w", encoding="utf-8") as arquivo:
        for chave, valor in medicamento.items():
            arquivo.write(f"{chave};{valor['nome']};{valor['quantidade']};{valor['preco']}\n")


def carregar():
    try:
        with open("medicamento.txt", "r", encoding="utf-8") as arquivo:
            for linha in arquivo:
                linha = linha.strip()

                id, nome, quantidade, preco = linha.split(";")

                medicamento[id] = {
                    "nome": nome,
                    "quantidade": int(quantidade),
                    "preco": float(preco)
                }

    except FileNotFoundError:
        pass


def criar_medicamento(id, nome, quantidade, preco):
    medicamento[id] = {
        "nome": nome,
        "quantidade": quantidade,
        "preco": preco
    }

    salvar()
    print("Medicamento cadastrado!")


def listar_medicamento():
    if len(medicamento) > 0:
        for chave, valor in medicamento.items():
            print(f"\nCódigo: {chave}")
            print(f"Nome: {valor['nome']}")
            print(f"Quantidade: {valor['quantidade']}")
            print(f"Preço: R$ {valor['preco']:.2f}")

    else:
        print("Nenhum medicamento registrado.")


def atualizar_quantidade(id, nova_quantidade):
    medicamento[id]["quantidade"] = nova_quantidade
    salvar()
    print("Quantidade atualizada!")


def remover_medicamento():
    id = input("Digite o ID para remover: ")

    if id in medicamento:
        medicamento.pop(id)
        salvar()
        print("Medicamento removido!")

    else:
        print("Medicamento não encontrado.")


def quantidade_estoque():
    quantidade_total = 0

    for id in medicamento:
        quantidade_total += medicamento[id]["quantidade"]

    print(f"Quantidade total em estoque: {quantidade_total}")


carregar()


while True:
    print("\n--- MENU DA FARMÁCIA ---")
    print("1. Adicionar")
    print("2. Listar")
    print("3. Atualizar")
    print("4. Remover")
    print("5. Quantidade total")
    print("0. Sair")

    opcao = input("Digite a opção: ")

    if opcao == "1":
        id = input("Digite o ID do medicamento: ")

        if id not in medicamento:
            nome = input("Nome do medicamento: ")

            while True:
                try:
                    quantidade = int(input("Quantidade: "))

                    if quantidade > 0:
                        break

                    print("Digite uma quantidade positiva.")

                except ValueError:
                    print("Digite um número inteiro!")

            while True:
                try:
                    preco = float(input("Preço: R$ "))

                    if preco > 0:
                        break

                    print("Digite um preço positivo.")

                except ValueError:
                    print("Digite um número válido!")

            criar_medicamento(id, nome, quantidade, preco)

        else:
            print("Medicamento já cadastrado.")


    elif opcao == "2":
        listar_medicamento()


    elif opcao == "3":
        id = input("Digite o ID para atualizar: ")

        if id in medicamento:
            while True:
                try:
                    nova_quantidade = int(input("Nova quantidade: "))

                    if nova_quantidade > 0:
                        break

                    print("Digite uma quantidade positiva.")

                except ValueError:
                    print("Digite um número inteiro!")

            atualizar_quantidade(id, nova_quantidade)

        else:
            print("Medicamento não encontrado.")


    elif opcao == "4":
        remover_medicamento()


    elif opcao == "5":
        quantidade_estoque()


    elif opcao == "0":
        print("Programa encerrado.")
        break


    else:
        print("Opção inválida.")
