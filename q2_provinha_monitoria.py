# PROVINHA MONITORIA
# QUESTÃO 2
nomes = []
quantidades = []
while True:
    print("\n=== BRINQUEDOS ===")
    print("[A] - Adicionar")
    print("[V] - Visualizar tudo")
    print("[Q] - Visualizar quantidade")
    print("[S] - Encerrar")
    opcao = input("Informe uma opção: ").upper()
    if opcao == "S":
        break
    elif opcao == "A":
        adicionar = input("Informe o nome do produto: ").title()
        if adicionar in nomes:
            print("Produto já cadastrado!")
        else:
            try:
                quantidade = int(input("Informe a quantidade do produto: "))
                if quantidade <= 0:
                    print("Quantidade inválida!")
                else:
                    nomes.append(adicionar)
                    quantidades.append(quantidade)
                    print(f"item {adicionar} ({quantidade} unidades) adicionado com sucesso!")
            except ValueError:
                print("Insira apenas números")
    elif opcao == "V":
        for i in range(len(nomes)):
            print(f"- {nomes[i]}: {quantidades[i]}")
    elif opcao == "Q":
        print(f"Total de brinquedos cadastrados até o momento: {len(nomes)}")
    else:
        print("Opção inválida!")

if len(nomes) == 0:
    print("Nnenhum brinquedo cadastrado!")
else:
    maior = max(quantidades)
    indice = quantidades.index(maior)
    mais_brinquedos = nomes[indice]
    menor = min(quantidades)
    indice_2 = quantidades.index(menor)
    menos_brinquedos = nomes[indice_2]
    total = sum(quantidades)
    print(f"Total: {total}")
    print(f"Maior quantidade de brinquedos: {mais_brinquedos}")
    print(f"Menor quantidade de brinquedos: {menos_brinquedos}")
