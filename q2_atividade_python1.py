# questão 2 da atividade de python 1
acima = 0
ate = 0
maior = 0
menor = 0

for i in range(25):
    quantidade = int(input(f"Informe a quantidade do {i+1} medicamento: "))
    preco = float(input(f"Informe o preço do {i+1} medicamento: "))

    calculo = quantidade * preco

    if calculo > 50:
        acima += 1
    else:
        ate += 1

    if i == 0:
        maior = calculo
        menor = calculo

    if calculo > maior:
        maior = calculo

    if calculo < menor:
        menor = calculo

print(f"{acima} vendas foram acima de R$50.00")
print(f"{ate} vendas foram até R$50.00")
print(f"Venda mais cara: R$ {maior:.2f}")
print(f"Venda mais barata: R$ {menor:.2f}")
