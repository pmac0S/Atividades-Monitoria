esferas = []
limpezas = []
trocas = []
quebrados = []

while True:
    try:
        quantidade = int(input("Informe a quantidade de mouses: "))

        if quantidade > 0:
            break

        print("Informe uma quantidade acima de 0!")

    except ValueError:
        print("Informe apenas números inteiros!")

contador = 0

while contador < quantidade:

    print(f"\nMouse {contador + 1}")
    print("1 - Necessita da esfera")
    print("2 - Necessita de limpeza")
    print("3 - Necessita troca do cabo ou conector")
    print("4 - Quebrado ou inutilizado")

    try:
        opcao = int(input("Informe o defeito: "))

        if opcao == 1:
            esferas.append(opcao)

        elif opcao == 2:
            limpezas.append(opcao)

        elif opcao == 3:
            trocas.append(opcao)

        elif opcao == 4:
            quebrados.append(opcao)

        else:
            print("Opção inválida!")
            continue

        contador += 1

    except ValueError:
        print("Informe apenas números inteiros!")

# Cálculo dos percentuais

p1 = len(esferas) / quantidade * 100
p2 = len(limpezas) / quantidade * 100
p3 = len(trocas) / quantidade * 100
p4 = len(quebrados) / quantidade * 100

# Relatório

print(f"\nQuantidade de mouses: {quantidade}")

print("Situação\t\t\t\tQuantidade\tPercentual")
print(f"1 - Necessita da esfera\t\t\t{len(esferas)}\t\t{p1:.2f}%")
print(f"2 - Necessita de limpeza\t\t{len(limpezas)}\t\t{p2:.2f}%")
print(f"3 - Troca do cabo ou conector\t\t{len(trocas)}\t\t{p3:.2f}%")
print(f"4 - Quebrado ou inutilizado\t\t{len(quebrados)}\t\t{p4:.2f}%")
