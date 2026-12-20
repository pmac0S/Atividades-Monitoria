dicionario = {}
quantidade = int(input("Digite a quantidade de itens: "))
for i in range (quantidade):
    chave = input(f"Informe o nome da {i+1} chave: ").lower()
    if chave in dicionario:
        print("Chave já cadastrada")
    else:
        valor = input(f"Informe o {i+1} valor: ").lower()
        dicionario[chave] = valor
consultar = input("Digite a chave que deseja consultar: ")
if consultar in dicionario:
    print(dicionario[consultar])
else:
    print("Chave não identificada!")
