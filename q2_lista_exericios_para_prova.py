def ler():
    arquivo = open("numeros.txt", "r", encoding="utf-8")
    print(arquivo.read())
    arquivo.close()


def escrever():
    numero = int(input("Digite um número: "))
    numeros = []

    arquivo = open("numeros.txt", "r", encoding="utf-8")

    for linha in arquivo:
        numeros.append(int(linha.strip()))

    arquivo.close()

    if len(numeros) == 0 or numero > max(numeros):
        arquivo = open("numeros.txt", "a", encoding="utf-8")
        arquivo.write(str(numero) + "\n")
        arquivo.close()
        print("Número cadastrado!")

    else:
        print("O número precisa ser maior!")


arquivo = open("numeros.txt", "a", encoding="utf-8")
arquivo.close()

while True:
    print("\n[1] Ler\n[2] Escrever\n[3] Sair")
    opcao = input("Escolha: ")

    if opcao == "1":
        ler()

    elif opcao == "2":
        escrever()

    elif opcao == "3":
        break

    else:
        print("Opção inválida.")
