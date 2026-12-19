quantidade = 0
maior = 0
menor = 10
soma = 0
while True:
    nota = float(input("informe a nota: "))
    if nota == -1:
        break
    elif nota > 10 or nota < 0:
        print("Nota inválida!")
    else:
        quantidade += 1
        soma += nota
        media = soma / quantidade
        if nota > maior:
            maior = nota
        if nota < menor:
            menor = nota
if quantidade > 0:
    print(f"Quantidade de notas: {quantidade}")
    print(f"Maior nota: {maior:.2f}")
    print(f"Menor nota: {menor:.2f}")
    print(f"Média: {media:.2f}")
else:
    print("Nenhuma nota informada!")
